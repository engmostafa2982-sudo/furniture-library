"""Write catalogue/STYLE_GUIDE.md (Arabic and English) from catalogue/style_guide.json.
Usage: python3 -I tools/make_style_guide.py [library root]"""
import json, os, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GG = json.load(open(os.path.join(ROOT, "catalogue", "style_guide.json")))
M = {m["code"]: m for m in json.load(open(os.path.join(ROOT, "catalogue", "materials.json")))}
I = {i["code"]: i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json")))}
mat = lambda codes, ar=False: "; ".join(f"{(M[c]['name_ar'] if ar else M[c]['name_en'])} (`{c}`)" for c in codes)
L = ["# Style guide / دليل الستايل", "",
     "Generated from `catalogue/style_guide.json` by `tools/make_style_guide.py`. Edit the JSON, not this file.",
     "اتعمل أوتوماتيك من `catalogue/style_guide.json`. التعديل يتعمل في ملف الـJSON مش هنا.", "",
     GG["_about"]["en"], "", GG["_about"]["ar"], "", "## General rules", ""]
L += [f"* {v}" for v in GG["rules"].values()]
L += ["", "Style boards (palette and sample pieces): `reports/styles/<style>.png`.", ""]
for s, g in GG["styles"].items():
    L += [f"## {g['name_en']} / {g['name_ar']}", "", f"![{g['name_en']}](../reports/styles/{s}.png)", "",
          g["intent_en"], "", f"**{g['intent_ar']}**", "",
          f"**Colours:** {g['colours']['words_en']}  ", f"**الألوان:** {g['colours']['words_ar']}", "",
          "| | English | عربي |", "|---|---|---|",
          f"| Core materials / الخامات الأساسية | {mat(g['materials']['core'])} | {mat(g['materials']['core'], True)} |",
          f"| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | {mat(g['materials']['accent'])} | {mat(g['materials']['accent'], True)} |",
          f"| Avoid / ممنوع | {mat(g['materials']['avoid'])} | {mat(g['materials']['avoid'], True)} |", "",
          "**Forms / الأشكال**", ""]
    L += [f"* {e}  \n  {a}" for e, a in zip(g["forms_en"], g["forms_ar"])]
    L += ["", "**Never / ممنوع خالص**", ""]
    L += [f"* {e}  \n  {a}" for e, a in zip(g["never_en"], g["never_ar"])]
    L += ["", f"**Boundary / الحد الفاصل:** {g['boundary_en']}  ", g["boundary_ar"], "",
          "**Reference pieces / قطع مرجعية:** " + ", ".join(f"`{c}` {I[c]['name_en']}" for c in g["examples"]), ""]
if GG.get("exceptions"):
    L += ["## Exceptions", ""] + [f"* `{c}`: {r}" for c, r in GG["exceptions"].items()] + [""]
open(os.path.join(ROOT, "catalogue", "STYLE_GUIDE.md"), "w").write("\n".join(L))
print("wrote catalogue/STYLE_GUIDE.md")
