"""Writes batch_05_children_bedroom.json (children's bedroom, Scandinavian, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_05.py
Safety notes in the texts describe design intent; conformity to EN 716 (cots), EN 747 (bunk
beds) and the SASO children's-furniture requirements must be certified by the manufacturer."""
import json, os

OAK, WAL = "MAT-WOD-OAK-068", "MAT-WOD-WAL-066"
PW, PS, PB = "MAT-PNT-WHT-001", "MAT-PNT-SGE-001", "MAT-PNT-BLS-001"
SGE, BLS, SKY, MUS = "MAT-FAB-SGE-066", "MAT-FAB-BLS-066", "MAT-FAB-SKY-066", "MAT-FAB-MUS-066"
WHT, OAT, LIN = "MAT-FAB-WHT-066", "MAT-FAB-OAT-066", "MAT-FAB-LIN-066"
OPL, GLS, MIR, BLB, CER = "MAT-GLS-OPL-001", "MAT-GLS-CLR-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001", "MAT-CER-WHT-001"
BLK, BRS, JUT = "MAT-MET-BLK-046", "MAT-MET-BRS-007", "MAT-TEX-JUT-001"
KRUG, ART1, ART2, ART3 = "MAT-TEX-KID-001", "MAT-ART-KID-001", "MAT-ART-KID-002", "MAT-ART-KID-003"
PAINT = [PW, PS, PB]
BEDS = [WHT, SGE, BLS, SKY, MUS]
SC = ["scandinavian"]
KID = ["children_bedroom"]
O = ["original"]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, vgrain=None, mod="kids"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})


def ph(code, typ, section, fam, en, ar, pid, seg, slots, styles, rooms, tier, price, clr, spec_en, spec_ar, res="2k", rot=0):
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": {"kind": "polyhaven", "id": pid, "res": res, "rot_z": rot, "segment": seg},
                  "slots": slots, "default_materials": {k: "original" for k in slots}, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})


SAFE_EN = " Child-safe design intent: rounded corners and edges, water-based low-VOC finishes; certification to the applicable standard is the manufacturer's responsibility."
SAFE_AR = " تصميم موجّه لسلامة الأطفال: زوايا وحواف مستديرة وتشطيبات مائية منخفضة الانبعاثات؛ شهادة المطابقة للمواصفة المعنية مسؤولية المصنّع."
TIP_EN = " Supplied with an anti-tip wall fixing kit, which must be installed."
TIP_AR = " يُورَّد مع طقم تثبيت جداري مانع للانقلاب ويجب تركيبه."

# ================================================================== BEDS
proc("BED-SGL-STR-090", "bed", "furniture", "STR", "Solid oak single bed with round cut-out headboard, 90 x 190",
     "سرير مفرد من البلوط الصلب بلوح رأس بفتحة دائرية، 90 × 190", "bed_single", {},
     {"wood": [OAK, PW, PS], "bedding": BEDS}, {"wood": OAK, "bedding": WHT}, SC + ["modern"], KID, "mid", 1900, C(0.6, 0, 0.6),
     "Single bed for a 900 x 1900 mm mattress, frame 960 x 1960 x 800 mm (about 1220 x 2090 mm with the duvet as shown): solid-oak headboard (800 mm) with a round cut-out and footboard (500 mm), both with 100 mm corner radii, side rails, slatted deck at 210 mm, mattress top about 370 mm. Shown made up (mattress, duvet, pillow; bedding priced separately)." + SAFE_EN,
     "سرير مفرد لمرتبة 900 × 1900 مم، مقاس الإطار 960 × 1960 × 800 مم (حوالي 1220 × 2090 مم مع اللحاف كما هو معروض): لوح رأس من البلوط الصلب (800 مم) بفتحة دائرية ولوح قدم (500 مم) بزوايا مستديرة بنصف قطر 100 مم، جوانب، وقاعدة شرائح على ارتفاع 210 مم، وسطح المرتبة حوالي 370 مم. معروض مع المفروشات (تُسعّر منفصلة)." + SAFE_AR)
proc("BED-HSE-STR-090", "bed", "furniture", "STR", "House-frame floor bed, solid pine-oak, 90 x 200",
     "سرير أرضي بإطار على شكل بيت من الخشب الصلب، 90 × 200", "bed_house", {},
     {"wood": [OAK, PW], "bedding": BEDS}, {"wood": OAK, "bedding": SKY}, SC + ["bohemian"], KID, "mid", 2300, C(0.6, 0, 0.6),
     "Montessori-style house bed for a 900 x 2000 mm mattress, frame about 990 x 2090 x 1670 mm: low 100 mm solid-wood base frame (mattress top about 210 mm, easy for toddlers to climb in and out), four 45 mm corner posts, gable rafters and ridge beam. Shown made up; canopy fabric not included." + SAFE_EN,
     "سرير بنمط مونتيسوري على شكل بيت لمرتبة 900 × 2000 مم، مقاس الإطار حوالي 990 × 2090 × 1670 مم: قاعدة منخفضة من الخشب الصلب بارتفاع 100 مم (سطح المرتبة حوالي 210 مم ليسهل على الطفل الصعود والنزول)، أربعة أعمدة 45 مم، وعوارض سقف مائلة وعارضة علوية. معروض مع المفروشات." + SAFE_AR)
