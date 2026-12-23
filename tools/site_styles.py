"""Site taxonomy (catalogue/site_taxonomy.json: 8 families, 28 groups, 101 styles) against the library.

A piece serves a group when one of its styles is in the group's library_styles and every part has a
finish the group does not avoid. 'Designed' = its primary style is one of them; 'borrowed' = only a
secondary style is. Each of the group's styles then picks per part: its 'prefer' finishes first, then
the group's core, accent, then any finish the group allows.
Writes catalogue/site_check.json, site_styles.html (guide), site_matrix.html and catalogue/site_matrix.xlsx.
Usage: python3 -I tools/site_styles.py [library root]"""
import json, os, sys, glob, html, datetime
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = lambda *p: os.path.join(ROOT, *p)
T = json.load(open(C("catalogue", "site_taxonomy.json")))
K = json.load(open(C("catalogue", "room_kits.json")))
LG = json.load(open(C("catalogue", "style_guide.json")))["styles"]
M = {m["code"]: m for m in json.load(open(C("catalogue", "materials.json")))}
SRC = json.load(open(C("catalogue", "materials_src.json")))
items = [i for i in json.load(open(C("catalogue", "items.json"))) if i["status"] != "rejected"]
SKIP = {"MAT-LGT-BLB-001", "original"}
GROUPS = [(f, g) for f in T["families"] for g in f["groups"]]
e = html.escape


def pick(i, order, avoid):
    res = {}
    for slot, d in i["default_materials"].items():
        if d in SKIP or not str(d).startswith("MAT-"): res[slot] = d; continue
        opts = [d] + [o for o in (i["parts"].get(slot) or []) if o != d]
        ch = next((o for pref in order for o in opts if o == pref), None) or next((o for o in opts if o not in avoid), None)
        if not ch: return None
        res[slot] = ch
    return res


check = {"groups": {}, "items": {}}
for f, g in GROUPS:
    lib, av = set(g["library_styles"]), set(g["materials"]["avoid"])
    gorder = g["materials"]["core"] + g["materials"]["accent"]
    d, b = [], []
    for i in items:
        if not lib & set(i["styles"]): continue
        base = pick(i, gorder, av)
        if base is None: continue
        var = {}
        for s in g["styles"]:
            r = pick(i, [p for p in s["prefer"] if p not in av] + gorder, av)
            diff = {k: v for k, v in r.items() if base.get(k) != v}
            if diff: var[s["id"]] = diff
        check["items"].setdefault(i["code"], {})[g["id"]] = {"finishes": base, **({"styles": var} if var else {})}
        (d if i["styles"][0] in lib else b).append(i["code"])
    check["groups"][g["id"]] = {"designed": d, "borrowed": b}
json.dump(check, open(C("catalogue", "site_check.json"), "w"), indent=0, ensure_ascii=False)

# ---- matrix
ROOMS = list(K["market_weight"]["rooms"]); IT = {i["code"]: i for i in items}
ST = {"done": ("تم", "#9fd89a"), "partial": ("جزئي", "#f3e08a"), "borrowed": ("مستعار", "#f6c08f"), "base": ("أساس بس", "#b9d3ee"), "missing": ("ناقص", "#ef9a9a")}
RANK = ["direct", "near", "base", "none"]
LEVEL = {g["id"]: min((s["fit"] for s in g["styles"]), key=RANK.index) for f, g in GROUPS}   # best fit among the group's styles
FIT = {"direct": ("مباشر", "#2e7d32"), "near": ("قريب", "#7cb342"), "base": ("أساس بس", "#f9a825"), "none": ("مش متغطي", "#c62828")}
rows = []
for r in ROOMS:
    for c in K["rooms"][r]["categories"]:
        row = {"room": r, "room_ar": K["rooms"][r]["name_ar"], "name_ar": c["name_ar"], "name_en": c["name_en"], "tier": c["tier"], "min": c["min"], "cells": {}}
        for f, g in GROUPS:
            ok = lambda code: r in IT[code]["rooms"] and IT[code]["type"] in c["types"]
            dd = [x for x in check["groups"][g["id"]]["designed"] if ok(x)]; bb = [x for x in check["groups"][g["id"]]["borrowed"] if ok(x)]
            st = "done" if len(dd) >= c["min"] else "partial" if dd else "borrowed" if bb else "missing"
            if LEVEL[g["id"]] in ("base", "none") and st != "missing": st = "base"   # furniture exists, signature pieces/materials do not
            row["cells"][g["id"]] = (st, dd, bb)
        rows.append(row)
