"""Writes batch_08_bedroom_modern.json (master bedroom, modern, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_08.py
40 procedural designs (owned): 21 new builders in tools/procedural/modern_bed.py, 19 reused."""
import json, os

SMK, OAK, WAL = "MAT-WOD-SMK-068", "MAT-WOD-OAK-068", "MAT-WOD-WAL-066"
CHP, GRG, PW = "MAT-PNT-CHR-001", "MAT-PNT-GRG-001", "MAT-PNT-WHT-001"
STN, CHR, OAT, LIN, WHT = "MAT-FAB-STN-066", "MAT-FAB-CHR-066", "MAT-FAB-OAT-066", "MAT-FAB-LIN-066", "MAT-FAB-WHT-066"
BLK, BRS = "MAT-MET-BLK-046", "MAT-MET-BRS-007"
MB, MW, TRV = "MAT-STN-BLK-016", "MAT-STN-WHT-021", "MAT-STN-TRV-009"
OPL, GLS, BRZ, MIR, BLB, CER = "MAT-GLS-OPL-001", "MAT-GLS-CLR-001", "MAT-GLS-BRZ-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001", "MAT-CER-WHT-001"
MOD, WRG2 = "MAT-TEX-MOD-001", "MAT-TEX-WRG-002"
ALIN, ATON = "MAT-ART-LIN-001", "MAT-ART-TON-001"
MO = ["modern"]
MBR = ["master_bedroom"]
WOOD = [SMK, OAK, WAL]
LAQ = [CHP, GRG, PW]
CASE = WOOD + LAQ
UPH = [STN, CHR, OAT, LIN]
STONE = [TRV, MB, MW]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="modern_bed"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})


BED_SLOTS = {"bedding": [WHT, STN, OAT], "cushion": UPH}

# ================================================================== BEDS
proc("BED-FLT-STR-180", "bed", "furniture", "STR", "Floating king bed with wide channel headboard and bedside ledges, 180 x 200",
     "سرير كينج بقاعدة عائمة ولوح رأس عريض بقنوات أفقية ورفوف جانبية، 180 × 200", "bed_floating", {},
     {"fabric": UPH, "wood": WOOD + LAQ, "legs": [BLK, CHP], **BED_SLOTS}, {"fabric": STN, "wood": SMK, "legs": BLK, "bedding": WHT, "cushion": CHR},
     MO, MBR, "premium", 8900, C(0.7, 0, 0.6, 0.6),
     "King bed for a 180 x 200 cm mattress, overall about 2980 x 2180 x 1050 (frame; about 2980 x 2320 x 1220 with the bedding shown) mm: upholstered platform on a recessed black plinth (floating look, optional LED strip underneath), 2.98 m wide headboard with three horizontal channels in stone-grey linen-look fabric, two cantilevered smoked-oak bedside ledges with a drawer each; slatted base. Mattress and bedding shown for scale, priced separately.",
     "سرير كينج لمرتبة 180 × 200 سم، الأبعاد الكلية حوالي 2980 × 2180 × 1050 (الهيكل؛ حوالي 2980 × 2320 × 1220 مع المفروشات المعروضة) مم: قاعدة منجدة على قاعدة سوداء غائرة (مظهر عائم، مع إمكانية إضافة شريط LED أسفلها)، لوح رأس بعرض 2.98 م بثلاث قنوات أفقية من قماش بمظهر الكتان رمادي حجري، ورفّان جانبيان معلقان من البلوط المدخن بدرج لكل منهما؛ قاعدة بشرائح. المرتبة والمفروشات للعرض فقط وتُسعّر منفصلة.")
proc("BED-WRP-CRV-200", "bed", "furniture", "CRV", "Super-king bed with wraparound headboard, 200 x 200",
     "سرير سوبر كينج بلوح رأس ملتف، 200 × 200", "bed_wrap", {},
     {"fabric": UPH, "legs": [BLK, SMK], **BED_SLOTS}, {"fabric": OAT, "legs": BLK, "bedding": WHT, "cushion": STN},
     MO + ["warm_contemporary"], MBR, "premium", 9800, C(0.7, 0, 0.6, 0.6),
     "Super-king bed for a 200 x 200 cm mattress, overall about 2340 x 2180 x 1100 mm: fully upholstered in oat linen-look fabric, headboard curving forward round both corners (radius 300 mm, returns 320 mm), flush welted rails on a recessed black plinth, slatted base. Mattress and bedding shown for scale, priced separately.",
     "سرير سوبر كينج لمرتبة 200 × 200 سم، الأبعاد الكلية حوالي 2340 × 2180 × 1100 مم: منجد بالكامل بقماش بمظهر الكتان بلون الشوفان، لوح رأس ينحني للأمام حول الزاويتين (نصف قطر 300 مم وامتداد 320 مم)، جوانب منجدة بحواف بارزة على قاعدة سوداء غائرة، وقاعدة بشرائح. المرتبة والمفروشات للعرض فقط وتُسعّر منفصلة.")
