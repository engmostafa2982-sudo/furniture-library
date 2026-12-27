"""Generate index.html: a self-contained catalogue page of every model in the library.
Data is embedded (works from a download, GitHub Pages or any web server); 3D models,
thumbnails and plan symbols load from the public Supabase bucket `library-web`.
Run after make_catalogue.py, on every batch:  python3 -I tools/make_viewer.py <repo root>"""
import json, os, sys, html, datetime

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
PUBLIC = "https://nluxnhjaeyufbxqsaqnz.supabase.co/storage/v1/object/public/library-web/"
items = json.load(open(os.path.join(ROOT, "catalogue", "items.json")))
mats = json.load(open(os.path.join(ROOT, "catalogue", "materials.json")))
for i in items:
    f = i["files"]
    i["_thumb"] = PUBLIC + f["thumb"]; i["_glb"] = PUBLIC + f["web_glb"]; i["_svg"] = PUBLIC + f["plan_svg"]
TAX = json.load(open(os.path.join(ROOT, "catalogue", "site_taxonomy.json")))
# family -> group -> style tree for the cascading filter; counts are core pieces (and 'works' pieces)
def _n(ids, k): return sum(bool(set(ids) & set(i.get("site_styles", {}).get(k, []))) for i in items)
site = [{"id": f["id"], "ar": f["name_ar"], "en": f["name_en"],
         "n": _n([s["id"] for g in f["groups"] for s in g["styles"]], "core"),
         "groups": [{"id": g["id"], "ar": g["name_ar"], "en": g["name_en"], "n": _n([s["id"] for s in g["styles"]], "core"),
                     "styles": [{"id": s["id"], "ar": s["name_ar"], "en": s["name_en"], "n": _n([s["id"]], "core"), "w": _n([s["id"]], "works")}
                                for s in g["styles"]]} for g in f["groups"]]} for f in TAX["families"]]
