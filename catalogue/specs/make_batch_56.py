"""make_batch_56.py -> batch_56_futuristic_h.json: 40 futuristic pieces (children, office, majlis,
living, dining, bathroom, lighting, decor): capsule bunks, halo office chair, stepped forms and rugs. 23
new builders in tools/procedural/fut_b56.py and 17 second sizes or finishes of them."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SMK, WAL, OAK, WOK = "MAT-WOD-SMK-068", "MAT-WOD-WAL-066", "MAT-WOD-OAK-068", "MAT-WOD-WOK-068"
BLK, MBK, SST, CHRM, BRS, BSA = "MAT-MET-BLK-046", "MAT-MET-MBK-001", "MAT-MET-SST-001", "MAT-MET-CHR-001", "MAT-MET-BRS-007", "MAT-MET-BSA-001"
PWH, GRG, PCH, PBK, PSG, PSK = "MAT-PNT-WHT-001", "MAT-PNT-GRG-001", "MAT-PNT-CHR-001", "MAT-PNT-BLK-001", "MAT-PNT-SGE-001", "MAT-PNT-SKY-001"
CON, SLDW, SLDS, SLDN = "MAT-CON-GRY-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001", "MAT-SLD-SND-001"
CHF, STN, FOG, OAT, LIN, GRGF, BLKF, SGE, MUS, SKY = ("MAT-FAB-CHR-066", "MAT-FAB-STN-066", "MAT-FAB-FOG-066", "MAT-FAB-OAT-066", "MAT-FAB-LIN-066",
                                                  "MAT-FAB-GRG-066", "MAT-FAB-BLK-066", "MAT-FAB-SGE-066", "MAT-FAB-MUS-066", "MAT-FAB-SKY-066")
BCL, WAF = "MAT-FAB-BCL-001", "MAT-FAB-WAF-001"
VGR, VBK, VTAU, VSLT, VIVR, VCGN = "MAT-FAB-GRY-084", "MAT-FAB-BLK-084", "MAT-FAB-TAU-084", "MAT-FAB-SLT-084", "MAT-FAB-IVR-084", "MAT-FAB-CGN-084"
LBK, LTN, LGR, LCAR, LCRM = "MAT-LEA-BLK-029", "MAT-LEA-TAN-029", "MAT-LEA-GRY-029", "MAT-LEA-CAR-029", "MAT-LEA-CRM-029"
FEL, FELC = "MAT-FEL-GRY-001", "MAT-FEL-CHR-001"
GOP, MIR, WAX, PAP = "MAT-GLS-OPL-001", "MAT-GLS-MIR-001", "MAT-WAX-IVR-001", "MAT-PAP-RIC-001"
CER = "MAT-CER-WHT-001"
TGRY, TWHT, SWHT, SBLK = "MAT-TIL-GRY-001", "MAT-TIL-WHT-001", "MAT-STN-WHT-021", "MAT-STN-BLK-016"
RWG2, RHRB, RNSR, RMOD, RSCN = "MAT-TEX-WRG-002", "MAT-TEX-HRB-001", "MAT-TEX-NSR-001", "MAT-TEX-MOD-001", "MAT-TEX-SCN-001"
MOD = ["modern"]; MAJ = ["majlis"]; WRM = ["warm_contemporary"]; SCN = ["scandinavian"]
KIDS = ["children_bedroom"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, spec_en, spec_ar,
         clr=None, vgrain=None, mod="saudi_b28", fam="ARB", seats=None, seat_h=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr or C(), "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})



CLR, BRZ, GBK, TEA, BLB = "MAT-GLS-CLR-001", "MAT-GLS-BRZ-001", "MAT-PNT-GBK-001", "MAT-WOD-TEA-068", "MAT-LGT-BLB-001"
TRV, LTN2 = "MAT-STN-TRV-009", "MAT-LEA-TAN-029"
LIV, BED, OFF, ENT, DIN, BTH = ["living"], ["master_bedroom"], ["home_office"], ["entrance"], ["dining"], ["bathroom"]
SEC = {"bookcase": "furniture", "cabinet": "furniture", "credenza": "furniture", "desk": "furniture", "wall_desk": "furniture",
       "table_lamp": "lighting", "pedestal": "furniture", "shelving": "furniture", "secretary": "furniture", "wall_lamp": "lighting",
       "clock": "decor", "side_table": "furniture", "dining_table": "furniture", "bench": "furniture", "sideboard": "furniture",
       "pendant": "lighting", "wall_light": "lighting", "trolley": "furniture", "console": "furniture", "armchair": "furniture",
       "stool": "furniture", "mirror": "decor", "wall_console": "furniture", "shoe_cabinet": "furniture", "coat_stand": "furniture",
       "umbrella_stand": "decor", "wardrobe": "furniture", "dressing_table": "furniture", "coffee_table": "furniture"}
TIER = lambda p: "budget" if p < 700 else "mid" if p < 2500 else "premium" if p < 7000 else "luxury"

SEC.update({"chair": "furniture", "dining_chair": "furniture", "ceiling_light": "lighting", "chandelier": "lighting", "lantern": "lighting",
            "bowl": "decor", "sculpture": "decor", "candle_holder": "decor", "tray": "decor", "coat_hook": "decor", "dresser": "furniture",
            "display_cabinet": "furniture", "blanket_chest": "furniture", "ottoman": "furniture", "tray_table": "furniture",
            "wall_shelf": "furniture", "room_divider": "furniture", "headboard": "furniture"})
WHT, WAX = "MAT-FAB-WHT-066", "MAT-WAX-IVR-001"

SEC.update({"bed": "furniture", "nightstand": "furniture", "chest": "furniture", "dressing_table": "furniture", "bench": "furniture", "armchair": "furniture",
            "basin": "sanitary", "towel_ring": "sanitary", "mirror": "decor", "pendant": "lighting", "floor_lamp": "lighting",
            "table_lamp": "lighting", "ceiling_light": "lighting", "wall_art": "decor", "vase": "decor", "candleholder": "decor", "tray": "decor",
            "rug": "textiles", "throw": "textiles", "curtain": "textiles"})
CTM = ["warm_contemporary", "modern"]
OAKL, PLS, BCLO, BCLS, SNDF, TAUV = "MAT-WOD-OAK-049", "MAT-PLS-LIM-001", "MAT-BCL-OAT-001", "MAT-BCL-SGE-001", "MAT-FAB-SND-066", "MAT-FAB-TAU-084"
TERP, RSTF, STNS = "MAT-PNT-TER-001", "MAT-FAB-RST-066", "MAT-STN-SND-001"
IVS, GAU = "MAT-FAB-IVS-001", "MAT-FAB-GAU-001"
SOFTF = lambda first: [first] + [m for m in (BCLO, OAT, SNDF, STN, BCL, TAUV, CHF) if m != first][:4]

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b56"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, FUT, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="FUT", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
SEC.update({"sofa": "furniture", "pouf": "furniture", "ottoman": "furniture", "chair": "furniture", "wall_desk": "furniture",
            "cabinet": "furniture", "console": "furniture", "bookcase": "furniture", "wall_art": "decor"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
SEC.update({"office_chair": "furniture", "wall_shelf": "furniture", "rug": "textiles", "umbrella_stand": "decor", "vanity": "furniture",
            "mirror_cabinet": "sanitary", "floor_seat": "furniture", "throw_cushion": "textiles", "wall_art": "decor", "clock": "decor",
            "tray": "decor", "ceiling_light": "lighting", "shoe_cabinet": "furniture", "bunk_bed": "furniture"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}

FUT = ["modern"]
GWH, LWH, BCLG, BCLC, SLDW, SLDT = "MAT-PNT-GWH-001", "MAT-LEA-WHT-029", "MAT-BCL-GRY-001", "MAT-BCL-CHR-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001"
SEC.update({"bath": "sanitary", "vase": "decor", "sculpture": "decor", "wall_nightstand": "furniture", "tv_unit": "furniture",
            "pouf": "furniture", "stool": "furniture", "floor_lamp": "lighting", "vanity": "furniture", "sofa": "furniture"})
SH = lambda first=GWH: [first] + [m for m in (GWH, GBK, SLDW) if m != first]
UP = lambda first=LWH: [first] + [m for m in (LWH, BCLG, FOG, LBK, VGR) if m != first]
BDF = {"bedding": [WHT, FOG, STN], "cushion": [FOG, BCLG, LWH]}
FUT = ["modern"]
GWH, LWH, BCLG, BCLC, SLDW, SLDT = "MAT-PNT-GWH-001", "MAT-LEA-WHT-029", "MAT-BCL-GRY-001", "MAT-BCL-CHR-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001"
SEC.update({"bath": "sanitary", "vase": "decor", "sculpture": "decor", "wall_nightstand": "furniture", "tv_unit": "furniture",
            "pouf": "furniture", "stool": "furniture", "floor_lamp": "lighting", "vanity": "furniture", "sofa": "furniture"})
SH = lambda first=GWH: [first] + [m for m in (GWH, GBK, SLDW) if m != first]
UP = lambda first=LWH: [first] + [m for m in (LWH, BCLG, FOG, LBK, VGR) if m != first]
BDF = {"bedding": [WHT, FOG, STN], "cushion": [FOG, BCLG, LWH]}
SEC.update({"chaise_longue": "furniture", "wall_console": "furniture", "planter": "decor", "basin": "sanitary", "kids_bed": "furniture"})
KIDS = ["children_bedroom"]
KBF = {"bedding": [WHT, FOG, "MAT-FAB-SKY-066"], "cushion": [FOG, "MAT-FAB-SKY-066", BCLG]}
SEC.update({"ottoman": "furniture", "dresser": "furniture", "dressing_table": "furniture", "coat_stand": "furniture",
            "clock": "decor", "kids_desk": "furniture", "kids_chair": "furniture", "wc_wall_hung": "sanitary", "wall_shoe_cabinet": "furniture"})
SEC.update({"bunk_bed": "furniture", "toy_storage": "furniture", "drawer_unit": "furniture", "majlis_corner": "furniture",
            "majlis_armrest": "furniture", "serving_stand": "decor", "towel_ladder": "sanitary", "stool": "furniture",
            "kids_chair": "furniture", "office_chair": "furniture"})
MAJ = ["majlis"]
KR = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG], "accent2": [CHF, b, WHT]}
# ---------------------------------------------------------------- children
N("BKB-CPS-FUT-090", "bunk_bed", "kids_bunk_capsule", "Capsule bunk bed with LED berths", "سرير دورين كبسولة بإضاءة LED",
  "Children's bunk bed 90 x 190: two stacked gloss capsule berths with rounded openings on the long side, a ladder of rounded polished rungs at the foot and soft LED lines in each berth",
  "سرير أطفال دورين 90 × 190: سريرين كبسولة لامعين فوق بعض بفتحات مدورة على الجنب الطويل، سلم بدرجات مصقولة مدورة عند الرجلين وخطوط LED هادية في كل دور",
  {"shell": SH(), "fabric": [WHT, FOG], "light": [GOP], "metal": [CHRM, BLK]}, KIDS, 11800, clr=C(0.8))
N("BKB-CPS-FUT-100", "bunk_bed", "kids_bunk_capsule", "Capsule bunk bed, slate grey, 100", "سرير دورين كبسولة 100، رمادي إردوازي",
  "Children's bunk bed 100 x 200: the capsule bunk in slate grey with black rungs", "سرير أطفال دورين 100 × 200: نفس السرير الكبسولة رمادي إردوازي بدرجات سودا",
  {"shell": [SLDT, GWH], "fabric": [WHT, FOG], "light": [GOP], "metal": [BLK, CHRM]}, KIDS, 12900, {"mw": 1.00, "ml": 2.00, "H": 1.75}, clr=C(0.8))
N("KCH-EAR-FUT-042", "kids_chair", "kids_chair_ear", "Children's ear-back gloss chair", "كرسي أطفال لامع بضهر ودان",
  "Children's chair: a soft gloss shell seat with two rounded ear-shaped back lobes and an upholstered seat pad, on a recessed round base, seat 32 cm",
  "كرسي أطفال: قعدة قشرة لامعة ناعمة بضهر فيه فصين مدورين زي الودان ومخدة قعدة منجدة، على قاعدة مدورة داخلة، القعدة 32 سم",
  {"shell": SH(), "fabric": [WHT, FOG, CHF], "base": [BLK, CHRM, GBK]}, KIDS, 690, clr=C(0.1), seats=1, seat_h=0.32)
N("KCH-EAR-FUT-043", "kids_chair", "kids_chair_ear", "Children's ear-back chair, black", "كرسي أطفال بضهر ودان، أسود",
  "Children's chair: the ear-back chair in black gloss with a white pad", "كرسي أطفال: نفس الكرسي أسود لامع بمخدة بيضا",
  {"shell": SH(GBK), "fabric": [WHT, FOG], "base": [CHRM, BLK]}, KIDS, 690, clr=C(0.1), seats=1, seat_h=0.32)
N("TOY-CUB-FUT-100", "toy_storage", "kids_toy_storage_cubes", "Children's rounded cubby toy storage", "مكتبة ألعاب أطفال بخانات مدورة",
  "Children's toy storage: a soft-cornered gloss carcass of six rounded square cubbies with soft fabric bins in alternating tones, on a recessed plinth",
  "تخزين ألعاب أطفال: دولاب لامع بأركان ناعمة فيه 6 خانات مربعة مدورة بصناديق قماش طرية بلونين متبادلين، على قاعدة داخلة",
  {"shell": SH(), "fabric": [WHT, FOG], "accent": [CHF, FOG, WHT], "base": [BLK, CHRM]}, KIDS, 2400, clr=C(0.4))
N("TOY-CUB-FUT-140", "toy_storage", "kids_toy_storage_cubes", "Wide cubby toy storage, eight cubbies", "مكتبة ألعاب عريضة، 8 خانات",
  "Children's toy storage 140 cm: four by two rounded cubbies", "تخزين ألعاب 140 سم: 4 × 2 خانات مدورة",
  {"shell": SH(), "fabric": [WHT, FOG], "accent": [CHF, FOG], "base": [BLK, CHRM]}, KIDS, 3100, {"W": 1.40, "cols": 4}, clr=C(0.4))
N("RUG-OTK-FUT-180", "rug", "kids_rug_orbit_track", "Children's orbit track rug", "سجادة أطفال مسار مدار",
  "Children's rug 180 x 120 cm: a rounded rectangle with an oval track ring and three small dots on it in second tones", "سجادة أطفال 180 × 120 سم: مستطيل مدور عليه حلقة مسار بيضاوي و3 نقط صغيرة عليه بألوان تانية",
  KR(WHT, CHF), KIDS, 1500, clr=C(0.0))
N("RUG-OTK-FUT-240", "rug", "kids_rug_orbit_track", "Large orbit track rug, charcoal", "سجادة مسار مدار كبيرة، فحمي",
  "Children's rug 240 x 160 cm: the orbit track rug on a charcoal field", "سجادة أطفال 240 × 160 سم: نفس السجادة على أرضية فحمي",
  KR(CHF, WHT), KIDS + LIV, 2200, {"W": 2.40, "D": 1.60}, clr=C(0.0))
# ---------------------------------------------------------------- office
N("OCH-HLO-FUT-064", "office_chair", "office_chair_halo", "Halo back gloss office chair", "كرسي مكتب ضهر هالة لامع",
  "Office chair: a moulded gloss shell back with an open halo slot at its top, white leather seat and back pad, on a polished five-spoke base with soft castors",
  "كرسي مكتب: ضهر قشرة لامع مشكل بفتحة هالة فوق، بقعدة ومخدة ضهر جلد أبيض، على قاعدة 5 أرجل مصقولة بعجل ناعم",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, OFF, 3900, clr=C(0.4), seats=1, seat_h=0.46)
N("OCH-HLO-FUT-065", "office_chair", "office_chair_halo", "Halo back office chair, black", "كرسي مكتب ضهر هالة، أسود",
  "Office chair: the halo back chair in black gloss with grey boucle", "كرسي مكتب: نفس الكرسي أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [BLK, CHRM]}, OFF, 3900, clr=C(0.4), seats=1, seat_h=0.46)
N("DSK-BRG-FUT-160", "desk", "desk_bridge_glass", "Glass bridge desk on gloss pedestals", "مكتب كوبري زجاج على قواعد لامعة",
  "Desk: a clear glass top bridging two soft gloss pedestal blocks, one with three push-open drawers, the other an open niche with an LED line",
  "مكتب: سطح زجاج شفاف كوبري بين قاعدتين لامعين ناعمين، واحدة فيها 3 أدراج بالضغط والتانية نيش مفتوح بخط LED",
  {"glass": [CLR], "shell": SH(), "light": [GOP]}, OFF, 6200, clr=C(0.7))
N("DSK-BRG-FUT-140", "desk", "desk_bridge_glass", "Compact glass bridge desk, black", "مكتب كوبري زجاج صغير، أسود",
  "Desk 140 cm: the glass bridge desk on black gloss pedestals", "مكتب 140 سم: نفس المكتب على قواعد سودا لامعة",
  {"glass": [CLR], "shell": SH(GBK), "light": [GOP]}, OFF + BED, 5400, {"W": 1.40, "D": 0.68}, clr=C(0.7))
N("DRU-PDR-FUT-042", "drawer_unit", "filing_pod_rolling", "Rolling gloss drawer pod", "وحدة أدراج لامعة بعجل",
  "Office drawer pod: a soft-cornered gloss pedestal with three push-open drawers separated by fine grooves, on hidden soft castors", "وحدة أدراج مكتب: قاعدة لامعة بأركان ناعمة بـ3 أدراج بالضغط بينهم حزوز رفيعة، على عجل ناعم مخفي",
  {"shell": SH(), "metal": [BLK, CHRM]}, OFF + KIDS, 1600, clr=C(0.4))
N("SHF-ORB-FUT-090", "wall_shelf", "shelf_wall_orbit", "Orbit ring wall shelf", "رف حيطة حلقة مدار",
  "Wall shelf: an open gloss ring with two inner arc shelves at different heights", "رف حيطة: حلقة لامعة مفتوحة جواها رفين على ارتفاعين مختلفين",
  {"shell": SH()}, OFF + LIV + KIDS + BED, 1100, clr=C(0.1))
N("SHF-ORB-FUT-060", "wall_shelf", "shelf_wall_orbit", "Small orbit ring shelf, black", "رف حلقة مدار صغير، أسود",
  "Wall shelf 60 cm: the orbit ring shelf in black gloss", "رف حيطة 60 سم: نفس الرف الحلقة أسود لامع",
  {"shell": SH(GBK)}, KIDS + BTH + ENT, 850, {"Dm": 0.60, "D": 0.18}, clr=C(0.1))
# ---------------------------------------------------------------- majlis
N("MJC-CPS-FUT-240", "majlis_corner", "majlis_corner_capsule", "Futuristic majlis corner unit", "ركنة مجلس فيوتشرستك",
  "Majlis corner unit 240 x 240 cm: an L of low white leather seating with a continuous gloss capsule back shell wrapping the corner, on a recessed LED-lit plinth, seat 36 cm",
  "ركنة مجلس 240 × 240 سم: جلسة L واطية جلد أبيض بضهر قشرة كبسولة لامع متصل بيلف على الركنة، على قاعدة داخلة منورة LED، القعدة 36 سم",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP]}, MAJ, 19800, clr=C(1.0), seats=6, seat_h=0.36)
N("MJC-CPS-FUT-320", "majlis_corner", "majlis_corner_capsule", "Large majlis corner unit, black and grey", "ركنة مجلس كبيرة، أسود ورمادي",
  "Majlis corner unit 320 x 260 cm: the capsule corner in black gloss with grey boucle", "ركنة مجلس 320 × 260 سم: نفس الركنة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP]}, MAJ, 24600, {"A": 3.20, "B": 2.60}, clr=C(1.0), seats=8, seat_h=0.36)
N("MJA-PBL-FUT-060", "majlis_armrest", "majlis_armrest_pod", "Pebble majlis armrest with gloss tray", "مسند مجلس حصاية بصينية لامعة",
  "Majlis armrest: a firm upholstered pebble bolster for floor seating with a gloss capsule tray set into its top", "مسند مجلس: مسند منجد جامد على شكل حصاية للجلسة الأرضية بصينية كبسولة لامعة في سطحه",
  {"fabric": UP(), "shell": SH(GBK)}, MAJ, 780, clr=C(0.1))
N("SRV-DLR-FUT-030", "serving_stand", "dallah_stand_ring", "Majlis coffee service ring stand", "حامل ضيافة قهوة للمجلس بحلقة",
  "Coffee service stand for the majlis: a polished ring on three soft gloss feet holding a round gloss tray with a raised rim, for a dallah and cups",
  "حامل ضيافة للمجلس: حلقة مصقولة على 3 رجول لامعة ناعمة شايلة صينية مدورة لامعة بحافة مرفوعة، للدلة والفناجين",
  {"metal": [CHRM, SST, BLK], "shell": SH()}, MAJ + LIV, 520, clr=C(0.1))
N("SRV-DLR-FUT-040", "serving_stand", "dallah_stand_ring", "Large coffee service stand, black tray", "حامل ضيافة كبير، صينية سودا",
  "Coffee service stand 40 cm: the ring stand with a black gloss tray", "حامل ضيافة 40 سم: نفس الحامل بصينية سودا لامعة",
  {"metal": [CHRM, SST], "shell": SH(GBK)}, MAJ, 620, {"Dm": 0.40, "H": 0.24}, clr=C(0.1))
# ---------------------------------------------------------------- living / dining
N("CTB-STR-FUT-100", "coffee_table", "coffee_stepped_rings", "Stepped rings coffee table", "ترابيزة قهوة حلقات متدرجة",
  "Coffee table: three concentric gloss ring tiers stepping down from the centre outward, each tier with a soft rounded edge", "ترابيزة قهوة: 3 حلقات لامعة متداخلة بتنزل درجات من النص لبره، كل درجة بحرف مدور ناعم",
  {"shell": SH(), "base": [BLK, CHRM]}, LIV + MAJ, 4100, clr=C(0.6))
N("CTB-STR-FUT-120", "coffee_table", "coffee_stepped_rings", "Large stepped rings coffee table, black", "ترابيزة قهوة حلقات متدرجة كبيرة، أسود",
  "Coffee table 120 cm: the stepped rings table in black gloss", "ترابيزة قهوة 120 سم: نفس الترابيزة أسود لامع",
  {"shell": SH(GBK), "base": [BLK, CHRM]}, LIV + MAJ, 4800, {"Dm": 1.20}, clr=C(0.6))
N("SBD-STP-FUT-200", "sideboard", "sideboard_stepped_top", "Stepped top gloss sideboard", "بوفيه سطح متدرج لامع",
  "Sideboard: a gloss carcass whose top steps down in three levels from one end to the other, with push-open doors and a recessed LED plinth",
  "بوفيه: جسم لامع سطحه بينزل 3 درجات من طرف للطرف التاني، بضلف بالضغط وقاعدة داخلة منورة LED",
  {"shell": SH(), "door": SH(), "base": [BLK, CHRM], "light": [GOP]}, DIN + LIV, 7400, clr=C(0.8))
N("SBD-STP-FUT-240", "sideboard", "sideboard_stepped_top", "Long stepped top sideboard, black", "بوفيه سطح متدرج طويل، أسود",
  "Sideboard 240 cm: the stepped top sideboard in black gloss", "بوفيه 240 سم: نفس البوفيه أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "base": [BLK, CHRM], "light": [GOP]}, DIN + MAJ, 8600, {"W": 2.40}, clr=C(0.8))
N("BEN-CPB-FUT-160", "bench", "dining_bench_capsule_back", "Capsule banquette bench with low back", "بنش كنباية كبسولة بضهر واطي",
  "Dining banquette bench: a gloss capsule seat box with a white leather seat and a low rounded back cushion on polished posts, on a recessed plinth",
  "بنش كنباية للسفرة: صندوق قعدة كبسولة لامع بقعدة جلد أبيض ومخدة ضهر واطية مدورة على عواميد مصقولة، على قاعدة داخلة",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK], "base": [BLK, CHRM]}, DIN + ENT, 4600, clr=C(0.6), seats=3, seat_h=0.46)
N("BEN-CPB-FUT-200", "bench", "dining_bench_capsule_back", "Long capsule banquette bench, black", "بنش كنباية كبسولة طويل، أسود",
  "Dining banquette bench 200 cm: the capsule bench in black gloss with grey boucle", "بنش كنباية 200 سم: نفس البنش أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [BLK, CHRM], "base": [BLK, CHRM]}, DIN, 5600, {"W": 2.00}, clr=C(0.6), seats=4, seat_h=0.46)
# ---------------------------------------------------------------- lighting
N("PND-STD-FUT-055", "pendant", "pendant_stepped_discs", "Stepped discs LED pendant", "نجفة أقراص متدرجة LED",
  "Pendant: three gloss discs of falling size stacked with fine glowing LED gaps between them, hung on one cable", "نجفة: 3 أقراص لامعة بأحجام متدرجة فوق بعض بفواصل LED منورة رفيعة بينهم، متعلقة بكابل واحد",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, DIN + LIV + BED, 2100, clr=C(0.0))
N("PND-STD-FUT-075", "pendant", "pendant_stepped_discs", "Large stepped discs pendant, black", "نجفة أقراص متدرجة كبيرة، أسود",
  "Pendant 75 cm: the stepped discs pendant in black gloss", "نجفة 75 سم: نفس النجفة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, DIN + MAJ, 2700, {"Dm": 0.75}, clr=C(0.0))
N("CLG-RCL-FUT-090", "ceiling_light", "ceiling_ring_cluster", "Overlapping rings ceiling light", "إضاءة سقف حلقات متداخلة",
  "Flush ceiling light: three overlapping opal LED rings of different sizes on slim polished stems from one ceiling plate", "إضاءة سقف: 3 حلقات LED أوبال متداخلة بأحجام مختلفة على عواميد رفيعة مصقولة من قاعدة سقف واحدة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + MAJ + ENT, 2900, clr=C(0.0))
N("CLG-RCL-FUT-130", "ceiling_light", "ceiling_ring_cluster", "Large overlapping rings ceiling light", "إضاءة سقف حلقات متداخلة كبيرة",
  "Flush ceiling light 130 cm: the ring cluster in a larger size with black stems", "إضاءة سقف 130 سم: نفس الحلقات بحجم أكبر بعواميد سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, LIV + MAJ, 3900, {"Dm": 1.30}, clr=C(0.0))
N("FLP-STC-FUT-150", "floor_lamp", "floor_lamp_stepped_column", "Stepped glow column floor lamp", "لمبة أرضية عمود متدرج منور",
  "Floor lamp: a column of five stacked gloss cylinders of falling diameter with glowing opal LED rings between them, on a polished disc base", "لمبة أرضية: عمود من 5 أسطوانات لامعة فوق بعض بأقطار متدرجة بينهم حلقات LED أوبال منورة، على قاعدة قرص مصقولة",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + ENT, 2100, clr=C(0.1))
N("WSC-STB-FUT-060", "wall_light", "wall_light_stepped_bar", "Stepped bar LED wall light", "أبليك بار متدرج LED",
  "Wall light: a horizontal gloss bar stepped in three depths with opal LED lines glowing between the steps", "أبليك: بار لامع أفقي متدرج 3 أعماق بخطوط LED أوبال منورة بين الدرجات",
  {"shell": SH(), "glass": [GOP]}, BTH + BED + ENT + LIV, 890, clr=C(0.1))
N("WSC-STB-FUT-090", "wall_light", "wall_light_stepped_bar", "Long stepped bar wall light, black", "أبليك بار متدرج طويل، أسود",
  "Wall light 90 cm: the stepped bar in black gloss", "أبليك 90 سم: نفس البار المتدرج أسود لامع",
  {"shell": SH(GBK), "glass": [GOP]}, BTH + LIV + DIN, 1100, {"W": 0.90}, clr=C(0.1))
# ---------------------------------------------------------------- bath / decor
N("LDR-RNG-FUT-050", "towel_ladder", "towel_ladder_rings", "Leaning towel ladder with gloss rungs", "سلم فوط مسنود بدرجات لامعة",
  "Towel ladder: two polished side rails with four thick gloss rungs, leaning against the wall", "سلم فوط: جنبين مصقولين بـ4 درجات لامعة تخينة، مسنود على الحيطة",
  {"metal": [CHRM, BLK], "shell": SH()}, BTH + BED, 980, clr=C(0.1))
N("STL-BCP-FUT-040", "stool", "bath_stool_capsule", "Fluted column capsule bathroom stool", "كرسي حمام كبسولة على عمود مضلع",
  "Bathroom stool: a gloss capsule seat top on a single fluted gloss column with a soft round foot", "كرسي حمام: سطح قعدة كبسولة لامع على عمود لامع مضلع واحد برجل مدورة ناعمة",
  {"shell": SH()}, BTH + BED, 890, clr=C(0.1))
N("SCU-STO-FUT-030", "sculpture", "sculpture_stepped_orb", "Stepped slice orb sculpture", "تمثال كرة شرايح متدرجة",
  "Sculpture: a gloss sphere cut into five horizontal slices each turned slightly, leaving a stepped spiral silhouette, on a slim plinth",
  "تمثال: كرة لامعة متقطعة 5 شرايح أفقية كل واحدة لافة شوية، بتعمل حدود حلزونية متدرجة، على قاعدة رفيعة",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + ENT + OFF, 850, clr=C(0.0))
N("RUG-STF-FUT-240", "rug", "rug_stepped_frames", "Stepped frames rug, white", "سجادة براويز متدرجة، أبيض",
  "Rug 240 x 170 cm: a rounded field with three nested rounded frames stepping toward one corner, in second tones", "سجادة 240 × 170 سم: أرضية بأركان مدورة عليها 3 براويز مدورة متداخلة بتتدرج ناحية ركن، بألوان تانية",
  KR(WHT, CHF), LIV + BED + OFF, 2600, clr=C(0.0))
N("RUG-STF-FUT-300", "rug", "rug_stepped_frames", "Large stepped frames rug, charcoal", "سجادة براويز متدرجة كبيرة، فحمي",
  "Rug 300 x 200 cm: the stepped frames rug on a charcoal field", "سجادة 300 × 200 سم: نفس السجادة على أرضية فحمي",
  KR(CHF, WHT), LIV + MAJ, 3900, {"W": 3.00, "D": 2.00}, clr=C(0.0))

N("DRU-PDR-FUT-050", "drawer_unit", "filing_pod_rolling", "Wide rolling drawer pod, black", "وحدة أدراج بعجل عريضة، أسود",
  "Office drawer pod 50 cm: the rolling pod in black gloss", "وحدة أدراج 50 سم: نفس الوحدة أسود لامع",
  {"shell": SH(GBK), "metal": [BLK, CHRM]}, OFF, 1800, {"W": 0.50}, clr=C(0.4))
N("STL-BCP-FUT-036", "stool", "bath_stool_capsule", "Small capsule bathroom stool, black", "كرسي حمام كبسولة صغير، أسود",
  "Bathroom stool 36 cm: the fluted column stool in black gloss, lower", "كرسي حمام 36 سم: نفس الكرسي أسود لامع أوطى",
  {"shell": SH(GBK)}, BTH + KIDS, 790, {"W": 0.36, "D": 0.26, "H": 0.40}, clr=C(0.1))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "56-futuristic-h", "items": items}, open(os.path.join(HERE, "batch_56_futuristic_h.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
