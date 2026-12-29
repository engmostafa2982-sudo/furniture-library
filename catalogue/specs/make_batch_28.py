"""Writes batch_28_saudi_heritage.json: 40 pieces for the Saudi and Gulf heritage site styles that
were thinnest on the website's filter: Najdi (10), Asiri / Al-Qatt (8), AlUla (9), Bedouin Sadu (7)
and Emirati (6). Run: python3 -I catalogue/specs/make_batch_28.py
New builders are in tools/procedural/saudi_b28.py; the rest reuse earlier builders at a new size
and finish. All prices are estimates (price_est)."""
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
         clr=None, vgrain=None, mod="saudi_b28", fam="ARB", seats=None, seat_h=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr or C(), "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})



PLS, CLR, BRZ, GBK = "MAT-PLS-LIM-001", "MAT-GLS-CLR-001", "MAT-GLS-BRZ-001", "MAT-PNT-GBK-001"
TEA, BBZ, PLM, SDU, QAT, HJG = "MAT-WOD-TEA-068", "MAT-MET-BBZ-001", "MAT-PLM-WVN-001", "MAT-FAB-SDU-001", "MAT-PNT-QAT-001", "MAT-PNT-HJG-001"
SND, ALU, TRV, TER, CML, RST, FSND, RED, IND = ("MAT-STN-SND-001", "MAT-STN-ALU-001", "MAT-STN-TRV-009", "MAT-CER-TER-006", "MAT-FAB-CML-066",
                                           "MAT-FAB-RST-066", "MAT-FAB-SND-066", "MAT-FAB-RED-066", "MAT-FAB-IND-066")
TERF, LSDL, LCHC, BLB, MAH = "MAT-FAB-TER-085", "MAT-LEA-SDL-029", "MAT-LEA-CHC-029", "MAT-LGT-BLB-001", "MAT-WOD-MAH-066"
ARB = ["modern_arabic"]
LIV, MAJ, BED, OFF, ENT, DIN = ["living"], ["majlis"], ["master_bedroom"], ["home_office"], ["entrance"], ["dining"]
LM = MAJ + LIV

# ================================================================== NAJDI (10)
proc("CTB-TRI-NJD-120", "coffee_table", "furniture", "Najdi coffee table, walnut top on a plaster base pierced with triangles",
     "ترابيزة قهوة نجدية، سطح جوز على قاعدة جبس مخرمة مثلثات", "coffee_najdi", {},
     {"wood": [WAL, TEA, SMK], "plaster": [PLS, SLDN]}, {"wood": WAL, "plaster": PLS}, ARB, LM, "premium", 3400,
     "Najdi coffee table: a 4.5 cm walnut top on a lime-plaster-finished box base whose long faces are pierced by a row of five triangles, after the vents of Najdi mud walls, on a recessed plinth, {dims}.",
     "ترابيزة قهوة نجدية: سطح جوز 4.5 سم على قاعدة صندوق بتشطيب جبس جيري، وشها الطويل مخرم بصف من 5 مثلثات زي فتحات حيطان الطين النجدية، على قاعدة داخلة لجوه، {dims}.", clr=C(0.45))
proc("STB-NCH-NJD-042", "side_table", "furniture", "Najdi side table, plaster cube with a triangle-headed niche",
     "ترابيزة جنب نجدية، مكعب جبس بفتحة راسها مثلث", "side_najdi", {},
     {"wood": [WAL, TEA], "plaster": [PLS, SLDN]}, {"wood": WAL, "plaster": PLS}, ARB, LM + BED, "mid", 1450,
     "Najdi side table: a lime-plaster-finished cube with a deep niche through the front, its head a triangle, under a 3 cm walnut top, {dims}.",
     "ترابيزة جنب نجدية: مكعب بتشطيب جبس جيري بفتحة عميقة من قدام راسها مثلث، تحت سطح جوز 3 سم، {dims}.", clr=C(0.3))
proc("SBD-TRI-NJD-180", "sideboard", "furniture", "Najdi sideboard, walnut doors carved with triangles",
     "بوفيه نجدي، أبواب جوز محفور عليها مثلثات", "sideboard_najdi", {},
     {"wood": [WAL, TEA, SMK], "carve": [BRS, PLS, TERF], "plaster": [PLS]}, {"wood": WAL, "carve": BRS, "plaster": PLS}, ARB, DIN + MAJ + LIV, "premium", 6900,
     "Najdi sideboard in walnut: four doors, each carved with a column of three triangles inlaid in aged brass, a band of small plaster merlons along the top front edge, adjustable shelves, recessed plinth, {dims}.",
     "بوفيه نجدي جوز: 4 أبواب، كل باب محفور عليه عمود من 3 مثلثات مطعمة نحاس معتق، وشريط شرفات جبس صغيرة على الحرف اللي فوق، وأرفف بتتظبط، على قاعدة داخلة لجوه، {dims}.", clr=C(0.6))
