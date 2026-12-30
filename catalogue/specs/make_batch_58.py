"""make_batch_58.py -> batch_58_futuristic_j.json: 40 futuristic pieces (living, dining, bedroom,
office, bathroom, lighting, decor): streamline aero forms and stepped pixel blocks. 23 new builders in
tools/procedural/fut_b58.py and 17 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b58"):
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
SEC.update({"wall_shelf": "furniture", "stool": "furniture", "dresser": "furniture"})
MAJ = ["majlis"]
KR = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG], "accent2": [CHF, b, WHT]}
KR1 = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG]}
# ---------------------------------------------------------------- living
N("SOF-AER-FUT-240", "sofa", "sofa_aero_wing", "Aero wing arm sofa", "كنبة بمساند جناح انسيابية",
  "Sofa: a streamlined gloss body whose arms sweep back as tapering wings beside a deep white leather seat and back, on a recessed plinth",
  "كنبة: جسم لامع انسيابي مساندها بتميل لورا زي أجنحة رفيعة جنب قعدة وضهر جلد أبيض عميقين، على قاعدة داخلة",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM]}, LIV + OFF, 11900, clr=C(0.9), seats=3, seat_h=0.41)
N("SOF-AER-FUT-300", "sofa", "sofa_aero_wing", "Long aero wing sofa, black and grey", "كنبة جناح انسيابية طويلة، أسود ورمادي",
  "Sofa 300 cm: the aero wing sofa in black gloss with grey boucle", "كنبة 300 سم: نفس الكنبة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM]}, LIV + MAJ, 14600, {"W": 3.00}, clr=C(0.9), seats=4, seat_h=0.41)
N("ARM-PXL-FUT-080", "armchair", "chair_pixel_block", "Pixel step block armchair", "فوتيه بلوك بدرجات بكسل",
  "Lounge chair: a block armchair whose arm and back edges are stepped in square pixel notches, gloss-white sides, white leather seat and back",
  "فوتيه: فوتيه بلوك حروف مساندة وضهره متدرجة درجات مربعة زي البكسل، جوانب بيضا لامعة، قعدة وضهر جلد أبيض",
  {"shell": SH(), "fabric": UP()}, LIV + OFF + KIDS, 4900, clr=C(0.7), seats=1, seat_h=0.40)
N("ARM-PXL-FUT-090", "armchair", "chair_pixel_block", "Wide pixel step armchair, black", "فوتيه بكسل عريض، أسود",
  "Lounge chair 90 cm: the pixel block chair in black gloss with grey boucle", "فوتيه 90 سم: نفس الفوتيه أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG)}, LIV + OFF, 5400, {"W": 0.90}, clr=C(0.7), seats=1, seat_h=0.40)
N("CTB-PXS-FUT-110", "coffee_table", "coffee_pixel_stack", "Pixel corner coffee table", "ترابيزة قهوة بأركان بكسل",
  "Coffee table: a gloss slab top with stepped pixel corners on a smaller stepped block base", "ترابيزة قهوة: سطح لامع بأركان متدرجة زي البكسل على قاعدة بلوك أصغر متدرجة",
  {"shell": SH(), "base": SH(GBK)}, LIV + OFF, 3200, clr=C(0.6))
N("CTB-PXS-FUT-080", "coffee_table", "coffee_pixel_stack", "Small pixel corner coffee table, black", "ترابيزة قهوة بكسل صغيرة، أسود",
  "Coffee table 80 cm: the pixel corner table in black on white", "ترابيزة قهوة 80 سم: نفس الترابيزة أسود على أبيض",
  {"shell": SH(GBK), "base": SH()}, LIV + BED + KIDS, 2600, {"W": 0.80, "D": 0.80}, clr=C(0.6))
N("STB-AED-FUT-050", "side_table", "side_aero_drop", "Teardrop aero side table", "ترابيزة جنب قطرة انسيابية",
  "Side table: a teardrop-plan gloss top on a teardrop column that leans back toward the tail", "ترابيزة جنب: سطح لامع على شكل قطرة على عمود قطرة بيميل ناحية الديل",
  {"shell": SH(), "base": SH(GBK)}, LIV + BED, 1300, clr=C(0.2))
N("STB-AED-FUT-060", "side_table", "side_aero_drop", "Long teardrop side table, black", "ترابيزة جنب قطرة طويلة، أسود",
  "Side table 60 cm: the teardrop table in black gloss on white", "ترابيزة جنب 60 سم: نفس الترابيزة أسود لامع على أبيض",
  {"shell": SH(GBK), "base": SH()}, LIV + OFF, 1450, {"W": 0.60, "D": 0.36}, clr=C(0.2))
N("SHF-PXW-FUT-120", "wall_shelf", "shelving_pixel_wall", "Pixel skyline wall shelving", "رفوف حيطة بكسل",
  "Wall shelving: an open gloss frame of square pixel cells whose top line steps up and down, with shelves on the step lines; fix to the wall", "رفوف حيطة: فريم لامع مفتوح من خانات مربعة زي البكسل خطه اللي فوق بيطلع وينزل، برفوف على خطوط الدرجات؛ يتثبت في الحيطة",
  {"shell": SH()}, LIV + OFF + KIDS, 3400, clr=C(0.5))
N("SHF-PXW-FUT-160", "wall_shelf", "shelving_pixel_wall", "Wide pixel skyline shelving, black", "رفوف بكسل عريضة، أسود",
  "Wall shelving 160 cm: the pixel shelving in black gloss", "رفوف حيطة 160 سم: نفس الرفوف أسود لامع",
  {"shell": SH(GBK)}, LIV + OFF, 4400, {"W": 1.60}, clr=C(0.5))
N("TVU-AER-FUT-200", "tv_unit", "tv_unit_aero", "Streamlined media unit with LED plinth", "وحدة تلفزيون انسيابية بقاعدة LED",
  "Media unit: a long streamlined gloss body rounded at both ends, with grooved drawer fronts and a recessed LED-lit plinth", "وحدة تلفزيون: جسم لامع انسيابي طويل مدور من الطرفين، بأدراج محززة وقاعدة داخلة منورة LED",
  {"shell": SH(), "base": [BLK, CHRM], "light": [GOP]}, LIV + BED, 5600, clr=C(0.6))
N("TVU-AER-FUT-240", "tv_unit", "tv_unit_aero", "Long streamlined media unit, black", "وحدة تلفزيون انسيابية طويلة، أسود",
  "Media unit 240 cm: the streamlined unit in black gloss", "وحدة تلفزيون 240 سم: نفس الوحدة أسود لامع",
  {"shell": SH(GBK), "base": [BLK, CHRM], "light": [GOP]}, LIV + MAJ, 6500, {"W": 2.40}, clr=C(0.6))
N("POF-PXC-FUT-050", "pouf", "ottoman_pixel_cube", "Pixel step cube ottoman", "بوف مكعب بدرجة بكسل",
  "Ottoman: an upholstered cube with a stepped pixel top edge on a recessed gloss base", "بوف: مكعب منجد بحرف فوق متدرج زي البكسل على قاعدة لامعة داخلة",
  {"fabric": UP(), "base": [BLK, CHRM]}, LIV + BED + KIDS, 1200, clr=C(0.2))
N("POF-PXC-FUT-040", "pouf", "ottoman_pixel_cube", "Small pixel cube ottoman, grey", "بوف مكعب بكسل صغير، رمادي",
  "Ottoman 40 cm: the pixel cube in grey boucle", "بوف 40 سم: نفس المكعب بوكليه رمادي",
  {"fabric": UP(BCLG), "base": [BLK, CHRM]}, KIDS + LIV, 980, {"W": 0.40, "H": 0.38}, clr=C(0.2))
# ---------------------------------------------------------------- dining
N("DTB-AEB-FUT-200", "dining_table", "dining_aero_blade", "Aero blade leg dining table", "ترابيزة سفرة رجول شفرة انسيابية",
  "Dining table: a soft-edged gloss top on two streamlined blade legs that taper like a wing toward the floor", "ترابيزة سفرة: سطح لامع بحروف ناعمة على رجلين شفرة انسيابية بيضيقوا زي الجناح ناحية الأرض",
  {"top": SH(), "base": SH()}, DIN, 9400, clr=C(0.9), seats=6)
N("DTB-AEB-FUT-240", "dining_table", "dining_aero_blade", "Long aero blade dining table, black", "ترابيزة سفرة شفرة انسيابية طويلة، أسود",
  "Dining table 240 cm: the aero blade table in black gloss", "ترابيزة سفرة 240 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK)}, DIN, 11400, {"W": 2.40, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-AER-FUT-048", "dining_chair", "dining_chair_aero", "Aero fin dining chair", "كرسي سفرة بزعانف انسيابية",
  "Dining chair: a streamlined gloss seat and back with side fins that sweep back, a white leather pad, on a polished sled", "كرسي سفرة: قعدة وضهر لامعين انسيابيين بزعانف جانبية بتميل لورا، بمخدة جلد أبيض، على زحافة مصقولة",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, DIN + OFF, 1550, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-AER-FUT-049", "dining_chair", "dining_chair_aero", "Aero fin dining chair, black", "كرسي سفرة زعانف انسيابية، أسود",
  "Dining chair: the aero fin chair in black gloss with grey boucle", "كرسي سفرة: نفس الكرسي أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [BLK, CHRM]}, DIN, 1550, clr=C(0.3), seats=1, seat_h=0.46)
N("STL-PXL-FUT-075", "stool", "bar_stool_pixel", "Pixel step counter stool", "كرسي بار بدرجات بكسل",
  "Counter stool: a stepped pixel-edged gloss seat block with a low back step and a white pad, on a polished column, foot ring and disc foot; seat 75 cm",
  "كرسي بار: بلوك قعدة لامع بحروف متدرجة زي البكسل بضهر واطي ومخدة بيضا، على عمود مصقول وحلقة رجل وقاعدة قرص؛ القعدة 75 سم",
  {"shell": SH(), "metal": [CHRM, BLK], "fabric": UP()}, DIN + OFF, 1450, clr=C(0.3), seats=1, seat_h=0.75)
N("STL-PXL-FUT-065", "stool", "bar_stool_pixel", "Low pixel step counter stool, black", "كرسي بار بكسل واطي، أسود",
  "Counter stool 65 cm: the pixel stool in black gloss", "كرسي بار 65 سم: نفس الكرسي أسود لامع",
  {"shell": SH(GBK), "metal": [BLK, CHRM], "fabric": UP(BCLG)}, DIN + OFF, 1400, {"H": 0.65}, clr=C(0.3), seats=1, seat_h=0.65)
# ---------------------------------------------------------------- bedroom
N("BED-AEW-FUT-180", "bed", "bed_aero_wings", "Aero wing headboard bed, king", "سرير بضهر أجنحة انسيابي، كينج",
  "Bed: a streamlined gloss surround with a headboard that sweeps out on both sides as tapering wings ending in floating bedside shelves, LED glow underneath",
  "سرير: سور لامع انسيابي بضهر بيطلع على الجنبين زي أجنحة بتضيق وآخرها رفوف طايرة جنب السرير، بإضاءة LED تحت",
  {"shell": SH(), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 15900, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-AEW-FUT-160", "bed", "bed_aero_wings", "Aero wing bed, queen, black", "سرير أجنحة انسيابي كوين، أسود",
  "Bed 160: the aero wing bed in black gloss", "سرير 160: نفس السرير أسود لامع",
  {"shell": SH(GBK), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 14400, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("DRS-PXF-FUT-120", "dresser", "dresser_pixel_front", "Pixel offset drawer dresser", "شيفونيرة أدراج بكسل متزحزحة",
  "Dresser: a gloss chest whose drawer fronts are offset in stepped pixel blocks of different widths, push-open, on a recessed plinth", "شيفونيرة: دولاب لامع وشوش أدراجه متزحزحة بلوكات بكسل بعروض مختلفة، بالضغط، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "base": [BLK, CHRM]}, BED + LIV, 5200, clr=C(0.6))
N("DRS-PXF-FUT-160", "dresser", "dresser_pixel_front", "Wide pixel drawer dresser, black and white", "شيفونيرة بكسل عريضة، أسود وأبيض",
  "Dresser 160 cm: the pixel drawer chest with black carcass and white fronts", "شيفونيرة 160 سم: نفس الدولاب بجسم أسود ووشوش بيضا",
  {"shell": SH(GBK), "door": SH(), "base": [BLK, CHRM]}, BED, 6400, {"W": 1.60}, clr=C(0.6))
# ---------------------------------------------------------------- lighting
N("PND-AEP-FUT-080", "pendant", "pendant_aero_pod", "Streamline pod linear pendant", "نجفة طولية جراب انسيابي",
  "Pendant: a long streamlined gloss pod with an opal LED strip along its underside, hung level on two cables, for a dining table", "نجفة: جراب لامع انسيابي طويل بشريط LED أوبال تحته، متعلق مستوي بكابلين، لترابيزة سفرة",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, DIN + OFF, 2900, clr=C(0.0))
N("PND-AEP-FUT-120", "pendant", "pendant_aero_pod", "Long streamline pod pendant, black", "نجفة جراب انسيابي طويلة، أسود",
  "Pendant 120 cm: the streamline pod in black gloss", "نجفة 120 سم: نفس الجراب أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, DIN + MAJ, 3600, {"L": 1.20}, clr=C(0.0))
N("PND-PXC-FUT-030", "pendant", "pendant_pixel_cube", "Pixel corner opal cube pendant", "نجفة مكعب أوبال بأركان بكسل",
  "Pendant: an opal glass cube with stepped pixel corners, on one cable", "نجفة: مكعب زجاج أوبال بأركان متدرجة زي البكسل، بكابل واحد",
  {"glass": [GOP], "metal": [CHRM, BLK]}, BED + KIDS + ENT, 1200, clr=C(0.0))
N("FLP-AEB-FUT-160", "floor_lamp", "floor_lamp_aero_blade", "Aero blade LED floor lamp", "لمبة أرضية شفرة انسيابية LED",
  "Floor lamp: a tall streamlined gloss blade, teardrop in section, with an opal LED strip down its trailing edge, on a teardrop base", "لمبة أرضية: شفرة لامعة انسيابية عالية مقطعها قطرة بشريط LED أوبال على حرفها الورّاني، على قاعدة قطرة",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + OFF, 2100, clr=C(0.1))
N("FLP-AEB-FUT-180", "floor_lamp", "floor_lamp_aero_blade", "Tall aero blade floor lamp, black", "لمبة أرضية شفرة عالية، أسود",
  "Floor lamp 180 cm: the aero blade in black gloss", "لمبة أرضية 180 سم: نفس الشفرة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, LIV + ENT, 2300, {"H": 1.80}, clr=C(0.1))
N("TLP-PXT-FUT-044", "table_lamp", "table_lamp_pixel_tower", "Pixel tower opal table lamp", "أباجورة برج بكسل أوبال",
  "Table lamp: a tower of stacked opal glass blocks stepping in and out like pixels, on a polished square base", "أباجورة: برج من بلوكات زجاج أوبال فوق بعض بتدخل وتطلع زي البكسل، على قاعدة مربعة مصقولة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, BED + LIV + KIDS, 790, clr=C(0.1))
N("WSC-AER-FUT-036", "wall_light", "wall_light_aero", "Streamline pod wall light, up and down", "أبليك جراب انسيابي فوق وتحت",
  "Wall light: a horizontal streamlined gloss pod with up and down opal LED faces", "أبليك: جراب لامع انسيابي أفقي بوشوش LED أوبال فوق وتحت",
  {"shell": SH(), "glass": [GOP]}, BTH + BED + ENT + LIV, 820, clr=C(0.1))
N("WSC-AER-FUT-060", "wall_light", "wall_light_aero", "Long streamline pod wall light, black", "أبليك جراب انسيابي طويل، أسود",
  "Wall light 60 cm: the streamline pod in black gloss", "أبليك 60 سم: نفس الجراب أسود لامع",
  {"shell": SH(GBK), "glass": [GOP]}, BTH + LIV + DIN, 990, {"W": 0.60}, clr=C(0.1))
# ---------------------------------------------------------------- bath / decor / rugs
N("TUB-AER-FUT-175", "bath", "bathtub_aero", "Streamline freestanding bathtub", "بانيو مستقل انسيابي",
  "Freestanding bathtub: a streamlined gloss shell, round at the backrest end and tapering at the tap end, on a recessed plinth", "بانيو مستقل: قشرة لامعة انسيابية مدورة عند ناحية الضهر وبتضيق ناحية الحنفية، على قاعدة داخلة",
  {"ceramic": [CER, GBK, SLDW], "base": [BLK, CHRM]}, BTH, 12900, clr=C(0.8))
N("TUB-AER-FUT-165", "bath", "bathtub_aero", "Compact streamline bathtub, black", "بانيو انسيابي صغير، أسود",
  "Freestanding bathtub 165 cm: the streamline tub in black gloss", "بانيو مستقل 165 سم: نفس البانيو أسود لامع",
  {"ceramic": [GBK, CER], "base": [BLK, CHRM]}, BTH, 11800, {"W": 1.65, "D": 0.76}, clr=C(0.8))
N("VAS-PXL-FUT-034", "vase", "vase_pixel", "Pixel step vase", "فازة درجات بكسل",
  "Vase: a tall gloss ceramic vessel stepped in and out in square pixel tiers", "فازة: آنية سيراميك لامعة عالية متدرجة دخول وخروج زي البكسل",
  {"ceramic": [CER, GBK]}, LIV + ENT + OFF, 520, clr=C(0.1))
N("SCU-AEW-FUT-060", "sculpture", "sculpture_aero_wing", "Aero wing sculpture on pin", "تمثال جناح انسيابي على سن",
  "Sculpture: a streamlined gloss wing form rising from a slim polished pin on a gloss base", "تمثال: شكل جناح لامع انسيابي طالع من سن رفيع مصقول على قاعدة لامعة",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + OFF + ENT, 890, clr=C(0.0))
N("RUG-PXF-FUT-200", "rug", "rug_pixel_field", "Pixel fade rug", "سجادة بكسل متدرجة",
  "Rug 200 x 140 cm: a field with stepped pixel corners and a scatter of square pixels fading across it in a second tone", "سجادة 200 × 140 سم: أرضية بأركان بكسل ومربعات بكسل متناثرة بتتدرج على عرضها بلون تاني",
  KR1(WHT, CHF), LIV + KIDS + OFF, 2100, clr=C(0.0))
N("RUG-PXF-FUT-280", "rug", "rug_pixel_field", "Large pixel fade rug, charcoal", "سجادة بكسل كبيرة، فحمي",
  "Rug 280 x 200 cm: the pixel fade rug on a charcoal field with white pixels", "سجادة 280 × 200 سم: نفس السجادة على أرضية فحمي ومربعات بيضا",
  KR1(CHF, WHT), LIV + OFF, 3600, {"W": 2.80, "D": 2.00, "step": 0.12}, clr=C(0.0))
N("RUG-AES-FUT-240", "rug", "rug_aero_stream", "Streamline bands rug", "سجادة شرايط انسيابية",
  "Rug 240 x 160 cm: a rounded field crossed by three streamline bands tapering from one end to the other in second tones", "سجادة 240 × 160 سم: أرضية مدورة الأركان عليها 3 شرايط انسيابية بتضيق من طرف للتاني بألوان تانية",
  KR(WHT, CHF), LIV + BED, 2400, clr=C(0.0))

N("VAS-PXL-FUT-048", "vase", "vase_pixel", "Tall pixel step vase, black", "فازة بكسل عالية، أسود",
  "Vase 48 cm: the pixel step vase in black gloss ceramic", "فازة 48 سم: نفس الفازة سيراميك أسود لامع",
  {"ceramic": [GBK, CER]}, LIV + ENT + MAJ, 690, {"W": 0.20, "H": 0.48}, clr=C(0.1))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "58-futuristic-j", "items": items}, open(os.path.join(HERE, "batch_58_futuristic_j.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
