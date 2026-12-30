"""make_batch_63.py -> batch_63_futuristic_o.json: 40 futuristic pieces (living, majlis, dining,
bedroom, lighting, decor): space-frame lattices of struts and ball nodes, and tension-cable structures.
18 new builders in tools/procedural/fut_b63.py and 22 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b63"):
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
MAJ = ["majlis"]
KR1 = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG]}
MT = lambda first=CHRM: [first] + [m for m in (CHRM, BLK, SST) if m != first]
# ---------------------------------------------------------------- living
N("SOF-SPF-FUT-230", "sofa", "sofa_spaceframe", "Space-frame base sofa", "كنبة على قاعدة شبكة فراغية",
  "Sofa: white leather seat and back cushions on a polished space-frame base of slim struts and ball nodes", "كنبة: مخدات قعدة وضهر جلد أبيض على قاعدة شبكة فراغية مصقولة من أسياخ رفيعة وعُقد كروية",
  {"fabric": UP(), "metal": MT()}, LIV + OFF, 11800, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-SPF-FUT-290", "sofa", "sofa_spaceframe", "Long space-frame sofa, black and grey", "كنبة شبكة فراغية طويلة، أسود ورمادي",
  "Sofa 290 cm: the space-frame sofa with a black frame and grey boucle", "كنبة 290 سم: نفس الكنبة بفريم أسود وبوكليه رمادي",
  {"fabric": UP(BCLG), "metal": MT(BLK)}, LIV + MAJ, 14100, {"W": 2.90}, clr=C(0.9), seats=4, seat_h=0.42)
N("ARM-SPF-FUT-080", "armchair", "chair_spaceframe", "Space-frame base lounge chair", "فوتيه على قاعدة شبكة فراغية",
  "Lounge chair: a white leather seat and back on a polished space-frame cube base", "فوتيه: قعدة وضهر جلد أبيض على قاعدة مكعب شبكة فراغية مصقولة",
  {"fabric": UP(), "metal": MT()}, LIV + BED + OFF, 5200, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-SPF-FUT-088", "armchair", "chair_spaceframe", "Wide space-frame chair, black", "فوتيه شبكة فراغية عريض، أسود",
  "Lounge chair 88 cm: the space-frame chair with a black frame and black leather", "فوتيه 88 سم: نفس الفوتيه بفريم أسود وجلد أسود",
  {"fabric": UP(LBK), "metal": MT(BLK)}, LIV + OFF, 5700, {"W": 0.88, "D": 0.86}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-TNS-FUT-100", "coffee_table", "coffee_tensegrity", "Tensegrity floating glass coffee table", "ترابيزة قهوة زجاج طايرة بشد الكابلات",
  "Coffee table: a clear glass top on a tensegrity base, two polished T-frames hooked by thin steel cables so the top seems to float", "ترابيزة قهوة: سطح زجاج شفاف على قاعدة شد، إطارين T مصقولين متشبكين بكابلات صلب رفيعة فالسطح كأنه طاير",
  {"glass": [CLR], "metal": MT()}, LIV + OFF, 3800, clr=C(0.5))
N("CTB-TNS-FUT-120", "coffee_table", "coffee_tensegrity", "Large tensegrity coffee table, black", "ترابيزة قهوة شد كبيرة، أسود",
  "Coffee table 120 cm: the tensegrity table with a black frame", "ترابيزة قهوة 120 سم: نفس الترابيزة بفريم أسود",
  {"glass": [CLR], "metal": MT(BLK)}, LIV + MAJ, 4400, {"W": 1.20, "D": 0.70}, clr=C(0.5))
N("STB-SPF-FUT-045", "side_table", "side_spaceframe_cube", "Space-frame cube side table", "ترابيزة جنب مكعب شبكة فراغية",
  "Side table: a gloss top on a polished space-frame cube of struts with ball nodes", "ترابيزة جنب: سطح لامع على مكعب شبكة فراغية مصقولة من أسياخ وعُقد كروية",
  {"shell": SH(), "metal": MT()}, LIV + BED + OFF, 1250, clr=C(0.2))
N("STB-SPF-FUT-038", "side_table", "side_spaceframe_cube", "Small space-frame side table, black", "ترابيزة جنب شبكة فراغية صغيرة، أسود",
  "Side table 38 cm: the space-frame cube in black", "ترابيزة جنب 38 سم: نفس المكعب أسود",
  {"shell": SH(GBK), "metal": MT(BLK)}, LIV + BED + KIDS, 1100, {"W": 0.38, "H": 0.48}, clr=C(0.2))
N("CNS-TNS-FUT-130", "console", "console_tension", "Cable braced A-leg console", "كونسول رجول A بكابلات شد",
  "Console: a gloss top on two slim polished A-legs braced by crossed steel tension cables along the back", "كونسول: سطح لامع على رجلين A رفيعين مصقولين مربوطين بكابلات شد صلب متقاطعة من ورا",
  {"shell": SH(), "metal": MT()}, ENT + LIV + DIN, 3400, clr=C(0.3))
N("CNS-TNS-FUT-160", "console", "console_tension", "Long cable braced console, black", "كونسول كابلات طويل، أسود",
  "Console 160 cm: the cable braced console in black", "كونسول 160 سم: نفس الكونسول أسود",
  {"shell": SH(GBK), "metal": MT(BLK)}, ENT + LIV, 3900, {"W": 1.60}, clr=C(0.3))
N("BKC-SPF-FUT-100", "bookcase", "bookcase_spaceframe", "Space-frame tower bookcase", "مكتبة برج شبكة فراغية",
  "Bookcase: gloss shelves held in a polished space-frame tower of slim struts with diagonal bracing and ball nodes", "مكتبة: رفوف لامعة جوه برج شبكة فراغية مصقولة من أسياخ رفيعة بتقوية مايلة وعُقد كروية",
  {"shell": SH(), "metal": MT()}, LIV + OFF + KIDS, 4600, clr=C(0.5))
N("BKC-SPF-FUT-140", "bookcase", "bookcase_spaceframe", "Wide space-frame bookcase, black", "مكتبة شبكة فراغية عريضة، أسود",
  "Bookcase 140 cm: the space-frame tower, wider, in black", "مكتبة 140 سم: نفس البرج أعرض أسود",
  {"shell": SH(GBK), "metal": MT(BLK)}, OFF + LIV, 5600, {"W": 1.40}, clr=C(0.5))
N("TVU-SPF-FUT-200", "tv_unit", "tv_unit_spaceframe", "Space-frame base media unit", "وحدة تلفزيون على قاعدة شبكة فراغية",
  "Media unit: a gloss closed box with push-open fronts sitting on a low polished space-frame base", "وحدة تلفزيون: صندوق لامع مقفول بوشوش بالضغط على قاعدة شبكة فراغية مصقولة واطية",
  {"shell": SH(), "door": SH(), "metal": MT()}, LIV + BED, 5900, clr=C(0.6))
N("TVU-SPF-FUT-240", "tv_unit", "tv_unit_spaceframe", "Long space-frame media unit, black", "وحدة تلفزيون شبكة فراغية طويلة، أسود",
  "Media unit 240 cm: the space-frame unit in black", "وحدة تلفزيون 240 سم: نفس الوحدة أسود",
  {"shell": SH(GBK), "door": SH(GBK), "metal": MT(BLK)}, LIV + MAJ, 6900, {"W": 2.40}, clr=C(0.6))
# ---------------------------------------------------------------- dining / majlis
N("DTB-SPF-FUT-190", "dining_table", "dining_spaceframe", "Space-frame truss dining table", "ترابيزة سفرة بقاعدة جمالون فراغي",
  "Dining table: a gloss top on a polished space-frame truss base of two inverted pyramids joined by a spine", "ترابيزة سفرة: سطح لامع على قاعدة جمالون فراغي مصقول من هرمين مقلوبين متوصلين بعمود فقري",
  {"top": SH(), "base": MT()}, DIN, 9600, clr=C(0.9), seats=6)
N("DTB-SPF-FUT-230", "dining_table", "dining_spaceframe", "Long space-frame dining table, black", "ترابيزة سفرة جمالون طويلة، أسود",
  "Dining table 230 cm: the truss table in black", "ترابيزة سفرة 230 سم: نفس الترابيزة أسود",
  {"top": SH(GBK), "base": MT(BLK)}, DIN, 11400, {"W": 2.30, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-SPF-FUT-048", "dining_chair", "dining_chair_spaceframe", "Space-frame dining chair", "كرسي سفرة شبكة فراغية",
  "Dining chair: a white leather seat and back pad on a polished space-frame of slim struts with ball nodes", "كرسي سفرة: قعدة ومخدة ضهر جلد أبيض على شبكة فراغية مصقولة من أسياخ رفيعة وعُقد كروية",
  {"fabric": UP(), "metal": MT()}, DIN + OFF, 1450, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-SPF-FUT-049", "dining_chair", "dining_chair_spaceframe", "Space-frame dining chair, black", "كرسي سفرة شبكة فراغية، أسود",
  "Dining chair: the space-frame chair in black with black leather", "كرسي سفرة: نفس الكرسي أسود بجلد أسود",
  {"fabric": UP(LBK), "metal": MT(BLK)}, DIN, 1450, clr=C(0.3), seats=1, seat_h=0.46)
N("CTB-TNM-FUT-070", "coffee_table", "majlis_tea_tension", "Cable drum majlis tea table", "ترابيزة شاي مجلس درام كابلات",
  "Majlis tea table: a round gloss tray top on a tension base, a polished ring foot and upper ring joined by a twisted circle of fine steel cables round one central post", "ترابيزة شاي مجلس: سطح صينية مدورة لامعة على قاعدة شد، حلقة أرضية وحلقة فوق مصقولين متوصلين بدايرة كابلات صلب رفيعة ملفوفة حوالين عمود في النص",
  {"shell": SH(), "metal": MT()}, MAJ + LIV, 2100, clr=C(0.4))
N("CTB-TNM-FUT-090", "coffee_table", "majlis_tea_tension", "Large cable drum tea table, black", "ترابيزة شاي درام كابلات كبيرة، أسود",
  "Majlis tea table 90 cm: the cable drum in black", "ترابيزة شاي مجلس 90 سم: نفس الدرام أسود",
  {"shell": SH(GBK), "metal": MT(BLK)}, MAJ, 2600, {"Dm": 0.90}, clr=C(0.4))
# ---------------------------------------------------------------- bedroom
N("BED-SPF-FUT-180", "bed", "bed_spaceframe", "Space-frame bed, king", "سرير شبكة فراغية، كينج",
  "Bed: a gloss deck platform on a polished space-frame base with an upholstered headboard panel in a triangulated strut frame", "سرير: منصة لامعة على قاعدة شبكة فراغية مصقولة بضهر منجد جوه فريم أسياخ مثلثات",
  {"shell": SH(), "metal": MT(), "fabric": [WHT, BCLG, FOG], **BDF}, BED, 14400, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-SPF-FUT-160", "bed", "bed_spaceframe", "Space-frame bed, queen, black", "سرير شبكة فراغية كوين، أسود",
  "Bed 160: the space-frame bed in black with a grey headboard pad", "سرير 160: نفس السرير أسود بضهر رمادي",
  {"shell": SH(GBK), "metal": MT(BLK), "fabric": [BCLG, WHT], **BDF}, BED, 12900, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NST-SPF-FUT-046", "nightstand", "nightstand_spaceframe", "Space-frame bedside table", "كومودينو شبكة فراغية",
  "Bedside table: a gloss drawer box and low shelf held in a polished space-frame cube", "كومودينو: صندوق درج لامع ورف واطي جوه مكعب شبكة فراغية مصقولة",
  {"shell": SH(), "door": SH(GBK), "metal": MT()}, BED + KIDS, 1450, clr=C(0.2))
N("NST-SPF-FUT-040", "nightstand", "nightstand_spaceframe", "Small space-frame bedside table, black", "كومودينو شبكة فراغية صغير، أسود",
  "Bedside table 40 cm: the space-frame nightstand in black", "كومودينو 40 سم: نفس الكومودينو أسود",
  {"shell": SH(GBK), "door": SH(), "metal": MT(BLK)}, BED, 1300, {"W": 0.40, "D": 0.36, "H": 0.48}, clr=C(0.2))
# ---------------------------------------------------------------- lighting
N("PND-SPR-FUT-080", "pendant", "pendant_spaceframe_ring", "Space-frame ring LED pendant", "نجفة حلقة شبكة فراغية LED",
  "Pendant: a polished space-frame ring of triangulated struts with opal LED tubes along the lower chord, hung on three cables", "نجفة: حلقة شبكة فراغية مصقولة من أسياخ مثلثات بأنابيب LED أوبال على الضلع السفلي، متعلقة بـ3 كابلات",
  {"glass": [GOP], "metal": MT()}, DIN + LIV + MAJ, 4200, clr=C(0.0))
N("PND-SPR-FUT-120", "pendant", "pendant_spaceframe_ring", "Large space-frame ring pendant, black", "نجفة حلقة شبكة فراغية كبيرة، أسود",
  "Pendant 120 cm: the space-frame ring in black, for a majlis or dining", "نجفة 120 سم: نفس الحلقة أسود، لمجلس أو سفرة",
  {"glass": [GOP], "metal": MT(BLK)}, MAJ + DIN, 5600, {"Dm": 1.20}, clr=C(0.0))
N("FLP-TNS-FUT-155", "floor_lamp", "floor_lamp_tension", "Cable stayed LED floor lamp", "لمبة أرضية بكابلات شد",
  "Floor lamp: a slim polished mast held on a disc foot by three fine steel tension cables to a collar, an opal LED wand along the upper half", "لمبة أرضية: صاري رفيع مصقول مثبت على قاعدة قرص بـ3 كابلات شد صلب رفيعة لطوق، بعصاية LED أوبال في النص العلوي",
  {"glass": [GOP], "metal": MT()}, LIV + BED + OFF, 1900, clr=C(0.1))
N("FLP-TNS-FUT-125", "floor_lamp", "floor_lamp_tension", "Short cable stayed floor lamp, black", "لمبة كابلات شد قصيرة، أسود",
  "Floor lamp 125 cm: the cable stayed lamp in black", "لمبة أرضية 125 سم: نفس اللمبة أسود",
  {"glass": [GOP], "metal": MT(BLK)}, BED + KIDS + LIV, 1600, {"H": 1.25}, clr=C(0.1))
N("TLP-SPF-FUT-040", "table_lamp", "table_lamp_spaceframe", "Opal cube in space-frame table lamp", "أباجورة مكعب أوبال في شبكة فراغية",
  "Table lamp: an opal glass cube glowing inside a polished space-frame cube of struts and ball nodes", "أباجورة: مكعب زجاج أوبال منور جوه مكعب شبكة فراغية مصقولة من أسياخ وعُقد كروية",
  {"glass": [GOP], "metal": MT()}, BED + LIV + OFF, 820, clr=C(0.1))
N("TLP-SPF-FUT-030", "table_lamp", "table_lamp_spaceframe", "Small space-frame table lamp, black", "أباجورة شبكة فراغية صغيرة، أسود",
  "Table lamp 30 cm: the space-frame lamp in black", "أباجورة 30 سم: نفس الأباجورة أسود",
  {"glass": [GOP], "metal": MT(BLK)}, BED + KIDS, 680, {"H": 0.30}, clr=C(0.1))
N("WSC-SPF-FUT-030", "wall_light", "wall_light_spaceframe", "Triangulated strut wall light", "أبليك أسياخ مثلثات",
  "Wall light: a small polished triangulated space-frame bracket holding an opal glass rod", "أبليك: كابولي شبكة فراغية صغير مصقول من مثلثات شايل عصاية زجاج أوبال",
  {"glass": [GOP], "metal": MT()}, BED + ENT + LIV + BTH, 690, clr=C(0.1))
N("WSC-SPF-FUT-050", "wall_light", "wall_light_spaceframe", "Wide strut wall light, black", "أبليك أسياخ عريض، أسود",
  "Wall light 50 cm: the strut wall light, wider, in black", "أبليك 50 سم: نفس الأبليك أعرض أسود",
  {"glass": [GOP], "metal": MT(BLK)}, BTH + BED + LIV, 860, {"W": 0.50}, clr=C(0.1))
# ---------------------------------------------------------------- decor / rugs
N("SCU-TNS-FUT-040", "sculpture", "sculpture_tensegrity", "Tensegrity prism sculpture", "تمثال منشور شد",
  "Sculpture: a tensegrity prism, three polished struts that never touch held in the air by fine steel cables over a triangular gloss base", "تمثال: منشور شد، 3 أسياخ مصقولة مابتلمسش بعض متعلقة في الهوا بكابلات صلب رفيعة فوق قاعدة مثلثة لامعة",
  {"metal": MT(), "shell": SH()}, LIV + OFF + ENT, 950, clr=C(0.0))
N("SCU-TNS-FUT-060", "sculpture", "sculpture_tensegrity", "Large tensegrity sculpture, black", "تمثال شد كبير، أسود",
  "Sculpture 60 cm: the tensegrity prism in black", "تمثال 60 سم: نفس المنشور أسود",
  {"metal": MT(BLK), "shell": SH(GBK)}, LIV + MAJ + ENT, 1300, {"H": 0.60}, clr=C(0.0))
N("RUG-LTC-FUT-200", "rug", "rug_lattice", "Triangulated lattice rug", "سجادة شبكة مثلثات",
  "Rug 200 x 140 cm: a rounded field with a triangulated lattice of fine lines in a second tone", "سجادة 200 × 140 سم: أرضية مدورة الأركان بشبكة مثلثات من خطوط رفيعة بلون تاني",
  KR1(WHT, CHF), LIV + OFF + BED, 2100, clr=C(0.0))
N("RUG-LTC-FUT-280", "rug", "rug_lattice", "Large lattice rug, charcoal", "سجادة شبكة كبيرة، فحمي",
  "Rug 280 x 200 cm: the lattice rug on a charcoal field", "سجادة 280 × 200 سم: نفس السجادة على أرضية فحمي",
  KR1(CHF, WHT), LIV + MAJ, 3600, {"W": 2.80, "D": 2.00}, clr=C(0.0))
N("RUG-LTC-FUT-160", "rug", "rug_lattice", "Small lattice rug, grey", "سجادة شبكة صغيرة، رمادي",
  "Rug 160 x 230 cm: the lattice rug in grey on white, for a bedside or office", "سجادة 160 × 230 سم: نفس السجادة رمادي على أبيض، لجنب السرير أو المكتب",
  KR1(FOG, WHT), BED + OFF + KIDS, 2400, {"W": 2.30, "D": 1.60}, clr=C(0.0))
N("SOF-SPF-FUT-180", "sofa", "sofa_spaceframe", "Compact space-frame loveseat", "كنبة شبكة فراغية صغيرة",
  "Sofa 180 cm, two seats: the space-frame sofa in white leather", "كنبة 180 سم لاتنين: نفس الكنبة جلد أبيض",
  {"fabric": UP(), "metal": MT()}, LIV + BED + OFF, 9200, {"W": 1.80}, clr=C(0.9), seats=2, seat_h=0.42)

N("PND-SPR-FUT-060", "pendant", "pendant_spaceframe_ring", "Small space-frame ring pendant", "نجفة حلقة شبكة فراغية صغيرة",
  "Pendant 60 cm: the space-frame ring, smaller, for a bedroom or office", "نجفة 60 سم: نفس الحلقة أصغر، لأوضة نوم أو مكتب",
  {"glass": [GOP], "metal": MT()}, BED + OFF + KIDS, 3300, {"Dm": 0.60}, clr=C(0.0))
N("DCH-SPF-FUT-050", "dining_chair", "dining_chair_spaceframe", "Space-frame dining chair, grey", "كرسي سفرة شبكة فراغية، رمادي",
  "Dining chair: the space-frame chair in chrome with grey boucle", "كرسي سفرة: نفس الكرسي كروم ببوكليه رمادي",
  {"fabric": UP(BCLG), "metal": MT()}, DIN + OFF, 1450, clr=C(0.3), seats=1, seat_h=0.46)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "63-futuristic-o", "items": items}, open(os.path.join(HERE, "batch_63_futuristic_o.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
