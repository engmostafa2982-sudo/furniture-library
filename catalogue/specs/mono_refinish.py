"""Shared helper for the monochrome colourway batches (45+).
Each piece is an existing library design that passed QA and review, rebuilt from the same builder and
parameters with a strict black / white / grey finish. Geometry, construction, size and seat height are
the original's; code, name, finish, colours and price are new. Two schemes alternate:
  K  black-led: charcoal or black lacquer, charcoal upholstery, black steel, white marble accents
  W  white-led: white lacquer, fog-grey upholstery, black steel, black marble accents
All prices are estimates (price_est)."""
import json, os, glob, re

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
MATS = {m["code"]: m for m in json.load(open(os.path.join(ROOT, "catalogue", "materials.json")))}
MONO = {"black", "white", "grey", "silver", "clear"}

# material type -> (K scheme, W scheme, alternates)
MAP = {
    "wood":   ("MAT-PNT-CHR-001", "MAT-PNT-WHT-001", ["MAT-PNT-GBK-001", "MAT-PNT-GWH-001"]),
    "paint":  ("MAT-PNT-GBK-001", "MAT-PNT-WHT-001", ["MAT-PNT-CHR-001", "MAT-PNT-GWH-001"]),
    "fabric": ("MAT-FAB-CHR-066", "MAT-FAB-FOG-066", ["MAT-BCL-GRY-001", "MAT-FAB-BLK-066", "MAT-FAB-STN-066"]),
    "leather": ("MAT-LEA-BLK-029", "MAT-LEA-WHT-029", ["MAT-LEA-GRY-029"]),
    "metal":  ("MAT-MET-BLK-046", "MAT-MET-BLK-046", ["MAT-MET-CHR-001", "MAT-MET-SST-001"]),
    "stone":  ("MAT-STN-WHT-021", "MAT-STN-BLK-016", ["MAT-CON-GRY-001"]),
    "ceramic": ("MAT-CER-WHT-001", "MAT-CER-WHT-001", ["MAT-PNT-GBK-001"]),
    "plaster": ("MAT-SLD-WHT-001", "MAT-SLD-WHT-001", ["MAT-CON-GRY-001"]),
    "solid_surface": ("MAT-SLD-SLT-001", "MAT-SLD-WHT-001", []),
    "fibre":  ("MAT-FAB-CHR-066", "MAT-FAB-FOG-066", []),
    "textile": ("MAT-TEX-WRG-002", "MAT-TEX-HRB-001", []),
}
KEEP_SLOTS = {"bedding", "bulb", "light", "wax", "paper", "pages", "canvas"}


def _mono_or(code, fallback):
    m = MATS.get(code)
    return code if m and m["colour_family"] in MONO else fallback


def remap(slots, defaults, scheme):
    out_slots, out_def = {}, {}
    for s, d in defaults.items():
        m = MATS.get(d, {}); t = m.get("type")
        if s in KEEP_SLOTS or t in ("light", "wax", "paper"):
            new = _mono_or(d, "MAT-FAB-WAF-001" if s in ("bedding", "pages") else d)
            if s == "bedding": new = "MAT-FAB-WHT-066"
            alts = []
        elif t == "glass":
            new = _mono_or(d, "MAT-GLS-CLR-001"); alts = []
        elif t in MAP:
            k, w, alts = MAP[t]
            sc = scheme
            if s.startswith("accent") or s in ("band", "shape", "relief", "border", "wire"): sc = "W" if scheme == "K" else "K"
            new = k if sc == "K" else w
            if sc == "W" and m.get("colour_family") in MONO and t not in ("metal",): new = d   # already black/white/grey
            want = {"K": ("black",), "W": ("white",)}[sc]
            for o in slots.get(s, []):
                mo = MATS.get(o, {})
                if t in ("fabric", "textile") and mo.get("type") == t and mo.get("colour_family") in want: new = o; break
            if t == "metal" and m.get("colour_family") == "silver": new = d      # keep chrome / steel
            if t == "metal" and scheme == "W" and s in ("handle",): new = "MAT-MET-CHR-001"
            alts = [a for a in [w if scheme == "K" else k] + alts if a != new]
        else:
            new = _mono_or(d, "MAT-PNT-CHR-001" if scheme == "K" else "MAT-PNT-WHT-001"); alts = []
        out_def[s] = new
        out_slots[s] = [new] + [a for a in dict.fromkeys(alts) if a in MATS]
    return out_slots, out_def