proc("MIR-TRI-NJD-080", "mirror", "decor", "Najdi wall mirror, plaster frame with triangle crest",
     "مراية حيطة نجدية، فريم جبس بشرفات مثلثات", "mirror_najdi", {},
     {"plaster": [PLS, SLDN], "glass": [MIR]}, {"plaster": PLS, "glass": MIR}, ARB, ENT + MAJ + BED, "mid", 1650,
     "Najdi wall mirror: a 10 cm lime-plaster frame (cast GRG) with a crest of triangle merlons and small pierced triangles down each side, 5 mm silvered glass, {dims}.",
     "مراية حيطة نجدية: فريم جبس جيري 10 سم (GRG مصبوب) بشرفات مثلثات فوق ومثلثات صغيرة مخرمة على الجنبين، وزجاج مراية 5 مم، {dims}.")
proc("TVU-TRI-NJD-220", "tv_unit", "furniture", "Najdi low TV unit, plaster body, walnut doors with triangle vents",
     "وحدة تلفزيون نجدية واطية، جسم جبس وأبواب جوز بفتحات مثلثات", "tv_najdi", {},
     {"plaster": [PLS, SLDN], "wood": [WAL, TEA]}, {"plaster": PLS, "wood": WAL}, ARB, LM, "premium", 5800,
     "Najdi low TV unit with a built-in look: lime-plaster-finished body with an open centre bay, two walnut doors each pierced by a triangle vent, and triangle merlons along the back upstand, {dims}.",
     "وحدة تلفزيون نجدية واطية شكلها مبني: جسم بتشطيب جبس جيري بخانة مفتوحة في النص، وبابين جوز في كل باب فتحة مثلث، وشرفات مثلثات على الحرف اللي ورا، {dims}.", clr=C(0.5))
proc("WPN-TRI-NJD-120", "wall_panel", "architectural", "Najdi plaster wall panel with triangle bands, 120 x 240",
     "بانوه حيطة نجدي جبس بأشرطة مثلثات، 120 × 240", "wall_panel_najdi", {},
     {"plaster": [PLS, SLDN], "relief": [PLS, TERF, SLDN]}, {"plaster": PLS, "relief": PLS}, ARB, MAJ + LIV + ENT, "premium", 1950,
     "Najdi wall panel in glass-fibre reinforced gypsum (GRG), lime-plaster finish: three relief bands of triangles (one row up, one down) and a crest of merlons; screwed to a levelled wall and the joints plastered over; price per panel, {dims}.",
     "بانوه حيطة نجدي GRG بتشطيب جبس جيري: 3 أشرطة بارزة من المثلثات (صف لفوق وصف لتحت) وشرفات فوق؛ بيتركب بمسامير على حيطة متسوية والفواصل بتتلبس جبس؛ السعر للبانوه الواحد، {dims}.", mod="saudi_b28")
proc("BKC-NCH-NJD-100", "bookcase", "furniture", "Najdi plaster bookcase with triangle-headed niches",
     "مكتبة نجدية جبس بفتحات راسها مثلث", "bookcase_najdi", {},
     {"plaster": [PLS, SLDN], "wood": [WAL, TEA]}, {"plaster": PLS, "wood": WAL}, ARB, MAJ + LIV + OFF, "premium", 4200,
     "Najdi bookcase with a built-in look in GRG, lime-plaster finish: nine niches in three columns, each headed by a triangle, with walnut shelf boards and a merlon crest. Fix to the wall, {dims}.",
     "مكتبة نجدية شكلها مبني GRG بتشطيب جبس جيري: 9 فتحات في 3 عواميد، راس كل فتحة مثلث، بأرفف جوز وشرفات فوق. لازم تتثبت في الحيطة، {dims}.", clr=C(0.5))
proc("TLP-TRI-NJD-046", "table_lamp", "lighting", "Najdi plaster lantern, pierced triangles",
     "فانوس نجدي جبس بمثلثات مخرمة", "lantern_najdi", {},
     {"plaster": [PLS, SLDN, TERF], "glass": [GOP], "bulb": [BLB]}, {"plaster": PLS, "glass": GOP, "bulb": BLB}, ARB, LM + BED + ENT, "mid", 780,
     "Najdi table lantern: a square plaster body pierced on all four faces by stacked triangles, an opal glass core over an E14 lamp (LED, 2700 K), stepped cap, {dims}.",
     "فانوس نجدي للترابيزة: جسم جبس مربع مخرم على الـ4 وشوش بمثلثات فوق بعض، وجواه أسطوانة زجاج أوبال على لمبة E14 (LED، 2700 كلفن)، وغطا مدرج، {dims}.")