proc("BED-BNK-STR-090", "bed", "furniture", "STR", "Bunk bed with ladder and guard rails, white and oak, 90 x 190",
     "سرير بطابقين مع سلم وحواجز حماية، أبيض وبلوط، 90 × 190", "bed_bunk", {},
     {"frame": PAINT, "wood": [OAK], "bedding": BEDS}, {"frame": PW, "wood": OAK, "bedding": SGE}, SC + ["modern"], KID, "premium", 3900, C(0.8, 0, 0.6),
     "Bunk bed for two 900 x 1900 mm mattresses (max. 120 mm thick), overall about 1075 x 2010 x 1600 mm (including ladder): white-lacquered 55 mm posts, lower deck at 180 mm, upper deck at 1040 mm, upper guard rails on all four sides with tops 300 mm above the deck (at least 160 mm above the mattress), ladder opening about 420 mm, solid-oak ladder with flat treads. Upper bunk for children aged 6 and over only. Designed to the key dimensions of EN 747-1; certification by the manufacturer required." + SAFE_EN + TIP_EN,
     "سرير بطابقين لمرتبتين 900 × 1900 مم (بسماكة 120 مم كحد أقصى)، المقاس الكلي حوالي 1075 × 2010 × 1600 مم (مع السلم): أعمدة مطلية بالأبيض 55 مم، القاعدة السفلية على ارتفاع 180 مم والعلوية على 1040 مم، حواجز حماية على الجوانب الأربعة للطابق العلوي بارتفاع 300 مم فوق القاعدة (160 مم على الأقل فوق المرتبة)، فتحة سلم حوالي 420 مم، وسلم من البلوط الصلب بدرجات مسطحة. الطابق العلوي للأطفال من عمر 6 سنوات فأكثر فقط. مصمم وفق الأبعاد الأساسية للمواصفة EN 747-1؛ ويلزم اعتماد من المصنّع." + SAFE_AR + TIP_AR)
proc("CRB-SLT-STR-060", "cot", "furniture", "STR", "Baby cot with round oak slats, white, 60 x 120",
     "سرير رضيع بقضبان دائرية من البلوط، أبيض، 60 × 120", "cot", {},
     {"frame": PAINT, "wood": [OAK, PW], "bedding": BEDS}, {"frame": PW, "wood": OAK, "bedding": WHT}, SC + ["modern"], KID, "mid", 1700, C(0.6),
     "Cot for a 600 x 1200 mm mattress (max. 100 mm), overall about 1290 x 690 x 900 mm: white-lacquered posts and rails, 18 mm round solid-oak slats with about 55 mm clear gaps (EN 716 requires 45-65 mm), base adjustable in height (shown at 300 mm; lowest position once the baby can sit), no cut-outs or footholds. Mattress shown; certification to EN 716 by the manufacturer required." + SAFE_EN,
     "سرير رضيع لمرتبة 600 × 1200 مم (100 مم كحد أقصى)، المقاس الكلي حوالي 1290 × 690 × 900 مم: أعمدة وعوارض مطلية بالأبيض، قضبان دائرية من البلوط الصلب 18 مم بفراغات حوالي 55 مم (تشترط EN 716 من 45 إلى 65 مم)، قاعدة قابلة لتعديل الارتفاع (معروضة على 300 مم؛ تُخفض لأدنى وضع عندما يبدأ الطفل بالجلوس)، دون فتحات أو مواطئ قدم. يلزم اعتماد المصنّع وفق EN 716." + SAFE_AR)

# ================================================================== STORAGE
proc("NST-KID-CRV-040", "nightstand", "furniture", "CRV", "Rounded kids' nightstand, sage, oak legs",
     "طاولة سرير للأطفال بزوايا مستديرة، أخضر مريمي، بأرجل من البلوط", "nightstand_kid", {},
     {"body": PAINT, "drawer": PAINT, "handle": [OAK], "legs": [OAK]}, {"body": PS, "drawer": PS, "handle": OAK, "legs": OAK}, SC, KID, "economy", 520, C(0.4),
     "Nightstand 400 x 350 x 460 mm: painted MDF case with 50 mm rounded corners, one soft-close drawer over an open niche, turned oak knob, solid-oak legs." + SAFE_EN,
     "طاولة سرير 400 × 350 × 460 مم: هيكل MDF مطلي بزوايا مستديرة 50 مم، درج واحد بإغلاق هادئ فوق تجويف مفتوح، مقبض دائري من البلوط، وأرجل من البلوط الصلب." + SAFE_AR)
