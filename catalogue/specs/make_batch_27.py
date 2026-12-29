"""Writes batch_27_modern_substyles.json: 40 modern pieces for four modern sub-styles that were
thin on the website's style filter: monochrome (12), brutalist (10), mid-century (10) and quiet
luxury (8). Run: python3 -I catalogue/specs/make_batch_27.py
Twenty-four pieces use the 23 new builders (tools/procedural/modern_b27.py); sixteen reuse earlier
builders at a new size and finish. All prices are estimates (price_est)."""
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
MOD = ["modern"]; WRM = ["warm_contemporary"]; SCN = ["scandinavian"]
KIDS = ["children_bedroom"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, spec_en, spec_ar,
         clr=None, vgrain=None, mod="modern_b27", fam="MOD", seats=None, seat_h=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr or C(), "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})



PLS, CLR, BRZ, GBK = "MAT-PLS-LIM-001", "MAT-GLS-CLR-001", "MAT-GLS-BRZ-001", "MAT-PNT-GBK-001"
GWH, TRV, TEA, BBZ, NKL = "MAT-PNT-GWH-001", "MAT-STN-TRV-009", "MAT-WOD-TEA-068", "MAT-MET-BBZ-001", "MAT-MET-NKL-001"
CBRD, BCHR, BOAT, BGRY, LWHT, OLV, OLV84, MUS84, TAU = ("MAT-CON-BRD-001", "MAT-BCL-CHR-001", "MAT-BCL-OAT-001", "MAT-BCL-GRY-001",
                                                     "MAT-LEA-WHT-029", "MAT-FAB-OLV-066", "MAT-FAB-OLV-084", "MAT-FAB-MUS-084", VTAU)
LCHC, LSDL, FWHT, MRB = "MAT-LEA-CHC-029", "MAT-LEA-SDL-029", "MAT-FAB-WHT-066", "MAT-STN-MRB-014"
LIV, MAJ, BED, OFF = ["living"], ["majlis"], ["master_bedroom"], ["home_office"]
ENT, DIN = ["entrance"], ["dining"]
LM = LIV + MAJ

# ================================================================== MONOCHROME (12)
proc("SOF-BLK-MON-220", "sofa", "furniture", "Monochrome block sofa, charcoal boucle on a black plinth",
     "كنبة بلوك مونوكروم، بوكليه فحمي على قاعدة سودا", "sofa_block", {"W": 2.20, "D": 0.95, "H": 0.70, "plinth": 0.10},
     {"fabric": [BCHR, BGRY, CHF], "cushion": [BCHR, BGRY, CHF], "concrete": [PBK, GBK, CON]}, {"fabric": BCHR, "cushion": BCHR, "concrete": PBK},
     MOD, LM, "premium", 9800,
     "Three-seat block sofa in charcoal boucle: deep box seat and back cushions inside square arms, set on a recessed black powder-coated steel plinth so the body floats 10 cm off the floor. Seat depth 60 cm, {dims}.",
     "كنبة بلوك 3 مقاعد بوكليه فحمي: خداديات قعدة وضهر عميقة جوه مساند مربعة، على قاعدة صلب دهان بودرة أسود داخلة لجوه، فالجسم يبان طاير 10 سم عن الأرض. عمق القعدة 60 سم، {dims}.",
     mod="modern_family", clr=C(0.9), seats=3, seat_h=0.42)
proc("ARM-BRL-MON-078", "armchair", "furniture", "Swivel barrel chair, white leather, black base",
     "فوتيه برميل دوار، جلد أبيض، قاعدة سودا", "chair_barrel", {},
     {"fabric": [LWHT, LBK, LGR], "cushion": [LWHT, LBK, LGR], "metal": [BLK, CHRM]}, {"fabric": LWHT, "cushion": LWHT, "metal": BLK},
     MOD, LM + BED, "premium", 5200,
     "Swivel barrel lounge chair upholstered in white full-grain leather: continuous curved back and arms around a loose seat cushion, on a black powder-coated steel disc base with a 360-degree swivel, {dims}.",
     "فوتيه برميل دوار منجد جلد طبيعي أبيض: ضهر ومساند منحنية حتة واحدة حوالين خدادية قعدة سايبة، على قاعدة قرص صلب دهان أسود بتلف 360 درجة، {dims}.",
     mod="modern_bed", clr=C(0.6), seats=1, seat_h=0.42)
proc("CTB-DSC-MON-090", "coffee_table", "furniture", "Round coffee table, black marble top on white drum",
     "ترابيزة قهوة مدورة، سطح رخام أسود على قاعدة أسطوانية بيضا", "coffee_drum_split", {"Dm": 0.90},
     {"top": [SBLK, SWHT, GBK], "base": [GWH, PWH, GBK]}, {"top": SBLK, "base": GWH}, MOD, LM, "premium", 4300,
     "Round coffee table: a 5 cm black marble top (Nero type, polished) over a white high-gloss lacquered drum base, the two parted by a recessed 25 mm shadow gap so the top reads as floating, {dims}.",
     "ترابيزة قهوة مدورة: سطح رخام أسود (نوع نيرو، مصقول) 5 سم فوق قاعدة أسطوانية لاكيه أبيض لامع، وبينهم فاصل ضل داخل 25 مم فالسطح يبان طاير، {dims}.", clr=C(0.45))
proc("STB-CUB-MON-042", "side_table", "furniture", "Open cube side table, black steel and white marble",
     "ترابيزة جنب مكعب مفتوح، حديد أسود ورخام أبيض", "side_cube_open", {},
     {"metal": [BLK, CHRM, BRS], "stone": [SWHT, SBLK, TRV]}, {"metal": BLK, "stone": SWHT}, MOD, LM + BED, "mid", 1650,
     "Side table: an open cube of 18 mm square steel tube, matte black powder coat, with a 2 cm polished white marble top laid in flush and a lower marble shelf, {dims}.",
     "ترابيزة جنب: مكعب مفتوح ماسورة صلب مربعة 18 مم دهان بودرة أسود مطفي، بسطح رخام أبيض مصقول 2 سم داخل على مستوى الفريم، ورف رخام تحت، {dims}.", clr=C(0.3))
proc("CNS-GLS-MON-120", "console", "furniture", "Gloss console, white lacquer, waterfall edges",
     "كونسول لامع، لاكيه أبيض، بحواف شلال", "console_gloss", {"W": 1.20},
     {"body": [GWH, GBK, PWH]}, {"body": GWH}, MOD, ENT + LIV, "mid", 2800,
     "Console in white high-gloss lacquered MDF, top and sides folded as one waterfall band with radiused corners, {dims}.",
     "كونسول MDF لاكيه أبيض لامع، السطح والجناب شريط واحد متني زي الشلال بزوايا مدورة، {dims}.", mod="modern_family", clr=C(0.4))
proc("DCH-PRS-MON-048", "dining_chair", "furniture", "Upholstered dining chair, grey velvet on slim black legs",
     "كرسي سفرة منجد، قطيفة رمادي على رجول سودا رفيعة", "dining_chair_parsons", {},
     {"fabric": [VGR, VBK, LWHT, BGRY], "metal": [BLK, CHRM]}, {"fabric": VGR, "metal": BLK}, MOD, DIN, "mid", 1150,
     "Dining chair with a tailored, welted seat block and a straight padded back raked 6 degrees, in grey velvet-look upholstery, on four slim 25 mm square steel legs in matte black, {dims}.",
     "كرسي سفرة بقعدة منجدة مفصلة بكرانيش وضهر مستقيم مايل 6 درجات، قماش قطيفة رمادي، على 4 رجول صلب مربعة رفيعة 25 مم أسود مطفي، {dims}.",
     clr=C(0.6, 0.0), seats=1, seat_h=0.47)
proc("DTB-SLB-MON-200", "dining_table", "furniture", "Dining table, black marble slab on two white blade legs",
     "ترابيزة سفرة، لوح رخام أسود على رجلين شفرة بيض", "table_slab_blades", {},
     {"top": [SBLK, SWHT, GBK], "base": [SLDW, GWH, PBK]}, {"top": SBLK, "base": SLDW}, MOD, DIN, "luxury", 14500,
     "Six to eight-seat dining table: a 3 cm black marble slab (Nero type, sealed) on two 10 cm matte white solid-surface blade legs set 30 cm in from the ends, each with a recessed steel mounting plate. Seats 6 to 8, {dims}.",
     "ترابيزة سفرة 6 لـ8 أفراد: لوح رخام أسود (نوع نيرو، معزول) 3 سم على رجلين شفرة 10 سم من مادة سوليد سيرفس أبيض مطفي، داخلين 30 سم من الأطراف، وكل رجل بلوح تثبيت صلب مخفي، {dims}.", clr=C(0.9, 0.9, 0.6, 0.6))
proc("PND-DSC-MON-050", "pendant", "lighting", "Disc pendant, matte black with opal diffuser",
     "نجفة قرص، أسود مطفي بغطا أوبال", "pendant_disc", {},
     {"metal": [PBK, PWH], "glass": [GOP], "base": [MBK, CHRM]}, {"metal": PBK, "glass": GOP, "base": MBK}, MOD, DIN + LIV + OFF, "mid", 950,
     "Disc pendant, 50 cm: flat spun-aluminium shade, matte black, with a softly radiused rim and an opal acrylic diffuser across its underside over a 24 W LED board (2700 K, about 2200 lm), hung on three fine steel wires and a power cord from a round black canopy; drop cut to height on site, {dims}.",
     "نجفة قرص 50 سم: كاب ألومنيوم مسطح أسود مطفي بحرف مدور ناعم، وتحته غطا أكريليك أوبال على بورد LED 24 وات (2700 كلفن، حوالي 2200 لومن)، متعلقة على 3 سلوك صلب رفيعة وسلك كهربا من قاعدة سقف مدورة سودا؛ الطول بيتظبط في الموقع، {dims}.")
proc("VAS-PAR-MON-042", "vase", "decor", "Pair of vases, matte black bottle and white round",
     "جوز فازات، زجاجة سودا مطفي ومدورة بيضا", "vases_pair_bw", {},
     {"black": [PBK, CER], "white": [CER, PBK]}, {"black": PBK, "white": CER}, MOD, LM + ENT + BED, "budget", 380,
     "Pair of stoneware vases: a tall bottle in matte black glaze and a squat round vase in white glaze, {dims}.",
     "جوز فازات فخار مزجج: زجاجة طويلة تزجيج أسود مطفي وفازة مدورة قصيرة تزجيج أبيض، {dims}.")
proc("MIR-FLR-MON-070", "mirror", "decor", "Arched leaning floor mirror, slim black frame",
     "مراية أرضية مسنودة بقوس، فريم أسود رفيع", "mirror_floor", {"W": 0.70, "H": 1.90, "frame": 0.03},
     {"frame": [PBK, GWH, BLK], "glass": [MIR]}, {"frame": PBK, "glass": MIR}, MOD, BED + ENT, "mid", 1450,
     "Leaning floor mirror with an arched top, a slim 3 cm black matt-lacquered frame and 5 mm silvered glass, tilted 8 degrees against the wall with a hidden anti-tip strap, {dims}.",
     "مراية أرضية مسنودة براس مقوسة وفريم رفيع 3 سم لاكيه أسود مطفي وزجاج مراية 5 مم، مايلة 8 درجات على الحيطة بحزام أمان مخفي ضد الوقوع، {dims}.", mod="bedroom", clr=C(0.5))
proc("BED-FLT-MON-160", "bed", "furniture", "Floating bed, grey velvet headboard, charcoal base, 160",
     "سرير طاير، ضهر قطيفة رمادي، قاعدة فحمي، 160", "bed_floating", {"mw": 1.60},
     {"fabric": [VGR, VBK, BGRY], "wood": [PCH, PBK, GWH], "legs": [BLK], "bedding": [FWHT], "cushion": [VBK, VGR, CHF]},
     {"fabric": VGR, "wood": PCH, "legs": BLK, "bedding": FWHT, "cushion": VBK}, MOD, BED, "premium", 7400,
     "Queen bed (160 x 200 mattress) with a grey velvet-look panelled headboard and wings, a charcoal matt-lacquered base on a recessed black plinth so it reads as floating, {dims}.",
     "سرير كوين (مرتبة 160 × 200) بضهر قطيفة رمادي مقسوم بجناحين، وقاعدة لاكيه فحمي مطفي على قاعدة سودا داخلة لجوه فالسرير يبان طاير، {dims}.",
     mod="modern_bed", clr=C(0.9, 0.0, 0.6, 0.6))
proc("TLP-GLB-MON-052", "table_lamp", "lighting", "Table lamp, black marble block, opal globe",
     "أباجورة، قاعدة رخام أسود مكعب، كورة أوبال", "table_lamp_globe", {},
     {"base": [SBLK, SWHT, CON], "metal": [CHRM, MBK, NKL], "glass": [GOP]}, {"base": SBLK, "metal": CHRM, "glass": GOP}, MOD, LM + BED + OFF, "mid", 890,
     "Table lamp: a 13 cm polished black marble block base, a slim polished chrome stem and a 24 cm hand-blown opal glass globe over an E27 lamp, in-line switch, {dims}.",
     "أباجورة: قاعدة مكعب رخام أسود مصقول 13 سم، وساق كروم رفيعة، وكورة زجاج أوبال منفوخ 24 سم على لمبة E27، ومفتاح على السلك، {dims}.")

# ================================================================== BRUTALIST (10)
proc("CTB-BLK-BRT-110", "coffee_table", "furniture", "Brutalist coffee table, concrete slab on offset blocks",
     "ترابيزة قهوة بروتاليست، لوح خرسانة على بلوكات مزاحة", "coffee_blocks", {},
     {"concrete": [CBRD, CON, SLDS]}, {"concrete": CBRD}, MOD, LM, "premium", 3900,
     "Coffee table in glass-fibre reinforced concrete (GRC), board-formed finish, sealed matt: a 9 cm slab on two offset blocks of different size so it overhangs unevenly. Hollow-cast, about 70 kg, {dims}.",
     "ترابيزة قهوة خرسانة مسلحة بألياف زجاج (GRC)، تشطيب أثر طبالي خشب، معزولة مطفي: لوح 9 سم على بلوكين مزاحين مختلفين في الحجم، فالبروز مش متساوي. مصبوبة مفرغة، حوالي 70 كجم، {dims}.", clr=C(0.45))
proc("STB-DRM-BRT-045", "side_table", "furniture", "Concrete drum side table with a slot",
     "ترابيزة جنب أسطوانية خرسانة بفتحة", "side_drum_void", {},
     {"concrete": [CON, CBRD, SLDS]}, {"concrete": CON}, MOD, LM + BED, "mid", 1350,
     "Side table: a cast GRC drum, 45 cm across, with a deep horizontal slot through the front for a book or a tray; sealed matt grey, felt pads underneath, {dims}.",
     "ترابيزة جنب: أسطوانة GRC مصبوبة قطرها 45 سم، بفتحة أفقية عميقة من قدام لكتاب أو صينية؛ رمادي معزول مطفي، وتحتها لباد، {dims}.", clr=C(0.3))
proc("CNS-SLB-BRT-160", "console", "furniture", "Brutalist console, board-formed concrete slab",
     "كونسول بروتاليست، لوح خرسانة بأثر الطبالي", "console_slab", {},
     {"concrete": [CBRD, CON]}, {"concrete": CBRD}, MOD, ENT + LIV, "premium", 4600,
     "Console in board-formed GRC: an 8 cm top slab on two solid end blocks set 12 cm in, a 1 cm shadow gap between them. Hollow-cast, about 95 kg; fix to the wall where children are about, {dims}.",
     "كونسول GRC بأثر الطبالي: لوح فوق 8 سم على بلوكين مصمتين في الأطراف داخلين 12 سم، وبينهم فاصل ضل 1 سم. مصبوب مفرغ، حوالي 95 كجم؛ يتثبت في الحيطة لو فيه أطفال، {dims}.", clr=C(0.45))
proc("DTB-CON-BRT-220", "dining_table", "furniture", "Concrete dining table on two tapered slab legs",
     "ترابيزة سفرة خرسانة على رجلين لوح مسلوبين", "table_concrete_monolith", {},
     {"concrete": [CON, CBRD]}, {"concrete": CON}, MOD, DIN, "luxury", 13800,
     "Eight-seat dining table in GRC: a 6 cm top on two 14 cm slab legs that taper from 80 cm at the top to 60 cm at the floor, sealed with a food-safe matt sealer. Delivered in three pieces and assembled on site, about 240 kg, {dims}.",
     "ترابيزة سفرة 8 أفراد GRC: سطح 6 سم على رجلين لوح 14 سم مسلوبين من 80 سم فوق لـ60 سم عند الأرض، معزولة بعازل مطفي آمن للأكل. بتتسلم 3 قطع وتتركب في الموقع، حوالي 240 كجم، {dims}.", clr=C(0.9, 0.9, 0.6, 0.6))
proc("BEN-CON-BRT-160", "bench", "furniture", "Concrete bench with an oak seat board",
     "بنش خرسانة بلوح قعدة بلوط", "bench_concrete", {},
     {"concrete": [CBRD, CON], "wood": [OAK, SMK, WAL]}, {"concrete": CBRD, "wood": OAK}, MOD, ENT + DIN + LIV, "premium", 3600,
     "Bench: a board-formed GRC body with two end walls and a deep span, topped with a 4 cm solid oak seat board, oiled. Seats three, {dims}.",
     "بنش: جسم GRC بأثر الطبالي بحيطتين في الأطراف وكوبري عريض، وفوقه لوح قعدة بلوط مصمت 4 سم مدهون زيت. بيقعد 3، {dims}.", clr=C(0.5), seats=3, seat_h=0.45)
proc("FLP-COL-BRT-145", "floor_lamp", "lighting", "Concrete column uplighter with opal cap",
     "عمود إضاءة خرسانة لفوق بغطا أوبال", "floor_lamp_monolith", {},
     {"concrete": [CON, CBRD], "glass": [GOP]}, {"concrete": CON, "glass": GOP}, MOD, LIV + MAJ + ENT, "mid", 1950,
     "Floor uplighter: a 16 cm square GRC column, sealed matt, with an opal glass cap over a 20 W LED module (2700 K) washing light up the wall and ceiling; foot dimmer on the cord, {dims}.",
     "عمود إضاءة أرضي لفوق: عمود GRC مربع 16 سم معزول مطفي، بغطا زجاج أوبال على موديول LED 20 وات (2700 كلفن) بيغسل الحيطة والسقف بالنور؛ ديمر رجل على السلك، {dims}.")
proc("TLP-MSH-BRT-034", "table_lamp", "lighting", "Concrete mushroom table lamp",
     "أباجورة خرسانة شكل عيش الغراب", "lamp_mushroom_concrete", {},
     {"concrete": [CON, CBRD, SLDS], "glass": [GOP]}, {"concrete": CON, "glass": GOP}, MOD, LM + BED, "mid", 980,
     "Table lamp in cast concrete: a thick round stem and a heavy dome shade with an opal diffuser underneath, 6 W LED (2700 K), about 9 kg, {dims}.",
     "أباجورة خرسانة مصبوبة: ساق مدورة تخينة وكاب قبة تقيل وتحته غطا أوبال، LED 6 وات (2700 كلفن)، حوالي 9 كجم، {dims}.")
proc("SCU-STK-BRT-037", "sculpture", "decor", "Stacked concrete table sculpture",
     "مجسم ديكور خرسانة متراص", "sculpture_stacked", {},
     {"concrete": [CON, CBRD, SLDS]}, {"concrete": CON}, MOD, LM + ENT + OFF, "budget", 420,
     "Table sculpture: three cast concrete forms, a block, a drum and a half sphere, bonded one on another, sealed matt, felt base, {dims}.",
     "مجسم ديكور: 3 أشكال خرسانة مصبوبة، مكعب وأسطوانة ونص كورة، متلزقين فوق بعض، معزولين مطفي، وتحتهم لباد، {dims}.")
proc("TVU-SLB-BRT-200", "tv_unit", "furniture", "Low concrete TV bench with open bay and two drawers",
     "وحدة تلفزيون واطية خرسانة بخانة مفتوحة ودرجين", "media_slab", {},
     {"concrete": [CON, CBRD, SLDS], "drawer": [CON, SMK, PCH]}, {"concrete": CON, "drawer": CON}, MOD, LM, "premium", 6200,
     "Low TV bench in GRC panels on a hidden steel frame: an open full-height bay for devices at one end and two push-to-open drawers, on a recessed plinth; cable port at the back, {dims}.",
     "وحدة تلفزيون واطية ألواح GRC على شاسيه صلب مخفي: خانة مفتوحة بالارتفاع كله للأجهزة في طرف، ودرجين بيتفتحوا بالضغط، على قاعدة داخلة لجوه؛ فتحة أسلاك من ورا، {dims}.", clr=C(0.5))
proc("WPN-BRD-BRT-120", "wall_panel", "architectural", "Board-marked concrete wall panel (GRC), 120 x 240",
     "بانوه حيطة خرسانة بأثر الطبالي (GRC)، 120 × 240", "wall_panel_vgroove", {"W": 1.20, "H": 2.40, "t": 0.018, "pitch": 0.15},
     {"panel": [CBRD, CON]}, {"panel": CBRD}, MOD, LIV + ENT + MAJ, "premium", 1650,
     "Wall cladding panel in 18 mm glass-fibre reinforced concrete with a board-marked face and 15 cm V-grooves, screwed and bonded to a levelled wall; price per panel, {dims}.",
     "بانوه تكسية حيطة GRC 18 مم بوش بأثر الطبالي ومجاري V كل 15 سم، بيتركب بمسامير ولاصق على حيطة متسوية؛ السعر للبانوه الواحد، {dims}.", mod="modern_b25")

# ================================================================== MID-CENTURY (10)
proc("ARM-LNG-MCM-074", "armchair", "furniture", "Mid-century lounge chair, teak frame, olive cushions",
     "فوتيه ميد سنشري، فريم تيك، خداديات زيتي", "lounge_mcm", {},
     {"wood": [TEA, WAL], "cushion": [OLV, MUS, LSDL, OAT]}, {"wood": TEA, "cushion": OLV}, MOD + SCN, LM + BED, "premium", 3900,
     "Mid-century lounge chair: two solid-teak side frames with tapered legs and flat armrests, a raked seat and back with loose welted cushions in olive linen-look fabric on rubber webbing, {dims}.",
     "فوتيه ميد سنشري: جنبين فريم تيك مصمت برجول مسلوبة ومساند مسطحة، وقعدة وضهر مايلين بخداديات سايبة بكرانيش قماش زيتي على أحزمة كاوتش، {dims}.",
     clr=C(0.6), seats=1, seat_h=0.40)
proc("SBD-TEA-MCM-150", "sideboard", "furniture", "Mid-century sideboard in teak, three doors",
     "بوفيه ميد سنشري تيك، 3 أبواب", "sideboard_mcm", {"W": 1.50, "doors": 3},
     {"wood": [TEA, WAL], "legs": [TEA, WAL]}, {"wood": TEA, "legs": TEA}, MOD + SCN, DIN + LIV, "premium", 5600,
     "Mid-century sideboard in oiled teak: three doors with sculpted finger pulls over adjustable shelves, on splayed tapered legs, {dims}.",
     "بوفيه ميد سنشري تيك مدهون زيت: 3 أبواب بمقابض محفورة في الخشب وأرفف بتتظبط، على رجول مسلوبة مايلة، {dims}.", mod="modern_family", clr=C(0.6))
proc("CTB-KDN-MCM-120", "coffee_table", "furniture", "Mid-century kidney coffee table, walnut",
     "ترابيزة قهوة ميد سنشري شكل كلوة، جوز", "coffee_kidney", {},
     {"wood": [WAL, TEA]}, {"wood": WAL}, MOD + SCN, LM, "mid", 2650,
     "Mid-century coffee table with a free-form kidney-shaped top in walnut, satin lacquer, on three splayed tapered solid-walnut legs, {dims}.",
     "ترابيزة قهوة ميد سنشري بسطح حر شكل كلوة خشب جوز لاكيه ساتان، على 3 رجول جوز مصمت مسلوبة ومايلة، {dims}.", clr=C(0.45))
proc("DTB-RND-MCM-110", "dining_table", "furniture", "Mid-century round dining table, teak, splayed legs",
     "ترابيزة سفرة ميد سنشري مدورة، تيك، رجول مايلة", "table_round_splay", {"Dm": 1.10},
     {"top": [TEA, WAL], "legs": [TEA, WAL]}, {"top": TEA, "legs": TEA}, MOD + SCN, DIN, "premium", 4300,
     "Mid-century round dining table in oiled teak, 110 cm, on four splayed tapered legs. Seats four, {dims}.",
     "ترابيزة سفرة ميد سنشري مدورة تيك مدهون زيت، 110 سم، على 4 رجول مسلوبة مايلة. بتقعد 4، {dims}.", mod="scandi_dining", clr=C(0.8, 0.8, 0.8, 0.8))
proc("DCH-RAL-MCM-048", "dining_chair", "furniture", "Mid-century dining chair, teak, curved top rail, mustard seat",
     "كرسي سفرة ميد سنشري، تيك، ضهر منحني، قعدة خردلي", "dining_chair_mcm", {},
     {"wood": [TEA, WAL], "fabric": [MUS, OLV, LSDL, OAT]}, {"wood": TEA, "fabric": MUS}, MOD + SCN, DIN, "mid", 1250,
     "Mid-century dining chair in solid teak: tapered legs, the back legs rising and leaning back to carry a wide curved top rail, and a drop-in seat in mustard linen-look fabric, {dims}.",
     "كرسي سفرة ميد سنشري تيك مصمت: رجول مسلوبة، والرجول الورانية طالعة ومايلة لورا شايلة ضهر منحني عريض، وقعدة داخلة قماش خردلي، {dims}.",
     clr=C(0.6), seats=1, seat_h=0.45)
proc("NST-DRW-MCM-050", "nightstand", "furniture", "Mid-century bedside, walnut, drawer and shelf",
     "كومودينو ميد سنشري، جوز، درج ورف", "nightstand_mcm", {},
     {"wood": [WAL, TEA], "drawer": [WAL, TEA, MUS]}, {"wood": WAL, "drawer": WAL}, MOD + SCN, BED, "mid", 1450,
     "Mid-century bedside in walnut veneer with solid-walnut legs: one drawer with a scooped finger pull over an open shelf, on four splayed tapered legs, {dims}.",
     "كومودينو ميد سنشري قشرة جوز برجول جوز مصمت: درج بمسكة محفورة فوق رف مفتوح، على 4 رجول مسلوبة مايلة، {dims}.", clr=C(0.4))
proc("DSK-POD-MCM-120", "desk", "furniture", "Mid-century writing desk, teak, two-drawer pod",
     "مكتب ميد سنشري، تيك، بدرجين", "desk_mcm", {},
     {"wood": [TEA, WAL], "drawer": [TEA, WAL]}, {"wood": TEA, "drawer": TEA}, MOD + SCN, OFF + BED, "premium", 3400,
     "Mid-century writing desk in oiled teak: a thin top with a raised back lip, a two-drawer pod hung under the right end with solid pulls, on four splayed tapered legs, {dims}.",
     "مكتب ميد سنشري تيك مدهون زيت: سطح رفيع بحرف مرفوع من ورا، ووحدة درجين متعلقة تحت الطرف اليمين بمقابض مصمتة، على 4 رجول مسلوبة مايلة، {dims}.", clr=C(0.8))
proc("FLP-TRP-MCM-160", "floor_lamp", "lighting", "Mid-century tripod floor lamp, teak legs, mustard shade",
     "لمبادير ميد سنشري 3 رجول، تيك، أباجورة خردلي", "floor_lamp_tripod", {"H": 1.60, "shade_d": 0.45},
     {"legs": [TEA, WAL], "metal": [BRS, BLK], "shade": [MUS, OLV, FWHT], "bulb": ["MAT-LGT-BLB-001"]},
     {"legs": TEA, "metal": BRS, "shade": MUS, "bulb": "MAT-LGT-BLB-001"}, MOD + SCN, LM + BED, "mid", 1150,
     "Mid-century tripod floor lamp: three splayed teak legs, aged-brass fittings and a 45 cm drum shade in mustard linen, E27, {dims}.",
     "لمبادير ميد سنشري: 3 رجول تيك مايلة، وإكسسوارات نحاس معتق، وأباجورة أسطوانية 45 سم كتان خردلي، E27، {dims}.", mod="bedroom")
proc("SOF-TWO-MCM-160", "sofa", "furniture", "Mid-century two-seat sofa, olive, teak legs",
     "كنبة ميد سنشري مقعدين، زيتي، رجول تيك", "sofa_mcm", {"W": 1.60, "seats": 2},
     {"fabric": [OLV, MUS, OLV84], "cushion": [OLV, MUS, OLV84], "legs": [TEA, WAL]}, {"fabric": OLV, "cushion": OLV, "legs": TEA},
     MOD + SCN, LIV + BED + OFF, "premium", 5400,
     "Mid-century two-seat sofa in olive linen-look fabric: buttoned back, two welted seat cushions, slim track arms, on splayed tapered teak legs, {dims}.",
     "كنبة ميد سنشري مقعدين قماش زيتي: ضهر بزراير، وخداديتين قعدة بكرانيش، ومساند رفيعة، على رجول تيك مسلوبة مايلة، {dims}.",
     mod="modern_family", clr=C(0.9), seats=2, seat_h=0.42)
proc("TVU-TEA-MCM-180", "tv_unit", "furniture", "Mid-century low media unit, teak, four doors",
     "وحدة تلفزيون ميد سنشري واطية، تيك، 4 أبواب", "sideboard_mcm", {"W": 1.80, "H": 0.55, "leg_h": 0.18, "doors": 4},
     {"wood": [TEA, WAL], "legs": [TEA, WAL]}, {"wood": TEA, "legs": TEA}, MOD + SCN, LM, "premium", 4900,
     "Mid-century low media unit in oiled teak: four doors with sculpted finger pulls, cable cut-outs in the back, on splayed tapered legs, {dims}.",
     "وحدة تلفزيون ميد سنشري واطية تيك مدهون زيت: 4 أبواب بمقابض محفورة، وفتحات أسلاك في الضهر، على رجول مسلوبة مايلة، {dims}.", mod="modern_family", clr=C(0.5))

# ================================================================== QUIET LUXURY (8)
proc("SOF-CRV-QLX-260", "sofa", "furniture", "Curved sofa, oatmeal boucle, walnut feet",
     "كنبة منحنية، بوكليه شوفاني، رجول جوز", "sofa_curved", {"W": 2.60, "R": 2.6},
     {"fabric": [BOAT, BCL, VTAU], "cushion": [BOAT, BCL, VTAU], "legs": [WAL, OAK]}, {"fabric": BOAT, "cushion": BOAT, "legs": WAL},
     WRM + MOD, LM, "luxury", 14800,
     "Curved three-seat sofa in oatmeal boucle: a continuous back and arm on a gentle arc, deep loose seat cushions, on low recessed walnut feet, {dims}.",
     "كنبة منحنية 3 مقاعد بوكليه شوفاني: ضهر ومساند حتة واحدة على قوس هادي، وخداديات قعدة سايبة عميقة، على رجول جوز واطية داخلة لجوه، {dims}.",
     mod="warm_living", clr=C(0.9), seats=3, seat_h=0.42)
proc("ARM-BRL-QLX-078", "armchair", "furniture", "Swivel barrel chair, taupe velvet, bronze base",
     "فوتيه برميل دوار، قطيفة توب، قاعدة برونز", "chair_barrel", {},
     {"fabric": [VTAU, BOAT, VIVR], "cushion": [VTAU, BOAT, VIVR], "metal": [BBZ, BLK]}, {"fabric": VTAU, "cushion": VTAU, "metal": BBZ},
     WRM + MOD, LM + BED, "premium", 5600,
     "Swivel barrel lounge chair in warm taupe velvet-look upholstery with a loose seat cushion, on a brushed-bronze disc base with a 360-degree swivel, {dims}.",
     "فوتيه برميل دوار قماش قطيفة توب دافي بخدادية قعدة سايبة، على قاعدة قرص برونز مطفي بتلف 360 درجة، {dims}.",
     mod="modern_bed", clr=C(0.6), seats=1, seat_h=0.42)
proc("CTB-TRV-QLX-100", "coffee_table", "furniture", "Round travertine coffee table with floating top",
     "ترابيزة قهوة ترافرتين مدورة بسطح طاير", "coffee_drum_split", {"Dm": 1.00, "H": 0.34, "top_t": 0.06, "base_r": 0.70},
     {"top": [TRV, MRB], "base": [TRV, MRB, WAL]}, {"top": TRV, "base": TRV}, WRM + MOD, LM, "luxury", 7900,
     "Round coffee table in honed, filled beige travertine: a 6 cm top over a drum base, the two parted by a recessed shadow gap. About 160 kg, {dims}.",
     "ترابيزة قهوة مدورة ترافرتين بيج مطفي معبي المسام: سطح 6 سم فوق قاعدة أسطوانية، وبينهم فاصل ضل داخل. حوالي 160 كجم، {dims}.", clr=C(0.45))
proc("STB-PED-QLX-045", "side_table", "furniture", "Travertine pedestal side table, waisted",
     "ترابيزة جنب ترافرتين على عمود مخصّر", "side_pedestal_flared", {},
     {"stone": [TRV, MRB, SWHT]}, {"stone": TRV}, WRM + MOD, LM + BED, "premium", 2900,
     "Side table turned from solid travertine, honed and filled: a waisted column between a flared base and a round top, about 45 kg, {dims}.",
     "ترابيزة جنب مخروطة من ترافرتين مصمت مطفي معبي المسام: عمود مخصّر بين قاعدة مفتوحة وسطح مدور، حوالي 45 كجم، {dims}.", clr=C(0.3))
proc("CNS-PIL-QLX-150", "console", "furniture", "Walnut pill console on two slab legs",
     "كونسول جوز كبسولة على رجلين لوح", "console_pill", {"W": 1.50},
     {"wood": [WAL, OAK]}, {"wood": WAL}, WRM + MOD, ENT + LIV, "premium", 4400,
     "Console in walnut veneer, satin lacquer: a pill-shaped top with fully rounded ends on two thick slab legs with rounded edges, {dims}.",
     "كونسول قشرة جوز لاكيه ساتان: سطح شكل كبسولة بأطراف مدورة على رجلين لوح تخان بحواف مدورة، {dims}.", mod="warm_living", vgrain=["wood"], clr=C(0.4))
proc("BED-CHN-QLX-180", "bed", "furniture", "Channel-tufted bed, taupe velvet, 180",
     "سرير بضهر مقسوم قنوات، قطيفة توب، 180", "bed_channel", {"mw": 1.80, "head_h": 1.25},
     {"fabric": [VTAU, BOAT, VIVR], "bedding": [FWHT], "cushion": [BOAT, VIVR, VTAU], "wood": [WAL, OAK]},
     {"fabric": VTAU, "bedding": FWHT, "cushion": BOAT, "wood": WAL}, WRM + MOD, BED, "luxury", 9800,
     "King bed (180 x 200 mattress) with a tall vertically channelled headboard and upholstered rails in warm taupe velvet-look fabric, on recessed walnut feet, {dims}.",
     "سرير كينج (مرتبة 180 × 200) بضهر عالي مقسوم قنوات طولية وجوانب منجدة قماش قطيفة توب دافي، على رجول جوز داخلة لجوه، {dims}.",
     mod="bedroom", clr=C(0.9, 0.0, 0.6, 0.6))
proc("POF-DRM-QLX-050", "pouf", "furniture", "Boucle drum pouf, oatmeal, bronze band",
     "بوف أسطواني بوكليه شوفاني، بشريط برونز", "pouf_drum", {"Dm": 0.50, "H": 0.42},
     {"fabric": [BOAT, BCL, VTAU], "metal": [BBZ, BRS]}, {"fabric": BOAT, "metal": BBZ}, WRM + MOD, LM + BED, "mid", 1350,
     "Drum pouf in oatmeal boucle with a brushed-bronze base band, firm foam, {dims}.",
     "بوف أسطواني بوكليه شوفاني بشريط قاعدة برونز مطفي، إسفنج متماسك، {dims}.", mod="entrance", seats=1, seat_h=0.42)
proc("TLP-TRV-QLX-058", "table_lamp", "lighting", "Travertine table lamp, linen drum shade",
     "أباجورة ترافرتين، أباجورة كتان أسطوانية", "lamp_travertine", {},
     {"stone": [TRV, MRB], "metal": [BBZ, BRS], "shade": [FWHT, OAT], "bulb": ["MAT-LGT-BLB-001"]},
     {"stone": TRV, "metal": BBZ, "shade": FWHT, "bulb": "MAT-LGT-BLB-001"}, WRM + MOD, LM + BED, "mid", 1250,
     "Table lamp: two stacked forms in honed travertine (a low disc and a squat urn), brushed-bronze stem and a 40 cm straight-sided off-white linen drum shade, E27, {dims}.",
     "أباجورة: شكلين ترافرتين مطفي فوق بعض (قرص واطي وزهرية قصيرة)، وساق برونز مطفي، وأباجورة أسطوانية كتان أوف وايت 40 سم، E27، {dims}.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "27-modern-substyles", "items": items}, open(os.path.join(HERE, "batch_27_modern_substyles.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