summ = {g["id"]: {k: sum(1 for x in rows if x["cells"][g["id"]][0] == k) for k in ST} for f, g in GROUPS}
fitc = {k: sum(1 for f, g in GROUPS for s in g["styles"] if s["fit"] == k) for k in FIT}
TIER = {"core": "أساسي", "complete": "استكمال", "finish": "لمسات"}
today = datetime.date.today().isoformat()
try:
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill, Font, Alignment
    from openpyxl.comments import Comment
    wb = Workbook(); ws = wb.active; ws.title = "مصفوفة المجموعات"; ws.sheet_view.rightToLeft = True
    ws.append(["", "", "", ""] + [f["name_ar"] for f, g in GROUPS]); ws.append(["الأوضة", "القطعة", "المستوى", "الحد الأدنى"] + [g["name_ar"] for f, g in GROUPS])
    for row in ws[1:2]:
        for cell in row: cell.font = Font(bold=True); cell.alignment = Alignment(horizontal="center", wrap_text=True, text_rotation=0)
    for x in rows:
        ws.append([x["room_ar"], x["name_ar"], TIER[x["tier"]], x["min"]] + [f'{ST[x["cells"][g["id"]][0]][0]} {len(x["cells"][g["id"]][1])}' for f, g in GROUPS])
        for j, (f, g) in enumerate(GROUPS):
            st, dd, bb = x["cells"][g["id"]]; cell = ws.cell(row=ws.max_row, column=5 + j)
            cell.fill = PatternFill("solid", fgColor=ST[st][1][1:]); cell.alignment = Alignment(horizontal="center")
            txt = "\n".join([f"{k} {IT[k]['name_ar']}" for k in dd] + [f"(مستعار) {k} {IT[k]['name_ar']}" for k in bb])
            if txt: cell.comment = Comment(txt[:1500], "library")
    ws.column_dimensions["A"].width = 14; ws.column_dimensions["B"].width = 26
    from openpyxl.utils import get_column_letter
    for j in range(len(GROUPS)): ws.column_dimensions[get_column_letter(5 + j)].width = 11
    ws.freeze_panes = "E3"
    w2 = wb.create_sheet("الـ101 ستايل"); w2.sheet_view.rightToLeft = True
    w2.append(["العائلة", "المجموعة", "الستايل", "Style", "التغطية", "ستايل المكتبة الأقرب", "الفرق جوه المجموعة", "قطع متصممة للمجموعة", "ناقص المجموعة"])
    for f, g in GROUPS:
        for s in g["styles"]:
            w2.append([f["name_ar"], g["name_ar"], s["name_ar"], s["name_en"], FIT[s["fit"]][0], LG[s["maps_to"]]["name_ar"] if s["maps_to"] else "",
                       s["shift_ar"], len(check["groups"][g["id"]]["designed"]), g["needs_ar"]])
            w2.cell(row=w2.max_row, column=5).fill = PatternFill("solid", fgColor=FIT[s["fit"]][1][1:]); w2.cell(row=w2.max_row, column=5).font = Font(color="FFFFFF", bold=True)
    for col, wd in zip("ABCDEFGHI", [14, 18, 18, 20, 12, 16, 50, 12, 50]): w2.column_dimensions[col].width = wd
    w3 = wb.create_sheet("ملخص"); w3.sheet_view.rightToLeft = True
    w3.append(["العائلة", "المجموعة", "أحسن تغطية", "ستايلات المكتبة", "قطع متصممة", "مستعارة"] + [v[0] for v in ST.values()])
    for f, g in GROUPS:
        w3.append([f["name_ar"], g["name_ar"], FIT[LEVEL[g["id"]]][0], "، ".join(LG[s]["name_ar"] for s in g["library_styles"]), len(check["groups"][g["id"]]["designed"]), len(check["groups"][g["id"]]["borrowed"])] + [summ[g["id"]][k] for k in ST])
    for col, wd in zip("ABCDEF", [14, 20, 12, 40, 12, 12]): w3.column_dimensions[col].width = wd
    wb.save(C("catalogue", "site_matrix.xlsx"))