proc("WRD-ARC-CRV-100", "wardrobe", "furniture", "CRV", "Arched kids' wardrobe, two doors, 100 cm",
     "خزانة ملابس للأطفال بقمة مقوسة وبابين، 100 سم", "wardrobe_arch", {"H": 1.805},
     {"body": PAINT, "door": PAINT, "handle": [OAK], "legs": [OAK]}, {"body": PW, "door": PB, "handle": OAK, "legs": OAK}, SC + ["bohemian"], KID, "mid", 2600, C(0.8),
     "Wardrobe 1000 x 550 x 1800 mm with a full semicircular top: white-lacquered case, two blush-painted doors following the arch, oak knobs, oak legs; inside a hanging rail at child height and one shelf." + SAFE_EN + TIP_EN,
     "خزانة ملابس 1000 × 550 × 1800 مم بقمة نصف دائرية: هيكل مطلي بالأبيض، بابان بلون الوردي الفاتح يتبعان القوس، مقابض وأرجل من البلوط؛ وبالداخل قضيب تعليق بارتفاع مناسب للطفل ورف." + SAFE_AR + TIP_AR)
proc("DRS-CHG-STR-090", "dresser", "furniture", "STR", "Four-drawer dresser with changing-top rail, 90 cm",
     "خزانة أدراج بأربعة أدراج مع حاجز لتغيير الحفاض، 90 سم", "dresser_changing", {},
     {"body": PAINT, "drawer": PAINT, "handle": [OAK], "legs": [OAK], "wood": [OAK]}, {"body": PW, "drawer": PS, "handle": OAK, "legs": OAK, "wood": OAK}, SC, KID, "mid", 1900, C(0.8),
     "Dresser 900 x 500 x 860 mm: white-lacquered case on oak legs, two small and two large soft-close drawers in sage, oak knobs, removable 80 mm solid-oak changing rail on back and sides (use with a changing mat; never leave a baby unattended)." + SAFE_EN + TIP_EN,
     "خزانة أدراج 900 × 500 × 860 مم: هيكل مطلي بالأبيض على أرجل من البلوط، درجان صغيران ودرجان كبيران بإغلاق هادئ باللون المريمي، مقابض من البلوط، وحاجز تغيير قابل للفك من البلوط الصلب بارتفاع 80 مم على الخلف والجانبين (يُستخدم مع فرشة تغيير؛ لا يُترك الرضيع دون مراقبة)." + SAFE_AR + TIP_AR)
proc("BKC-LDG-STR-080", "bookcase", "furniture", "STR", "Front-facing book display, four ledges, oak",
     "مكتبة عرض أمامية للكتب بأربعة رفوف، بلوط", "bookcase_ledge", {},
     {"wood": [OAK, PW], "body": PAINT + [OAK]}, {"wood": OAK, "body": PW}, SC, KID, "economy", 690, C(0.6),
     "Book display 800 x 280 x 1000 mm: solid-oak sides with rounded tops, four sloped shelves with 50 mm front lips so covers face out (Montessori reading corner), back rail." + SAFE_EN + TIP_EN,
     "مكتبة عرض 800 × 280 × 1000 مم: جانبان من البلوط الصلب بقمم مستديرة، أربعة رفوف مائلة بحواف أمامية 50 مم لعرض أغلفة الكتب (ركن قراءة مونتيسوري)، وعارضة خلفية." + SAFE_AR + TIP_AR)
proc("STG-CUB-STR-106", "storage_unit", "furniture", "STR", "Cube storage unit 3 x 2 with fabric bins",
     "وحدة تخزين مكعبات 3 × 2 مع صناديق قماشية", "cube_storage", {},
     {"wood": [OAK, PW], "fabric": [SGE, BLS, SKY, MUS, OAT]}, {"wood": OAK, "fabric": SGE}, SC + ["modern"], KID + ["living"], "economy", 750, C(0.6),
     "Storage unit 1062 x 350 x 754 mm: oak-veneered 18 mm board, six 330 mm cubes on low round feet, three soft fabric bins with pull loops in the bottom row." + SAFE_EN + TIP_EN,
     "وحدة تخزين 1062 × 350 × 754 مم: ألواح بقشرة البلوط 18 مم، ستة مكعبات 330 مم على أقدام دائرية منخفضة، وثلاثة صناديق قماشية بحلقات سحب في الصف السفلي." + SAFE_AR + TIP_AR)
proc("BEN-TOY-STR-090", "bench", "furniture", "STR", "Toy chest bench with cushion, 90 cm",
     "صندوق ألعاب ومقعد مع وسادة، 90 سم", "toy_chest_bench", {},
     {"body": PAINT, "wood": [OAK], "fabric": BEDS[1:] + [OAT]}, {"body": PW, "wood": OAK, "fabric": BLS}, SC, KID + ["entrance"], "economy", 890, C(0.6),
     "Toy chest 920 x 430 x 470 mm including grips (seat height about 470 mm): white-lacquered box with rounded edges, oak lid on soft-close lid stays with a finger-safe gap, 60 mm upholstered seat pad, side hand grips." + SAFE_EN,
     "صندوق ألعاب 920 × 430 × 470 مم مع المقابض (ارتفاع الجلوس حوالي 470 مم): صندوق مطلي بالأبيض بحواف مستديرة، غطاء من البلوط بمفصلات إغلاق هادئ مع فراغ آمن للأصابع، وسادة مقعد منجدة 60 مم، ومقابض جانبية." + SAFE_AR, seats=2)
