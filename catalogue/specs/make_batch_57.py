"""make_batch_57.py -> batch_57_futuristic_i.json: 40 futuristic pieces (living, dining, bedroom,
entrance, bathroom, lighting, decor): crescents, cantilever planes, wire grids, tube frames and voids.
21 new builders in tools/procedural/fut_b57.py and 19 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b57"):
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
SEC.update({"display_cabinet": "furniture", "wall_coat_rack": "furniture", "planter": "decor", "wall_art": "decor"})
MAJ = ["majlis"]
# ---------------------------------------------------------------- living
N("SOF-CRS-FUT-300", "sofa", "sofa_crescent", "Crescent curved sofa with gloss shell back", "كنبة هلال منحنية بضهر قشرة لامع",
  "Curved sofa: a crescent-plan seat sweeping round a centre, with a tall gloss crescent back shell and white leather seat and back cushions, on a recessed plinth",
  "كنبة منحنية: قعدة على شكل هلال بتلف حوالين نقطة، بضهر قشرة هلال لامع عالي ومخدات قعدة وضهر جلد أبيض، على قاعدة داخلة",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM]}, LIV + MAJ, 18400, clr=C(1.0), seats=4, seat_h=0.41)
N("SOF-CRS-FUT-240", "sofa", "sofa_crescent", "Compact crescent sofa, black and grey", "كنبة هلال صغيرة، أسود ورمادي",
  "Curved sofa: the crescent sofa on a 1.2 m radius in black gloss with grey boucle", "كنبة منحنية: نفس كنبة الهلال بنصف قطر 1.2 م أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM]}, LIV + MAJ, 15600, {"R": 1.20, "D": 0.88}, clr=C(1.0), seats=3, seat_h=0.41)
N("ARM-HOD-FUT-086", "armchair", "cocoon_chair_swivel", "Hooded gloss lounge chair", "فوتيه بغطا لامع",
  "Hooded lounge chair: a tall soft-cornered gloss box hood with a large rounded opening at the front, lined with white leather, on a polished disc foot",
  "فوتيه بغطا: غطا صندوق لامع عالي بأركان ناعمة بفتحة مدورة كبيرة قدام، مبطن جلد أبيض، على رجل قرص مصقولة",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, LIV + BED + OFF, 7800, clr=C(0.7), seats=1, seat_h=0.42)
N("ARM-HOD-FUT-090", "armchair", "cocoon_chair_swivel", "Hooded lounge chair, black and grey", "فوتيه بغطا، أسود ورمادي",
  "Hooded lounge chair: the hooded chair in black gloss with grey boucle lining", "فوتيه بغطا: نفس الفوتيه أسود لامع ببطانة بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [BLK, CHRM]}, LIV + OFF, 8200, {"W": 0.90}, clr=C(0.7), seats=1, seat_h=0.42)
N("CTB-CNP-FUT-120", "coffee_table", "coffee_cantilever_planes", "Cantilever planes coffee table", "ترابيزة قهوة ألواح كابولي",
  "Coffee table: two gloss planes, a top and a floor plate, joined only at one end by a thick rounded upright, so the top cantilevers", "ترابيزة قهوة: لوحين لامعين، سطح وقاعدة أرضية، متوصلين بس من طرف واحد بقايم مدور تخين، فالسطح طالع كابولي",
  {"shell": SH()}, LIV + MAJ, 3200, clr=C(0.6))
N("CTB-CNP-FUT-090", "coffee_table", "coffee_cantilever_planes", "Small cantilever planes coffee table, black", "ترابيزة قهوة كابولي صغيرة، أسود",
  "Coffee table 90 cm: the cantilever planes table in black gloss", "ترابيزة قهوة 90 سم: نفس الترابيزة أسود لامع",
  {"shell": SH(GBK)}, LIV + BED, 2700, {"W": 0.90, "D": 0.55}, clr=C(0.6))
N("STB-WGC-FUT-045", "side_table", "side_wire_grid_cube", "Wire grid cube side table", "ترابيزة جنب مكعب شبكة سلك",
  "Side table: a cube of fine polished wire grid with a gloss top tray and a gloss floor pad", "ترابيزة جنب: مكعب من شبكة سلك رفيعة مصقولة بصينية لامعة فوق وقاعدة لامعة تحت",
  {"metal": [CHRM, BLK], "shell": SH()}, LIV + BED + OFF, 1400, clr=C(0.2))
N("STB-WGC-FUT-040", "side_table", "side_wire_grid_cube", "Wire grid cube side table, black", "ترابيزة جنب شبكة سلك، أسود",
  "Side table 40 cm: the wire grid cube in black with black gloss trays", "ترابيزة جنب 40 سم: نفس المكعب السلك أسود بصواني سودا لامعة",
  {"metal": [BLK, CHRM], "shell": SH(GBK)}, LIV + BED, 1250, {"W": 0.40, "H": 0.50}, clr=C(0.2))
N("TVU-TBF-FUT-200", "tv_unit", "media_tube_frame", "Tube frame capsule media unit", "وحدة تلفزيون كبسولة على فريم مواسير",
  "Media unit: a long gloss capsule drawer box carried in a continuous polished tube frame that loops to the floor at each end", "وحدة تلفزيون: صندوق أدراج كبسولة لامع طويل شايله فريم مواسير مصقول بيلف لحد الأرض عند كل طرف",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + BED, 5400, clr=C(0.6))
N("TVU-TBF-FUT-160", "tv_unit", "media_tube_frame", "Compact tube frame media unit, black", "وحدة تلفزيون فريم مواسير صغيرة، أسود",
  "Media unit 160 cm: the tube frame unit in black gloss on black tube", "وحدة تلفزيون 160 سم: نفس الوحدة أسود لامع على مواسير سودا",
  {"shell": SH(GBK), "metal": [BLK, CHRM]}, LIV + BED + OFF, 4600, {"W": 1.60}, clr=C(0.6))
N("BKC-VDF-FUT-120", "bookcase", "bookcase_void_frames", "Stacked void frames bookcase", "مكتبة براويز مفرغة متراصة",
  "Bookcase: a stack of soft-cornered gloss open box frames of different widths piled off-centre on one another; fix to the wall", "مكتبة: براويز صناديق مفتوحة لامعة بأركان ناعمة وعروض مختلفة متراصة فوق بعض مش في النص؛ تتثبت في الحيطة",
  {"shell": SH()}, LIV + OFF + KIDS, 4200, clr=C(0.5))
N("BKC-VDF-FUT-090", "bookcase", "bookcase_void_frames", "Narrow void frames bookcase, black", "مكتبة براويز مفرغة ضيقة، أسود",
  "Bookcase 90 cm: the stacked void frames in black gloss", "مكتبة 90 سم: نفس البراويز المتراصة أسود لامع",
  {"shell": SH(GBK)}, OFF + BED, 3400, {"W": 0.90, "H": 1.60}, clr=C(0.5))
N("ART-CRM-FUT-090", "wall_art", "art_crescent_moon", "Crescent relief wall art with back glow", "لوحة حيطة هلال بارز بإضاءة خلفية",
  "Wall art: a gloss crescent relief over a matte disc with an LED glow behind the disc", "لوحة حيطة: هلال بارز لامع على قرص مطفي بإضاءة LED ورا القرص",
  {"shell": SH(), "frame": [BLK, GBK, SLDT], "light": [GOP]}, LIV + MAJ + ENT + BED, 2100, clr=C(0.2))
N("ART-CRM-FUT-060", "wall_art", "art_crescent_moon", "Small crescent relief, white disc", "لوحة هلال بارز صغيرة، قرص أبيض",
  "Wall art 60 cm: the crescent relief in black on a white disc", "لوحة حيطة 60 سم: نفس الهلال أسود على قرص أبيض",
  {"shell": SH(GBK), "frame": [GWH, SLDT], "light": [GOP]}, ENT + BED + OFF, 1400, {"Dm": 0.60}, clr=C(0.2))
# ---------------------------------------------------------------- dining
N("DTB-CNP-FUT-180", "dining_table", "dining_cantilever_planes", "Cantilever planes dining table", "ترابيزة سفرة ألواح كابولي",
  "Dining table: a gloss top joined to a gloss floor plate by one thick rounded end panel at one end and a slim polished post at the other", "ترابيزة سفرة: سطح لامع متوصل بقاعدة أرضية لامعة بجنب تخين مدور من طرف وعمود رفيع مصقول من الطرف التاني",
  {"top": SH(), "base": SH(), "metal": [CHRM, BLK]}, DIN, 8900, clr=C(0.9), seats=6)
N("DTB-CNP-FUT-220", "dining_table", "dining_cantilever_planes", "Long cantilever planes dining table, black", "ترابيزة سفرة كابولي طويلة، أسود",
  "Dining table 220 cm: the cantilever planes table in black gloss", "ترابيزة سفرة 220 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK), "metal": [CHRM, BLK]}, DIN, 10900, {"W": 2.20, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-WSH-FUT-050", "dining_chair", "dining_chair_wire_shell", "Wire grid shell dining chair", "كرسي سفرة قشرة شبكة سلك",
  "Dining chair: a polished wire-grid bucket shell with a white leather seat pad, on four slim polished legs", "كرسي سفرة: قشرة حوض من شبكة سلك مصقول بمخدة قعدة جلد أبيض، على 4 رجول رفيعة مصقولة",
  {"metal": [CHRM, BLK], "fabric": UP()}, DIN + OFF, 1350, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-WSH-FUT-051", "dining_chair", "dining_chair_wire_shell", "Wire grid shell dining chair, black", "كرسي سفرة شبكة سلك، أسود",
  "Dining chair: the wire shell chair in black with a grey boucle pad", "كرسي سفرة: نفس الكرسي أسود بمخدة بوكليه رمادي",
  {"metal": [BLK, CHRM], "fabric": UP(BCLG)}, DIN, 1350, clr=C(0.3), seats=1, seat_h=0.46)
N("CAB-CPG-FUT-100", "display_cabinet", "bar_cabinet_capsule_glass", "Capsule glass display cabinet for cups and glassware", "فاترينة كبسولة زجاج للفناجين والكاسات",
  "Display cabinet for coffee cups and glassware: a tall gloss capsule-ended cabinet with a clear glass centre door, LED-lit shelves, flanked by solid gloss doors",
  "فاترينة للفناجين والكاسات: دولاب لامع عالي بأطراف كبسولة بضلفة زجاج شفاف في النص ورفوف منورة LED، وعلى الجنبين ضلف لامعة مصمتة",
  {"shell": SH(), "glass": [CLR], "light": [GOP], "door": SH()}, DIN + MAJ + LIV, 6400, clr=C(0.6))
N("CAB-CPG-FUT-130", "display_cabinet", "bar_cabinet_capsule_glass", "Wide capsule glass display cabinet, black", "فاترينة كبسولة زجاج عريضة، أسود",
  "Display cabinet 130 cm: the capsule cabinet in black gloss", "فاترينة 130 سم: نفس الفاترينة أسود لامع",
  {"shell": SH(GBK), "glass": [CLR], "light": [GOP], "door": SH(GBK)}, DIN + MAJ, 7600, {"W": 1.30}, clr=C(0.6))
# ---------------------------------------------------------------- bedroom
N("BED-CRS-FUT-180", "bed", "bed_crescent_headboard", "Crescent headboard bed with shelves, king", "سرير بضهر هلال ورفوف، كينج",
  "Bed: a white leather base with a crescent-shaped gloss headboard whose horns curve forward round the pillows to bedside shelves, LED glowing behind",
  "سرير: قاعدة جلد أبيض بضهر لامع على شكل هلال أطرافه بتلف لقدام حوالين المخدات لحد رفوف جنب السرير، بإضاءة LED ورا",
  {"shell": SH(), "fabric": UP(), "light": [GOP], "base": [BLK, CHRM], **BDF}, BED, 15800, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-CRS-FUT-160", "bed", "bed_crescent_headboard", "Crescent headboard bed, queen, black", "سرير ضهر هلال كوين، أسود",
  "Bed 160: the crescent headboard bed in black gloss with grey boucle", "سرير 160: نفس السرير أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "light": [GOP], "base": [BLK, CHRM], **BDF}, BED, 14300, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("WRD-VDN-FUT-200", "wardrobe", "wardrobe_void_niche", "Wardrobe with lit open centre niche", "دولاب بنيش مفتوح منور في النص",
  "Wardrobe: tall gloss push-open doors either side of an open rounded central niche with glass shelves and an LED line, on a recessed plinth",
  "دولاب: ضلف لامعة عالية بالضغط على جنبين نيش مدور مفتوح في النص برفوف زجاج وخط LED، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "glass": [CLR], "light": [GOP], "base": [BLK, CHRM]}, BED, 13900, clr=C(0.9))
N("WRD-VDN-FUT-260", "wardrobe", "wardrobe_void_niche", "Wide niche wardrobe, black", "دولاب نيش عريض، أسود",
  "Wardrobe 260 cm: the niche wardrobe in black gloss", "دولاب 260 سم: نفس الدولاب أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "glass": [CLR], "light": [GOP], "base": [BLK, CHRM]}, BED, 17200, {"W": 2.60}, clr=C(0.9))
N("NST-CCL-FUT-044", "nightstand", "nightstand_cantilever_c", "C-fold cantilever bedside table", "كومودينو كابولي على شكل C",
  "Bedside table: a C-shaped gloss plane folding top, back and base, with a small floating drawer under the top", "كومودينو: لوح لامع متني على شكل C سطح وضهر وقاعدة، بدرج صغير طاير تحت السطح",
  {"shell": SH(), "door": SH(GBK)}, BED + KIDS, 1500, clr=C(0.2))
N("NST-CCL-FUT-050", "nightstand", "nightstand_cantilever_c", "C-fold bedside table, black", "كومودينو C، أسود",
  "Bedside table 50 cm: the C-fold nightstand in black gloss with a white drawer", "كومودينو 50 سم: نفس الكومودينو أسود لامع بدرج أبيض",
  {"shell": SH(GBK), "door": SH()}, BED, 1650, {"W": 0.50, "D": 0.40}, clr=C(0.2))
# ---------------------------------------------------------------- lighting
N("PND-TBC-FUT-036", "pendant", "pendant_tube_cluster", "Opal tube cluster pendant", "نجفة عنقود مواسير أوبال",
  "Pendant: a cluster of seven vertical opal glass tubes of varied length hung from a gloss disc canopy", "نجفة: عنقود من 7 مواسير زجاج أوبال رأسية بأطوال مختلفة متعلقة من قاعدة سقف قرص لامع",
  {"glass": [GOP], "metal": [CHRM, BLK], "shell": SH()}, DIN + ENT + LIV + MAJ, 3400, clr=C(0.0))
N("FLP-CRS-FUT-165", "floor_lamp", "floor_lamp_crescent", "Standing crescent LED floor lamp", "لمبة أرضية هلال واقف LED",
  "Floor lamp: a large gloss crescent standing on its tip in a polished base, its inner curve lined with an opal LED strip", "لمبة أرضية: هلال لامع كبير واقف على طرفه في قاعدة مصقولة، منحناه الداخلي مبطن بشريط LED أوبال",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + MAJ + ENT, 3600, clr=C(0.2))
N("TLP-WCB-FUT-036", "table_lamp", "table_lamp_wire_cube", "Wire frame cube table lamp", "أباجورة مكعب فريم سلك",
  "Table lamp: an opal glass cube light inside a fine polished wire-frame cube, on a gloss pad", "أباجورة: مكعب زجاج أوبال منور جوه مكعب فريم سلك رفيع مصقول، على قاعدة لامعة",
  {"glass": [GOP], "metal": [CHRM, BLK], "shell": SH()}, BED + LIV + OFF, 790, clr=C(0.1))
N("TLP-WCB-FUT-028", "table_lamp", "table_lamp_wire_cube", "Small wire frame cube lamp, black", "أباجورة مكعب سلك صغيرة، أسود",
  "Table lamp 28 cm: the wire cube lamp in black", "أباجورة 28 سم: نفس الأباجورة أسود",
  {"glass": [GOP], "metal": [BLK, CHRM], "shell": SH(GBK)}, BED + KIDS, 650, {"W": 0.19, "H": 0.28}, clr=C(0.1))
N("WSC-CRS-FUT-030", "wall_light", "wall_light_crescent", "Crescent glow wall light", "أبليك هلال منور",
  "Wall light: a gloss crescent with an opal LED glowing from its inner curve onto the wall", "أبليك: هلال لامع بـLED أوبال بينور من منحناه الداخلي على الحيطة",
  {"shell": SH(), "glass": [GOP]}, BED + ENT + MAJ + LIV, 720, clr=C(0.1))
N("WSC-CRS-FUT-045", "wall_light", "wall_light_crescent", "Large crescent glow wall light, black", "أبليك هلال كبير، أسود",
  "Wall light 45 cm: the crescent glow light in black gloss", "أبليك 45 سم: نفس الأبليك الهلال أسود لامع",
  {"shell": SH(GBK), "glass": [GOP]}, MAJ + LIV + ENT, 920, {"Dm": 0.45}, clr=C(0.1))
# ---------------------------------------------------------------- bathroom / entrance / decor
N("BSN-CRW-FUT-060", "basin", "basin_crescent_wall", "Offset bowl wall-hung gloss basin", "حوض معلق لامع بطاسة جانبية",
  "Wall-hung basin: a soft-cornered gloss ceramic basin with its oval bowl set to one side and a flat ledge on the other; fix the rim at about 85 cm",
  "حوض معلق: حوض سيراميك لامع بأركان ناعمة بطاسته البيضاوي على جنب ورف مسطح على الجنب التاني؛ الحافة على حوالي 85 سم",
  {"ceramic": [CER, GBK]}, BTH, 2400, clr=C(0.1))
N("BSN-CRW-FUT-080", "basin", "basin_crescent_wall", "Wide offset bowl wall basin, black", "حوض معلق بطاسة جانبية عريض، أسود",
  "Wall-hung basin 80 cm: the offset bowl basin in black gloss", "حوض معلق 80 سم: نفس الحوض أسود لامع",
  {"ceramic": [GBK, CER]}, BTH, 2900, {"W": 0.80, "D": 0.45}, clr=C(0.1))
N("MIR-CRS-FUT-080", "mirror", "mirror_crescent_led", "Round mirror with crescent frame and LED", "مراية مدورة ببرواز هلال وLED",
  "Wall mirror: a round mirror with a gloss crescent frame on one side and an LED glow behind", "مراية حيطة: مراية مدورة ببرواز هلال لامع من جنب وإضاءة LED ورا",
  {"glass": [MIR], "shell": SH(), "light": [GOP]}, BTH + ENT + BED, 1900, clr=C(0.1))
N("MIR-CRS-FUT-060", "mirror", "mirror_crescent_led", "Small crescent frame mirror, black", "مراية برواز هلال صغيرة، أسود",
  "Wall mirror 60 cm: the crescent frame mirror in black gloss", "مراية حيطة 60 سم: نفس المراية ببرواز أسود لامع",
  {"glass": [MIR], "shell": SH(GBK), "light": [GOP]}, BTH + ENT, 1400, {"Dm": 0.60}, clr=C(0.1))
N("CRK-DOT-FUT-090", "wall_coat_rack", "coat_rack_wall_dots", "Capsule rail wall coat rack with round knobs", "شماعة حيطة كبسولة بأزرار مدورة",
  "Wall coat rack: a gloss capsule rail with five round gloss knobs of falling size; fix at about 1.70 m", "شماعة حيطة: بار كبسولة لامع بـ5 أزرار مدورة لامعة بأحجام متدرجة؛ تتركب على حوالي 1.70 م",
  {"shell": SH()}, ENT + BED + KIDS, 650, clr=C(0.1))
N("PLT-CRS-FUT-042", "planter", "planter_crescent_stand", "Gloss planter on crescent wire stand", "قصرية لامعة على حامل سلك هلال",
  "Planter: a gloss ceramic cylinder pot held in a polished crescent-shaped wire stand on three legs", "قصرية: قصرية سيراميك لامعة أسطوانية في حامل سلك مصقول على شكل هلال على 3 رجول",
  {"ceramic": [CER, GBK], "metal": [CHRM, BLK]}, LIV + ENT + OFF, 980, clr=C(0.1))
N("PLT-CRS-FUT-032", "planter", "planter_crescent_stand", "Small crescent stand planter, black", "قصرية حامل هلال صغيرة، أسود",
  "Planter 32 cm: the crescent stand planter in black gloss on black wire", "قصرية 32 سم: نفس القصرية أسود لامع على سلك أسود",
  {"ceramic": [GBK, CER], "metal": [BLK, CHRM]}, LIV + BED + ENT, 780, {"Dm": 0.32, "H": 0.56}, clr=C(0.1))

N("PND-TBC-FUT-050", "pendant", "pendant_tube_cluster", "Large opal tube cluster pendant, eleven tubes", "نجفة عنقود مواسير كبيرة، 11 ماسورة",
  "Pendant: the tube cluster with eleven opal tubes and a black canopy, for a stairwell or majlis", "نجفة: نفس العنقود بـ11 ماسورة أوبال وقاعدة سقف سودا، لبير سلم أو مجلس",
  {"glass": [GOP], "metal": [BLK, CHRM], "shell": SH(GBK)}, ENT + MAJ + DIN, 4600, {"n": 11, "drop": 1.2}, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "57-futuristic-i", "items": items}, open(os.path.join(HERE, "batch_57_futuristic_i.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