except ImportError:
    pass
links = '<a href="index.html">الكتالوج</a> · <a href="site_styles.html">دليل ستايلات الموقع</a> · <a href="site_matrix.html">مصفوفة المجموعات</a> · <a href="style_guide.html">دليل ستايلات المكتبة</a> · <a href="matrix.html">مصفوفة المكتبة</a> · <a href="catalogue/site_matrix.xlsx">Excel</a>'
CSS = 'body{font-family:"Segoe UI",Tahoma,sans-serif;margin:24px;color:#222;background:#f6f4ef;line-height:1.55}small{color:#777}a{color:#1a5fb4}'
hdr1 = "".join(f'<th colspan="{len(f["groups"])}" class="fam">{e(f["name_ar"])}</th>' for f in T["families"])
hdr2 = "".join(f'<th class="g">{e(g["name_ar"])}</th>' for f, g in GROUPS)
sumr = "".join(f'<td style="background:{ST["done"][1] if summ[g["id"]]["done"] > 90 else ST["partial"][1] if summ[g["id"]]["done"] > 40 else ST["missing"][1]}"><b>{summ[g["id"]]["done"]}</b></td>' for f, g in GROUPS)
body = []
for x in rows:
    tds = "".join(f'<td style="background:{ST[x["cells"][g["id"]][0]][1]}" title="{e(chr(10).join([k + " " + IT[k]["name_ar"] for k in x["cells"][g["id"]][1]] + ["(مستعار) " + k for k in x["cells"][g["id"]][2]]) or "مفيش")}">{len(x["cells"][g["id"]][1]) or ("م" if x["cells"][g["id"]][0] == "borrowed" else "")}</td>' for f, g in GROUPS)
    body.append(f'<tr data-room="{x["room"]}" data-tier="{x["tier"]}"><td>{e(x["room_ar"])}</td><td class="n">{e(x["name_ar"])}</td><td>{x["min"]}</td>{tds}</tr>')
