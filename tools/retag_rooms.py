"""Room re-tagging pass: items that suit more rooms than their batch tagged them with.

Each batch tagged its items with the room it was designed for, so a rug, curtain or
pendant made for a living room is often missing from the majlis, dining room or office
it would serve just as well. This script applies explicit, reviewable rules (below):
an item gets an extra room only if
  * its type is one the rule lists (pieces that are not room-specific),
  * it is already tagged with one of the rule's source rooms (similar use and scale), and
  * it passes the rule's size limit, where one is given.
Nothing is ever removed, and styles are not changed here.

The result goes to catalogue/room_retag.json ({code: {"add": [...], "rules": [...]}}).
make_catalogue.py adds these rooms to the spec rooms, so the specs stay as written.
Rooms are never added to the bathroom (wet-zone ratings) or to the children's room except
for curtains, blinds and recessed or enclosed flush ceiling lights (no hanging glass, no lamps).
Items whose name marks them for one use (bed cushions, rocking chairs) are skipped (EXCLUDE).

Usage: python3 -I tools/retag_rooms.py [library root]
"""
import json, os, sys, glob, collections

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECEPTION = ["living", "majlis", "dining", "entrance"]
CEIL = ["pendant", "chandelier", "ceiling_light", "downlight", "track_light"]
WALL = ["wall_light", "wall_sconce", "sconce", "wall_lamp"]
ART = ["wall_art", "art"]
GREEN = ["vase", "plant", "planter"]
DECO = ["sculpture", "decor_object", "bowl", "lantern", "candle_holder", "candleholder", "tray", "lidded_jar", "clock"]

# (rule id, types, source rooms, target room, size limit {"max_w": m, "max_h": m} or None)
RULES = [
    ("majlis-soft", ["rug", "curtain", "blind", "throw_cushion", "floor_cushion", "cushion"], ["living"], "majlis", None),
    ("majlis-light", CEIL + WALL + ["floor_lamp", "table_lamp"], ["living", "dining", "entrance"], "majlis", None),
    ("majlis-tables", ["coffee_table", "side_table", "tray_table", "serving_trolley"], ["living"], "majlis", None),
    ("majlis-storage", ["console", "sideboard", "credenza", "display_cabinet"], ["living", "dining", "entrance"], "majlis", None),
    ("majlis-walls", ART + ["mirror", "wall_panel", "wainscot", "cornice", "ceiling_medallion", "pilaster"], ["living", "dining", "entrance"], "majlis", None),
    ("majlis-decor", GREEN + DECO + ["incense_burner", "coffee_pot", "carafe"], ["living", "dining", "entrance"], "majlis", None),
    ("majlis-chairs", ["armchair"], ["living"], "majlis", None),
    ("living-from-majlis", ["rug", "curtain", "throw_cushion", "coffee_table", "side_table", "tray_table"] + CEIL + WALL + ART + GREEN + DECO + ["mirror", "incense_burner"], ["majlis"], "living", None),
    ("dining-light", ["pendant", "chandelier"] + WALL, ["living", "majlis", "entrance"], "dining", None),
    ("dining-soft", ["rug", "curtain", "blind"], ["living", "majlis"], "dining", {"min_w": 2.0}),
    ("dining-walls", ART + ["mirror", "wall_panel", "wainscot"], ["living", "majlis", "entrance"], "dining", None),
    ("dining-storage", ["sideboard", "credenza", "console", "display_cabinet"], ["living", "majlis"], "dining", None),
    ("dining-decor", GREEN + ["candle_holder", "candleholder", "lantern", "bowl", "tray"], ["living", "majlis"], "dining", None),
    ("entrance-pieces", ["console", "mirror"] + ART + GREEN + ["sculpture", "decor_object", "lantern", "bowl", "tray", "clock"], ["living", "majlis", "dining"], "entrance", None),
    ("entrance-light", ["pendant", "chandelier", "ceiling_light", "downlight"] + WALL + ["table_lamp"], ["living", "majlis", "dining"], "entrance", None),
    ("entrance-rug", ["rug"], ["living", "majlis", "dining"], "entrance", {"max_w": 2.5}),
    ("entrance-bench", ["bench", "pouf"], ["living", "master_bedroom"], "entrance", None),
    ("bedroom-soft", ["rug", "curtain", "blind", "throw", "throw_cushion"], ["living"], "master_bedroom", None),
    ("bedroom-light", CEIL + WALL + ["floor_lamp", "table_lamp"], ["living", "majlis", "dining", "entrance"], "master_bedroom", None),
    ("bedroom-walls", ART + ["mirror"] + GREEN + ["sculpture", "decor_object", "vase", "tray", "lidded_jar", "clock", "candle_holder", "candleholder"], ["living", "entrance"], "master_bedroom", None),
    ("bedroom-chairs", ["armchair", "chaise_longue", "pouf", "ottoman", "footstool"], ["living"], "master_bedroom", None),
    ("office-soft", ["rug", "curtain", "blind"], ["living", "master_bedroom"], "home_office", {"max_w": 3.0}),
    ("office-light", ["pendant", "ceiling_light", "downlight", "track_light", "floor_lamp", "table_lamp"] + WALL, ["living", "master_bedroom", "dining", "entrance"], "home_office", None),
    ("office-walls", ART + GREEN + ["clock", "sculpture", "decor_object", "books", "bookends"], ["living", "master_bedroom", "entrance"], "home_office", None),
    ("office-storage", ["bookcase", "shelving", "wall_shelf", "storage_cabinet"], ["living", "master_bedroom"], "home_office", None),
    ("office-chairs", ["armchair", "side_table"], ["living", "master_bedroom"], "home_office", None),
    ("kids-safe", ["curtain", "blind", "downlight", "ceiling_light"], ["master_bedroom", "living", "home_office"], "children_bedroom", None),
]

EXCLUDE = ["bed cushion", "bed-cushion", "euro sham", "rocking"]        # lower-case words in name_en


def main():
    items, base = [], {}                                       # spec rooms only, so the rules never chain
    for f in sorted(glob.glob(os.path.join(ROOT, "catalogue", "specs", "batch_*.json"))):
        for S in json.load(open(f))["items"]:
            m = glob.glob(os.path.join(ROOT, "library", "*", "*", S["code"], "meta.json"))
            q = os.path.join(ROOT, "reports", "qa", S["code"] + ".json")
            if not m or (os.path.exists(q) and not json.load(open(q)).get("pass")): continue      # unbuilt or rejected
            items.append({**S, "width_m": json.load(open(m[0]))["dims_m"][0]}); base[S["code"]] = S["rooms"]
    out, per_rule = {}, collections.Counter()
    for i in items:
        rooms = set(base[i["code"]]); W = i.get("width_m") or 0
        if any(w in i["name_en"].lower() for w in EXCLUDE): continue
        for rid, types, src, tgt, lim in RULES:
            if i["type"] not in types or tgt in rooms or not rooms & set(src): continue
            if lim and (W > lim.get("max_w", 99) or W < lim.get("min_w", 0)): continue
            e = out.setdefault(i["code"], {"add": [], "rules": []})
            if tgt not in e["add"]:
                e["add"].append(tgt); e["rules"].append(rid); per_rule[rid] += 1
    json.dump({"_about": "Extra rooms per item from tools/retag_rooms.py (rules in that script). Applied by make_catalogue.py on top of the spec rooms.",
               "items": out}, open(os.path.join(ROOT, "catalogue", "room_retag.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(out)} items get extra rooms, {sum(per_rule.values())} additions")
    for k, v in per_rule.most_common(): print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