proc("BED-PNL-STR-160", "bed", "furniture", "STR", "Upholstered panel bed, stone grey, 160 x 200",
     "سرير منجد بلوح رأس مسطح، رمادي حجري، 160 × 200", "bed_panel", {"mw": 1.6, "head_h": 1.15},
     {"fabric": UPH, "legs": [BLK, SMK], **BED_SLOTS}, {"fabric": STN, "legs": BLK, "bedding": WHT, "cushion": CHR},
     MO + ["scandinavian"], MBR, "mid", 5200, C(0.7, 0, 0.6, 0.6),
     "Queen bed for a 160 x 200 cm mattress, overall about 1730 x 2190 x 1150 mm: fully upholstered frame and tall softly crowned panel headboard in stone-grey linen-look fabric, recessed black plinth, slatted base. Mattress and bedding shown for scale, priced separately.",
     "سرير لمرتبة 160 × 200 سم، الأبعاد الكلية حوالي 1730 × 2190 × 1150 مم: إطار منجد بالكامل ولوح رأس مسطح طويل بسطح منتفخ قليلًا من قماش بمظهر الكتان رمادي حجري، قاعدة سوداء غائرة، وقاعدة بشرائح. المرتبة والمفروشات للعرض فقط وتُسعّر منفصلة.",
     mod="bedroom")
proc("BED-CHN-CRV-180", "bed", "furniture", "CRV", "Channel-tufted bed, charcoal, smoked oak frame, 180 x 200",
     "سرير بلوح رأس بقنوات عمودية، فحمي، بإطار بلوط مدخن، 180 × 200", "bed_channel", {"mw": 1.8},
     {"fabric": UPH, "wood": WOOD + [BLK], **BED_SLOTS}, {"fabric": CHR, "wood": SMK, "bedding": WHT, "cushion": STN},
     MO, MBR, "premium", 7400, C(0.7, 0, 0.6, 0.6),
     "King bed for a 180 x 200 cm mattress, overall about 1910 x 2180 x 1210 mm: rounded-corner headboard with vertical channel tufting in charcoal wool-look fabric, smoked-oak rail frame on tapered legs, slatted base. Mattress and bedding shown for scale, priced separately.",
     "سرير كينج لمرتبة 180 × 200 سم، الأبعاد الكلية حوالي 1910 × 2180 × 1210 مم: لوح رأس بزوايا مستديرة وقنوات عمودية من قماش بمظهر الصوف فحمي، إطار من البلوط المدخن على أرجل مستدقة، وقاعدة بشرائح. المرتبة والمفروشات للعرض فقط وتُسعّر منفصلة.",
     mod="bedroom")

# ================================================================== CASEGOODS
proc("NSW-FLT-STR-050", "wall_nightstand", "furniture", "STR", "Wall-hung bedside drawer, smoked oak, 50 cm",
     "درج جانبي معلق على الحائط، بلوط مدخن، 50 سم", "nightstand_floating", {},
     {"body": CASE, "drawer": CASE}, {"body": SMK, "drawer": SMK}, MO, MBR, "economy", 690, C(0.4),
     "Floating bedside unit 500 x 340 x 170 mm, mounted with the top at about 550 mm: smoked-oak veneer box, one push-to-open drawer on soft-close runners, concealed steel wall cleat rated 25 kg.",
     "وحدة جانبية معلقة 500 × 340 × 170 مم، تُركّب بحيث يكون سطحها على ارتفاع حوالي 550 مم: صندوق بقشرة البلوط المدخن، درج واحد بنظام الضغط للفتح على مجاري إغلاق هادئ، وحامل جداري فولاذي مخفي لحمولة 25 كغ.")
proc("TVU-FLT-STR-180", "tv_unit", "furniture", "STR", "Floating media unit with push-open flap, smoked oak, 180 cm",
     "وحدة تلفزيون معلقة بباب قلاب بنظام الضغط، بلوط مدخن، 180 سم", "nightstand_floating", {"W": 1.8, "D": 0.40, "H": 0.36},
     {"body": CASE, "drawer": CASE}, {"body": SMK, "drawer": SMK}, MO, MBR + ["living"], "mid", 2400, C(0.6),
     "Wall-hung media unit 1800 x 400 x 360 mm, mounted with the bottom at about 300 mm: smoked-oak veneer box with a full-width push-to-open drop-down flap (soft stays), cable entry at the back, concealed wall rail rated 60 kg.",
     "وحدة تلفزيون معلقة 1800 × 400 × 360 مم، تُركّب بحيث يكون أسفلها على ارتفاع حوالي 300 مم: صندوق بقشرة البلوط المدخن بباب قلاب بعرض كامل بنظام الضغط (بمساند هادئة)، فتحة أسلاك خلفية، وحامل جداري مخفي لحمولة 60 كغ.")
proc("NST-CHR-STR-050", "nightstand", "furniture", "STR", "Two-drawer nightstand, charcoal lacquer, black legs",
     "كومودينو بدرجين، لاكيه فحمي، أرجل سوداء", "nightstand_2dr", {},
     {"body": CASE, "drawer": CASE, "handle": [BLK, BRS], "legs": [BLK] + WOOD}, {"body": CHP, "drawer": CHP, "handle": BLK, "legs": BLK},
     MO, MBR, "mid", 980, C(0.4),
     "Nightstand 510 x 450 x 560 mm: charcoal matt lacquer on MDF, two drawers on soft-close runners, black knobs, tapered square legs in black.",
     "كومودينو 510 × 450 × 560 مم: لاكيه فحمي مطفي على MDF، درجان على مجاري إغلاق هادئ، مقابض سوداء، وأرجل مربعة مستدقة باللون الأسود.",
     mod="bedroom")
