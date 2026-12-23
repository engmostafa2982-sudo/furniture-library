"""Visual style guide: style_guide.html (Arabic first, English underneath) and texture swatches
in reports/styles/swatches/. Built from catalogue/style_guide.json.
Usage: python3 -I tools/make_style_guide_html.py [library root]"""
import json, os, sys, glob, html
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GG = json.load(open(os.path.join(ROOT, "catalogue", "style_guide.json")))
M = {m["code"]: m for m in json.load(open(os.path.join(ROOT, "catalogue", "materials.json")))}
SRC = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))
I = {i["code"]: i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json")))}
SW = os.path.join(ROOT, "reports", "styles", "swatches"); os.makedirs(SW, exist_ok=True)
e = html.escape


def swatch(c):
    p = os.path.join(SW, c + ".jpg")
    if not os.path.exists(p):
        m = M[c]; src = SRC.get(c, {}).get("src_dir", "")
        tex = glob.glob(os.path.join(ROOT, src, "*_Color.jpg")) if src and not (m.get("tintable") and m.get("base_colour_hex")) else []
        if tex:
            im = Image.open(sorted(tex)[0]).convert("RGB"); w = min(im.size)
            im = im.crop((0, 0, w // 2, w // 2)).resize((160, 160))
        else:
            im = Image.new("RGB", (160, 160), m.get("base_colour_hex") or "#888888")
        im.save(p, quality=85)
    return f"reports/styles/swatches/{c}.jpg"


def thumb(c):
    t = glob.glob(os.path.join(ROOT, "library", "*", "*", c, c + "_thumb.png"))
    return os.path.relpath(t[0], ROOT) if t else ""


def mats(codes, cls):
    return "".join(f'<figure class="sw {cls}"><img src="{swatch(c)}"><figcaption>{e(M[c]["name_ar"])}<small>{e(M[c]["name_en"])}</small></figcaption></figure>' for c in codes)


secs, nav = [], []
for s, g in GG["styles"].items():
    nav.append(f'<a href="#{s}">{e(g["name_ar"])}</a>')
    cols = "".join(f'<span style="background:{c}"></span>' for c in g["colours"]["base"]) + '<i></i>' + \
           "".join(f'<span style="background:{c}"></span>' for c in g["colours"]["accent"])
    forms = "".join(f"<li>{e(a)}<small>{e(b)}</small></li>" for a, b in zip(g["forms_ar"], g["forms_en"]))
    never = "".join(f"<li>{e(a)}<small>{e(b)}</small></li>" for a, b in zip(g["never_ar"], g["never_en"]))
    ex = "".join(f'<figure class="ex"><img src="{thumb(c)}"><figcaption>{e(I[c]["name_ar"])}<small>{c}</small></figcaption></figure>' for c in g["examples"])
    secs.append(f"""<section id="{s}"><header><h2>{e(g["name_ar"])}</h2><span class="en">{e(g["name_en"])}</span></header>
<p class="intent">{e(g["intent_ar"])}</p><p class="intent en">{e(g["intent_en"])}</p>
<div class="pal">{cols}</div><p class="words">{e(g["colours"]["words_ar"])}</p>
<h3>الخامات الأساسية <small>Core materials</small></h3><div class="grid">{mats(g["materials"]["core"], "core")}</div>
<h3>لمسات (ربع القطعة بالكتير) <small>Accents, a quarter at most</small></h3><div class="grid">{mats(g["materials"]["accent"], "acc")}</div>
<h3>ممنوع <small>Avoid</small></h3><div class="grid">{mats(g["materials"]["avoid"], "no")}</div>
<div class="two"><div><h3>الأشكال <small>Forms</small></h3><ul>{forms}</ul></div>
<div><h3>ممنوع خالص <small>Never</small></h3><ul class="never">{never}</ul>
<h3>الحد الفاصل <small>Boundary</small></h3><p class="bd">{e(g["boundary_ar"])}<small>{e(g["boundary_en"])}</small></p></div></div>
<h3>قطع مرجعية من المكتبة <small>Reference pieces</small></h3><div class="exs">{ex}</div></section>""")
rules_ar = ["اللمسات ماتعديش ربع القطعة، والخامات الأساسية هي اللي شايلة الباقي.",
            "تفصيلة مميزة واحدة بس في كل قطعة (قوس، أو مشربية، أو كابتونيه، أو رجل محفورة).",
            "القطعة تتعلّم بستايل تاني بس لو مابتكسرش ممنوعاته.",
            "مقاسات سعودية: جلسة المجلس 2.4 م أو أكتر وواطية، والسفرة من 6 لـ10، والدولاب 2.4 م في النوم الرئيسية.",
            "لو الجزء له أكتر من تشطيب، القطعة بتنفع للستايل لو كل جزء فيها له تشطيب مسموح فيه، والفحص بيكتب التشطيب المناسب لكل ستايل."]
rules = "".join(f"<li>{e(a)}<small>{e(b)}</small></li>" for a, b in zip(rules_ar, GG["rules"].values()))
page = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>دليل الستايل</title><style>
body{{margin:0;font-family:"Noto Naskh Arabic","Segoe UI",Tahoma,sans-serif;background:#f6f4ef;color:#222;line-height:1.6}}
.top{{padding:28px 40px 10px}}h1{{margin:0;font-size:34px}}nav a{{margin-left:14px;color:#1a5fb4;text-decoration:none;font-size:17px}}
.rules{{max-width:1100px}}small{{display:block;color:#777;font-size:12.5px;direction:ltr;text-align:right}}h3 small,header small{{display:inline;margin-right:8px}}
section{{background:#fff;margin:22px 40px;padding:26px 34px;border-radius:14px;box-shadow:0 1px 4px #0001;max-width:1220px}}
header{{display:flex;align-items:baseline;gap:14px}}h2{{margin:0;font-size:30px}}.en{{color:#888;direction:ltr}}
.intent{{font-size:18px;margin:8px 0 0}}.intent.en{{font-size:14px;margin:2px 0 10px}}
.pal{{display:flex;gap:0;height:34px;margin:8px 0 4px;max-width:520px}}.pal span{{flex:1}}.pal i{{width:14px}}.words{{color:#555;margin:0 0 6px}}
h3{{margin:20px 0 8px;font-size:18px}}.grid{{display:flex;flex-wrap:wrap;gap:10px}}
.sw{{margin:0;width:104px;font-size:12px}}.sw img{{width:104px;height:70px;object-fit:cover;border-radius:6px;border:1px solid #ddd;display:block}}
.sw small{{font-size:10.5px}}.sw.no img{{opacity:.55;outline:3px solid #c0392b;outline-offset:-3px}}.sw.acc img{{outline:2px dashed #b08a3e;outline-offset:-2px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:30px}}ul{{margin:0;padding-right:20px}}li{{margin-bottom:6px}}.never li::marker{{content:"✕  ";color:#c0392b}}
.bd{{background:#f4efe4;padding:10px 14px;border-radius:8px;margin:0}}
.exs{{display:flex;flex-wrap:wrap;gap:10px}}.ex{{margin:0;width:140px;font-size:12.5px}}.ex img{{width:140px;height:140px;object-fit:cover;border-radius:8px;background:#ddd;display:block}}
</style></head><body><div class="top"><h1>دليل الستايل <small style="display:inline">Style guide</small></h1>
<p>القواعد اللي أي قطعة جديدة بتتصمم وتتراجع عليها. الإطار الأحمر = ممنوع، والمتقطع = لمسة بس. بيتعمل أوتوماتيك من catalogue/style_guide.json.
<a href="index.html">الكتالوج</a> · <a href="coverage.html">التغطية</a></p>
<nav>{"".join(nav)}</nav><h3>قواعد عامة <small>General rules</small></h3><ul class="rules">{rules}</ul></div>
{"".join(secs)}</body></html>"""
open(os.path.join(ROOT, "style_guide.html"), "w").write(page)
print("wrote style_guide.html")
