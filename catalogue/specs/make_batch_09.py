"""Writes batch_09_doors.json (door sets, 40 items, all six styles).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_09.py
All 40 are procedural (owned) door sets from one parametric builder, tools/procedural/doors.py;
the material slots of each item come from door_cfg.door_slots, the same function the builder
checks itself against."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "procedural"))
from door_cfg import full, door_slots

OAK, LOAK, WAL, SMK = "MAT-WOD-OAK-049", "MAT-WOD-OAK-068", "MAT-WOD-WAL-066", "MAT-WOD-SMK-068"
PW, GRG, CHP, SGE, BLS = "MAT-PNT-WHT-001", "MAT-PNT-GRG-001", "MAT-PNT-CHR-001", "MAT-PNT-SGE-001", "MAT-PNT-BLS-001"
SKY, TEA, TER, CHK = "MAT-PNT-SKY-001", "MAT-PNT-TEA-001", "MAT-PNT-TER-001", "MAT-PNT-CHK-001"
BLK, BRS, PBK = "MAT-MET-BLK-046", "MAT-MET-BRS-007", "MAT-PNT-BLK-001"
CLR, OPL, BRZ = "MAT-GLS-CLR-001", "MAT-GLS-OPL-001", "MAT-GLS-BRZ-001"
MB, MW, TRV, MRB = "MAT-STN-BLK-016", "MAT-STN-WHT-021", "MAT-STN-TRV-009", "MAT-STN-MRB-014"
CAN = "MAT-CAN-WEB-001"
WOODS = [OAK, LOAK, WAL, SMK]
PAINTS = [PW, GRG, CHP, SGE, BLS, SKY, TEA, TER]
FIN = WOODS + PAINTS
INTERIOR = ["living", "majlis", "master_bedroom", "dining", "home_office", "entrance"]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


MECH_EN = {"hinged": "hinged", "pivot": "centre-pivot (floor spring and top pivot)", "pocket": "sliding pocket (in a steel pocket cassette inside the wall)",
           "barn": "sliding on an exposed black steel track"}
MECH_AR = {"hinged": "مفصلي", "pivot": "محوري (زنبرك أرضي ومحور علوي)", "pocket": "منزلق داخل الجدار (في صندوق جيب فولاذي)", "barn": "منزلق على مجرى فولاذي أسود ظاهر"}


def door(code, fam, en, ar, cfg, defaults, styles, rooms, tier, price, desc_en, desc_ar, opts=None):
    c = full(cfg); slots = door_slots(cfg)
    base = {"door": FIN, "frame": FIN + [PBK, BLK], "handle": [BLK, BRS], "glass": [CLR, OPL, BRZ],
            "insert": FIN + [BRS, BLK], "track": [BLK], "threshold": [MB, MW, TRV, MRB]}
    base.update(opts or {})
    so = {s: list(dict.fromkeys([defaults[s]] + base[s])) for s in slots}
    assert set(defaults) == set(slots), (code, sorted(defaults), slots)
    W, H, t, wall, n = c["W"], c["H"], c["t"], c["wall"], c["leaves"]
    lw = W / n
    if c["mech"] == "barn":
        ow, oh = W - 0.10, H - 0.04
    else:
        ow, oh = W + 2 * (0.003 + c["lt"]), H + (0.028 if c["threshold"] else 0.008) + 0.003 + c["lt"]
    leaf_en = f"{'two leaves' if n == 2 else 'leaf'} {lw * 1000:.0f} x {H * 1000:.0f} x {t * 1000:.0f} mm"
    leaf_ar = f"{'ضلفتان' if n == 2 else 'ضلفة'} {lw * 1000:.0f} × {H * 1000:.0f} × {t * 1000:.0f} مم"
    tail_en = (f" Door set, {MECH_EN[c['mech']]}: {leaf_en}, for a {wall * 1000:.0f} mm wall; structural opening about "
               f"{ow * 1000:.0f} x {oh * 1000:.0f} mm{' (arched head)' if c['shape'] in ('round', 'pointed') else ''}. Hardware shown; lock, hinges or pivots and seals to the joiner's schedule.")
    tail_ar = (f" طقم باب {MECH_AR[c['mech']]}: {leaf_ar}، لجدار {wall * 1000:.0f} مم؛ الفتحة الإنشائية حوالي "
               f"{ow * 1000:.0f} × {oh * 1000:.0f} مم{' (رأس مقوس)' if c['shape'] in ('round', 'pointed') else ''}. المقابض موضحة؛ القفل والمفصلات أو المحاور والعوازل حسب جدول النجار.")
    if c["mech"] in ("pocket", "barn"): clr = C(0.3, 0.3, 0.0, W if c["mech"] == "barn" else 0.0)
    elif c["mech"] == "pivot": clr = C(W * 0.75, W * 0.75)
    else: clr = C(lw, 0.0)
    items.append({"code": code, "type": "door", "section": "architectural", "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": {"kind": "procedural", "builder": "doors.door_set", "params": cfg, "vertical_grain": ["door", "frame"]},
                  "slots": so, "default_materials": defaults, "styles": styles, "rooms": rooms, "seats": None, "seat_height": None,
                  "clearance": clr, "price_tier": tier, "price_sar": price, "price_est": True,
                  "spec_en": desc_en + tail_en, "spec_ar": desc_ar + tail_ar})


MO, WC, MC, MA, BO, SC = ["modern"], ["warm_contemporary"], ["modern_classic"], ["modern_arabic"], ["bohemian"], ["scandinavian"]

# ================================================================== MODERN
door("DOR-GRH-STR-090", "STR", "Flush door with horizontal V-grooves, charcoal, concealed frame, 90 x 240",
     "باب مسطح بحزوز أفقية، فحمي، بحلق مخفي، 90 × 240",
     dict(W=0.90, H=2.40, frame="concealed", lt=0.02, design="grooves", groove_dir="h", pitch=0.30),
     {"door": CHP, "frame": CHP, "handle": BLK}, MO, INTERIOR + ["children_bedroom"], "premium", 3400,
     "Solid-core flush leaf in charcoal matt lacquer with V-grooves every 300 mm on both faces, flush-finish concealed aluminium frame (no architrave), black lever on a slim rose.",
     "ضلفة مصمتة بلاكيه فحمي مطفي مع حزوز على شكل V كل 300 مم على الوجهين، حلق ألمنيوم مخفي مستوٍ مع الجدار (بدون إطار زخرفي)، ومقبض أسود على قاعدة رفيعة.")
door("DOR-GRV-STR-090", "STR", "Flush door with vertical V-grooves, greige, concealed frame, 90 x 240",
     "باب مسطح بحزوز عمودية، جريج، بحلق مخفي، 90 × 240",
     dict(W=0.90, H=2.40, frame="concealed", lt=0.02, design="grooves", groove_dir="v", pitch=0.10),
     {"door": GRG, "frame": GRG, "handle": BLK}, MO, INTERIOR, "premium", 3400,
     "Solid-core flush leaf in greige satin lacquer with vertical V-grooves at 100 mm on both faces, concealed aluminium frame, black lever.",
     "ضلفة مصمتة بلاكيه جريج نصف لامع مع حزوز عمودية كل 100 مم على الوجهين، حلق ألمنيوم مخفي، ومقبض أسود.")
door("DOR-PVT-STR-120", "STR", "Oversized pivot door, smoked oak, long black pull, 120 x 270",
     "باب محوري كبير، بلوط مدخن، مقبض سحب أسود طويل، 120 × 270",
     dict(W=1.20, H=2.70, t=0.055, mech="pivot", frame="concealed", lt=0.015, handle="pull", pull_len=1.2),
     {"door": SMK, "frame": PBK, "handle": BLK}, MO + WC, ["living", "majlis", "master_bedroom", "entrance"], "luxury", 16500,
     "Engineered 55 mm leaf in smoked-oak veneer, offset centre pivot with hydraulic floor spring (90-degree hold-open), slim black aluminium frame, 1200 mm round black pull bar on both faces.",
     "ضلفة هندسية 55 مم بقشرة البلوط المدخن، محور مركزي مزاح مع زنبرك أرضي هيدروليكي (تثبيت عند 90 درجة)، حلق ألمنيوم أسود رفيع، ومقبض سحب دائري أسود بطول 1200 مم على الوجهين.")
door("DOR-STL-STR-090", "STR", "Black steel-framed glass door, 8 panes, 90 x 240",
     "باب زجاج بإطار فولاذي أسود، 8 ألواح، 90 × 240",
     dict(W=0.90, H=2.40, t=0.04, frame="steel", lt=0.04, design="grid", grid=(2, 4), stile=0.05, rails=(0.10, 0.05), bar=0.022, beads=False),
     {"door": PBK, "frame": PBK, "handle": BLK, "glass": CLR}, MO, ["living", "dining", "home_office", "master_bedroom"], "luxury", 7800,
     "Slim-profile black powder-coated steel leaf (50 mm stiles, 22 mm glazing bars) with eight panes of 6 mm toughened clear glass, matching steel frame, black lever.",
     "ضلفة من الفولاذ بمقاطع رفيعة مطلية بالبودرة الأسود (قوائم 50 مم وفواصل 22 مم) مع ثمانية ألواح زجاج شفاف مقسّى 6 مم، حلق فولاذي مطابق، ومقبض أسود.",
     {"door": [PBK, BLK, CHP, BRS], "frame": [PBK, BLK, CHP]})
door("DOR-STL-STR-160", "STR", "Black steel-framed glass double doors, 160 x 240",
     "باب مزدوج زجاج بإطار فولاذي أسود، 160 × 240",
     dict(W=1.60, H=2.40, leaves=2, t=0.04, frame="steel", lt=0.04, design="grid", grid=(2, 4), stile=0.05, rails=(0.10, 0.05), bar=0.022, beads=False),
     {"door": PBK, "frame": PBK, "handle": BLK, "glass": CLR}, MO, ["living", "dining", "home_office", "majlis"], "luxury", 13900,
     "Pair of slim black steel leaves with eight 6 mm toughened clear panes each, flush bolts on the fixed leaf, steel frame, black levers on both leaves.",
     "ضلفتان من الفولاذ الأسود بمقاطع رفيعة، في كل منهما ثمانية ألواح زجاج شفاف مقسّى 6 مم، مزلاج مخفي في الضلفة الثابتة، حلق فولاذي، ومقابض سوداء على الضلفتين.",
     {"door": [PBK, BLK, CHP, BRS], "frame": [PBK, BLK, CHP]})
door("DOR-PKT-STR-090", "STR", "Flush pocket sliding door, white, 90 x 240",
     "باب منزلق داخل الجدار، مسطح، أبيض، 90 × 240",
     dict(W=0.90, H=2.40, mech="pocket", frame="flat", aw=0.06, handle="flush"),
     {"door": PW, "frame": PW, "handle": BLK}, MO + SC, INTERIOR + ["children_bedroom"], "premium", 3900,
     "Flush white satin-lacquered leaf sliding into a galvanised steel pocket cassette (soft-close both ways), flat 60 mm architraves, recessed flush pulls on both faces.",
     "ضلفة مسطحة بلاكيه أبيض نصف لامع تنزلق داخل صندوق جيب فولاذي مجلفن (إغلاق هادئ في الاتجاهين)، إطارات مسطحة 60 مم، ومقابض غائرة على الوجهين.")
door("DOR-RED-STR-090", "STR", "Reeded-glass door in a black aluminium frame, 90 x 240",
     "باب زجاج مضلّع بإطار ألمنيوم أسود، 90 × 240",
     dict(W=0.90, H=2.40, frame="concealed", lt=0.02, design="rows", kinds="reeded", stile=0.07, rails=(0.10, 0.07)),
     {"door": PBK, "frame": PBK, "handle": BLK, "glass": CLR}, MO, ["living", "master_bedroom", "home_office", "dining"], "premium", 5600,
     "Black anodised aluminium leaf frame (70 mm stiles) glazed full height with 8 mm toughened reeded (fluted) glass for privacy with light, concealed frame, black lever.",
     "إطار ضلفة من الألمنيوم الأسود المؤكسد (قوائم 70 مم) بزجاج مضلّع مقسّى 8 مم بكامل الارتفاع يمنح الخصوصية مع مرور الضوء، حلق مخفي، ومقبض أسود.",
     {"door": [PBK, BLK, CHP, BRS], "frame": [PBK, BLK, CHP, PW]})

# ================================================================== WARM CONTEMPORARY
door("DOR-SHK-STR-090", "STR", "Oak shaker door, one panel, 90 x 220",
     "باب شيكر من البلوط بحشوة واحدة، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", kinds="panel", stile=0.11, rails=(0.20, 0.11)),
     {"door": OAK, "frame": OAK, "handle": BRS}, WC + SC, INTERIOR + ["children_bedroom"], "premium", 2700,
     "Solid oak stiles and rails with one flat recessed panel (shaker), natural matt lacquer, oak lining and flat 70 mm architraves, brushed-brass lever.",
     "قوائم وعوارض من البلوط الصلب مع حشوة مسطحة غائرة واحدة (طراز شيكر)، ورنيش مطفي طبيعي، حلق بلوط وإطارات مسطحة 70 مم، ومقبض نحاسي مصقول.")
door("DOR-FLT-STR-090", "STR", "Fluted walnut door, 90 x 240",
     "باب جوز مضلّع، 90 × 240",
     dict(W=0.90, H=2.40, design="flutes"),
     {"door": WAL, "frame": WAL, "handle": BRS}, WC + MO, ["living", "majlis", "master_bedroom", "dining"], "luxury", 4600,
     "Solid-core leaf faced on both sides with walnut-veneered half-round flutes at 16 mm pitch, walnut lining and flat architraves, brushed-brass lever.",
     "ضلفة مصمتة مكسوة على الوجهين بتضليع نصف دائري بقشرة الجوز كل 16 مم، حلق وإطارات مسطحة من الجوز، ومقبض نحاسي مصقول.")
door("DOR-CHN-STR-100", "STR", "Smoked oak door with brass pull channel, 100 x 240",
     "باب بلوط مدخن بمجرى سحب نحاسي، 100 × 240",
     dict(W=1.00, H=2.40, frame="concealed", lt=0.02, design="channel", handle="none"),
     {"door": SMK, "frame": SMK, "handle": BRS}, WC + MO, ["living", "majlis", "master_bedroom", "home_office"], "premium", 4900,
     "Flush leaf in smoked-oak veneer with a full-depth 35 x 1100 mm finger-pull channel lined in brushed brass near the lock edge (magnetic latch), concealed frame.",
     "ضلفة مسطحة بقشرة البلوط المدخن مع مجرى سحب للأصابع 35 × 1100 مم مبطن بالنحاس المصقول قرب حافة القفل (لسان مغناطيسي)، حلق مخفي.")
door("DOR-BRN-STR-100", "STR", "Oak plank barn door on a black steel track, 100 x 220",
     "باب حظيرة من ألواح البلوط على مجرى فولاذي أسود، 100 × 220",
     dict(W=1.00, H=2.20, t=0.04, mech="barn", design="planks", pitch=0.14, handle="pull", pull_len=0.45),
     {"door": OAK, "frame": OAK, "handle": BLK, "track": BLK}, WC + BO, ["living", "master_bedroom", "home_office", "dining"], "premium", 4200,
     "Vertical tongue-and-groove oak planks on a stable core, hung on a 2.25 m flat black steel track with two wheel hangers and soft-close stops, black pull bar; covers a 900 mm opening with oak lining and architrave.",
     "ألواح بلوط عمودية معشقة على قلب ثابت، معلقة على مجرى فولاذي أسود مسطح بطول 2.25 م بعجلتين ومصدات إغلاق هادئ، ومقبض سحب أسود؛ يغطي فتحة 900 مم مع حلق وإطار من البلوط.")
door("DOR-FRN-STR-140", "STR", "Oak French doors, three panes each, 140 x 240",
     "باب فرنسي مزدوج من البلوط بثلاثة ألواح زجاج لكل ضلفة، 140 × 240",
     dict(W=1.40, H=2.40, leaves=2, design="grid", grid=(1, 3), stile=0.10, rails=(0.22, 0.10), bar=0.05),
     {"door": OAK, "frame": OAK, "handle": BRS, "glass": CLR}, WC, ["living", "dining", "majlis", "home_office"], "premium", 7200,
     "Pair of solid oak glazed leaves, three 6 mm toughened clear panes each with oak beads, oak lining and flat architraves, brushed-brass levers.",
     "ضلفتان من البلوط الصلب بزجاج، ثلاثة ألواح شفافة مقسّاة 6 مم لكل ضلفة مع حواف بلوط، حلق وإطارات مسطحة من البلوط، ومقابض نحاسية مصقولة.")
door("DOR-PKT-STR-160", "STR", "Double pocket doors with reeded glass, smoked oak, 160 x 240",
     "باب مزدوج منزلق داخل الجدار بزجاج مضلّع، بلوط مدخن، 160 × 240",
     dict(W=1.60, H=2.40, leaves=2, mech="pocket", design="rows", kinds="reeded", stile=0.09, rails=(0.12, 0.09), handle="flush"),
     {"door": SMK, "frame": SMK, "handle": BRS, "glass": CLR}, WC + MO, ["living", "dining", "majlis"], "luxury", 9800,
     "Two smoked-oak framed leaves with 8 mm reeded glass sliding into twin pocket cassettes, soft-close and synchronised, flat architraves, recessed brass flush pulls.",
     "ضلفتان بإطار من البلوط المدخن وزجاج مضلّع 8 مم تنزلقان داخل صندوقي جيب، بإغلاق هادئ وحركة متزامنة، إطارات مسطحة، ومقابض نحاسية غائرة.")
door("DOR-ARC-CRV-090", "CRV", "Arched oak door with arched panel, 90 x 240",
     "باب بلوط مقوس بحشوة مقوسة، 90 × 240",
     dict(W=0.90, H=2.40, shape="round", design="rows", kinds="panel", stile=0.11, rails=(0.20, 0.11)),
     {"door": OAK, "frame": OAK, "handle": BRS}, WC + BO, INTERIOR, "premium", 3900,
     "Round-headed solid oak leaf with one arched recessed panel, arched oak lining and flat architrave, brushed-brass lever.",
     "ضلفة من البلوط الصلب برأس نصف دائري وحشوة غائرة مقوسة، حلق وإطار مسطح مقوسان من البلوط، ومقبض نحاسي مصقول.")

# ================================================================== MODERN CLASSIC
door("DOR-2PN-CLS-090", "CLS", "Two-panel raised-moulded door, white, 90 x 220",
     "باب بحشوتين بارزتين بإطارات، أبيض، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", rows=(0.7, 1.3), kinds="panel", raised=True, mould=True, frame="moulded", aw=0.08, cap=True, handle="lever_c"),
     {"door": PW, "frame": PW, "handle": BRS}, MC, INTERIOR, "premium", 2900,
     "Solid-core leaf with two raised and fielded panels framed by bolection mouldings on both faces, white satin lacquer, moulded architraves with a cornice cap, aged-brass curved lever.",
     "ضلفة مصمتة بحشوتين بارزتين بإطارات زخرفية على الوجهين، لاكيه أبيض نصف لامع، إطارات زخرفية مع تاج كورنيش، ومقبض نحاسي معتّق منحنٍ.")
door("DOR-4PN-CLS-090", "CLS", "Four-panel raised-moulded door, white, 90 x 220",
     "باب بأربع حشوات بارزة، أبيض، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", rows=(0.8, 1.4), cols=2, kinds="panel", raised=True, mould=True, frame="moulded", aw=0.08, cap=True, handle="lever_c"),
     {"door": PW, "frame": PW, "handle": BRS}, MC, INTERIOR, "premium", 3100,
     "Four raised and fielded panels with bolection mouldings on both faces, white satin lacquer, moulded architraves with cornice cap, aged-brass lever.",
     "أربع حشوات بارزة بإطارات زخرفية على الوجهين، لاكيه أبيض نصف لامع، إطارات زخرفية مع تاج كورنيش، ومقبض نحاسي معتّق.")
door("DOR-5PN-CLS-090", "CLS", "Five-panel door, greige, 90 x 220",
     "باب بخمس حشوات أفقية، جريج، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", rows=(1, 1, 1, 1, 1), kinds="panel", stile=0.11, rails=(0.18, 0.11), mull=0.08, frame="moulded", aw=0.07, handle="lever_c"),
     {"door": GRG, "frame": GRG, "handle": BRS}, MC + WC, INTERIOR, "premium", 2800,
     "Five equal flat recessed horizontal panels, greige satin lacquer, moulded architraves, aged-brass lever.",
     "خمس حشوات أفقية غائرة متساوية، لاكيه جريج نصف لامع، إطارات زخرفية، ومقبض نحاسي معتّق.")
door("DOR-FRN-CLS-140", "CLS", "Classic French doors with glazing bars and raised base panels, 140 x 240",
     "باب فرنسي كلاسيكي مزدوج بفواصل زجاج وحشوات سفلية بارزة، 140 × 240",
     dict(W=1.40, H=2.40, leaves=2, design="grid", grid=(2, 4), bottom=0.45, bottom_kind="panel", raised=True, mould=True, stile=0.10, rails=(0.20, 0.10), bar=0.03, frame="moulded", aw=0.08, cap=True, handle="lever_c"),
     {"door": PW, "frame": PW, "handle": BRS, "glass": CLR}, MC, ["living", "dining", "majlis", "entrance"], "luxury", 8400,
     "Pair of white lacquered leaves, each with eight 6 mm toughened clear panes between moulded glazing bars over a raised and fielded base panel, moulded architraves with cornice, aged-brass levers.",
     "ضلفتان بلاكيه أبيض، في كل منهما ثمانية ألواح زجاج شفاف مقسّى 6 مم بين فواصل زخرفية فوق حشوة سفلية بارزة، إطارات زخرفية مع كورنيش، ومقابض نحاسية معتّقة.")
door("DOR-DBL-CLS-140", "CLS", "Double interior raised-panel doors, white, 140 x 260",
     "باب داخلي مزدوج بحشوات بارزة، أبيض، 140 × 260",
     dict(W=1.40, H=2.60, leaves=2, design="rows", rows=(0.8, 1.6), kinds="panel", raised=True, mould=True, frame="moulded", aw=0.09, cap=True, handle="lever_c"),
     {"door": PW, "frame": PW, "handle": BRS}, MC, ["majlis", "living", "dining", "master_bedroom"], "luxury", 9500,
     "Pair of tall solid-core leaves, two raised and fielded panels each with bolection mouldings on both faces, white satin lacquer, 90 mm moulded architraves with cornice cap, aged-brass levers.",
     "ضلفتان طويلتان مصمتتان بحشوتين بارزتين لكل منهما بإطارات زخرفية على الوجهين، لاكيه أبيض نصف لامع، إطارات زخرفية 90 مم مع تاج كورنيش، ومقابض نحاسية معتّقة.")
door("DOR-ARP-CLS-090", "CLS", "Door with arched-top raised panels, white, 90 x 240",
     "باب بحشوات بارزة ذات رؤوس مقوسة، أبيض، 90 × 240",
     dict(W=0.90, H=2.40, design="rows", rows=(0.8, 1.5), kinds="panel", cell_shape="round", raised=True, mould=True, frame="moulded", aw=0.08, cap=True, handle="lever_c"),
     {"door": PW, "frame": PW, "handle": BRS}, MC + MA, INTERIOR, "premium", 3400,
     "Two round-topped raised and fielded panels with bolection mouldings on both faces, white satin lacquer, moulded architraves with cornice cap, aged-brass lever.",
     "حشوتان بارزتان برؤوس نصف دائرية بإطارات زخرفية على الوجهين، لاكيه أبيض نصف لامع، إطارات زخرفية مع تاج كورنيش، ومقبض نحاسي معتّق.")
door("DOR-BOI-CLS-100", "CLS", "Tall boiserie-style door, greige, 100 x 260",
     "باب طويل بطراز البواسري، جريج، 100 × 260",
     dict(W=1.00, H=2.60, design="rows", rows=(0.6, 1.9), kinds="panel", raised=True, mould=True, stile=0.13, mull=0.12, frame="moulded", aw=0.09, cap=True, handle="lever_c"),
     {"door": GRG, "frame": GRG, "handle": BRS}, MC, ["majlis", "living", "master_bedroom", "entrance"], "luxury", 3900,
     "Tall solid-core leaf with a long upper and a short lower raised panel in boiserie proportions, bolection mouldings both faces, greige satin lacquer, 90 mm moulded architraves with cornice, aged-brass lever.",
     "ضلفة طويلة مصمتة بحشوة علوية طويلة وأخرى سفلية قصيرة بنِسب البواسري، إطارات زخرفية على الوجهين، لاكيه جريج نصف لامع، إطارات 90 مم مع كورنيش، ومقبض نحاسي معتّق.")

# ================================================================== MODERN ARABIC
door("DOR-MJL-CRV-180", "CRV", "Arched majlis double doors with geometric star relief, walnut, 180 x 270",
     "باب مجلس مزدوج مقوس بزخرفة نجمية هندسية، جوز، 180 × 270",
     dict(W=1.80, H=2.70, leaves=2, t=0.055, wall=0.20, shape="round", design="rows", rows=(0.7, 1.6), kinds="panel", relief="geo", cell=0.11,
          frame="wide", aw=0.14, handle="ring"),
     {"door": WAL, "frame": WAL, "handle": BRS, "insert": SMK}, MA, ["majlis", "living", "entrance"], "luxury", 26000,
     "Pair of solid walnut leaves under a round arch, panels with an applied eight-point-star geometric relief in smoked oak on both faces, wide stepped walnut architrave, aged-brass ring pulls on round backplates.",
     "ضلفتان من الجوز الصلب تحت قوس نصف دائري، حشوات بزخرفة هندسية بارزة من النجوم الثمانية من البلوط المدخن على الوجهين، إطار جوز عريض متدرج، ومقابض حلقية نحاسية معتّقة على قواعد دائرية.")
door("DOR-GEO-STR-090", "STR", "Door with geometric star relief panel, oak and walnut, 90 x 240",
     "باب بحشوة زخرفية هندسية نجمية، بلوط وجوز، 90 × 240",
     dict(W=0.90, H=2.40, design="rows", kinds="panel", relief="geo", cell=0.10, stile=0.12, rails=(0.22, 0.12), frame="wide", aw=0.10),
     {"door": OAK, "frame": OAK, "handle": BRS, "insert": WAL}, MA, INTERIOR, "premium", 5400,
     "Solid oak frame with one full-height panel carrying an applied eight-point-star relief in walnut on both faces, wide stepped oak architrave, brushed-brass lever.",
     "إطار من البلوط الصلب بحشوة بكامل الارتفاع عليها زخرفة نجمية ثمانية بارزة من الجوز على الوجهين، إطار بلوط عريض متدرج، ومقبض نحاسي مصقول.")
door("DOR-MSH-STR-090", "STR", "Mashrabiya lattice door with opal glass, walnut, 90 x 240",
     "باب مشربية بزجاج أوبال، جوز، 90 × 240",
     dict(W=0.90, H=2.40, design="rows", kinds="lattice", stile=0.12, rails=(0.25, 0.12), frame="wide", aw=0.10, handle="lever_c"),
     {"door": WAL, "frame": WAL, "handle": BRS, "insert": WAL, "glass": OPL}, MA, ["majlis", "living", "dining", "entrance"], "luxury", 6200,
     "Solid walnut frame with a CNC-cut eight-point-star mashrabiya lattice panel backed by 5 mm opal glass (light through, no view), wide stepped architrave, aged-brass lever.",
     "إطار من الجوز الصلب بحشوة مشربية من النجوم الثمانية مقطوعة آليًا ومدعومة بزجاج أوبال 5 مم (يمرر الضوء ويحجب الرؤية)، إطار عريض متدرج، ومقبض نحاسي معتّق.")
door("DOR-MSH-CRV-160", "CRV", "Arched double mashrabiya doors, walnut, 160 x 260",
     "باب مشربية مزدوج مقوس، جوز، 160 × 260",
     dict(W=1.60, H=2.60, leaves=2, shape="round", design="rows", rows=(0.7, 1.6), kinds=["panel", "lattice"], frame="wide", aw=0.12, handle="ring"),
     {"door": WAL, "frame": WAL, "handle": BRS, "insert": WAL, "glass": OPL}, MA, ["majlis", "living", "dining"], "luxury", 16500,
     "Pair of solid walnut leaves under a round arch: arched upper mashrabiya lattice panels over opal glass, flat lower panels, wide stepped architrave, aged-brass ring pulls.",
     "ضلفتان من الجوز الصلب تحت قوس نصف دائري: حشوات علوية مقوسة من المشربية فوق زجاج أوبال وحشوات سفلية مسطحة، إطار عريض متدرج، ومقابض حلقية نحاسية معتّقة.")
door("DOR-ENT-CRV-200", "CRV", "Arched main entrance double door with brass studs, walnut, 200 x 290",
     "باب مدخل رئيسي مزدوج مقوس بمسامير نحاسية، جوز، 200 × 290",
     dict(W=2.00, H=2.90, leaves=2, t=0.065, wall=0.25, shape="round", design="flush", studs=True, stud_pitch=0.18, threshold=True,
          frame="wide", aw=0.14, handle="ring"),
     {"door": WAL, "frame": WAL, "handle": BRS, "threshold": MB}, MA + MC, ["entrance"], "luxury", 38000,
     "Pair of 65 mm solid walnut leaves on a steel-reinforced core under a round arch, aged-brass dome studs at 180 mm, large ring knockers, black marble threshold, wide stepped walnut frame; multipoint lock and security hinges by the supplier.",
     "ضلفتان من الجوز الصلب 65 مم على قلب مقوّى بالفولاذ تحت قوس نصف دائري، مسامير قبابية نحاسية معتّقة كل 180 مم، مطارق حلقية كبيرة، عتبة رخام أسود، وإطار جوز عريض متدرج؛ قفل متعدد النقاط ومفصلات أمان من المورد.")
door("DOR-NJD-STR-090", "STR", "Najdi-inspired painted door with triangle relief, teal, 90 x 220",
     "باب ملوّن مستوحى من الأبواب النجدية بزخرفة مثلثات، أزرق مخضر، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", rows=(1, 1), kinds="panel", relief="tri", stile=0.12, rails=(0.18, 0.12), handle="ring"),
     {"door": TEA, "frame": TEA, "handle": BRS, "insert": PW}, MA + BO, ["majlis", "living", "entrance", "children_bedroom"], "premium", 4800,
     "Painted solid wood leaf in deep teal with two panels carrying rows of raised triangles in off-white (inspired by the geometry of traditional Najdi doors; original design), aged-brass ring pull, flat architraves.",
     "ضلفة خشب صلب مطلية بالأزرق المخضر الداكن بحشوتين عليهما صفوف من المثلثات البارزة بالأبيض العاجي (مستوحاة من هندسة الأبواب النجدية التقليدية؛ تصميم أصلي)، مقبض حلقي نحاسي معتّق، وإطارات مسطحة.")
door("DOR-PNT-CRV-100", "CRV", "Pointed-arch door with geometric relief, smoked oak, 100 x 250",
     "باب بقوس مدبب وزخرفة هندسية، بلوط مدخن، 100 × 250",
     dict(W=1.00, H=2.50, shape="pointed", design="rows", rows=(0.8, 1.5), kinds="panel", relief="geo", cell=0.10, frame="wide", aw=0.11, handle="lever_c"),
     {"door": SMK, "frame": SMK, "handle": BRS, "insert": BRS}, MA, ["majlis", "living", "entrance"], "luxury", 6900,
     "Pointed-arch solid smoked-oak leaf with two panels carrying an applied eight-point-star relief in brushed brass on both faces, wide stepped pointed-arch architrave, aged-brass lever.",
     "ضلفة من البلوط المدخن الصلب بقوس مدبب وحشوتين عليهما زخرفة نجمية ثمانية بارزة من النحاس المصقول على الوجهين، إطار عريض متدرج بقوس مدبب، ومقبض نحاسي معتّق.")
door("DOR-PVT-STR-140", "STR", "Pivot entrance door with brass mashrabiya strip, 140 x 300",
     "باب مدخل محوري بشريط مشربية نحاسي، 140 × 300",
     dict(W=1.40, H=3.00, t=0.065, wall=0.25, mech="pivot", frame="concealed", lt=0.015, design="strip", kinds="lattice", strip_w=0.24,
          stile=0.10, rails=(0.30, 0.30), threshold=True, handle="pull", pull_len=1.4),
     {"door": SMK, "frame": PBK, "handle": BRS, "insert": BRS, "glass": BRZ, "threshold": MB}, MA + MO, ["entrance"], "luxury", 42000,
     "65 mm insulated pivot leaf in smoked-oak veneer with a full-height 240 mm strip of brushed-brass mashrabiya lattice over bronze glass, 1400 mm brass pull bar both faces, black marble threshold, concealed frame; multipoint lock by the supplier.",
     "ضلفة محورية معزولة 65 مم بقشرة البلوط المدخن مع شريط مشربية من النحاس المصقول بعرض 240 مم وبكامل الارتفاع فوق زجاج برونزي، مقبض سحب نحاسي 1400 مم على الوجهين، عتبة رخام أسود، وحلق مخفي؛ قفل متعدد النقاط من المورد.")

# ================================================================== BOHEMIAN
door("DOR-CAN-STR-090", "STR", "Cane-panel door, oak, 90 x 220",
     "باب بحشوات من شبك الخيزران، بلوط، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", rows=(1, 1), kinds="cane", stile=0.10, rails=(0.18, 0.10), handle="knob"),
     {"door": OAK, "frame": OAK, "handle": BRS, "insert": CAN}, BO + SC, ["living", "master_bedroom", "dining", "home_office"], "premium", 3600,
     "Solid oak frame with two open Vienna-cane webbing panels held by oak beads (sees through; for wardrobes, studies and room dividers rather than private rooms), oak architraves, brass knob.",
     "إطار من البلوط الصلب بحشوتين من شبك الخيزران الفييني المفتوح مثبتتين بحواف بلوط (شفافة جزئيًا؛ للخزائن والمكاتب والفواصل لا للغرف الخاصة)، إطارات بلوط، ومقبض نحاسي دائري.",
     {"insert": [CAN]})
door("DOR-LVR-STR-080", "STR", "Louvred door, sage, 80 x 220",
     "باب بشرائح مائلة، أخضر مريمي، 80 × 220",
     dict(W=0.80, H=2.20, design="rows", rows=(1, 1), kinds="louvre", stile=0.10, rails=(0.18, 0.10), handle="knob"),
     {"door": SGE, "frame": SGE, "handle": BRS}, BO + SC, ["master_bedroom", "children_bedroom", "living", "home_office"], "mid", 2900,
     "Painted solid wood leaf with two panels of fixed 40-degree louvres (ventilating), sage satin finish, flat architraves, brass knob.",
     "ضلفة خشب صلب مطلية بحشوتين من شرائح ثابتة مائلة 40 درجة (للتهوية)، طلاء أخضر مريمي نصف لامع، إطارات مسطحة، ومقبض نحاسي دائري.")
door("DOR-BRC-STR-100", "STR", "Ledged and braced plank barn door, oak, 100 x 220",
     "باب حظيرة من ألواح البلوط بعوارض وقطري، 100 × 220",
     dict(W=1.00, H=2.20, t=0.04, mech="barn", design="planks", pitch=0.15, gap=0.005, brace=True, handle="pull", pull_len=0.35),
     {"door": OAK, "frame": OAK, "handle": BLK, "track": BLK}, BO + WC, ["living", "master_bedroom", "dining", "home_office"], "premium", 4500,
     "Rustic oak planks with two ledges and a diagonal brace on the room face, hung on a 2.25 m black steel track with wheel hangers and soft-close stops, black pull; covers a 900 mm opening.",
     "ألواح بلوط ريفية بعارضتين وقطري على وجه الغرفة، معلقة على مجرى فولاذي أسود بطول 2.25 م بعجلات ومصدات إغلاق هادئ، ومقبض سحب أسود؛ يغطي فتحة 900 مم.")
door("DOR-TER-CRV-090", "CRV", "Arched plank door with strap hinges, terracotta, 90 x 230",
     "باب مقوس من الألواح بمفصلات شريطية، تيراكوتا، 90 × 230",
     dict(W=0.90, H=2.30, shape="round", design="planks", pitch=0.12, straps=True, handle="ring"),
     {"door": TER, "frame": TER, "handle": BLK}, BO, ["living", "master_bedroom", "majlis", "children_bedroom"], "premium", 4300,
     "Round-headed painted plank leaf in terracotta chalky paint, black forged strap hinges with bolt heads, black ring pull, arched lining and flat architrave.",
     "ضلفة من الألواح برأس نصف دائري مطلية بالتيراكوتا الطباشيري، مفصلات شريطية سوداء مطروقة برؤوس مسامير، مقبض حلقي أسود، وحلق وإطار مسطح مقوسان.")
door("DOR-FRN-CRV-140", "CRV", "Arched glazed double doors, teal, 140 x 250",
     "باب مزدوج مقوس بزجاج، أزرق مخضر، 140 × 250",
     dict(W=1.40, H=2.50, leaves=2, shape="round", design="grid", grid=(2, 5), bottom=0.55, bottom_kind="panel", stile=0.09, rails=(0.20, 0.09), bar=0.03, handle="lever_c"),
     {"door": TEA, "frame": TEA, "handle": BRS, "glass": CLR}, BO + MA, ["living", "dining", "majlis"], "luxury", 8900,
     "Pair of painted leaves under a round arch with small panes between glazing bars over a flat base panel, deep teal enamel, arched lining and flat architrave, aged-brass levers.",
     "ضلفتان مطليتان تحت قوس نصف دائري بألواح زجاج صغيرة بين فواصل فوق حشوة سفلية مسطحة، طلاء مينا أزرق مخضر داكن، حلق وإطار مسطح مقوسان، ومقابض نحاسية معتّقة.")

# ================================================================== SCANDINAVIAN
door("DOR-OAK-STR-080", "STR", "Light oak flush door, 80 x 220",
     "باب مسطح من البلوط الفاتح، 80 × 220",
     dict(W=0.80, H=2.20),
     {"door": LOAK, "frame": PW, "handle": BLK}, SC + MO, INTERIOR + ["children_bedroom"], "mid", 2300,
     "Solid-core flush leaf in light oak veneer, white lining and flat architraves, black lever on a slim rose.",
     "ضلفة مصمتة مسطحة بقشرة البلوط الفاتح، حلق وإطارات مسطحة بيضاء، ومقبض أسود على قاعدة رفيعة.")
door("DOR-PLK-STR-090", "STR", "Vertical plank door, light oak, 90 x 220",
     "باب ألواح عمودية، بلوط فاتح، 90 × 220",
     dict(W=0.90, H=2.20, design="planks", pitch=0.12),
     {"door": LOAK, "frame": PW, "handle": BLK}, SC, INTERIOR + ["children_bedroom"], "mid", 2900,
     "Solid-core leaf faced with 120 mm light oak boards with V-joints on both faces, white lining and architraves, black lever.",
     "ضلفة مصمتة مكسوة بألواح بلوط فاتح بعرض 120 مم بوصلات V على الوجهين، حلق وإطارات بيضاء، ومقبض أسود.")
door("DOR-GLZ-STR-090", "STR", "White door with three frosted glass slots, 90 x 220",
     "باب أبيض بثلاث فتحات زجاج مصنفر، 90 × 220",
     dict(W=0.90, H=2.20, design="slots", stile=0.15, slots=((0.48, 0.12), (0.62, 0.12), (0.76, 0.12))),
     {"door": PW, "frame": PW, "handle": BLK, "glass": OPL}, SC + MO, ["living", "home_office", "dining", "entrance"], "mid", 3200,
     "White satin-lacquered solid-core leaf with three horizontal 600 x 120 mm slots of frosted (opal) toughened glass in beads, white lining and architraves, black lever.",
     "ضلفة مصمتة بلاكيه أبيض نصف لامع بثلاث فتحات أفقية 600 × 120 مم من زجاج مصنفر (أوبال) مقسّى بحواف، حلق وإطارات بيضاء، ومقبض أسود.")
door("DOR-SHK-STR-080", "STR", "White two-panel shaker door, 80 x 220",
     "باب شيكر أبيض بحشوتين، 80 × 220",
     dict(W=0.80, H=2.20, design="rows", rows=(1, 1), kinds="panel", stile=0.10, rails=(0.18, 0.10)),
     {"door": PW, "frame": PW, "handle": BLK}, SC + WC, INTERIOR + ["children_bedroom"], "mid", 2500,
     "Two flat recessed panels (shaker) on a white satin-lacquered frame, white lining and flat architraves, black lever.",
     "حشوتان مسطحتان غائرتان (طراز شيكر) على إطار بلاكيه أبيض نصف لامع، حلق وإطارات مسطحة بيضاء، ومقبض أسود.")

# ================================================================== CHILDREN
door("DOR-KID-CRV-090", "CRV", "Children's door with rounded top corners and porthole, sky blue, 90 x 220",
     "باب أطفال بزوايا علوية مستديرة ونافذة دائرية، أزرق سماوي، 90 × 220",
     dict(W=0.90, H=2.20, shape="rounded", corner=0.22, design="porthole", port_z=1.40, port_r=0.13, handle="knob"),
     {"door": SKY, "frame": PW, "handle": BRS, "glass": OPL}, SC, ["children_bedroom"], "mid", 3100,
     "Solid-core leaf with rounded top corners in pale sky-blue lacquer, 260 mm round porthole of opal safety glass with a brass trim ring (no view through), white lining and architraves, brass knob; finger-safe hinge guard recommended.",
     "ضلفة مصمتة بزوايا علوية مستديرة بلاكيه أزرق سماوي فاتح، نافذة دائرية 260 مم من زجاج أمان أوبال بحلقة نحاسية (لا تكشف الداخل)، حلق وإطارات بيضاء، ومقبض نحاسي دائري؛ يُنصح بواقي أصابع للمفصلات.")
door("DOR-CHK-STR-090", "STR", "Children's door with chalkboard panel, blush, 90 x 220",
     "باب أطفال بحشوة سبورة طباشير، وردي هادئ، 90 × 220",
     dict(W=0.90, H=2.20, design="rows", rows=(0.45, 1.4), kinds=["panel", "chalk"], stile=0.11, rails=(0.18, 0.11)),
     {"door": BLS, "frame": PW, "handle": BLK, "insert": CHK}, SC, ["children_bedroom"], "mid", 2900,
     "Dusty-blush lacquered frame with a flat lower panel and a tall upper chalkboard panel (washable chalk paint), white lining and architraves, black lever.",
     "إطار بلاكيه وردي هادئ بحشوة سفلية مسطحة وحشوة علوية طويلة بطلاء سبورة قابل للمسح، حلق وإطارات بيضاء، ومقبض أسود.",
     {"insert": [CHK]})

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_09_doors.json")
json.dump({"batch": "09-doors", "notes": "Door sets in all six styles; one parametric builder (doors.door_set). All prices estimated (SAR).", "items": items},
          open(out, "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
