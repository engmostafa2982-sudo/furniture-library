"""Tag every catalogue item with the website's 101 site styles (catalogue/site_taxonomy.json).
Usage: python3 -I tools/site_style_tags.py [<asset-library root>]
Writes catalogue/site_style_tags.json: {code: {"core": [...], "works": [...], "scores": {style: n}}}
  core  = the piece fits the style as it is (مناسبة جداً)
  works = the piece serves the style with a finish or accessory change (تنفع بتعديل التشطيب)
Score per (item, style), all signals additive:
  library styles   the item's library styles against the group's library_styles and the style's maps_to
  design family    the item's form-family code (ROY royal, ENG English, DCO Art Deco, MRC Moroccan, ...)
  style name       the style's own name in the item's English name (e.g. "Bauhaus", "Rococo", "Japandi")
  keywords         signature words per style in the name and spec
  materials        group core (+), accent (+), avoid (-) and the style's preferred materials
  colours          the item's colour families against the style's palette and signature colours
Hand decisions from the review go in catalogue/site_style_overrides.json
  {code: {"add_core": [...], "add_works": [...], "remove": [...]}} and always win."""
import json, os, sys, re, colorsys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_style_profiles import P as PROF, MUST

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
J = lambda *p: json.load(open(os.path.join(ROOT, *p)))
TAX = J("catalogue", "site_taxonomy.json")
ITEMS = J("catalogue", "items.json"); ITEMS = ITEMS if isinstance(ITEMS, list) else ITEMS["items"]
MATS = {m["code"]: m for m in J("catalogue", "materials.json")}
OVR_P = os.path.join(ROOT, "catalogue", "site_style_overrides.json")
OVR = json.load(open(OVR_P)) if os.path.exists(OVR_P) else {}

STY = {}
for f in TAX["families"]:
    for g in f["groups"]:
        for s in g["styles"]: STY[s["id"]] = (f, g, s)

# ---------------------------------------------------------------- design-family codes -> styles
CODE_STYLE = {"NPL": ["de_stijl"], "DCO": ["art_deco"], "NVO": ["art_nouveau"], "PMO": ["postmodern"],
              "MRC": ["moroccan"], "CRN": ["cairene"], "DMC": ["damascene"], "OTM": ["ottoman"], "PRS": ["persian"],
              "ASR": ["asiri"], "HJZ": ["hijazi_modern"], "NJD": ["najdi_modern"], "ULA": ["alula"], "BDW": ["bedouin_sadu"],
              "OMN": ["omani"], "GLF": ["gulf_modern"], "EMR": ["emirati"], "AND": ["andalusian"], "ISL": ["islamic_modern"]}
CODE_GROUP = {"ROY": {"royal": 4, "glam": 1.5, "contemporary_classic": 1.5},
              "ENG": {"english_classic": 4, "moody": 1.5, "european_country": 1.5},
              "CLS": {"contemporary_classic": 2, "royal": 1, "english_classic": 1.5, "european_country": 1, "glam": 1},
              "ARB": {"saudi_heritage": 2, "gulf": 2, "islamic": 1, "levant_persian_ottoman": 1},
              "STR": {"pure_modern": 1.5, "minimal": 1, "design_schools": 0.5, "urban": 0.5, "scandinavian": 0.5, "japanese": 0.5, "farmhouse": 0.5},
              "CRV": {"pure_modern": 1, "minimal": 1, "modern_luxury": 1, "organic": 1, "japanese": 0.5, "beach_house": 0.5, "mediterranean": 0.5},
              "MOD": {"pure_modern": 1.5, "minimal": 1, "modern_luxury": 1, "design_schools": 1},
              "WRM": {"minimal": 1.5, "japanese": 1, "organic": 1, "modern_luxury": 0.5, "mediterranean": 0.5}}