proc("SHF-CLD-CRV-062", "wall_shelf", "furniture", "CRV", "Cloud wall shelf, white",
     "رف جداري على شكل غيمة، أبيض", "shelf_cloud", {},
     {"body": PAINT}, {"body": PW}, SC, KID, "economy", 180, C(),
     "Wall shelf 620 x 120 x 360 mm: cloud-outline frame in 16 mm painted MDF with a back panel, concealed fixings; load 5 kg." + SAFE_EN,
     "رف جداري 620 × 120 × 360 مم: إطار على شكل غيمة من MDF مطلي 16 مم مع لوح خلفي وتثبيت مخفي؛ حمولة 5 كجم." + SAFE_AR)
proc("SHF-HSE-STR-040", "wall_shelf", "furniture", "STR", "House-shaped wall shelf, oak",
     "رف جداري على شكل بيت، بلوط", "shelf_house", {},
     {"wood": [OAK, PW, PS]}, {"wood": OAK}, SC, KID, "economy", 160, C(),
     "Wall shelf 400 x 120 x 520 mm: solid-oak house outline with a pitched roof and one middle shelf, concealed fixings; load 4 kg." + SAFE_EN,
     "رف جداري 400 × 120 × 520 مم: إطار من البلوط الصلب على شكل بيت بسقف مائل ورف أوسط، تثبيت مخفي؛ حمولة 4 كجم." + SAFE_AR)
proc("HKR-PEG-STR-060", "coat_hook", "furniture", "STR", "Oak peg rail, four pegs, 60 cm",
     "علاقة جدارية من البلوط بأربعة أوتاد، 60 سم", "peg_rail", {},
     {"wood": [OAK, PW, PS]}, {"wood": OAK}, SC, KID + ["entrance"], "economy", 120, C(),
     "Peg rail 600 x 104 x 90 mm: solid-oak board, four turned oak pegs with rounded heads (no sharp hooks), two screw fixings." + SAFE_EN,
     "علاقة جدارية 600 × 104 × 90 مم: لوح من البلوط الصلب وأربعة أوتاد مخروطة من البلوط برؤوس مستديرة (بدون خطافات حادة)، وتثبيت ببرغيين." + SAFE_AR)

# ================================================================== TABLES / SEATING
proc("DSK-KID-STR-100", "desk", "furniture", "STR", "Kids' desk with drawer, oak, 100 cm",
     "مكتب دراسة للأطفال بدرج، بلوط، 100 سم", "desk_kid", {},
     {"top": [OAK, PW], "drawer": PAINT, "handle": [OAK], "legs": [OAK]}, {"top": OAK, "drawer": PW, "handle": OAK, "legs": OAK}, SC + ["modern"], KID + ["home_office"], "mid", 1100, C(0.7),
     "Kids' desk 1000 x 550 x 640 mm (ages 6-10; pair with a 350 mm seat): oak-veneered top with 60 mm rounded corners, white drawer box with one drawer, splayed solid-oak legs." + SAFE_EN,
     "مكتب للأطفال 1000 × 550 × 640 مم (من 6 إلى 10 سنوات؛ مع كرسي بارتفاع 350 مم): سطح بقشرة البلوط بزوايا مستديرة 60 مم، صندوق درج أبيض، وأرجل مائلة من البلوط الصلب." + SAFE_AR)
proc("KCH-WOD-CRV-036", "kids_chair", "furniture", "CRV", "Kids' oak chair with curved back rail",
     "كرسي أطفال من البلوط بظهر منحني", "chair_kid", {},
     {"wood": [OAK, PW, PS, PB]}, {"wood": OAK}, SC, KID, "economy", 320, C(0.4),
     "Kids' chair 360 x 360 x 610 mm, seat height 350 mm (ages 6-10): solid-oak seat with rounded corners, splayed legs with side stretchers, curved back rail on two spindles." + SAFE_EN,
     "كرسي أطفال 360 × 360 × 610 مم بارتفاع جلوس 350 مم (من 6 إلى 10 سنوات): مقعد من البلوط الصلب بزوايا مستديرة، أرجل مائلة مع عوارض جانبية، وظهر منحني على عمودين." + SAFE_AR, seats=1)
proc("PTB-RND-CRV-060", "play_table", "furniture", "CRV", "Round play table, 60 cm",
     "طاولة لعب دائرية، 60 سم", "play_table_round", {},
     {"top": PAINT + [OAK], "legs": [OAK]}, {"top": PW, "legs": OAK}, SC, KID, "economy", 420, C(0.5, 0.5, 0.5, 0.5),
     "Play table, diameter 600 mm, height 460 mm (ages 2-6, for 260-280 mm stools): painted top with a softened edge, four splayed solid-oak legs." + SAFE_EN,
     "طاولة لعب بقطر 600 مم وارتفاع 460 مم (من 2 إلى 6 سنوات، مع مقاعد 260-280 مم): سطح مطلي بحافة ناعمة، وأربع أرجل مائلة من البلوط الصلب." + SAFE_AR)
