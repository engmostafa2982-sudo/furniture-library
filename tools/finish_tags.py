"""Add finish and colour data to every catalogue item, and enforce two library rules.

Rules (the build stops with an error if any item breaks them):
  1. Every item carries at least one style, and only from the six library styles:
     modern, warm_contemporary, scandinavian, bohemian, modern_classic, modern_arabic.
  2. Every item carries its finish: each slot names an existing material, with its type and colour,
     so the site can filter and pick by colour.

Writes into catalogue/items.json (and items.csv):
  finish          {slot: {material, type, name_en, name_ar, colour_hex, colour_family, colour_ar}}  default finish
  colours         colour families of the default finish, main slot first (no repeats)
  colour_options  every colour family the item can take with its listed finish options (parts)
  material_types  material types of the default finish (wood, fabric, metal, ...)
Writes colour_family / colour_ar into catalogue/materials.json.
Slots that keep a scanned (Poly Haven) texture take their colour from catalogue/original_finishes.json
(measured by tools/original_finishes.py) and catalogue/original_finish_overrides.json (set by hand).
Colour families are assigned from the material name first (white, walnut, brass, ...), then from its
average texture colour; catalogue/material_colours.json overrides any material by hand.
Usage: python3 -I tools/finish_tags.py"""
import json, os, sys, csv, colorsys, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, "catalogue")
SIX = ["modern", "warm_contemporary", "scandinavian", "bohemian", "modern_classic", "modern_arabic"]
FAM_AR = {"white": "أبيض", "cream": "أوف وايت / كريمي", "beige": "بيج", "brown": "بني", "black": "أسود",
          "grey": "رمادي", "gold": "دهبي / نحاسي", "silver": "فضي / كروم", "copper": "نحاسي أحمر",
          "red": "أحمر", "orange": "برتقالي / تراكوتا", "yellow": "أصفر / مستردة", "green": "أخضر",
          "blue": "أزرق", "pink": "وردي", "purple": "بنفسجي", "clear": "شفاف"}
# colour words in a material's English name; the word that comes first in the name wins
# ("ivory with charcoal" -> cream, "black-green" -> black, "sky-blue" -> blue)
WORDS = {"white": ["white", "snow", "opal"], "cream": ["ivory", "cream", "off-white", "bone", "pearl"],
         "beige": ["beige", "sand", "oat", "oatmeal", "taupe", "greige", "champagne", "natural", "honey", "undyed"],
         "brown": ["walnut", "teak", "mahogany", "cognac", "tan", "chocolate", "espresso", "brown", "camel", "caramel", "cork"],
         "black": ["black", "ebony", "charcoal", "piano", "nero"],
         "grey": ["grey", "gray", "concrete", "slate", "graphite", "cement", "fog", "anthracite", "melange"],
         "gold": ["brass", "gold", "bronze"], "copper": ["copper"],
         "silver": ["chrome", "nickel", "stainless", "aluminium", "aluminum", "silver", "zinc", "mirror"],
         "orange": ["terracotta", "rust", "orange", "clay"], "yellow": ["mustard", "ochre", "yellow", "saffron"],
         "green": ["green", "olive", "sage", "emerald", "moss"], "blue": ["blue", "navy", "teal", "indigo", "denim", "sky"],
         "pink": ["pink", "blush", "rose"], "red": ["red", "burgundy", "maroon", "crimson"],
         "purple": ["purple", "plum", "lilac"], "clear": ["clear"]}
SLOT_TYPE = {"wood": "wood", "metal": "metal", "glass": "glass", "leather": "leather", "fabric": "fabric",
             "cushion": "fabric", "rattan": "rattan", "ceramic": "ceramic", "foliage": "plant", "soil": "soil",
             "bulb": "glass", "pot": "ceramic", "frame": "wood", "panel": "paper", "art": "paper", "top": "wood",
             "base": "wood", "legs": "wood", "door": "wood", "bin": "fabric", "fill": "decor"}
TYPE_AR = {"wood": "خشب", "metal": "معدن", "glass": "زجاج", "leather": "جلد", "fabric": "قماش", "rattan": "راتان",
           "ceramic": "سيراميك", "plant": "نبات", "soil": "تربة", "paper": "ورق", "stone": "حجر", "wax": "شمع",
           "decor": "ديكور", "natural": "خامة طبيعية", "plastic": "بلاستيك"}


def by_name(name):
    best = None
    for f, ws in WORDS.items():
        for w in ws:
            m = re.search(r"\b" + re.escape(w) + r"\b", name)
            if m and (best is None or m.start() < best[0]): best = (m.start(), f)
    return best[1] if best else None