proc("BEN-TRI-NJD-140", "bench", "furniture", "Najdi bench, walnut seat on plaster ends pierced with triangles",
     "بنش نجدي، قعدة جوز على جوانب جبس مخرمة مثلثات", "bench_najdi", {},
     {"wood": [WAL, TEA], "plaster": [PLS, SLDN]}, {"wood": WAL, "plaster": PLS}, ARB, ENT + MAJ + DIN, "premium", 2900,
     "Najdi bench: a 5 cm solid walnut seat on two lime-plaster-finished end slabs, each pierced with three stacked triangles, joined by a walnut stretcher. Seats two to three, {dims}.",
     "بنش نجدي: قعدة جوز مصمت 5 سم على جنبين بتشطيب جبس جيري، كل جنب مخرم بـ3 مثلثات فوق بعض، ومربوطين بعارضة جوز. بيقعد 2 لـ3، {dims}.", clr=C(0.5), seats=2, seat_h=0.46)
proc("MJL-ERT-NJD-300", "majlis_seating", "furniture", "Najdi floor majlis, camel on a plaster plinth, Sadu cushions",
     "جلسة أرضية نجدية، جملي على قاعدة جبس، مساند سدو", "majlis", {"W": 3.00},
     {"base": [PLS, WAL], "fabric": [CML, FSND, RST], "cushion": [SDU, RST, TERF]}, {"base": PLS, "fabric": CML, "cushion": SDU}, ARB, MAJ, "premium", 6800,
     "Najdi floor majlis section, 3 m: a low plaster-finished plinth with a firm camel-coloured seat mattress and back cushions in Sadu-style red, black and white wool weave, {dims}.",
     "جلسة مجلس أرضية نجدية 3 متر: قاعدة واطية بتشطيب جبس عليها مرتبة قعدة متماسكة لون جملي ومساند ضهر قماش سدو صوف أحمر وأسود وأبيض، {dims}.",
     mod="arabic", clr=C(0.9), seats=3, seat_h=0.30)

# ================================================================== ASIRI / AL-QATT (8)
proc("CTB-QAT-ASR-090", "coffee_table", "furniture", "Asiri round coffee table, Al-Qatt painted band",
     "ترابيزة قهوة عسيرية مدورة، شريط قط عسيري", "coffee_qatt", {},
     {"wood": [TEA, WAL], "plaster": [PLS], "panel": [QAT]}, {"wood": TEA, "plaster": PLS, "panel": QAT}, ARB, LM, "premium", 3200,
     "Asiri coffee table: a whitewashed plaster drum ringed by a hand-painted Al-Qatt band (red, yellow, green and blue), under a 4 cm oiled teak top, {dims}.",
     "ترابيزة قهوة عسيرية: أسطوانة جبس مبيضة حواليها شريط قط عسيري مرسوم باليد (أحمر وأصفر وأخضر وأزرق)، تحت سطح تيك مدهون زيت 4 سم، {dims}.", clr=C(0.45))
proc("STB-QAT-ASR-040", "side_table", "furniture", "Asiri side table, Al-Qatt panels on four faces",
     "ترابيزة جنب عسيرية، لوحات قط على الـ4 وشوش", "side_qatt", {},
     {"wood": [TEA, WAL], "plaster": [PLS], "panel": [QAT]}, {"wood": TEA, "plaster": PLS, "panel": QAT}, ARB, LM + BED, "mid", 1350,
     "Asiri side table: a whitewashed plaster cube with a hand-painted Al-Qatt panel inside a white margin on each face, teak top, {dims}.",
     "ترابيزة جنب عسيرية: مكعب جبس مبيض، على كل وش لوحة قط عسيري مرسومة باليد جوه برواز أبيض، وسطح تيك، {dims}.", clr=C(0.3))
proc("CNS-QAT-ASR-130", "console", "furniture", "Asiri console, Al-Qatt painted apron and triangle crest",
     "كونسول عسيري، مريلة قط مرسومة وشرفات مثلثات", "console_qatt", {},
     {"wood": [TEA, WAL], "panel": [QAT], "plaster": [PLS]}, {"wood": TEA, "panel": QAT, "plaster": PLS}, ARB, ENT + MAJ, "premium", 3800,
     "Asiri console: whitewashed timber legs and a deep apron hand-painted with Al-Qatt bands on the front and sides, a teak top and a low back rail of triangle merlons, {dims}.",
     "كونسول عسيري: رجول ومريلة خشب مبيضة، المريلة مرسوم عليها قط عسيري قدام وعلى الجنبين، وسطح تيك، وحرف واطي من ورا بشرفات مثلثات، {dims}.", clr=C(0.4))