proc("STL-KID-CRV-028", "stool", "furniture", "CRV", "Kids' three-leg stool, 28 cm",
     "مقعد أطفال بثلاث أرجل، 28 سم", "stool_kid", {},
     {"top": PAINT + [OAK], "legs": [OAK]}, {"top": PS, "legs": OAK}, SC, KID, "economy", 150, C(0.3),
     "Stool, diameter 280 mm, seat height 280 mm: painted round seat with a softened edge on three splayed solid-oak legs." + SAFE_EN,
     "مقعد بقطر 280 مم وارتفاع 280 مم: مقعد دائري مطلي بحافة ناعمة على ثلاث أرجل مائلة من البلوط الصلب." + SAFE_AR)
proc("STL-STP-STR-040", "step_stool", "furniture", "STR", "Two-step stool with hand-hold, birch and oak",
     "سلم صغير بدرجتين مع مقبض، بتولا وبلوط", "step_stool", {},
     {"body": PAINT + [OAK], "wood": [OAK]}, {"body": PS, "wood": OAK}, SC, KID, "economy", 260, C(0.5),
     "Step stool 400 x 370 x 400 mm: painted birch-plywood sides with a hand-hold cut-out, two solid-oak treads at 200 and 400 mm, max. load 100 kg." + SAFE_EN,
     "سلم صغير 400 × 370 × 400 مم: جانبان من خشب البتولا المطلي بفتحة للإمساك، ودرجتان من البلوط الصلب على 200 و400 مم، حمولة قصوى 100 كجم." + SAFE_AR)
proc("KAR-TUB-CRV-050", "kids_armchair", "furniture", "CRV", "Kids' tub armchair, upholstered",
     "كرسي أطفال بذراعين منجد", "armchair_kid", {},
     {"fabric": BEDS[1:] + [OAT], "legs": [OAK]}, {"fabric": MUS, "legs": OAK}, SC + ["bohemian"], KID, "economy", 650, C(0.5),
     "Kids' armchair 500 x 450 x 560 mm, seat height about 270 mm (ages 2-6): continuous curved upholstered back and arms, welted seat cushion, short turned oak legs, removable washable cover." + SAFE_EN,
     "كرسي أطفال بذراعين 500 × 450 × 560 مم بارتفاع جلوس حوالي 270 مم (من 2 إلى 6 سنوات): ظهر وذراعان منحنيان في قطعة منجدة واحدة، وسادة مقعد بحواف بارزة، أرجل قصيرة مخروطة من البلوط، وغطاء قابل للفك والغسل." + SAFE_AR, seats=1)
proc("TNT-PLY-STR-110", "play_tent", "furniture", "STR", "A-frame play tent with floor mat",
     "خيمة لعب على شكل حرف A مع فرشة أرضية", "play_tent", {},
     {"wood": [OAK], "fabric": [WHT, OAT, LIN, SGE], "cushion": BEDS}, {"wood": OAK, "fabric": OAT, "cushion": SGE}, SC + ["bohemian"], KID, "economy", 590, C(0.8),
     "Play tent about 1170 x 1260 x 1420 mm: four oak poles crossed at the top and a ridge pole, cotton-canvas sides and closed back, front tie-back flaps, 40 mm padded floor mat." + SAFE_EN,
     "خيمة لعب حوالي 1170 × 1260 × 1420 مم: أربعة أعمدة من البلوط متقاطعة في الأعلى وعمود علوي، جوانب من قماش القطن وخلفية مغلقة، ستائر أمامية قابلة للربط، وفرشة أرضية مبطنة 40 مم." + SAFE_AR)
proc("POF-RND-CRV-050", "pouf", "furniture", "CRV", "Round upholstered pouf, 50 cm",
     "بوف دائري منجد، 50 سم", "pouf_round", {},
     {"fabric": BEDS[1:] + [OAT, LIN]}, {"fabric": BLS}, SC + ["bohemian"], KID + ["living"], "economy", 380, C(),
     "Pouf, diameter 510 mm, height 390 mm: foam-and-fibre fill, welted top and bottom seams, removable cover." + SAFE_EN,
     "بوف بقطر 510 مم وارتفاع 390 مم: حشوة إسفنج وألياف، خياطة بارزة أعلى وأسفل، وغطاء قابل للفك." + SAFE_AR)

