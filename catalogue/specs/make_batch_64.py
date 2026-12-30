"""make_batch_64.py -> batch_64_futuristic_p.json: 40 futuristic pieces (living, majlis, dining,
bedroom, lighting, decor): visor forms cut by glowing slots, gyroscope rings and leaning planes.
19 new builders in tools/procedural/fut_b64.py and 21 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b64"):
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
MT = lambda first=CHRM: [first] + [m for m in (CHRM, BLK, SST) if m != first]
# ---------------------------------------------------------------- living
N("SOF-VSR-FUT-230", "sofa", "sofa_visor_back", "Visor slot shell sofa", "كنبة صدفة بشق نور",
  "Sofa: a gloss shell wrapping the back and arms with a glowing visor slot along the back, white leather seat and back cushions inside, on a recessed plinth",
  "كنبة: صدفة لامعة لافة على الضهر والمساند بشق نور على طول الضهر، بمخدات قعدة وضهر جلد أبيض جوه، على قاعدة داخلة",
  {"shell": SH(), "light": [GOP], "fabric": UP(), "base": [BLK, CHRM]}, LIV + OFF, 12600, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-VSR-FUT-290", "sofa", "sofa_visor_back", "Long visor slot sofa, black", "كنبة شق نور طويلة، أسود",
  "Sofa 290 cm: the visor sofa in black gloss with black leather", "كنبة 290 سم: نفس الكنبة أسود لامع بجلد أسود",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(LBK), "base": [BLK, CHRM]}, LIV + MAJ, 15100, {"W": 2.90}, clr=C(0.9), seats=4, seat_h=0.42)
N("ARM-VSR-FUT-082", "armchair", "chair_visor_pod", "Visor pod lounge chair", "فوتيه كبسولة بشق نور",
  "Lounge chair: a tall soft-cornered gloss pod open at the front with a glowing visor slot round the back at head height, a white leather seat and back inside", "فوتيه: كبسولة لامعة عالية بأركان ناعمة مفتوحة من قدام بشق نور ورا على مستوى الراس، بقعدة وضهر جلد أبيض جوه",
  {"shell": SH(), "light": [GOP], "fabric": UP(), "base": [BLK, CHRM]}, LIV + BED + OFF, 6400, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-VSR-FUT-090", "armchair", "chair_visor_pod", "Wide visor pod chair, black", "فوتيه كبسولة عريض، أسود",
  "Lounge chair 90 cm: the visor pod in black gloss with grey boucle", "فوتيه 90 سم: نفس الكبسولة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(BCLG), "base": [BLK, CHRM]}, LIV + OFF + MAJ, 6900, {"W": 0.90, "D": 0.88}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-VSR-FUT-110", "coffee_table", "coffee_visor_block", "Hovering visor block coffee table", "ترابيزة قهوة بلوك بشق نور",
  "Coffee table: a soft-edged gloss block cut all round by one deep glowing slot so the top seems to hover over the base", "ترابيزة قهوة: بلوك لامع بحواف ناعمة مقطوع من كل ناحية بشق نور عميق فالسطح كأنه طاير فوق القاعدة",
  {"shell": SH(), "light": [GOP]}, LIV + MAJ, 4100, clr=C(0.6))
N("CTB-VSR-FUT-090", "coffee_table", "coffee_visor_block", "Square visor block coffee table, black", "ترابيزة قهوة بشق نور مربعة، أسود",
  "Coffee table 90 x 90 cm: the visor block in black gloss", "ترابيزة قهوة 90 × 90 سم: نفس البلوك أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, LIV + BED + MAJ, 3800, {"W": 0.90, "D": 0.90}, clr=C(0.6))
N("STB-GYR-FUT-044", "side_table", "side_gyro", "Gyroscope ring side table", "ترابيزة جنب حلقات جيروسكوب",
  "Side table: a gloss disc top on two polished rings set at right angles like a gyroscope, on a small disc foot", "ترابيزة جنب: سطح قرص لامع على حلقتين مصقولتين متعامدتين زي الجيروسكوب، على قاعدة قرص صغيرة",
  {"shell": SH(), "metal": MT()}, LIV + BED + OFF, 1350, clr=C(0.2))
N("STB-GYR-FUT-038", "side_table", "side_gyro", "Small gyroscope side table, black", "ترابيزة جنب جيروسكوب صغيرة، أسود",
  "Side table 38 cm: the gyroscope table in black", "ترابيزة جنب 38 سم: نفس الترابيزة أسود",
  {"shell": SH(GBK), "metal": MT(BLK)}, LIV + BED, 1200, {"Dm": 0.38, "H": 0.48}, clr=C(0.2))
N("CNS-LEN-FUT-120", "console", "console_lean", "Leaning plane console", "كونسول لوح مسنود",
  "Console: a gloss plane leaning back against the wall at six degrees on a floor rail, with a level top shelf slotted through it; fix the top to the wall", "كونسول: لوح لامع مسنود على الحيطة بميل 6 درجات على قاعدة أرضية، برف علوي مستوي داخل فيه؛ يتثبت من فوق في الحيطة",
  {"shell": SH()}, ENT + LIV, 2600, clr=C(0.3))
N("CNS-LEN-FUT-160", "console", "console_lean", "Long leaning console, black", "كونسول مسنود طويل، أسود",
  "Console 160 cm: the leaning plane console in black gloss", "كونسول 160 سم: نفس الكونسول أسود لامع",
  {"shell": SH(GBK)}, ENT + LIV + DIN, 3100, {"W": 1.60}, clr=C(0.3))
N("BKC-LEN-FUT-080", "bookcase", "bookcase_lean", "Leaning ladder bookcase", "مكتبة سلم مسنودة",
  "Bookcase: a leaning ladder of gloss side planes and level gloss shelves that narrow towards the top, resting on the wall; fix the top to the wall", "مكتبة: سلم مسنود من جنبين لامعين ورفوف لامعة مستوية بتضيق لفوق، ساندة على الحيطة؛ تتثبت من فوق في الحيطة",
  {"shell": SH()}, LIV + OFF + BED, 3200, clr=C(0.4))
N("BKC-LEN-FUT-060", "bookcase", "bookcase_lean", "Narrow leaning bookcase, black", "مكتبة مسنودة ضيقة، أسود",
  "Bookcase 60 cm: the leaning ladder, narrower, in black gloss", "مكتبة 60 سم: نفس السلم أضيق أسود لامع",
  {"shell": SH(GBK)}, OFF + BED + KIDS, 2700, {"W": 0.60}, clr=C(0.4))
N("TVU-VSR-FUT-200", "tv_unit", "tv_unit_visor", "Visor slot media unit", "وحدة تلفزيون بشق نور",
  "Media unit: a soft-ended gloss low unit cut along its length by a glowing visor slot above the push-open fronts, on a recessed plinth", "وحدة تلفزيون: وحدة لامعة واطية بأطراف ناعمة مقطوعة بشق نور على طولها فوق الوشوش اللي بتتفتح بالضغط، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "light": [GOP], "base": [BLK, CHRM]}, LIV + BED, 6100, clr=C(0.6))
N("TVU-VSR-FUT-260", "tv_unit", "tv_unit_visor", "Long visor media unit, black", "وحدة تلفزيون شق نور طويلة، أسود",
  "Media unit 260 cm: the visor unit in black gloss", "وحدة تلفزيون 260 سم: نفس الوحدة أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "light": [GOP], "base": [BLK, CHRM]}, LIV + MAJ, 7400, {"W": 2.60}, clr=C(0.6))
# ---------------------------------------------------------------- dining / majlis
N("DTB-GYR-FUT-180", "dining_table", "dining_gyro_base", "Gyroscope ring base dining table", "ترابيزة سفرة بقواعد جيروسكوب",
  "Dining table: a gloss top on two polished gyroscope bases, each two rings crossed at right angles", "ترابيزة سفرة: سطح لامع على قاعدتين جيروسكوب مصقولين، كل واحدة حلقتين متعامدتين",
  {"top": SH(), "base": MT()}, DIN, 9400, clr=C(0.9), seats=6)
N("DTB-GYR-FUT-220", "dining_table", "dining_gyro_base", "Long gyroscope dining table, black", "ترابيزة سفرة جيروسكوب طويلة، أسود",
  "Dining table 220 cm: the gyroscope table in black", "ترابيزة سفرة 220 سم: نفس الترابيزة أسود",
  {"top": SH(GBK), "base": MT(BLK)}, DIN, 11000, {"W": 2.20, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-VSR-FUT-050", "dining_chair", "dining_chair_visor", "Visor back sled dining chair", "كرسي سفرة ضهر بشق نور",
  "Dining chair: a gloss shell chair whose back is cut by a glowing visor slot, a white seat pad, on a polished sled base", "كرسي سفرة: كرسي صدفة لامع ضهره مقطوع بشق نور، بمخدة قعدة بيضا، على قاعدة زحافة مصقولة",
  {"shell": SH(), "light": [GOP], "fabric": UP(), "metal": MT()}, DIN + OFF, 1650, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-VSR-FUT-051", "dining_chair", "dining_chair_visor", "Visor back dining chair, black", "كرسي سفرة شق نور، أسود",
  "Dining chair: the visor chair in black gloss with black leather", "كرسي سفرة: نفس الكرسي أسود لامع بجلد أسود",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(LBK), "metal": MT(BLK)}, DIN, 1650, clr=C(0.3), seats=1, seat_h=0.46)
N("MJL-VSR-FUT-200", "majlis_seating", "majlis_seat_visor", "Visor slot majlis seating", "جلسة مجلس بشق نور",
  "Majlis seating: a low gloss platform with a glowing visor slot along its front, white upholstered seat and back cushions, seat 30 cm", "جلسة مجلس: منصة لامعة واطية بشق نور على طول وشها، بمخدات قعدة وضهر منجدة بيضا، القعدة 30 سم",
  {"shell": SH(), "light": [GOP], "fabric": UP()}, MAJ, 8400, clr=C(0.8), seats=3, seat_h=0.30)
N("MJL-VSR-FUT-320", "majlis_seating", "majlis_seat_visor", "Long visor majlis seating, black and grey", "جلسة مجلس شق نور طويلة، أسود ورمادي",
  "Majlis seating 320 cm: the visor platform in black gloss with grey boucle", "جلسة مجلس 320 سم: نفس المنصة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "light": [GOP], "fabric": UP(BCLG)}, MAJ, 12500, {"W": 3.20}, clr=C(0.8), seats=5, seat_h=0.30)
# ---------------------------------------------------------------- bedroom
N("BED-VSR-FUT-180", "bed", "bed_visor_headboard", "Visor slot headboard bed, king", "سرير بضهر شق نور، كينج",
  "Bed: a gloss base and headboard with a long glowing visor slot at reading height and an upholstered pad below it, on a recessed plinth", "سرير: قاعدة وضهر لامعين بشق نور طويل على ارتفاع القراية ومخدة منجدة تحته، على قاعدة داخلة",
  {"shell": SH(), "light": [GOP], "fabric": [WHT, BCLG, FOG], "base": [BLK, CHRM], **BDF}, BED, 14900, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-VSR-FUT-160", "bed", "bed_visor_headboard", "Visor slot bed, queen, black", "سرير شق نور كوين، أسود",
  "Bed 160: the visor bed in black gloss with a grey pad", "سرير 160: نفس السرير أسود لامع بمخدة رمادي",
  {"shell": SH(GBK), "light": [GOP], "fabric": [BCLG, WHT], "base": [BLK, CHRM], **BDF}, BED, 13400, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NST-VSR-FUT-046", "nightstand", "nightstand_visor", "Visor slot bedside table", "كومودينو بشق نور",
  "Bedside table: a soft-cornered gloss block cut by a glowing visor slot under the top, a push-open drawer below", "كومودينو: بلوك لامع بأركان ناعمة مقطوع بشق نور تحت السطح، بدرج بالضغط تحته",
  {"shell": SH(), "light": [GOP], "door": SH()}, BED + KIDS, 1450, clr=C(0.2))
N("NST-VSR-FUT-040", "nightstand", "nightstand_visor", "Small visor bedside table, black", "كومودينو شق نور صغير، أسود",
  "Bedside table 40 cm: the visor nightstand in black gloss", "كومودينو 40 سم: نفس الكومودينو أسود لامع",
  {"shell": SH(GBK), "light": [GOP], "door": SH(GBK)}, BED, 1300, {"W": 0.40, "D": 0.36, "H": 0.46}, clr=C(0.2))
# ---------------------------------------------------------------- lighting
N("PND-GYR-FUT-060", "pendant", "pendant_gyro", "Gyroscope ring pendant with opal orb", "نجفة حلقات جيروسكوب بكورة أوبال",
  "Pendant: three polished rings nested like a gyroscope, each turned on a different axis, around a small opal glass orb, on one cable", "نجفة: 3 حلقات مصقولة متداخلة زي الجيروسكوب، كل واحدة لافة على محور مختلف، حوالين كورة زجاج أوبال صغيرة، بكابل واحد",
  {"glass": [GOP], "metal": MT()}, DIN + LIV + MAJ + ENT, 2900, clr=C(0.0))
N("PND-GYR-FUT-090", "pendant", "pendant_gyro", "Large gyroscope pendant, black", "نجفة جيروسكوب كبيرة، أسود",
  "Pendant 90 cm: the gyroscope pendant in black, for a majlis or double height", "نجفة 90 سم: نفس النجفة أسود، لمجلس أو سقف دبل",
  {"glass": [GOP], "metal": MT(BLK)}, MAJ + ENT + LIV, 3900, {"Dm": 0.90}, clr=C(0.0))
N("FLP-LEN-FUT-170", "floor_lamp", "floor_lamp_lean_bar", "Leaning LED bar floor lamp", "لمبة أرضية بار LED مسنود",
  "Floor lamp: a slim gloss LED bar leaning against the wall at ten degrees on a small weighted foot", "لمبة أرضية: بار LED لامع رفيع مسنود على الحيطة بميل 10 درجات على قاعدة صغيرة تقيلة",
  {"shell": SH(), "glass": [GOP]}, LIV + BED + OFF, 1700, clr=C(0.1))
N("FLP-LEN-FUT-140", "floor_lamp", "floor_lamp_lean_bar", "Short leaning LED bar lamp, black", "لمبة بار مسنود قصيرة، أسود",
  "Floor lamp 140 cm: the leaning bar in black gloss", "لمبة أرضية 140 سم: نفس البار أسود لامع",
  {"shell": SH(GBK), "glass": [GOP]}, BED + KIDS + LIV, 1450, {"H": 1.40}, clr=C(0.1))
N("TLP-VSR-FUT-036", "table_lamp", "table_lamp_visor", "Visor slot capsule table lamp", "أباجورة كبسولة بشق نور",
  "Table lamp: a gloss capsule cut by a glowing visor slot that wraps its front, the light washing out of the slot", "أباجورة: كبسولة لامعة مقطوعة بشق نور لافف على وشها، والنور طالع من الشق",
  {"shell": SH(), "light": [GOP]}, BED + LIV + OFF, 720, clr=C(0.1))
N("TLP-VSR-FUT-028", "table_lamp", "table_lamp_visor", "Small visor capsule lamp, black", "أباجورة كبسولة شق نور صغيرة، أسود",
  "Table lamp 28 cm: the visor capsule in black gloss", "أباجورة 28 سم: نفس الكبسولة أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, BED + KIDS, 620, {"H": 0.28}, clr=C(0.1))
N("WSC-VSR-FUT-040", "wall_light", "wall_light_visor", "Visor slot wall light", "أبليك بشق نور",
  "Wall light: a soft gloss wall block cut by a glowing visor slot", "أبليك: بلوك حيطة لامع ناعم مقطوع بشق نور",
  {"shell": SH(), "light": [GOP]}, BED + ENT + LIV + BTH, 690, clr=C(0.1))
N("WSC-VSR-FUT-080", "wall_light", "wall_light_visor", "Long visor wall light, black", "أبليك شق نور طويل، أسود",
  "Wall light 80 cm: the visor wall light in black gloss, for over a mirror or bed", "أبليك 80 سم: نفس الأبليك أسود لامع، فوق مراية أو سرير",
  {"shell": SH(GBK), "light": [GOP]}, BTH + BED + LIV, 920, {"W": 0.80}, clr=C(0.1))
# ---------------------------------------------------------------- decor / rugs
N("SCU-GYR-FUT-036", "sculpture", "sculpture_gyro", "Gyroscope ring sculpture", "تمثال حلقات جيروسكوب",
  "Sculpture: three polished rings nested like a gyroscope on a gloss disc base", "تمثال: 3 حلقات مصقولة متداخلة زي الجيروسكوب على قاعدة قرص لامعة",
  {"metal": MT(), "shell": SH()}, LIV + OFF + ENT, 920, clr=C(0.0))
N("SCU-GYR-FUT-050", "sculpture", "sculpture_gyro", "Large gyroscope sculpture, black", "تمثال جيروسكوب كبير، أسود",
  "Sculpture 50 cm: the gyroscope sculpture in black", "تمثال 50 سم: نفس التمثال أسود",
  {"metal": MT(BLK), "shell": SH(GBK)}, LIV + MAJ + ENT, 1250, {"Dm": 0.50}, clr=C(0.0))
N("MIR-LEN-FUT-180", "mirror", "mirror_lean_visor", "Leaning floor mirror with visor light", "مراية أرضية مسنودة بشق نور",
  "Floor mirror: a tall gloss-framed mirror leaning against the wall, with a glowing visor slot across the frame top; fix the top to the wall", "مراية أرضية: مراية عالية ببرواز لامع مسنودة على الحيطة، بشق نور في عرض البرواز من فوق؛ تتثبت من فوق في الحيطة",
  {"glass": [MIR], "shell": SH(), "light": [GOP]}, BED + ENT + LIV, 2600, clr=C(0.2))
N("MIR-LEN-FUT-160", "mirror", "mirror_lean_visor", "Leaning floor mirror, black frame", "مراية أرضية مسنودة، برواز أسود",
  "Floor mirror 160 cm: the leaning mirror with a black frame", "مراية أرضية 160 سم: نفس المراية ببرواز أسود",
  {"glass": [MIR], "shell": SH(GBK), "light": [GOP]}, BED + KIDS + ENT, 2200, {"W": 0.60, "H": 1.60}, clr=C(0.2))
N("RUG-VSR-FUT-200", "rug", "rug_visor_bands", "Slim band rug", "سجادة شرايط رفيعة",
  "Rug 200 x 140 cm: a rounded field with three long slim bands in a second tone", "سجادة 200 × 140 سم: أرضية مدورة الأركان بـ3 شرايط طويلة رفيعة بلون تاني",
  KR1(WHT, CHF), LIV + OFF + BED, 2000, clr=C(0.0))
N("RUG-VSR-FUT-280", "rug", "rug_visor_bands", "Large slim band rug, charcoal", "سجادة شرايط كبيرة، فحمي",
  "Rug 280 x 200 cm: the band rug on a charcoal field", "سجادة 280 × 200 سم: نفس السجادة على أرضية فحمي",
  KR1(CHF, WHT), LIV + MAJ, 3500, {"W": 2.80, "D": 2.00}, clr=C(0.0))
N("CTB-VSR-FUT-130", "coffee_table", "coffee_visor_block", "Long visor block coffee table", "ترابيزة قهوة بشق نور طويلة",
  "Coffee table 130 cm: the visor block, longer, for a majlis", "ترابيزة قهوة 130 سم: نفس البلوك أطول، للمجلس",
  {"shell": SH(), "light": [GOP]}, MAJ + LIV, 4500, {"W": 1.30, "D": 0.70}, clr=C(0.6))

N("SOF-VSR-FUT-180", "sofa", "sofa_visor_back", "Compact visor slot loveseat", "كنبة شق نور صغيرة",
  "Sofa 180 cm, two seats: the visor sofa in white gloss and white leather", "كنبة 180 سم لاتنين: نفس الكنبة أبيض لامع بجلد أبيض",
  {"shell": SH(), "light": [GOP], "fabric": UP(), "base": [BLK, CHRM]}, LIV + BED + OFF, 9800, {"W": 1.80}, clr=C(0.9), seats=2, seat_h=0.42)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "64-futuristic-p", "items": items}, open(os.path.join(HERE, "batch_64_futuristic_p.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