SN = {s["id"]: s["ar"] for f in site for g in f["groups"] for s in g["styles"]}
data = json.dumps({"items": items, "materials": mats, "site": site, "sn": SN,
                   "generated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")},
                  ensure_ascii=False).replace("</", "<\\/")

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Furniture Library Catalogue</title>
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>
<style>
:root{--bg:#f6f4f0;--card:#fff;--ink:#22201c;--mute:#6f6a62;--line:#e4e0d8;--ok:#2f7d4f;--warn:#b7791f;--bad:#b3392f;--acc:#8a6a44}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Arabic",sans-serif;background:var(--bg);color:var(--ink)}
header{padding:20px 28px 8px;display:flex;flex-wrap:wrap;gap:16px;align-items:baseline}
h1{font-size:22px;margin:0;font-weight:650}.sub{color:var(--mute)}
.stats{display:flex;gap:10px;flex-wrap:wrap;padding:0 28px 8px}.stat{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 12px}
.stat b{font-size:18px;display:block}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);display:flex;flex-wrap:wrap;gap:8px;padding:10px 28px;border-bottom:1px solid var(--line)}
.bar input,.bar select{padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:#fff;font:inherit}
.bar input{min-width:240px;flex:1}
.tabs{display:flex;gap:6px;padding:12px 28px 0}.tab{padding:6px 12px;border-radius:8px;border:1px solid var(--line);background:#fff;cursor:pointer}.tab.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;padding:16px 28px 40px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;cursor:pointer;transition:box-shadow .15s}
.card:hover{box-shadow:0 6px 20px rgba(0,0,0,.08)}.card img{width:100%;aspect-ratio:1;object-fit:cover;display:block;background:#9e9e9e}
.cb{padding:10px 12px}.code{font:600 13px ui-monospace,Menlo,monospace}.nm{margin:2px 0}.ar{direction:rtl;color:var(--mute)}
.row{display:flex;justify-content:space-between;gap:8px;color:var(--mute);font-size:12.5px;margin-top:6px}
.badge{display:inline-block;padding:1px 8px;border-radius:99px;font-size:11.5px;font-weight:600;color:#fff}
.approved{background:var(--ok)}.needs_review{background:var(--warn)}.rejected{background:var(--bad)}
.modal{position:fixed;inset:0;background:rgba(20,18,15,.55);display:none;align-items:center;justify-content:center;z-index:20;padding:20px}
.modal.on{display:flex}.box{background:#fff;border-radius:14px;max-width:1150px;width:100%;max-height:92vh;overflow:auto;display:grid;grid-template-columns:1.2fr 1fr}
.box>div:first-child{position:sticky;top:0;align-self:start}model-viewer{width:100%;height:520px;background:#ececec}.side{padding:18px 20px}.x{float:right;border:0;background:none;font-size:22px;cursor:pointer}
table{border-collapse:collapse;width:100%;font-size:13px}td{padding:4px 6px;border-bottom:1px solid var(--line);vertical-align:top}td:first-child{color:var(--mute);white-space:nowrap}
.plan{background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px;margin-top:10px;text-align:center}.plan img{max-width:100%;max-height:180px}
.note{background:#faf6ee;border-left:3px solid var(--acc);padding:8px 10px;margin:10px 0;font-size:13px}
.chips span{display:inline-block;background:#f0ece4;border-radius:6px;padding:1px 7px;margin:2px 3px 2px 0;font-size:12px}
.mt{padding:0 28px 40px}.mt table{background:#fff;border:1px solid var(--line);border-radius:10px}
a{color:var(--acc)}
@media(max-width:860px){.box{grid-template-columns:1fr}model-viewer{height:360px}}
.cw{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin:6px 0 12px}.cw a{text-decoration:none;color:#555;font-size:10.5px;text-align:center}.cw img{width:100%;border-radius:6px;display:block}
</style>
</head>
<body>
<header><h1>Furniture Library Catalogue</h1><span class="sub" id="gen"></span> <a href="coverage.html" style="margin-inline-start:16px">Coverage &amp; batch plan / التغطية وترتيب الدفعات</a> <a href="style_guide.html" style="margin-inline-start:16px">Style guide / دليل الستايل</a> <a href="matrix.html" style="margin-inline-start:16px">Piece matrix / مصفوفة القطع</a> <a href="site_styles.html" style="margin-inline-start:16px">Site styles / ستايلات الموقع</a> <a href="site_matrix.html" style="margin-inline-start:16px">Site matrix / مصفوفة المجموعات</a> <a href="site_style_pieces.html" style="margin-inline-start:16px">Pieces by site style / القطع حسب الـ101 ستايل</a></header>
<div class="stats" id="stats"></div>
<div class="tabs"><button class="tab on" data-t="items">Models</button><button class="tab" data-t="mats">Materials</button></div>
<div class="bar" id="bar">
 <input id="q" placeholder="Search code, name (EN/AR), type…">
 <select id="fsec"><option value="">All sections</option></select>
 <select id="ftype"><option value="">All types</option></select>
 <select id="froom"><option value="">All rooms</option></select>
 <select id="fstyle"><option value="">All styles</option></select>
 <select id="ffam"><option value="">ستايل أساسي (8) / Style family</option><option value="__all">★ الـ101 كنبة بس / The 101 style sofas</option></select>
 <select id="fgrp" disabled><option value="">فرعي / Sub-style</option></select>
 <select id="fsite" disabled><option value="">فرعي من الفرعي / Style</option></select>
 <label style="font-size:12.5px" title="Also show pieces that serve this style after a change of finish or fabric"><input type="checkbox" id="fswork"> + تنفع بتغيير التشطيب</label>
 <select id="fcol"><option value="">All colours / كل الألوان</option></select>
 <label style="font-size:12.5px"><input type="checkbox" id="fopt"> incl. finish options</label>
 <select id="fstat"><option value="">All statuses</option><option>approved</option><option>needs_review</option><option>rejected</option></select>
</div>
<div class="grid" id="grid"></div>
<div class="mt" id="mats" style="display:none"></div>
<div class="modal" id="modal"><div class="box" id="box"></div></div>
<script id="data" type="application/json">__DATA__</script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const $ = s => document.querySelector(s), esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const PUB = '__PUBLIC__';
const fmt = n => n == null ? '–' : (+n).toFixed(2);
$('#gen').textContent = 'Updated ' + D.generated + ' · ' + D.items.length + ' models';
const cnt = s => D.items.filter(i => i.status === s).length;
$('#stats').innerHTML = [['Models', D.items.length], ['Approved', cnt('approved')], ['Needs review', cnt('needs_review')], ['Rejected', cnt('rejected')], ['Materials', D.materials.length]]
  .map(([k, v]) => `<div class="stat"><b>${v}</b>${k}</div>`).join('');
const uniq = f => [...new Set(D.items.flatMap(f))].sort();
const fill = (id, vals) => vals.forEach(v => $(id).insertAdjacentHTML('beforeend', `<option>${esc(v)}</option>`));
fill('#fsec', uniq(i => [i.section])); fill('#ftype', uniq(i => [i.type])); fill('#froom', uniq(i => i.rooms)); fill('#fstyle', uniq(i => i.styles)); fill('#fcol', uniq(i => i.colour_options || [])); D.site.forEach(x => $('#ffam').insertAdjacentHTML('beforeend', `<option value="${esc(x.id)}">${esc(x.ar)} · ${esc(x.en)} (${x.n})</option>`));
const FAM = id => D.site.find(x => x.id === id), GRP = (fa, id) => (fa ? fa.groups : []).find(g => g.id === id);
function siteSet() {        // style ids selected by the three cascading filters (null = no site-style filter)
  const fa = FAM($('#ffam').value); if (!fa) return null;
  const g = GRP(fa, $('#fgrp').value); if (!g) return fa.groups.flatMap(x => x.styles.map(s => s.id));
  return $('#fsite').value ? [$('#fsite').value] : g.styles.map(s => s.id);
}
$('#ffam').addEventListener('input', () => {
  const fa = FAM($('#ffam').value);
  $('#fgrp').innerHTML = '<option value="">كل الفرعي / All sub-styles</option>' + (fa ? fa.groups.map(g => `<option value="${esc(g.id)}">${esc(g.ar)} · ${esc(g.en)} (${g.n})</option>`).join('') : '');
  $('#fgrp').disabled = !fa; $('#fsite').innerHTML = '<option value="">فرعي من الفرعي / Style</option>'; $('#fsite').disabled = true;
});
$('#fgrp').addEventListener('input', () => {
  const g = GRP(FAM($('#ffam').value), $('#fgrp').value);
  $('#fsite').innerHTML = '<option value="">كل الستايلات / All styles</option>' + (g ? g.styles.map(s => `<option value="${esc(s.id)}">${esc(s.ar)} · ${esc(s.en)} (${s.n} + ${s.w})</option>`).join('') : '');
  $('#fsite').disabled = !g;
});
function render() {
  const q = $('#q').value.trim().toLowerCase();
  const f = { s: $('#fsec').value, t: $('#ftype').value, r: $('#froom').value, y: $('#fstyle').value, ss: siteSet(), sofas: $('#ffam').value === '__all', sw: $('#fswork').checked, st: $('#fstat').value, c: $('#fcol').value, o: $('#fopt').checked };
  const list = D.items.filter(i => (!f.s || i.section === f.s) && (!f.t || i.type === f.t) && (!f.r || i.rooms.includes(f.r))
    && (!f.y || i.styles.includes(f.y)) && (!f.sofas || !!i.site_style) && (!f.ss || f.ss.some(x => ((i.site_styles || {}).core || []).includes(x) || (f.sw && ((i.site_styles || {}).works || []).includes(x)))) && (!f.st || i.status === f.st)
    && (!f.c || ((f.o ? i.colour_options : i.colours) || []).includes(f.c))
    && (!q || [i.code, i.name_en, i.name_ar, i.type, i.form_family, i.site_style].join(' ').toLowerCase().includes(q)));
  $('#grid').innerHTML = list.map(i => `<div class="card" data-c="${esc(i.code)}">
    <img loading="lazy" src="${esc(i._thumb)}" alt="${esc(i.name_en)}">
    <div class="cb"><div class="code">${esc(i.code)} <span class="badge ${i.status}">${i.status.replace('_', ' ')}</span></div>
    <div class="nm">${esc(i.name_en)}</div><div class="ar">${esc(i.name_ar)}</div>
    <div class="row"><span>${fmt(i.width_m)} × ${fmt(i.depth_m)} × ${fmt(i.height_m)} m</span><span>${Number(i.price_sar).toLocaleString()} SAR${i.price_estimated ? '*' : ''}</span></div></div></div>`).join('')
    || '<p style="padding:0 4px;color:#6f6a62">No models match.</p>';
  document.querySelectorAll('.card').forEach(c => c.onclick = () => open_(c.dataset.c));
}
function open_(code) {
  const i = D.items.find(x => x.code === code);
  const parts = Object.entries(i.parts).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v.map(esc).join(', ')}</td></tr>`).join('');
  const cl = Object.entries(i.clearance_m).map(([k, v]) => `${k} ${v}`).join(' · ');
  $('#box').innerHTML = `<div><model-viewer src="${esc(i._glb)}" camera-controls auto-rotate shadow-intensity="1" exposure="1" environment-image="neutral" ar alt="${esc(i.name_en)}"></model-viewer></div>
  <div class="side"><button class="x" onclick="$('#modal').classList.remove('on')">×</button>
   <div class="code">${esc(i.code)} <span class="badge ${i.status}">${i.status.replace('_', ' ')}</span></div>
   <h2 style="margin:6px 0 2px;font-size:18px">${esc(i.name_en)}</h2><div class="ar">${esc(i.name_ar)}</div>
   <table style="margin-top:10px">
    <tr><td>Type / family</td><td>${esc(i.type)} · ${esc(i.form_family)}</td></tr>
    <tr><td>W × D × H</td><td>${fmt(i.width_m)} × ${fmt(i.depth_m)} × ${fmt(i.height_m)} m</td></tr>
    <tr><td>Seat height / seats</td><td>${i.seat_height_m ?? '–'} m · ${i.seats ?? '–'}</td></tr>
    <tr><td>Clearance</td><td>${esc(cl)} m</td></tr>
    <tr><td>Rooms</td><td class="chips">${i.rooms.map(r => `<span>${esc(r)}</span>`).join('')}</td></tr>
    <tr><td>Styles</td><td class="chips">${i.styles.map(r => `<span>${esc(r)}</span>`).join('')}</td></tr>
    <tr><td>Finish / الخامات</td><td>${Object.entries(i.finish || {}).map(([k, v]) => `<div><span style="display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:middle;background:${esc(v.colour_hex || '#ccc')}"></span> <b>${esc(k)}</b>: ${esc(v.name_en)} · ${esc(v.colour_family)} / ${esc(v.colour_ar)}</div>`).join('')}</td></tr>
    <tr><td>Site styles / ستايلات الموقع</td><td class="chips">${((i.site_styles || {}).core || []).map(r => `<span title="${esc(r)}">${esc(D.sn[r] || r)}</span>`).join('') || '–'}${((i.site_styles || {}).works || []).length ? `<div style="margin-top:4px;color:#888;font-size:12px">تنفع بتغيير التشطيب: ${((i.site_styles || {}).works || []).map(r => esc(D.sn[r] || r)).join('، ')}</div>` : ''}</td></tr>
    ${i.site_style ? `<tr><td>Site style</td><td class="chips"><span>${esc(i.site_style)}</span> <span>${esc(i.site_family)}</span></td></tr>` : ''}
    <tr><td>Colour options</td><td class="chips">${(i.colour_options || []).map(r => `<span>${esc(r)}</span>`).join('')}</td></tr>
    <tr><td>Price</td><td>${Number(i.price_sar).toLocaleString()} SAR (${esc(i.price_tier)})${i.price_estimated ? ' — estimated' : ''}</td></tr>
    <tr><td>Source</td><td>${i.source_url ? `<a href="${esc(i.source_url)}" target="_blank">${esc(i.source)}</a>` : esc(i.source)}${i.author ? ' · ' + esc(i.author) : ''}</td></tr>
    <tr><td>Licence</td><td>${esc(i.licence)}</td></tr>
    <tr><td>Web model</td><td>${(i.web_glb_bytes / 1e6).toFixed(2)} MB · ${i.tris_web.toLocaleString()} tris (full ${i.tris_full.toLocaleString()})</td></tr>
    <tr><td>QA</td><td>${i.qa_pass ? 'all checks passed' : 'FAILED: ' + i.qa_failed_checks.join(', ')}${(i.qa_review_flags || []).length ? '<br>⚠ ' + i.qa_review_flags.map(esc).join('<br>⚠ ') : ''}</td></tr>
   </table>
   <div class="note">${esc(i.photoreal_review)}</div>
   ${(i.colourways || []).length ? `<b>Colourways / الألوان (${i.colourways.length})</b><div class="cw">${i.colourways.map(c => `<a href="${esc(PUB + c.image)}" target="_blank" title="${esc(c.name_en)} / ${esc(c.name_ar)}"><img loading="lazy" src="${esc(PUB + c.image)}"><span>${esc(c.material.replace('MAT-', ''))}<br>${esc(c.colour || '')}</span></a>`).join('')}</div>` : ''}
   <b>Recolourable parts → allowed materials</b><table>${parts}</table>
   <p><b>BoQ (EN)</b><br>${esc(i.spec_en)}</p><p class="ar"><b>جدول الكميات</b><br>${esc(i.spec_ar)}</p>
   <div class="plan"><img src="${esc(i._svg)}" alt="plan"><div class="sub" style="font-size:12px">Plan symbol, true scale (front at bottom)</div></div>
   <p style="font-size:12.5px"><a href="${esc(i._glb)}" download>Download web GLB</a> · Full .blend / GLB / IFC: bucket <code>library-full</code>, path <code>${esc(i.files.blend.replace(/[^/]+$/, ''))}</code></p>
  </div>`;
  $('#modal').classList.add('on');
}
$('#modal').onclick = e => { if (e.target.id === 'modal') $('#modal').classList.remove('on'); };
document.addEventListener('keydown', e => { if (e.key === 'Escape') $('#modal').classList.remove('on'); });
['#q', '#fsec', '#ftype', '#froom', '#fstyle', '#ffam', '#fgrp', '#fsite', '#fswork', '#fstat', '#fcol', '#fopt'].forEach(s => $(s).addEventListener('input', render));
$('#mats').innerHTML = '<table><tr><td><b>Code</b></td><td><b>Name</b></td><td><b>Colour</b></td><td><b>Repeat</b></td><td><b>Maps</b></td><td><b>Applies to</b></td><td><b>SAR/m²</b></td><td><b>Licence</b></td><td><b>Status</b></td></tr>' +
  D.materials.map(m => `<tr><td class="code">${esc(m.code)}</td><td>${esc(m.name_en)}<div class="ar">${esc(m.name_ar)}</div></td>
  <td><span style="display:inline-block;width:18px;height:18px;border-radius:4px;vertical-align:middle;background:${esc(m.base_colour_hex)}"></span> ${esc(m.base_colour_hex)}</td>
  <td>${m.repeat_m} m</td><td>${esc(m.texture_res)}</td><td class="chips">${m.applies_to.map(a => `<span>${esc(a)}</span>`).join('')}</td>
  <td>${m.price_sar_m2}${m.price_estimated ? '*' : ''}</td><td>${esc(m.licence)}</td><td><span class="badge ${m.status}">${m.status}</span></td></tr>`).join('') +
  '</table><p class="sub">* estimated price</p>';
document.querySelectorAll('.tab').forEach(t => t.onclick = () => {
  document.querySelectorAll('.tab').forEach(x => x.classList.toggle('on', x === t));
  const m = t.dataset.t === 'mats'; $('#grid').style.display = $('#bar').style.display = m ? 'none' : ''; $('#mats').style.display = m ? '' : 'none';
});
render();
</script>
</body>
</html>
"""
out = os.path.join(ROOT, "index.html")
open(out, "w", encoding="utf-8").write(PAGE.replace("__PUBLIC__", PUBLIC).replace("__DATA__", data))
print("wrote", out, len(items), "items", len(mats), "materials")