proc("NST-MRB-CRV-045", "nightstand", "furniture", "CRV", "Rounded nightstand, smoked oak, black marble top",
     "كومودينو بزوايا مستديرة، بلوط مدخن، سطح رخام أسود", "nightstand_round", {},
     {"body": CASE, "drawer": CASE, "top": STONE}, {"body": SMK, "drawer": SMK, "top": MB},
     MO, MBR, "mid", 1450, C(0.4),
     "Nightstand 456 x 417 x 500 mm: rounded-corner smoked-oak case with one drawer over an open niche, recessed plinth, polished black marble top 30 mm.",
     "كومودينو 456 × 417 × 500 مم: هيكل من البلوط المدخن بزوايا مستديرة، درج واحد فوق تجويف مفتوح، قاعدة غائرة، وسطح رخام أسود مصقول بسماكة 30 مم.",
     mod="bedroom")
proc("DRS-GRV-STR-160", "dresser", "furniture", "STR", "Handle-less six-drawer dresser on steel sled base, 160 cm",
     "تسريحة أدراج بستة أدراج بدون مقابض على قاعدة فولاذية، 160 سم", "dresser_groove", {},
     {"body": CASE, "drawer": CASE, "metal": [BLK, BRS]}, {"body": GRG, "drawer": GRG, "metal": BLK},
     MO, MBR, "premium", 3600, C(0.8),
     "Dresser 1600 x 500 x 800 mm: greige satin lacquer on MDF, six handle-less drawers with a shadow-gap finger pull above each front, soft-close full-extension runners, black steel sled base 120 mm; anti-tip wall fixing.",
     "تسريحة أدراج 1600 × 500 × 800 مم: لاكيه جريج نصف لامع على MDF، ستة أدراج بدون مقابض مع فراغ فوق كل واجهة كمقبض للأصابع، مجاري إغلاق هادئ بفتح كامل، وقاعدة فولاذية سوداء بارتفاع 120 مم؛ تثبيت جداري مانع للانقلاب.")
proc("DRS-FLT-STR-160", "dresser", "furniture", "STR", "Fluted six-drawer dresser, smoked oak, black knobs, 160 cm",
     "تسريحة أدراج بستة أدراج مضلعة، بلوط مدخن، مقابض سوداء، 160 سم", "dresser_fluted", {},
     {"body": CASE, "drawer": CASE, "handle": [BLK, BRS], "legs": WOOD + [BLK]}, {"body": SMK, "drawer": SMK, "handle": BLK, "legs": SMK},
     MO + ["warm_contemporary"], MBR, "premium", 4200, C(0.8),
     "Dresser 1610 x 530 x 800 overall mm: smoked-oak veneer case, vertically fluted drawer fronts, slim black knobs, tapered legs, six soft-close drawers; anti-tip wall fixing.",
     "تسريحة أدراج 1610 × 530 × 800 كلي مم: هيكل بقشرة البلوط المدخن، واجهات أدراج مضلعة عموديًا، مقابض سوداء رفيعة، أرجل مستدقة، وستة أدراج بإغلاق هادئ؛ تثبيت جداري مانع للانقلاب.",
     mod="bedroom")
proc("WRD-GRV-STR-200", "wardrobe", "furniture", "STR", "Floor-to-ceiling handle-less wardrobe, four doors, 200 cm",
     "دولاب من الأرض للسقف بدون مقابض بأربعة أبواب، 200 سم", "wardrobe_groove", {},
     {"body": CASE, "door": CASE, "handle": [BLK, CHP]}, {"body": GRG, "door": GRG, "handle": CHP},
     MO, MBR, "premium", 9600, C(0.9),
     "Wardrobe 2000 x 620 x 2600 mm (built to ceiling height on site): greige satin lacquer on MDF, four hinged doors in pairs with a routed vertical J-groove pull at the meeting edges (charcoal), soft-close hinges, recessed plinth; interior hanging rails, shelves and drawers to the client's layout.",
     "دولاب 2000 × 620 × 2600 مم (يُصنّع حسب ارتفاع السقف في الموقع): لاكيه جريج نصف لامع على MDF، أربعة أبواب بمفصلات على شكل أزواج مع مقبض محفور عمودي على شكل J عند حواف الالتقاء (فحمي)، مفصلات إغلاق هادئ، وقاعدة غائرة؛ التقسيم الداخلي من علاقات ورفوف وأدراج حسب طلب العميل.")
proc("WRD-GLS-STR-180", "wardrobe", "furniture", "STR", "Bronze glass-door wardrobe with lit interior, 180 cm",
     "دولاب بأبواب زجاج برونزي وإضاءة داخلية، 180 سم", "wardrobe_glass", {},
     {"body": WOOD + LAQ, "metal": [BLK, BRS], "glass": [BRZ, GLS], "bulb": [BLB]}, {"body": SMK, "metal": BLK, "glass": BRZ, "bulb": BLB},
     MO, MBR, "luxury", 12500, C(0.9),
     "Wardrobe 1800 x 645 x 2400 mm: smoked-oak veneer carcass with three bays (hanging rails, shelves), three full-height hinged doors with slim black aluminium frames and bronze tempered glass, long black pulls, warm LED strips under the top on a door sensor.",
     "دولاب 1800 × 645 × 2400 مم: هيكل بقشرة البلوط المدخن بثلاثة أقسام (علاقات ورفوف)، ثلاثة أبواب بطول كامل بإطارات ألمنيوم سوداء رفيعة وزجاج برونزي مقسّى، مقابض سوداء طويلة، وشرائط LED دافئة أسفل السقف تعمل بحساس الباب.")
