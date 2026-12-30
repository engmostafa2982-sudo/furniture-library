"""make_batch_60.py -> batch_60_futuristic_l.json: 40 futuristic pieces (living, dining, bedroom,
bathroom, lighting, decor): hexagon cells, rib cages, bias cuts and glass blocks. 20 new builders in
tools/procedural/fut_b60.py and 20 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b60"):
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
SEC.update({"wall_unit": "furniture", "wall_shelf": "furniture"})
MAJ = ["majlis"]
KR1 = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG]}
# ---------------------------------------------------------------- living
N("SOF-RBC-FUT-230", "sofa", "sofa_rib_cage", "Rib cage sofa, chrome and white", "كنبة قفص ضلوع، كروم وأبيض",
  "Sofa: a white leather seat block and back cushion held in an open cage of slim polished vertical ribs wrapping the back and arms on a gloss base rail",
  "كنبة: بلوك قعدة جلد أبيض ومخدة ضهر جوه قفص مفتوح من ضلوع رأسية رفيعة مصقولة لافة على الضهر والمساند فوق قاعدة لامعة",
  {"fabric": UP(), "metal": [CHRM, BLK], "shell": SH()}, LIV + OFF, 11600, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-RBC-FUT-290", "sofa", "sofa_rib_cage", "Long rib cage sofa, black and grey", "كنبة قفص ضلوع طويلة، أسود ورمادي",
  "Sofa 290 cm: the rib cage sofa with black ribs and grey boucle", "كنبة 290 سم: نفس الكنبة بضلوع سودا وبوكليه رمادي",
  {"fabric": UP(BCLG), "metal": [BLK, CHRM], "shell": SH(GBK)}, LIV + MAJ, 13900, {"W": 2.90, "n": 32}, clr=C(0.9), seats=4, seat_h=0.42)
N("ARM-HEX-FUT-080", "armchair", "chair_hex_cell", "Hexagon tub lounge chair", "فوتيه حوض سداسي",
  "Lounge chair: a gloss hexagonal-plan tub with a white leather seat and a hexagon back cushion, on a recessed hexagonal plinth",
  "فوتيه: حوض لامع بشكل سداسي بقعدة جلد أبيض ومخدة ضهر سداسية، على قاعدة سداسية داخلة",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM]}, LIV + BED + OFF, 5400, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-HEX-FUT-088", "armchair", "chair_hex_cell", "Wide hexagon tub chair, black", "فوتيه حوض سداسي عريض، أسود",
  "Lounge chair 88 cm: the hexagon tub in black gloss with grey boucle", "فوتيه 88 سم: نفس الحوض السداسي أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM]}, LIV + MAJ, 5900, {"W": 0.88, "D": 0.84}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-HXC-FUT-110", "coffee_table", "coffee_hex_cluster", "Hexagon cluster coffee table, three heights", "ترابيزة قهوة عنقود سداسي، 3 ارتفاعات",
  "Coffee table: three gloss hexagonal tables of slightly different heights nested edge to edge as one cluster", "ترابيزة قهوة: 3 ترابيزات سداسية لامعة بارتفاعات مختلفة شوية متلزقة حرف في حرف كعنقود واحد",
  {"shell": SH()}, LIV + MAJ, 3900, clr=C(0.6))
N("CTB-HXC-FUT-090", "coffee_table", "coffee_hex_cluster", "Small hexagon cluster coffee table, black", "ترابيزة قهوة سداسية صغيرة، أسود",
  "Coffee table: the hexagon cluster with smaller cells in black gloss", "ترابيزة قهوة: نفس العنقود بخلايا أصغر أسود لامع",
  {"shell": SH(GBK)}, LIV + BED, 3200, {"R": 0.26}, clr=C(0.6))
N("STB-BIA-FUT-042", "side_table", "side_bias_cylinder", "Bias slot cylinder side table", "ترابيزة جنب أسطوانة بشق مايل",
  "Side table: a gloss cylinder with a slanted bias-cut slot through its front forming a tilted magazine recess under a level top", "ترابيزة جنب: أسطوانة لامعة بشق مايل في وشها بيعمل مكان مايل للمجلات تحت سطح مستوي",
  {"shell": SH()}, LIV + BED + OFF, 1300, clr=C(0.2))
N("STB-BIA-FUT-036", "side_table", "side_bias_cylinder", "Small bias slot side table, black", "ترابيزة جنب شق مايل صغيرة، أسود",
  "Side table 36 cm: the bias slot cylinder in black gloss", "ترابيزة جنب 36 سم: نفس الأسطوانة أسود لامع",
  {"shell": SH(GBK)}, LIV + BED, 1150, {"Dm": 0.36, "H": 0.52}, clr=C(0.2))
N("CNS-GLB-FUT-120", "console", "console_glass_block", "Clear glass block console", "كونسول بلوكات زجاج شفاف",
  "Console: a thick clear glass slab top on two stacked clear glass block legs with polished foot caps", "كونسول: سطح زجاج شفاف تخين على رجلين من بلوكات زجاج شفاف فوق بعض بقواعد مصقولة",
  {"glass": [CLR], "metal": [CHRM, BLK]}, ENT + LIV, 5200, clr=C(0.4))
N("CNS-GLB-FUT-150", "console", "console_glass_block", "Long glass block console, black caps", "كونسول بلوكات زجاج طويل، قواعد سودا",
  "Console 150 cm: the glass block console with black foot caps", "كونسول 150 سم: نفس الكونسول بقواعد سودا",
  {"glass": [CLR], "metal": [BLK, CHRM]}, ENT + LIV + DIN, 6300, {"W": 1.50}, clr=C(0.4))
N("WMU-HEX-FUT-240", "wall_unit", "media_hex_wall", "Honeycomb hexagon wall unit", "وحدة حيطة خلايا نحل سداسية",
  "Wall media and storage unit 240 x 105 cm: a field of gloss hexagonal cells, open lit niches and closed push-open fronts; fix to the wall",
  "وحدة حيطة للتلفزيون والتخزين 240 × 105 سم: خلايا سداسية لامعة، نيشات مفتوحة منورة ووشوش مقفولة بالضغط؛ تتثبت في الحيطة",
  {"shell": SH(), "door": SH(GBK), "light": [GOP]}, LIV + OFF + MAJ, 9800, clr=C(0.8))
N("WMU-HEX-FUT-180", "wall_unit", "media_hex_wall", "Compact honeycomb wall unit, black", "وحدة حيطة خلايا نحل صغيرة، أسود",
  "Wall unit 180 cm: the honeycomb unit in black gloss with white fronts", "وحدة حيطة 180 سم: نفس الوحدة أسود لامع بوشوش بيضا",
  {"shell": SH(GBK), "door": SH(), "light": [GOP]}, LIV + OFF + KIDS, 7600, {"W": 1.80, "H": 0.95}, clr=C(0.8))
# ---------------------------------------------------------------- dining
N("DTB-HEX-FUT-150", "dining_table", "dining_hex_top", "Hexagon dining table for six", "ترابيزة سفرة سداسية لـ6",
  "Dining table: a gloss hexagonal top with soft corners on a hexagonal gloss column and plate, seats six", "ترابيزة سفرة: سطح سداسي لامع بأركان ناعمة على عمود وقاعدة سداسية لامعة، لـ6 أفراد",
  {"top": SH(), "base": SH()}, DIN + MAJ, 8600, clr=C(0.9), seats=6)
N("DTB-HEX-FUT-130", "dining_table", "dining_hex_top", "Hexagon dining table 130, black", "ترابيزة سفرة سداسية 130، أسود",
  "Dining table: the hexagon table at 130 cm across in black gloss", "ترابيزة سفرة: نفس الترابيزة السداسية بعرض 130 سم أسود لامع",
  {"top": SH(GBK), "base": SH(GBK)}, DIN, 7400, {"R": 0.66}, clr=C(0.9), seats=6)
N("DCH-RBB-FUT-048", "dining_chair", "dining_chair_rib_back", "Rib cage back dining chair", "كرسي سفرة بضهر ضلوع",
  "Dining chair: a white leather seat on a gloss seat frame with a curved cage back of slim polished vertical ribs, on four slim legs", "كرسي سفرة: قعدة جلد أبيض على فريم قعدة لامع بضهر قفص منحني من ضلوع رأسية رفيعة مصقولة، على 4 رجول رفيعة",
  {"fabric": UP(), "metal": [CHRM, BLK], "shell": SH()}, DIN + OFF, 1450, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-RBB-FUT-049", "dining_chair", "dining_chair_rib_back", "Rib cage back dining chair, black", "كرسي سفرة ضهر ضلوع، أسود",
  "Dining chair: the rib back chair in black with grey boucle", "كرسي سفرة: نفس الكرسي أسود ببوكليه رمادي",
  {"fabric": UP(BCLG), "metal": [BLK, CHRM], "shell": SH(GBK)}, DIN, 1450, clr=C(0.3), seats=1, seat_h=0.46)
# ---------------------------------------------------------------- bedroom
N("BED-HXH-FUT-180", "bed", "bed_hex_headboard", "Honeycomb headboard bed, king", "سرير بضهر خلايا نحل، كينج",
  "Bed: a white leather base with a headboard of gloss hexagonal cells, some filled with puffed upholstered hexagon pads, LED glowing behind",
  "سرير: قاعدة جلد أبيض بضهر من خلايا سداسية لامعة، بعضها مليان بمخدات سداسية منجدة، بإضاءة LED ورا",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 16200, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-HXH-FUT-160", "bed", "bed_hex_headboard", "Honeycomb headboard bed, queen, black", "سرير خلايا نحل كوين، أسود",
  "Bed 160: the honeycomb bed in black gloss with grey boucle pads", "سرير 160: نفس السرير أسود لامع بمخدات بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 14700, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("WRD-GRB-FUT-160", "wardrobe", "wardrobe_glass_rib", "Fluted glass door wardrobe with LED", "دولاب ضلف زجاج مضلع بإضاءة LED",
  "Wardrobe: a gloss carcass with fluted clear glass doors in slim polished frames and LED lines inside, on a recessed plinth", "دولاب: جسم لامع بضلف زجاج شفاف مضلع في فريمات رفيعة مصقولة وخطوط LED جوه، على قاعدة داخلة",
  {"shell": SH(), "glass": [CLR], "metal": [CHRM, BLK], "light": [GOP], "base": [BLK, CHRM]}, BED + ENT, 15800, clr=C(0.9))
N("WRD-GRB-FUT-200", "wardrobe", "wardrobe_glass_rib", "Wide fluted glass wardrobe, black", "دولاب زجاج مضلع عريض، أسود",
  "Wardrobe 200 cm: the fluted glass wardrobe with a black carcass and black frames", "دولاب 200 سم: نفس الدولاب بجسم أسود وفريمات سودا",
  {"shell": SH(GBK), "glass": [CLR], "metal": [BLK, CHRM], "light": [GOP], "base": [BLK, CHRM]}, BED, 18900, {"W": 2.00}, clr=C(0.9))
N("NST-HEX-FUT-050", "nightstand", "nightstand_hex", "Hexagon prism bedside table", "كومودينو منشور سداسي",
  "Bedside table: a gloss hexagonal prism with one push-open drawer and an open niche below", "كومودينو: منشور سداسي لامع بدرج واحد بالضغط ونيش مفتوح تحت",
  {"shell": SH(), "door": SH(GBK)}, BED + KIDS, 1500, clr=C(0.2))
N("NST-HEX-FUT-044", "nightstand", "nightstand_hex", "Small hexagon bedside table, black", "كومودينو سداسي صغير، أسود",
  "Bedside table: the hexagon nightstand, smaller, in black gloss with a white drawer", "كومودينو: نفس الكومودينو السداسي أصغر أسود لامع بدرج أبيض",
  {"shell": SH(GBK), "door": SH()}, BED, 1350, {"R": 0.22, "H": 0.48}, clr=C(0.2))
# ---------------------------------------------------------------- lighting
N("PND-HXC-FUT-070", "pendant", "pendant_hex_cluster", "Honeycomb opal tile pendant", "نجفة بلاطات أوبال خلايا نحل",
  "Pendant: seven opal glass hexagonal tiles in a honeycomb, each edged in a fine polished rim, hung flat on three cables", "نجفة: 7 بلاطات زجاج أوبال سداسية زي خلية النحل، كل واحدة بحافة رفيعة مصقولة، متعلقة مسطحة بـ3 كابلات",
  {"glass": [GOP], "metal": [CHRM, BLK]}, DIN + OFF + LIV + MAJ, 3400, clr=C(0.0))
N("PND-HXC-FUT-100", "pendant", "pendant_hex_cluster", "Large honeycomb pendant, black rims", "نجفة خلايا نحل كبيرة، حواف سودا",
  "Pendant 100 cm: the honeycomb pendant with larger tiles and black rims", "نجفة 100 سم: نفس النجفة ببلاطات أكبر وحواف سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, DIN + MAJ, 4600, {"r": 0.20}, clr=C(0.0))
N("FLP-GLB-FUT-140", "floor_lamp", "floor_lamp_glass_blocks", "Twisting glass block floor lamp", "لمبة أرضية بلوكات زجاج ملفوفة",
  "Floor lamp: a column of stacked opal glass blocks, each turned a few degrees on the one below, glowing, on a polished square base", "لمبة أرضية: عمود بلوكات زجاج أوبال فوق بعض، كل واحد لافف درجات بسيطة عن اللي تحته، منورة، على قاعدة مربعة مصقولة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + ENT, 2600, clr=C(0.1))
N("FLP-GLB-FUT-110", "floor_lamp", "floor_lamp_glass_blocks", "Short twisting glass block lamp, black base", "لمبة بلوكات زجاج قصيرة، قاعدة سودا",
  "Floor lamp 110 cm: the glass block column on a black base", "لمبة أرضية 110 سم: نفس العمود على قاعدة سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + LIV + KIDS, 2100, {"H": 1.10}, clr=C(0.1))
N("TLP-BIA-FUT-040", "table_lamp", "table_lamp_bias_cylinder", "Bias cut opal cylinder table lamp", "أباجورة أسطوانة أوبال مقطوعة مايل",
  "Table lamp: an opal glass cylinder cut on a bias with a polished cap on the slant", "أباجورة: أسطوانة زجاج أوبال مقطوعة بالمايل بغطا مصقول على الميل",
  {"glass": [GOP], "metal": [CHRM, BLK]}, BED + LIV + OFF, 780, clr=C(0.1))
N("TLP-BIA-FUT-030", "table_lamp", "table_lamp_bias_cylinder", "Small bias cut lamp, black cap", "أباجورة مقطوعة مايل صغيرة، غطا أسود",
  "Table lamp 30 cm: the bias cut cylinder with a black cap", "أباجورة 30 سم: نفس الأسطوانة بغطا أسود",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS, 650, {"H": 0.30}, clr=C(0.1))
N("WSC-HEX-FUT-028", "wall_light", "wall_light_hex", "Hexagon halo wall light", "أبليك سداسي بهالة",
  "Wall light: a gloss hexagonal plate with an opal LED glowing round its edge onto the wall", "أبليك: لوح سداسي لامع بـLED أوبال منور حوالين حرفه على الحيطة",
  {"shell": SH(), "light": [GOP]}, BED + ENT + BTH + LIV, 650, clr=C(0.1))
N("WSC-HEX-FUT-040", "wall_light", "wall_light_hex", "Large hexagon halo wall light, black", "أبليك سداسي كبير، أسود",
  "Wall light 40 cm: the hexagon halo light in black gloss", "أبليك 40 سم: نفس الأبليك السداسي أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, LIV + MAJ + ENT, 820, {"r": 0.20}, clr=C(0.1))
# ---------------------------------------------------------------- bath / decor / rugs
N("MIR-HEX-FUT-080", "mirror", "mirror_hex_led", "Hexagon LED halo mirror", "مراية سداسية بهالة LED",
  "Bathroom mirror: a hexagonal mirror with an LED halo glowing round its edge", "مراية حمام: مراية سداسية بهالة LED منورة حوالين حرفها",
  {"glass": [MIR], "light": [GOP], "shell": [GBK, GWH]}, BTH + ENT + BED, 1700, clr=C(0.1))
N("MIR-HEX-FUT-060", "mirror", "mirror_hex_led", "Small hexagon LED mirror", "مراية سداسية LED صغيرة",
  "Bathroom mirror 60 cm: the hexagon halo mirror, smaller", "مراية حمام 60 سم: نفس المراية السداسية أصغر",
  {"glass": [MIR], "light": [GOP], "shell": [GBK, GWH]}, BTH + KIDS, 1300, {"r": 0.30}, clr=C(0.1))
N("SHF-HXB-FUT-050", "wall_shelf", "shelf_bath_hex_cluster", "Hexagon cell bathroom wall shelf", "رف حمام خلايا سداسية",
  "Bathroom wall shelf: three gloss open hexagonal cells in a cluster", "رف حيطة للحمام: 3 خلايا سداسية لامعة مفتوحة في عنقود",
  {"shell": [CER, GBK, GWH]}, BTH + KIDS + ENT, 680, clr=C(0.1))
N("SHF-HXB-FUT-070", "wall_shelf", "shelf_bath_hex_cluster", "Large hexagon cell shelf, black", "رف خلايا سداسية كبير، أسود",
  "Wall shelf: the hexagon cell cluster with larger cells in black gloss", "رف حيطة: نفس العنقود بخلايا أكبر أسود لامع",
  {"shell": [GBK, GWH]}, BTH + LIV + OFF, 860, {"r": 0.20, "D": 0.18}, clr=C(0.1))
N("VAS-BIA-FUT-034", "vase", "vase_bias_cylinder", "Bias cut cylinder vase", "فازة أسطوانة مقطوعة مايل",
  "Vase: a gloss ceramic cylinder whose top is cut on a steep bias, with a round opening", "فازة: أسطوانة سيراميك لامعة سطحها مقطوع بميل حاد، بفتحة مدورة",
  {"ceramic": [CER, GBK]}, LIV + ENT + DIN, 420, clr=C(0.1))
N("VAS-BIA-FUT-046", "vase", "vase_bias_cylinder", "Tall bias cut vase, black", "فازة مقطوعة مايل عالية، أسود",
  "Vase 46 cm: the bias cut vase in black gloss", "فازة 46 سم: نفس الفازة أسود لامع",
  {"ceramic": [GBK, CER]}, LIV + ENT + MAJ, 520, {"H": 0.46}, clr=C(0.1))
N("SCU-RBS-FUT-032", "sculpture", "sculpture_rib_sphere", "Meridian rib sphere sculpture", "تمثال كرة ضلوع",
  "Sculpture: a sphere drawn by twelve slim polished meridian ribs on a gloss disc base", "تمثال: كرة مرسومة بـ12 ضلع رفيع مصقول على قاعدة قرص لامعة",
  {"metal": [CHRM, BLK], "shell": SH()}, LIV + OFF + ENT, 950, clr=C(0.0))
N("RUG-HEX-FUT-200", "rug", "rug_hex_field", "Hexagon drift rug", "سجادة سداسيات متناثرة",
  "Rug 200 x 140 cm: a rounded field with a drift of hexagon outlines in a second tone", "سجادة 200 × 140 سم: أرضية مدورة الأركان عليها سداسيات متناثرة بلون تاني",
  KR1(WHT, CHF), LIV + OFF + KIDS, 2100, clr=C(0.0))
N("RUG-HEX-FUT-280", "rug", "rug_hex_field", "Large hexagon drift rug, charcoal", "سجادة سداسيات كبيرة، فحمي",
  "Rug 280 x 200 cm: the hexagon drift rug on a charcoal field", "سجادة 280 × 200 سم: نفس السجادة على أرضية فحمي",
  KR1(CHF, WHT), LIV + MAJ, 3600, {"W": 2.80, "D": 2.00}, clr=C(0.0))

N("SCU-RBS-FUT-048", "sculpture", "sculpture_rib_sphere", "Large meridian rib sphere, black", "تمثال كرة ضلوع كبير، أسود",
  "Sculpture 48 cm: the rib sphere with sixteen black ribs on a black base", "تمثال 48 سم: نفس الكرة بـ16 ضلع أسود على قاعدة سودا",
  {"metal": [BLK, CHRM], "shell": SH(GBK)}, LIV + MAJ + ENT, 1350, {"Dm": 0.48, "n": 16}, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "60-futuristic-l", "items": items}, open(os.path.join(HERE, "batch_60_futuristic_l.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