proc("MIR-QAT-ASR-070", "mirror", "decor", "Asiri wall mirror, Al-Qatt painted frame",
     "مراية حيطة عسيرية، فريم مرسوم قط", "mirror_qatt", {},
     {"panel": [QAT], "plaster": [PLS], "glass": [MIR]}, {"panel": QAT, "plaster": PLS, "glass": MIR}, ARB, ENT + MAJ + BED, "mid", 1550,
     "Asiri wall mirror: a 12 cm frame hand-painted all round with Al-Qatt bands, a white plaster inner fillet and a triangle crest, 5 mm silvered glass, {dims}.",
     "مراية حيطة عسيرية: فريم 12 سم مرسوم عليه قط عسيري من كل ناحية، وحرف جبس أبيض من جوه، وشرفات مثلثات فوق، وزجاج مراية 5 مم، {dims}.")
proc("HBD-QAT-ASR-190", "headboard", "furniture", "Asiri wall headboard, Al-Qatt band and triangle crest",
     "ضهر سرير عسيري على الحيطة، شريط قط وشرفات مثلثات", "headboard_qatt", {},
     {"plaster": [PLS], "panel": [QAT]}, {"plaster": PLS, "panel": QAT}, ARB, BED, "premium", 3600,
     "Asiri wall-mounted headboard for a 160 to 180 cm bed: whitewashed plaster panel (GRG) with a 30 cm hand-painted Al-Qatt band across the middle and a crest of triangle merlons, {dims}.",
     "ضهر سرير عسيري بيتركب على الحيطة لسرير 160 لـ180 سم: لوح جبس مبيض (GRG) بشريط قط عسيري مرسوم باليد عرضه 30 سم في النص وشرفات مثلثات فوق، {dims}.")
proc("NST-QAT-ASR-048", "nightstand", "furniture", "Asiri bedside, plaster with Al-Qatt drawer front",
     "كومودينو عسيري، جبس بوش درج مرسوم قط", "nightstand_qatt", {},
     {"plaster": [PLS], "panel": [QAT], "metal": [BLK, BRS]}, {"plaster": PLS, "panel": QAT, "metal": BLK}, ARB, BED, "mid", 1450,
     "Asiri bedside: a whitewashed box on a plinth with one drawer whose front is hand-painted with Al-Qatt bands, a black iron ring pull and an open shelf below, {dims}.",
     "كومودينو عسيري: صندوق مبيض على قاعدة بدرج واحد وشه مرسوم عليه قط عسيري، ومسكة حلقة حديد سودا، ورف مفتوح تحت، {dims}.", clr=C(0.4))
proc("BEN-QAT-ASR-160", "bench", "furniture", "Asiri built-look bench, Al-Qatt band and seat cushion",
     "بنش عسيري شكله مبني، شريط قط وخدادية قعدة", "bench_qatt", {},
     {"plaster": [PLS], "panel": [QAT], "cushion": [RED, TERF, CML]}, {"plaster": PLS, "panel": QAT, "cushion": RED}, ARB, ENT + MAJ, "premium", 3100,
     "Asiri bench with a built-in look: a whitewashed plaster plinth (GRG over a timber frame) with a hand-painted Al-Qatt band along the front and a 10 cm welted seat cushion in red. Seats three, {dims}.",
     "بنش عسيري شكله مبني: قاعدة جبس مبيضة (GRG على شاسيه خشب) بشريط قط عسيري مرسوم قدام، وخدادية قعدة حمرا بكرانيش 10 سم. بيقعد 3، {dims}.", clr=C(0.5), seats=3, seat_h=0.45)
proc("VAS-QAT-ASR-050", "vase", "decor", "Three Asiri earthenware pots with Al-Qatt bands",
     "3 جرار فخار عسيرية بأشرطة قط", "vases_qatt", {},
     {"clay": [PLS, TER], "panel": [QAT]}, {"clay": PLS, "panel": QAT}, ARB, LM + ENT, "budget", 480,
     "Three earthenware pots, whitewashed, each hand-painted with an Al-Qatt band round the belly, {dims}.",
     "3 جرار فخار مبيضة، كل واحدة مرسوم حوالين بطنها شريط قط عسيري، {dims}.")