proc("WRD-FLT-STR-240", "wardrobe", "furniture", "STR", "Sliding-door wardrobe, fluted greige doors, 240 cm",
     "دولاب بأبواب منزلقة مضلعة بلون الجريج، 240 سم", "wardrobe_sliding", {},
     {"body": CASE, "door": CASE, "handle": [BLK, BRS], "metal": [BLK]}, {"body": CHP, "door": GRG, "handle": BLK, "metal": BLK},
     MO, MBR, "premium", 8800, C(0.6),
     "Wardrobe 2400 x 720 x 2400 overall mm: charcoal lacquered carcass, two fluted sliding doors in greige lacquer on a black top track, black recessed pulls; interior to the client's layout.",
     "دولاب 2400 × 720 × 2400 كلي مم: هيكل بلاكيه فحمي، بابان منزلقان مضلعان بلاكيه جريج على مجرى علوي أسود، ومقابض سوداء غائرة؛ التقسيم الداخلي حسب طلب العميل.",
     mod="bedroom")
proc("VNT-MTL-STR-120", "dressing_table", "furniture", "STR", "Dressing table, smoked oak and black steel, 120 cm",
     "طاولة زينة من البلوط المدخن والفولاذ الأسود، 120 سم", "vanity_metal", {},
     {"body": CASE, "drawer": CASE, "metal": [BLK, BRS]}, {"body": SMK, "drawer": SMK, "metal": BLK},
     MO, MBR, "mid", 2300, C(0.7),
     "Dressing table 1200 x 450 x 760 mm: smoked-oak veneer top 25 mm over a slim box with two push-to-open drawers, black powder-coated steel U-frame legs; pair with MIR-LED-CRV-080.",
     "طاولة زينة 1200 × 450 × 760 مم: سطح بقشرة البلوط المدخن بسماكة 25 مم فوق صندوق رفيع بدرجين بنظام الضغط للفتح، وأرجل فولاذية على شكل U بطلاء أسود؛ تُنسّق مع المرآة MIR-LED-CRV-080.")
proc("BEN-SLT-STR-130", "bench", "furniture", "STR", "Slatted smoked-oak bed-end bench, 130 cm",
     "بنش نهاية السرير بشرائح من البلوط المدخن، 130 سم", "bench_slat", {},
     {"wood": WOOD}, {"wood": SMK}, MO + ["scandinavian"], MBR + ["entrance"], "mid", 1650, C(0.5),
     "Bench 1300 x 400 x 450 mm: solid smoked oak, waterfall end panels 35 mm, eleven top slats with 8 mm gaps on a centre rail.",
     "بنش 1300 × 400 × 450 مم: بلوط مدخن صلب، لوحان طرفيان 35 مم، وإحدى عشرة شريحة علوية بفواصل 8 مم على عارضة وسطية.",
     seats=2, seat_h=0.45)
proc("BEN-WLT-STR-140", "bench", "furniture", "STR", "Upholstered bed-end bench, stone grey, black frame, 140 cm",
     "بنش نهاية السرير منجد، رمادي حجري، بإطار أسود، 140 سم", "bench_upholstered", {},
     {"fabric": UPH, "frame": [BLK] + WOOD}, {"fabric": STN, "frame": BLK},
     MO, MBR, "mid", 1750, C(0.5),
     "Bench 1410 x 430 x 470 mm: welted seat cushion in stone-grey linen-look fabric on a black-stained solid wood frame with tapered legs and a low stretcher.",
     "بنش 1410 × 430 × 470 مم: وسادة جلوس بحواف بارزة من قماش بمظهر الكتان رمادي حجري على إطار خشب صلب مصبوغ بالأسود بأرجل مستدقة وعارضة سفلية.",
     seats=2, seat_h=0.46, mod="bedroom")
proc("SHF-FLT-STR-120", "wall_shelf", "furniture", "STR", "Floating wall shelf, smoked oak, 120 cm",
     "رف جداري عائم، بلوط مدخن، 120 سم", "shelf_floating", {"W": 1.2, "D": 0.24, "T": 0.04},
     {"wood": WOOD + LAQ}, {"wood": SMK}, MO + ["scandinavian"], MBR + ["living", "home_office"], "economy", 380, C(),
     "Floating shelf 1200 x 240 x 40 mm: solid smoked oak on a concealed steel bracket rated 25 kg.",
     "رف عائم 1200 × 240 × 40 مم: بلوط مدخن صلب على حامل فولاذي مخفي لحمولة 25 كغ.",
     mod="bedroom")

# ================================================================== SEATING / TABLES
proc("ARM-BRL-CRV-088", "armchair", "furniture", "CRV", "Swivel barrel lounge chair, oat, black disc base",
     "كرسي استرخاء أسطواني دوار، بلون الشوفان، قاعدة قرصية سوداء", "chair_barrel", {},
     {"fabric": UPH, "cushion": UPH, "metal": [BLK, BRS]}, {"fabric": OAT, "cushion": OAT, "metal": BLK},
     MO + ["warm_contemporary"], MBR + ["living"], "mid", 2900, C(0.6),
     "Lounge chair 880 x 850 x 720 mm, seat height about 430 mm: continuous curved back and arms, fully upholstered in oat woven fabric, loose seat cushion, 360-degree swivel on a black powder-coated steel disc base.",
     "كرسي استرخاء 880 × 850 × 720 مم وارتفاع الجلوس حوالي 430 مم: ظهر وذراعان بانحناء متصل، منجد بالكامل بقماش منسوج بلون الشوفان، وسادة جلوس منفصلة، ودوران 360 درجة على قاعدة قرصية فولاذية بطلاء أسود.",
     seats=1, seat_h=0.43)
