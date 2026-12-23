"""Check every item against catalogue/style_guide.json, part by part.

A piece suits a style when every part (slot) has at least one finish option that the style
does not avoid. For each item and each of its styles this picks the finish to use per part:
the default if the style allows it, else the first option on the style's core list, else on
its accent list, else any option it does not avoid.
  primary_violations    the piece breaks its own primary style (no allowed finish on some part)
  secondary_violations  a secondary style tag the piece cannot honour
  variants              {code: {style: {slot: material}}} for the designer and the viewer
Lamp bulbs and 'original' (scanned) materials are not judged. Items listed under
'exceptions' in the guide are skipped for the primary check.
Usage: python3 -I tools/style_check.py [library root]
"""
import json, os, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GG = json.load(open(os.path.join(ROOT, "catalogue", "style_guide.json"))); G = GG["styles"]; EXC = GG.get("exceptions", {})
items = [i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json"))) if i["status"] != "rejected"]
SKIP = {"MAT-LGT-BLB-001", "original"}


def pick(i, s):
    g = G[s]["materials"]; core, acc, avoid = set(g["core"]), set(g["accent"]), set(g["avoid"])
    res, bad = {}, {}
    for slot, d in i["default_materials"].items():
        opts = i["parts"].get(slot) or [d]
        opts = [d] + [o for o in opts if o != d]
        if d in SKIP or not str(d).startswith("MAT-"): res[slot] = d; continue
        ch = (d if d not in avoid and (d in core or d in acc) else None) \
            or next((o for o in opts if o in core), None) or next((o for o in opts if o in acc), None) \
            or next((o for o in opts if o not in avoid), None)
        if ch: res[slot] = ch
        else: bad[slot] = opts
    return res, bad


out = {"primary_violations": {}, "secondary_violations": {}, "variants": {}}
for i in items:
    c = i["code"]; out["variants"][c] = {}
    for k, s in enumerate(i["styles"]):
        res, bad = pick(i, s)
        out["variants"][c][s] = res
        if bad:
            if k == 0 and c not in EXC: out["primary_violations"][c] = {"style": s, "parts": bad}
            elif k > 0: out["secondary_violations"].setdefault(c, {})[s] = bad
json.dump(out, open(os.path.join(ROOT, "catalogue", "style_check.json"), "w"), indent=1)
ch = sum(1 for c, v in out["variants"].items() for s, r in v.items()
         if r != {k: d for k, d in next(i for i in items if i["code"] == c)["default_materials"].items()})
print(f"{len(items)} items: {len(out['primary_violations'])} break their primary style, "
      f"{len(out['secondary_violations'])} carry a secondary style they cannot honour; {ch} item-style pairs use a non-default finish")