# ================================================================== LIGHTING
proc("PND-LAN-CRV-050", "pendant", "lighting", "CRV", "Ribbed fabric sphere lantern pendant, 50 cm",
     "إضاءة معلقة كروية من القماش المضلع، 50 سم", "pendant_paper", {},
     {"shade": [WHT, OAT, SGE, BLS], "metal": [PW, BLK], "bulb": [BLB]}, {"shade": WHT, "metal": PW, "bulb": BLB}, SC + ["bohemian"], KID + ["master_bedroom", "living"], "economy", 350, C(),
     "Pendant, diameter 500 mm, drop 600 mm (adjustable): cotton shade over a ribbed wire frame, white cord and canopy, E27 LED max. 8 W 2700 K. Hang out of reach above the bed or play area.",
     "إضاءة معلقة بقطر 500 مم وتدلٍّ 600 مم (قابل للتعديل): غطاء قطني على إطار سلكي مضلع، سلك وقاعدة بيضاء، مصباح LED E27 بقدرة 8 واط كحد أقصى 2700 كلفن. تُعلّق بعيدًا عن متناول الطفل.")
proc("TLP-MSH-CRV-024", "table_lamp", "lighting", "CRV", "Mushroom table lamp, opal glass",
     "مصباح طاولة على شكل فطر، زجاج حليبي", "lamp_mushroom", {},
     {"glass": [OPL], "base": PAINT}, {"glass": OPL, "base": PS}, SC + ["modern"], KID + ["master_bedroom", "living"], "economy", 260, C(),
     "Table lamp, diameter 240 mm, height 300 mm: opal glass dome on a painted metal stem, warm 2700 K LED 4 W, dimmer on cord.",
     "مصباح طاولة بقطر 240 مم وارتفاع 300 مم: قبة زجاج حليبي على ساق معدنية مطلية، LED دافئ 2700 كلفن بقدرة 4 واط، ومعتم على السلك.")
proc("WSC-MOO-CRV-030", "wall_light", "lighting", "CRV", "Crescent moon wall light, 30 cm",
     "إضاءة جدارية على شكل هلال، 30 سم", "wall_moon", {},
     {"glass": [OPL], "base": PAINT}, {"glass": OPL, "base": PW}, SC + ["modern"], KID, "economy", 290, C(),
     "Wall light 260 x 50 x 300 mm: opal acrylic crescent on a white back plate, warm 2700 K LED 3 W, 12 V plug-in adaptor with cord cover." ,
     "إضاءة جدارية 260 × 50 × 300 مم: هلال من الأكريليك الحليبي على لوح خلفي أبيض، LED دافئ 2700 كلفن بقدرة 3 واط، محول 12 فولت مع غطاء للسلك.")
proc("CLG-CLD-CRV-056", "ceiling_light", "lighting", "CRV", "Cloud ceiling light, opal",
     "إضاءة سقف على شكل غيمة، حليبي", "ceiling_cloud", {},
     {"glass": [OPL], "base": PAINT}, {"glass": OPL, "base": PW}, SC + ["modern"], KID, "economy", 480, C(),
     "Flush ceiling light about 560 x 90 x 300 mm (plan), projection 90 mm: opal acrylic cloud-shaped diffuser on a white steel plate, integrated LED 24 W 3000 K, dimmable.",
     "إضاءة سقف ملاصقة حوالي 560 × 300 مم (مسقط) وبروز 90 مم: ناشر من الأكريليك الحليبي على شكل غيمة على لوح فولاذي أبيض، LED مدمج 24 واط 3000 كلفن، قابل للتعتيم.")
proc("TLP-NGT-CRV-012", "table_lamp", "lighting", "CRV", "Globe night light on oak base",
     "ضوء ليلي كروي على قاعدة من البلوط", "night_light", {},
     {"glass": [OPL], "wood": [OAK, PW]}, {"glass": OPL, "wood": OAK}, SC, KID, "economy", 140, C(),
     "Night light, diameter 120 mm, height about 154 mm: opal glass globe on a turned oak base, warm 1 W LED (2200 K), USB-powered, cool to the touch.",
     "ضوء ليلي بقطر 120 مم وارتفاع حوالي 154 مم: كرة زجاج حليبي على قاعدة مخروطة من البلوط، LED دافئ 1 واط (2200 كلفن)، يعمل عبر USB ولا يسخن.")

# ================================================================== TEXTILES
proc("RUG-RBW-STR-200", "rug", "textiles", "STR", "Rainbow arcs cotton rug, 140 x 200",
     "سجادة قطنية بأقواس قوس قزح، 140 × 200", "rug_plain", {"W": 1.40, "L": 2.00},
     {"fabric": [KRUG]}, {"fabric": KRUG}, SC + ["bohemian"], KID, "economy", 650, C(),
     "Rug 1400 x 2000 mm, 12 mm: washable cotton low pile, ivory field with rainbow arcs in sage, blush, mustard and sky (library design), non-slip latex backing, bound edges.",
     "سجادة 1400 × 2000 مم بسماكة 12 مم: قطن بوبر منخفض قابل للغسل، أرضية عاجية بأقواس قوس قزح بألوان المريمي والوردي والخردلي والسماوي (تصميم المكتبة)، بطانة لاتكس مانعة للانزلاق، وحواف مخيطة.")
