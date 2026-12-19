"""Writes batch_13_office_scandi.json (home office, Scandinavian, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_13.py
40 procedural designs (owned): 35 new builders in tools/procedural/scandi_office.py, 5 reused.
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
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="scandi_office"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})






WOK, OAK49 = "MAT-WOD-WOK-068", "MAT-WOD-OAK-049"
PWH, PSG, PBK, CHRP = "MAT-PNT-WHT-001", "MAT-PNT-SGE-001", "MAT-PNT-BLK-001", "MAT-PNT-CHR-001"
FOG, CHRF, SGEF, SKY = "MAT-FAB-FOG-066", "MAT-FAB-CHR-066", "MAT-FAB-SGE-066", "MAT-FAB-SKY-066"
FEL, FELC, CRK = "MAT-FEL-GRY-001", "MAT-FEL-CHR-001", "MAT-CRK-NAT-001"
SCN, CUT = "MAT-TEX-SCN-001", "MAT-ART-CUT-001"
SC = ["scandinavian"]
OF = ["home_office"]
LW = [WOK, OAK, OAK49, SMK]          # light woods first
PNT = [PWH, PSG, CHRP]
UPF = [FOG, STN, OAT, CHRF, SGEF, BCL]
MET = [PWH, PBK]

# ================================================================== DESKS
proc("DSK-OAK-STR-140", "desk", "furniture", "STR", "White-oiled oak writing desk with drawer, 140 cm",
     "مكتب كتابة من البلوط بزيت أبيض بدرج، 140 سم", "desk_scandi", {},
     {"top": LW, "body": LW + PNT, "drawer": LW + PNT, "legs": LW}, {"top": WOK, "body": WOK, "drawer": WOK, "legs": WOK}, SC, OF, "mid", 2600, C(0.9, 0, 0, 0),
     "Writing desk, overall {dims}: 25 mm oak-veneered top with softened corners in white-oiled finish, slim apron with one wide handle-less drawer (finger groove under the front, soft-close runners), four solid-oak round tapered legs splayed 4 degrees. Cable hole on request.",
     "مكتب كتابة، الأبعاد الكلية {dims}: سطح بقشرة البلوط بسماكة 25 مم بزوايا ناعمة وتشطيب بالزيت الأبيض، وإطار رفيع بدرج عريض بلا مقبض (تجويف للأصابع أسفل الواجهة، ومجاري إغلاق هادئ)، وأربع أرجل دائرية مستدقة من البلوط الصلب مائلة للخارج 4 درجات. فتحة كابلات عند الطلب.")
proc("DSK-SST-STR-160", "desk", "furniture", "STR", "Electric sit-stand desk, oak top on white frame, 160 x 80",
     "مكتب كهربائي قابل لتعديل الارتفاع (جلوس ووقوف)، سطح بلوط على هيكل أبيض، 160 × 80", "desk_sit_stand", {},
     {"top": LW + [PWH], "metal": MET, "trim": [PBK]}, {"top": WOK, "metal": PWH, "trim": PBK}, SC + ["modern"], OF, "premium", 3900, C(0.9, 0, 0, 0),
     "Sit-stand desk shown at seated height, overall {dims}: 25 mm oak-veneered top with rounded corners on a white powder-coated steel frame with twin motors and three-stage columns (height range 650 to 1250 mm, load 100 kg), flat feet with levelling glides, memory control pad with four presets, steel cable tray under the rear edge. 220 V, Saudi plug.",
     "مكتب جلوس ووقوف معروض بارتفاع الجلوس، الأبعاد الكلية {dims}: سطح بقشرة البلوط بسماكة 25 مم بزوايا دائرية على هيكل من الصلب المطلي بالبودرة البيضاء بمحركين وأعمدة بثلاث مراحل (مدى الارتفاع 650 إلى 1250 مم، حمولة 100 كجم)، وأقدام مسطحة بقواعد تسوية، ولوحة تحكم بذاكرة لأربعة ارتفاعات، ومجرى كابلات من الصلب أسفل الحافة الخلفية. 220 فولت، قابس سعودي.")
proc("DSK-LSH-STR-160", "desk", "furniture", "STR", "L-shaped corner desk, oak and white, 160 x 150",
     "مكتب زاوية على شكل L، بلوط وأبيض، 160 × 150", "desk_l_shape", {},
     {"top": LW, "body": PNT + LW, "legs": LW}, {"top": WOK, "body": PWH, "legs": WOK}, SC, OF, "mid", 3400, C(0.9, 0, 0, 0.6),
     "Corner desk, overall {dims}: 25 mm oak-veneered L top (1.6 m main run, 1.5 m return on the right, both 700 mm deep) on white lacquered panel ends, a solid-oak round leg at the inside corner, white modesty panels along both backs. Handed: return on the left on request.",
     "مكتب زاوية، الأبعاد الكلية {dims}: سطح على شكل L بقشرة البلوط بسماكة 25 مم (امتداد رئيسي 1.6 م وامتداد جانبي 1.5 م على اليمين، بعمق 700 مم لكليهما) على ألواح جانبية مطلية باللاكيه الأبيض، ورجل دائرية من البلوط الصلب في الزاوية الداخلية، وألواح ساترة بيضاء على الظهرين. يتوفر بالامتداد على اليسار عند الطلب.")
proc("DSK-TRS-STR-150", "desk", "furniture", "STR", "Solid oak trestle desk, 150 cm",
     "مكتب من البلوط الصلب على حوامل (ترِسل)، 150 سم", "desk_trestle", {},
     {"top": LW, "legs": LW, "metal": [PBK]}, {"top": OAK49, "legs": OAK49, "metal": PBK}, SC + ["warm_contemporary"], OF + ["dining"], "premium", 3200, C(0.9, 0, 0, 0),
     "Trestle desk, overall {dims}: 30 mm solid-oak top in natural matt lacquer on two A-frame solid-oak trestles with a top rail and a lower cross bar, tied by a slim black powder-coated steel stretcher; trestles knock down for delivery.",
     "مكتب على حوامل، الأبعاد الكلية {dims}: سطح من البلوط الصلب بسماكة 30 مم بورنيش طبيعي مطفي على حاملين على شكل A من البلوط الصلب بعارضة علوية وعارضة سفلية، يربطهما قضيب رفيع من الصلب المطلي بالبودرة السوداء؛ الحوامل قابلة للفك للتوصيل.")
proc("DKW-FLD-STR-080", "wall_desk", "furniture", "STR", "Wall-mounted fold-down desk with pigeonholes, 80 cm",
     "مكتب جداري قابل للطي بخانات تنظيم، 80 سم", "desk_wall_fold", {},
     {"body": LW + PNT, "panel": LW, "metal": MET}, {"body": WOK, "panel": WOK, "metal": PBK}, SC, OF + ["master_bedroom", "children_bedroom"], "mid", 1450, C(0.8, 0, 0, 0),
     "Wall desk shown open, {dims} (open depth): oak-veneered cabinet with a shelf and pigeonholes behind a drop-front writing flap on two steel stays, small cupboard below with a finger-notch door. Mount on solid or block wall with the supplied rail so the open flap sits at 750 mm (cabinet bottom 450 mm above the floor); closed depth 200 mm.",
     "مكتب جداري معروض مفتوحًا، {dims} (العمق مفتوحًا): خزانة بقشرة البلوط برف وخانات تنظيم خلف غطاء كتابة قابل للإنزال على دعامتين من الصلب، وخزانة صغيرة أسفلها بباب بتجويف للأصابع. يُثبت على جدار مصمت أو بلوك بالسكة المرفقة بحيث يكون سطح الكتابة على ارتفاع 750 مم (أسفل الخزانة على 450 مم من الأرض)؛ العمق مغلقًا 200 مم.")
proc("SCD-OAK-STR-090", "secretary", "furniture", "STR", "Writing desk with white hutch and pigeonholes, 90 cm",
     "مكتب كتابة بوحدة علوية بيضاء وخانات تنظيم، 90 سم", "secretary_desk", {},
     {"top": LW, "body": PNT + LW, "drawer": LW + PNT, "legs": LW}, {"top": WOK, "body": PWH, "drawer": WOK, "legs": WOK}, SC, OF + ["children_bedroom", "master_bedroom"], "mid", 2900, C(0.8, 0, 0, 0),
     "Writing desk with hutch, overall {dims}: oak-veneered top and handle-less drawer on solid-oak tapered legs; white lacquered hutch 250 mm deep with three pigeonholes, a shelf, two small finger-notch drawers and a top shelf. The hutch is fixed to the wall with the anti-tip kit.",
     "مكتب كتابة بوحدة علوية، الأبعاد الكلية {dims}: سطح ودرج بلا مقبض بقشرة البلوط على أرجل مستدقة من البلوط الصلب؛ وحدة علوية مطلية باللاكيه الأبيض بعمق 250 مم بثلاث خانات ورف ودرجين صغيرين بتجويف للأصابع ورف علوي. تُثبت الوحدة العلوية بالجدار بطقم منع الانقلاب.")

# ================================================================== SEATING
proc("DCH-SHL-CRV-052", "chair", "furniture", "CRV", "Upholstered shell desk chair on oak legs",
     "كرسي مكتب بمقعد صدفي منجد على أرجل بلوط", "chair_shell_oak", {},
     {"seat": UPF, "legs": LW, "metal": [PBK]}, {"seat": FOG, "legs": WOK, "metal": PBK}, SC + ["modern"], OF + ["dining"], "mid", 1350, C(0.6, 0.3, 0, 0),
     "Desk or side chair, overall {dims}, seat height 460 mm: moulded polypropylene shell fully upholstered in fog-grey woven fabric over 10 mm foam, seat flowing into a low curved back with slight wings, on four splayed solid-oak legs on a black steel mounting plate; felt glides.",
     "كرسي مكتب أو جانبي، الأبعاد الكلية {dims}، ارتفاع المقعد 460 مم: صدفة مصبوبة من البولي بروبيلين منجدة بالكامل بقماش منسوج رمادي ضبابي فوق إسفنج 10 مم، والمقعد يمتد إلى ظهر منحنٍ منخفض بجناحين خفيفين، على أربع أرجل مائلة من البلوط الصلب مثبتة على لوح من الصلب الأسود؛ لبادات أسفل الأرجل.", seats=1, seat_h=0.46)
proc("OCH-OAK-CRV-062", "office_chair", "furniture", "CRV", "Swivel task chair with oak-veneer shell and upholstered pads",
     "كرسي مكتب دوار بقشرة بلوط ووسائد منجدة", "task_chair_oak", {},
     {"seat": UPF, "wood": LW, "metal": MET, "trim": [PBK]}, {"seat": FOG, "wood": WOK, "metal": PWH, "trim": PBK}, SC + ["modern"], OF, "premium", 2450, C(0.7, 0.4, 0, 0),
     "Task chair, overall {dims}, seat height 420 to 530 mm (shown 470): moulded oak-veneer seat shell with an upholstered pad and a curved oak-veneer backrest with a lumbar pad on a steel spine, synchro-tilt mechanism with tension and lock, class-4 gas lift, white aluminium five-star base on twin-wheel castors for hard floors. Meets EN 1335 dimensions.",
     "كرسي مكتب، الأبعاد الكلية {dims}، ارتفاع المقعد 420 إلى 530 مم (المعروض 470): مقعد مصبوب بقشرة البلوط بوسادة منجدة، وظهر منحنٍ بقشرة البلوط بوسادة دعم قطني على عمود من الصلب، وآلية إمالة متزامنة بضبط الشد والقفل، ورافعة غاز من الفئة 4، وقاعدة خماسية من الألمنيوم الأبيض على عجلات مزدوجة للأرضيات الصلبة. أبعاد مطابقة لمعيار EN 1335.", seats=1, seat_h=0.47)
proc("DCH-SPN-CRV-050", "chair", "furniture", "CRV", "Solid oak spindle-back desk chair",
     "كرسي مكتب من البلوط الصلب بظهر من القضبان المخروطة", "chair_spindle", {},
     {"wood": LW + [PSG, CHRP]}, {"wood": OAK49}, SC, OF + ["dining"], "mid", 1150, C(0.6, 0.3, 0, 0),
     "Spindle-back chair, overall {dims}, seat height 450 mm: solid oak in natural matt lacquer, 35 mm dished seat, four splayed round legs with H stretchers, seven turned spindles into a curved crest rail. Available painted sage or charcoal.",
     "كرسي بظهر قضبان، الأبعاد الكلية {dims}، ارتفاع المقعد 450 مم: بلوط صلب بورنيش طبيعي مطفي، ومقعد مقعّر بسماكة 35 مم، وأربع أرجل دائرية مائلة بعوارض على شكل H، وسبعة قضبان مخروطة تتصل بعارضة علوية منحنية. يتوفر مدهونًا بلون المريمية أو الفحمي.", seats=1, seat_h=0.45)
proc("ARM-RDG-STR-074", "armchair", "furniture", "STR", "Oak-frame reading lounge chair with loose cushions",
     "كرسي قراءة بإطار بلوط ووسائد منفصلة", "lounge_reading", {},
     {"legs": LW, "frame": LW, "fabric": UPF}, {"legs": OAK49, "frame": OAK49, "fabric": FOG}, SC + ["warm_contemporary"], OF + ["living", "master_bedroom"], "premium", 3600, C(0.6, 0, 0, 0),
     "Lounge chair, overall {dims}, seat height 400 mm: solid-oak frame with flat arms and a reclined back on webbing, loose seat and back cushions (foam with fibre wrap) in removable fog-grey woven covers with welted edges.",
     "كرسي استرخاء، الأبعاد الكلية {dims}، ارتفاع المقعد 400 مم: إطار من البلوط الصلب بمساند ذراعين مسطحة وظهر مائل على أحزمة مرنة، ووسائد مقعد وظهر منفصلة (إسفنج مغلف بالألياف) بأغطية قماش منسوج رمادي ضبابي قابلة للفك بحواف مبرْوزة.", seats=1, seat_h=0.40)
proc("POF-FTS-STR-055", "footstool", "furniture", "STR", "Oak footstool with loose cushion, 55 cm",
     "مسند قدمين من البلوط بوسادة منفصلة، 55 سم", "footstool_oak", {},
     {"legs": LW, "frame": LW, "fabric": UPF}, {"legs": OAK49, "frame": OAK49, "fabric": FOG}, SC + ["warm_contemporary"], OF + ["living"], "mid", 1100, C(),
     "Footstool to match ARM-RDG-STR-074, overall {dims}: solid-oak legs and rails, slatted deck, loose welted cushion in removable fog-grey woven cover.",
     "مسند قدمين مطابق لـ ARM-RDG-STR-074، الأبعاد الكلية {dims}: أرجل وعوارض من البلوط الصلب، وقاعدة شرائح، ووسادة منفصلة مبرْوزة بغطاء قماش منسوج رمادي ضبابي قابل للفك.")

# ================================================================== STORAGE
proc("PED-MBL-STR-042", "pedestal", "furniture", "STR", "Mobile three-drawer pedestal, white with oak top",
     "وحدة أدراج متنقلة بثلاثة أدراج، أبيض بسطح بلوط", "pedestal_mobile", {},
     {"body": PNT, "drawer": PNT + LW, "top": LW, "metal": [PBK, PWH]}, {"body": PWH, "drawer": PWH, "top": WOK, "metal": PBK}, SC, OF, "economy", 980, C(0.5, 0, 0, 0),
     "Mobile pedestal, overall {dims}: white lacquered carcass, oak-veneered top, two box drawers and an A4 / foolscap file drawer with finger notches on soft-close runners, central lock, four soft castors. Fits under desks 720 mm and higher.",
     "وحدة أدراج متنقلة، الأبعاد الكلية {dims}: هيكل مطلي باللاكيه الأبيض، وسطح بقشرة البلوط، ودرجان صغيران ودرج ملفات A4 / فولسكاب بتجويف للأصابع على مجاري إغلاق هادئ، وقفل مركزي، وأربع عجلات ناعمة. تناسب المكاتب بارتفاع 720 مم فأكثر.")
proc("BKC-SLT-STR-100", "bookcase", "furniture", "STR", "Oak bookcase with slatted sides and white base doors, 100 cm",
     "مكتبة كتب من البلوط بجوانب شرائح وأبواب سفلية بيضاء، 100 سم", "bookcase_slatted", {},
     {"wood": LW, "door": PNT + LW, "handle": LW}, {"wood": WOK, "door": PWH, "handle": WOK}, SC, OF + ["living", "children_bedroom"], "premium", 2700, C(0.8, 0, 0, 0),
     "Bookcase, overall {dims}: solid-oak posts with vertical-slat sides, five oak-veneered shelves (four adjustable), closed bottom section with two white lacquered doors and turned oak knobs. Fix to the wall with the anti-tip kit.",
     "مكتبة كتب، الأبعاد الكلية {dims}: قوائم من البلوط الصلب بجوانب من شرائح عمودية، وخمسة رفوف بقشرة البلوط (أربعة قابلة للتعديل)، وقسم سفلي مغلق ببابين مطليين باللاكيه الأبيض ومقابض مخروطة من البلوط. يُثبت بالجدار بطقم منع الانقلاب.")
proc("CRD-SLT-STR-160", "credenza", "furniture", "STR", "Low credenza with oak-slat sliding doors, 160 cm",
     "خزانة منخفضة بأبواب منزلقة من شرائح البلوط، 160 سم", "credenza_slatted", {},
     {"body": PNT + LW, "door": LW, "legs": LW}, {"body": PWH, "door": WOK, "legs": WOK}, SC, OF + ["living", "dining"], "premium", 3800, C(0.8, 0, 0, 0),
     "Credenza, overall {dims}: white lacquered case with one open bay and shelf, two sliding doors faced in vertical solid-oak slats with soft-close tracks (shelves and a file rail behind), on an oak base frame with four tapered legs.",
     "خزانة منخفضة، الأبعاد الكلية {dims}: هيكل مطلي باللاكيه الأبيض بقسم مفتوح ورف، وبابان منزلقان مكسوان بشرائح عمودية من البلوط الصلب على مجاري إغلاق هادئ (رفوف وقضيب ملفات خلفهما)، على إطار قاعدة من البلوط بأربع أرجل مستدقة.", vgrain=["legs", "door"])
proc("CAB-TLL-STR-080", "cabinet", "furniture", "STR", "Tall two-door storage cabinet, white and oak, 80 cm",
     "خزانة تخزين طويلة ببابين، أبيض وبلوط، 80 سم", "cabinet_tall", {},
     {"body": PNT + LW, "door": LW + PNT, "legs": LW}, {"body": PWH, "door": WOK, "legs": WOK}, SC, OF + ["living", "entrance"], "mid", 2600, C(0.8, 0, 0, 0),
     "Tall cabinet, overall {dims}: white lacquered case on an oak base with tapered legs, two oak-veneered doors with a shared half-round finger pull and soft-close hinges, four adjustable shelves inside (not modelled). Fix to the wall with the anti-tip kit.",
     "خزانة طويلة، الأبعاد الكلية {dims}: هيكل مطلي باللاكيه الأبيض على قاعدة من البلوط بأرجل مستدقة، وبابان بقشرة البلوط بتجويف نصف دائري مشترك للأصابع ومفصلات إغلاق هادئ، وأربعة رفوف قابلة للتعديل من الداخل (غير منمذجة). تُثبت بالجدار بطقم منع الانقلاب.", vgrain=["legs", "door"])
proc("SHF-RAL-STR-080", "shelving", "furniture", "STR", "Wall-rail shelving with oak shelves and cabinet, 80 cm",
     "نظام رفوف على قضبان جدارية برفوف وخزانة من البلوط، 80 سم", "shelving_rail", {},
     {"metal": MET, "wood": LW}, {"metal": PWH, "wood": WOK}, SC, OF + ["living"], "mid", 1350, C(0.5, 0, 0, 0),
     "Wall shelving, overall {dims}: two white powder-coated slotted steel uprights screwed to the wall, steel brackets, four oak-veneered shelves (one deeper desk-height shelf) and a small oak cabinet with a finger-notch drop door; all heights adjustable on a 50 mm pitch. Solid or block wall fixings.",
     "رفوف جدارية، الأبعاد الكلية {dims}: قائمان مثقبان من الصلب المطلي بالبودرة البيضاء يُثبتان بالجدار، وحوامل من الصلب، وأربعة رفوف بقشرة البلوط (أحدها أعمق بارتفاع المكتب)، وخزانة صغيرة من البلوط بباب قابل للإنزال بتجويف للأصابع؛ كل الارتفاعات قابلة للتعديل بخطوة 50 مم. مثبتات للجدار المصمت أو البلوك.")
proc("SHF-PEG-STR-090", "pegboard", "furniture", "STR", "Birch-ply pegboard with oak shelves and pegs, 90 cm",
     "لوح تثبيت مثقب من خشب البتولا برفوف وأوتاد من البلوط، 90 سم", "pegboard_wall", {},
     {"panel": [WOK] + PNT, "wood": LW}, {"panel": WOK, "wood": OAK49}, SC, OF + ["children_bedroom", "entrance"], "economy", 420, C(),
     "Wall pegboard, {dims}: 18 mm birch plywood (shown in white-oil finish) with a 40 mm grid of 8 mm holes on 20 mm battens, two oak shelves on dowels and four turned oak pegs, all movable.",
     "لوح تثبيت جداري، {dims}: خشب بتولا رقائقي بسماكة 18 مم (معروض بتشطيب الزيت الأبيض) بشبكة ثقوب 8 مم بخطوة 40 مم على مساند 20 مم، ورفّان من البلوط على أوتاد وأربعة أوتاد مخروطة من البلوط، كلها قابلة للنقل.")

# ================================================================== TABLES / TROLLEY
proc("STB-TRY-CRV-042", "side_table", "furniture", "CRV", "Round oak tray-top side table, 42 cm",
     "طاولة جانبية دائرية من البلوط بسطح صينية، 42 سم", "side_table_tray", {},
     {"top": LW + PNT, "legs": LW}, {"top": OAK49, "legs": OAK49}, SC, OF + ["living", "master_bedroom"], "economy", 650, C(),
     "Side table, overall {dims}: solid-oak tray top with a raised lip, three splayed round legs, lower ring shelf; natural matt lacquer.",
     "طاولة جانبية، الأبعاد الكلية {dims}: سطح صينية من البلوط الصلب بحافة مرتفعة، وثلاث أرجل دائرية مائلة، ورف دائري سفلي؛ ورنيش طبيعي مطفي.")
proc("TRL-OFF-STR-042", "trolley", "furniture", "STR", "Three-tier office trolley, white steel and oak",
     "عربة مكتب بثلاثة أدوار، صلب أبيض وبلوط", "trolley_office", {},
     {"wood": LW, "metal": MET + [PSG], "trim": [PBK]}, {"wood": WOK, "metal": PWH, "trim": PBK}, SC, OF + ["children_bedroom"], "economy", 690, C(),
     "Office trolley, overall {dims}: three oak-veneered shelves in white powder-coated steel rims (raised rim on the top tier), four steel tube uprights, soft castors (two locking).",
     "عربة مكتب، الأبعاد الكلية {dims}: ثلاثة رفوف بقشرة البلوط داخل حواف من الصلب المطلي بالبودرة البيضاء (حافة مرتفعة في الدور العلوي)، وأربعة قوائم أنبوبية من الصلب، وعجلات ناعمة (اثنتان بقفل).")

# ================================================================== LIGHTING
proc("TLP-PIV-STR-048", "table_lamp", "lighting", "STR", "Pivoting spring-arm desk lamp, white with oak base",
     "مصباح مكتب بذراع زنبركية متحركة، أبيض بقاعدة بلوط", "lamp_desk_pivot", {},
     {"base": LW, "metal": MET, "shade": MET + [PSG], "bulb": [BLB]}, {"base": WOK, "metal": PWH, "shade": PWH, "bulb": BLB}, SC, OF + ["children_bedroom"], "economy", 520, C(),
     "Desk lamp, overall {dims} (reach about 380 mm): white-oiled oak base, white powder-coated steel post and twin arms balanced by tension springs, knuckle joints, conical steel shade; E27 LED 8 W 2700 K, switch on the cable. Clamp base available.",
     "مصباح مكتب، الأبعاد الكلية {dims} (امتداد نحو 380 مم): قاعدة من البلوط بزيت أبيض، وقائم وذراعان مزدوجتان من الصلب المطلي بالبودرة البيضاء متوازنتان بزنبركات شد، ومفاصل، وغطاء مخروطي من الصلب؛ لمبة E27 LED بقدرة 8 واط و2700 كلفن، ومفتاح على السلك. تتوفر قاعدة مشبك.")
proc("TLP-MSH-CRV-032", "table_lamp", "lighting", "CRV", "Opal glass mushroom table lamp on oak foot",
     "مصباح طاولة بشكل فطر من الزجاج الأوبال على قاعدة بلوط", "lamp_mushroom_opal", {},
     {"base": LW, "glass": [OPL], "bulb": [BLB]}, {"base": WOK, "glass": OPL, "bulb": BLB}, SC + ["modern"], OF + ["living", "master_bedroom", "children_bedroom"], "mid", 690, C(),
     "Table lamp, overall {dims}: mouth-blown opal glass mushroom dome on an opal glass stem, white-oiled oak foot; E14 LED 5 W 2700 K, dimmer on the cable.",
     "مصباح طاولة، الأبعاد الكلية {dims}: قبة على شكل فطر من الزجاج الأوبال المنفوخ يدويًا على ساق من الزجاج الأوبال، وقاعدة من البلوط بزيت أبيض؛ لمبة E14 LED بقدرة 5 واط و2700 كلفن، ومخفت إضاءة على السلك.")
proc("PND-PLT-CRV-050", "pendant", "lighting", "CRV", "Layered three-plate pendant, white, 50 cm",
     "ثريا معلقة بثلاث طبقات من الأطباق، أبيض، 50 سم", "pendant_plates", {},
     {"metal": MET + [PSG], "trim": [PBK, PWH], "bulb": [BLB]}, {"metal": PWH, "trim": PWH, "bulb": BLB}, SC, OF + ["dining", "living"], "mid", 1250, C(),
     "Pendant, {dims} at 800 mm drop (cable adjustable to 2 m): three stacked spun-aluminium plates in white powder coat, matt white inside, giving glare-free down and side light; E27 LED 10 W 2700 K; white canopy and textile cable. Hard-wired.",
     "ثريا معلقة، {dims} بتدلٍّ 800 مم (السلك قابل للتعديل حتى 2 م): ثلاثة أطباق متراكبة من الألمنيوم المشكّل بالدوران بطلاء بودرة أبيض، أبيض مطفي من الداخل، تعطي إضاءة سفلية وجانبية بلا وهج؛ لمبة E27 LED بقدرة 10 واط و2700 كلفن؛ قاعدة سقف بيضاء وسلك مكسو بالقماش. توصيل كهربائي ثابت.")
proc("PND-RIB-CRV-040", "pendant", "lighting", "CRV", "Oak-veneer ribbon globe pendant, 40 cm",
     "ثريا معلقة كروية من شرائط قشرة البلوط، 40 سم", "pendant_oak_ribbon", {},
     {"wood": LW, "metal": MET, "trim": [PBK, PWH], "bulb": [BLB]}, {"wood": WOK, "metal": PWH, "trim": PWH, "bulb": BLB}, SC + ["warm_contemporary"], OF + ["dining", "living", "master_bedroom"], "mid", 980, C(),
     "Pendant, {dims} at 850 mm drop: 24 ribbons of oak veneer bent over a globe form with open gaps that throw a soft striped light, white collars, textile cable and canopy; E27 LED 8 W 2700 K. Hard-wired.",
     "ثريا معلقة، {dims} بتدلٍّ 850 مم: 24 شريطًا من قشرة البلوط مثنية على شكل كرة بفراغات مفتوحة تعطي ضوءًا ناعمًا مخططًا، وأطواق بيضاء، وسلك مكسو بالقماش وقاعدة سقف؛ لمبة E27 LED بقدرة 8 واط و2700 كلفن. توصيل كهربائي ثابت.")
proc("FLP-TRP-STR-150", "floor_lamp", "lighting", "STR", "Oak tripod floor lamp with linen drum shade",
     "مصباح أرضي ثلاثي الأرجل من البلوط بغطاء أسطواني من الكتان", "floor_lamp_tripod", {},
     {"legs": LW, "metal": [PBK, PWH], "shade": [LIN, WHT, FOG, OAT], "bulb": [BLB]}, {"legs": OAK49, "metal": PBK, "shade": LIN, "bulb": BLB}, SC, OF + ["living", "master_bedroom"], "economy", 890, C(),
     "Floor lamp, overall {dims}: three solid-oak legs on a black steel hub, linen-look drum shade 450 mm diameter; E27 LED 10 W 2700 K, foot switch on the cable.",
     "مصباح أرضي، الأبعاد الكلية {dims}: ثلاث أرجل من البلوط الصلب على محور من الصلب الأسود، وغطاء أسطواني بمظهر الكتان بقطر 450 مم؛ لمبة E27 LED بقدرة 10 واط و2700 كلفن، ومفتاح قدم على السلك.")
proc("WSC-ARM-STR-055", "wall_lamp", "lighting", "STR", "Swing-arm wall reading lamp with oak grip",
     "مصباح جداري للقراءة بذراع متأرجحة ومقبض بلوط", "wall_swing_light", {},
     {"metal": MET + [PSG], "wood": LW, "shade": MET + [PSG], "bulb": [BLB]}, {"metal": PWH, "wood": WOK, "shade": PWH, "bulb": BLB}, SC, OF + ["master_bedroom", "living"], "economy", 450, C(),
     "Wall lamp shown with the arm swung straight out, {dims}: round white wall plate, white powder-coated steel arm swinging 180 degrees with an oak grip, conical shade aimed down; E14 LED 5 W 2700 K. Plug-in with cable and switch, or hard-wired; plate centre about 1.2 m above the floor by a desk.",
     "مصباح جداري معروض بالذراع ممدودة للأمام، {dims}: قاعدة جدارية دائرية بيضاء، وذراع من الصلب المطلي بالبودرة البيضاء تتأرجح 180 درجة بمقبض من البلوط، وغطاء مخروطي موجه للأسفل؛ لمبة E14 LED بقدرة 5 واط و2700 كلفن. بسلك ومفتاح للقابس أو توصيل ثابت؛ مركز القاعدة على ارتفاع 1.2 م تقريبًا بجانب المكتب.")
proc("TRK-SPT-STR-150", "track_light", "lighting", "STR", "Ceiling track with three LED spotlights, 1.5 m",
     "مسار سقفي بثلاثة كشافات LED، 1.5 م", "track_spots", {},
     {"metal": MET, "glass": [OPL]}, {"metal": PWH, "glass": OPL}, SC + ["modern"], OF + ["living", "dining"], "mid", 980, C(),
     "Track light, {dims}: 1.5 m surface-mounted single-circuit track in white, three adjustable spotlights (12 W LED, 3000 K, 36 degree beam, CRI 90) on adapters; aim one at the desk, two at shelving or art. Hard-wired.",
     "إضاءة مسار، {dims}: مسار سطحي أحادي الدائرة بطول 1.5 م باللون الأبيض، وثلاثة كشافات قابلة للتوجيه (LED بقدرة 12 واط، 3000 كلفن، زاوية 36 درجة، CRI 90) على محولات؛ يُوجه أحدها إلى المكتب واثنان إلى الرفوف أو اللوحات. توصيل كهربائي ثابت.")

# ================================================================== TEXTILES
proc("RUG-SCN-STR-300", "rug", "textiles", "STR", "Scandinavian flat-weave wool rug, ivory with charcoal diamonds, 200 x 300",
     "سجادة صوف منسوجة مسطحة إسكندنافية، عاجي بمعينات فحمية، 200 × 300", "rug_plain", {"W": 2.0, "L": 3.0, "t": 0.008},
     {"fabric": [SCN, "MAT-TEX-HRB-001", "MAT-TEX-WRG-001"]}, {"fabric": SCN}, SC, OF + ["living", "master_bedroom", "dining"], "premium", 2900, C(),
     "Flat-weave rug, {dims}: hand-loomed wool on a cotton warp, ivory ground with rows of stepped charcoal-outlined diamonds with sage and sand centres, double-line border and striped ends; reversible, 8 mm. Original design for this library.",
     "سجادة منسوجة مسطحة، {dims}: صوف منسوج يدويًا على سدى قطني، أرضية عاجية بصفوف من المعينات المتدرجة بحدود فحمية ومراكز بلون المريمية والرمل، وإطار بخطين وأطراف مخططة؛ وجهان، 8 مم. تصميم أصلي لهذه المكتبة.", mod="bedroom")
proc("CUR-FOG-STR-140", "curtain", "textiles", "STR", "Fog-grey linen-look curtain panel, 140 cm",
     "لوح ستارة بمظهر الكتان رمادي ضبابي، 140 سم", "curtain", {"W": 1.40, "H": 2.70, "seed": 13},
     {"fabric": [FOG, LIN, WHT, OAT, SGEF]}, {"fabric": FOG}, SC, OF + ["living", "master_bedroom"], "economy", 420, C(),
     "Curtain panel, {dims}: linen-look polyester-linen blend in fog grey, unlined (light-filtering, not sheer), ripple-fold heading on a ceiling track, 100% fullness, weighted hem. Price per panel; track not included.",
     "لوح ستارة، {dims}: مزيج كتان وبوليستر بمظهر الكتان بلون رمادي ضبابي، بلا بطانة (يخفف الضوء، غير شفاف)، بثنيات متموجة على مسار سقفي، امتلاء 100%، وحاشية مثقلة. السعر للوح الواحد؛ المسار غير مشمول.", mod="drape")
proc("BLD-ROL-STR-120", "blind", "textiles", "STR", "Light-filtering roller blind with oak bottom bar, 120 cm",
     "ستارة رول مخففة للضوء بقضيب سفلي من البلوط، 120 سم", "roller_blind", {},
     {"fabric": [FOG, LIN, WHT, OAT], "metal": MET, "wood": LW, "trim": [PBK, PWH]}, {"fabric": LIN, "metal": PWH, "wood": WOK, "trim": PWH}, SC, OF + ["living", "master_bedroom", "children_bedroom"], "economy", 380, C(),
     "Roller blind shown lowered 950 mm, {dims}: light-filtering linen-look fabric (reduces screen glare; blackout on request), white aluminium cassette, solid-oak bottom bar, side bead chain with child-safety tensioner. Made to measure for the window recess; price for 1.2 x 1.6 m.",
     "ستارة رول معروضة منخفضة 950 مم، {dims}: قماش بمظهر الكتان مخفف للضوء (يقلل وهج الشاشة؛ معتم عند الطلب)، وعلبة من الألمنيوم الأبيض، وقضيب سفلي من البلوط الصلب، وسلسلة خرز جانبية بشادّ أمان للأطفال. تُفصّل حسب فتحة النافذة؛ السعر لمقاس 1.2 × 1.6 م.")
proc("CUS-SCN-STR-050", "cushion", "textiles", "STR", "Cushion trio, fog linen and sage, Scandinavian",
     "مجموعة ثلاث وسائد، كتان ضبابي ومريمية، إسكندنافية", "cushion_trio", {},
     {"cushion": [FOG, LIN, WHT, BCL, STN], "fabric": [SGEF, SKY, CHRF, "MAT-FAB-MUS-066"]}, {"cushion": FOG, "fabric": SGEF}, SC, OF + ["living", "master_bedroom"], "economy", 290, C(),
     "Cushion set, {dims} as styled: two 50 x 50 cm feather-filled cushions in fog-grey linen-look covers and a 30 x 50 cm lumbar in sage, zipped removable covers.",
     "مجموعة وسائد، {dims} كما هي منسقة: وسادتان 50 × 50 سم محشوتان بالريش بأغطية بمظهر الكتان رمادي ضبابي، ووسادة قطنية 30 × 50 سم بلون المريمية، بأغطية بسحاب قابلة للفك.", mod="warm_living")
proc("PAD-DSK-STR-080", "desk_pad", "textiles", "STR", "Wool felt desk mat, 80 x 40",
     "مفرش مكتب من لباد الصوف، 80 × 40", "desk_pad", {},
     {"fabric": [FEL, FELC]}, {"fabric": FELC}, SC, OF, "economy", 160, C(),
     "Desk mat, {dims}: 4 mm pressed wool felt with rounded corners and a stitched channel 10 mm in, non-slip.",
     "مفرش مكتب، {dims}: لباد صوف مضغوط بسماكة 4 مم بزوايا دائرية وخط مخيط على بعد 10 مم من الحافة، مانع للانزلاق.")

# ================================================================== DECOR
proc("DEC-ORG-STR-030", "desk_set", "decor", "STR", "Desk organiser set, oak and white steel",
     "طقم منظم مكتب، بلوط وصلب أبيض", "desk_organiser", {},
     {"wood": LW, "metal": MET, "trim": [PBK], "paper": [PAP]}, {"wood": WOK, "metal": PWH, "trim": PBK, "paper": PAP}, SC, OF, "economy", 340, C(),
     "Desk set, {dims} overall: solid-oak pen tray with three compartments, oak pen pot (pencils for styling), two-tier white powder-coated steel A4 letter tray, oak phone stand.",
     "طقم مكتب، {dims} إجمالًا: صينية أقلام من البلوط الصلب بثلاث خانات، وكوب أقلام من البلوط (الأقلام للتنسيق)، وصينية أوراق A4 بطابقين من الصلب المطلي بالبودرة البيضاء، وحامل هاتف من البلوط.")
proc("DEC-BKE-STR-042", "bookends", "decor", "STR", "Oak and steel bookends with styled books",
     "حاملا كتب من البلوط والصلب مع كتب للتنسيق", "bookends_books", {},
     {"wood": LW, "metal": [PBK, PWH], "book": [SGEF, STN, SKY, OAT], "cover": [CHRF, FOG, RST], "paper": [PAP]}, {"wood": WOK, "metal": PBK, "book": SGEF, "cover": STN, "paper": PAP},
     SC, OF + ["living"], "economy", 230, C(),
     "Pair of bookends, {dims} as styled: solid-oak blocks on black steel L plates that slide under the first book. Price for the bookends; cloth-bound books shown for styling.",
     "زوج حاملات كتب، {dims} كما هي منسقة: كتلتان من البلوط الصلب على لوحين من الصلب الأسود على شكل L ينزلقان تحت الكتاب الأول. السعر للحاملين؛ الكتب المجلدة بالقماش للتنسيق.")
proc("DEC-MAG-STR-030", "magazine_files", "decor", "STR", "Set of three felt magazine files",
     "طقم ثلاثة حوافظ مجلات من اللباد", "magazine_files", {},
     {"fabric": [FEL, FELC], "paper": [PAP]}, {"fabric": FEL, "paper": PAP}, SC, OF, "economy", 210, C(),
     "Magazine files, {dims} as a set: three A4 files in 4 mm pressed wool felt with an angled cut-away side. Magazines shown for styling.",
     "حوافظ مجلات، {dims} للطقم: ثلاث حوافظ A4 من لباد الصوف المضغوط بسماكة 4 مم بجانب مقطوع مائل. المجلات للتنسيق.")
proc("BSK-FEL-STR-032", "basket", "decor", "STR", "Felt storage basket with leather handles, 32 cm",
     "سلة تخزين من اللباد بمقابض جلدية، 32 سم", "felt_basket", {},
     {"fabric": [FEL, FELC], "leather": [TAN, BLKL]}, {"fabric": FEL, "leather": TAN}, SC, OF + ["living", "children_bedroom"], "economy", 150, C(),
     "Basket or paper bin, {dims}: 6 mm pressed wool felt, cut handles trimmed with tan leather tabs.",
     "سلة أو سلة أوراق، {dims}: لباد صوف مضغوط بسماكة 6 مم، بمقابض مقطوعة مدعمة بأشرطة من الجلد البني.")
proc("ART-CUT-STR-050", "art", "decor", "STR", "Framed print, Cut-paper shapes, 50 x 70 in oak",
     "لوحة مطبوعة مؤطرة، أشكال ورق مقصوص، 50 × 70 بإطار بلوط", "print_framed", {"W": 0.50, "H": 0.70, "mount": 0.0, "frame": 0.022, "depth": 0.025},
     {"panel": [CUT], "fabric": [WHT], "wood": LW + [PWH, PBK], "glass": [GLS]}, {"panel": CUT, "fabric": WHT, "wood": WOK, "glass": GLS}, SC, OF + ["living", "master_bedroom"], "economy", 420, C(),
     "Framed print, overall {dims}: original cut-paper design for this library (sage arch, ochre sun, ink-blue leaf), giclee on 240 g matt paper, slim white-oiled oak frame, acrylic glazing, hung with D-rings.",
     "لوحة مؤطرة، الأبعاد الكلية {dims}: تصميم أصلي بأشكال الورق المقصوص لهذه المكتبة (قوس مريمية وشمس مغرة وورقة زرقاء حبرية)، طباعة جيكلي على ورق مطفي 240 جم، وإطار رفيع من البلوط بزيت أبيض، وزجاج أكريليك، تُعلق بحلقات D.", mod="kids")
proc("DEC-PNC-STR-090", "pinboard", "decor", "STR", "Cork pinboard in oak frame, 90 x 60",
     "لوحة دبابيس من الفلين بإطار بلوط، 90 × 60", "pinboard_felt", {},
     {"fabric": [CRK, FEL, FELC], "wood": LW + [PWH]}, {"fabric": CRK, "wood": WOK}, SC, OF + ["children_bedroom", "entrance"], "economy", 260, C(),
     "Pinboard, {dims}: 20 mm natural agglomerated cork in a solid-oak frame (felt facing on request), wall-hung on two keyhole plates.",
     "لوحة دبابيس، {dims}: فلين طبيعي مضغوط بسماكة 20 مم بإطار من البلوط الصلب (وجه من اللباد عند الطلب)، تُعلق على الجدار بلوحي تعليق.", mod="dining_office")
proc("CLK-OAK-CRV-030", "clock", "decor", "CRV", "Solid oak wall clock with dot markers, 30 cm",
     "ساعة حائط من البلوط الصلب بعلامات نقطية، 30 سم", "clock_oak", {},
     {"wood": LW, "metal": [PBK, PWH]}, {"wood": WOK, "metal": PBK}, SC, OF + ["living", "children_bedroom"], "economy", 240, C(),
     "Wall clock, {dims}: 30 mm solid white-oiled oak disc, inset black dot markers, black hands, silent sweep quartz movement (AA battery). No branding.",
     "ساعة حائط، {dims}: قرص من البلوط الصلب بزيت أبيض بسماكة 30 مم، وعلامات نقطية سوداء مدمجة، وعقارب سوداء، وآلية كوارتز صامتة بحركة انسيابية (بطارية AA). بلا علامة تجارية.")

# ================================================================== ARCHITECTURAL
proc("WPN-FEL-STR-060", "wall_panel", "architectural", "STR", "Grooved acoustic felt wall panel, 60 x 240",
     "لوح جداري صوتي من اللباد بحزوز، 60 × 240", "felt_wall_panel", {},
     {"fabric": [FEL, FELC], "wood": LW}, {"fabric": FEL, "wood": WOK}, SC + ["modern"], OF + ["living", "master_bedroom"], "economy", 340, C(),
     "Acoustic wall panel, {dims}: 24 mm pressed felt board (recycled PET and wool) with V-grooves at 100 mm, solid-oak top cap; NRC about 0.6 on battens with a 25 mm air gap. Bonded or clip-fixed to the wall; price per panel, supply only.",
     "لوح جداري صوتي، {dims}: لوح لباد مضغوط بسماكة 24 مم (بوليستر معاد تدويره وصوف) بحزوز على شكل V كل 100 مم، وغطاء علوي من البلوط الصلب؛ معامل امتصاص NRC نحو 0.6 على مساند بفراغ هوائي 25 مم. يُلصق أو يُثبت بمشابك على الجدار؛ السعر للوح، توريد فقط.", vgrain=["fabric"])
proc("JNR-DSK-STR-240", "joinery", "architectural", "STR", "Built-in study wall with desk bay and cupboards, 2.4 m",
     "وحدة مكتب مدمجة بالجدار مع خزائن، 2.4 م", "builtin_desk_wall", {},
     {"body": PNT, "door": PNT + LW, "top": LW, "handle": [PBK, PWH]}, {"body": PWH, "door": PWH, "top": WOK, "handle": PBK}, SC + ["modern"], OF + ["children_bedroom", "master_bedroom"], "luxury", 14500, C(0.9, 0, 0, 0),
     "Built-in joinery, {dims}: two full-height cupboards (shelves and a hanging section inside) with white lacquered doors and half-round finger pulls either side of a 1.2 m oak-veneered desk bay at 750 mm with two open oak shelves and an overhead cupboard, recessed plinth, cable grommet. Made to measure on site in MDF and birch ply; price supply and install for 2.4 x 2.4 m (Riyadh or Jeddah joinery workshop, estimate).",
     "نجارة مدمجة، {dims}: خزانتان بكامل الارتفاع (رفوف وقسم تعليق من الداخل) بأبواب مطلية باللاكيه الأبيض وتجاويف نصف دائرية للأصابع على جانبي مكتب بعرض 1.2 م بقشرة البلوط على ارتفاع 750 مم، برفّين مفتوحين من البلوط وخزانة علوية، وقاعدة غائرة، وفتحة كابلات. تُصنع حسب المقاس في الموقع من MDF وخشب البتولا الرقائقي؛ السعر توريد وتركيب لمقاس 2.4 × 2.4 م (ورشة نجارة في الرياض أو جدة، تقدير).")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "13-home-office-scandinavian",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (IKEA KSA, Home Centre, Pan Home, H&M Home and Zara Home KSA, Saudi office-furniture dealers, Riyadh and Jeddah joinery workshops), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(HERE, "batch_13_office_scandi.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