# ================================================================== ALULA (9)
proc("DTB-SND-ULA-220", "dining_table", "furniture", "AlUla sandstone dining table on two tapered slab legs",
     "ترابيزة سفرة العلا حجر رملي على رجلين لوح مسلوبين", "table_concrete_monolith", {},
     {"concrete": [ALU, SND, TRV]}, {"concrete": ALU}, ARB, DIN, "luxury", 16500,
     "Eight-seat dining table in honed sand-ochre sandstone: a 6 cm top on two 14 cm slab legs tapering from 80 cm to 60 cm, sealed against stains. Delivered in three pieces, about 330 kg, {dims}.",
     "ترابيزة سفرة 8 أفراد حجر رملي لون رملي مغرة مطفي: سطح 6 سم على رجلين لوح 14 سم مسلوبين من 80 لـ60 سم، معزولة ضد البقع. بتتسلم 3 قطع، حوالي 330 كجم، {dims}.", mod="modern_b27", clr=C(0.9, 0.9, 0.6, 0.6))
proc("CNS-SND-ULA-160", "console", "furniture", "AlUla red sandstone console, slab on two blocks",
     "كونسول العلا حجر رملي أحمر، لوح على بلوكين", "console_slab", {},
     {"concrete": [SND, ALU]}, {"concrete": SND}, ARB, ENT + MAJ, "luxury", 7800,
     "Console in honed red desert sandstone: an 8 cm top slab on two solid end blocks set 12 cm in, a 1 cm shadow gap between them, about 160 kg. Fix to the wall where children are about, {dims}.",
     "كونسول حجر رملي صحراوي أحمر مطفي: لوح 8 سم على بلوكين مصمتين في الأطراف داخلين 12 سم، وبينهم فاصل ضل 1 سم، حوالي 160 كجم. يتثبت في الحيطة لو فيه أطفال، {dims}.", mod="modern_b27", clr=C(0.45))
proc("BEN-SND-ULA-160", "bench", "furniture", "AlUla sandstone bench with a teak seat board",
     "بنش العلا حجر رملي بلوح قعدة تيك", "bench_concrete", {},
     {"concrete": [ALU, SND], "wood": [TEA, WAL]}, {"concrete": ALU, "wood": TEA}, ARB, ENT + MAJ + DIN, "premium", 5200,
     "Bench: a sand-ochre sandstone body with two end walls and a deep span, topped with a 4 cm oiled teak seat board. Seats three, {dims}.",
     "بنش: جسم حجر رملي لون رملي مغرة بحيطتين في الأطراف وكوبري عريض، وفوقه لوح قعدة تيك مدهون زيت 4 سم. بيقعد 3، {dims}.", mod="modern_b27", clr=C(0.5), seats=3, seat_h=0.45)
proc("STB-SND-ULA-045", "side_table", "furniture", "AlUla sandstone drum side table with a slot",
     "ترابيزة جنب العلا أسطوانة حجر رملي بفتحة", "side_drum_void", {},
     {"concrete": [SND, ALU]}, {"concrete": SND}, ARB, LM + BED, "premium", 2600,
     "Side table turned from red desert sandstone, honed: a 45 cm drum with a deep horizontal slot through the front, about 70 kg, {dims}.",
     "ترابيزة جنب مخروطة من حجر رملي صحراوي أحمر مطفي: أسطوانة 45 سم بفتحة أفقية عميقة من قدام، حوالي 70 كجم، {dims}.", mod="modern_b27", clr=C(0.3))
proc("WPN-SND-ULA-120", "wall_panel", "architectural", "AlUla fluted sandstone wall cladding, 120 x 240",
     "تكسية حيطة العلا حجر رملي مضلع، 120 × 240", "wall_panel_fluted", {},
     {"panel": [ALU, SND]}, {"panel": ALU}, ARB, MAJ + LIV + ENT, "luxury", 3900,
     "Wall cladding in honed sand-ochre sandstone: a backing slab with close-set reeds (3 cm pitch), set in adhesive on a levelled wall; price per 1.2 x 2.4 m panel, {dims}.",
     "تكسية حيطة حجر رملي لون رملي مغرة مطفي: لوح ضهر عليه أضلاع قريبة (كل 3 سم)، بيتركب بلاصق على حيطة متسوية؛ السعر للبانوه 1.2 × 2.4 متر، {dims}.", mod="modern_b26")