proc("CUR-SGE-STR-140", "curtain", "textiles", "STR", "Blackout curtain, sage, ripple fold, 140 x 260",
     "ستارة معتمة باللون المريمي بطيات متموجة، 140 × 260", "curtain", {"W": 1.40, "H": 2.60, "seed": 21},
     {"fabric": [SGE, BLS, SKY, OAT, WHT]}, {"fabric": SGE}, SC, KID, "mid", 620, C(),
     "Curtain panel, finished 1400 x 2600 mm: cotton-look woven fabric with blackout lining for day naps, ripple-fold header, weighted hem. Use a cordless track (no looped cords). Price per panel.",
     "ستارة بمقاس نهائي 1400 × 2600 مم: قماش منسوج بمظهر القطن مع بطانة معتمة لقيلولة النهار، رأس بطيات متموجة، وحاشية مثقلة. يُستخدم مسار بدون حبال. السعر للقطعة.")
proc("CUS-CLD-CRV-048", "throw_cushion", "textiles", "CRV", "Cloud-shaped cushion",
     "وسادة على شكل غيمة", "cushion_cloud", {},
     {"fabric": BEDS}, {"fabric": WHT}, SC + ["bohemian"], KID, "economy", 120, C(),
     "Cushion about 490 x 300 mm, 160 mm thick: cloud outline, brushed-cotton cover, hollow-fibre fill, washable.",
     "وسادة حوالي 490 × 300 مم بسماكة 160 مم: على شكل غيمة، غطاء قطني ناعم، حشوة ألياف مجوفة، قابلة للغسل.")
proc("CUS-STR-CRV-044", "throw_cushion", "textiles", "CRV", "Star-shaped cushion",
     "وسادة على شكل نجمة", "cushion_star", {},
     {"fabric": BEDS}, {"fabric": MUS}, SC + ["bohemian"], KID, "economy", 110, C(),
     "Cushion about 365 x 350 mm, 150 mm thick: five-point star with rounded tips, brushed-cotton cover, hollow-fibre fill, washable.",
     "وسادة حوالي 365 × 350 مم بسماكة 150 مم: نجمة خماسية برؤوس مستديرة، غطاء قطني ناعم، حشوة ألياف مجوفة، قابلة للغسل.")
proc("CNP-WAL-CRV-150", "bed_canopy", "textiles", "CRV", "Wall-mounted bed canopy, cotton voile",
     "مظلة سرير جدارية من قماش الفوال القطني", "bed_canopy", {},
     {"wood": [OAK, PW], "fabric": [WHT, OAT, LIN]}, {"wood": OAK, "fabric": WHT}, SC + ["bohemian"], KID + ["master_bedroom"], "economy", 340, C(),
     "Bed canopy, crown 450 mm, fixed at 2200 mm, about 1520 mm wide at the floor: half-round oak crown, off-white cotton voile in two panels that part at the front and fall in soft folds. Mount above the bed head, out of a cot's reach.",
     "مظلة سرير بتاج 450 مم تُثبّت على ارتفاع 2200 مم وعرض حوالي 1520 مم عند الأرض: تاج نصف دائري من البلوط وقماش فوال قطني أبيض من قطعتين تنفرجان من الأمام وتنسدلان بطيات ناعمة. تُثبّت فوق رأس السرير بعيدًا عن متناول سرير الرضيع.")
proc("BSK-FAB-CRV-036", "basket", "textiles", "CRV", "Quilted fabric storage basket, 36 cm",
     "سلة تخزين قماشية مبطنة، 36 سم", "fabric_basket", {},
     {"fabric": BEDS[1:] + [OAT, JUT]}, {"fabric": OAT}, SC + ["bohemian"], KID + ["living"], "economy", 140, C(),
     "Storage basket, diameter 360 mm (435 mm over the handles), height 310 mm: quilted cotton with a rolled rim and two loop handles, soft and collapsible.",
     "سلة تخزين بقطر 360 مم (435 مم مع المقابض) وارتفاع 310 مم: قطن مبطن بحافة ملفوفة ومقبضين، طرية وقابلة للطي.")

# ================================================================== DECOR
for code, mat, en, ar, en2, ar2 in (
        ("ART-SUN-STR-040", ART1, "Framed kids' print: sun over hills, 30 x 40", "لوحة أطفال مؤطرة: شمس فوق التلال، 30 × 40", "a sun over rolling hills", "شمس فوق تلال"),
        ("ART-RBW-STR-040", ART2, "Framed kids' print: rainbow, 30 x 40", "لوحة أطفال مؤطرة: قوس قزح، 30 × 40", "a rainbow", "قوس قزح"),
        ("ART-MNT-STR-040", ART3, "Framed kids' print: mountains and moon, 30 x 40", "لوحة أطفال مؤطرة: جبال وقمر، 30 × 40", "mountains under a moon", "جبال تحت القمر")):
    proc(code, "wall_art", "decor", "STR", en, ar, "print_framed", {},
         {"panel": [mat], "fabric": [WHT], "wood": [OAK, PW], "glass": [GLS]}, {"panel": mat, "fabric": WHT, "wood": OAK, "glass": GLS}, SC, KID, "economy", 220, C(),
         f"Framed print, artwork 300 x 400 mm ({en2}, original library design in the room's sage, blush and mustard palette), 50 mm off-white mount, 20 mm oak frame, shatter-resistant acrylic glazing; overall 440 x 540 x 25 mm.",
         f"لوحة مؤطرة، العمل الفني 300 × 400 مم ({ar2}، تصميم أصلي للمكتبة بألوان الغرفة المريمي والوردي والخردلي)، حاشية بيضاء 50 مم، إطار من البلوط 20 مم، وواجهة أكريليك مقاومة للكسر؛ المقاس الكلي 440 × 540 × 25 مم.")
