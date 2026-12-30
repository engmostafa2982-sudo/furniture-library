"""make_batch_61.py -> batch_61_futuristic_m.json: 40 futuristic pieces (living, majlis, dining,
bedroom, bathroom, lighting, decor): solid monoliths split by glowing light seams, and tapered cones.
22 new builders in tools/procedural/fut_b61.py and 18 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b61"):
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
SEC.update({"majlis_seating": "furniture"})
MAJ = ["majlis"]
KR1 = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG]}
LT = lambda first=None: {"shell": SH(first) if first else SH(), "light": [GOP]}
# ---------------------------------------------------------------- living
N("SOF-MNS-FUT-240", "sofa", "sofa_monolith_seam", "Monolith sofa with light seam", "كنبة مونوليث بخط نور",
  "Sofa: a solid gloss monolith base and frame split from the seat by a glowing LED seam, with white leather seat and back cushions set into it",
  "كنبة: قاعدة وإطار مونوليث لامع مصمت مفصولين عن القعدة بخط LED منور، بمخدات قعدة وضهر جلد أبيض داخلة فيه",
  {"shell": SH(), "light": [GOP], "fabric": UP()}, LIV + OFF, 12400, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-MNS-FUT-300", "sofa", "sofa_monolith_seam", "Long monolith seam sofa, black and grey", "كنبة مونوليث طويلة، أسود ورمادي",
  "Sofa 300 cm: the monolith sofa in black gloss with grey boucle", "كنبة 300 سم: نفس الكنبة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(BCLG)}, LIV + MAJ, 14900, {"W": 3.00}, clr=C(0.9), seats=4, seat_h=0.42)
N("ARM-MNS-FUT-082", "armchair", "chair_monolith_seam", "Monolith seam lounge chair", "فوتيه مونوليث بخط نور",
  "Lounge chair: a gloss monolith shell with a glowing seam round the base, a white leather seat and back set into it", "فوتيه: جسم مونوليث لامع بخط نور حوالين القاعدة، بقعدة وضهر جلد أبيض داخلين فيه",
  {"shell": SH(), "light": [GOP], "fabric": UP()}, LIV + BED + OFF, 5600, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-MNS-FUT-090", "armchair", "chair_monolith_seam", "Wide monolith chair, black", "فوتيه مونوليث عريض، أسود",
  "Lounge chair 90 cm: the monolith chair in black gloss with black leather", "فوتيه 90 سم: نفس الفوتيه أسود لامع بجلد أسود",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(LBK)}, LIV + OFF + MAJ, 6100, {"W": 0.90, "D": 0.88}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-MNS-FUT-120", "coffee_table", "coffee_monolith_seam", "Monolith coffee table with light seams", "ترابيزة قهوة مونوليث بخطوط نور",
  "Coffee table: a solid gloss monolith split into three slabs by two glowing LED seams", "ترابيزة قهوة: مونوليث لامع مصمت مقسوم 3 ألواح بخطين LED منورين",
  LT(), LIV + MAJ, 4200, clr=C(0.6))
N("CTB-MNS-FUT-090", "coffee_table", "coffee_monolith_seam", "Square monolith coffee table, black", "ترابيزة قهوة مونوليث مربعة، أسود",
  "Coffee table 90 x 90 cm: the seam monolith square in black gloss", "ترابيزة قهوة 90 × 90 سم: نفس المونوليث مربع أسود لامع",
  LT(GBK), LIV + BED + MAJ, 3900, {"W": 0.90, "D": 0.90}, clr=C(0.6))
N("STB-CON-FUT-042", "side_table", "side_cone_tapered", "Tapered cone side table with glow ring", "ترابيزة جنب مخروط بحلقة نور",
  "Side table: a gloss cone tapering to a narrow foot under a flat round top, with a glowing ring where top and cone meet", "ترابيزة جنب: مخروط لامع بيضيق لقاعدة رفيعة تحت سطح مدور، بحلقة نور مكان التقاء السطح بالمخروط",
  LT(), LIV + BED + OFF, 1300, clr=C(0.2))
N("STB-CON-FUT-036", "side_table", "side_cone_tapered", "Small tapered cone side table, black", "ترابيزة جنب مخروط صغيرة، أسود",
  "Side table 36 cm: the cone side table in black gloss", "ترابيزة جنب 36 سم: نفس الترابيزة أسود لامع",
  LT(GBK), LIV + BED, 1150, {"Dm": 0.36, "H": 0.55}, clr=C(0.2))
N("CNS-MNF-FUT-140", "console", "console_monolith_float", "Floating monolith console", "كونسول مونوليث طاير",
  "Console: a solid gloss monolith block on a recessed glowing plinth so it looks to float, with a glowing seam under the top", "كونسول: بلوك مونوليث لامع على قاعدة داخلة منورة كأنه طاير، بخط نور تحت السطح",
  LT(), ENT + LIV + DIN, 4600, clr=C(0.4))
N("CNS-MNF-FUT-100", "console", "console_monolith_float", "Short floating monolith console, black", "كونسول مونوليث قصير، أسود",
  "Console 100 cm: the floating monolith in black gloss", "كونسول 100 سم: نفس المونوليث أسود لامع",
  LT(GBK), ENT + BED, 3800, {"W": 1.00}, clr=C(0.4))
N("BKC-SEM-FUT-100", "bookcase", "bookcase_seam_stack", "Light seam box shelf stack", "مكتبة صناديق بخطوط نور",
  "Bookcase: a stack of five open gloss box shelves separated by glowing LED seams", "مكتبة: 5 صناديق رفوف لامعة مفتوحة فوق بعض مفصولة بخطوط LED منورة",
  LT(), LIV + OFF + KIDS, 4400, clr=C(0.5))
N("BKC-SEM-FUT-070", "bookcase", "bookcase_seam_stack", "Narrow seam shelf stack, black", "مكتبة صناديق ضيقة، أسود",
  "Bookcase 70 cm: the seam box stack, narrower, in black gloss", "مكتبة 70 سم: نفس المكتبة أضيق أسود لامع",
  LT(GBK), OFF + BED, 3400, {"W": 0.70}, clr=C(0.5))
N("TVU-MNS-FUT-200", "tv_unit", "tv_unit_monolith", "Monolith media unit with light seam", "وحدة تلفزيون مونوليث بخط نور",
  "Media unit: a solid gloss monolith low unit split by one glowing horizontal seam, push-open drawers below it, on a recessed glowing plinth",
  "وحدة تلفزيون: مونوليث لامع واطي مقسوم بخط نور أفقي، بأدراج بالضغط تحته، على قاعدة داخلة منورة",
  {"shell": SH(), "door": SH(), "light": [GOP]}, LIV + BED, 6200, clr=C(0.6))
N("TVU-MNS-FUT-260", "tv_unit", "tv_unit_monolith", "Long monolith media unit, black", "وحدة تلفزيون مونوليث طويلة، أسود",
  "Media unit 260 cm: the monolith unit in black gloss", "وحدة تلفزيون 260 سم: نفس الوحدة أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "light": [GOP]}, LIV + MAJ, 7600, {"W": 2.60}, clr=C(0.6))
# ---------------------------------------------------------------- majlis
N("MJL-MNS-FUT-200", "majlis_seating", "majlis_monolith_seat", "Monolith majlis seating with light seam", "جلسة مجلس مونوليث بخط نور",
  "Majlis seating: a low gloss monolith platform with a glowing seam round its base and white upholstered seat and back cushions, seat 30 cm",
  "جلسة مجلس: منصة مونوليث لامعة واطية بخط نور حوالين القاعدة ومخدات قعدة وضهر منجدة بيضا، القعدة 30 سم",
  {"shell": SH(), "light": [GOP], "fabric": UP()}, MAJ, 8600, clr=C(0.8), seats=3, seat_h=0.30)
N("MJL-MNS-FUT-320", "majlis_seating", "majlis_monolith_seat", "Long monolith majlis seating, black and grey", "جلسة مجلس مونوليث طويلة، أسود ورمادي",
  "Majlis seating 320 cm: the monolith platform in black gloss with grey boucle", "جلسة مجلس 320 سم: نفس المنصة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(BCLG)}, MAJ, 12800, {"W": 3.20}, clr=C(0.8), seats=5, seat_h=0.30)
# ---------------------------------------------------------------- dining
N("DTB-MNS-FUT-200", "dining_table", "dining_monolith_seam", "Floating top monolith dining table", "ترابيزة سفرة مونوليث بسطح طاير",
  "Dining table: a gloss top floating on a glowing seam over a solid gloss monolith pedestal block", "ترابيزة سفرة: سطح لامع طاير على خط نور فوق قاعدة مونوليث لامعة مصمتة",
  {"top": SH(), "base": SH(), "light": [GOP]}, DIN, 9800, clr=C(0.9), seats=6)
N("DTB-MNS-FUT-240", "dining_table", "dining_monolith_seam", "Long monolith dining table, black", "ترابيزة سفرة مونوليث طويلة، أسود",
  "Dining table 240 cm: the floating top monolith in black gloss", "ترابيزة سفرة 240 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK), "light": [GOP]}, DIN, 11900, {"W": 2.40, "D": 1.05}, clr=C(0.9), seats=8)
N("DCH-CON-FUT-048", "dining_chair", "dining_chair_cone_leg", "Cone leg dining chair", "كرسي سفرة برجل مخروط",
  "Dining chair: a white leather seat and back pad on a gloss shell carried by one central tapered cone leg", "كرسي سفرة: قعدة وضهر جلد أبيض على جسم لامع شايله رجل مخروط واحدة في النص",
  {"shell": SH(), "fabric": UP()}, DIN + OFF, 1550, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-CON-FUT-049", "dining_chair", "dining_chair_cone_leg", "Cone leg dining chair, black", "كرسي سفرة رجل مخروط، أسود",
  "Dining chair: the cone leg chair in black gloss with black leather", "كرسي سفرة: نفس الكرسي أسود لامع بجلد أسود",
  {"shell": SH(GBK), "fabric": UP(LBK)}, DIN, 1550, clr=C(0.3), seats=1, seat_h=0.46)
# ---------------------------------------------------------------- bedroom
N("BED-MNS-FUT-180", "bed", "bed_monolith_seam", "Floating monolith bed with light seam headboard", "سرير مونوليث طاير بضهر خط نور",
  "Bed: a solid gloss monolith base floating on a glowing plinth, with a tall monolith headboard split by a glowing horizontal seam",
  "سرير: قاعدة مونوليث لامعة كأنها طايرة فوق قاعدة منورة، بضهر مونوليث عالي مقسوم بخط نور أفقي",
  {"shell": SH(), "light": [GOP], "base": [BLK, CHRM], **BDF}, BED, 14800, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-MNS-FUT-160", "bed", "bed_monolith_seam", "Floating monolith bed, queen, black", "سرير مونوليث كوين، أسود",
  "Bed 160: the monolith bed in black gloss", "سرير 160: نفس السرير أسود لامع",
  {"shell": SH(GBK), "light": [GOP], "base": [BLK, CHRM], **BDF}, BED, 13400, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NST-MNS-FUT-048", "nightstand", "nightstand_monolith", "Monolith seam bedside table", "كومودينو مونوليث بخط نور",
  "Bedside table: a gloss monolith cube split by a glowing seam into a push-open drawer and a base", "كومودينو: مكعب مونوليث لامع مقسوم بخط نور لدرج بالضغط وقاعدة",
  LT(), BED + KIDS, 1450, clr=C(0.2))
N("NST-MNS-FUT-040", "nightstand", "nightstand_monolith", "Small monolith bedside table, black", "كومودينو مونوليث صغير، أسود",
  "Bedside table 40 cm: the monolith nightstand in black gloss", "كومودينو 40 سم: نفس الكومودينو أسود لامع",
  LT(GBK), BED, 1300, {"W": 0.40, "D": 0.36, "H": 0.46}, clr=C(0.2))
N("DRS-SEM-FUT-140", "dresser", "dresser_seam_drawers", "Light seam dresser", "تسريحة أدراج بخطوط نور",
  "Dresser: a gloss monolith chest whose push-open drawers are separated by glowing LED seams in place of handles, on a recessed plinth", "تسريحة: صندوق مونوليث لامع أدراجه بالضغط مفصولة بخطوط LED منورة بدل المقابض، على قاعدة داخلة",
  {"shell": SH(), "light": [GOP], "base": [BLK, CHRM]}, BED, 6800, clr=C(0.6))
N("DRS-SEM-FUT-100", "dresser", "dresser_seam_drawers", "Tall light seam chest, black", "صندوق أدراج بخطوط نور عالي، أسود",
  "Chest 100 cm, four drawers: the seam dresser taller and narrower in black gloss", "صندوق 100 سم بـ4 أدراج: نفس التسريحة أعلى وأضيق أسود لامع",
  {"shell": SH(GBK), "light": [GOP], "base": [BLK, CHRM]}, BED + KIDS, 6100, {"W": 1.00, "H": 1.12, "n": 4}, clr=C(0.6))
N("WRD-SMV-FUT-180", "wardrobe", "wardrobe_seam_vertical", "Light seam handleless wardrobe", "دولاب من غير مقابض بخطوط نور",
  "Wardrobe: tall gloss push-open doors separated by vertical glowing LED seams in place of handles, on a recessed plinth", "دولاب: ضلف لامعة عالية بالضغط مفصولة بخطوط LED رأسية منورة بدل المقابض، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "light": [GOP], "base": [BLK, CHRM]}, BED + ENT, 13200, clr=C(0.9))
N("WRD-SMV-FUT-240", "wardrobe", "wardrobe_seam_vertical", "Wide light seam wardrobe, black", "دولاب خطوط نور عريض، أسود",
  "Wardrobe 240 cm, four doors: the seam wardrobe in black gloss", "دولاب 240 سم بـ4 ضلف: نفس الدولاب أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "light": [GOP], "base": [BLK, CHRM]}, BED, 16800, {"W": 2.40, "n": 4}, clr=C(0.9))
# ---------------------------------------------------------------- lighting
N("PND-CNG-FUT-036", "pendant", "pendant_cone_glow", "Slim cone pendant with opal disc", "نجفة مخروط رفيع بقرص أوبال",
  "Pendant: a slim gloss cone shade with an opal disc glowing in its open base, on one cable", "نجفة: غطا مخروط لامع رفيع بقرص أوبال منور في قاعدته المفتوحة، بكابل واحد",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, DIN + LIV + BED + MAJ, 1500, clr=C(0.0))
N("PND-CNG-FUT-024", "pendant", "pendant_cone_glow", "Small cone pendant, black", "نجفة مخروط صغيرة، أسود",
  "Pendant 24 cm: the cone pendant in black gloss, for hanging in rows", "نجفة 24 سم: نفس النجفة أسود لامع، للتعليق في صفوف",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, DIN + ENT + BED, 1100, {"Dm": 0.24}, clr=C(0.0))
N("FLP-MNS-FUT-150", "floor_lamp", "floor_lamp_monolith_seam", "Monolith column floor lamp with light seams", "لمبة أرضية عمود مونوليث بخطوط نور",
  "Floor lamp: a slender gloss monolith column split by three glowing horizontal light seams along its height", "لمبة أرضية: عمود مونوليث لامع رفيع مقسوم بـ3 خطوط نور أفقية على طوله",
  LT(), LIV + BED + ENT, 2400, clr=C(0.1))
N("FLP-MNS-FUT-120", "floor_lamp", "floor_lamp_monolith_seam", "Short monolith column lamp, black", "لمبة عمود مونوليث قصيرة، أسود",
  "Floor lamp 120 cm: the monolith column in black gloss", "لمبة أرضية 120 سم: نفس العمود أسود لامع",
  LT(GBK), BED + LIV + MAJ, 2000, {"H": 1.20, "W": 0.18}, clr=C(0.1))
N("TLP-CON-FUT-044", "table_lamp", "table_lamp_cone_tapered", "Point to point cone table lamp", "أباجورة مخروطين سن في سن",
  "Table lamp: an inverted opal cone glowing on a slim gloss tapered cone base, point to point", "أباجورة: مخروط أوبال مقلوب منور على قاعدة مخروط لامعة رفيعة، سن في سن",
  {"glass": [GOP], "shell": SH()}, BED + LIV + OFF, 780, clr=C(0.1))
N("WSC-SMB-FUT-060", "wall_light", "wall_light_seam_bar", "Light seam wall bar", "أبليك بار بخط نور",
  "Wall light: a gloss bar split by a glowing horizontal seam along its length", "أبليك: بار لامع مقسوم بخط نور أفقي على طوله",
  LT(), BED + ENT + BTH + LIV, 720, clr=C(0.1))
N("WSC-SMB-FUT-100", "wall_light", "wall_light_seam_bar", "Long light seam wall bar, black", "أبليك بار طويل بخط نور، أسود",
  "Wall light 100 cm: the seam bar in black gloss, for over a mirror or a bed", "أبليك 100 سم: نفس البار أسود لامع، فوق مراية أو سرير",
  LT(GBK), BTH + BED + LIV, 980, {"W": 1.00}, clr=C(0.1))
# ---------------------------------------------------------------- bath / decor / rugs
N("VAN-MNS-FUT-120", "vanity", "vanity_monolith_seam", "Monolith vanity with light seam", "وحدة حوض مونوليث بخط نور",
  "Wall-hung vanity: a gloss monolith cabinet with a glowing seam under a gloss ceramic top with an integrated basin; fix at about 40 cm above the floor",
  "وحدة حوض معلقة: دولاب مونوليث لامع بخط نور تحت سطح سيراميك لامع بحوض مدمج؛ يتركب على ارتفاع حوالي 40 سم",
  {"shell": SH(), "light": [GOP], "ceramic": [CER, GBK]}, BTH, 6600, clr=C(0.7))
N("VAN-MNS-FUT-080", "vanity", "vanity_monolith_seam", "Compact monolith vanity, black", "وحدة حوض مونوليث صغيرة، أسود",
  "Wall-hung vanity 80 cm: the monolith vanity in black gloss with a white top", "وحدة حوض معلقة 80 سم: نفس الوحدة أسود لامع بسطح أبيض",
  {"shell": SH(GBK), "light": [GOP], "ceramic": [CER, GBK]}, BTH, 5300, {"W": 0.80, "D": 0.46}, clr=C(0.7))
N("VAS-CNP-FUT-042", "vase", "vase_cone_pair", "Cone vase pair", "زوج فازات مخروط",
  "Vases: a tall gloss ceramic cone vase and a shorter inverted cone vase as a pair", "فازات: فازة مخروط سيراميك لامع عالية وفازة مخروط مقلوب أقصر كزوج",
  {"ceramic": [CER, GBK]}, LIV + ENT + DIN, 560, clr=C(0.1))
N("SCU-MNS-FUT-046", "sculpture", "sculpture_seam_monolith", "Light seam obelisk sculpture", "تمثال مسلة بخطوط نور",
  "Sculpture: a small gloss obelisk split horizontally by two glowing light seams", "تمثال: مسلة لامعة صغيرة مقسومة بخطين نور أفقيين",
  LT(), LIV + OFF + ENT, 900, clr=C(0.0))
N("RUG-SML-FUT-200", "rug", "rug_seam_lines", "Seam line rug", "سجادة خطوط رفيعة",
  "Rug 200 x 140 cm: a rounded field crossed by fine straight lines in a second tone", "سجادة 200 × 140 سم: أرضية مدورة الأركان بتقطعها خطوط رفيعة مستقيمة بلون تاني",
  KR1(CHF, WHT), LIV + OFF + BED, 2100, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "61-futuristic-m", "items": items}, open(os.path.join(HERE, "batch_61_futuristic_m.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
