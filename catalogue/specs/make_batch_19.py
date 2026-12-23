"""Writes batch_19_modern_family.json (the modern family: pure modern, minimal, modern luxury,
design schools; 40 items). Kept as a script so the spec stays readable; run:
python3 -I catalogue/specs/make_batch_19.py
All 40 are procedural designs (owned): tools/procedural/modern_family.py (new) plus re-sized /
re-finished builders from kids.py, entrance.py, arabic.py, bedroom.py, classic_bed.py,
scandi_office.py and sofa_straight.py. The batch closes the pure-modern gaps (majlis service,
entrance, children's room) and adds the signature pieces of the website's modern-family styles
(mid-century, Bauhaus, brutalist, futuristic, monochrome, hotel luxe, quiet luxury). The
mid-century, Bauhaus and brutalist designs are original, not copies of named products.
`{dims}` in a spec text is filled from the built item's meta.json (W x D x H in mm)."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SMK, WAL, OAK, TEA, WOK = "MAT-WOD-SMK-068", "MAT-WOD-WAL-066", "MAT-WOD-OAK-068", "MAT-WOD-TEA-068", "MAT-WOD-WOK-068"
BLK, MBK, SST, CHRM, BRS = "MAT-MET-BLK-046", "MAT-MET-MBK-001", "MAT-MET-SST-001", "MAT-MET-CHR-001", "MAT-MET-BRS-007"
PWH, GRG, PCH, PBK = "MAT-PNT-WHT-001", "MAT-PNT-GRG-001", "MAT-PNT-CHR-001", "MAT-PNT-BLK-001"
GWH, GBK, CON = "MAT-PNT-GWH-001", "MAT-PNT-GBK-001", "MAT-CON-GRY-001"
CHF, STN, FOG, WHF, OAT, LIN, MUS, SGE, CML, RST = ("MAT-FAB-CHR-066", "MAT-FAB-STN-066", "MAT-FAB-FOG-066", "MAT-FAB-WHT-066", "MAT-FAB-OAT-066",
                                                  "MAT-FAB-LIN-066", "MAT-FAB-MUS-066", "MAT-FAB-SGE-066", "MAT-FAB-CML-066", "MAT-FAB-RST-066")
TAU, CHP, IVV = "MAT-FAB-TAU-084", "MAT-FAB-CHP-084", "MAT-FAB-IVR-084"
LBK, LTN = "MAT-LEA-BLK-029", "MAT-LEA-TAN-029"
FEL, FELC = "MAT-FEL-GRY-001", "MAT-FEL-CHR-001"
GCL, GOP, GBZ, BLB = "MAT-GLS-CLR-001", "MAT-GLS-OPL-001", "MAT-GLS-BRZ-001", "MAT-LGT-BLB-001"
CER, SLT, WMB, PAP = "MAT-CER-WHT-001", "MAT-SLD-SLT-001", "MAT-STN-WHT-021", "MAT-PAP-RIC-001"
MNC, MNP, MNA, LNA = "MAT-TEX-MNC-001", "MAT-ART-MNP-001", "MAT-ART-MNA-002", "MAT-ART-LIN-001"
MOD = ["modern"]; WRM = ["warm_contemporary"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, vgrain=None, mod="modern_family", thumb=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    extra = {"thumb": thumb} if thumb else {}
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d), **extra})


def seated(code, seats, sh):
    items[-1]["seats"] = seats; items[-1]["seat_height"] = sh


KIDS = ["children_bedroom"]
# ================================================================== PURE MODERN: majlis service
proc("DEC-MBK-MOD-013", "incense_burner", "decor", "MOD", "Modern incense burner, smoked oak with black metal dome lid",
     "مبخرة مودرن، بلوط مدخن مع غطا قبة معدن أسود", "mabkhara_modern", {},
     {"body": [SMK, CON, WAL], "metal": [MBK, SST, BRS]}, {"body": SMK, "metal": MBK}, MOD, ["majlis", "living", "entrance"], "mid", 380, C(),
     "Turned smoked-oak cylinder body with a spun-steel charcoal bowl and a pierced domed lid in matte black, {dims}. For bakhoor and charcoal; the bowl lifts out for cleaning.",
     "جسم أسطواني من البلوط المدخن مخروط، وطاسة فحم من الستانلس، وغطا قبة مخرّم أسود مطفي، {dims}. للبخور والفحم، والطاسة بتطلع عشان التنظيف.", vgrain=["body"])
proc("DEC-DLH-MOD-028", "coffee_pot", "decor", "MOD", "Modern dallah, brushed steel with smoked oak handle",
     "دلة مودرن، ستانلس مصنفر بيد بلوط مدخن", "dallah_modern", {},
     {"metal": [SST, MBK, BRS], "handle": [SMK, WAL, LBK]}, {"metal": SST, "handle": SMK}, MOD, ["majlis", "living", "dining"], "mid", 650, C(),
     "Arabic coffee pot reduced to clean lines: spun brushed-steel body, long beak spout, stepped lid and finial, smoked-oak loop handle, about 1 litre, {dims}.",
     "دلة قهوة عربي بخطوط نضيفة: جسم ستانلس مصنفر، وبزبوز طويل، وغطا متدرج، ويد حلقة من البلوط المدخن، حوالي لتر، {dims}.")
proc("DEC-CFS-MOD-050", "tableware", "decor", "MOD", "Majlis coffee service: tray, six finjan cups and flask",
     "طقم قهوة مجلس: صينية وست فناجين وترمس", "coffee_set_tray", {},
     {"tray": [SMK, PCH, WAL], "ceramic": [CER, SLT], "metal": [MBK, SST]}, {"tray": SMK, "ceramic": CER, "metal": MBK}, MOD, ["majlis", "living"], "mid", 520, C(),
     "Rimmed smoked-oak tray, six handleless porcelain finjan cups and a 1 litre matte-black vacuum flask with a white cap, {dims} overall.",
     "صينية بلوط مدخن بحافة، وست فناجين بورسلين من غير يد، وترمس لتر أسود مطفي بغطا أبيض، {dims} المقاس الكلي.")
proc("CUS-FLR-MOD-060", "floor_cushion", "textiles", "MOD", "Floor cushion, charcoal wool-look, 60 x 60 cm",
     "مسند أرضي، صوف فحمي، 60 × 60 سم", "floor_cushion", {"S": 0.60, "T": 0.16},
     {"fabric": [CHF, STN, LBK]}, {"fabric": CHF}, MOD, ["majlis", "living"], "economy", 420, C(),
     "Welted square floor cushion with a centre tuft, charcoal wool-look upholstery, foam and fibre fill, {dims}.",
     "مسند أرضي مربع ببايبينج وزرار في النص، قماش فحمي بملمس الصوف، حشو إسفنج وفايبر، {dims}.", mod="arabic")
# ================================================================== PURE MODERN: entrance
proc("CNS-SLD-MOD-140", "console", "furniture", "MOD", "Smoked oak console on black steel sled frames, 140 cm",
     "كونسول بلوط مدخن على قواعد حديد أسود، 140 سم", "console_sled", {},
     {"wood": [SMK, WAL, OAK], "metal": [BLK]}, {"wood": SMK, "metal": BLK}, MOD, ["entrance", "living"], "mid", 2800, C(0.6),
     "40 mm smoked-oak veneer top and a low shelf on two black powder-coated square-tube sled frames joined by a rear stretcher, {dims}.",
     "سطح بلوط مدخن 40 مم ورف تحتاني على قاعدتين من مواسير حديد مربعة مدهونة أسود ومربوطين بعارضة خلفية، {dims}.")
proc("SHC-FLS-MOD-100", "shoe_cabinet", "furniture", "MOD", "Slim handleless shoe cabinet, charcoal lacquer, 100 cm",
     "جزامة رفيعة من غير مقابض، لاكيه فحمي، 100 سم", "shoe_cabinet_flush", {},
     {"body": [PCH, GRG, PWH, SMK], "drawer": [PCH, GRG, PWH, SMK], "handle": [MBK, PCH, SMK]}, {"body": PCH, "drawer": PCH, "handle": MBK}, MOD, ["entrance"], "mid", 2400, C(0.5),
     "25 cm deep wall-fixed shoe cabinet with three handleless tilt-out compartments for about 18 pairs, charcoal matt lacquer, routed black finger pulls, recessed plinth, {dims}.",
     "جزامة عمق 25 سم بتتثبت في الحيطة، بتلات أدراج قلابة من غير مقابض تشيل حوالي 18 جوز، لاكيه فحمي مطفي، ومجرى صوابع أسود، وقاعدة داخلة لجوه، {dims}.")
proc("CST-FRM-MOD-060", "coat_stand", "furniture", "MOD", "Black steel hall rack with oak shoe shelf, 60 cm",
     "علاقة مدخل حديد أسود برف أحذية بلوط، 60 سم", "coat_stand_frame", {"W": 0.60, "D": 0.36},
     {"metal": [BLK], "wood": [SMK, OAK]}, {"metal": BLK, "wood": SMK}, MOD, ["entrance", "master_bedroom"], "economy", 1350, C(0.6),
     "Free-standing black steel frame with a hanging rail, three hooks, a top shelf and a slatted smoked-oak shoe shelf, {dims}.",
     "إطار حديد أسود قايم لوحده، فيه ماسورة تعليق وتلات شماعات ورف فوق ورف أحذية شرايح بلوط مدخن، {dims}.")
# ================================================================== PURE MODERN: children's bedroom
proc("BED-SGL-MOD-090", "bed", "furniture", "MOD", "Single bed, greige lacquer, 90 x 190 cm mattress",
     "سرير مفرد، لاكيه رمادي بيج، مرتبة 90 × 190 سم", "bed_single", {},
     {"wood": [GRG, PCH, PWH, SMK], "bedding": [STN, FOG, WHF]}, {"wood": GRG, "bedding": STN}, MOD, KIDS, "mid", 2200, C(0.6, 0, 0.6, 0),
     "Child's single bed with plain head and foot boards in greige satin lacquer, slatted base, stone-grey bedding, {dims}.",
     "سرير أطفال مفرد بضهر ورجلين ساده لاكيه رمادي بيج، وقاعدة شرايح، ومفارش رمادي حجري، {dims}.", mod="kids")
proc("BED-CAB-MOD-090", "bed", "furniture", "MOD", "Cabin bed with two drawers, white and charcoal, 90 x 190 cm",
     "سرير كابينة بدرجين، أبيض وفحمي، 90 × 190 سم", "bed_kid_cabin", {},
     {"wood": [PWH, GRG, PCH], "drawer": [PCH, GRG, PWH, SMK], "bedding": [STN, WHF, CHF]}, {"wood": PWH, "drawer": PCH, "bedding": STN}, MOD, KIDS, "mid", 3400, C(0.6, 0, 0.6, 0),
     "Low cabin bed on a lacquered plinth with two deep drawers on the long side, headboard with radiused corners, mattress and bedding, {dims}.",
     "سرير واطي على قاعدة لاكيه فيها درجين عميقين من الجنب، وضهر بحواف مدورة، ومرتبة ومفارش، {dims}.")
proc("STG-CUB-MOD-106", "storage_unit", "furniture", "MOD", "Cube storage, greige lacquer with charcoal fabric bins",
     "وحدة تخزين مكعبات، لاكيه رمادي بيج بصناديق قماش فحمي", "cube_storage", {},
     {"wood": [GRG, PWH, PCH, SMK], "fabric": [CHF, STN, FOG]}, {"wood": GRG, "fabric": CHF}, MOD, KIDS + ["home_office", "living"], "economy", 950, C(0.5),
     "Six-cube storage unit in greige satin lacquer with three charcoal fabric bins, {dims}.",
     "وحدة تخزين ست مكعبات لاكيه رمادي بيج، وتلات صناديق قماش فحمي، {dims}.", mod="kids")
proc("TNT-PLY-MOD-110", "play_tent", "decor", "MOD", "Play tent, stone grey canvas on black poles",
     "خيمة لعب، قماش رمادي حجري على أعمدة سودا", "play_tent", {},
     {"wood": [PBK, SMK, OAK], "fabric": [STN, CHF, WHF], "cushion": [CHF, STN, FOG]}, {"wood": PBK, "fabric": STN, "cushion": CHF}, MOD, KIDS, "economy", 750, C(0.5),
     "A-frame play tent with stone-grey cotton canvas on black lacquered poles and a charcoal floor mat, {dims}.",
     "خيمة لعب على شكل A، قماش قطن رمادي حجري على أعمدة لاكيه أسود، ومرتبة أرضية فحمي، {dims}.", mod="kids")
proc("BSK-FAB-MOD-036", "basket", "decor", "MOD", "Felt storage basket, charcoal, 36 cm",
     "سلة تخزين لباد، فحمي، 36 سم", "fabric_basket", {},
     {"fabric": [FELC, FEL, CHF, STN]}, {"fabric": FELC}, MOD, KIDS + ["living", "home_office"], "economy", 180, C(),
     "Soft round storage basket in charcoal pressed wool felt, for toys or throws, {dims}.",
     "سلة تخزين مدورة طرية من اللباد الصوف الفحمي، للعب أو البطاطين، {dims}.", mod="kids")
proc("ART-MNP-MOD-050", "wall_art", "decor", "MOD", "Framed print, Circle and block, 50 x 70 cm",
     "لوحة مطبوعة بإطار، دايرة ومربع، 50 × 70 سم", "print_framed", {"W": 0.50, "H": 0.70, "mount": 0.06, "frame": 0.02},
     {"panel": [MNP], "fabric": [WHF], "wood": [PBK, SMK, PWH], "glass": [GCL]}, {"panel": MNP, "fabric": WHF, "wood": PBK, "glass": GCL}, MOD, KIDS + ["living", "home_office", "entrance"], "economy", 420, C(),
     "Original print (black circle, grey block and a thin bar on white) in a slim black frame with an off-white mount and acrylic glazing, {dims}.",
     "طبعة أصلية (دايرة سودا ومربع رمادي وخط رفيع على أبيض) في إطار أسود رفيع، بكارتونة أوف وايت وغطا أكريليك، {dims}.", mod="kids")
proc("ART-LIN-MOD-060", "wall_art", "decor", "MOD", "Framed print, Single line, 60 x 80 cm",
     "لوحة مطبوعة بإطار، خط واحد، 60 × 80 سم", "print_framed", {"W": 0.60, "H": 0.80, "mount": 0.06, "frame": 0.02},
     {"panel": [LNA], "fabric": [WHF], "wood": [PBK, SMK, PWH], "glass": [GCL]}, {"panel": LNA, "fabric": WHF, "wood": PBK, "glass": GCL}, MOD, KIDS + ["living", "master_bedroom", "home_office"], "economy", 480, C(),
     "Original continuous-line print in a slim black frame with an off-white mount and acrylic glazing, {dims}.",
     "طبعة أصلية بخط واحد متصل، في إطار أسود رفيع بكارتونة أوف وايت وغطا أكريليك، {dims}.", mod="kids")
proc("CUS-STR-MOD-044", "throw_cushion", "textiles", "MOD", "Star cushion, stone grey, 44 cm",
     "مخدة نجمة، رمادي حجري، 44 سم", "cushion_star", {},
     {"fabric": [STN, CHF, WHF, FOG]}, {"fabric": STN}, MOD, KIDS, "economy", 160, C(),
     "Five-point star cushion in stone-grey linen-look cotton, fibre filled, {dims}.",
     "مخدة على شكل نجمة خماسية، قماش قطن رمادي حجري بملمس الكتان، حشو فايبر، {dims}.", mod="kids")
proc("DEC-ORG-MOD-030", "desk_set", "decor", "MOD", "Desk organiser, smoked oak and black",
     "منظم مكتب، بلوط مدخن وأسود", "desk_organiser", {},
     {"wood": [SMK, WAL], "metal": [PBK, PCH], "trim": [PBK], "paper": [PAP]}, {"wood": SMK, "metal": PBK, "trim": PBK, "paper": PAP}, MOD, ["home_office"], "economy", 380, C(),
     "Smoked-oak desk organiser with a black steel pen cup and letter tray, {dims}.",
     "منظم مكتب بلوط مدخن مع كوباية أقلام وصينية ورق حديد أسود، {dims}.", mod="scandi_office")
# ================================================================== DESIGN SCHOOLS: mid-century
proc("SBD-MCM-MOD-180", "sideboard", "furniture", "MOD", "Mid-century walnut sideboard on splayed legs, 180 cm",
     "بوفيه ميد سنشري جوز على أرجل مايلة، 180 سم", "sideboard_mcm", {},
     {"wood": [WAL, TEA], "legs": [WAL, TEA, PBK]}, {"wood": WAL, "legs": WAL}, MOD, ["living", "dining"], "premium", 6900, C(0.6),
     "Walnut veneer case with four flush doors cut with finger grooves, adjustable shelves inside, on four splayed tapered solid-walnut legs, {dims}.",
     "جسم قشرة جوز بأربع ضلف ساده فيها مجاري للصوابع، ورفوف بتتعدل جوه، على أربع رجول جوز مصمت مدببة ومايلة، {dims}.")
proc("ARM-MCM-MOD-074", "armchair", "furniture", "MOD", "Mid-century teak lounge chair, mustard cushions",
     "كرسي استرخاء ميد سنشري تيك، مخدات خردلي", "armchair_mcm", {},
     {"wood": [TEA, WAL, OAK], "cushion": [MUS, CML, LTN, CHF, SGE]}, {"wood": TEA, "cushion": MUS}, MOD, ["living", "home_office", "master_bedroom"], "premium", 3900, C(0.6),
     "Solid oiled-teak frame with floating flat arms and a slanted back, loose welted seat and back cushions in mustard, {dims}.",
     "إطار تيك مصمت مزيّت بمساند دراع مسطحة وضهر مايل، ومخدات قعدة وضهر سايبة ببايبينج لون خردلي، {dims}.")
seated(None, 1, 0.40)
proc("SOF-MCM-MOD-210", "sofa", "furniture", "MOD", "Mid-century three-seater, mustard, on walnut legs, 210 cm",
     "كنبة تلات مقاعد ميد سنشري، خردلي، على أرجل جوز، 210 سم", "sofa_mcm", {},
     {"fabric": [MUS, SGE, CHF, CML, RST], "cushion": [MUS, SGE, CHF, CML, RST], "legs": [WAL, TEA]}, {"fabric": MUS, "cushion": MUS, "legs": WAL}, MOD, ["living", "home_office"], "premium", 7800, C(0.8),
     "Slim upholstered shell with thin square arms and a tight buttoned back, three loose seat cushions, on splayed tapered walnut legs, {dims}.",
     "جسم منجد رفيع بمساند مربعة رفيعة وضهر مشدود بزراير، وتلات مخدات قعدة سايبة، على رجول جوز مدببة ومايلة، {dims}.")
seated(None, 3, 0.42)
proc("CTB-MCM-MOD-120", "coffee_table", "furniture", "MOD", "Mid-century surfboard coffee table, teak, 120 cm",
     "ترابيزة وسط ميد سنشري على شكل لوح ركمجة، تيك، 120 سم", "coffee_mcm", {},
     {"wood": [TEA, WAL]}, {"wood": TEA}, MOD, ["living"], "mid", 2600, C(0.5, 0.5, 0.3, 0.3),
     "Elongated elliptical solid-teak top with a softened edge on four splayed tapered legs, {dims}.",
     "سطح تيك مصمت بيضاوي طويل بحافة ناعمة على أربع رجول مدببة مايلة، {dims}.")
proc("FLP-CON-MOD-155", "floor_lamp", "lighting", "MOD", "Mid-century tripod floor lamp, walnut and black cone",
     "أباجورة أرضية ميد سنشري، تلات رجول جوز وكاب أسود", "floor_lamp_cone", {},
     {"wood": [WAL, TEA], "metal": [MBK, BLK], "shade": [PWH], "bulb": [BLB]}, {"wood": WAL, "metal": MBK, "shade": PWH, "bulb": BLB}, MOD, ["living", "home_office", "master_bedroom"], "mid", 1650, C(),
     "Solid-walnut tripod, slim black stem and a tilted black metal cone shade with a white interior, E27 LED 2700 K, {dims}.",
     "تلات رجول جوز مصمت، وعمود أسود رفيع، وكاب معدن أسود مايل من جوه أبيض، لمبة LED E27 2700 كلفن، {dims}.")
# ================================================================== DESIGN SCHOOLS: Bauhaus
proc("DCH-CNT-MOD-047", "dining_chair", "furniture", "MOD", "Cantilever chair, chrome tube and black leather",
     "كرسي كانتيليفر، مواسير كروم وجلد أسود", "chair_cantilever", {},
     {"metal": [CHRM, SST, MBK], "leather": [LBK, LTN]}, {"metal": CHRM, "leather": LBK}, MOD, ["dining", "home_office"], "mid", 1450, C(0.6),
     "Original cantilever side chair: one continuous bent 25 mm chrome-plated steel tube, stitched black leather sling seat and back, {dims}.",
     "كرسي كانتيليفر بتصميم أصلي: ماسورة حديد 25 مم مطلية كروم متثنية حتة واحدة، وقعدة وضهر جلد أسود مخيط، {dims}.")
seated(None, 1, 0.45)
proc("SOF-TUB-MOD-190", "sofa", "furniture", "MOD", "Black leather sofa on chrome sled runners, 190 cm",
     "كنبة جلد أسود على قواعد كروم، 190 سم", "sofa_tube", {},
     {"metal": [CHRM, SST], "leather": [LBK, LTN, CHF]}, {"metal": CHRM, "leather": LBK}, MOD, ["living", "home_office"], "premium", 9200, C(0.8),
     "Full-grain black leather box body with two loose seat cushions, standing on two bent chrome-plated tube sled runners, {dims}.",
     "جسم جلد طبيعي أسود مربع بمخدتين قعدة سايبين، واقف على قاعدتين مواسير كروم متثنيين، {dims}.")
seated(None, 2, 0.42)
proc("STB-TUB-MOD-046", "side_table", "furniture", "MOD", "Chrome tube side table, smoked glass top, 46 cm",
     "ترابيزة جانبية مواسير كروم، سطح زجاج مدخن، 46 سم", "side_tube", {},
     {"metal": [CHRM, SST, MBK], "glass": [GBZ, GCL]}, {"metal": CHRM, "glass": GBZ}, MOD, ["living", "master_bedroom"], "mid", 1200, C(),
     "10 mm smoked toughened-glass disc on a three-leg chrome tube frame bent from a floor ring, {dims}.",
     "دايرة زجاج سيكوريت مدخن 10 مم على إطار مواسير كروم بتلات رجول متثنية من حلقة على الأرض، {dims}.")
proc("STB-NST-MOD-056", "side_table", "furniture", "MOD", "Nesting tables, set of three, chrome and lacquer",
     "ترابيزات متداخلة، طقم تلاتة، كروم ولاكيه", "nest_tube", {},
     {"metal": [CHRM, SST], "top_a": [PBK, PCH], "top_b": [GRG, PCH], "top_c": [PWH, GRG]}, {"metal": CHRM, "top_a": PBK, "top_b": GRG, "top_c": PWH},
     MOD, ["living", "master_bedroom"], "mid", 1600, C(0.4),
     "Three lacquered tops (black, greige, white) on bent chrome tube U-frames, each smaller and lower so they slide inside one another, {dims} for the largest.",
     "تلات أسطح لاكيه (أسود ورمادي بيج وأبيض) على إطارات U من مواسير كروم، كل واحدة أصغر وأوطى عشان تدخل في التانية، {dims} للكبيرة.")
# ================================================================== DESIGN SCHOOLS: brutalist
proc("CTB-CON-MOD-120", "coffee_table", "furniture", "MOD", "Brutalist cantilevered concrete coffee table, 120 cm",
     "ترابيزة وسط بروتاليست خرسانة بطرف معلق، 120 سم", "coffee_concrete", {},
     {"concrete": [CON]}, {"concrete": CON}, MOD, ["living", "majlis"], "premium", 3200, C(0.5, 0.5, 0.3, 0.3),
     "Glass-fibre-reinforced concrete (GFRC) slab resting off-centre on a lower block so one end cantilevers, sealed matt, about 75 kg, {dims}.",
     "بلاطة خرسانة مسلحة بالألياف (GFRC) قاعدة على كتلة أوطى بعيد عن النص فطرفها معلق، معزولة ومطفية، وزنها حوالي 75 كجم، {dims}.")
proc("CNS-CON-MOD-140", "console", "furniture", "MOD", "Brutalist concrete console with smoked oak shelf, 140 cm",
     "كونسول بروتاليست خرسانة برف بلوط مدخن، 140 سم", "console_concrete", {},
     {"concrete": [CON], "wood": [SMK, OAK]}, {"concrete": CON, "wood": SMK}, MOD, ["entrance", "living"], "premium", 4200, C(0.6),
     "Thick GFRC concrete top on a single off-centre pier, with a smoked-oak shelf passing through the pier; wall-fixed for stability, {dims}.",
     "سطح خرسانة GFRC تخين على عمود واحد بعيد عن النص، ورف بلوط مدخن معدّي من جوه العمود، بيتثبت في الحيطة عشان الثبات، {dims}.")
proc("STB-CON-MOD-040", "side_table", "furniture", "MOD", "Brutalist stacked concrete side table, 40 cm",
     "ترابيزة جانبية بروتاليست من كتلتين خرسانة، 40 سم", "pedestal_concrete", {},
     {"concrete": [CON]}, {"concrete": CON}, MOD, ["living", "master_bedroom", "majlis"], "mid", 1300, C(),
     "Two stacked GFRC concrete blocks, the upper turned 45 degrees, sealed matt; doubles as a plinth, {dims}.",
     "كتلتين خرسانة GFRC فوق بعض، اللي فوق لافف 45 درجة، معزولة ومطفية، وبتنفع قاعدة عرض، {dims}.")
proc("SOF-BLK-MOD-240", "sofa", "furniture", "MOD", "Brutalist block sofa on a concrete plinth, charcoal, 240 cm",
     "كنبة بروتاليست كتلة على قاعدة خرسانة، فحمي، 240 سم", "sofa_block", {},
     {"fabric": [CHF, STN, FOG], "cushion": [CHF, STN, FOG], "concrete": [CON, PCH]}, {"fabric": CHF, "cushion": CHF, "concrete": CON}, MOD, ["living", "majlis"], "luxury", 11500, C(0.8),
     "Heavy rectilinear sofa: thick back and arms, two deep seat cushions in charcoal wool-look upholstery, on a cast-concrete plinth, {dims}.",
     "كنبة كتلة مستطيلة تقيلة: ضهر ومساند تخان، ومخدتين قعدة عميقين قماش فحمي بملمس الصوف، على قاعدة خرسانة مصبوبة، {dims}.")
seated(None, 3, 0.42)
# ================================================================== FUTURISTIC, MONOCHROME
proc("SOF-BLB-MOD-250", "sofa", "furniture", "MOD", "Futuristic moulded sofa, white gloss shell, 250 cm",
     "كنبة فيوتشرستك مصبوبة، جسم أبيض لامع، 250 سم", "sofa_blob", {},
     {"shell": [GWH, GBK], "cushion": [FOG, STN, CHF]}, {"shell": GWH, "cushion": FOG}, MOD, ["living"], "luxury", 14500, C(0.8),
     "One continuous moulded composite shell in white high-gloss lacquer, back sweeping into rounded arms, fitted fog-grey seat pad and two bolsters, {dims}.",
     "جسم واحد مصبوب من الكومبوزيت لاكيه أبيض لامع، الضهر بينزل في المساند بانحناء، ومرتبة قعدة رمادي فاتح ومسندين أسطوانيين، {dims}.")
seated(None, 3, 0.40)
proc("CTB-RNG-MOD-100", "coffee_table", "furniture", "MOD", "Futuristic ring-base coffee table, white gloss, 100 cm",
     "ترابيزة وسط فيوتشرستك على قاعدة حلقة، أبيض لامع، 100 سم", "coffee_ring", {},
     {"shell": [GWH, GBK]}, {"shell": GWH}, MOD, ["living"], "premium", 4800, C(0.5, 0.5, 0.3, 0.3),
     "Round moulded composite table, a thin disc top floating on an open drum-ring base with a recessed shadow gap, white high-gloss lacquer, {dims}.",
     "ترابيزة مدورة مصبوبة كومبوزيت، سطح دايرة رفيع طاير فوق قاعدة حلقة مفتوحة وبينهم فاصل ضل، لاكيه أبيض لامع، {dims}.")
proc("ARM-POD-MOD-086", "armchair", "furniture", "MOD", "Futuristic swivel pod chair, white gloss and chrome",
     "كرسي فيوتشرستك دوّار، أبيض لامع وكروم", "chair_pod", {},
     {"shell": [GWH, GBK], "cushion": [FOG, STN, CHF], "metal": [CHRM, SST]}, {"shell": GWH, "cushion": FOG, "metal": CHRM}, MOD, ["living", "master_bedroom"], "premium", 6200, C(0.6),
     "Rounded moulded shell in white high-gloss lacquer with a fog-grey seat pad, on a polished chrome disc base with a swivel column, {dims}.",
     "جسم مدور مصبوب لاكيه أبيض لامع بمخدة قعدة رمادي فاتح، على قاعدة دايرة كروم لامع بعمود بيلف، {dims}.")
seated(None, 1, 0.40)
proc("PND-RNG-MOD-080", "pendant", "lighting", "MOD", "Two-ring LED pendant, 80 cm",
     "نجفة LED بحلقتين، 80 سم", "pendant_rings", {},
     {"metal": [SST, MBK, CHRM], "glass": [GOP]}, {"metal": SST, "glass": GOP}, MOD, ["living", "dining", "majlis", "master_bedroom"], "premium", 2900, C(),
     "Two slim aluminium LED rings (80 and 56 cm) with opal diffusers, staggered on steel wires from a round canopy, 48 W 3000 K dimmable, {dims}.",
     "حلقتين LED ألومنيوم رفيعين (80 و56 سم) بناشر أوبال، متعلقين على ارتفاعين بأسلاك حديد من قاعدة سقف مدورة، 48 وات 3000 كلفن بيتعتّم، {dims}.")
proc("CNS-GLS-MOD-140", "console", "furniture", "MOD", "Monochrome waterfall console, black gloss, 140 cm",
     "كونسول مونوكروم شلال، أسود لامع، 140 سم", "console_gloss", {},
     {"body": [GBK, GWH]}, {"body": GBK}, MOD, ["entrance", "living"], "premium", 3600, C(0.6),
     "Folded slab console (top and two sides with radiused bends) and a recessed lower shelf, black high-gloss piano lacquer, {dims}.",
     "كونسول من لوح واحد متطبق (سطح وجنبين بثنيات مدورة) ورف تحتاني داخل لجوه، لاكيه بيانو أسود لامع، {dims}.")
proc("RUG-MNC-MOD-200", "rug", "textiles", "MOD", "Monochrome wool rug, ivory with black arcs, 200 x 300 cm",
     "سجادة صوف أبيض وأسود، عاجي بأقواس سودا، 200 × 300 سم", "rug_plain", {"W": 2.0, "L": 3.0},
     {"fabric": [MNC]}, {"fabric": MNC}, MOD, ["living", "master_bedroom", "majlis"], "premium", 3800, C(),
     "Original design: ivory field with black arcs and lines and a fine black border, hand-tufted cut-pile wool, {dims}.",
     "تصميم أصلي: أرضية عاجي بأقواس وخطوط سودا وإطار أسود رفيع، صوف قص مشغول يدوي، {dims}.", mod="bedroom")
proc("ART-MNA-MOD-090", "wall_art", "decor", "MOD", "Original painting, Five ink bands, 90 x 120 cm",
     "لوحة أصلية، خمس ضربات حبر، 90 × 120 سم", "canvas_framed", {"W": 0.90, "H": 1.20},
     {"panel": [MNA], "wood": [PBK, SMK, PWH]}, {"panel": MNA, "wood": PBK}, MOD, ["living", "majlis", "master_bedroom", "entrance"], "premium", 2400, C(),
     "Original abstract: five black dry-brush ink bands on white, giclée on canvas in a black floating frame, {dims}.",
     "لوحة تجريدية أصلية: خمس ضربات حبر أسود بفرشة ناشفة على أبيض، مطبوعة جيكليه على كانفاس في إطار أسود عايم، {dims}.", mod="bedroom")
# ================================================================== HOTEL LUXE, QUIET LUXURY
proc("HBD-WAL-MOD-360", "headboard", "furniture", "MOD", "Hotel-style full-width headboard wall, taupe velvet and walnut, 360 cm",
     "حيطة سرير بعرض الأوضة على طريقة الفنادق، قطيفة توب وجوز، 360 سم", "headboard_wall_panels", {"W": 3.60, "H": 1.30, "n": 5},
     {"fabric": [TAU, CHP, STN, CHF], "frame": [WAL, SMK, PCH]}, {"fabric": TAU, "frame": WAL}, MOD + ["modern_classic"], ["master_bedroom"], "luxury", 9800, C(),
     "Five upholstered taupe velvet panels under a walnut capping shelf, spanning the bed wall; fits a 180 cm bed with nightstands, {dims}.",
     "خمس ألواح منجدة قطيفة توب تحت رف جوز، بعرض حيطة السرير كلها، مناسبة لسرير 180 سم بالكومودينوهات، {dims}.", mod="classic_bed")
proc("BEN-HTL-MOD-150", "bench", "furniture", "MOD", "Bed-end bench, taupe velvet on walnut, 150 cm",
     "بنش آخر السرير، قطيفة توب على جوز، 150 سم", "bench_upholstered", {"W": 1.50},
     {"fabric": [TAU, LBK, CHF, STN], "frame": [WAL, SMK]}, {"fabric": TAU, "frame": WAL}, MOD + ["modern_classic"], ["master_bedroom", "entrance"], "premium", 3200, C(0.5),
     "Upholstered bench in taupe velvet on a solid-walnut base, for the foot of a 180 cm bed, {dims}.",
     "بنش منجد قطيفة توب على قاعدة جوز مصمت، لآخر سرير 180 سم، {dims}.", mod="bedroom")
seated(None, 2, 0.46)
proc("SOF-QLX-MOD-260", "sofa", "furniture", "MOD", "Low-slung sofa, warm taupe, walnut plinth, 260 cm",
     "كنبة واطية، توب دافي، قاعدة جوز، 260 سم", "build",
     {"W": 2.6, "D": 1.02, "H": 0.70, "seats": 3, "seat_h": 0.40, "arm_w": 0.20, "arm_h": 0.56, "leg_h": 0.05, "slack": True, "seed": 19},
     {"fabric": [TAU, OAT, STN, IVV], "cushion": [TAU, OAT, STN, IVV], "legs": [WAL, SMK]}, {"fabric": TAU, "cushion": TAU, "legs": WAL},
     WRM + MOD, ["living", "majlis"], "luxury", 12500, C(0.8),
     "Deep low sofa with wide arms and relaxed loose cushions in warm taupe velvet-look upholstery, on a recessed walnut plinth, {dims}.",
     "كنبة واطية وعميقة بمساند عريضة ومخدات سايبة مريحة، قماش توب دافي بملمس القطيفة، على قاعدة جوز داخلة لجوه، {dims}.", mod="sofa_straight")
seated(None, 3, 0.40)
proc("CTB-PLN-MOD-130", "coffee_table", "furniture", "MOD", "Walnut coffee table on a recessed plinth, 130 cm",
     "ترابيزة وسط جوز على قاعدة داخلة لجوه، 130 سم", "coffee_plinth_walnut", {},
     {"wood": [WAL, SMK]}, {"wood": WAL}, WRM + MOD, ["living", "majlis"], "premium", 4400, C(0.5, 0.5, 0.3, 0.3),
     "Solid-walnut top with softened corners over a shadow gap and a recessed walnut plinth, oil finish, {dims}.",
     "سطح جوز مصمت بزوايا ناعمة فوق فاصل غاطس، وقاعدة جوز داخلة لجوه، تشطيب زيت، {dims}.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "19-modern-family", "items": items},
          open(os.path.join(HERE, "batch_19_modern_family.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