proc("MIR-WAV-CRV-060", "mirror", "decor", "CRV", "Wavy-edge kids' wall mirror, acrylic, 60 cm",
     "مرآة جدارية للأطفال بإطار متموج، أكريليك، 60 سم", "mirror_wavy", {},
     {"frame": PAINT + [OAK], "glass": [MIR]}, {"frame": PB, "glass": MIR}, SC + ["bohemian"], KID, "economy", 280, C(),
     "Wall mirror 594 mm across, 25 mm deep: scalloped painted MDF frame, shatter-resistant acrylic mirror (no glass), two keyhole fixings." + SAFE_EN,
     "مرآة جدارية بعرض 594 مم وعمق 25 مم: إطار متموج من MDF المطلي، ومرآة أكريليك مقاومة للكسر (بدون زجاج)، وتثبيت بفتحتين." + SAFE_AR)
proc("DEC-GRW-STR-150", "growth_chart", "decor", "STR", "Oak growth chart, 150 cm",
     "مسطرة قياس طول من البلوط، 150 سم", "growth_chart", {},
     {"wood": [OAK, PW], "metal": [BLK]}, {"wood": OAK, "metal": BLK}, SC, KID, "economy", 190, C(),
     "Growth chart 160 x 18 x 1500 mm: solid-oak board with laser-engraved 50 mm and 100 mm marks; fix with the bottom 300 mm above the floor so the scale reads 300-1800 mm.",
     "مسطرة طول 160 × 18 × 1500 مم: لوح من البلوط الصلب بعلامات محفورة بالليزر كل 50 و100 مم؛ تُثبت وأسفلها على ارتفاع 300 مم من الأرض لتقرأ من 300 إلى 1800 مم.")
proc("DEC-BLK-STR-035", "toy", "decor", "STR", "Wooden building blocks, set of 14",
     "مكعبات بناء خشبية، طقم من 14 قطعة", "stacking_blocks", {},
     {"wood": [OAK], "body": [PS], "panel": [PB], "top": [PW]}, {"wood": OAK, "body": PS, "panel": PB, "top": PW}, SC, KID, "economy", 120, C(),
     "Toy blocks, 14 x 50 mm beech cubes, natural and painted with water-based non-toxic paint (EN 71-3), shown stacked; 3+ years.",
     "مكعبات لعب، 14 مكعبًا من خشب الزان 50 مم، طبيعية ومطلية بطلاء مائي غير سام (EN 71-3)، معروضة مكدسة؛ من عمر 3 سنوات.")
proc("DEC-RNB-CRV-034", "toy", "decor", "CRV", "Wooden stacking rainbow, six arches",
     "قوس قزح خشبي للتكديس، ستة أقواس", "stacking_rainbow", {},
     {"panel": [PB], "body": [PS], "wood": [OAK], "top": [PW]}, {"panel": PB, "body": PS, "wood": OAK, "top": PW}, SC + ["bohemian"], KID, "economy", 140, C(),
     "Stacking rainbow 340 x 35 x 170 mm: six nested solid-wood arches, natural and painted with water-based non-toxic paint (EN 71-3); toy and shelf decor.",
     "قوس قزح للتكديس 340 × 35 × 170 مم: ستة أقواس متداخلة من الخشب الصلب، طبيعية ومطلية بطلاء مائي غير سام (EN 71-3)؛ لعبة وقطعة ديكور للرف.")
ph("DEC-DUK-CRV-030", "toy", "decor", "CRV", "Jumbo rubber duck", "بطة مطاطية كبيرة", "rubber_duck_toy",
   {"method": "single", "slot": "body"}, {"body": O}, SC + ["modern"], KID, "economy", 60, C(),
   "Jumbo rubber duck about 214 x 300 x 286 mm (dimensions as modelled), yellow vinyl with orange beak; decor or bath toy. Buy phthalate-free (EN 71).",
   "بطة مطاطية كبيرة حوالي 214 × 300 × 286 مم (حسب النموذج)، فينيل أصفر بمنقار برتقالي؛ للديكور أو الاستحمام. تُشترى خالية من الفثالات (EN 71).")

json.dump({"batch": "05-children-bedroom-scandinavian",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (IKEA KSA, Home Centre, Pottery Barn Kids KSA, Mothercare KSA, Pan Home), Dec 2026; not sourced quotes. Safety references (EN 716, EN 747, EN 71) describe design intent only.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_05_children_bedroom.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