proc("POF-STN-CRV-045", "pouf", "furniture", "CRV", "Drum ottoman, stone grey, black base ring, 45 cm",
     "بوف أسطواني، رمادي حجري، قاعدة حلقية سوداء، 45 سم", "pouf_drum", {},
     {"fabric": UPH, "metal": [BLK, BRS]}, {"fabric": STN, "metal": BLK},
     MO, MBR + ["living"], "economy", 690, C(0.4),
     "Round ottoman diameter 450 mm, height 430 mm: stone-grey linen-look fabric with piping top and bottom, high-density foam, recessed black base ring.",
     "بوف دائري بقطر 450 مم وارتفاع 430 مم: قماش بمظهر الكتان رمادي حجري مع حواف بارزة أعلى وأسفل، إسفنج عالي الكثافة، وقاعدة حلقية سوداء غائرة.",
     seats=1, mod="entrance")
proc("STB-TRV-CRV-040", "side_table", "furniture", "CRV", "Travertine drum side table, 40 cm",
     "طاولة جانبية أسطوانية من الترافرتين، 40 سم", "side_table_drum", {},
     {"stone": STONE}, {"stone": TRV}, MO + ["warm_contemporary"], MBR + ["living"], "mid", 1250, C(0.3),
     "Side table diameter 400 mm, height 480 mm: one-piece honed and filled travertine drum with softly radiused edges; weight about 70 kg.",
     "طاولة جانبية بقطر 400 مم وارتفاع 480 مم: أسطوانة ترافرتين مصقول ومعبأ قطعة واحدة بحواف مستديرة قليلًا؛ الوزن حوالي 70 كغ.")

# ================================================================== LIGHTING
proc("PND-GLB-CRV-025", "pendant", "lighting", "CRV", "Opal glass globe bedside pendant, 25 cm",
     "إضاءة معلقة جانبية بكرة زجاج أوبال، 25 سم", "pendant_globe", {},
     {"glass": [OPL], "metal": [BLK, BRS]}, {"glass": OPL, "metal": BLK},
     MO, MBR + ["dining"], "economy", 480, C(),
     "Pendant: opal glass globe diameter 250 mm, black metal neck and canopy 120 mm, drop 900 mm (adjustable), E27 LED 7 W 2700 K. Hang a pair beside the bed with the globe bottom at about 600 mm above the nightstand.",
     "إضاءة معلقة: كرة زجاج أوبال بقطر 250 مم، رقبة وقاعدة سقفية سوداء 120 مم، تدلي 900 مم (قابل للتعديل)، لمبة E27 LED بقدرة 7 واط و2700 كلفن. تُعلّق كزوج بجانب السرير بحيث يكون أسفل الكرة على ارتفاع حوالي 600 مم فوق الكومودينو.")
proc("TLP-CYL-CRV-016", "table_lamp", "lighting", "CRV", "Opal cylinder table lamp, black base, 45 cm",
     "أباجورة طاولة بأسطوانة أوبال وقاعدة سوداء، 45 سم", "table_lamp_cyl", {},
     {"metal": [BLK, BRS], "glass": [OPL], "bulb": [BLB]}, {"metal": BLK, "glass": OPL, "bulb": BLB},
     MO, MBR + ["living", "home_office"], "economy", 420, C(),
     "Table lamp diameter 160 mm, height 450 mm: black steel disc base and stem, opal glass cylinder shade 140 x 220 mm, E27 LED 6 W 2700 K, touch dimmer.",
     "أباجورة طاولة بقطر 160 مم وارتفاع 450 مم: قاعدة قرصية وساق من الفولاذ الأسود، غطاء أسطواني من زجاج الأوبال 140 × 220 مم، لمبة E27 LED بقدرة 6 واط و2700 كلفن، ومفتاح تعتيم باللمس.")
proc("WSC-LIN-STR-060", "wall_sconce", "lighting", "STR", "Linear LED wall light, black, 60 cm",
     "إضاءة جدارية خطية LED، أسود، 60 سم", "wall_linear", {},
     {"metal": [BLK, BRS], "glass": [OPL]}, {"metal": BLK, "glass": OPL},
     MO, MBR + ["living", "entrance"], "economy", 520, C(),
     "Wall light 600 x 70 x 60 mm: black extruded aluminium profile with opal diffuser, up and down light, integrated LED 12 W 3000 K, dimmable; mount above the headboard or a picture.",
     "إضاءة جدارية 600 × 70 × 60 مم: بروفايل ألمنيوم أسود مع ناشر ضوء أوبال، إضاءة لأعلى ولأسفل، LED مدمج 12 واط و3000 كلفن قابل للتعتيم؛ تُركّب فوق لوح السرير أو لوحة.")
proc("WSC-SWG-STR-011", "wall_sconce", "lighting", "STR", "Swing-arm reading wall light, black",
     "إضاءة قراءة جدارية بذراع متحركة، أسود", "wall_reading_lamp", {},
     {"metal": [BLK, BRS], "glass": [OPL, GLS]}, {"metal": BLK, "glass": OPL},
     MO, MBR, "economy", 450, C(),
     "Reading wall light: black round backplate 110 mm, swing arm 380 mm, opal glass diffuser, LED 6 W 2700 K, switch on the head. Mount at about 1.0 m above the mattress top.",
     "إضاءة قراءة جدارية: قاعدة دائرية سوداء 110 مم، ذراع متحركة 380 مم، ناشر من زجاج الأوبال، LED بقدرة 6 واط و2700 كلفن، ومفتاح على الرأس. تُركّب على ارتفاع حوالي 1.0 م فوق سطح المرتبة.",
     mod="bedroom")