proc("TLP-PLM-ULA-056", "table_lamp", "lighting", "AlUla table lamp, sandstone urn, palm-weave shade",
     "أباجورة العلا، قاعدة حجر رملي وأباجورة خوص", "lamp_palm", {},
     {"stone": [SND, ALU], "fibre": [PLM], "metal": [BRS, BBZ], "bulb": [BLB]}, {"stone": SND, "fibre": PLM, "metal": BRS, "bulb": BLB}, ARB, LM + BED, "mid", 1150,
     "Table lamp: a squat turned sandstone urn base, aged-brass stem and a 44 cm dome shade of plaited palm leaf (khoos) with dyed bands, E27, {dims}.",
     "أباجورة: قاعدة زهرية حجر رملي مخروطة قصيرة، وساق نحاس معتق، وأباجورة قبة 44 سم خوص مضفور بأشرطة ملونة، E27، {dims}.")
proc("PND-PLM-ULA-060", "pendant", "lighting", "Palm-weave dome pendant, timber rim",
     "نجفة قبة خوص، بحرف خشب", "pendant_palm", {},
     {"fibre": [PLM], "wood": [TEA, WAL], "base": [BRS, BLK], "bulb": [BLB]}, {"fibre": PLM, "wood": TEA, "base": BRS, "bulb": BLB}, ARB, DIN + MAJ + LIV, "mid", 1050,
     "Pendant: a 60 cm dome of plaited palm leaf (khoos) with dyed bands on a teak rim and crown, E27, braided cord and aged-brass canopy; drop cut on site, {dims}.",
     "نجفة: قبة 60 سم خوص مضفور بأشرطة ملونة على حرف وتاج تيك، E27، بسلك مضفور وقاعدة سقف نحاس معتق؛ الطول بيتظبط في الموقع، {dims}.")
proc("DEC-JAR-ULA-078", "decor_object", "decor", "Terracotta water jar in a timber stand",
     "زير فخار في حامل خشب", "jar_stand", {},
     {"clay": [TER], "wood": [TEA, WAL]}, {"clay": TER, "wood": TEA}, ARB, MAJ + ENT, "mid", 950,
     "Decorative water jar (zir type) in unglazed terracotta, 38 cm across, standing in a low four-legged teak stand, {dims}.",
     "زير ديكور فخار غير مزجج قطره 38 سم، واقف في حامل تيك واطي بـ4 رجول، {dims}.")
proc("SCU-RCK-ULA-041", "sculpture", "decor", "AlUla stacked sandstone rock sculpture",
     "مجسم صخور العلا حجر رملي متراص", "sculpture_rock", {},
     {"stone": [SND, ALU]}, {"stone": SND}, ARB, LM + ENT + OFF, "mid", 690,
     "Table sculpture: three eroded red sandstone slabs stacked off-centre, after the region's wind-cut rock forms, bonded, felt base, {dims}.",
     "مجسم ديكور: 3 ألواح حجر رملي أحمر شكلها متآكل، متراصة فوق بعض مش في النص، زي صخور المنطقة اللي نحتها الهوا، متلزقة، وتحتها لباد، {dims}.")

# ================================================================== BEDOUIN SADU (7)
proc("FLC-JLS-BDW-060", "floor_chair", "furniture", "Bedouin floor chair (jalsa), Sadu seat and back",
     "جلسة أرضية بدوية بضهر، قعدة وضهر سدو", "floor_chair", {},
     {"wood": [WAL, TEA], "fabric": [SDU, RST, CML]}, {"wood": WAL, "fabric": SDU}, ARB, MAJ + LIV, "mid", 1450,
     "Bedouin floor chair (jalsa): a low walnut frame holding a 12 cm seat pad and a padded back raked for lounging, both in Sadu-style red, black and white wool weave, {dims}.",
     "جلسة أرضية بدوية بضهر: فريم جوز واطي شايل مرتبة قعدة 12 سم وضهر منجد مايل للاسترخاء، الاتنين قماش سدو صوف أحمر وأسود وأبيض، {dims}.", clr=C(0.5), seats=1, seat_h=0.17)
proc("CTB-TBL-BDW-070", "coffee_table", "furniture", "Bedouin low round tabla, turned walnut, brass band",
     "طبلية بدوية مدورة واطية، جوز مخروط بشريط نحاس", "tabla", {},
     {"wood": [WAL, TEA], "metal": [BRS, BBZ]}, {"wood": WAL, "metal": BRS}, ARB, MAJ, "mid", 1250,
     "Low round coffee table (tabla) for floor seating: a 70 cm turned walnut top with a raised rim and an aged-brass band, on six short turned legs, 30 cm high, {dims}.",
     "طبلية مدورة واطية للجلسة الأرضية: سطح جوز مخروط 70 سم بحرف مرفوع وشريط نحاس معتق، على 6 رجول قصيرة مخروطة، ارتفاعها 30 سم، {dims}.", clr=C(0.4))