# words that name the style (strong) and signature words (weaker); matched on whole words, case-insensitive
NAMES = {"modern_luxury": ["luxury"], "hotel_luxe": ["hotel"], "mid_century": ["mid-century", "midcentury", "mid century"],
         "warm_minimalism": ["warm minimal"], "organic_modern": ["organic"], "french_parisian": ["parisian", "french"],
         "italian_classic": ["italian"], "art_deco": ["art deco", "deco"], "art_nouveau": ["art nouveau", "nouveau"],
         "de_stijl": ["de stijl", "primary-colour", "primary colour"], "najdi_modern": ["najdi"], "hijazi_modern": ["hijazi", "roshan", "rawshan"],
         "bedouin_sadu": ["sadu", "bedouin"], "gulf_modern": ["gulf", "khaleeji"], "arab_contemporary": ["arab"], "islamic_modern": ["islamic", "eight-point"],
         "modern_farmhouse": ["farmhouse"], "modern_rustic": ["rustic"], "french_country": ["french country", "provencal"], "english_country": ["english country"],
         "alpine_chalet": ["chalet", "alpine"], "shabby_chic": ["shabby"], "coastal_grandmother": ["coastal"], "maldivian_resort": ["maldivian", "resort"],
         "hollywood_regency": ["hollywood"], "retro_50s": ["50s", "fifties", "diner"], "retro_70s": ["70s", "seventies"], "pop_art": ["pop"],
         "dark_academia": ["academia", "library"], "moody_modern": ["moody"], "urban_modern": ["urban"], "korean_hanok": ["hanok", "korean"],
         "thai_contemporary": ["thai"], "indian_mughal": ["mughal", "indian"], "spanish_revival": ["spanish"], "african_tribal": ["tribal", "african"],
         "afro_modern": ["afro"], "nordic_cabin": ["cabin", "nordic"], "desert_modern": ["desert"]}
KW = {"pure_modern": "lacquer glass chrome concrete monolithic slab", "minimal": "linen oak plaster plain minimal slim",
      "modern_luxury": "marble brass velvet bouclé boucle fluted travertine", "design_schools": "teak walnut tapered splayed tubular steel concrete",
      "contemporary_classic": "moulding moulded panelled tufted turned linen", "royal": "gilded gilt carved cabriole damask tufted velvet",
      "english_classic": "chesterfield mahogany leather wingback tartan turned", "art_schools": "fluted geometric fan lacquer stained-glass whiplash",
      "saudi_heritage": "sadu najdi hijazi qatt palm mud plaster triangle", "gulf": "majlis brass arish palm dallah incense mabkhara",
      "islamic": "zellige arch mashrabiya star geometric lantern brass pierced", "levant_persian_ottoman": "mother-of-pearl inlay kilim persian ottoman velvet brocade",
      "scandinavian": "oak ash birch wool sheepskin white pale", "japanese": "low oak ash paper linen stone ceramic bamboo",
      "organic": "rattan jute cane wicker plant clay terracotta woven boucle", "farmhouse": "pine reclaimed barn plank iron linen oak",
      "european_country": "painted cane toile linen carved turned rush", "cottage": "floral painted cane wicker vintage lace",
      "beach_house": "rope jute stripe whitewash shell rattan linen navy", "mediterranean": "terracotta plaster lime arch tile wrought",
      "tropical": "teak rattan bamboo palm banana wicker", "glam": "velvet brass gold mirror mirrored marble tufted lacquer",
      "retro": "chrome lacquer tubular pop teak", "moody": "leather velvet dark walnut black brass", "urban": "metal steel iron pipe concrete leather reclaimed mesh",
      "asian": "lacquer porcelain bamboo fretwork silk teak", "american": "leather iron terracotta carved pine wool", "african": "mudcloth carved woven beaded teak"}
# signature colour families per group (beyond the style palette)
SIGCOL = {"beach_house": ["blue", "white"], "mediterranean": ["white", "blue", "orange"], "glam": ["gold", "black", "pink", "white"],
          "moody": ["black", "green", "red", "brown"], "royal": ["gold", "red", "blue"], "retro": ["orange", "yellow", "pink", "teal", "green"],
          "scandinavian": ["white", "beige", "grey"], "japanese": ["beige", "brown", "black"], "saudi_heritage": ["red", "orange", "beige", "brown"],
          "asian": ["red", "black", "gold"], "african": ["orange", "brown", "black"], "tropical": ["green", "brown"], "cottage": ["pink", "white", "green"]}
# groups that do not suit some item kinds at all (kept out even if other signals score)
FAMWORDS = {"arabic": ["mashrabiya", "majlis", "dallah", "sadu", "arish", "barjeel", "qatt", "roshan", "rawshan", "mabkhara", "masnad", "zellige", "tadelakt", "kursi", "iznik", "divan", "sedari"],
            "classic": ["gilded", "rococo", "baroque", "chesterfield", "georgian", "victorian", "empire", "regency"],
            "world": ["mughal", "hanok", "chinoiserie", "hacienda", "mudcloth"]}
DIRECT = {"modern": "modern", "warm_minimalism": "warm_contemporary", "neoclassic": "modern_classic", "arab_contemporary": "modern_arabic",
          "scandinavian": "scandinavian", "boho": "bohemian"}
SOFT = {"rug", "curtain", "throw_cushion", "throw", "floor_cushion", "pendant", "ceiling_light", "chandelier", "floor_lamp", "table_lamp",
        "wall_light", "wall_sconce", "wall_lamp", "wall_art", "art", "vase", "bowl", "candle_holder", "candleholder", "basket", "bath_mat", "towels"}
