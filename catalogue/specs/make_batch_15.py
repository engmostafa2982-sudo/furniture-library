"""Writes batch_15_living_classic.json (living room, modern classic, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_15.py
40 procedural designs (owned): 33 new builders in tools/procedural/classic_living.py; 7 items
reuse earlier builders with new sizes or materials.
`{dims}` in a spec text is filled from the built item's meta.json (W x D x H in mm) when
it exists, so the text always quotes the modelled size."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OAK, WAL, SMK = "MAT-WOD-OAK-068", "MAT-WOD-WAL-066", "MAT-WOD-SMK-068"
BCL, OAT, LIN, WHT, STN = "MAT-FAB-BCL-001", "MAT-FAB-OAT-066", "MAT-FAB-LIN-066", "MAT-FAB-WHT-066", "MAT-FAB-STN-066"
TAN, BLKL = "MAT-LEA-TAN-029", "MAT-LEA-BLK-029"
BRS, BLK = "MAT-MET-BRS-007", "MAT-MET-BLK-046"
TRV = "MAT-STN-TRV-009"
OPL, GLS, MIR, BLB, BRZ = "MAT-GLS-OPL-001", "MAT-GLS-CLR-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001", "MAT-GLS-BRZ-001"
CER, PLS, PAP = "MAT-CER-WHT-001", "MAT-PLS-LIM-001", "MAT-PAP-RIC-001"
GRG, PWH, CHR, PBK = "MAT-PNT-GRG-001", "MAT-PNT-WHT-001", "MAT-PNT-CHR-001", "MAT-PNT-BLK-001"
CRM, WMB, BMB = "MAT-STN-MRB-014", "MAT-STN-WHT-021", "MAT-STN-BLK-016"
NVY, EMR, CHP, TAU = "MAT-FAB-NVY-084", "MAT-FAB-EMR-084", "MAT-FAB-CHP-084", "MAT-FAB-TAU-084"
IVR, SLT = "MAT-FAB-IVR-084", "MAT-FAB-SLT-084"
IVS, GAU, SGE = "MAT-FAB-IVS-001", "MAT-FAB-GAU-001", "MAT-FAB-SGE-066"
GKY, TRD, SLK = "MAT-TEX-GKY-001", "MAT-TEX-TRD-001", "MAT-TEX-SLK-001"
ARK, BOT = "MAT-ART-ARK-001", "MAT-ART-BOT-001"
WAX = "MAT-WAX-IVR-001"
MC = ["modern_classic"]
LIV = ["living"]
VEL = [IVR, SLT, TAU, CHP, NVY, EMR, BCL, OAT, STN]
LAQ = [GRG, PWH, CHR, WAL]
STONE = [WMB, CRM, BMB, TRV]
LEGS = [WAL, SMK, OAK, CHR]
SHADE = [WHT, LIN, OAT]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="classic_living"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})


UPH = {"fabric": VEL + [TAN, BLKL], "cushion": VEL + [TAN, BLKL], "legs": LEGS, "metal": [BRS]}

# ================================================================== SEATING
proc("SOF-3-CLS-240", "sofa", "furniture", "CLS", "Classic three-seat sofa with scroll arms, ivory velvet, 240 cm",
     "كنبة كلاسيكية ثلاثية بأذرع ملفوفة، مخمل عاجي، 240 سم", "sofa_classic", {"W": 2.40, "seats": 3},
     UPH, {"fabric": IVR, "cushion": IVR, "legs": WAL, "metal": BRS}, MC, LIV + ["majlis"], "premium", 9800, C(0.9, 0.0, 0.3, 0.3),
     "Three-seat sofa, {dims}: kiln-dried hardwood frame, sinuous-spring deck, flared scroll arms over recessed arm panels, loose welted back and seat cushions (foam core wrapped in feather-fibre), velvet-look microfibre in ivory; turned solid-walnut front legs with aged-brass toe caps, splayed back legs. Seat height 470 mm, seat depth 600 mm.",
     "كنبة ثلاثية، {dims}: هيكل من الخشب الصلب المجفف بالفرن، قاعدة بنوابض متعرجة، أذرع ملفوفة متسعة فوق ألواح جانبية غائرة، ووسائد ظهر ومقعد منفصلة ببرواز (قلب إسفنج مغلف بالريش والألياف)، وقماش مايكروفايبر بمظهر المخمل بلون عاجي؛ أرجل أمامية مخروطة من خشب الجوز الصلب بأغطية من النحاس المعتق، وأرجل خلفية مائلة. ارتفاع المقعد 470 مم وعمقه 600 مم.",
     seats=3, seat_h=0.47, vgrain=["legs"])
proc("SOF-2-CLS-180", "sofa", "furniture", "CLS", "Classic two-seat sofa with scroll arms, slate velvet, 180 cm",
     "كنبة كلاسيكية ثنائية بأذرع ملفوفة، مخمل رمادي أردوازي، 180 سم", "sofa_classic", {"W": 1.80, "seats": 2},
     UPH, {"fabric": SLT, "cushion": SLT, "legs": WAL, "metal": BRS}, MC, LIV + ["majlis"], "premium", 7600, C(0.9, 0.0, 0.3, 0.3),
     "Two-seat sofa (loveseat) matching the 240 cm model, {dims}: hardwood frame, sinuous springs, flared scroll arms, loose welted back and seat cushions, velvet-look microfibre in slate blue-grey; turned walnut front legs with aged-brass toe caps. Seat height 470 mm.",
     "كنبة ثنائية مطابقة لموديل 240 سم، {dims}: هيكل من الخشب الصلب ونوابض متعرجة وأذرع ملفوفة متسعة، ووسائد ظهر ومقعد منفصلة ببرواز، وقماش مايكروفايبر بمظهر المخمل بلون رمادي أزرق أردوازي؛ أرجل أمامية مخروطة من الجوز بأغطية من النحاس المعتق. ارتفاع المقعد 470 مم.",
     seats=2, seat_h=0.47, vgrain=["legs"])
proc("ARM-ROL-CLS-092", "armchair", "furniture", "CLS", "Classic scroll-arm armchair, taupe velvet",
     "كرسي كلاسيكي بأذرع ملفوفة، مخمل توب", "sofa_classic", {"W": 0.92, "D": 0.90, "seats": 1},
     UPH, {"fabric": TAU, "cushion": TAU, "legs": WAL, "metal": BRS}, MC, LIV + ["majlis", "master_bedroom"], "mid", 4200, C(0.7, 0.0, 0.15, 0.15),
     "Armchair from the scroll-arm sofa family, {dims}: hardwood frame, sprung deck, flared scroll arms, loose welted seat and back cushions, velvet-look microfibre in warm taupe; turned walnut front legs with aged-brass toe caps. Seat height 470 mm.",
     "كرسي من عائلة الكنبة ذات الأذرع الملفوفة، {dims}: هيكل من الخشب الصلب، وقاعدة بنوابض، وأذرع ملفوفة متسعة، ووسائد مقعد وظهر منفصلة ببرواز، وقماش مايكروفايبر بمظهر المخمل بلون التوب الدافئ؛ أرجل أمامية مخروطة من الجوز بأغطية من النحاس المعتق. ارتفاع المقعد 470 مم.",
     seats=1, seat_h=0.47, vgrain=["legs"])
proc("SOF-CHS-CLS-220", "sofa", "furniture", "CLS", "Chesterfield-style tufted sofa, cognac leather, 220 cm",
     "كنبة بنمط تشسترفيلد منجدة بالأزرار، جلد كونياك، 220 سم", "sofa_chesterfield", {},
     {"fabric": [TAN, BLKL] + VEL, "cushion": [TAN, BLKL] + VEL, "legs": LEGS}, {"fabric": TAN, "cushion": TAN, "legs": WAL}, MC, LIV + ["majlis", "home_office"], "luxury", 12500, C(0.9, 0.0, 0.3, 0.3),
     "Chesterfield-style sofa, {dims}: back and arms at one height with a continuous rolled edge, deep diamond button tufting on the inner back and arms, two loose welted seat cushions, full-grain leather in cognac (also offered in velvet), turned walnut bun feet. Seat height 460 mm.",
     "كنبة بنمط تشسترفيلد، {dims}: ظهر وأذرع بارتفاع واحد بحافة ملفوفة متصلة، وتنجيد عميق بالأزرار على شكل معيّنات على الظهر والأذرع من الداخل، ووسادتا مقعد منفصلتان ببرواز، وجلد طبيعي كامل الحبيبات بلون الكونياك (متوفرة أيضًا بالمخمل)، وأقدام كروية مخروطة من الجوز. ارتفاع المقعد 460 مم.",
     seats=3, seat_h=0.46, vgrain=["legs"])
proc("ARM-SLP-CLS-062", "armchair", "furniture", "CLS", "Armless slipper chair, champagne velvet",
     "كرسي سليبر بدون أذرع، مخمل شمباني", "chair_slipper", {},
     UPH, {"fabric": CHP, "cushion": CHP, "legs": WAL, "metal": BRS}, MC, LIV + ["master_bedroom"], "mid", 2900, C(0.6, 0.0, 0.1, 0.1),
     "Slipper chair, {dims}: hardwood frame, tall tight back with a raised-centre top and welted edge, raked 8 degrees, loose welted seat cushion, velvet-look microfibre in champagne; turned walnut front legs with aged-brass caps, splayed square back legs. Seat height 460 mm. Armless, so a pair sits close beside a fireplace or under a window.",
     "كرسي سليبر، {dims}: هيكل من الخشب الصلب، وظهر عالٍ مشدود بقمة مرتفعة في الوسط وحافة ببرواز مائل 8 درجات، ووسادة مقعد منفصلة ببرواز، وقماش مايكروفايبر بمظهر المخمل بلون الشمباني؛ أرجل أمامية مخروطة من الجوز بأغطية نحاسية، وأرجل خلفية مربعة مائلة. ارتفاع المقعد 460 مم. بدون أذرع، لذا يوضع زوج منه متقاربين بجانب المدفأة أو تحت النافذة.",
     seats=1, seat_h=0.46, vgrain=["legs"])
proc("ARM-BRL-CRV-076", "armchair", "furniture", "CRV", "Channel-tufted barrel chair, emerald velvet",
     "كرسي برميلي منجد بقنوات عمودية، مخمل زمردي", "chair_barrel", {},
     UPH, {"fabric": EMR, "cushion": EMR, "legs": WAL, "metal": BRS}, MC, LIV + ["master_bedroom", "home_office"], "mid", 3600, C(0.6, 0.0, 0.1, 0.1),
     "Barrel (tub) chair, {dims}: hardwood and plywood frame, curved shell wrapping 230 degrees that steps down from the back to the arms, vertical channel tufting inside, round welted seat cushion, velvet-look microfibre in emerald; four turned walnut legs with aged-brass caps. Seat height 460 mm, arm height 640 mm.",
     "كرسي برميلي، {dims}: هيكل من الخشب الصلب والخشب الرقائقي، وهيكل منحنٍ يلتف 230 درجة وينخفض من الظهر إلى الأذرع، وتنجيد بقنوات عمودية من الداخل، ووسادة مقعد دائرية ببرواز، وقماش مايكروفايبر بمظهر المخمل بلون زمردي؛ أربع أرجل مخروطة من الجوز بأغطية نحاسية. ارتفاع المقعد 460 مم وارتفاع الذراع 640 مم.",
     seats=1, seat_h=0.46, vgrain=["legs"])
proc("POF-TUF-STR-110", "ottoman", "furniture", "STR", "Tufted cocktail ottoman on castors, 110 x 70",
     "أوتومان كوكتيل منجد بالأزرار على عجلات، 110 × 70", "ottoman_cocktail", {},
     {"fabric": VEL + [TAN, BLKL], "legs": LEGS, "metal": [BRS]}, {"fabric": TAU, "legs": WAL, "metal": BRS}, MC, LIV + ["majlis"], "mid", 3200, C(0.5, 0.5, 0.3, 0.3),
     "Cocktail ottoman used as a coffee table, {dims}: diamond button-tufted top over a welted upholstered apron, velvet-look microfibre in taupe, turned walnut legs on aged-brass cup castors (two lockable). Set a tray on it for drinks.",
     "أوتومان كوكتيل يُستخدم كطاولة قهوة، {dims}: سطح منجد بالأزرار على شكل معيّنات فوق إطار منجد ببرواز، وقماش مايكروفايبر بمظهر المخمل بلون التوب، وأرجل مخروطة من الجوز على عجلات نحاسية بكؤوس (اثنتان قابلتان للقفل). ضع عليه صينية للمشروبات.")
proc("BEN-SCR-CLS-130", "bench", "furniture", "CLS", "Upholstered window bench with scroll ends, 130 cm",
     "مقعد نافذة منجد بأطراف ملفوفة، 130 سم", "bench_scroll", {},
     UPH, {"fabric": IVR, "cushion": IVR, "legs": WAL, "metal": BRS}, MC, LIV + ["master_bedroom", "entrance"], "mid", 2800, C(0.5, 0.0, 0.0, 0.0),
     "Window bench, {dims}: hardwood frame, outward-scrolled upholstered ends, sprung base with a loose welted seat cushion, velvet-look microfibre in ivory, turned walnut legs with aged-brass caps. Seat height 460 mm; fits under a 600 mm sill or at the foot of a bed.",
     "مقعد نافذة، {dims}: هيكل من الخشب الصلب، وأطراف منجدة ملفوفة للخارج، وقاعدة بنوابض مع وسادة مقعد منفصلة ببرواز، وقماش مايكروفايبر بمظهر المخمل بلون عاجي، وأرجل مخروطة من الجوز بأغطية نحاسية. ارتفاع المقعد 460 مم؛ يناسب أسفل نافذة بارتفاع 600 مم أو عند طرف السرير.",
     seat_h=0.46, vgrain=["legs"])

# ================================================================== TABLES
proc("CTB-MRB-STR-120", "coffee_table", "furniture", "STR", "Marble and brass coffee table with glass shelf, 120 cm",
     "طاولة قهوة من الرخام والنحاس برف زجاجي، 120 سم", "coffee_brass_marble", {},
     {"metal": [BRS, BLK], "stone": STONE, "glass": [BRZ, GLS]}, {"metal": BRS, "stone": WMB, "glass": BRZ}, MC + ["modern"], LIV + ["majlis"], "premium", 4600, C(0.45, 0.45, 0.3, 0.3),
     "Coffee table, {dims}: 20 mm square-tube steel frame in an aged-brass finish (PVD), 25 mm white marble top with an eased edge resting in the frame, 8 mm bronze tempered-glass lower shelf. Marble is sealed; use coasters.",
     "طاولة قهوة، {dims}: إطار من أنابيب الصلب المربعة 20 مم بتشطيب النحاس المعتق (PVD)، وسطح من الرخام الأبيض بسماكة 25 مم بحافة ناعمة يرتكز داخل الإطار، ورف سفلي من الزجاج المقسّى البرونزي بسماكة 8 مم. الرخام معالج بمانع تسرب؛ يُنصح باستخدام قواعد الأكواب.")
proc("CTB-FLT-CRV-100", "coffee_table", "furniture", "CRV", "Round fluted drum coffee table, marble top, 100 cm",
     "طاولة قهوة دائرية بقاعدة أسطوانية مخددة وسطح رخام، 100 سم", "coffee_fluted_drum", {},
     {"body": LAQ, "stone": STONE, "metal": [BRS]}, {"body": GRG, "stone": CRM, "metal": BRS}, MC, LIV + ["majlis"], "premium", 5200, C(0.45, 0.45, 0.45, 0.45),
     "Round coffee table, {dims}: fluted MDF drum base in greige satin lacquer on a recessed aged-brass toe ring, 30 mm crema marble top with a moulded edge.",
     "طاولة قهوة دائرية، {dims}: قاعدة أسطوانية مخددة من MDF بورنيش ساتان رمادي بيج على حلقة قاعدة غائرة من النحاس المعتق، وسطح من رخام الكريما بسماكة 30 مم بحافة مشكلة.")
proc("STB-TRP-CRV-050", "side_table", "furniture", "CRV", "Brass gueridon side table, marble top, 50 cm",
     "طاولة جانبية جيريدون من النحاس بسطح رخام، 50 سم", "side_brass_tripod", {},
     {"metal": [BRS, BLK], "stone": STONE}, {"metal": BRS, "stone": WMB}, MC, LIV + ["master_bedroom"], "mid", 1650, C(),
     "Side table, {dims}: three slim tapered legs curving out to ball feet, ring stretcher and gallery in solid brass with an aged finish, 22 mm white marble top.",
     "طاولة جانبية، {dims}: ثلاث أرجل نحيفة مستدقة تنحني للخارج إلى أقدام كروية، وحلقة رابطة وإطار علوي من النحاس الصلب بتشطيب معتق، وسطح من الرخام الأبيض بسماكة 22 مم.")
proc("STB-PED-CRV-045", "side_table", "furniture", "CRV", "Marble pedestal side table, 45 cm",
     "طاولة جانبية من الرخام على عمود، 45 سم", "side_pedestal_marble", {},
     {"stone": STONE, "metal": [BRS]}, {"stone": TRV, "metal": BRS}, MC + ["warm_contemporary"], LIV + ["master_bedroom"], "mid", 1900, C(),
     "Side table, {dims}: solid honed travertine turned as a baluster column with an aged-brass collar, stepped round foot and a round top with a moulded edge. Weight about 38 kg.",
     "طاولة جانبية، {dims}: ترافرتين مطفي صلب مخروط على شكل عمود بالستر بطوق من النحاس المعتق، وقاعدة دائرية متدرجة، وسطح دائري بحافة مشكلة. الوزن نحو 38 كجم.")
proc("STB-NST-STR-056", "side_table", "furniture", "STR", "Brass nesting side tables with bronze glass, set of two",
     "طاولتان جانبيتان متداخلتان من النحاس بزجاج برونزي", "side_nest_brass", {},
     {"metal": [BRS, BLK], "glass": [BRZ, GLS, MIR]}, {"metal": BRS, "glass": BRZ}, MC + ["modern"], LIV, "mid", 1800, C(),
     "Nesting side tables, set of two, larger table {dims} as shown with the smaller one half pulled out (smaller 460 x 380 x 470 mm): 18 mm round steel rod frames in an aged-brass finish with side runners, 8 mm bronze tempered-glass tops in brass trays.",
     "طاولتان جانبيتان متداخلتان، الكبرى {dims} كما في الصورة مع سحب الصغرى إلى المنتصف (الصغرى 460 × 380 × 470 مم): إطارات من قضبان صلب دائرية 18 مم بتشطيب النحاس المعتق مع مجاري جانبية، وأسطح من الزجاج المقسّى البرونزي 8 مم داخل صواني نحاسية.")
proc("CNS-BRX-STR-150", "console", "furniture", "STR", "Brass X-frame console with marble top, 150 cm",
     "كونسول بإطار نحاسي متقاطع وسطح رخام، 150 سم", "console_brass_x", {},
     {"metal": [BRS, BLK], "stone": STONE, "glass": [BRZ, GLS]}, {"metal": BRS, "stone": BMB, "glass": BRZ}, MC, LIV + ["entrance", "dining"], "premium", 4200, C(0.6, 0.0, 0.0, 0.0),
     "Console table, {dims}: square-tube steel frame in an aged-brass finish with X-braced ends, a low rail carrying a bronze-glass shelf, and a 25 mm Nero black marble top. Behind a sofa or under the overmantel mirror.",
     "كونسول، {dims}: إطار من أنابيب الصلب المربعة بتشطيب النحاس المعتق بأطراف متقاطعة على شكل X، وقضيب سفلي يحمل رفًا من الزجاج البرونزي، وسطح من الرخام الأسود نيرو بسماكة 25 مم. يوضع خلف الكنبة أو أسفل المرآة.")
proc("TVU-PNL-CLS-200", "tv_unit", "furniture", "CLS", "Panelled lacquer media unit with marble top, 200 cm",
     "وحدة تلفزيون مطلية بأبواب مقولبة وسطح رخام، 200 سم", "media_panelled", {},
     {"body": LAQ, "door": LAQ, "top": STONE, "handle": [BRS]}, {"body": PWH, "door": PWH, "top": WMB, "handle": BRS}, MC, LIV + ["majlis", "master_bedroom"], "premium", 6900, C(0.8, 0.0, 0.0, 0.0),
     "Media unit, {dims}: MDF case in white satin lacquer on a moulded plinth, four raised-panel doors on soft-close hinges with aged-brass ring pulls, fluted pilaster strips at both ends, adjustable shelves and cable ports behind, 25 mm white marble top. Takes a 75 to 85 inch television on the wall above.",
     "وحدة تلفزيون، {dims}: هيكل من MDF بورنيش ساتان أبيض على قاعدة مقولبة، وأربعة أبواب بألواح بارزة على مفصلات هادئة الإغلاق بمقابض حلقية من النحاس المعتق، وشرائط أعمدة مخددة في الطرفين، ورفوف قابلة للتعديل وفتحات للكابلات في الخلف، وسطح من الرخام الأبيض بسماكة 25 مم. يناسب تلفزيونًا من 75 إلى 85 بوصة على الجدار فوقه.")

# ================================================================== STORAGE
proc("BKC-ARC-CLS-100", "bookcase", "furniture", "CLS", "Arched lacquer bookcase with cupboard, 100 cm",
     "مكتبة مطلية بفتحة مقوسة وخزانة سفلية، 100 سم", "bookcase_arched", {},
     {"body": LAQ, "back": LAQ + [MIR, "MAT-PNT-TEA-001"], "door": LAQ, "handle": [BRS]}, {"body": GRG, "back": CHR, "door": GRG, "handle": BRS}, MC, LIV + ["home_office"], "premium", 5400, C(0.6, 0.0, 0.0, 0.0),
     "Bookcase, {dims}: MDF in greige satin lacquer with a charcoal back panel, arched opening in a moulded face frame with a bead, four fixed shelves (25 kg each), lower cupboard with two raised-panel doors and aged-brass ring pulls, cornice and plinth mouldings. Fix to the wall (anti-tip kit included). Build in a pair either side of a fireplace or media wall.",
     "مكتبة، {dims}: MDF بورنيش ساتان رمادي بيج مع لوح خلفي فحمي، وفتحة مقوسة في إطار أمامي مقولب بحافة، وأربعة رفوف ثابتة (25 كجم لكل رف)، وخزانة سفلية ببابين بألواح بارزة ومقابض حلقية من النحاس المعتق، وكورنيش وقاعدة مقولبة. تُثبت بالجدار (طقم منع الانقلاب مشمول). تُركب كزوج على جانبي المدفأة أو جدار التلفزيون.")
proc("SCR-PNL-CLS-150", "room_divider", "furniture", "CLS", "Three-panel upholstered folding screen",
     "حاجز قابل للطي من ثلاثة ألواح منجدة", "screen_panelled", {},
     {"frame": LAQ, "fabric": VEL + [LIN, SGE], "metal": [BRS]}, {"frame": PWH, "fabric": TAU, "metal": BRS}, MC, LIV + ["master_bedroom"], "premium", 3900, C(),
     "Folding screen, three 500 mm panels, shown open {dims}: moulded MDF frames in white satin lacquer with a raised-centre top, upholstered fields in taupe velvet-look fabric edged with a bead, aged-brass hinges folding both ways, small turned feet.",
     "حاجز قابل للطي، ثلاثة ألواح بعرض 500 مم، معروض مفتوحًا {dims}: إطارات مقولبة من MDF بورنيش ساتان أبيض بقمة مرتفعة في الوسط، وحشوات منجدة بقماش بمظهر المخمل بلون التوب محاطة بحافة، ومفصلات من النحاس المعتق تنطوي في الاتجاهين، وأقدام مخروطة صغيرة.")
proc("CAB-VIT-CLS-090", "display_cabinet", "furniture", "CLS", "Glazed display cabinet on brass-shod legs, 90 cm",
     "خزانة عرض زجاجية على أرجل بأحذية نحاسية، 90 سم", "cabinet_glazed", {},
     {"body": LAQ, "legs": LAQ, "metal": [BRS], "glass": [GLS]}, {"body": GRG, "legs": GRG, "metal": BRS, "glass": GLS}, MC, LIV + ["dining"], "premium", 5800, C(0.6, 0.0, 0.0, 0.0),
     "Display cabinet, {dims}: MDF case in greige satin lacquer, two doors glazed in 4 mm toughened glass with astragal glazing bars, three 6 mm glass shelves, cornice moulding, aged-brass knob pulls, tapered legs with aged-brass sabots. Optional LED shelf lighting.",
     "خزانة عرض، {dims}: هيكل من MDF بورنيش ساتان رمادي بيج، وبابان بزجاج مقسّى 4 مم بقضبان تقسيم، وثلاثة رفوف زجاجية 6 مم، وكورنيش مقولب، ومقابض كروية من النحاس المعتق، وأرجل مستدقة بأحذية من النحاس المعتق. إضاءة LED للرفوف اختيارية.")

# ================================================================== LIGHTING
LMP = {"metal": [BRS], "shade": SHADE, "bulb": [BLB]}
proc("PND-GLB-CLS-120", "pendant", "lighting", "CLS", "Linear brass pendant with five opal globes, 120 cm",
     "إضاءة معلقة طولية من النحاس بخمس كرات أوبال، 120 سم", "pendant_globe_bar", {},
     {"metal": [BRS, BLK], "glass": [OPL], "bulb": [BLB]}, {"metal": BRS, "glass": OPL, "bulb": BLB}, MC, LIV + ["dining"], "premium", 3400, C(),
     "Linear pendant, {dims} at the shortest drop (rods cut to length): aged-brass bar on two rods from a long canopy, five 160 mm hand-blown opal glass globes in brass galleries, 5 x G9 LED 3 W 2700 K, dimmable. Over a coffee table or a 180 to 220 cm dining table.",
     "إضاءة معلقة طولية، {dims} بأقصر تدلٍّ (القضبان تُقص حسب الطول): قضيب من النحاس المعتق على قضيبين من قاعدة سقفية طويلة، وخمس كرات من زجاج الأوبال المنفوخ يدويًا بقطر 160 مم في حوامل نحاسية، 5 لمبات LED G9 بقوة 3 واط و2700 كلفن، قابلة للتعتيم. فوق طاولة القهوة أو طاولة طعام من 180 إلى 220 سم.")
proc("PND-RNG-CLS-080", "chandelier", "lighting", "CLS", "Two-tier brass ring chandelier with candle lights, 80 cm",
     "ثريا بحلقتين من النحاس بإضاءة شموع، 80 سم", "chandelier_ring", {},
     {"metal": [BRS, BLK], "candle": [WAX, CER], "bulb": [BLB]}, {"metal": BRS, "candle": WAX, "bulb": BLB}, MC, LIV + ["dining", "majlis", "entrance"], "premium", 4200, C(),
     "Chandelier, {dims} including a 450 mm drop rod: two aged-brass hoops on three rods from a turned stem, 13 candle sleeves with bobeche cups and E14 LED candle bulbs 4 W 2700 K, dimmable. For ceilings 2.8 m and higher.",
     "ثريا، {dims} شاملة قضيب تدلٍّ بطول 450 مم: حلقتان من النحاس المعتق على ثلاثة قضبان من ساق مخروطة، و13 كم شمعة بكؤوس وقواعد ولمبات شمعة LED E14 بقوة 4 واط و2700 كلفن، قابلة للتعتيم. للأسقف بارتفاع 2.8 م فأكثر.")
proc("FLP-TRY-CLS-160", "floor_lamp", "lighting", "CLS", "Brass floor lamp with marble side tray and pleated shade",
     "أباجورة أرضية من النحاس بصينية رخام جانبية وغطاء مكسّر", "floor_lamp_tray", {},
     {"stone": STONE, "metal": [BRS], "shade": SHADE, "bulb": [BLB]}, {"stone": WMB, "metal": BRS, "shade": WHT, "bulb": BLB}, MC, LIV + ["master_bedroom"], "mid", 2200, C(),
     "Floor lamp, overall {dims}: round white-marble base, aged-brass stem with a 320 mm marble tray in a brass gallery at side-table height (640 mm), knife-pleated linen shade; E27 LED 9 W 2700 K, foot dimmer. Stands beside an armchair where there is no room for a side table.",
     "أباجورة أرضية، الأبعاد الكلية {dims}: قاعدة دائرية من الرخام الأبيض، وساق من النحاس المعتق بصينية رخام بقطر 320 مم في إطار نحاسي على ارتفاع الطاولة الجانبية (640 مم)، وغطاء كتان بطيات حادة؛ لمبة LED E27 بقوة 9 واط و2700 كلفن، معتم بالقدم. توضع بجانب الكرسي حيث لا مكان لطاولة جانبية.")
proc("TLP-URN-CLS-072", "table_lamp", "lighting", "CLS", "Ceramic urn table lamp on marble plinth",
     "أباجورة طاولة جرة سيراميك على قاعدة رخام", "lamp_urn", {},
     {"ceramic": [CER, "MAT-CER-TER-006"], "stone": STONE, "metal": [BRS], "shade": SHADE, "bulb": [BLB]}, {"ceramic": CER, "stone": WMB, "metal": BRS, "shade": WHT, "bulb": BLB}, MC, LIV + ["master_bedroom", "entrance"], "mid", 1350, C(),
     "Table lamp, overall {dims}: gloss-glazed white ceramic urn with two loop handles on a square white-marble plinth, aged-brass neck and finial, knife-pleated linen shade; E27 LED 9 W 2700 K, in-line switch. Sold singly; usually used as a pair on a console or side tables.",
     "أباجورة طاولة، الأبعاد الكلية {dims}: جرة سيراميك بيضاء لامعة بمقبضين على قاعدة مربعة من الرخام الأبيض، وعنق ورأس من النحاس المعتق، وغطاء كتان بطيات حادة؛ لمبة LED E27 بقوة 9 واط و2700 كلفن، مفتاح على السلك. تُباع منفردة؛ تُستخدم عادة كزوج على الكونسول أو الطاولات الجانبية.")
proc("TLP-CDS-CLS-064", "table_lamp", "lighting", "CLS", "Brass candlestick table lamp on marble base",
     "أباجورة طاولة شمعدان من النحاس على قاعدة رخام", "lamp_candlestick", {},
     {"stone": STONE, "metal": [BRS], "shade": SHADE, "bulb": [BLB]}, {"stone": BMB, "metal": BRS, "shade": WHT, "bulb": BLB}, MC, LIV + ["master_bedroom", "home_office"], "mid", 1100, C(),
     "Table lamp, overall {dims}: turned solid-brass candlestick column in an aged finish on a stepped square Nero marble base, tapered linen drum shade; E27 LED 9 W 2700 K, in-line switch.",
     "أباجورة طاولة، الأبعاد الكلية {dims}: عمود شمعدان مخروط من النحاس الصلب بتشطيب معتق على قاعدة مربعة متدرجة من رخام نيرو الأسود، وغطاء كتان أسطواني مستدق؛ لمبة LED E27 بقوة 9 واط و2700 كلفن، مفتاح على السلك.")
proc("WSC-PIC-CLS-060", "wall_lamp", "lighting", "CLS", "Brass picture light, 60 cm",
     "إضاءة لوحات من النحاس، 60 سم", "picture_light", {},
     {"metal": [BRS, BLK], "bulb": [BLB]}, {"metal": BRS, "bulb": BLB}, MC, LIV + ["home_office", "dining", "entrance"], "economy", 750, C(),
     "Picture light, {dims}: round aged-brass wall plate, swan-neck arm and hooded half-round shade with a 6 W 2700 K CRI 95 LED strip; hard-wired, for frames 600 to 900 mm wide. Fix 100 to 150 mm above the frame.",
     "إضاءة لوحات، {dims}: قاعدة جدارية دائرية من النحاس المعتق، وذراع منحنية وغطاء نصف دائري بشريط LED بقوة 6 واط و2700 كلفن ومؤشر تجسيد ألوان 95؛ توصيل ثابت، للبراويز بعرض 600 إلى 900 مم. تُثبت على ارتفاع 100 إلى 150 مم فوق البرواز.")
proc("WSC-GLB-CLS-034", "wall_lamp", "lighting", "CLS", "Brass wall sconce with opal globe",
     "إضاءة جدارية من النحاس بكرة أوبال", "sconce_globe", {},
     {"metal": [BRS, BLK], "glass": [OPL], "bulb": [BLB]}, {"metal": BRS, "glass": OPL, "bulb": BLB}, MC, LIV + ["master_bedroom", "entrance", "dining"], "economy", 690, C(),
     "Wall sconce, {dims}: round aged-brass backplate over the junction box, curved arm and gallery holding a 150 mm opal glass globe; E14 LED 4 W 2700 K, dimmable. Mount at 1.6 to 1.7 m, flanking a mirror or fireplace.",
     "إضاءة جدارية، {dims}: قاعدة دائرية من النحاس المعتق فوق علبة التوصيل، وذراع منحنية وحامل لكرة زجاج أوبال بقطر 150 مم؛ لمبة LED E14 بقوة 4 واط و2700 كلفن، قابلة للتعتيم. تُركب على ارتفاع 1.6 إلى 1.7 م، على جانبي المرآة أو المدفأة.")

# ================================================================== TEXTILES
proc("RUG-GKY-STR-350", "rug", "textiles", "STR", "Greek-key bordered rug, greige and ivory, 250 x 350",
     "سجادة بإطار المفتاح اليوناني، رمادي بيج وعاجي، 250 × 350", "rug_plain", {"W": 2.5, "L": 3.5, "t": 0.014},
     {"fabric": [GKY, TRD, SLK]}, {"fabric": GKY}, MC, LIV + ["majlis", "master_bedroom"], "luxury", 7400, C(), mod="bedroom",
     spec_en="Rug {dims}: hand-tufted New Zealand wool with viscose highlights, 12 mm cut pile with the Greek-key (meander) border carved lower; greige field with a tone-on-tone panel line, ivory key on a taupe band (original design). Sized for a 240 cm sofa with the front legs on the rug. Non-slip underlay recommended.",
     spec_ar="سجادة {dims}: صوف نيوزيلندي معقود بالإبرة بلمسات من الفيسكوز، وبر مقصوص 12 مم مع حفر إطار المفتاح اليوناني بمستوى أقل؛ أرضية رمادية بيج بخط إطار بنفس اللون، ومفتاح عاجي على شريط بلون التوب (تصميم أصلي). مقاسها يناسب كنبة 240 سم مع الأرجل الأمامية على السجادة. يُنصح بقاعدة مانعة للانزلاق.")
proc("CUR-SLT-STR-150", "curtain", "textiles", "STR", "Slate velvet curtain panel with blackout lining, 150 cm",
     "لوح ستارة مخمل رمادي أردوازي ببطانة معتمة، 150 سم", "curtain", {"W": 1.50, "H": 2.80, "seed": 21},
     {"fabric": [SLT, IVR, TAU, CHP, NVY, EMR]}, {"fabric": SLT}, MC, LIV + ["majlis", "master_bedroom"], "premium", 1050, C(), mod="drape",
     spec_en="Curtain panel finished {dims}: velvet-look polyester face in slate blue-grey with a blackout lining, ripple-fold tape on a ceiling track, weighted hem; price per panel, made to measure. Layer with an ivory sheer.",
     spec_ar="لوح ستارة بالمقاس النهائي {dims}: وجه من البوليستر بمظهر المخمل بلون رمادي أزرق أردوازي ببطانة معتمة، وشريط طيات متموجة على مجرى سقفي، وحاشية مثقلة؛ السعر للوح، تفصيل حسب المقاس. تُنسق مع ستارة شفافة عاجية.")
proc("CUS-FLG-STR-055", "throw_cushion", "textiles", "STR", "Flanged velvet cushion trio with button lumbar",
     "ثلاث وسائد مخمل بحافة مسطحة مع وسادة قطنية بزر", "cushions_flange", {},
     {"cushion": VEL + [LIN, SGE], "fabric": VEL + [LIN, SGE]}, {"cushion": IVR, "fabric": SLT}, MC, LIV + ["master_bedroom"], "economy", 720, C(),
     "Cushion set, as grouped {dims}: two 550 x 550 mm Oxford cushions with a 50 mm flat flange in ivory velvet-look fabric and a 300 x 500 mm lumbar cushion in slate with self piping and a covered centre button; feather-fibre inners, zipped removable covers.",
     "طقم وسائد، المجموعة {dims}: وسادتان أكسفورد 550 × 550 مم بحافة مسطحة 50 مم بقماش بمظهر المخمل بلون عاجي، ووسادة قطنية 300 × 500 مم بلون رمادي أردوازي ببرواز من نفس القماش وزر مكسو في الوسط؛ حشوة من الريش والألياف، وأغطية بسحاب قابلة للفك.")
proc("CUS-RND-CRV-045", "throw_cushion", "textiles", "CRV", "Round pleated velvet cushions, pair, 45 cm",
     "وسادتان دائريتان مكسرتان من المخمل، 45 سم", "cushions_round_pleated", {},
     {"cushion": VEL}, {"cushion": CHP}, MC, LIV + ["master_bedroom"], "economy", 480, C(),
     "Cushions, pair, as grouped {dims}: 450 mm round cushions with radial pleats gathered to covered buttons on both faces and a piped edge, velvet-look microfibre in champagne, fibre inners.",
     "وسادتان، المجموعة {dims}: وسادتان دائريتان بقطر 450 مم بطيات شعاعية مجمعة إلى أزرار مكسوة على الوجهين وحافة ببرواز، مايكروفايبر بمظهر المخمل بلون الشمباني، وحشوة من الألياف.")
proc("THR-FRG-STR-130", "throw", "textiles", "STR", "Fringed wool-blend throw, oat, 130 x 170",
     "بطانية من مزيج الصوف بأهداب، شوفاني، 130 × 170", "throw_fringed", {},
     {"fabric": [OAT, STN, LIN, TAU, SGE]}, {"fabric": OAT}, MC + ["warm_contemporary"], LIV + ["master_bedroom"], "economy", 520, C(),
     "Throw 1300 x 1700 mm (shown folded, {dims}): soft herringbone-weave wool and acrylic blend in oat with knotted 70 mm fringes on the short ends; dry-clean.",
     "بطانية 1300 × 1700 مم (معروضة مطوية، {dims}): نسيج متعرج ناعم من مزيج الصوف والأكريليك بلون شوفاني مع أهداب معقودة بطول 70 مم على الطرفين القصيرين؛ تنظيف جاف.")

# ================================================================== DECOR
proc("MIR-OVL-CLS-110", "mirror", "decor", "CLS", "Oval beaded overmantel mirror, aged brass, 80 x 110",
     "مرآة بيضاوية بإطار مخرز من النحاس المعتق، 80 × 110", "mirror_oval_beaded", {},
     {"frame": [BRS, PWH, CHR], "glass": [MIR]}, {"frame": BRS, "glass": MIR}, MC, LIV + ["entrance", "master_bedroom", "dining"], "mid", 2300, C(),
     "Wall mirror, {dims}: moulded resin frame finished in aged-brass leaf, inner bead row and turned crest finial, 5 mm silvered glass with a 15 mm bevel; two D-ring hangers, hang over a fireplace or console.",
     "مرآة جدارية، {dims}: إطار مقولب من الريزن بتشطيب ورق النحاس المعتق، وصف خرز داخلي ورأس مخروط في الأعلى، وزجاج مرآة 5 مم بشطف 15 مم؛ حلقتا تعليق، تُعلق فوق المدفأة أو الكونسول.")
proc("ART-ARK-CLS-070", "wall_art", "decor", "CLS", "Classical arcade study print in gilt frame, 50 x 70",
     "لوحة دراسة رواق كلاسيكي في برواز مذهب، 50 × 70", "art_gilded", {"W": 0.50, "H": 0.70, "mat": 0.09, "frame": 0.06},
     {"panel": [ARK, BOT], "body": [PWH], "frame": [BRS, CHR, WAL]}, {"panel": ARK, "body": PWH, "frame": BRS}, MC, LIV + ["home_office", "entrance", "master_bedroom"], "economy", 950, C(),
     "Framed print, overall {dims}: original sepia line study of a classical arcade (fluted Ionic columns, archivolt, dentil entablature) over a stone wash, made for this library; giclee on 310 g cotton rag, 90 mm white mount, moulded gilt frame in aged-brass leaf, acrylic glazing, D-ring hangers. Hang as a pair or above a sofa.",
     "لوحة مؤطرة، الأبعاد الكلية {dims}: دراسة خطية أصلية بلون بني داكن لرواق كلاسيكي (أعمدة أيونية مخددة، وقوس، وإفريز بأسنان) فوق خلفية حجرية، مصممة لهذه المكتبة؛ طباعة جيكلي على ورق قطني 310 جم، وهامش أبيض 90 مم، وبرواز مقولب مذهب بورق النحاس المعتق، وزجاج أكريليك، وحلقات تعليق. تُعلق كزوج أو فوق الكنبة.", mod="classic_bed")
proc("VAS-URN-CLS-044", "vase", "decor", "CLS", "Marble campana urn with brass ring handles",
     "جرة كامبانا من الرخام بمقابض حلقية نحاسية", "urn_campana", {},
     {"stone": STONE, "metal": [BRS]}, {"stone": WMB, "metal": BRS}, MC, LIV + ["entrance", "dining"], "mid", 1400, C(),
     "Decorative urn, {dims}: white marble campana (bell) urn turned in two parts on a square plinth, with aged-brass ring handles; not watertight, use a liner for fresh flowers.",
     "جرة ديكور، {dims}: جرة كامبانا (جرسية) من الرخام الأبيض مخروطة من قطعتين على قاعدة مربعة، بمقابض حلقية من النحاس المعتق؛ غير محكمة للماء، استخدم وعاءً داخليًا للزهور الطبيعية.")
proc("CDL-HUR-CLS-042", "candle_holder", "decor", "CLS", "Brass and glass hurricane candle holders, pair",
     "زوج من فوانيس الشموع من النحاس والزجاج", "hurricanes", {},
     {"metal": [BRS], "glass": [GLS, BRZ], "candle": [WAX, CER]}, {"metal": BRS, "glass": GLS, "candle": WAX}, MC, LIV + ["dining", "entrance"], "economy", 620, C(),
     "Hurricane candle holders, pair, as grouped {dims}: turned brass bases in an aged finish, hand-blown clear glass chimneys (420 and 320 mm overall), ivory pillar candles 70 x 120 mm included (use LED candles near curtains).",
     "زوج فوانيس شموع، المجموعة {dims}: قاعدتان مخروطتان من النحاس بتشطيب معتق، ومدخنتان من الزجاج الشفاف المنفوخ يدويًا (الارتفاع الكلي 420 و320 مم)، وشمعتان عاجيتان 70 × 120 مم مشمولتان (استخدم شموع LED قرب الستائر).")
proc("BKS-STK-STR-034", "books", "decor", "STR", "Coffee-table book stack with brass sphere",
     "مجموعة كتب طاولة القهوة مع كرة نحاسية", "books_stack", {},
     {"cover": [STN, SLT, TAU, LIN, NVY, EMR], "paper": [PAP], "metal": [BRS]}, {"cover": STN, "paper": PAP, "metal": BRS}, MC + ["warm_contemporary", "modern"], LIV + ["home_office"], "economy", 450, C(),
     "Styling set, as grouped {dims}: three cloth-bound hardcover books (340, 310 and 280 mm; covers plain, no titles) and a 100 mm aged-brass sphere on a turned stand. Price is an allowance; source books locally to the client's taste.",
     "مجموعة تنسيق، المجموعة {dims}: ثلاثة كتب بأغلفة قماشية صلبة (340 و310 و280 مم؛ أغلفة سادة بدون عناوين) وكرة من النحاس المعتق بقطر 100 مم على حامل مخروط. السعر تقديري؛ تُشترى الكتب محليًا حسب ذوق العميل.")
proc("SCU-ORB-CRV-020", "sculpture", "decor", "CRV", "Marble spheres on brass stands, pair",
     "كرتان من الرخام على حوامل نحاسية", "orbs_stand", {},
     {"stone": STONE, "metal": [BRS]}, {"stone": BMB, "metal": BRS}, MC + ["modern"], LIV + ["home_office", "entrance"], "economy", 520, C(),
     "Decorative spheres, pair, as grouped {dims}: polished Nero marble spheres of 120 and 90 mm on turned aged-brass cup stands.",
     "كرتان ديكور، المجموعة {dims}: كرتان من رخام نيرو الأسود المصقول بقطر 120 و90 مم على حوامل مخروطة من النحاس المعتق.")
proc("DEC-TRY-STR-050", "tray", "decor", "STR", "Marble tray with brass handles, 50 x 30",
     "صينية رخام بمقابض نحاسية، 50 × 30", "tray_marble", {},
     {"stone": STONE, "metal": [BRS]}, {"stone": WMB, "metal": BRS}, MC + ["modern"], LIV + ["dining", "master_bedroom"], "economy", 480, C(),
     "Tray, {dims}: white marble carved with a shallow well, felt pads underneath, aged-brass loop handles. For the cocktail ottoman or coffee table.",
     "صينية، {dims}: رخام أبيض محفور بتجويف ضحل، ولبادات من اللباد أسفلها، ومقابض حلقية من النحاس المعتق. لأوتومان الكوكتيل أو طاولة القهوة.")

# ================================================================== ARCHITECTURAL
proc("FPL-MRB-CLS-160", "fireplace", "architectural", "CLS", "Marble fireplace surround with electric firebox, 160 cm",
     "إطار مدفأة من الرخام مع مدفأة كهربائية، 160 سم", "fireplace_surround", {},
     {"stone": STONE, "firebox": [BLK, PBK], "glass": [BRZ]}, {"stone": WMB, "firebox": PBK, "glass": BRZ}, MC, LIV + ["majlis", "master_bedroom"], "luxury", 16500, C(0.9, 0.0, 0.0, 0.0),
     "Fireplace surround, {dims}: white marble fluted pilaster jambs on plinths, plain frieze with a raised centre tablet, moulded mantel shelf and a hearth slab, fixed to the wall with stainless cramps; fitted with a 900 mm built-in electric firebox (LED flame effect, 2 kW fan heater that can be left off) behind smoked glass. No flue needed. Supply and installation; the price includes the firebox.",
     "إطار مدفأة، {dims}: دعامات جانبية من الرخام الأبيض على شكل أعمدة مخددة على قواعد، وإفريز سادة بلوح بارز في الوسط، ورف علوي مقولب، وبلاطة أرضية أمامية، يُثبت بالجدار بمشابك من الستانلس ستيل؛ مزود بمدفأة كهربائية مدمجة بعرض 900 مم (تأثير لهب LED، ومدفأة هوائية 2 كيلوواط يمكن إيقافها) خلف زجاج مدخن. لا تحتاج مدخنة. توريد وتركيب؛ السعر يشمل المدفأة الكهربائية.")
proc("PLR-FLT-CLS-280", "pilaster", "architectural", "CLS", "Fluted wall pilaster, floor to ceiling, 280 cm",
     "عمود جداري مخدد من الأرض إلى السقف، 280 سم", "pilaster_fluted", {},
     {"panel": [PWH, GRG, PLS, CHR]}, {"panel": PWH}, MC, LIV + ["entrance", "majlis", "dining"], "mid", 1600, C(),
     "Wall pilaster, {dims}: moisture-resistant MDF, primed for paint (shown in white satin), moulded base, five-flute shaft and stepped capital; cut to ceiling height on site and fixed with adhesive and pins. Use in pairs to frame a fireplace, media wall or doorway. Price per pilaster, supplied and fitted.",
     "عمود جداري، {dims}: MDF مقاوم للرطوبة مجهز للدهان (معروض بالأبيض الساتان)، بقاعدة مقولبة وجسم بخمسة أخاديد وتاج متدرج؛ يُقص حسب ارتفاع السقف في الموقع ويُثبت باللاصق والمسامير. يُستخدم كزوج لتأطير المدفأة أو جدار التلفزيون أو المدخل. السعر للعمود الواحد شامل التوريد والتركيب.")
proc("WPN-ARC-CLS-120", "wall_panel", "architectural", "CLS", "Applied arched wall moulding with keystone, 120 x 240",
     "قوس جداري مقولب بحجر مفتاح، 120 × 240", "wall_arch_moulding", {},
     {"panel": [PWH, GRG, PLS, CHR]}, {"panel": PWH}, MC, LIV + ["entrance", "dining", "majlis"], "economy", 1300, C(),
     "Applied wall moulding, {dims}: polyurethane moulded arch frame (60 mm) with an inner bead, keystone and two impost blocks, primed for paint and finished in the wall colour or a contrast; frames a painting, sconce pair or niche. Supplied and fitted.",
     "قوس جداري مقولب، {dims}: إطار مقوس من البولي يوريثان المقولب (60 مم) بحافة داخلية وحجر مفتاح وكتلتين عند نقطة انطلاق القوس، مجهز للدهان بلون الجدار أو بلون مغاير؛ يؤطر لوحة أو زوج إضاءات جدارية أو تجويفًا. شامل التوريد والتركيب.")

json.dump({"batch": "15-living-modern-classic", "items": items}, open(os.path.join(HERE, "batch_15_living_classic.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
