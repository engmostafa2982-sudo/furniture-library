"""One board per style: what the library holds for it, its material palette and sample pieces.
Writes reports/styles/<style>.png.  Usage: python3 -I tools/make_style_boards.py [root]"""
import json, os, sys, glob, collections
from PIL import Image, ImageDraw, ImageFont
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
it = [i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json"))) if i["status"] != "rejected"]
M = {x["code"]: x for x in json.load(open(os.path.join(ROOT, "catalogue", "materials.json")))}
SRC = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))
K = json.load(open(os.path.join(ROOT, "catalogue", "room_kits.json")))
NAMES = {"modern": "Modern", "warm_contemporary": "Warm contemporary", "modern_classic": "Modern classic",
         "modern_arabic": "Modern Arabic", "bohemian": "Bohemian", "scandinavian": "Scandinavian"}
FD = "/usr/share/fonts/truetype/dejavu/"
F = lambda n, b=False: ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf"), n)
SEC = {"furniture": 0, "sanitary": 1, "lighting": 2, "textiles": 3, "architectural": 4, "decor": 5}
TH, COLS, ROWS = 250, 8, 4
for s, title in NAMES.items():
    own = [i for i in it if i["styles"][0] == s]; adopt = [i for i in it if s in i["styles"][1:]]
    # sample: one per type, furniture first, then fill
    own.sort(key=lambda i: (SEC.get(i["section"], 9), i["status"] != "approved", i["type"], i["code"]))
    pick, seen = [], set()
    for i in own:
        if i["type"] not in seen: pick.append(i); seen.add(i["type"])
    pick = pick[:COLS * ROWS]
    W, H0 = COLS * TH, 300
    im = Image.new("RGB", (W, H0 + ROWS * (TH + 36)), (250, 249, 246)); d = ImageDraw.Draw(im)
    d.text((30, 22), title, fill=(20, 20, 20), font=F(44, True))
    d.text((30, 80), f"{len(own)} pieces designed in this style  ·  {len(adopt)} more from other styles that also suit it",
           fill=(70, 70, 70), font=F(22))
    rc = collections.Counter(r for i in own for r in i["rooms"])
    d.text((30, 115), "Designed pieces by room:  " + "   ".join(f"{r.replace('_', ' ')} {rc.get(r, 0)}" for r in K["market_weight"]["rooms"]),
           fill=(70, 70, 70), font=F(18))
    mc = collections.Counter(v for i in own for v in i["default_materials"].values() if v in M and M[v]["type"] != "light")
    x = 30
    d.text((30, 152), "Material palette (most used):", fill=(70, 70, 70), font=F(18))
    for k, n in [kv for kv in mc.most_common(20) if "bulb" not in M[kv[0]]["name_en"].lower()][:10]:
        hexc = M[k].get("base_colour_hex") or "#888888"
        sw = Image.new("RGB", (150, 70), hexc)
        src = SRC.get(k, {}).get("src_dir", "")
        tex = glob.glob(os.path.join(ROOT, src, "*_Color.jpg")) if src and not (M[k].get("tintable") and M[k].get("base_colour_hex")) else []
        if tex:
            try: t = Image.open(sorted(tex)[0]).convert("RGB"); t = t.resize((150, 150)); sw = t.crop((0, 40, 150, 110))
            except Exception: pass
        im.paste(sw, (x, 180)); d.rectangle([x, 180, x + 149, 249], outline=(180, 180, 180))
        nm = M[k]["name_en"].split(",")[0]
        d.text((x, 254), nm[:21], fill=(40, 40, 40), font=F(13)); d.text((x, 270), nm[21:42], fill=(40, 40, 40), font=F(13))
        x += 160
    for j, i in enumerate(pick):
        t = glob.glob(os.path.join(ROOT, "library", "*", "*", i["code"], i["code"] + "_thumb.png"))
        X, Y = (j % COLS) * TH, H0 + (j // COLS) * (TH + 36)
        if t:
            th = Image.open(t[0]).convert("RGB"); th.thumbnail((TH - 6, TH - 6)); im.paste(th, (X + 3, Y))
        d.text((X + 6, Y + TH - 2), i["name_en"][:30], fill=(30, 30, 30), font=F(13))
        d.text((X + 6, Y + TH + 14), i["code"], fill=(120, 120, 120), font=F(12))
    im.save(os.path.join(ROOT, "reports", "styles", f"{s}.png"))
    print(s, len(own), len(adopt), len(pick))