proc("STL-SHD-BDW-056", "stool", "furniture", "Camel-saddle stool (shdad), walnut and saddle leather",
     "كرسي شداد على شكل سرج الجمل، جوز وجلد سرج", "stool_shdad", {},
     {"wood": [WAL, TEA], "leather": [LSDL, LCHC]}, {"wood": WAL, "leather": LSDL}, ARB, MAJ + LIV + ENT, "mid", 1650,
     "Stool after the Bedouin camel saddle (shdad): crossed solid-walnut pommels front and back with turned knobs, side bars, and a slung saddle-leather seat, {dims}.",
     "كرسي على شكل الشداد (سرج الجمل البدوي): قوايم جوز مصمت متقاطعة قدام وورا براس مخروطة، وعوارض جنب، وقعدة جلد سرج متعلقة، {dims}.", seats=1, seat_h=0.42)
proc("POF-SDU-BDW-055", "pouf", "furniture", "Round pouf in Sadu weave",
     "بوف مدور قماش سدو", "pouf_round", {},
     {"leather": [SDU, LSDL]}, {"leather": SDU}, ARB, MAJ + LIV, "mid", 890,
     "Round pouf in Sadu-style red, black and white wool weave, eight stitched gores over a firm filling, {dims}.",
     "بوف مدور قماش سدو صوف أحمر وأسود وأبيض، 8 شرايح مخيطة على حشو متماسك، {dims}.", mod="arabic", seats=1, seat_h=0.40)
proc("BEN-SDU-BDW-140", "bench", "furniture", "Upholstered bench, Sadu weave on walnut legs",
     "بنش منجد قماش سدو على رجول جوز", "bench_upholstered", {},
     {"fabric": [SDU, RST, CML], "frame": [WAL, TEA]}, {"fabric": SDU, "frame": WAL}, ARB, ENT + BED + MAJ, "mid", 2300,
     "Upholstered bench in Sadu-style red, black and white wool weave on solid walnut legs. Seats two, {dims}.",
     "بنش منجد قماش سدو صوف أحمر وأسود وأبيض على رجول جوز مصمت. بيقعد 2، {dims}.", mod="bedroom", clr=C(0.5), seats=2, seat_h=0.46)
proc("THR-SDU-BDW-050", "throw", "textiles", "Folded Sadu wool throw",
     "شال سدو صوف مطبق", "throw_plain", {},
     {"fabric": [SDU]}, {"fabric": SDU}, ARB, MAJ + LIV + BED, "mid", 520,
     "Throw in Sadu-style red, black and white wool weave, 130 x 170 cm, folded in eight, {dims}.",
     "شال قماش سدو صوف أحمر وأسود وأبيض، 130 × 170 سم، مطبق 8 طيات، {dims}.", mod="modern_b25")
proc("STB-TRY-BDW-070", "tray_table", "furniture", "Coffee service tray table, brass tray on walnut stand",
     "ترابيزة صينية قهوة، صينية نحاس على حامل جوز", "tray_table", {},
     {"metal": [BRS, BBZ], "frame": [WAL, TEA]}, {"metal": BRS, "frame": WAL}, ARB, MAJ, "mid", 1150,
     "Tray table for the Arabic coffee service: a 70 cm aged-brass tray with a raised rim on a folding walnut stand, the tray lifts off, {dims}.",
     "ترابيزة صينية لتقديم القهوة العربي: صينية نحاس معتق 70 سم بحرف مرفوع على حامل جوز بيتطبق، والصينية بتتشال، {dims}.", mod="arabic")

# ================================================================== EMIRATI (6)
proc("STB-BRJ-EMR-038", "side_table", "furniture", "Emirati barjeel side table, plaster with louvred vents",
     "ترابيزة جنب إماراتية برجيل، جبس بفتحات شيش", "side_barjeel", {},
     {"plaster": [PLS, SLDN], "wood": [TEA, OAK]}, {"plaster": PLS, "wood": TEA}, ARB, LM + BED, "mid", 1550,
     "Side table after the Emirati barjeel (wind tower): a plaster-finished square shaft opened on all four sides by tall vents of teak slats, under a stepped cap that forms the top, {dims}.",
     "ترابيزة جنب على شكل البرجيل الإماراتي (برج الهوا): عمود مربع بتشطيب جبس مفتوح من الـ4 نواحي بفتحات طويلة بشرايح تيك، تحت غطا مدرج هو السطح، {dims}.", clr=C(0.3))