UTILITY = {"floor_drain", "downlight", "roll_holder", "shower_tray", "shattaf", "shower_screen", "towel_rail", "robe_hook"}


def hex_family(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, l, s = colorsys.rgb_to_hls(r, g, b); hh *= 360
    if l > 0.88: return "white"
    if l < 0.16: return "black"
    if s < 0.12: return "grey" if l < 0.75 else "white"
    if s < 0.35 and 25 <= hh <= 60: return "beige" if l > 0.55 else "brown"
    if hh < 15 or hh >= 345: return "red" if l < 0.6 else "pink"
    if hh < 40: return "orange" if l > 0.45 else "brown"
    if hh < 65: return "yellow"
    if hh < 165: return "green"
    if hh < 200: return "teal"
    if hh < 255: return "blue"
    if hh < 300: return "purple"
    return "pink"


def words(t): return " " + re.sub(r"[^a-z0-9\- ]", " ", t.lower()) + " "


def score(i, sid):
    f, g, s = STY[sid]; sc = 0.0; why = []
    ist = set(i.get("styles", []))
    lib = ist & set(g["library_styles"])
    if s.get("maps_to") in ist: sc += 2.5; why.append("maps_to")
    if lib: sc += min(2.0, 1.0 * len(lib)); why.append("lib")
    elif g["library_styles"]: sc -= 2.0
    ff = i.get("form_family", "")
    if sid in CODE_STYLE.get(ff, []): sc += 7; why.append("code")
    elif ff in CODE_STYLE:                                     # a piece designed for another named style
        own = CODE_STYLE[ff][0]; og, of = STY[own][1]["id"], STY[own][0]["id"]
        sc += 0.0 if og == g["id"] else (-2.0 if of == f["id"] else -5.0)
    sc += CODE_GROUP.get(ff, {}).get(g["id"], 0) * (1 if ff in ("ROY", "ENG") else 1)
    if ff in ("ROY", "ENG", "CLS") and g["id"] in ("pure_modern", "minimal", "scandinavian", "japanese", "urban", "retro", "design_schools"): sc -= 3
    if i.get("site_style") == sid: sc += 10; why.append("own sofa")
    text = words(i["name_en"]); spec = words(i.get("spec_en", ""))
    nm = [sid.replace("_", " ")] + NAMES.get(sid, []) + [s["name_en"].lower()]
    if any(f" {n} " in text for n in nm): sc += 5; why.append("name")
    elif any(f" {n} " in spec for n in nm): sc += 2; why.append("spec name")
    kw = KW.get(g["id"], "").split()
    k = sum(1 for w in kw if f" {w} " in text or f" {w} " in spec)
    sc += min(2.0, 0.6 * k)
    mats = [m for m in (i.get("default_materials") or {}).values() if isinstance(m, str) and m.startswith("MAT-")]
    gm = g.get("materials", {})
    core, acc, avoid = set(gm.get("core", [])), set(gm.get("accent", [])), set(gm.get("avoid", []))
    sc += min(2.5, 1.0 * sum(m in core for m in mats)) + min(1.0, 0.5 * sum(m in acc for m in mats))
    sc -= 2.0 * sum(m in avoid for m in mats)
    sc += min(1.5, 1.0 * sum(m in set(s.get("prefer", [])) for m in mats))
    cols = set(i.get("colours") or [])
    pal = {hex_family(h) for h in s.get("palette", [])}
    sc += min(1.0, 0.5 * len(cols & pal)) + min(1.0, 0.5 * len(cols & set(SIGCOL.get(g["id"], []))))
    # style-specific signals (what sets this style apart inside its group)
    mt = [i.get("finish", {}).get(k, {}).get("type", "") for k in (i.get("finish") or {})]
    pos = neg = 0.0; posx = 0
    # words that belong to one family only: elsewhere they count against
    for fam, ws in FAMWORDS.items():
        if f["id"] != fam and any(f" {w} " in text for w in ws): neg += 1

    for tok in PROF[sid].split():
        neg_ = tok.startswith("-"); tok = tok.lstrip("-"); kind, _, v = tok.partition(":")
        if kind == "m": hit = any(v in m for m in mats)
        elif kind == "c": hit = v in cols
        elif kind == "f": hit = ff == v
        elif kind == "t": hit = i["type"] == v
        else: hit = f" {v.lower()} " in text or f" {v.lower()} " in spec
        if hit:
            if neg_: neg += 1
            else:
                pos += 0.5 if kind == "c" else 1.0
                posx += 0 if kind == "c" else 1
    sc += min(4.0, 1.0 * pos) - 2.0 * neg
    must_ok = True
    if sid in MUST:
        must_ok = False
        for tok in MUST[sid].split():
            kind, _, v = tok.partition(":")
            if (kind == "m" and any(v in m for m in mats)) or (kind == "c" and v in cols) or (kind == "f" and ff == v) \
               or (kind == "k" and (f" {v} " in text or f" {v} " in spec)):
                must_ok = True; break
    strong = "code" in why or "name" in why or "own sofa" in why
    return round(sc, 2), (why, posx, neg, strong, must_ok)


CORE_T, WORKS_T = 6.0, 5.0
out = {}
for i in ITEMS:
    sc = {sid: score(i, sid) for sid in STY}
    soft = i["type"] in SOFT
    core = [k for k, (v, w) in sc.items() if v >= CORE_T - (1 if soft else 0) and (w[1] >= 2 or w[3]) and w[2] == 0 and (w[4] or w[3])]
    # 'direct' styles are the library style itself: every piece of that library style fits unless a signal argues against it
    core += [k for k in DIRECT if DIRECT[k] in i.get("styles", []) and k not in core and sc[k][1][2] == 0 and i.get("form_family") not in CODE_STYLE]
    works = [k for k, (v, w) in sc.items() if v >= WORKS_T and w[2] == 0 and (w[1] >= 1 or w[3]) and k not in core]
    kids = set(i.get("rooms") or []) == {"children_bedroom"}
    if kids:                                                    # nursery pieces: core only where a kids' room is natural
        KG = {"scandinavian", "minimal", "pure_modern", "cottage", "organic", "beach_house"}
        works = works + [k for k in core if STY[k][1]["id"] not in KG]; core = [k for k in core if STY[k][1]["id"] in KG]
    if i.get("site_style"):
        own = i["site_style"]; og = STY[own][1]["id"]
        core = [own]; works = [k for k in works + [c for c in sc if sc[c][0] >= CORE_T] if k != own and STY[k][1]["id"] == og]
        works = sorted(set(works))
    if i["type"] in UTILITY:                                    # fixings: style-neutral, offered wherever their finish fits
        keep = [k for k in core if k in DIRECT and DIRECT[k] in i.get("styles", [])]     # still core in its own library style
        works = sorted((set(works) | set(core)) - set(keep)); core = keep
    o = OVR.get(i["code"], {})
    rm = set(o.get("remove", []))
    core = [x for x in core if x not in rm and x not in o.get("add_works", [])] + [x for x in o.get("add_core", []) if x not in core]
    works = [x for x in works if x not in rm and x not in core] + [x for x in o.get("add_works", []) if x not in works and x not in core]
    out[i["code"]] = {"core": sorted(core, key=lambda x: -sc[x][0]), "works": sorted(works, key=lambda x: -sc[x][0]),
                      "scores": {k: v for k, (v, _) in sc.items() if v >= WORKS_T}}
json.dump(out, open(os.path.join(ROOT, "catalogue", "site_style_tags.json"), "w"), indent=0, ensure_ascii=False)
cnt = {sid: [0, 0] for sid in STY}
for v in out.values():
    for x in v["core"]: cnt[x][0] += 1
    for x in v["works"]: cnt[x][1] += 1
none = sum(1 for v in out.values() if not v["core"] and not v["works"])
print(f"{len(out)} items; untagged {none}; core per style min {min(c[0] for c in cnt.values())} max {max(c[0] for c in cnt.values())}")
for sid, (a, b) in sorted(cnt.items(), key=lambda x: x[1][0]): print(f"  {sid:22s} core {a:4d}  works {b:4d}")

# write the result into the catalogue: items.json gets "site_styles": {"core": [...], "works": [...]},
# items.csv gets site_styles_core / site_styles_works (pipe-separated)
import csv
IP = os.path.join(ROOT, "catalogue", "items.json"); raw = json.load(open(IP))
lst = raw if isinstance(raw, list) else raw["items"]
for i in lst: i["site_styles"] = {"core": out[i["code"]]["core"], "works": out[i["code"]]["works"]}
json.dump(raw, open(IP, "w"), indent=1, ensure_ascii=False)
CP = os.path.join(ROOT, "catalogue", "items.csv")
if os.path.exists(CP):
    rows = list(csv.DictReader(open(CP, encoding="utf-8-sig")))
    for r in rows:
        r.pop("site_styles", None)
        r["site_styles_core"] = "|".join(out[r["code"]]["core"]); r["site_styles_works"] = "|".join(out[r["code"]]["works"])
    with open(CP, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(dict.fromkeys(k for r in rows for k in r))); w.writeheader(); w.writerows(rows)