STRIP_EN = r"\b(oak|walnut|smoked|teak|travertine|brass|brushed|rattan|linen|boucle|bouclé|natural|warm|terracotta|cane|caramel|tan|sage|plaster|ash|cream|ivory|sand)\b"
STRIP_AR = ["بلوط", "جوز", "مدخن", "ترافرتين", "نحاس", "راتان", "كتان", "بوكليه", "طبيعي", "تيك", "كريمي", "عاجي"]


def finish_text(defaults):
    seen, en, ar = set(), [], []
    for s, d in defaults.items():
        if d in seen or s in KEEP_SLOTS: continue
        seen.add(d); m = MATS[d]
        en.append(m["name_en"].split(" (")[0].lower()); ar.append(m["name_ar"].split(" (")[0])
    return ", ".join(en), "، ".join(ar)


def base_name(en, ar):
    b_en = en.split(",")[0]
    b_en = re.sub(STRIP_EN, "", b_en, flags=re.I)
    b_en = re.sub(r"\b(Contemporary|Modern|Monochrome)\b", "", b_en)
    b_en = re.sub(r"\s+", " ", b_en).strip(" -")
    b_ar = ar.split("،")[0]
    for w in STRIP_AR + ["مودرن", "كونتمبراري", "معاصر", "معاصرة"]: b_ar = b_ar.replace(w, "")
    b_ar = re.sub(r"\s+", " ", b_ar).strip()
    return b_en[:1].upper() + b_en[1:], b_ar


def taken_codes(exclude=()):
    s = {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, "library", "*", "*", "*", "meta.json"))}
    for f in glob.glob(os.path.join(HERE, "batch_*.json")):
        if os.path.basename(f) in exclude: continue
        try: s |= {i["code"] for i in json.load(open(f))["items"]}
        except Exception: pass
    return s


def new_code(code, taken):
    p = code.split("-"); p[2] = "MON"; n = int(p[3])
    while True:
        c = "-".join(p[:3] + [f"{n:03d}"])
        if c not in taken: taken.add(c); return c
        n += 1


def sources(spec_globs):
    items = {i["code"]: i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json")))}
    rows = []
    for g in spec_globs:
        for f in sorted(glob.glob(os.path.join(HERE, g))):
            for it in json.load(open(f))["items"]:
                i = items.get(it["code"])
                if not i or i["status"] != "approved" or it["source"].get("kind") != "procedural": continue
                if set(i["colours"]) <= MONO: continue
                rows.append(it)
    # round-robin over types so each batch is varied
    by = {}
    for r in rows: by.setdefault(r["type"], []).append(r)
    out = []
    while any(by.values()):
        for t in sorted(by):
            if by[t]: out.append(by[t].pop(0))
    return out


def make(batch_label, out_name, picks, taken):
    res = []
    for n, it in enumerate(picks):
        scheme = "K" if n % 2 == 0 else "W"
        slots, defaults = remap(it["slots"], it["default_materials"], scheme)
        f_en, f_ar = finish_text(defaults)
        b_en, b_ar = base_name(it["name_en"], it["name_ar"])
        word_en = "black" if scheme == "K" else "white"
        word_ar = "أسود" if scheme == "K" else "أبيض"
        code = new_code(it["code"], taken)
        d = dict(it)
        d.update({"code": code, "form_family": "MON", "styles": ["modern"],
                  "name_en": f"Monochrome {b_en[:1].lower() + b_en[1:]}, {word_en}",
                  "name_ar": f"{b_ar} مونوكروم، {word_ar}",
                  "slots": slots, "default_materials": defaults, "price_est": True,
                  "spec_en": f"{b_en} in a monochrome {word_en}-led finish: {f_en}. Same construction and size as library piece {it['code']}.",
                  "spec_ar": f"{b_ar} بتشطيب مونوكروم {word_ar}: {f_ar}. نفس التصنيع والمقاس بتوع القطعة {it['code']} في المكتبة.",
                  "refinish_of": it["code"]})
        res.append(d)
    assert len({r["code"] for r in res}) == len(res)
    json.dump({"batch": batch_label, "items": res}, open(os.path.join(HERE, out_name), "w"), indent=1, ensure_ascii=False)
    return res
