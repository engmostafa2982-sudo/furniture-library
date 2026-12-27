"""Assemble catalogue/items.{json,csv} and catalogue/materials.{json,csv}.
Status rule: QA FAIL -> rejected; QA PASS + visual review 'meets_bar' -> approved;
QA PASS otherwise -> needs_review. Items never enter as approved without passing QA.
Usage: python3 -I tools/make_catalogue.py catalogue/specs/*.json"""
import json, csv, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import subprocess
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "retag_rooms.py"), ROOT], check=True)   # refresh extra rooms first
_rt = os.path.join(ROOT, "catalogue", "room_retag.json")             # extra rooms from tools/retag_rooms.py
RETAG = json.load(open(_rt))["items"] if os.path.exists(_rt) else {}
_tg = os.path.join(ROOT, "catalogue", "item_tags.json")             # per-item reviewed rooms/styles (tools/build_item_tags.py)
TAGS = json.load(open(_tg))["items"] if os.path.exists(_tg) else {}
reviews = {}
for p in glob.glob(os.path.join(ROOT, "catalogue", "reviews", "*.json")):
    reviews.update(json.load(open(p)))
rows = []
for sp in (sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'catalogue', 'specs', '*.json')))):
    for S in json.load(open(sp))["items"]:
        code = S["code"]; TYPE = code.split("-")[0]
        d = os.path.join(ROOT, "library", S["section"], TYPE, code)
        mp, qp = os.path.join(d, "meta.json"), os.path.join(ROOT, "reports", "qa", f"{code}.json")
        if not os.path.exists(mp): continue
        meta = json.load(open(mp)); qa = json.load(open(qp)) if os.path.exists(qp) else {"pass": False, "checks": []}
        rv = reviews.get(code, {})
        flags = qa.get("review_flags", [])
        status = "rejected" if not qa["pass"] else ("approved" if rv.get("meets_bar") and not flags else "needs_review")
        W, D_, H = meta["dims_m"]
        rows.append({
            "code": code, "type": S["type"], "section": S["section"], "form_family": S["form_family"],
            "name_en": S["name_en"], "name_ar": S["name_ar"],
            "styles": TAGS[code]["styles"] if code in TAGS else S["styles"],
            "rooms": TAGS[code]["rooms"] if code in TAGS else S["rooms"] + [r for r in RETAG.get(code, {}).get("add", []) if r not in S["rooms"]],
            "width_m": round(W, 3), "depth_m": round(D_, 3), "height_m": round(H, 3),
            "seat_height_m": meta.get("seat_height_m"), "seats": S.get("seats"),
            "clearance_m": S["clearance"],
            "parts": {k: v for k, v in S["slots"].items()},
            "default_materials": S["default_materials"],
            "price_tier": S["price_tier"], "price_sar": S["price_sar"], "price_estimated": S.get("price_est", True),
            "spec_en": S["spec_en"], "spec_ar": S["spec_ar"],
            "source": meta["licence"]["source"], "source_url": meta["licence"].get("source_url"),
            "author": meta["licence"].get("author"), "licence": meta["licence"]["licence"],
            "licence_url": meta["licence"].get("licence_url"),
            "files": meta["files"], "web_glb_bytes": meta["web_bytes"],
            "tris_full": meta["full_tris"], "tris_web": meta["web_tris"],
            "qa_pass": qa["pass"], "qa_review_flags": flags, "qa_failed_checks": [c["check"] for c in qa["checks"] if not c["pass"]],
            "photoreal_review": rv.get("note", "not yet reviewed"),
            **({"site_style": S["site_style"], "site_family": S.get("site_family"), "site_group": S.get("site_group")} if S.get("site_style") else {}),
            **({"colourways": [{"material": c["material"], "colour": c.get("colour"), "name_en": c.get("name_en"), "name_ar": c.get("name_ar"),
                                "image": c["image"]} for c in meta["colourways"]]} if meta.get("colourways") else {}),
            "status": status})
