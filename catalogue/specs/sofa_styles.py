"""Shared helpers for the 101 style sofas (batches 22-24). Each site style gets one sofa built with
tools/procedural/sofa_kit.sofa from a recipe, and offered in at least 10 upholstery colourways
(the "upholstery" slot lists them; the first is the default). The spec text is composed from the
recipe so it always matches the geometry. `{dims}` is filled from the built item's meta.json."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
TAX = json.load(open(os.path.join(ROOT, "catalogue", "site_taxonomy.json")))
STY = {s["id"]: (f, g, s) for f in TAX["families"] for g in f["groups"] for s in g["styles"]}
MATS = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))


def F(c, n="066"): return f"MAT-FAB-{c}-{n}"
def V(c): return f"MAT-FAB-{c}-084"
def L(c): return f"MAT-LEA-{c}-029"
def B(c="BCL"): return "MAT-FAB-BCL-001" if c == "BCL" else f"MAT-BCL-{c}-001"


ARM = {"track": ("square track arms", "مساند إيد مربعة مستقيمة"),
       "slope": ("arms that rise toward the back", "مساند إيد بتعلى ناحية الضهر"),
       "round": ("fully rounded arms", "مساند إيد مدورة بالكامل"),
       "block": ("wide block arms", "مساند إيد عريضة مصمتة"),
       "pad": ("slim pad arms", "مساند إيد رفيعة"),
       "shelter": ("high shelter arms level with the back", "مساند إيد عالية في مستوى الضهر"),
       "roll": ("low rolled arms", "مساند إيد واطية ملفوفة لبرا"),
       "scroll": ("scroll arms with scrolled fronts", "مساند إيد حلزونية بوش ملفوف"),
       "flare": ("arms that flare outward at the top", "مساند إيد بتفتح لبرا من فوق"),
       "bolster": ("bolster arms", "مساند إيد أسطوانية"),
       "wood": ("open wooden arms with slats", "مساند إيد خشب مفتوحة بشرائح"),
       "cane": ("open wooden arms with woven cane panels", "مساند إيد خشب مفتوحة بحشوة خيزران مجدول"),
       "none": ("no arms", "من غير مساند إيد")}
BACK = {"loose": ("loose welted back cushions", "مساند ضهر سايبة بالبايبينج"),
        "tight": ("a tight upholstered back", "ضهر منجد ثابت"),
        "tufted": ("a diamond-buttoned back with a rolled top", "ضهر كابيتونيه معيّن بزراير وحافة ملفوفة"),
        "channel": ("a vertically channelled back", "ضهر مقسوم قنوات طولية"),
        "camel": ("a camel back with a humped top line", "ضهر جملي بخط علوي مقوّس"),
        "buttoned": ("a tight back with a single row of buttons", "ضهر ثابت بصف زراير واحد"),
        "spindle": ("a turned-spindle wooden back with loose cushions", "ضهر خشب بعواميد مخروطة ومساند سايبة"),
        "slat": ("a slatted wooden back with loose cushions", "ضهر خشب شرائح ومساند سايبة"),
        "cane": ("a caned wooden back with loose cushions", "ضهر خشب بحشوة خيزران ومساند سايبة"),
        "low": ("a low tight back", "ضهر واطي ثابت"),
        "wing": ("a tight back with wings", "ضهر ثابت بجناحين"),
        "arch": ("a tight back with a {arch} arched top", "ضهر ثابت بقوس {arch_ar} من فوق")}
ARCH = {"pointed": ("pointed", "مدبّب"), "cusped": ("cusped (multifoil)", "مفصّص (متعدد الفصوص)")}
CARVE = {"baroque": ("a carved show-wood frame: shell and acanthus crest, scrolled arm consoles and a scalloped apron with a shell drop",
                     "إطار خشب محفور ظاهر: تاج بصدفة وأوراق أكانثس، كوابيل حلزونية على المساند، وحلية تحت القعدة مخرّمة بصدفة متدلية"),
         "rococo": ("a light carved show-wood frame: asymmetric shell crest, C-scrolls and a serpentine apron",
                    "إطار خشب محفور خفيف: تاج صدفة غير متماثل، حلزونات C، وحلية متموجة تحت القعدة"),
         "nouveau": ("carved whiplash lines rising to a bud at the crest, and whiplash arm fronts",
                     "خطوط محفورة متموجة (ويپلاش) طالعة لبرعم في التاج، ونفس الخط على وش المساند"),
         "gothic": ("lancet-arch tracery with trefoils on the back, and posts with crocketed spires",
                    "زخرفة أقواس مدببة بفصوص ثلاثية على الضهر، وأعمدة بقمم مدببة مزخرفة"),
         "mughal": ("a cusped-arch outline on the back and baluster posts with onion finials",
                    "إطار قوس مفصّص على الضهر وأعمدة مخروطة بقمم بصلية")}
LEG = {"taper": ("tapered round legs", "رجول مدورة مسلوبة"), "splay": ("splayed tapered legs", "رجول مسلوبة مايلة لبرا"),
       "square": ("square tapered legs", "رجول مربعة مسلوبة"), "turned": ("turned legs", "رجول مخروطة"),
       "spindle": ("ring-turned legs", "رجول مخروطة بحلقات"), "bun": ("bun feet", "رجول كورية واطية"),
       "ball": ("ball feet", "رجول كور"), "cabriole": ("cabriole legs", "رجول كابريول مقوسة"),
       "sabre": ("sabre legs", "رجول سيف مقوسة"), "hairpin": ("hairpin legs", "رجول دبوس معدن"),
       "metal": ("slim square metal legs", "رجول معدن مربعة رفيعة"), "block": ("low block feet", "رجول بلوك واطية"),
       "bracket": ("bracket feet", "رجول ركنية"), "castor": ("turned legs on brass castors", "رجول مخروطة على عجل نحاس"),
       "sled": ("a bent-tube sled base", "قاعدة زحافة من ماسورة معدن محنية"), "xframe": ("crossed X-frame ends", "قاعدة رجول متقاطعة X")}
SEAT = {"cushions": ("{n} loose welted seat cushions", "{n} مخدات قعدة سايبة بالبايبينج"),
        "bench": ("one long bench seat cushion", "مخدة قعدة واحدة طويلة"),
        "tufted": ("a button-tufted bench seat", "قعدة واحدة كابيتونيه بزراير")}
NUM_AR = {1: "مخدة", 2: "اتنين", 3: "تلات", 4: "أربع", 5: "خمس"}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json")) + \
        glob.glob(os.path.join(os.environ.get("ASSET_OUT_ROOT", "/nonexistent"), "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def slots_present(r):
    s = {"upholstery"}
    if r.get("pillows") or r.get("bolsters") or r.get("fringe") or r.get("tassels") or r.get("welt_accent"): s.add("accent")
    base, leg, arm, back = r.get("base", "legs"), r.get("leg", "taper"), r.get("arm", "track"), r.get("back", "loose")
    metal_legs = {"sled", "hairpin", "metal"}
    if base in ("plinth", "frame", "skirt") or arm in ("wood", "cane") or back in ("cane", "slat", "spindle") or \
            (base in ("legs", "frame") and leg not in metal_legs): s.add("wood")
    if r.get("carve"): s.add("wood")
    if r.get("nailheads") or (base in ("legs", "frame") and leg in metal_legs | {"castor"}): s.add("metal")
    if arm == "cane" or back == "cane": s.add("cane")
    return s


def describe(r, sty_en, sty_ar, base_note=("", "")):
    arm, back, seat = r.get("arm", "track"), r.get("back", "loose"), r.get("seat", "cushions")
    base, leg = r.get("base", "legs"), r.get("leg", "taper")
    n = r.get("seat_n") or (3 if r.get("W", 2.2) - 2 * r.get("arm_w", 0.16) > 1.75 else 2)
    se, sa = SEAT[seat]
    se = se.format(n={2: "two", 3: "three", 4: "four"}.get(n, str(n))); sa = sa.format(n=NUM_AR.get(n, str(n)))
    if base == "legs": be, ba = f"on {LEG[leg][0]}", f"على {LEG[leg][1]}"
    elif base == "frame": be, ba = f"on an exposed wooden rail frame with {LEG[leg][0]}", f"على شاسيه خشب ظاهر و{LEG[leg][1]}"
    elif base == "plinth": be, ba = "on a recessed plinth", "على قاعدة بلينث غاطسة"
    elif base == "skirt": be, ba = "with a tailored skirt to the floor", "بجيبة قماش مفصلة لحد الأرض"
    else: be, ba = "sitting directly on the floor", "قاعدة على الأرض مباشرة"
    if base_note[0]: be += f" ({base_note[0]})"; ba += f" ({base_note[1]})"
    xe, xa = [], []
    if r.get("pillows"): xe.append(f"{r['pillows']} scatter cushions"); xa.append(f"{r['pillows']} خداديات")
    if r.get("bolsters"): xe.append("two seat bolsters"); xa.append("مسندين أسطوانيين على القعدة")
    if r.get("nailheads"): xe.append("nailhead trim"); xa.append("تقفيل مسامير زخرفية")
    if r.get("fringe"): xe.append("bullion fringe along the seat rail"); xa.append("شراشيب على حرف القعدة")
    if r.get("tassels"): xe.append("tassels on the arms"); xa.append("شراريب على المساند")
    if r.get("welt_accent"): xe.append("contrast piping"); xa.append("بايبينج بلون مختلف")
    if r.get("carve"): xe.insert(0, CARVE[r["carve"]][0]); xa.insert(0, CARVE[r["carve"]][1])
    ex_e = (", with " + ", ".join(xe)) if xe else ""; ex_a = ("، مع " + "، و".join(xa)) if xa else ""
    ak = ARCH[r.get("arch", "pointed")]
    BK = (BACK[back][0].replace("{arch}", ak[0]), BACK[back][1].replace("{arch_ar}", ak[1]))
    en = f"{sty_en} sofa: {ARM[arm][0]}, {BK[0]}, {se}, {be}{ex_e}; offered in {len(r['colours'])} upholstery colourways, {{dims}}."
    ar = f"كنبة {sty_ar}: {ARM[arm][1]}، و{BK[1]}، و{sa}، {ba}{ex_a}؛ متاحة بـ{len(r['colours'])} لون تنجيد، {{dims}}."
    return en, ar


def make_items(recipes, fam_code, existing_codes=()):
    items = []
    for r in recipes:
        f, g, s = STY[r["style"]]
        W = r["kit"].get("W", 2.2)
        fc = fam_code[f["id"]] if isinstance(fam_code, dict) else fam_code
        code = f"SOF-{r['abbr']}-{fc}-{round(W * 100):d}"
        assert code not in existing_codes, code
        k = dict(r["kit"]); k["colours"] = r["colours"]
        pres = slots_present(k)
        slots = {"upholstery": r["colours"]}
        for sl in ("accent", "wood", "metal", "cane"):
            if sl in pres:
                slots[sl] = r.get(sl) or {"accent": r["colours"][:4], "wood": ["MAT-WOD-WAL-066", "MAT-WOD-OAK-068"],
                                          "metal": ["MAT-MET-BRS-007", "MAT-MET-BLK-046"], "cane": ["MAT-CAN-WEB-001"]}[sl]
        for sl in ("accent", "wood", "metal", "cane"):
            if sl in r and sl not in pres:
                raise SystemExit(f"{code}: slot {sl} given but the recipe makes no {sl} parts")
        assert len(set(r["colours"])) >= 10, (code, len(set(r["colours"])))
        for sl, opts in slots.items():
            for c in opts: assert c in MATS, (code, sl, c)
        defaults = {sl: v[0] for sl, v in slots.items()}
        en_name, ar_name = s["name_en"], s["name_ar"]
        spec_en, spec_ar = describe(k, en_name, ar_name, r.get("base_note", ("", "")))
        d = dims(code)
        n = r["kit"].get("seat_n") or (1 if r["kit"].get("seat") == "bench" else None)
        seats = r.get("seats") or max(2, min(4, round((W - 2 * r["kit"].get("arm_w", 0.16)) / 0.62)))
        items.append({"code": code, "type": "sofa", "section": "furniture", "form_family": r["abbr"],
                      "name_en": f"{en_name} sofa, {round(W * 100):d} cm", "name_ar": f"كنبة {ar_name}، {round(W * 100):d} سم",
                      "site_style": r["style"], "site_family": f["id"], "site_group": g["id"],
                      "source": {"kind": "procedural", "builder": "sofa_kit.sofa", "params": r["kit"]},
                      "slots": slots, "default_materials": defaults, "colourways": r["colours"],
                      "styles": r["styles"], "rooms": r.get("rooms", ["living"]),
                      "seats": seats, "seat_height": r["kit"].get("seat_h", 0.44),
                      "clearance": {"front": 0.8, "back": 0.0, "left": 0.0, "right": 0.0},
                      "price_tier": r["tier"], "price_sar": r["price"], "price_est": True,
                      "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})
    return items


def existing_sofa_codes(own_spec=None):
    """Codes owned by every other spec file (a style sofa must not reuse one)."""
    out = set()
    for f in glob.glob(os.path.join(HERE, "batch_*.json")):
        if own_spec and os.path.basename(f) == own_spec: continue
        out |= {i["code"] for i in json.load(open(f))["items"]}
    return out
