"""Writes batch_11_bedroom_boho.json (bedroom, bohemian, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_10.py
40 procedural designs (owned): 35 new builders in tools/procedural/boho_bed.py, 5 reused.
`{dims}` in a spec text is filled from the built item's meta.json (W x D x H in mm) when
it exists, so the text always quotes the modelled size."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OAK, WAL, SMK = "MAT-WOD-OAK-068", "MAT-WOD-WAL-066", "MAT-WOD-SMK-068"
BCL, CML, OAT, LIN, WHT, RST, TER, STN = "MAT-FAB-BCL-001", "MAT-FAB-CML-066", "MAT-FAB-OAT-066", "MAT-FAB-LIN-066", "MAT-FAB-WHT-066", "MAT-FAB-RST-066", "MAT-FAB-TER-085", "MAT-FAB-STN-066"
TAN, BLKL = "MAT-LEA-TAN-029", "MAT-LEA-BLK-029"
BRS, BLK = "MAT-MET-BRS-007", "MAT-MET-BLK-046"
TRV, MW = "MAT-STN-TRV-009", "MAT-STN-WHT-021"
OPL, GLS, MIR, BLB = "MAT-GLS-OPL-001", "MAT-GLS-CLR-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001"
CER, CTR, PLS, PAP = "MAT-CER-WHT-001", "MAT-CER-TER-006", "MAT-PLS-LIM-001", "MAT-PAP-RIC-001"
WRM, ARC, COT, JUT = "MAT-TEX-WRM-001", "MAT-ART-ARC-001", "MAT-ROP-COT-002", "MAT-ROP-JUT-002"
WC = ["warm_contemporary"]
LIV = ["living"]
WOOD = [OAK, WAL, SMK]
UPH = [BCL, CML, OAT, LIN, RST, STN]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="boho_bed"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})




RTN, SEA, BMB, CAN = "MAT-RTN-NAT-011", "MAT-RTN-SEA-007", "MAT-BMB-SPL-013", "MAT-CAN-WEB-001"
MUD, MUS, SGE, BLS = "MAT-FAB-MUD-001", "MAT-FAB-MUS-066", "MAT-FAB-SGE-066", "MAT-FAB-BLS-066"
PBK, WAX, GAU = "MAT-PNT-BLK-001", "MAT-WAX-IVR-001", "MAT-FAB-GAU-001"
VNT, STP, TPS, HIL, KLM, BNO = "MAT-TEX-VNT-001", "MAT-TEX-STP-001", "MAT-ART-TPS-001", "MAT-ART-HIL-001", "MAT-TEX-KLM-001", "MAT-TEX-BNO-001"
BO = ["bohemian"]
BR = ["master_bedroom"]
WEAVE = [RTN, SEA]
BED = {"bedding": [WHT, LIN, OAT], "cushion": [MUD, RST, TER, MUS, OAT]}
BEDD = {"bedding": WHT, "cushion": MUD}
CUSH = [OAT, LIN, RST, TER, MUS, MUD, WHT]
NOTE_BED_EN = " Price is for the bed frame; mattress and bedding are shown for styling and are not included."
NOTE_BED_AR = " السعر لهيكل السرير فقط؛ المرتبة والمفارش معروضة للتنسيق وغير مشمولة."

# ================================================================== BEDS
proc("BED-RTN-CRV-160", "bed", "furniture", "CRV", "Queen bed with arched oak and cane headboard, 160 x 200",
     "سرير كوين بظهر مقوس من البلوط وشبك القش، 160 × 200", "bed_rattan_arch", {},
     {"wood": WOOD, "cane": [CAN], **BED}, {"wood": OAK, "cane": CAN, **BEDD}, BO + ["scandinavian"], BR, "mid", 5900, C(0.7, 0, 0.6, 0.6),
     "Bed for a 160 x 200 cm mattress, overall {dims}: solid-oak side and foot rails on turned legs, slatted deck, arched oak headboard 1.3 m high with a Vienna-cane panel over a solid lower panel. Assembled with bolted corner brackets." + NOTE_BED_EN,
     "سرير لمرتبة 160 × 200 سم، الأبعاد الكلية {dims}: جوانب ونهاية من البلوط الصلب على أرجل مخروطة، وقاعدة شرائح، وظهر مقوس من البلوط بارتفاع 1.3 م بلوح من شبك القش الفييني فوق لوح سفلي مصمت. يُجمع بزوايا مثبتة بمسامير." + NOTE_BED_AR)
proc("BED-CAN-STR-180", "bed", "furniture", "STR", "King platform bed with three-panel cane headboard, 180 x 200",
     "سرير كينج بقاعدة منخفضة وظهر بثلاثة ألواح من شبك القش، 180 × 200", "bed_cane_panel", {},
     {"wood": WOOD, "cane": [CAN], **BED}, {"wood": OAK, "cane": CAN, "bedding": WHT, "cushion": RST}, BO + ["warm_contemporary"], BR, "premium", 7400, C(0.7, 0, 0.6, 0.6),
     "Bed for a 180 x 200 cm mattress, overall {dims}: oak-veneered platform base on a recessed plinth, wide oak headboard with three framed Vienna-cane panels and a rounded solid-oak top rail." + NOTE_BED_EN,
     "سرير لمرتبة 180 × 200 سم، الأبعاد الكلية {dims}: قاعدة منصة بقشرة البلوط على قاعدة غائرة، وظهر عريض من البلوط بثلاثة ألواح مؤطرة من شبك القش الفييني وحافة علوية مستديرة من البلوط الصلب." + NOTE_BED_AR)
proc("BED-PLT-STR-160", "bed", "furniture", "STR", "Low walnut floor platform bed with ledge, 160 x 200",
     "سرير منصة منخفض من خشب الجوز بحافة، 160 × 200", "bed_low_platform", {},
     {"wood": WOOD, **BED, "throw": [MUD, RST, TER, MUS]}, {"wood": WAL, "bedding": WHT, "cushion": TER, "throw": MUD}, BO + ["modern"], BR, "mid", 4800, C(0.6, 0, 0.5, 0.5),
     "Low platform bed for a 160 x 200 cm mattress, overall {dims}: solid-walnut-veneer platform 200 mm high with a 140 mm ledge all round (bedside surface), recessed toe kick; no headboard (pair with a wall headboard or tapestry). Shown with a mud-cloth runner across the foot." + NOTE_BED_EN,
     "سرير منصة منخفض لمرتبة 160 × 200 سم، الأبعاد الكلية {dims}: منصة بقشرة الجوز بارتفاع 200 مم بحافة 140 مم من كل الجهات (سطح جانبي)، وتجويف سفلي غائر؛ بدون ظهر (يُنسق مع ظهر جداري أو نسيج معلق). معروض مع مفرش قماش طيني عند القدم." + NOTE_BED_AR)
proc("BED-CNP-STR-180", "bed", "furniture", "STR", "Oak four-poster bed with sheer gauze panels, 180 x 200",
     "سرير بأربعة أعمدة من البلوط بستائر شاش شفافة، 180 × 200", "bed_canopy", {},
     {"wood": WOOD, "sheer": [GAU], **BED}, {"wood": OAK, "sheer": GAU, "bedding": WHT, "cushion": MUS}, BO + ["scandinavian", "warm_contemporary"], BR, "premium", 9800, C(0.7, 0, 0.6, 0.6),
     "Four-poster bed for a 180 x 200 cm mattress, overall {dims}: 55 mm solid-oak posts 2.1 m high joined by top rails, low slatted oak headboard, oak side rails and slatted deck. Four sheer cotton-gauze panels (included) hang from the top rails and are tied back at the posts. Needs a ceiling at least 2.5 m." + NOTE_BED_EN,
     "سرير بأربعة أعمدة لمرتبة 180 × 200 سم، الأبعاد الكلية {dims}: أعمدة من البلوط الصلب مقاس 55 مم بارتفاع 2.1 م موصولة بعوارض علوية، وظهر منخفض من شرائح البلوط، وجوانب من البلوط وقاعدة شرائح. أربع ستائر من الشاش القطني الشفاف (مشمولة) معلقة من العوارض العلوية ومربوطة عند الأعمدة. يحتاج سقفًا بارتفاع 2.5 م على الأقل." + NOTE_BED_AR)
proc("HBD-RTN-CRV-180", "headboard", "furniture", "CRV", "Wall-mounted scalloped rattan headboard, 180 cm",
     "ظهر سرير جداري من الراتان بحافة متموجة، 180 سم", "headboard_rattan_scallop", {},
     {"wood": WOOD, "rattan": WEAVE}, {"wood": OAK, "rattan": RTN}, BO, BR, "mid", 2600, C(0, 0, 0, 0),
     "Wall-mounted headboard for a king bed, overall {dims}: woven-rattan panel in a 40 mm solid-oak edge band with a three-scallop top, hung on a concealed French cleat with its bottom edge 300 mm above the floor (fixings for solid or block wall; use cavity anchors in gypsum board).",
     "ظهر سرير جداري لسرير كينج، الأبعاد الكلية {dims}: لوح من الراتان المنسوج داخل إطار من البلوط الصلب بعرض 40 مم بحافة علوية من ثلاثة أقواس، يُعلق على حامل فرنسي مخفي بحيث تكون حافته السفلية على ارتفاع 300 مم من الأرض (مثبتات للجدار المصمت أو البلوك؛ مثبتات تجويف لألواح الجبس).")

# ================================================================== NIGHTSTANDS
proc("NST-RTN-CRV-045", "nightstand", "furniture", "CRV", "Rattan drum bedside table with oak drawer, 45 cm",
     "طاولة سرير أسطوانية من الراتان بدرج من البلوط، 45 سم", "nightstand_rattan_drum", {},
     {"wood": WOOD, "rattan": WEAVE, "handle": WOOD}, {"wood": OAK, "rattan": RTN, "handle": OAK}, BO, BR, "mid", 1150, C(0.5, 0, 0, 0),
     "Bedside table, overall {dims}: woven-rattan wrapped drum on a recessed oak plinth, 30 mm solid-oak top, one curved oak drawer on metal runners with a turned oak knob.",
     "طاولة سرير، الأبعاد الكلية {dims}: أسطوانة مغلفة بالراتان المنسوج على قاعدة غائرة من البلوط، وسطح من البلوط الصلب بسماكة 30 مم، ودرج منحني من البلوط على مجاري معدنية بمقبض مخروط من البلوط.")
proc("NST-CAN-STR-050", "nightstand", "furniture", "STR", "Oak bedside table with cane drawer and shelf, 50 cm",
     "طاولة سرير من البلوط بدرج من شبك القش ورف، 50 سم", "nightstand_cane_drawer", {},
     {"wood": WOOD, "frame": WOOD, "cane": [CAN], "handle": WOOD}, {"wood": OAK, "frame": OAK, "cane": CAN, "handle": OAK}, BO + ["scandinavian"], BR, "mid", 1350, C(0.5, 0, 0, 0),
     "Bedside table, overall {dims}: solid-oak case on four splayed turned legs, one drawer with an oak-framed Vienna-cane front on soft-close runners, open shelf below.",
     "طاولة سرير، الأبعاد الكلية {dims}: هيكل من البلوط الصلب على أربعة أرجل مخروطة مائلة، ودرج بواجهة من شبك القش الفييني بإطار من البلوط على مجاري إغلاق هادئ، ورف مفتوح أسفله.")
proc("NST-CRV-CRV-042", "nightstand", "furniture", "CRV", "Carved fluted mango-wood pedestal side table, 42 cm",
     "طاولة جانبية قاعدتها منحوتة بتضليع من خشب المانجو، 42 سم", "nightstand_carved", {},
     {"wood": WOOD}, {"wood": WAL}, BO + ["modern_arabic"], BR + LIV, "economy", 980, C(0.4, 0, 0, 0),
     "Pedestal side table, overall {dims}: turned from solid mango wood with hand-carved vertical flutes on the waisted column, round top with softened edge, walnut-tone oiled finish. Each piece varies slightly.",
     "طاولة جانبية بقاعدة، الأبعاد الكلية {dims}: مخروطة من خشب المانجو الصلب بتضليع عمودي منحوت يدويًا على العمود المخصّر، سطح دائري بحافة ناعمة، تشطيب زيتي بلون الجوز. تختلف كل قطعة قليلًا.")

# ================================================================== STORAGE
proc("DRS-CAN-STR-120", "dresser", "furniture", "STR", "Six-drawer oak and cane dresser, 120 cm",
     "تسريحة أدراج من البلوط وشبك القش بستة أدراج، 120 سم", "dresser_cane", {},
     {"body": WOOD, "frame": WOOD, "cane": [CAN], "handle": WOOD}, {"body": OAK, "frame": OAK, "cane": CAN, "handle": OAK}, BO + ["scandinavian"], BR, "premium", 4200, C(0.7, 0, 0, 0),
     "Dresser, overall {dims}: oak-veneered case on solid-oak tapered legs, six drawers on soft-close runners with oak-framed Vienna-cane fronts and turned oak knobs. Fix to the wall with the anti-tip kit.",
     "خزانة أدراج، الأبعاد الكلية {dims}: هيكل بقشرة البلوط على أرجل مستدقة من البلوط الصلب، وستة أدراج على مجاري إغلاق هادئ بواجهات من شبك القش الفييني بإطار من البلوط ومقابض مخروطة من البلوط. تُثبت بالجدار بطقم منع الانقلاب.")
proc("WRD-CAN-STR-120", "wardrobe", "furniture", "STR", "Two-door oak wardrobe with cane panels, 120 cm",
     "دولاب ملابس من البلوط ببابين وألواح من شبك القش، 120 سم", "wardrobe_cane", {},
     {"body": WOOD, "frame": WOOD, "cane": [CAN], "handle": WOOD}, {"body": OAK, "frame": OAK, "cane": CAN, "handle": OAK}, BO + ["scandinavian"], BR, "premium", 6900, C(0.9, 0, 0, 0),
     "Wardrobe, overall {dims}: oak-veneered case with cornice on turned legs, two framed doors with a tall Vienna-cane upper panel over a moulded solid lower panel, turned oak knobs; inside one shelf and a hanging rail. Fix to the wall with the anti-tip kit.",
     "دولاب ملابس، الأبعاد الكلية {dims}: هيكل بقشرة البلوط بكورنيش على أرجل مخروطة، وبابان مؤطران بلوح علوي طويل من شبك القش الفييني فوق لوح سفلي مصمت ببرواز، ومقابض مخروطة من البلوط؛ من الداخل رف واحد وعمود تعليق. يُثبت بالجدار بطقم منع الانقلاب.")
proc("CHT-RTN-STR-100", "blanket_chest", "furniture", "STR", "Rattan and oak blanket chest with leather straps, 100 cm",
     "صندوق بطانيات من الراتان والبلوط بأحزمة جلدية، 100 سم", "chest_rattan", {},
     {"wood": WOOD, "rattan": WEAVE, "leather": [TAN, BLKL], "metal": [BRS]}, {"wood": OAK, "rattan": RTN, "leather": TAN, "metal": BRS}, BO, BR, "mid", 2300, C(0.6, 0, 0, 0),
     "Blanket chest for the bed foot, overall {dims}: woven-rattan panels in a solid-oak frame on short feet, rattan-topped lid with an oak edge on soft-close stays, two tan leather straps with brass buckles; seats two.",
     "صندوق بطانيات لنهاية السرير، الأبعاد الكلية {dims}: ألواح من الراتان المنسوج في إطار من البلوط الصلب على أرجل قصيرة، وغطاء بسطح من الراتان وحافة من البلوط على مفصلات إغلاق هادئ، وحزامان من الجلد البني بإبزيمين نحاسيين؛ يتسع لجلوس شخصين.",
     seats=2, seat_h=0.47)
proc("CLR-OAK-STR-100", "clothes_rail", "furniture", "STR", "Open solid-oak clothes rail with shelf, 100 cm",
     "علاقة ملابس مفتوحة من البلوط الصلب برف، 100 سم", "clothes_rail", {},
     {"wood": WOOD, "metal": [PBK, BRS]}, {"wood": OAK, "metal": PBK}, BO + ["scandinavian"], BR + ["entrance"], "economy", 890, C(0.6, 0, 0, 0),
     "Clothes rail, overall {dims}: two solid-oak uprights on wide feet, 32 mm round oak hanging rail, slatted shoe shelf near the floor; shown with four oak hangers on black steel hooks (included). Holds about 25 kg.",
     "علاقة ملابس، الأبعاد الكلية {dims}: قائمان من البلوط الصلب على قاعدتين عريضتين، وعمود تعليق دائري من البلوط بقطر 32 مم، ورف أحذية من الشرائح قرب الأرض؛ معروضة مع أربع شماعات من البلوط بخطافات من الصلب الأسود (مشمولة). تتحمل حوالي 25 كجم.")
proc("SCR-RTN-CRV-150", "room_divider", "furniture", "CRV", "Three-panel arched rattan folding screen",
     "حاجز قابل للطي من ثلاثة ألواح مقوسة من الراتان", "screen_rattan", {},
     {"wood": WOOD, "rattan": WEAVE, "metal": [BRS]}, {"wood": OAK, "rattan": RTN, "metal": BRS}, BO, BR + LIV, "mid", 1650, C(0.3, 0.3, 0, 0),
     "Folding screen, overall {dims} as shown (each panel 500 x 1750 mm, 1.52 m wide when flat): three arched solid-oak frames with woven-rattan infill, joined by brass two-way hinges. Freestanding; keep the panels angled for stability.",
     "حاجز قابل للطي، الأبعاد الكلية {dims} كما هو معروض (كل لوح 500 × 1750 مم، وعرضه 1.52 م مفرودًا): ثلاثة إطارات مقوسة من البلوط الصلب بحشوة من الراتان المنسوج، موصولة بمفصلات نحاسية باتجاهين. قائم بذاته؛ تُترك الألواح بزاوية لثباته.")

# ================================================================== SEATING
proc("ARM-FAN-CRV-096", "armchair", "furniture", "CRV", "Fan-back woven rattan armchair with seat cushion",
     "كرسي بذراعين من الراتان المنسوج بظهر مروحي ووسادة مقعد", "chair_fan_back", {},
     {"rattan": WEAVE, "cushion": CUSH}, {"rattan": RTN, "cushion": RST}, BO, BR + LIV, "mid", 2400, C(0.6, 0, 0.1, 0.1),
     "Armchair, overall {dims}: hand-woven rattan fan back wrapping into the arms, rattan pole rims, round woven seat on an hourglass base, loose round seat cushion in rust linen-look fabric. Indoor use.",
     "كرسي بذراعين، الأبعاد الكلية {dims}: ظهر مروحي من الراتان المنسوج يدويًا يلتف حتى الذراعين، وحواف من قصب الراتان، ومقعد دائري منسوج على قاعدة بشكل الساعة الرملية، ووسادة مقعد دائرية بقماش بمظهر الكتان بلون صدئي. للاستخدام الداخلي.",
     seats=1, seat_h=0.47)
proc("ARM-ROC-STR-062", "armchair", "furniture", "STR", "Oak rocking chair with cane seat and back",
     "كرسي هزاز من البلوط بمقعد وظهر من شبك القش", "chair_rocking", {},
     {"frame": WOOD, "cane": [CAN]}, {"frame": OAK, "cane": CAN}, BO + ["scandinavian"], BR + LIV + ["children_bedroom"], "mid", 2100, C(0.7, 0.4, 0.1, 0.1),
     "Rocking chair, overall {dims}: solid-oak frame with bent-oak rockers and open arms, Vienna-cane seat and raked cane back. Seat height 400 mm. Leave about 400 mm behind for rocking.",
     "كرسي هزاز، الأبعاد الكلية {dims}: هيكل من البلوط الصلب بقواعد هزازة من البلوط المنحني وذراعين مفتوحتين، ومقعد من شبك القش الفييني وظهر مائل من شبك القش. ارتفاع المقعد 400 مم. يُترك حوالي 400 مم خلفه للاهتزاز.",
     seats=1, seat_h=0.40)
proc("BEN-RTN-STR-120", "bench", "furniture", "STR", "Bed-end bench with rattan panels and cushion, 120 cm",
     "مقعد نهاية السرير بألواح من الراتان ووسادة، 120 سم", "bench_rattan", {},
     {"wood": WOOD, "rattan": WEAVE, "cushion": CUSH}, {"wood": OAK, "rattan": RTN, "cushion": OAT}, BO, BR + ["entrance"], "mid", 1900, C(0.5, 0, 0, 0),
     "Bench, overall {dims}: solid-oak frame with woven-rattan panels on all four sides, loose welted seat cushion in oat linen-look fabric (removable cover). Seat height 460 mm.",
     "مقعد، الأبعاد الكلية {dims}: هيكل من البلوط الصلب بألواح من الراتان المنسوج على الجوانب الأربعة، ووسادة مقعد منفصلة بحواف بارزة بقماش شوفاني بمظهر الكتان (غطاء قابل للفك). ارتفاع المقعد 460 مم.",
     seats=2, seat_h=0.46)
proc("POF-LEA-CRV-055", "pouf", "furniture", "CRV", "Moroccan-style tan leather pouf, embroidered top, 55 cm",
     "بوف جلد بني بطراز مغربي بسطح مطرز، 55 سم", "pouf_leather", {},
     {"leather": [TAN, BLKL], "stitch": [COT]}, {"leather": TAN, "stitch": COT}, BO + ["modern_arabic"], BR + LIV + ["majlis"], "economy", 690, C(0.3, 0.3, 0.3, 0.3),
     "Pouf, overall {dims}: hand-stitched vegetable-tanned leather with piped seams and a cream-thread embroidered star on the top, filled with cotton waste and foam (supplied filled).",
     "بوف، الأبعاد الكلية {dims}: جلد مدبوغ نباتيًا مخيط يدويًا بحواف بارزة ونجمة مطرزة بخيط كريمي على السطح، محشو ببقايا القطن والإسفنج (يُورد محشوًا).",
     seats=1, seat_h=0.39)
proc("VNT-CAN-STR-100", "dressing_table", "furniture", "STR", "Oak dressing table with two cane drawers, 100 cm",
     "طاولة زينة من البلوط بدرجين من شبك القش، 100 سم", "dressing_table_cane", {},
     {"wood": WOOD, "frame": WOOD, "cane": [CAN], "handle": WOOD}, {"wood": OAK, "frame": OAK, "cane": CAN, "handle": OAK}, BO + ["scandinavian"], BR, "mid", 2600, C(0.8, 0, 0, 0),
     "Dressing table / desk, overall {dims}: solid-oak top on four splayed tapered legs, apron with two drawers with oak-framed Vienna-cane fronts and turned oak knobs. Pair with a wall mirror above.",
     "طاولة زينة / مكتب، الأبعاد الكلية {dims}: سطح من البلوط الصلب على أربعة أرجل مستدقة مائلة، وإطار سفلي بدرجين بواجهات من شبك القش الفييني بإطار من البلوط ومقابض مخروطة من البلوط. تُنسق مع مرآة جدارية فوقها.")
proc("STL-RTN-CRV-040", "stool", "furniture", "CRV", "Round woven rattan vanity stool with cushion, 40 cm",
     "مقعد زينة دائري من الراتان المنسوج بوسادة، 40 سم", "stool_rattan", {},
     {"rattan": WEAVE, "wood": WOOD, "cushion": CUSH}, {"rattan": RTN, "wood": OAK, "cushion": MUS}, BO, BR, "economy", 650, C(0.3, 0.3, 0.2, 0.2),
     "Stool, overall {dims}: tapered woven-rattan drum on a solid-oak foot ring, loose round cushion in mustard linen-look fabric. Seat height 460 mm.",
     "مقعد، الأبعاد الكلية {dims}: أسطوانة مستدقة من الراتان المنسوج على حلقة قاعدة من البلوط الصلب، ووسادة دائرية منفصلة بقماش بلون الخردل بمظهر الكتان. ارتفاع المقعد 460 مم.",
     seats=1, seat_h=0.46)

# ================================================================== LIGHTING
proc("PND-BSK-CRV-040", "pendant", "lighting", "CRV", "Tall woven seagrass basket pendant, 40 cm",
     "إضاءة معلقة سلة طويلة من عشب البحر المنسوج، 40 سم", "pendant_basket", {},
     {"rattan": WEAVE + [BMB], "metal": [PBK, BRS], "bulb": [BLB]}, {"rattan": SEA, "metal": PBK, "bulb": BLB}, BO, BR + LIV + ["dining"], "economy", 520, C(),
     "Pendant, overall {dims} as hung: hand-woven seagrass basket shade 400 mm wide and 460 mm tall, black powder-coated canopy and fabric cord (drop adjustable to 1.5 m), E27 LED 9 W 2700 K.",
     "إضاءة معلقة، الأبعاد الكلية {dims} كما هي معلقة: غطاء على شكل سلة من عشب البحر المنسوج يدويًا بعرض 400 مم وارتفاع 460 مم، وقاعدة سقف مطلية بالبودرة السوداء وسلك قماشي (ارتفاع التعليق قابل للتعديل حتى 1.5 م)، لمبة LED E27 بقوة 9 واط و2700 كلفن.")
proc("PND-TRI-CRV-070", "pendant", "lighting", "CRV", "Cluster pendant, three rattan globes on a linear canopy",
     "إضاءة معلقة عنقودية بثلاث كرات من الراتان على قاعدة طولية", "pendant_trio", {},
     {"rattan": WEAVE, "metal": [PBK, BRS], "bulb": [BLB]}, {"rattan": RTN, "metal": PBK, "bulb": BLB}, BO, BR + LIV + ["dining"], "mid", 1250, C(),
     "Pendant, overall {dims} as hung: three hand-woven rattan globes (300, 240 and 200 mm) on fabric cords at staggered drops from a 700 mm black linear canopy; three E27 LED 6 W 2700 K. Hard-wired.",
     "إضاءة معلقة، الأبعاد الكلية {dims} كما هي معلقة: ثلاث كرات من الراتان المنسوج يدويًا (300 و240 و200 مم) على أسلاك قماشية بارتفاعات متدرجة من قاعدة سقف طولية سوداء بطول 700 مم؛ ثلاث لمبات LED E27 بقوة 6 واط و2700 كلفن. توصيل ثابت.")
proc("TLP-MSH-CRV-040", "table_lamp", "lighting", "CRV", "Woven rattan mushroom table lamp, 40 cm",
     "أباجورة طاولة على شكل فطر من الراتان المنسوج، 40 سم", "lamp_mushroom", {},
     {"rattan": WEAVE, "bulb": [BLB]}, {"rattan": RTN, "bulb": BLB}, BO, BR + LIV, "economy", 420, C(),
     "Table lamp, overall {dims}: hand-woven rattan dome shade 400 mm wide on a rattan-wrapped stem and round base, E14 LED 4 W 2700 K, cord switch. Gives a soft patterned glow.",
     "أباجورة طاولة، الأبعاد الكلية {dims}: غطاء قبة من الراتان المنسوج يدويًا بعرض 400 مم على ساق وقاعدة دائرية مغلفة بالراتان، لمبة LED E14 بقوة 4 واط و2700 كلفن، ومفتاح على السلك. تعطي ضوءًا ناعمًا منقوشًا.")
proc("TLP-GRD-CRV-038", "table_lamp", "lighting", "CRV", "Terracotta gourd table lamp with pleated linen shade",
     "أباجورة طاولة بقاعدة يقطينية من التيراكوتا وغطاء كتان مطوي", "lamp_gourd_pleated", {},
     {"ceramic": [CTR, CER], "metal": [BRS], "shade": [LIN, WHT, OAT], "bulb": [BLB]}, {"ceramic": CTR, "metal": BRS, "shade": LIN, "bulb": BLB}, BO + ["warm_contemporary"], BR + LIV, "economy", 690, C(),
     "Table lamp, overall {dims}: unglazed terracotta gourd base, aged-brass neck and fittings, pleated natural linen empire shade 380 mm, E27 LED 7 W 2700 K, cord switch.",
     "أباجورة طاولة، الأبعاد الكلية {dims}: قاعدة يقطينية من التيراكوتا غير المزججة، وعنق وتركيبات من النحاس المعتق، وغطاء إمباير من الكتان الطبيعي المطوي بقطر 380 مم، لمبة LED E27 بقوة 7 واط و2700 كلفن، ومفتاح على السلك.")
proc("FLP-CON-CRV-056", "floor_lamp", "lighting", "CRV", "Oak floor lamp with wide rattan cone shade",
     "أباجورة أرضية من البلوط بغطاء مخروطي عريض من الراتان", "floor_lamp_cone", {},
     {"wood": WOOD, "rattan": WEAVE, "metal": [PBK, BRS], "bulb": [BLB]}, {"wood": OAK, "rattan": RTN, "metal": PBK, "bulb": BLB}, BO, BR + LIV, "mid", 890, C(),
     "Floor lamp, overall {dims}: solid-oak round base and stem, hand-woven rattan cone shade 560 mm, E27 LED 9 W 2700 K, foot switch.",
     "أباجورة أرضية، الأبعاد الكلية {dims}: قاعدة دائرية وساق من البلوط الصلب، وغطاء مخروطي من الراتان المنسوج يدويًا بقطر 560 مم، لمبة LED E27 بقوة 9 واط و2700 كلفن، ومفتاح قدم.")
proc("WSC-SWG-STR-055", "wall_light", "lighting", "STR", "Oak swing-arm wall lamp with rattan shade",
     "إضاءة جدارية بذراع متحرك من البلوط وغطاء من الراتان", "wall_swing_arm", {},
     {"wood": WOOD, "metal": [PBK, BRS], "rattan": WEAVE, "bulb": [BLB]}, {"wood": OAK, "metal": PBK, "rattan": RTN, "bulb": BLB}, BO + ["scandinavian"], BR, "economy", 480, C(),
     "Bedside wall lamp, overall {dims}: solid-oak back plate and 550 mm swing arm on a black steel pivot (180 degrees), small woven-rattan cone shade, E14 LED 4 W 2700 K; plug-in with fabric cord and inline switch (can be hard-wired). Mount the plate about 1.1 m above the floor.",
     "إضاءة جدارية بجانب السرير، الأبعاد الكلية {dims}: لوح خلفي وذراع متحرك بطول 550 مم من البلوط الصلب على محور من الصلب الأسود (180 درجة)، وغطاء مخروطي صغير من الراتان المنسوج، لمبة LED E14 بقوة 4 واط و2700 كلفن؛ تعمل بالقابس مع سلك قماشي ومفتاح على السلك (يمكن توصيلها توصيلًا ثابتًا). يُركب اللوح على ارتفاع حوالي 1.1 م من الأرض.")

# ================================================================== TEXTILES
proc("RUG-VNT-STR-300", "rug", "textiles", "STR", "Vintage-look faded wool rug, rose and indigo, 200 x 300",
     "سجادة صوف بمظهر عتيق باهت، وردي ونيلي، 200 × 300", "rug_plain", {"W": 2.0, "L": 3.0, "t": 0.010},
     {"fabric": [VNT, KLM, BNO]}, {"fabric": VNT}, BO + ["modern_classic"], BR + LIV, "premium", 3900, C(), mod="bedroom",
     spec_en="Rug {dims}: hand-knotted wool, low even pile with a vintage wash (faded rose field, stepped rust and indigo medallion, rosette border, original design); the worn-look patches are part of the finish. Non-slip underlay recommended.",
     spec_ar="سجادة {dims}: صوف معقود يدويًا بوبر منخفض متساوٍ بغسلة عتيقة (أرضية وردية باهتة، وميدالية متدرجة بالصدئي والنيلي، وإطار من الورود، تصميم أصلي)؛ البقع ذات المظهر البالي جزء من التشطيب. يُنصح بقاعدة مانعة للانزلاق.")
proc("RUG-STP-STR-180", "rug", "textiles", "STR", "Striped cotton flat-weave rug with fringe, 120 x 180",
     "سجادة قطن منسوجة مسطحة مخططة بأهداب، 120 × 180", "rug_fringed", {},
     {"fabric": [STP], "rope": [COT, JUT]}, {"fabric": STP, "rope": COT}, BO + ["scandinavian"], BR + ["children_bedroom", "entrance"], "economy", 690, C(),
     "Bedside rug {dims} including fringe: hand-loomed cotton flat-weave, cream with rust, ochre and charcoal stripes (original design), knotted cotton fringe on the short ends; reversible, machine washable. Use a non-slip underlay.",
     "سجادة بجانب السرير {dims} شاملة الأهداب: قطن منسوج يدويًا نسجًا مسطحًا، كريمي بخطوط صدئية ومغرة وفحمية (تصميم أصلي)، وأهداب قطنية معقودة على الجانبين القصيرين؛ تُقلب على الوجهين وتُغسل في الغسالة. تُستخدم معها قاعدة مانعة للانزلاق.")
proc("THR-TER-STR-050", "throw", "textiles", "STR", "Terracotta cotton throw with fringe, 130 x 170",
     "بطانية قطنية بلون التيراكوتا بأهداب، 130 × 170", "throw_folded", {},
     {"fabric": [TER, RST, MUD, MUS], "rope": [COT, JUT]}, {"fabric": TER, "rope": COT}, BO, BR + LIV, "economy", 260, C(), mod="boho",
     spec_en="Throw 1300 x 1700 mm (shown folded, {dims}): heavy cotton weave in terracotta with knotted fringe on the short ends; machine washable.",
     spec_ar="بطانية 1300 × 1700 مم (معروضة مطوية، {dims}): قطن منسوج سميك بلون التيراكوتا بأهداب معقودة على الجانبين القصيرين؛ تُغسل في الغسالة.")
proc("CUS-BED-STR-060", "throw_cushion", "textiles", "STR", "Bed cushion trio: mud-cloth square, rust lumbar, bolster",
     "مجموعة ثلاث وسائد للسرير: مربعة بقماش طيني، وأسفل ظهر صدئية، ومسند أسطواني", "cushions_bed", {},
     {"fabric": [MUD, OAT, WHT], "cushion": [RST, TER, MUS, SGE]}, {"fabric": MUD, "cushion": RST}, BO, BR + LIV, "economy", 420, C(),
     "Three cushions as styled, group {dims}: 500 x 500 mm mud-cloth cotton cushion, 320 x 600 mm rust linen-look lumbar and a 200 x 500 mm bolster with gathered ends and covered buttons; feather and fibre fill, zipped removable covers.",
     "ثلاث وسائد كما هي منسقة، المجموعة {dims}: وسادة 500 × 500 مم من قماش القطن الطيني، ووسادة أسفل ظهر 320 × 600 مم بمظهر الكتان بلون صدئي، ومسند أسطواني 200 × 500 مم بأطراف مجمعة وأزرار مغلفة؛ حشوة ريش وألياف، وأغطية بسحاب قابلة للفك.")
proc("CUR-GAU-STR-140", "curtain", "textiles", "STR", "Sheer cotton gauze curtain panel, white, 140 cm",
     "لوح ستارة شفاف من الشاش القطني، أبيض، 140 سم", "curtain", {},
     {"fabric": [GAU]}, {"fabric": GAU}, BO + ["scandinavian", "warm_contemporary"], BR + LIV, "economy", 380, C(), mod="drape",
     spec_en="Curtain panel finished {dims}: unlined crinkled cotton gauze (voile) that filters daylight, ripple-fold tape on a ceiling track; price per panel, made to measure. Pair with a blackout layer for sleeping.",
     spec_ar="لوح ستارة بالمقاس النهائي {dims}: شاش قطني مجعد بدون بطانة يمرر ضوء النهار، شريط طيات متموجة على مجرى سقفي؛ السعر للوح، تفصيل حسب المقاس. يُنسق مع طبقة معتمة للنوم.")
proc("CUR-RST-STR-140", "curtain", "textiles", "STR", "Rust linen curtain panel with blackout lining, 140 cm",
     "لوح ستارة كتان بلون صدئي ببطانة معتمة، 140 سم", "curtain", {},
     {"fabric": [RST, TER, MUS, OAT]}, {"fabric": RST}, BO + ["warm_contemporary"], BR + LIV, "mid", 540, C(), mod="drape",
     spec_en="Curtain panel finished {dims}: rust linen-blend face with a blackout lining, ripple-fold tape on a ceiling track; price per panel, made to measure.",
     spec_ar="لوح ستارة بالمقاس النهائي {dims}: وجه من خليط الكتان بلون صدئي ببطانة معتمة، شريط طيات متموجة على مجرى سقفي؛ السعر للوح، تفصيل حسب المقاس.")
proc("ART-TPS-STR-060", "wall_art", "decor", "STR", "Woven wool tapestry, sun over hills, on oak dowel",
     "نسيج جداري من الصوف المنسوج، شمس فوق التلال، على عصا من البلوط", "tapestry", {},
     {"panel": [TPS], "wood": WOOD, "rope": [COT, JUT]}, {"panel": TPS, "wood": OAK, "rope": COT}, BO, BR + LIV, "mid", 890, C(),
     "Wall tapestry, overall {dims}: hand-woven wool on a cotton warp (original design: sun over rust and umber hills, looped top band), 120 mm cotton fringe, hung on a solid-oak dowel with a cotton cord.",
     "نسيج جداري، الأبعاد الكلية {dims}: صوف منسوج يدويًا على سدى قطني (تصميم أصلي: شمس فوق تلال صدئية وبنية، وشريط علوي بعقد حلقية)، وأهداب قطنية بطول 120 مم، يُعلق على عصا من البلوط الصلب بحبل قطني.")

# ================================================================== DECOR
proc("MIR-RTN-CRV-070", "mirror", "decor", "CRV", "Arched floor mirror with wrapped rattan frame, 70 x 170",
     "مرآة أرضية مقوسة بإطار مغلف بالراتان، 70 × 170", "mirror_arch_rattan", {},
     {"rattan": WEAVE, "glass": [MIR], "wood": WOOD}, {"rattan": RTN, "glass": MIR, "wood": OAK}, BO, BR + ["entrance"], "mid", 1450, C(0.8, 0.4, 0, 0),
     "Floor mirror, overall {dims}: 5 mm silver safety-backed mirror in a hand-wrapped rattan arch frame on an oak-veneer backing board, folding rear strut. Can also be wall-fixed (recommended in children's rooms).",
     "مرآة أرضية، الأبعاد الكلية {dims}: مرآة فضية 5 مم بطبقة أمان خلفية في إطار مقوس مغلف بالراتان يدويًا على لوح خلفي بقشرة البلوط، ومسند خلفي قابل للطي. يمكن تثبيتها على الجدار أيضًا (يُنصح بذلك في غرف الأطفال).")
proc("MIR-FLW-CRV-062", "mirror", "decor", "CRV", "Scalloped flower rattan wall mirror, 62 cm",
     "مرآة جدارية من الراتان على شكل زهرة بحافة متموجة، 62 سم", "mirror_flower", {},
     {"rattan": WEAVE, "glass": [MIR], "wood": WOOD}, {"rattan": RTN, "glass": MIR, "wood": OAK}, BO, BR + ["entrance", "children_bedroom"], "economy", 520, C(),
     "Wall mirror, overall {dims}: woven-rattan ten-petal frame round a 360 mm round mirror (5 mm, safety-backed), keyhole fixing on the back board.",
     "مرآة جدارية، الأبعاد الكلية {dims}: إطار من الراتان المنسوج بعشر بتلات حول مرآة دائرية بقطر 360 مم (5 مم بطبقة أمان خلفية)، وفتحة تعليق في اللوح الخلفي.")
proc("CDL-TER-CRV-030", "candle_holder", "decor", "CRV", "Three terracotta pedestal candle holders with pillar candles",
     "ثلاثة حوامل شموع من التيراكوتا بقواعد مع شموع عمودية", "candles_terracotta", {},
     {"ceramic": [CTR, CER], "candle": [WAX], "wick": [PBK]}, {"ceramic": CTR, "candle": WAX, "wick": PBK}, BO + ["modern_arabic"], BR + LIV + ["dining"], "economy", 230, C(),
     "Candle holders, grouped {dims}: three unglazed terracotta pedestal holders (100, 180 and 260 mm tall) with unscented ivory pillar candles. LED flameless candles of the same size are a safer alternative in bedrooms.",
     "حوامل شموع، المجموعة {dims}: ثلاثة حوامل من التيراكوتا غير المزججة بقواعد (بارتفاع 100 و180 و260 مم) مع شموع عمودية عاجية بدون رائحة. الشموع الكهربائية LED بنفس المقاس بديل أكثر أمانًا في غرف النوم.")
proc("BSK-LND-CRV-044", "basket", "decor", "CRV", "Lidded seagrass laundry basket with rope handles",
     "سلة غسيل من عشب البحر بغطاء ومقابض حبل", "laundry_basket", {},
     {"rattan": WEAVE + [BMB], "rope": [JUT, COT]}, {"rattan": SEA, "rope": JUT}, BO + ["scandinavian"], BR + ["children_bedroom"], "economy", 340, C(),
     "Laundry basket, overall {dims}: hand-woven seagrass with a fitted lid and knob, jute rope handles, removable cotton liner (not shown); about 60 litres.",
     "سلة غسيل، الأبعاد الكلية {dims}: عشب بحر منسوج يدويًا بغطاء محكم ومقبض، ومقابض من حبل الجوت، وبطانة قطنية قابلة للفك (غير معروضة)؛ سعة حوالي 60 لترًا.")
proc("HKR-PEG-STR-090", "coat_hook", "decor", "STR", "Oak peg rail with five pegs and straw hat, 90 cm",
     "علاقة جدارية من البلوط بخمسة أوتاد وقبعة من القش، 90 سم", "peg_rail_hat", {},
     {"wood": WOOD, "rattan": WEAVE, "rope": [JUT, COT]}, {"wood": OAK, "rattan": SEA, "rope": JUT}, BO + ["scandinavian"], BR + ["entrance", "children_bedroom"], "economy", 260, C(),
     "Peg rail, overall {dims} as styled: 900 mm solid-oak rail with five turned Shaker-style pegs, screwed to the wall through concealed plugs; shown with a woven seagrass sun hat with a jute band (hat included).",
     "علاقة جدارية، الأبعاد الكلية {dims} كما هي منسقة: لوح من البلوط الصلب بطول 900 مم بخمسة أوتاد مخروطة بطراز شيكر، يُثبت بالجدار ببراغي مخفية بسدادات؛ معروض مع قبعة شمس من عشب البحر المنسوج بشريط من الجوت (القبعة مشمولة).")
proc("ART-FAN-CRV-062", "wall_art", "decor", "CRV", "Set of three woven seagrass wall fans",
     "مجموعة من ثلاث مراوح جدارية من عشب البحر المنسوج", "wall_fans", {},
     {"rattan": WEAVE + [BMB], "wood": WOOD}, {"rattan": SEA, "wood": OAK}, BO, BR + LIV, "economy", 380, C(),
     "Wall decor, arranged {dims}: three hand-woven seagrass fans (620, 460 and 360 mm) with bound rims and short oak handles, each hung from a single nail.",
     "ديكور جداري، الترتيب {dims}: ثلاث مراوح من عشب البحر المنسوج يدويًا (620 و460 و360 مم) بحواف مربوطة ومقابض قصيرة من البلوط، تُعلق كل واحدة على مسمار واحد.")
proc("ART-HIL-STR-050", "wall_art", "decor", "STR", "Desert hills print, oak floater frame, 50 x 70",
     "طبعة تلال صحراوية بإطار عائم من البلوط، 50 × 70", "canvas_framed", {"W": 0.50, "H": 0.70, "frame": 0.02, "depth": 0.035},
     {"panel": [HIL], "wood": WOOD}, {"panel": HIL, "wood": OAK}, BO + ["warm_contemporary"], BR + LIV, "economy", 420, C(), mod="bedroom",
     spec_en="Wall art, overall {dims}: original print of layered desert hills in sand, terracotta and umber under an ochre sun (giclee on matt cotton paper, mounted), solid-oak floater frame.",
     spec_ar="لوحة جدارية، الأبعاد الكلية {dims}: طبعة أصلية لتلال صحراوية متتابعة بألوان الرملي والتيراكوتا والبني الترابي تحت شمس مغرة (طباعة جيكليه على ورق قطني مطفي مثبت)، بإطار عائم من البلوط الصلب.")
proc("VAS-JUT-CRV-034", "vase", "decor", "CRV", "Pair of jute-wrapped glass bottle vases",
     "زوج مزهريات زجاجية ملفوفة بحبل الجوت", "vases_jute", {},
     {"rope": [JUT, COT], "glass": [GLS]}, {"rope": JUT, "glass": GLS}, BO, BR + LIV, "economy", 180, C(),
     "Two bottle vases, grouped {dims}: clear recycled glass (340 and 240 mm tall) hand-wrapped in natural jute rope with the necks left clear; watertight.",
     "مزهريتان على شكل زجاجة، المجموعة {dims}: زجاج شفاف معاد التدوير (بارتفاع 340 و240 مم) ملفوف يدويًا بحبل الجوت الطبيعي مع ترك العنق مكشوفًا؛ مانعتان لتسرب الماء.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "11-bedroom-bohemian",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (Home Centre, Pan Home, IKEA KSA, H&M Home and Zara Home KSA, local rattan and joinery workshops in Riyadh and Jeddah), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(HERE, "batch_11_bedroom_boho.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