os.makedirs(os.path.join(ROOT, "catalogue"), exist_ok=True)
json.dump(rows, open(os.path.join(ROOT, "catalogue", "items.json"), "w"), indent=1, ensure_ascii=False)
flat = []
for r in rows:
    f = dict(r)
    for k in ("styles", "rooms"): f[k] = "|".join(r[k])
    f["clearance_m"] = ";".join(f"{k}={v}" for k, v in r["clearance_m"].items())
    f["parts"] = ";".join(f"{k}:{'/'.join(v)}" for k, v in r["parts"].items())
    f["default_materials"] = ";".join(f"{k}:{v}" for k, v in r["default_materials"].items())
    f["qa_failed_checks"] = "|".join(r["qa_failed_checks"]); f["qa_review_flags"] = "|".join(r["qa_review_flags"])
    for k, v in r["files"].items(): f[f"file_{k}"] = v
    del f["files"]
    if "colourways" in f: f["colourways"] = "|".join(c["material"] for c in r["colourways"])
    flat.append(f)
if flat:
    with open(os.path.join(ROOT, "catalogue", "items.csv"), "w", newline="", encoding="utf-8-sig") as fh:
        cols = list(dict.fromkeys(k for f in flat for k in f))
        w = csv.DictWriter(fh, fieldnames=cols, restval=""); w.writeheader(); w.writerows(flat)

# materials
M = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))
mrows = []
for code, m in M.items():
    src = json.load(open(os.path.join(ROOT, os.path.dirname(m["src_dir"]), "source.json")))
    root = os.path.join(ROOT, m["src_dir"])
    files = sorted(os.path.relpath(os.path.join(root, f), ROOT) for f in os.listdir(root) if f.endswith(".jpg"))
    col = next((f for f in files if f.endswith("_Color.jpg")), None)
    base = None
    if col:
        from PIL import Image
        im = Image.open(os.path.join(ROOT, col)).convert("RGB").resize((1, 1), Image.LANCZOS)
        base = "#%02x%02x%02x" % im.getpixel((0, 0))
    mrows.append({"code": code, "type": m["type"], "subtype": m["subtype"], "name_en": m["name_en"], "name_ar": m["name_ar"],
                  "base_colour_hex": base, "tintable": m["tintable"], "repeat_m": m["repeat_m"],
                  "texture_res": m["res"], "texture_files": files, "applies_to": m["applies_to"],
                  "price_sar_m2": m["price_sar_m2"], "price_estimated": m["price_est"],
                  "source": (f"ambientCG {m['acg_id']}" + (f" (adjusted: {src.get('adjustment')})" if m.get("derived") else "")) if m.get("acg_id") else f"Made for this library ({src.get('generator')}, {m.get('owned_id')})",
                  "source_url": src["source_url"], "licence": src["license"],
                  "licence_url": src["license_url"],
                  # approved only when the real-world repeat size is sourced, not estimated
                  "status": "approved" if src["dimensionX_cm"] and not m.get("repeat_estimated") else "needs_review"})
json.dump(mrows, open(os.path.join(ROOT, "catalogue", "materials.json"), "w"), indent=1, ensure_ascii=False)
with open(os.path.join(ROOT, "catalogue", "materials.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    flatm = [{**r, "texture_files": "|".join(r["texture_files"]), "applies_to": "|".join(r["applies_to"])} for r in mrows]
    w = csv.DictWriter(fh, fieldnames=list(flatm[0])); w.writeheader(); w.writerows(flatm)
print(f"{len(rows)} items, {len(mrows)} materials;", {s: sum(r['status'] == s for r in rows) for s in ('approved', 'needs_review', 'rejected')})

# coverage matrix and batch plan against catalogue/room_kits.json (catalogue/COVERAGE.md, coverage.html)
import subprocess
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "finish_tags.py")], check=True)        # rule: >=1 of the six styles + finish/colour on every slot; stops the build otherwise
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "coverage.py"), ROOT], check=True)
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "style_check.py"), ROOT], check=True)        # style_guide.json rules, per-style finishes
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "make_style_guide.py"), ROOT], check=True)
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "make_style_guide_html.py"), ROOT], check=True)
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "make_matrix.py"), ROOT], check=True)        # piece x style matrix
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "site_styles.py"), ROOT], check=True)        # site taxonomy: 28 groups / 101 styles
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "site_style_tags.py"), ROOT], check=True)   # every piece -> the site styles it fits (core) or serves with a finish change (works)
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "site_style_report.py"), ROOT], check=True)   # site_style_pieces.html + catalogue/SITE_STYLE_GAPS.md
