"""Piece x style matrix: for every category of every room kit, and every style, is it done?
  done (تم)        designed-in-style pieces >= the kit minimum
  partial (جزئي)   at least one designed piece, fewer than the minimum
  borrowed (مستعار) none designed for the style, but pieces from other styles are tagged for it
  missing (ناقص)   nothing
"Designed" = the style is the piece's first (primary) style. Uses the reviewed room tags.
Writes matrix.html (linked from the catalogue), catalogue/matrix.csv and catalogue/matrix.xlsx.
Usage: python3 -I tools/make_matrix.py [library root]"""
import json, os, sys, csv, html, datetime
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = json.load(open(os.path.join(ROOT, "catalogue", "room_kits.json")))
G = json.load(open(os.path.join(ROOT, "catalogue", "style_guide.json")))["styles"]
it = [i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json"))) if i["status"] != "rejected"]
ROOMS = list(K["market_weight"]["rooms"]); STY = list(K["market_weight"]["styles"])
TIER = {"core": "أساسي", "complete": "استكمال", "finish": "لمسات"}
ST = {"done": ("تم", "#9fd89a"), "partial": ("جزئي", "#f3e08a"), "borrowed": ("مستعار", "#f6c08f"), "missing": ("ناقص", "#ef9a9a")}
rows = []
for r in ROOMS:
    for c in K["rooms"][r]["categories"]:
        row = {"room": r, "room_ar": K["rooms"][r]["name_ar"], "cat": c["id"], "name_ar": c["name_ar"], "name_en": c["name_en"],
               "tier": c["tier"], "min": c["min"], "cells": {}}
        for s in STY:
            pool = [i for i in it if r in i["rooms"] and i["type"] in c["types"]]
            d = [i for i in pool if i["styles"][0] == s]; a = [i for i in pool if s in i["styles"][1:]]
            st = "done" if len(d) >= c["min"] else "partial" if d else "borrowed" if a else "missing"
            row["cells"][s] = {"status": st, "designed": [i["code"] for i in d], "borrowed": [i["code"] for i in a],
                               "names": {i["code"]: i["name_ar"] for i in d + a}}
        rows.append(row)
# summary
summ = {s: {k: sum(1 for x in rows if x["cells"][s]["status"] == k) for k in ST} for s in STY}
today = datetime.date.today().isoformat()
# csv
with open(os.path.join(ROOT, "catalogue", "matrix.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["room", "category", "category_ar", "tier", "min"] + [f"{s}_{k}" for s in STY for k in ("status", "designed", "borrowed")])
    for x in rows:
        w.writerow([x["room"], x["cat"], x["name_ar"], x["tier"], x["min"]] +
                   [v for s in STY for v in (x["cells"][s]["status"], " ".join(x["cells"][s]["designed"]), " ".join(x["cells"][s]["borrowed"]))])
# xlsx
try:
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill, Font, Alignment
    from openpyxl.comments import Comment
    wb = Workbook(); ws = wb.active; ws.title = "المصفوفة"; ws.sheet_view.rightToLeft = True
    head = ["الأوضة", "القطعة", "Piece", "المستوى", "الحد الأدنى"] + [G[s]["name_ar"] for s in STY]
    ws.append(head)
    for cell in ws[1]: cell.font = Font(bold=True); cell.alignment = Alignment(horizontal="center", wrap_text=True)
    for x in rows:
        vals = [x["room_ar"], x["name_ar"], x["name_en"], TIER[x["tier"]], x["min"]]
        for s in STY:
            cl = x["cells"][s]; vals.append(f'{ST[cl["status"]][0]}  {len(cl["designed"])}' + (f' و{len(cl["borrowed"])} مستعار' if cl["borrowed"] else ""))
        ws.append(vals)
        for j, s in enumerate(STY):
            cl = x["cells"][s]; c = ws.cell(row=ws.max_row, column=6 + j)
            c.fill = PatternFill("solid", fgColor=ST[cl["status"]][1][1:]); c.alignment = Alignment(horizontal="center")
            txt = "\n".join([f"{k} {cl['names'][k]}" for k in cl["designed"]] + [f"(مستعار) {k} {cl['names'][k]}" for k in cl["borrowed"]])
            if txt: c.comment = Comment(txt[:2000], "library")
    for col, wd in zip("ABCDEFGHIJK", [16, 26, 30, 10, 10, 14, 14, 14, 14, 14, 14]): ws.column_dimensions[col].width = wd
    ws.freeze_panes = "F2"
    w2 = wb.create_sheet("القطع"); w2.sheet_view.rightToLeft = True
    w2.append(["الكود", "الاسم", "النوع", "الستايل الأساسي", "ستايلات تانية", "الأوض", "الحالة"])
    for i in sorted(it, key=lambda i: (i["styles"][0], i["type"], i["code"])):
        w2.append([i["code"], i["name_ar"], i["type"], G[i["styles"][0]]["name_ar"], "، ".join(G[s]["name_ar"] for s in i["styles"][1:]),
                   "، ".join(K["rooms"][r]["name_ar"] for r in i["rooms"]), i["status"]])
    for col, wd in zip("ABCDEFG", [18, 44, 16, 16, 30, 40, 12]): w2.column_dimensions[col].width = wd
    w3 = wb.create_sheet("ملخص"); w3.sheet_view.rightToLeft = True
    w3.append(["الستايل"] + [v[0] for v in ST.values()])
    for s in STY: w3.append([G[s]["name_ar"]] + [summ[s][k] for k in ST])
    wb.save(os.path.join(ROOT, "catalogue", "matrix.xlsx"))
except ImportError:
    pass
# html
e = html.escape
sumrow = "".join(f'<tr><th>{e(G[s]["name_ar"])}</th>' + "".join(f'<td style="background:{ST[k][1]}">{summ[s][k]}</td>' for k in ST) + "</tr>" for s in STY)
body = []
for x in rows:
    tds = []
    for s in STY:
        cl = x["cells"][s]; lab, col = ST[cl["status"]]
        tip = "&#10;".join([e(f"{k} {cl['names'][k]}") for k in cl["designed"]] + [e(f"(مستعار) {k} {cl['names'][k]}") for k in cl["borrowed"]]) or "مفيش"
        extra = f'<small>و{len(cl["borrowed"])} مستعار</small>' if cl["borrowed"] else ""
        tds.append(f'<td class="{cl["status"]}" style="background:{col}" title="{tip}"><b>{lab}</b> {len(cl["designed"])}{extra}</td>')
    body.append(f'<tr data-room="{x["room"]}" data-tier="{x["tier"]}"><td>{e(x["room_ar"])}</td><td>{e(x["name_ar"])}<small>{e(x["name_en"])}</small></td>'
                f'<td>{TIER[x["tier"]]}</td><td>{x["min"]}</td>{"".join(tds)}</tr>')
ropts = "".join(f'<option value="{r}">{e(K["rooms"][r]["name_ar"])}</option>' for r in ROOMS)
page = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>مصفوفة القطع والستايلات</title><style>
body{{font-family:"Segoe UI",Tahoma,sans-serif;margin:24px;color:#222}}table{{border-collapse:collapse}}td,th{{border:1px solid #ccc;padding:5px 9px;text-align:center}}
td small{{display:block;color:#555;font-size:11px}}thead th{{position:sticky;top:0;background:#f4f2ee}}tbody td:nth-child(2){{text-align:right}}
.f{{margin:10px 0}}select,label{{margin-left:12px;font-size:15px}}.note{{color:#555;max-width:1000px;line-height:1.6}}</style></head><body>
<h1>مصفوفة القطع والستايلات</h1>
<p class="note">كل سطر قطعة لازمة في أوضة (من القائمة الإلزامية)، وكل عمود ستايل. <b>تم</b> = عندنا قطع متصممة للستايل قد الحد الأدنى أو أكتر. <b>جزئي</b> = في قطعة متصممة بس أقل من الحد الأدنى.
<b>مستعار</b> = مفيش قطعة متصممة للستايل، بس في قطع من ستايلات تانية بتنفع معاه. <b>ناقص</b> = مفيش حاجة. الرقم = عدد القطع المتصممة للستايل.
عدّي بالماوس على أي خانة تشوف أكواد القطع. اتعملت {today} وبتتحدث مع كل دفعة.
<a href="index.html">الكتالوج</a> · <a href="coverage.html">التغطية</a> · <a href="style_guide.html">دليل الستايل</a> · <a href="catalogue/matrix.xlsx">تحميل Excel</a></p>
<table><tr><th>الستايل</th>{"".join(f"<th>{v[0]}</th>" for v in ST.values())}</tr>{sumrow}</table>
<div class="f">الأوضة <select id="r"><option value="">الكل</option>{ropts}</select>
المستوى <select id="t"><option value="">الكل</option><option value="core">أساسي</option><option value="complete">استكمال</option><option value="finish">لمسات</option></select>
<label><input type="checkbox" id="g"> الناقص بس</label></div>
<table id="m"><thead><tr><th>الأوضة</th><th>القطعة</th><th>المستوى</th><th>الحد الأدنى</th>{"".join(f"<th>{e(G[s]['name_ar'])}</th>" for s in STY)}</tr></thead>
<tbody>{"".join(body)}</tbody></table>
<script>
const f=()=>{{const r=document.getElementById('r').value,t=document.getElementById('t').value,g=document.getElementById('g').checked;
document.querySelectorAll('#m tbody tr').forEach(tr=>{{let ok=(!r||tr.dataset.room==r)&&(!t||tr.dataset.tier==t);
if(g)ok=ok&&[...tr.querySelectorAll('td')].some(td=>td.className&&td.className!='done');tr.style.display=ok?'':'none';}});}};
['r','t','g'].forEach(i=>document.getElementById(i).onchange=f);
</script></body></html>"""
open(os.path.join(ROOT, "matrix.html"), "w").write(page)
print("matrix: " + ", ".join(f"{s} {summ[s]['done']}/{len(rows)} done" for s in STY))