proc("FLP-ARC-CRV-165", "floor_lamp", "lighting", "CRV", "Arc floor lamp, black, marble base, 186 cm",
     "أباجورة أرضية مقوسة، أسود، قاعدة رخام، 186 سم", "floor_lamp_arc", {},
     {"base": STONE, "metal": [BLK, BRS], "bulb": [BLB]}, {"base": MW, "metal": BLK, "bulb": BLB},
     MO, MBR + ["living"], "mid", 1650, C(0.3),
     "Arc floor lamp overall 400 x 1650 x 1860 mm (height 1860, reach 1650): white marble block base, black steel arc and dome shade 400 mm, E27 LED 9 W 2700 K, foot dimmer.",
     "أباجورة أرضية مقوسة بأبعاد كلية 400 × 1650 × 1860 مم (ارتفاع 1860 وامتداد 1650): قاعدة مكعبة من الرخام الأبيض، قوس فولاذي أسود وغطاء قبة 400 مم، لمبة E27 LED بقدرة 9 واط و2700 كلفن، ومفتاح تعتيم بالقدم.",
     mod="dining_office")
proc("CLG-OPL-CRV-045", "ceiling_light", "lighting", "CRV", "Flush ceiling light, opal glass, black rim, 45 cm",
     "إضاءة سقفية ملاصقة، زجاج أوبال، إطار أسود، 45 سم", "ceiling_flush", {},
     {"metal": [BLK, BRS], "glass": [OPL]}, {"metal": BLK, "glass": OPL},
     MO, MBR + ["entrance", "home_office"], "economy", 550, C(),
     "Flush ceiling light diameter 450 mm, height 155 mm: opal glass dome on a black steel ring, integrated LED 24 W 3000 K, dimmable.",
     "إضاءة سقفية ملاصقة بقطر 450 مم وارتفاع 155 مم: قبة زجاج أوبال على حلقة فولاذية سوداء، LED مدمج 24 واط و3000 كلفن قابل للتعتيم.",
     mod="bedroom")
# ================================================================== TEXTILES
proc("RUG-MOD-STR-340", "rug", "textiles", "STR", "Modern abstract wool rug, ivory and greige, 240 x 340",
     "سجادة صوف تجريدية حديثة، عاجي وجريج، 240 × 340", "rug_plain", {"W": 2.4, "L": 3.4, "t": 0.012},
     {"fabric": [MOD]}, {"fabric": MOD}, MO + ["warm_contemporary"], MBR + ["living"], "premium", 4600, C(),
     "Rug 2400 x 3400 x 12 mm: hand-tufted New Zealand wool, low cut pile, ivory field with greige and charcoal arcs and a caramel diagonal band (original design); sized to sit under a king bed and both nightstands.",
     "سجادة 2400 × 3400 × 12 مم: صوف نيوزيلندي معقود يدويًا بوبر قصير مقصوص، أرضية عاجية بأقواس جريج وفحمية وشريط قطري بلون الكراميل (تصميم أصلي)؛ مقاسها مناسب تحت سرير كينج والكومودينوين.",
     mod="bedroom")
proc("RUG-CHR-STR-240", "rug", "textiles", "STR", "Low-pile charcoal wool rug with ivory line, 170 x 240",
     "سجادة صوف فحمية قصيرة الوبر بخط عاجي، 170 × 240", "rug_plain", {"W": 1.7, "L": 2.4, "t": 0.01},
     {"fabric": [WRG2]}, {"fabric": WRG2}, MO, MBR + ["home_office"], "mid", 2100, C(),
     "Rug 1700 x 2400 x 10 mm: low cut-pile wool, charcoal field with an ivory inset line 120 mm from the edge; for a queen bed or a seating corner.",
     "سجادة 1700 × 2400 × 10 مم: صوف بوبر قصير مقصوص، أرضية فحمية بخط عاجي داخلي على بعد 120 مم من الحافة؛ لسرير 160 أو ركن جلوس.",
     mod="bedroom")
proc("CUR-BKO-STR-140", "curtain", "textiles", "STR", "Charcoal blackout ripple-fold curtain, 140 x 280",
     "ستارة معتمة فحمية بطيات متموجة، 140 × 280", "curtain", {"W": 1.4, "H": 2.8},
     {"fabric": UPH + [WHT]}, {"fabric": CHR}, MO, MBR, "mid", 790, C(),
     "Curtain panel finished 1400 x 2800 mm: charcoal woven polyester-linen face with a blackout lining, ripple-fold tape on a ceiling track (motorised option); price per panel, made to measure.",
     "ستارة بمقاس نهائي 1400 × 2800 مم: وجه منسوج من البوليستر والكتان فحمي مع بطانة معتمة، شريط طيات متموجة على مجرى سقفي (مع خيار المحرك)؛ السعر لكل ستارة، تفصيل حسب المقاس.",
     mod="drape")
