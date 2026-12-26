"""Save every style sofa under its site-style name.
Usage: python3 -I tools/export_style_sofas.py
Reads catalogue/specs/batch_2[234]_style_sofas.json and the built items, and writes
  sofas_by_style/<style_id>.glb            web model (copy of <CODE>_web.glb, < 1 MB)
  sofas_by_style/<style_id>.png            thumbnail
  sofas_by_style/<style_id>_colourways.jpg colourway strip (10 colours)
  sofas_by_style/index.json                style -> code, names, family, dims, price, colourways
  sofas_by_style/README.md                 the same as a table
Only items that are built (meta.json present) and not rejected by QA are exported."""
import json, os, glob, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "sofas_by_style"); os.makedirs(OUT, exist_ok=True)
TAX = json.load(open(os.path.join(ROOT, "catalogue", "site_taxonomy.json")))
ORDER = [s["id"] for f in TAX["families"] for g in f["groups"] for s in g["styles"]]
idx, missing = {}, []
for sp in sorted(glob.glob(os.path.join(ROOT, "catalogue", "specs", "batch_2[234]_style_sofas.json"))):
    for S in json.load(open(sp))["items"]:
        c = S["code"]; d = os.path.join(ROOT, "library", S["section"], "SOF", c)
        mp, qp = os.path.join(d, "meta.json"), os.path.join(ROOT, "reports", "qa", f"{c}.json")
        if not os.path.exists(mp) or not os.path.exists(qp) or not json.load(open(qp))["pass"]:
            missing.append(S["site_style"]); continue
        meta = json.load(open(mp)); st = S["site_style"]
        shutil.copyfile(os.path.join(d, f"{c}_web.glb"), os.path.join(OUT, f"{st}.glb"))
        shutil.copyfile(os.path.join(d, f"{c}_thumb.png"), os.path.join(OUT, f"{st}.png"))
        if os.path.exists(os.path.join(d, f"{c}_colourways.jpg")):
            shutil.copyfile(os.path.join(d, f"{c}_colourways.jpg"), os.path.join(OUT, f"{st}_colourways.jpg"))
        idx[st] = {"code": c, "name_en": S["name_en"], "name_ar": S["name_ar"], "site_family": S["site_family"],
                   "site_group": S["site_group"], "library_styles": S["styles"], "dims_m": meta["dims_m"],
                   "seat_height_m": meta.get("seat_height_m"), "price_sar": S["price_sar"], "price_estimated": True,
                   "glb": f"sofas_by_style/{st}.glb", "thumb": f"sofas_by_style/{st}.png",
                   "colourways": [{"material": m["material"], "colour": m.get("colour"), "image": m["image"]} for m in meta.get("colourways", [])]}
idx = {k: idx[k] for k in ORDER if k in idx}
json.dump(idx, open(os.path.join(OUT, "index.json"), "w"), indent=1, ensure_ascii=False)
L = ["# Style sofas / كنبة لكل ستايل", "", f"{len(idx)} of {len(ORDER)} site styles exported. Each file is named after its site style; the catalogue code is in the table.", "",
     "| Site style | Code | Name | Family | W x D x H (m) | Price SAR (est.) | Colourways |", "|---|---|---|---|---|---|---|"]
for k, v in idx.items():
    L.append(f"| `{k}` | {v['code']} | {v['name_en']} / {v['name_ar']} | {v['site_family']} | {' x '.join(f'{x:.2f}' for x in v['dims_m'])} | {v['price_sar']:,} | {len(v['colourways'])} |")
open(os.path.join(OUT, "README.md"), "w").write("\n".join(L) + "\n")
print("exported", len(idx), "missing", len(missing), missing[:10])
