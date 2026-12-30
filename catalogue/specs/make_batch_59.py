"""make_batch_59.py -> batch_59_futuristic_k.json: 40 futuristic pieces (living, majlis, dining,
bedroom, children, bathroom, lighting, decor): puffy inflated forms and folded planes. 25 new builders
in tools/procedural/fut_b59.py and 15 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b59"):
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
SEC.update({"majlis_seating": "furniture", "kids_sofa": "furniture", "kids_desk": "furniture", "bath_mat": "textiles"})
MAJ = ["majlis"]
KR1 = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG]}
# ---------------------------------------------------------------- living
N("SOF-PUF-FUT-230", "sofa", "sofa_puffy", "Puffy inflated-look sofa, white boucle", "كنبة منفوخة، بوكليه أبيض",
  "Sofa: pillowy upholstered blocks that look inflated, a thick puffy seat, puffy back and two puffy rolled arms, on a recessed gloss plinth",
  "كنبة: بلوكات منجدة طرية شكلها منفوخ، قعدة تخينة منفوخة وضهر منفوخ ومسندين منفوخين ملفوفين، على قاعدة لامعة داخلة",
  {"fabric": [WHT, BCLG, FOG, LWH], "base": [BLK, CHRM]}, LIV + BED, 11400, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-PUF-FUT-290", "sofa", "sofa_puffy", "Long puffy sofa, grey boucle", "كنبة منفوخة طويلة، بوكليه رمادي",
  "Sofa 290 cm: the puffy sofa in grey boucle", "كنبة 290 سم: نفس الكنبة المنفوخة بوكليه رمادي",
  {"fabric": [BCLG, WHT, FOG], "base": [BLK, CHRM]}, LIV + MAJ, 13900, {"W": 2.90}, clr=C(0.9), seats=4, seat_h=0.42)
N("ARM-PUF-FUT-090", "armchair", "armchair_puffy", "Puffy inflated-look armchair", "فوتيه منفوخ",
  "Armchair: the pillowy inflated block chair, puffy seat, back and arms, on a recessed gloss plinth", "فوتيه: فوتيه بلوكات طرية شكلها منفوخ، قعدة وضهر ومساند منفوخة، على قاعدة لامعة داخلة",
  {"fabric": [WHT, BCLG, FOG, LWH], "base": [BLK, CHRM]}, LIV + BED + KIDS, 5200, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-PUF-FUT-100", "armchair", "armchair_puffy", "Wide puffy armchair, charcoal leather", "فوتيه منفوخ عريض، جلد فحمي",
  "Armchair 100 cm: the puffy chair in black leather", "فوتيه 100 سم: نفس الفوتيه المنفوخ جلد أسود",
  {"fabric": [LBK, BCLG, WHT], "base": [BLK, CHRM]}, LIV + OFF, 5900, {"W": 1.00}, clr=C(0.6), seats=1, seat_h=0.40)
N("POF-PRG-FUT-060", "pouf", "pouf_puffy_ring", "Puffy ring pouf with gloss centre", "بوف حلقة منفوخة بنص لامع",
  "Pouf: a pillowy torus ring of upholstery around a gloss centre disc set flush at the top", "بوف: حلقة منجدة منفوخة حوالين قرص لامع في النص مستوي مع السطح",
  {"fabric": [WHT, BCLG, FOG], "shell": SH()}, LIV + BED + KIDS + MAJ, 1300, clr=C(0.2))
N("POF-PRG-FUT-075", "pouf", "pouf_puffy_ring", "Large puffy ring pouf, grey and black", "بوف حلقة منفوخة كبير، رمادي وأسود",
  "Pouf 75 cm: the ring pouf in grey boucle with a black gloss centre", "بوف 75 سم: نفس البوف بوكليه رمادي بنص أسود لامع",
  {"fabric": [BCLG, WHT], "shell": SH(GBK)}, LIV + MAJ, 1600, {"Dm": 0.75, "H": 0.42}, clr=C(0.2))
N("CTB-FLZ-FUT-110", "coffee_table", "coffee_folded_plane", "Folded Z plane coffee table", "ترابيزة قهوة لوح متني Z",
  "Coffee table: one gloss plane folded into a Z, top, slanted web and floor plate, with soft folds", "ترابيزة قهوة: لوح لامع واحد متني على شكل Z، سطح وجنب مايل وقاعدة أرضية، بتنيات ناعمة",
  {"shell": SH()}, LIV + OFF, 2900, clr=C(0.5))
N("CTB-FLZ-FUT-090", "coffee_table", "coffee_folded_plane", "Small folded Z coffee table, black", "ترابيزة قهوة Z صغيرة، أسود",
  "Coffee table 90 cm: the folded Z table in black gloss", "ترابيزة قهوة 90 سم: نفس الترابيزة أسود لامع",
  {"shell": SH(GBK)}, LIV + BED, 2400, {"W": 0.90, "D": 0.55}, clr=C(0.5))
N("STB-FLC-FUT-045", "side_table", "side_folded_c", "Folded C slip-under side table", "ترابيزة جنب C متنية بتدخل تحت الكنبة",
  "Side table: a gloss plane folded into a C on its side that slips under a sofa arm", "ترابيزة جنب: لوح لامع متني على شكل C على جنبه بيدخل تحت مسند الكنبة",
  {"shell": SH()}, LIV + BED + OFF, 1100, clr=C(0.2))
N("CNS-FLW-FUT-120", "console", "console_folded_wall", "Folded wall plane console", "كونسول لوح متني على الحيطة",
  "Console: one gloss plane folded from the floor up the wall and out as a top, with a small folded lip at the front; fix to the wall", "كونسول: لوح لامع واحد متني من الأرض لفوق على الحيطة وطالع كسطح، بحافة صغيرة متنية قدام؛ يتثبت في الحيطة",
  {"shell": SH()}, ENT + LIV, 2600, clr=C(0.3))
N("CNS-FLW-FUT-160", "console", "console_folded_wall", "Long folded wall console, black", "كونسول لوح متني طويل، أسود",
  "Console 160 cm: the folded plane console in black gloss", "كونسول 160 سم: نفس الكونسول أسود لامع",
  {"shell": SH(GBK)}, ENT + LIV + DIN, 3200, {"W": 1.60}, clr=C(0.3))
N("BKC-FZZ-FUT-100", "bookcase", "bookcase_folded_zigzag", "Folded zigzag gloss bookcase", "مكتبة لوح متني زجزاج",
  "Bookcase: a gloss plane folded in a zigzag between two side panels, with level shelves at each fold", "مكتبة: لوح لامع متني زجزاج بين جنبين، برفوف مستوية عند كل تنية",
  {"shell": SH()}, LIV + OFF + KIDS, 4100, clr=C(0.5))
N("TVU-PUF-FUT-190", "tv_unit", "tv_unit_puffy_front", "Puffy front media unit", "وحدة تلفزيون بوشوش منفوخة",
  "Media unit: a gloss carcass with pillowy upholstered drawer fronts that look inflated, on a recessed LED-lit plinth", "وحدة تلفزيون: جسم لامع بوشوش أدراج منجدة شكلها منفوخ، على قاعدة داخلة منورة LED",
  {"shell": SH(), "fabric": [WHT, BCLG, FOG], "base": [BLK, CHRM], "light": [GOP]}, LIV + BED, 5800, clr=C(0.6))
N("TVU-PUF-FUT-240", "tv_unit", "tv_unit_puffy_front", "Long puffy front media unit, black and grey", "وحدة تلفزيون منفوخة طويلة، أسود ورمادي",
  "Media unit 240 cm: four puffy grey fronts on a black gloss carcass", "وحدة تلفزيون 240 سم: 4 وشوش منفوخة رمادي على جسم أسود لامع",
  {"shell": SH(GBK), "fabric": [BCLG, WHT], "base": [BLK, CHRM], "light": [GOP]}, LIV + MAJ, 6900, {"W": 2.40}, clr=C(0.6))
# ---------------------------------------------------------------- majlis
N("MJL-PUF-FUT-200", "majlis_seating", "majlis_puffy_floor", "Puffy majlis floor seating", "جلسة مجلس أرضية منفوخة",
  "Majlis floor seating: a long pillowy floor mattress with a row of puffy back cushions and puffy end bolsters, seat 28 cm", "جلسة مجلس أرضية: مرتبة أرضية طويلة منفوخة بصف مخدات ضهر منفوخة ومساند منفوخة عند الأطراف، القعدة 28 سم",
  {"fabric": [WHT, BCLG, FOG], "accent": [BCLG, CHF, FOG]}, MAJ, 7400, clr=C(0.8), seats=3, seat_h=0.28)
N("MJL-PUF-FUT-320", "majlis_seating", "majlis_puffy_floor", "Long puffy majlis seating, grey", "جلسة مجلس منفوخة طويلة، رمادي",
  "Majlis floor seating 320 cm: the puffy run in grey boucle with charcoal bolsters", "جلسة مجلس أرضية 320 سم: نفس الجلسة بوكليه رمادي بمساند فحمي",
  {"fabric": [BCLG, WHT], "accent": [CHF, BCLG]}, MAJ, 11200, {"W": 3.20}, clr=C(0.8), seats=5, seat_h=0.28)
N("CTB-TPF-FUT-070", "coffee_table", "majlis_tea_puffy", "Majlis tea table with puffy skirt", "ترابيزة شاي مجلس بجيبة منفوخة",
  "Majlis tea table: a gloss disc top with a puffy upholstered skirt ring wrapping its drum", "ترابيزة شاي مجلس: سطح قرص لامع بجيبة حلقة منجدة منفوخة لافة حوالين الدرام",
  {"shell": SH(), "fabric": [WHT, BCLG, FOG]}, MAJ + LIV, 1900, clr=C(0.4))
# ---------------------------------------------------------------- dining
N("DTB-FLV-FUT-180", "dining_table", "dining_folded_legs", "Folded V leg dining table", "ترابيزة سفرة رجول V متنية",
  "Dining table: a gloss top carried on two gloss planes each folded into a V leg", "ترابيزة سفرة: سطح لامع شايله لوحين لامعين كل واحد متني على شكل V",
  {"top": SH(), "base": SH()}, DIN, 8400, clr=C(0.9), seats=6)
N("DTB-FLV-FUT-220", "dining_table", "dining_folded_legs", "Long folded V leg dining table, black", "ترابيزة سفرة رجول V طويلة، أسود",
  "Dining table 220 cm: the folded V leg table in black gloss", "ترابيزة سفرة 220 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK)}, DIN, 10200, {"W": 2.20, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-PUF-FUT-052", "dining_chair", "dining_chair_puffy", "Puffy seat dining chair on folded frame", "كرسي سفرة قعدة منفوخة على فريم متني",
  "Dining chair: a pillowy upholstered seat and puffy back on slim folded gloss plane side frames", "كرسي سفرة: قعدة منجدة منفوخة وضهر منفوخ على جوانب فريم لوح لامع متني رفيع",
  {"fabric": [WHT, BCLG, FOG, LWH], "shell": SH()}, DIN + OFF, 1650, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-PUF-FUT-053", "dining_chair", "dining_chair_puffy", "Puffy seat dining chair, grey and black", "كرسي سفرة منفوخ، رمادي وأسود",
  "Dining chair: the puffy chair in grey boucle on a black gloss frame", "كرسي سفرة: نفس الكرسي بوكليه رمادي على فريم أسود لامع",
  {"fabric": [BCLG, WHT], "shell": SH(GBK)}, DIN, 1650, clr=C(0.3), seats=1, seat_h=0.46)
# ---------------------------------------------------------------- bedroom
N("BED-PUF-FUT-180", "bed", "bed_puffy", "Puffy inflated-look bed, king", "سرير منفوخ، كينج",
  "Bed: a pillowy upholstered surround and a headboard of three puffy panels, on a recessed gloss plinth", "سرير: سور منجد منفوخ وضهر من 3 بانوهات منفوخة، على قاعدة لامعة داخلة",
  {"fabric": [WHT, BCLG, FOG], "base": [BLK, CHRM], **BDF}, BED, 14200, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-PUF-FUT-160", "bed", "bed_puffy", "Puffy bed, queen, grey", "سرير منفوخ كوين، رمادي",
  "Bed 160: the puffy bed in grey boucle", "سرير 160: نفس السرير المنفوخ بوكليه رمادي",
  {"fabric": [BCLG, WHT], "base": [BLK, CHRM], **BDF}, BED, 12900, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NST-FLD-FUT-046", "nightstand", "nightstand_folded", "Folded spiral plane bedside table", "كومودينو لوح متني حلزوني",
  "Bedside table: a gloss plane folded into a square spiral, base, side, top, back down to a shelf", "كومودينو: لوح لامع متني على شكل حلزون مربع، قاعدة وجنب وسطح وراجع لتحت كرف",
  {"shell": SH()}, BED + KIDS, 1200, clr=C(0.2))
N("NST-FLD-FUT-040", "nightstand", "nightstand_folded", "Small folded bedside table, black", "كومودينو متني صغير، أسود",
  "Bedside table 40 cm: the folded spiral nightstand in black gloss", "كومودينو 40 سم: نفس الكومودينو أسود لامع",
  {"shell": SH(GBK)}, BED, 1050, {"W": 0.40, "D": 0.34, "H": 0.46}, clr=C(0.2))
N("WRD-PUF-FUT-180", "wardrobe", "wardrobe_puffy_doors", "Puffy door wardrobe", "دولاب بضلف منفوخة",
  "Wardrobe: a gloss carcass with tall pillowy upholstered doors that look gently inflated, on a recessed plinth", "دولاب: جسم لامع بضلف عالية منجدة شكلها منفوخ شوية، على قاعدة داخلة",
  {"shell": SH(), "fabric": [WHT, BCLG, FOG], "base": [BLK, CHRM]}, BED, 13600, clr=C(0.9))
# ---------------------------------------------------------------- children
N("KSF-PUF-FUT-100", "kids_sofa", "kids_sofa_puffy", "Children's puffy sofa", "كنبة أطفال منفوخة",
  "Children's sofa: a small pillowy block sofa with a puffy seat, back and arms, seat 26 cm", "كنبة أطفال: كنبة بلوكات صغيرة منفوخة بقعدة وضهر ومساند منفوخة، القعدة 26 سم",
  {"fabric": [WHT, BCLG, FOG]}, KIDS, 2400, clr=C(0.4), seats=2, seat_h=0.26)
N("KSF-PUF-FUT-080", "kids_sofa", "kids_sofa_puffy", "Children's puffy armchair-sofa, grey", "كنبة أطفال منفوخة صغيرة، رمادي",
  "Children's sofa 80 cm: the puffy kids' sofa in grey boucle, one to two seats", "كنبة أطفال 80 سم: نفس الكنبة بوكليه رمادي، لواحد أو اتنين",
  {"fabric": [BCLG, WHT]}, KIDS, 1900, {"W": 0.80}, clr=C(0.4), seats=1, seat_h=0.26)
N("KDS-FLD-FUT-100", "kids_desk", "kids_desk_folded", "Children's folded plane desk with puffy pinboard", "مكتب أطفال لوح متني بلوحة تثبيت منفوخة",
  "Children's desk: one gloss plane folded into a desk top and two sides, 58 cm high, with a puffy upholstered pinboard panel at the back", "مكتب أطفال: لوح لامع واحد متني لسطح وجنبين، ارتفاعه 58 سم، بلوحة تثبيت منجدة منفوخة ورا",
  {"shell": SH(), "fabric": [WHT, BCLG, FOG]}, KIDS, 2600, clr=C(0.5))
# ---------------------------------------------------------------- lighting
N("PND-PCL-FUT-070", "pendant", "pendant_puffy_cloud", "Puffy cushion opal pendant", "نجفة مخدة أوبال منفوخة",
  "Pendant: a pillowy inflated opal shade like a soft square cushion, glowing, on one cable", "نجفة: غطا أوبال منفوخ زي مخدة مربعة طرية، منور، بكابل واحد",
  {"glass": [GOP], "metal": [CHRM, BLK]}, BED + LIV + KIDS, 2200, clr=C(0.0))
N("PND-PCL-FUT-050", "pendant", "pendant_puffy_cloud", "Small puffy cushion pendant", "نجفة مخدة منفوخة صغيرة",
  "Pendant 50 cm: the puffy cushion pendant with a black cable", "نجفة 50 سم: نفس النجفة بكابل أسود",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS + ENT, 1700, {"W": 0.50}, clr=C(0.0))
N("TLP-PUF-FUT-036", "table_lamp", "table_lamp_puffy", "Puffy opal cube table lamp", "أباجورة مكعب أوبال منفوخ",
  "Table lamp: a pillowy inflated opal cube glowing on a polished disc base", "أباجورة: مكعب أوبال منفوخ منور على قاعدة قرص مصقولة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, BED + KIDS + LIV, 720, clr=C(0.1))
N("FLP-FLB-FUT-155", "floor_lamp", "floor_lamp_folded_blade", "Folded blade floor lamp", "لمبة أرضية شفرة متنية",
  "Floor lamp: one gloss plane folded from a floor plate up into a tall blade that bends forward at the top, an opal LED under the bend", "لمبة أرضية: لوح لامع واحد متني من قاعدة أرضية لشفرة عالية بتنحني لقدام فوق، بـLED أوبال تحت التنية",
  {"shell": SH(), "glass": [GOP]}, LIV + BED + OFF, 1900, clr=C(0.1))
N("WSC-FLV-FUT-030", "wall_light", "wall_light_folded", "Folded V wall washer light", "أبليك لوح متني V",
  "Wall light: a gloss plane folded into a shallow V away from the wall, an opal LED washing light up and down", "أبليك: لوح لامع متني على شكل V بعيد عن الحيطة شوية، بـLED أوبال بيرمي النور لفوق ولتحت",
  {"shell": SH(), "glass": [GOP]}, BED + ENT + LIV + BTH, 690, clr=C(0.1))
# ---------------------------------------------------------------- bath / decor / rugs
N("BMT-PUF-FUT-080", "bath_mat", "bath_mat_puffy", "Quilted square bath mat", "دواسة حمام مربعات مكتّفة",
  "Bath mat 80 x 50 cm: a quilted mat of soft rounded squares", "دواسة حمام 80 × 50 سم: دواسة مكتّفة من مربعات طرية مدورة",
  {"fabric": [WHT, FOG, BCLG]}, BTH, 280, clr=C(0.0))
N("VAS-PUF-FUT-030", "vase", "vase_puffy", "Puffy cushion gloss vase", "فازة مخدة منفوخة لامعة",
  "Vase: a pillowy inflated gloss ceramic vessel like a soft cushion standing on end, with a small mouth", "فازة: آنية سيراميك لامعة منفوخة زي مخدة طرية واقفة، ببق صغير",
  {"ceramic": [CER, GBK]}, LIV + BED + ENT, 480, clr=C(0.1))
N("MIR-PUF-FUT-090", "mirror", "mirror_puffy_frame", "Puffy upholstered frame mirror", "مراية ببرواز منجد منفوخ",
  "Wall mirror: a mirror in a pillowy upholstered frame that looks inflated", "مراية حيطة: مراية في برواز منجد منفوخ",
  {"glass": [MIR], "fabric": [WHT, BCLG, FOG]}, BED + ENT + KIDS, 1600, clr=C(0.1))
N("RUG-PTF-FUT-200", "rug", "rug_puffy_tufts", "Raised tuft dot rug", "سجادة نقط بارزة",
  "Rug 200 x 140 cm: a soft rounded field with a grid of raised round tufts in a second tone", "سجادة 200 × 140 سم: أرضية طرية مدورة الأركان عليها شبكة نقط مدورة بارزة بلون تاني",
  KR1(WHT, FOG), LIV + BED + KIDS, 2200, clr=C(0.0))
N("RUG-PTF-FUT-280", "rug", "rug_puffy_tufts", "Large raised tuft rug, charcoal", "سجادة نقط بارزة كبيرة، فحمي",
  "Rug 280 x 200 cm: the tuft dot rug on a charcoal field", "سجادة 280 × 200 سم: نفس السجادة على أرضية فحمي",
  KR1(CHF, WHT), LIV + MAJ, 3600, {"W": 2.80, "D": 2.00}, clr=C(0.0))

N("TLP-PUF-FUT-028", "table_lamp", "table_lamp_puffy", "Small puffy opal cube lamp, black base", "أباجورة مكعب منفوخ صغيرة، قاعدة سودا",
  "Table lamp 28 cm: the puffy opal cube on a black base", "أباجورة 28 سم: نفس المكعب المنفوخ على قاعدة سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, KIDS + BED, 620, {"H": 0.28}, clr=C(0.1))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "59-futuristic-k", "items": items}, open(os.path.join(HERE, "batch_59_futuristic_k.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