proc("CUR-WHT-STR-140", "curtain", "textiles", "STR", "Off-white linen ripple-fold curtain, 140 x 280",
     "ستارة كتان أوف وايت بطيات متموجة، 140 × 280", "curtain", {"W": 1.4, "H": 2.8, "seed": 9},
     {"fabric": [WHT] + UPH}, {"fabric": WHT}, MO + ["scandinavian"], MBR + ["living"], "mid", 620, C(),
     "Curtain panel finished 1400 x 2800 mm: off-white linen-blend, unlined (layer in front of the blackout panel on a double track); price per panel, made to measure.",
     "ستارة بمقاس نهائي 1400 × 2800 مم: مزيج كتان أوف وايت بدون بطانة (تُركّب أمام الستارة المعتمة على مجرى مزدوج)؛ السعر لكل ستارة، تفصيل حسب المقاس.",
     mod="drape")
proc("CUS-SET-STR-055", "throw_cushion", "textiles", "STR", "Bed cushion set, stone and charcoal",
     "طقم وسائد سرير، رمادي حجري وفحمي", "cushion_set", {},
     {"cushion": UPH, "fabric": UPH + [WHT]}, {"cushion": STN, "fabric": CHR},
     MO, MBR, "economy", 380, C(),
     "Cushion set: two large square cushions and one lumbar cushion in stone-grey and charcoal linen-look covers with feather-blend pads, hidden zips.",
     "طقم وسائد: وسادتان مربعتان كبيرتان ووسادة مستطيلة بأغطية بمظهر الكتان رمادي حجري وفحمي مع حشوات مخلوطة بالريش وسحابات مخفية.",
     mod="bedroom")

# ================================================================== DECOR
proc("MIR-LED-CRV-080", "mirror", "decor", "CRV", "Round backlit LED mirror, 80 cm",
     "مرآة دائرية بإضاءة خلفية LED، 80 سم", "mirror_led", {},
     {"mirror": [MIR], "body": [CHP, BLK], "bulb": [BLB]}, {"mirror": MIR, "body": CHP, "bulb": BLB},
     MO, MBR + ["entrance"], "mid", 950, C(),
     "Wall mirror diameter 800 mm, depth 46 mm: 5 mm silver mirror on a set-back backplate with a warm 3000 K LED halo (dimmable, wall switch or touch sensor), hardwired.",
     "مرآة جدارية بقطر 800 مم وعمق 46 مم: مرآة فضية 5 مم على قاعدة خلفية غائرة مع هالة LED دافئة 3000 كلفن (قابلة للتعتيم، بمفتاح جداري أو حساس لمس)، توصيل كهربائي ثابت.")
proc("MIR-FLR-STR-060", "mirror", "decor", "STR", "Black-framed floor leaner mirror, 60 x 180",
     "مرآة أرضية مائلة بإطار أسود، 60 × 180", "mirror_floor", {},
     {"frame": [BLK] + WOOD, "glass": [MIR]}, {"frame": BLK, "glass": MIR},
     MO, MBR + ["entrance"], "mid", 890, C(0.5),
     "Floor mirror 600 x 1800 mm, slim black frame 45 mm, 5 mm silver mirror; leans about 8 degrees against the wall; wall safety strap.",
     "مرآة أرضية 600 × 1800 مم بإطار أسود رفيع 45 مم ومرآة فضية 5 مم؛ تميل حوالي 8 درجات على الحائط؛ مع حزام أمان جداري.",
     mod="bedroom")
proc("ART-LIN-STR-060", "wall_art", "decor", "STR", "Single-line abstract print, black frame, 60 x 80",
     "لوحة تجريدية بخط واحد بإطار أسود، 60 × 80", "canvas_framed", {"W": 0.6, "H": 0.8},
     {"panel": [ALIN], "wood": [BLK] + WOOD}, {"panel": ALIN, "wood": BLK},
     MO, MBR + ["living", "entrance"], "economy", 450, C(),
     "Framed print 600 x 800 mm in a slim black floater frame (outer 666 x 866 x 45 mm): single continuous black line and a terracotta circle on warm white; original artwork owned by the library.",
     "لوحة مطبوعة 600 × 800 مم في إطار عائم أسود رفيع (المقاس الخارجي 666 × 866 × 45 مم): خط أسود متصل ودائرة بلون الطين على أرضية بيضاء دافئة؛ تصميم أصلي مملوك للمكتبة.",
     mod="bedroom")
proc("ART-TON-STR-060", "wall_art", "decor", "STR", "Tonal blocks painting, smoked oak frame, 60 x 80",
     "لوحة بكتل لونية بإطار بلوط مدخن، 60 × 80", "canvas_framed", {"W": 0.6, "H": 0.8},
     {"panel": [ATON], "wood": WOOD + [BLK]}, {"panel": ATON, "wood": SMK},
     MO + ["warm_contemporary"], MBR + ["living"], "economy", 480, C(),
     "Canvas 600 x 800 mm in a smoked-oak floater frame (outer 666 x 866 x 45 mm): overlapping tonal blocks in charcoal, greige, sand and caramel; original artwork owned by the library (giclée on canvas for supply).",
     "لوحة على قماش 600 × 800 مم في إطار عائم من البلوط المدخن (المقاس الخارجي 666 × 866 × 45 مم): كتل لونية متداخلة بالفحمي والجريج والرملي والكراميل؛ تصميم أصلي مملوك للمكتبة (تُورَّد مطبوعة على قماش).",
     mod="bedroom")
