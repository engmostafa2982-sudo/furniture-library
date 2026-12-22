"""Build catalogue/item_tags.json from the per-item tagging review.

The reviewed rooms and styles for every item are its spec rooms and styles, plus the
rule-based extra rooms (catalogue/room_retag.json) as they stood at review time, then the
reviewer's decisions in catalogue/tag_review_decisions.txt:
    CODE +ROOM -ROOM s+STYLE s-STYLE   # reason
An added style goes after the spec styles, so the first (primary) style never changes.
Items with no line were looked at and kept as they were.
make_catalogue.py uses item_tags.json for every item listed in it; items added later
(new batches) fall back to spec rooms plus room_retag.json until they are reviewed.

Usage: python3 -I tools/build_item_tags.py [library root]
"""
import json, os, sys, glob, datetime
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = {"LIV": "living", "MAJ": "majlis", "BED": "master_bedroom", "KID": "children_bedroom", "DIN": "dining",
     "OFF": "home_office", "ENT": "entrance", "BTH": "bathroom"}
S = {"MOD": "modern", "WRM": "warm_contemporary", "CLS": "modern_classic", "ARB": "modern_arabic",
     "BOH": "bohemian", "SCN": "scandinavian"}
spec = {}
for f in sorted(glob.glob(os.path.join(ROOT, "catalogue", "specs", "batch_*.json"))):
    for x in json.load(open(f))["items"]: spec[x["code"]] = x
rt = json.load(open(os.path.join(ROOT, "catalogue", "room_retag.json")))["items"]
items = [i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json"))) if i["status"] != "rejected"]
out = {}
for i in items:
    c = i["code"]; sp = spec[c]
    out[c] = {"rooms": sp["rooms"] + [r for r in rt.get(c, {}).get("add", []) if r not in sp["rooms"]],
              "styles": list(sp["styles"]), "changes": [], "note": ""}
n = 0
for line in open(os.path.join(ROOT, "catalogue", "tag_review_decisions.txt")):
    line = line.strip()
    if not line or line.startswith("#"): continue
    body, _, note = line.partition("#")
    code, *toks = body.split()
    if code not in out: sys.exit(f"unknown code {code}")
    e = out[code]; e["note"] = note.strip(); e["changes"] = toks; n += 1
    for t in toks:
        if t.startswith("s+"): st = S[t[2:]]; e["styles"] += [st] if st not in e["styles"] else []
        elif t.startswith("s-"): e["styles"].remove(S[t[2:]])
        elif t[0] == "+": rm = R[t[1:]]; e["rooms"] += [rm] if rm not in e["rooms"] else []
        elif t[0] == "-": e["rooms"].remove(R[t[1:]])
        else: sys.exit(f"bad token {t} on {code}")
    if not e["rooms"] or not e["styles"]: sys.exit(f"{code} left without rooms or styles")
json.dump({"_about": "Reviewed rooms and styles per item (tools/build_item_tags.py from catalogue/tag_review_decisions.txt). Used by make_catalogue.py in place of spec rooms/styles.",
           "reviewed": datetime.date.today().isoformat(), "items": out},
          open(os.path.join(ROOT, "catalogue", "item_tags.json"), "w"), indent=1, ensure_ascii=False)
print(f"{len(out)} items reviewed, {n} changed")