proc("MIR-ARS-EMR-070", "mirror", "decor", "Emirati arish mirror, teak frame and palm ribs",
     "مراية عريش إماراتية، فريم تيك وجريد نخل", "mirror_arish", {},
     {"wood": [TEA, OAK], "fibre": [PLM], "glass": [MIR]}, {"wood": TEA, "fibre": PLM, "glass": MIR}, ARB, ENT + MAJ, "mid", 1450,
     "Wall mirror framed in arish: a teak frame filled with close-set palm-rib rods bound by woven palm bands, a 5 mm silvered glass in the middle, {dims}.",
     "مراية بفريم عريش: فريم تيك مليان جريد نخل قريب من بعض مربوط بأشرطة خوص، وفي النص زجاج مراية 5 مم، {dims}.")
proc("CAB-BRJ-EMR-090", "cabinet", "furniture", "Emirati barjeel tall cabinet, louvred head over teak doors",
     "دولاب إماراتي طويل برجيل، راس شيش فوق أبواب تيك", "cabinet_barjeel", {},
     {"plaster": [PLS, SLDN], "wood": [TEA, OAK]}, {"plaster": PLS, "wood": TEA}, ARB, MAJ + LIV + DIN, "premium", 6400,
     "Tall cabinet after the barjeel: a plaster-finished carcass with two framed teak doors below and a louvred head of teak slats above them over an open shelf, stepped parapet. Fix to the wall, {dims}.",
     "دولاب طويل على شكل البرجيل: جسم بتشطيب جبس ببابين تيك مبروزين تحت، وفوقهم راس شيش بشرايح تيك قدام رف مفتوح، وشرفات مدرجة. لازم يتثبت في الحيطة، {dims}.", clr=C(0.6))
proc("PND-BRJ-EMR-028", "pendant", "lighting", "Emirati barjeel pendant, teak louvres, opal core",
     "نجفة إماراتية برجيل، شيش تيك وقلب أوبال", "pendant_barjeel", {},
     {"wood": [TEA, OAK], "glass": [GOP], "base": [BRS, BLK], "bulb": [BLB]}, {"wood": TEA, "glass": GOP, "base": BRS, "bulb": BLB}, ARB, MAJ + DIN + ENT, "mid", 1250,
     "Pendant after the barjeel: a square teak lantern with louvres on four faces around an opal glass core, stepped top, E27 on a braided cord to an aged-brass canopy, {dims}.",
     "نجفة على شكل البرجيل: فانوس تيك مربع بشيش على الـ4 وشوش حوالين قلب زجاج أوبال، وراس مدرجة، E27 على سلك مضفور لقاعدة سقف نحاس معتق، {dims}.")
proc("CTB-ARS-EMR-120", "coffee_table", "furniture", "Emirati arish coffee table, palm ribs under glass",
     "ترابيزة قهوة إماراتية عريش، جريد نخل تحت زجاج", "coffee_arish", {},
     {"wood": [TEA, OAK], "fibre": [PLM], "glass": [CLR]}, {"wood": TEA, "fibre": PLM, "glass": CLR}, ARB, LM, "premium", 3600,
     "Coffee table: a teak frame on square legs holding a field of close-set palm ribs bound by woven bands, under a 10 mm clear tempered glass top, {dims}.",
     "ترابيزة قهوة: فريم تيك على رجول مربعة شايل جريد نخل قريب من بعض مربوط بأشرطة خوص، تحت سطح زجاج سيكوريت شفاف 10 مم، {dims}.", clr=C(0.45))
proc("TLP-PLM-EMR-056", "table_lamp", "lighting", "Emirati table lamp, teak urn, palm-weave shade",
     "أباجورة إماراتية، قاعدة تيك وأباجورة خوص", "lamp_palm", {"base": "wood"},
     {"wood": [TEA, OAK], "fibre": [PLM], "metal": [BRS, BBZ], "bulb": [BLB]}, {"wood": TEA, "fibre": PLM, "metal": BBZ, "bulb": BLB}, ARB, LM + BED, "mid", 990,
     "Table lamp: a squat turned teak urn base, brushed-bronze stem and a 44 cm dome shade of plaited palm leaf (khoos), E27, {dims}.",
     "أباجورة: قاعدة زهرية تيك مخروطة قصيرة، وساق برونز مطفي، وأباجورة قبة 44 سم خوص مضفور، E27، {dims}.")

for it in items: it["form_family"] = it["code"].split("-")[2]
assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "28-saudi-heritage", "items": items}, open(os.path.join(HERE, "batch_28_saudi_heritage.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