ropts = "".join(f'<option value="{r}">{e(K["rooms"][r]["name_ar"])}</option>' for r in ROOMS)
open(C("site_matrix.html"), "w").write(f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>مصفوفة مجموعات الموقع</title><style>{CSS}
table{{border-collapse:collapse;background:#fff}}td,th{{border:1px solid #ccc;padding:3px 5px;text-align:center;font-size:12.5px}}th.g{{writing-mode:vertical-rl;transform:rotate(180deg);height:120px;font-weight:600}}
th.fam{{background:#e9e4d8}}td.n{{text-align:right;white-space:nowrap}}thead th{{position:sticky;top:0;background:#f4f2ee}}.k span{{display:inline-block;padding:2px 10px;margin-left:6px;border-radius:4px}}</style></head><body>
<h1>مصفوفة القطع × مجموعات ستايلات الموقع</h1><p>{links}</p>
<p>كل سطر قطعة لازمة في أوضة، وكل عمود مجموعة من الـ28. "أساس بس" (أزرق) = المجموعة مفيهاش ولا ستايل متغطي مباشر أو قريب: قطع المكتبة تنفع أساس، بس القطع والخامات المميزة للمجموعة لسه ماتعملتش، فماتتحسبش "تم". الرقم = عدد قطع المكتبة المتصممة اللي بتخدم المجموعة (ستايلها الأساسي من ستايلات المجموعة، وكل أجزائها ليها تشطيب مسموح في المجموعة). "م" = مستعار من ستايل فرعي للقطعة.
عدّي بالماوس على الخانة تشوف القطع. اتعملت {today} وبتتحدث مع كل دفعة.</p>
<p class="k">{"".join(f'<span style="background:{v[1]}">{v[0]}</span>' for v in ST.values())}</p>
<div>الأوضة <select id="r"><option value="">الكل</option>{ropts}</select> المستوى <select id="t"><option value="">الكل</option><option value="core">أساسي</option><option value="complete">استكمال</option><option value="finish">لمسات</option></select></div>
<table><thead><tr><th rowspan="2">الأوضة</th><th rowspan="2">القطعة</th><th rowspan="2">الحد</th>{hdr1}</tr><tr>{hdr2}</tr></thead>
<tbody><tr><td colspan="3"><b>تم من 128</b></td>{sumr}</tr>{"".join(body)}</tbody></table>
<script>const f=()=>{{const r=document.getElementById('r').value,t=document.getElementById('t').value;document.querySelectorAll('tbody tr[data-room]').forEach(tr=>tr.style.display=((!r||tr.dataset.room==r)&&(!t||tr.dataset.tier==t))?'':'none')}};
['r','t'].forEach(i=>document.getElementById(i).onchange=f);</script></body></html>""")

# ---- guide
SW = C("reports", "styles", "swatches"); os.makedirs(SW, exist_ok=True)


def swatch(c):
    p = os.path.join(SW, c + ".jpg")
    if not os.path.exists(p):
        m = M[c]; src = SRC.get(c, {}).get("src_dir", "")
        tex = glob.glob(os.path.join(ROOT, src, "*_Color.jpg")) if src and not (m.get("tintable") and m.get("base_colour_hex")) else []
        if tex:
            im = Image.open(sorted(tex)[0]).convert("RGB"); w = min(im.size); im = im.crop((0, 0, w // 2, w // 2)).resize((160, 160))
        else:
            im = Image.new("RGB", (160, 160), m.get("base_colour_hex") or "#888888")
        im.save(p, quality=85)
    return f"reports/styles/swatches/{c}.jpg"


def thumb(c):
    t = glob.glob(C("library", "*", "*", c, c + "_thumb.png")); return os.path.relpath(t[0], ROOT) if t else ""


sw = lambda codes, cls="": "".join(f'<img class="sw {cls}" src="{swatch(c)}" title="{e(M[c]["name_ar"])} / {e(M[c]["name_en"])}">' for c in codes)
TOP = ["sofa", "majlis_seating", "armchair", "bed", "dining_table", "dining_chair", "coffee_table", "sideboard", "console", "pendant", "floor_lamp", "rug", "vanity", "desk", "wardrobe", "nightstand"]
secs, nav = [], []
for f in T["families"]:
    nav.append(f'<a href="#{f["id"]}">{e(f["name_ar"])}</a>')
    gs = []
    for g in f["groups"]:
        d = check["groups"][g["id"]]["designed"]
        ex = sorted(d, key=lambda c: (g["library_styles"].index(IT[c]["styles"][0]), TOP.index(IT[c]["type"]) if IT[c]["type"] in TOP else 99, c))   # main library style first
        seen, pickx = set(), []
        for c in ex:
            if IT[c]["type"] not in seen: seen.add(IT[c]["type"]); pickx.append(c)
            if len(pickx) == 8: break
        exh = "".join(f'<figure><img src="{thumb(c)}"><figcaption>{e(IT[c]["name_ar"][:38])}<small>{c}</small></figcaption></figure>' for c in pickx) or '<p class="none">مفيش قطع في المكتبة للمجموعة دي لسه.</p>'
        st = "".join(f'<tr><td><b>{e(s["name_ar"])}</b><small>{e(s["name_en"])}</small></td><td><span class="fit" style="background:{FIT[s["fit"]][1]}">{FIT[s["fit"]][0]}</span>'
                     f'{"<small>" + e(LG[s["maps_to"]]["name_ar"]) + "</small>" if s["maps_to"] else ""}</td><td class="pal">{"".join(f"<i style=background:{h}></i>" for h in s["palette"])}</td>'
                     f'<td>{e(s["shift_ar"])}<small>{e(s["shift_en"])}</small></td><td>{sw(s["prefer"])}</td></tr>' for s in g["styles"])
        libs = "، ".join(LG[s]["name_ar"] for s in g["library_styles"]) or "مفيش"
        gs.append(f"""<div class="grp" id="{g["id"]}"><h3>{e(g["name_ar"])} <small>{e(g["name_en"])}</small></h3>
<p>{e(g["intent_ar"])}<small>{e(g["intent_en"])}</small></p>
<p class="meta"><b>ستايلات المكتبة اللي بتخدمها:</b> {libs} · <b>قطع متصممة:</b> {len(d)} · <b>مستعارة:</b> {len(check["groups"][g["id"]]["borrowed"])} · <b>تم من 128:</b> {summ[g["id"]]["done"]} · <b>أحسن تغطية:</b> <span class="fit" style="background:{FIT[LEVEL[g["id"]]][1]}">{FIT[LEVEL[g["id"]]][0]}</span></p>
<div class="mats"><span>أساسي</span>{sw(g["materials"]["core"])}<span>لمسات</span>{sw(g["materials"]["accent"], "acc")}<span>ممنوع</span>{sw(g["materials"]["avoid"], "no")}</div>
{f'<p class="need"><b>خامات ناقصة في المكتبة:</b> {e(g["needs_ar"])}<small>{e(g["needs_en"])}</small></p>' if g["needs_ar"] else ""}
<table class="st"><tr><th>الستايل</th><th>التغطية</th><th>الألوان</th><th>إيه اللي بيتغير جوه المجموعة</th><th>التشطيبات المفضلة</th></tr>{st}</table>
<div class="exs">{exh}</div></div>""")
    secs.append(f'<section id="{f["id"]}"><h2>{e(f["name_ar"])} <small>{e(f["name_en"])}</small></h2>{"".join(gs)}</section>')
fl = " · ".join(f'<span class="fit" style="background:{FIT[k][1]}">{FIT[k][0]}</span> {T["fit_levels"][k][0]}: <b>{fitc[k]}</b>' for k in FIT)
open(C("site_styles.html"), "w").write(f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>دليل ستايلات الموقع</title><style>{CSS}
section{{background:#fff;border-radius:14px;padding:18px 26px;margin:18px 0;max-width:1300px}}h2{{margin:0 0 8px}}.grp{{border-top:1px solid #e5e0d6;padding:12px 0}}h3{{margin:4px 0}}
p small,td small,figcaption small{{display:block;direction:ltr;text-align:right;font-size:11.5px}}.meta{{color:#444}}.sw{{width:38px;height:38px;object-fit:cover;border-radius:5px;margin:2px;border:1px solid #ddd;vertical-align:middle}}
.sw.acc{{outline:2px dashed #b08a3e;outline-offset:-2px}}.sw.no{{opacity:.5;outline:2px solid #c0392b;outline-offset:-2px}}.mats span{{font-weight:600;margin:0 10px 0 6px}}
.need{{background:#fbefe0;padding:6px 10px;border-radius:6px}}table.st{{border-collapse:collapse;width:100%;margin:8px 0}}.st td,.st th{{border-bottom:1px solid #eee;padding:5px 6px;text-align:right;vertical-align:top;font-size:13.5px}}
.fit{{color:#fff;padding:1px 8px;border-radius:10px;font-size:12px;white-space:nowrap}}.pal i{{display:inline-block;width:18px;height:22px}}.exs{{display:flex;flex-wrap:wrap;gap:8px}}
figure{{margin:0;width:118px;font-size:11.5px}}figure img{{width:118px;height:118px;object-fit:cover;border-radius:6px;background:#ddd}}.none{{color:#c62828}}nav a{{margin-left:12px}}</style></head><body>
<h1>دليل ستايلات موقع اركيفاي</h1><p>{links}</p><p>{e(T["_about"]["ar"])}</p><p>{fl}</p><nav>{"".join(nav)}</nav>{"".join(secs)}</body></html>""")
print("group done/128: " + ", ".join(f"{g['id']} {summ[g['id']]['done']}" for f, g in GROUPS))
print(f"site styles: {len(GROUPS)} groups, 101 styles; fit " + ", ".join(f"{k} {v}" for k, v in fitc.items()) +
      "; groups with >=1 designed piece: " + str(sum(1 for f, g in GROUPS if check["groups"][g["id"]]["designed"])))