proc("VAS-MOD-CRV-055", "vase", "decor", "CRV", "Set of three matt white ceramic vessels",
     "طقم ثلاث أوانٍ خزفية بيضاء مطفية", "vases_modern", {},
     {"ceramic": [CER]}, {"ceramic": CER}, MO + ["scandinavian"], MBR + ["living", "dining"], "economy", 360, C(),
     "Three matt glazed stoneware vessels: cylinder 124 x 410 mm, sphere vase 260 x 262 mm and low bottle 190 x 175 mm; watertight.",
     "ثلاث أوانٍ من الخزف الحجري بطلاء مطفي: أسطوانة 124 × 410 مم، مزهرية كروية 260 × 262 مم، وزجاجة منخفضة 190 × 175 مم؛ مانعة لتسرب الماء.")
proc("SCU-LOP-CRV-016", "sculpture", "decor", "CRV", "Abstract steel loop sculpture on travertine, 42 cm",
     "مجسم تجريدي من حلقة فولاذية على قاعدة ترافرتين، 42 سم", "sculpture_loop", {},
     {"metal": [BLK, BRS], "stone": STONE}, {"metal": BLK, "stone": TRV},
     MO, MBR + ["living", "home_office"], "economy", 520, C(),
     "Sculpture about 230 x 160 x 410 mm: an open twisted loop of black powder-coated steel rod 20 mm pinned into a honed travertine block 160 x 160 x 60 mm.",
     "مجسم بأبعاد حوالي 230 × 160 × 410 مم: حلقة ملتوية مفتوحة من قضيب فولاذي 20 مم بطلاء أسود مثبتة في قاعدة ترافرتين مصقول 160 × 160 × 60 مم.")
proc("CLK-MIN-CRV-040", "clock", "decor", "CRV", "Minimal wall clock, smoked oak, 40 cm",
     "ساعة حائط بسيطة، بلوط مدخن، 40 سم", "wall_clock_minimal", {},
     {"wood": WOOD + [BLK], "panel": LAQ, "metal": [BLK, BRS]}, {"wood": SMK, "panel": CHP, "metal": BRS},
     MO, MBR + ["home_office", "living"], "economy", 260, C(),
     "Wall clock diameter 400 mm, depth 45 mm: smoked-oak rim, charcoal face without numerals, brass hands, silent sweep quartz movement.",
     "ساعة حائط بقطر 400 مم وعمق 45 مم: إطار من البلوط المدخن، وجه فحمي بدون أرقام، عقارب نحاسية، وحركة كوارتز صامتة.",
     mod="dining_office")

# ================================================================== ARCHITECTURAL
proc("WPN-SLT-STR-060", "wall_panel", "architectural", "STR", "Acoustic slat wall panel, smoked oak on black felt, 60 x 260",
     "لوح جداري عازل للصوت بشرائح بلوط مدخن على لباد أسود، 60 × 260", "wall_slat", {},
     {"panel": [CHR, CHP], "wood": WOOD + [BLK]}, {"panel": CHP, "wood": SMK},
     MO + ["scandinavian"], MBR + ["living", "home_office"], "mid", 520, C(),
     "Acoustic panel 600 x 2600 x 30 mm: smoked-oak veneer MDF slats 27 x 21 mm at 40 mm pitch on 9 mm black recycled-PET acoustic felt (NRC about 0.85 on battens); repeat side by side, screwed to the wall. Price per panel, supply only.",
     "لوح عازل للصوت 600 × 2600 × 30 مم: شرائح MDF بقشرة البلوط المدخن 27 × 21 مم بمسافة 40 مم على لباد أسود عازل من PET معاد تدويره بسماكة 9 مم (معامل امتصاص حوالي 0.85 على دعامات)؛ يتكرر جنبًا إلى جنب ويُثبت بالبراغي على الحائط. السعر للوح، توريد فقط.",
     vgrain=["wood"])
proc("DOR-FLS-STR-090", "door", "architectural", "STR", "Flush frameless interior door set, greige lacquer, 90 x 240",
     "طقم باب داخلي مسطح بإطار مخفي، لاكيه جريج، 90 × 240", "door_flush", {},
     {"door": LAQ + WOOD, "frame": [BLK, CHP, PW], "handle": [BLK, BRS]}, {"door": GRG, "frame": CHP, "handle": BLK},
     MO, MBR + ["living", "home_office"], "premium", 3400, C(0.9),
     "Interior door set: solid-core flush leaf 900 x 2400 x 45 mm in greige satin lacquer, concealed (architrave-free) aluminium frame for a 150 mm wall with 3 mm shadow gaps, concealed hinges, magnetic latch, slim black lever on a round rose. Structural opening about 960 x 2430 mm; plaster finished to the frame.",
     "طقم باب داخلي: ضلفة مسطحة مصمتة 900 × 2400 × 45 مم بلاكيه جريج نصف لامع، إطار ألمنيوم مخفي (بدون إطار زخرفي) لجدار 150 مم مع فواصل ظل 3 مم، مفصلات مخفية، قفل مغناطيسي، ومقبض أسود رفيع على قاعدة دائرية. الفتحة الإنشائية حوالي 960 × 2430 مم؛ يُنهى اللياسة حتى الإطار.",
     vgrain=["door"])

json.dump({"batch": "08-master-bedroom-modern",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail and joinery ranges for comparable products (IKEA KSA, Home Centre, Pan Home, Riyadh and Jeddah joinery workshops, lighting showrooms), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_08_bedroom_modern.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