def by_hex(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    H, S, V = colorsys.rgb_to_hsv(r, g, b); H *= 360
    if V < 0.16: return "black"
    if S < 0.12: return "white" if V > 0.82 else "grey"
    if 15 <= H < 55 and S < 0.45: return "cream" if V > 0.85 else "beige" if V > 0.55 else "brown"
    if 10 <= H < 45: return "orange" if S > 0.6 and V > 0.5 else "brown"
    if H < 10 or H >= 345: return "pink" if V > 0.75 and S < 0.5 else "red"
    if H < 70: return "yellow"
    if H < 170: return "green"
    if H < 255: return "blue"
    if H < 300: return "purple"
    return "pink"


def family(m, over):
    if m["code"] in over: return over[m["code"]]
    f = by_name(m["name_en"].lower())
    if f: return f
    if m["type"] == "glass": return "clear"
    return by_hex(m["base_colour_hex"]) if m.get("base_colour_hex") else "grey"


def metal_hex(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    H, S, V = colorsys.rgb_to_hsv(r, g, b); H *= 360
    if V < 0.3: return "black"
    if S < 0.15: return "silver"
    if 15 <= H < 55: return "gold"
    return by_hex(h)


def original_finish(code, it, slot, meas, ovr):
    """Finish entry for a slot that keeps its scanned texture."""
    o = ovr.get(code, {}).get(slot, {})
    t = o.get("type") or SLOT_TYPE.get(slot) or ("ceramic" if code[:3] == "VAS" or code[:7] in ("DEC-JUG", "DEC-TEA") else "wood")
    hx = (meas.get(code, {}).get(slot) or {}).get("hex")
    f = o.get("colour") or ("clear" if t == "glass" else metal_hex(hx) if t == "metal" and hx else by_hex(hx) if hx else "grey")
    return {"material": "original", "type": t,
            "name_en": f"Original scanned finish, {f} {t}", "name_ar": f"خامة الموديل الأصلية، {TYPE_AR.get(t, t)} {FAM_AR[f]}",
            "colour_hex": hx, "colour_family": f, "colour_ar": FAM_AR[f],
            "colour_source": "set by hand" if o.get("colour") else "measured from the scanned texture"}


def main():
    mats = json.load(open(os.path.join(CAT, "materials.json")))
    op = os.path.join(CAT, "material_colours.json")
    over = json.load(open(op)) if os.path.exists(op) else {}
    M = {}
    for m in mats:
        m["colour_family"] = family(m, over); m["colour_ar"] = FAM_AR[m["colour_family"]]; M[m["code"]] = m
    json.dump(mats, open(os.path.join(CAT, "materials.json"), "w"), indent=1, ensure_ascii=False)
    items = json.load(open(os.path.join(CAT, "items.json")))
    mp, op2 = os.path.join(CAT, "original_finishes.json"), os.path.join(CAT, "original_finish_overrides.json")
    meas = json.load(open(mp)) if os.path.exists(mp) else {}
    ovr = json.load(open(op2)) if os.path.exists(op2) else {}
    bad_style, bad_finish = [], []
    for it in items:
        st = it.get("styles") or []
        if not st or any(s not in SIX for s in st): bad_style.append((it["code"], st))
        fin, cols, types = {}, [], []
        dm = it.get("default_materials") or {}
        if not dm: bad_finish.append((it["code"], "no default materials"))
        for slot, code in dm.items():
            if code == "original":
                if it["code"] not in meas: bad_finish.append((it["code"], f"{slot}: scanned finish not measured (run tools/original_finishes.py)")); continue
                e = original_finish(it["code"], it, slot, meas, ovr); fin[slot] = e
                if e["colour_family"] not in cols: cols.append(e["colour_family"])
                if e["type"] not in types: types.append(e["type"])
                continue
            m = M.get(code)
            if m is None: bad_finish.append((it["code"], f"{slot}: unknown material {code}")); continue
            fin[slot] = {"material": code, "type": m["type"], "name_en": m["name_en"], "name_ar": m["name_ar"],
                         "colour_hex": m.get("base_colour_hex"), "colour_family": m["colour_family"], "colour_ar": m["colour_ar"],
                         "colour_source": "from the material"}
            if m["colour_family"] not in cols: cols.append(m["colour_family"])
            if m["type"] not in types: types.append(m["type"])
        opts = []
        for slot, codes in (it.get("parts") or {}).items():
            for c in codes:
                f = M[c]["colour_family"] if c in M else None
                if f and f not in opts: opts.append(f)
        for f in cols:
            if f not in opts: opts.append(f)
        it.update({"finish": fin, "colours": cols, "colour_options": opts, "material_types": types})
        for cw in it.get("colourways", []):                     # colour family of each upholstery colourway
            if cw["material"] in M: cw["colour"] = M[cw["material"]]["colour_family"]
    json.dump(items, open(os.path.join(CAT, "items.json"), "w"), indent=1, ensure_ascii=False)
    cp = os.path.join(CAT, "items.csv")
    if os.path.exists(cp):
        rows = list(csv.DictReader(open(cp, encoding="utf-8-sig")))
        byc = {i["code"]: i for i in items}
        for r in rows:
            i = byc[r["code"]]
            r["finish"] = ";".join(f"{k}:{v['material']}:{v['colour_family']}" for k, v in i["finish"].items())
            r["colours"] = "|".join(i["colours"]); r["colour_options"] = "|".join(i["colour_options"])
            r["material_types"] = "|".join(i["material_types"])
        with open(cp, "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"finish: {len(items)} items, {len(mats)} materials; style errors {len(bad_style)}, finish errors {len(bad_finish)}")
    if bad_style or bad_finish:
        for x in bad_style[:20]: print("  STYLE", x)
        for x in bad_finish[:20]: print("  FINISH", x)
        sys.exit(1)


if __name__ == "__main__":
    main()
