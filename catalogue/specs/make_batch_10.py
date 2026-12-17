"""Writes batch_10_living_warm.json (living room, warm contemporary, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_10.py
40 procedural designs (owned): 32 new builders in tools/procedural/warm_living.py, 8 reused.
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
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="warm_living"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})


# ================================================================== SOFAS
proc("SOF-CRV-CRV-300", "sofa", "furniture", "CRV", "Curved crescent sofa in ivory boucle, oak plinth, 300 cm",
     "كنبة هلالية منحنية بقماش بوكليه عاجي على قاعدة بلوط، 300 سم", "sofa_curved", {},
     {"fabric": UPH, "cushion": UPH, "legs": WOOD + [BLK]}, {"fabric": BCL, "cushion": BCL, "legs": OAK},
     WC + ["modern"], LIV + ["majlis"], "premium", 14500, C(0.9, 0.1, 0.2, 0.2),
     "Four-seat crescent sofa, overall {dims}: one continuous curved back (2.8 m radius) on an upholstered base, three sector seat cushions in ivory boucle (feather-wrapped high-resilience foam), recessed solid-oak plinth. Seat height 420 mm. Kiln-dried hardwood and plywood frame, removable covers.",
     "كنبة هلالية لأربعة أشخاص، الأبعاد الكلية {dims}: ظهر منحنٍ متصل (نصف قطر 2.8 م) على قاعدة منجدة، وثلاث وسائد مقعد مقطعية بقماش بوكليه عاجي (إسفنج عالي المرونة مغلف بالريش)، على قاعدة غائرة من البلوط الصلب. ارتفاع المقعد 420 مم. هيكل من الخشب الصلب المجفف والأبلكاش، والأغطية قابلة للفك.",
     seats=4, seat_h=0.42)
proc("SOF-MOD-STR-330", "sofa", "furniture", "STR", "Low modular three-seat sofa, camel linen, 330 cm",
     "كنبة معيارية منخفضة لثلاثة أشخاص، كتان بلون الجمل، 330 سم", "sofa_modular", {},
     {"fabric": UPH, "cushion": UPH, "legs": WOOD + [BLK]}, {"fabric": CML, "cushion": CML, "legs": OAK},
     WC + ["modern", "scandinavian"], LIV, "premium", 11900, C(0.9, 0, 0.1, 0.1),
     "Modular sofa of three 960 mm modules with two wide low arms, overall {dims}: deep seats (about 850 mm) with welted box cushions, a loose back cushion per module, camel linen-look fabric, recessed oak plinth. Modules can be re-arranged or extended; seat height 410 mm.",
     "كنبة معيارية من ثلاث وحدات بعرض 960 مم وذراعين عريضين منخفضين، الأبعاد الكلية {dims}: مقاعد عميقة (حوالي 850 مم) بوسائد مقعد بحواف بارزة، ووسادة ظهر لكل وحدة، بقماش بمظهر الكتان بلون الجمل، على قاعدة غائرة من البلوط. يمكن إعادة ترتيب الوحدات أو إضافة وحدات؛ ارتفاع المقعد 410 مم.",
     seats=3, seat_h=0.41)
proc("SOF-COR-STR-300", "sofa", "furniture", "STR", "Corner sofa with left chaise, oat linen, 300 x 170",
     "كنبة زاوية بمسند أرجل يسار، كتان شوفاني، 300 × 170", "sofa_corner", {},
     {"fabric": UPH, "cushion": UPH, "legs": WOOD + [BLK]}, {"fabric": OAT, "cushion": OAT, "legs": OAK},
     WC + ["modern", "scandinavian"], LIV, "premium", 12800, C(0.9, 0, 0.1, 0.1),
     "Corner sofa with an open-ended chaise on the left, overall {dims}: upholstered L base, one arm on the right, chaise cushion and two seat cushions, three back cushions, oat linen-look fabric, recessed oak plinth. A mirrored (right-hand chaise) version is made to order. Seat height 420 mm.",
     "كنبة زاوية بمسند أرجل مفتوح على اليسار، الأبعاد الكلية {dims}: قاعدة منجدة على شكل L، ذراع على اليمين، وسادة للمسند ووسادتا مقعد وثلاث وسائد ظهر، بقماش بمظهر الكتان شوفاني، على قاعدة غائرة من البلوط. تتوفر نسخة معكوسة (المسند على اليمين) حسب الطلب. ارتفاع المقعد 420 مم.",
     seats=4, seat_h=0.42)
proc("SOF-2-STR-180", "sofa", "furniture", "STR", "Two-seat sofa, rust linen, oak legs, 180 cm",
     "كنبة لشخصين، كتان صدئي، أرجل بلوط، 180 سم", "build",
     {"W": 1.8, "D": 0.92, "H": 0.78, "seats": 2, "seat_h": 0.44, "arm_w": 0.15, "arm_h": 0.60, "leg_h": 0.14, "slack": True, "seed": 21},
     {"fabric": UPH, "cushion": UPH, "legs": WOOD}, {"fabric": RST, "cushion": RST, "legs": OAK},
     WC + ["scandinavian", "bohemian"], LIV + ["home_office", "master_bedroom"], "mid", 5900, C(0.8),
     "Two-seat sofa, overall {dims}: track arms, loose welted seat and back cushions with a lived-in slouch, rust linen-look fabric, tapered solid-oak legs. Seat height 440 mm.",
     "كنبة لشخصين، الأبعاد الكلية {dims}: ذراعان مستقيمتان، وسائد مقعد وظهر منفصلة بحواف بارزة بمظهر مريح، بقماش بمظهر الكتان بلون صدئي، وأرجل مستدقة من البلوط الصلب. ارتفاع المقعد 440 مم.",
     seats=2, seat_h=0.44, mod="sofa_straight")

# ================================================================== CHAIRS, OTTOMANS
proc("ARM-SHL-CRV-092", "armchair", "furniture", "CRV", "Boucle tub armchair on an oak ring plinth",
     "كرسي حوضي بقماش بوكليه على قاعدة حلقية من البلوط", "armchair_shell", {},
     {"fabric": UPH, "cushion": UPH, "legs": WOOD}, {"fabric": BCL, "cushion": BCL, "legs": OAK},
     WC + ["modern"], LIV + ["master_bedroom", "majlis"], "mid", 3400, C(0.6),
     "Low tub armchair, overall {dims}: continuous rounded back-and-arm shell and loose seat cushion in ivory boucle, recessed solid-oak ring plinth. Seat height 420 mm.",
     "كرسي حوضي منخفض، الأبعاد الكلية {dims}: هيكل ظهر وذراعين منحنٍ متصل ووسادة مقعد منفصلة بقماش بوكليه عاجي، على قاعدة حلقية غائرة من البلوط الصلب. ارتفاع المقعد 420 مم.",
     seats=1, seat_h=0.42)
proc("ARM-SLG-STR-068", "armchair", "furniture", "STR", "Oak and saddle-leather sling lounge chair",
     "كرسي استرخاء من البلوط بمقعد جلد سرجي معلق", "chair_sling", {},
     {"wood": WOOD, "leather": [TAN, BLKL]}, {"wood": OAK, "leather": TAN},
     WC + ["scandinavian", "bohemian"], LIV + ["home_office"], "mid", 3900, C(0.6),
     "Sling lounge chair, overall {dims}: solid-oak side frames with flat arms and raked back legs, round oak stretchers, a 4 mm vegetable-tanned saddle-leather sling hung from the front rail to the top rail. Seat height about 360 mm at the lowest point.",
     "كرسي استرخاء بمقعد معلق، الأبعاد الكلية {dims}: إطاران جانبيان من البلوط الصلب بذراعين مسطحتين وأرجل خلفية مائلة، عوارض دائرية من البلوط، ومقعد معلق من جلد سرجي مدبوغ نباتيًا بسماكة 4 مم ممتد من العارضة الأمامية إلى العارضة العلوية. ارتفاع المقعد حوالي 360 مم عند أدنى نقطة.",
     seats=1, seat_h=0.36)
proc("ARM-DAN-STR-074", "armchair", "furniture", "STR", "Oak-frame lounge chair with box cushions, oat",
     "كرسي استرخاء بإطار بلوط ووسائد صندوقية، شوفاني", "chair_oak_box", {},
     {"wood": WOOD, "cushion": UPH}, {"wood": OAK, "cushion": OAT},
     WC + ["scandinavian"], LIV + ["home_office", "master_bedroom"], "mid", 3600, C(0.6),
     "Danish-style lounge chair, overall {dims}: solid-oak frame with flat arms and a raked back, webbed seat, welted box seat and back cushions in oat linen-look fabric. Seat height 420 mm.",
     "كرسي استرخاء بالطراز الدنماركي، الأبعاد الكلية {dims}: إطار من البلوط الصلب بذراعين مسطحتين وظهر مائل، قاعدة مقعد بأحزمة، ووسائد مقعد وظهر صندوقية بحواف بارزة بقماش بمظهر الكتان شوفاني. ارتفاع المقعد 420 مم.",
     seats=1, seat_h=0.42)
proc("POF-PLT-CRV-100", "pouf", "furniture", "CRV", "Large round boucle ottoman, 100 cm",
     "أوتومان دائري كبير بقماش بوكليه، 100 سم", "pouf_platform", {"R": 0.50, "H": 0.38},
     {"fabric": UPH, "legs": WOOD + [BLK]}, {"fabric": BCL, "legs": OAK},
     WC + ["modern", "modern_arabic"], LIV + ["majlis"], "mid", 2900, C(0.3, 0.3, 0.3, 0.3),
     "Round ottoman, overall {dims}: softly crowned top and generous rounded edge in ivory boucle, welt at the base, recessed oak plinth. Firm enough to use as a coffee table with a tray.",
     "أوتومان دائري، الأبعاد الكلية {dims}: سطح منتفخ قليلًا وحافة مستديرة واسعة بقماش بوكليه عاجي، بحافة بارزة عند القاعدة، على قاعدة غائرة من البلوط. صلب بما يكفي لاستخدامه طاولة قهوة مع صينية.")
proc("POF-BCL-CRV-045", "pouf", "furniture", "CRV", "Boucle drum pouf, 45 cm",
     "بوف أسطواني بقماش بوكليه، 45 سم", "pouf_platform", {"R": 0.225, "H": 0.42, "e": 0.05},
     {"fabric": UPH, "legs": WOOD + [BLK]}, {"fabric": BCL, "legs": OAK},
     WC + ["modern", "scandinavian"], LIV + ["master_bedroom", "children_bedroom"], "economy", 890, C(0.3),
     "Drum pouf, overall {dims}: ivory boucle over firm foam with a rounded top edge and base welt, recessed oak plinth.",
     "بوف أسطواني، الأبعاد الكلية {dims}: قماش بوكليه عاجي فوق إسفنج صلب بحافة علوية مستديرة وحافة بارزة عند القاعدة، على قاعدة غائرة من البلوط.")

# ================================================================== TABLES
proc("CTB-PLN-CRV-100", "coffee_table", "furniture", "CRV", "Round solid-oak coffee table on a drum base, 100 cm",
     "طاولة قهوة دائرية من البلوط الصلب على قاعدة أسطوانية، 100 سم", "coffee_round_plinth", {},
     {"top": WOOD + [TRV], "base": WOOD}, {"top": OAK, "base": OAK},
     WC + ["scandinavian", "modern"], LIV, "mid", 3200, C(0.45, 0.45, 0.45, 0.45),
     "Coffee table, overall {dims}: 45 mm solid-oak top with an eased edge on a recessed 560 mm drum base, natural oil finish. Also available with a honed travertine top.",
     "طاولة قهوة، الأبعاد الكلية {dims}: سطح من البلوط الصلب بسماكة 45 مم بحافة منحنية على قاعدة أسطوانية غائرة بقطر 560 مم، تشطيب بالزيت الطبيعي. تتوفر أيضًا بسطح ترافرتين مطفي.")
proc("CTB-NST-CRV-090", "coffee_table", "furniture", "CRV", "Nesting coffee tables, travertine and oak, set of two",
     "طاولتا قهوة متداخلتان، ترافرتين وبلوط، طقم من قطعتين", "coffee_nesting", {},
     {"stone": [TRV, MW], "wood": WOOD}, {"stone": TRV, "wood": OAK},
     WC + ["modern"], LIV, "premium", 4300, C(0.45, 0.45, 0.45, 0.45),
     "Pair of nesting coffee tables, shown together {dims}: a 900 mm honed travertine top on a solid-oak drum (380 mm high) and a 600 mm solid-oak table on three legs (320 mm high) that slides under it.",
     "طاولتا قهوة متداخلتان، الأبعاد معًا {dims}: سطح ترافرتين مطفي بقطر 900 مم على قاعدة أسطوانية من البلوط الصلب (ارتفاع 380 مم)، وطاولة من البلوط الصلب بقطر 600 مم على ثلاث أرجل (ارتفاع 320 مم) تنزلق تحتها.")
proc("CTB-PBL-CRV-120", "coffee_table", "furniture", "CRV", "Pebble-shaped solid-oak coffee table, 120 cm",
     "طاولة قهوة من البلوط الصلب على شكل حصاة، 120 سم", "coffee_pebble", {},
     {"top": WOOD, "base": WOOD}, {"top": OAK, "base": OAK},
     WC + ["scandinavian", "bohemian"], LIV, "mid", 3600, C(0.45, 0.45, 0.45, 0.45),
     "Coffee table, overall {dims}: organic pebble outline, 50 mm solid-oak top with a soft rounded edge on an inset plinth of the same outline, natural matt lacquer.",
     "طاولة قهوة، الأبعاد الكلية {dims}: شكل عضوي يشبه الحصاة، سطح من البلوط الصلب بسماكة 50 مم بحافة مستديرة ناعمة على قاعدة غائرة بنفس الشكل، تشطيب ورنيش مطفي طبيعي.")
proc("CTB-SLB-STR-130", "coffee_table", "furniture", "STR", "Travertine slab coffee table on block legs, 130 cm",
     "طاولة قهوة من لوح ترافرتين على قاعدتين مكعبتين، 130 سم", "coffee_slab", {},
     {"stone": [TRV, MW]}, {"stone": TRV},
     WC + ["modern", "modern_arabic"], LIV + ["majlis"], "premium", 5400, C(0.45, 0.45, 0.45, 0.45),
     "Coffee table, overall {dims}: 50 mm honed and filled travertine slab on two solid travertine block legs set in from the ends, sealed against stains. About 95 kg; delivered in three pieces.",
     "طاولة قهوة، الأبعاد الكلية {dims}: لوح ترافرتين مطفي ومعبأ بسماكة 50 مم على قاعدتين مكعبتين من الترافرتين الصلب بعيدًا عن الأطراف، معالج ضد البقع. الوزن حوالي 95 كغ؛ يُسلّم في ثلاث قطع.")
proc("STB-MUS-CRV-045", "side_table", "furniture", "CRV", "Turned oak mushroom side table, 45 cm",
     "طاولة جانبية مخروطة من البلوط على شكل فطر، 45 سم", "side_mushroom", {},
     {"wood": WOOD}, {"wood": OAK}, WC + ["scandinavian", "bohemian"], LIV + ["master_bedroom"], "economy", 1150, C(),
     "Side table, overall {dims}: turned from laminated solid oak, round top with a domed edge on a flared mushroom stem, natural oil.",
     "طاولة جانبية، الأبعاد الكلية {dims}: مخروطة من البلوط الصلب المصفح، سطح دائري بحافة مقببة على ساق متسعة على شكل فطر، تشطيب بالزيت الطبيعي.")
proc("STB-CSH-STR-045", "side_table", "furniture", "STR", "C-shaped bent oak side table",
     "طاولة جانبية من البلوط المنحني على شكل C", "side_c", {},
     {"wood": WOOD}, {"wood": OAK}, WC + ["scandinavian", "modern"], LIV + ["master_bedroom"], "economy", 890, C(),
     "Side table, overall {dims}: one band of oak-veneered bent plywood forming top, upright and base, so the base slides under a sofa or bed; 25 mm thick.",
     "طاولة جانبية، الأبعاد الكلية {dims}: شريط واحد من الأبلكاش المنحني بقشرة البلوط يشكل السطح والقائم والقاعدة، فتنزلق القاعدة تحت الكنبة أو السرير؛ السماكة 25 مم.")
proc("STB-RIB-CRV-042", "side_table", "furniture", "CRV", "Ribbed terracotta ceramic side table, 42 cm",
     "طاولة جانبية خزفية مضلعة بلون التيراكوتا، 42 سم", "side_ribbed", {},
     {"ceramic": [CTR, CER]}, {"ceramic": CTR}, WC + ["bohemian", "modern_arabic"], LIV + ["master_bedroom"], "economy", 1250, C(),
     "Side table, overall {dims}: thrown and glazed stoneware drum with deep vertical ribs and a flat top, terracotta matt glaze; for indoor use, felt pads underneath.",
     "طاولة جانبية، الأبعاد الكلية {dims}: أسطوانة من الحجر الخزفي المشكّل والمزجج بتضليع عمودي عميق وسطح مستوٍ، بطلاء تيراكوتا مطفي؛ للاستخدام الداخلي، مع لباد أسفلها.")

# ================================================================== STORAGE
proc("TVU-RND-CRV-220", "tv_unit", "furniture", "CRV", "Rounded oak media unit with reeded doors, 220 cm",
     "وحدة تلفزيون بلوط بأطراف مستديرة وأبواب مضلعة، 220 سم", "media_rounded", {},
     {"body": WOOD, "door": WOOD, "legs": WOOD + [BLK]}, {"body": OAK, "door": OAK, "legs": OAK},
     WC + ["modern", "scandinavian"], LIV, "premium", 6400, C(0.6),
     "Media unit, overall {dims}: pill-shaped oak-veneered carcass with rounded ends, three push-to-open doors faced in solid-oak half-round reeds, adjustable shelves, cable outlet at the back, recessed plinth. Takes a TV up to about 85 inches standing on top.",
     "وحدة تلفزيون، الأبعاد الكلية {dims}: هيكل بقشرة البلوط على شكل كبسولة بأطراف مستديرة، ثلاثة أبواب بنظام الضغط للفتح مكسوة بقضبان نصف دائرية من البلوط الصلب، رفوف قابلة للتعديل، فتحة أسلاك خلفية، وقاعدة غائرة. تتسع لتلفزيون حتى حوالي 85 بوصة فوقها.",
     vgrain=["door"])
proc("BKC-GRD-STR-160", "bookcase", "furniture", "STR", "Open solid-oak grid shelving, 160 x 180",
     "رفوف مفتوحة شبكية من البلوط الصلب، 160 × 180", "shelving_grid", {},
     {"wood": WOOD, "stone": [TRV, MW]}, {"wood": OAK, "stone": TRV},
     WC + ["scandinavian", "modern"], LIV + ["home_office"], "premium", 5200, C(0.6),
     "Open shelving, overall {dims}: solid-oak uprights and 28 mm shelves in a four-by-five grid on low feet, with a travertine slab on one shelf as shown; fix to the wall with the anti-tip strap supplied.",
     "رفوف مفتوحة، الأبعاد الكلية {dims}: قوائم من البلوط الصلب ورفوف بسماكة 28 مم في شبكة أربعة في خمسة على أقدام منخفضة، مع لوح ترافرتين على أحد الرفوف كما هو معروض؛ تُثبت بالحائط بحزام منع الانقلاب المرفق.",
     vgrain=["wood"])
proc("CNS-PIL-CRV-140", "console", "furniture", "CRV", "Solid-oak console with pill-shaped legs, 140 cm",
     "كونسول من البلوط الصلب بأرجل على شكل كبسولة، 140 سم", "console_pill", {},
     {"wood": WOOD}, {"wood": OAK}, WC + ["modern", "scandinavian"], LIV + ["entrance", "dining"], "mid", 3300, C(0.6),
     "Console table, overall {dims}: 40 mm solid-oak top with rounded ends on two thick pill-section slab legs, natural oil.",
     "طاولة كونسول، الأبعاد الكلية {dims}: سطح من البلوط الصلب بسماكة 40 مم بأطراف مستديرة على قائمتين سميكتين بمقطع على شكل كبسولة، تشطيب بالزيت الطبيعي.",
     vgrain=["wood"])
proc("SBD-SLT-STR-190", "sideboard", "furniture", "STR", "Oak sideboard with slatted doors and leather pulls, 190 cm",
     "بوفيه بلوط بأبواب مشرّحة ومقابض جلدية، 190 سم", "sideboard_slat", {},
     {"body": WOOD, "door": WOOD, "handle": [TAN, BLKL, BRS], "legs": WOOD}, {"body": OAK, "door": OAK, "handle": TAN, "legs": OAK},
     WC + ["scandinavian"], LIV + ["dining"], "premium", 5800, C(0.9),
     "Sideboard, overall {dims}: oak-veneered carcass with four doors faced in vertical solid-oak battens, saddle-leather tab pulls, adjustable shelves, on a solid-oak frame base with tapered round legs.",
     "بوفيه، الأبعاد الكلية {dims}: هيكل بقشرة البلوط بأربعة أبواب مكسوة بشرائح عمودية من البلوط الصلب، مقابض جلدية سرجية، رفوف قابلة للتعديل، على قاعدة إطار من البلوط الصلب بأرجل دائرية مستدقة.",
     vgrain=["door"])
proc("BEN-CSH-STR-160", "bench", "furniture", "STR", "Solid-oak bench with linen cushion, 160 cm",
     "مقعد طويل من البلوط الصلب بوسادة كتان، 160 سم", "bench_cushion", {},
     {"wood": WOOD, "cushion": UPH}, {"wood": OAK, "cushion": OAT},
     WC + ["scandinavian"], LIV + ["entrance", "dining", "master_bedroom"], "mid", 2600, C(0.5),
     "Bench, overall {dims}: solid-oak top on square legs with stretchers, welted 70 mm box cushion in oat linen-look fabric (removable cover). Seat height 460 mm.",
     "مقعد طويل، الأبعاد الكلية {dims}: سطح من البلوط الصلب على أرجل مربعة بعوارض، ووسادة صندوقية بسماكة 70 مم بحواف بارزة بقماش بمظهر الكتان شوفاني (غطاء قابل للفك). ارتفاع المقعد 460 مم.",
     seats=2, seat_h=0.46)
proc("CAB-ARC-CRV-090", "display_cabinet", "furniture", "CRV", "Arched oak display cabinet with glass door, 90 x 190",
     "خزانة عرض بلوط مقوسة بباب زجاجي، 90 × 190", "cabinet_arch", {},
     {"wood": WOOD, "glass": [GLS], "handle": [BRS, BLK]}, {"wood": OAK, "glass": GLS, "handle": BRS},
     WC + ["modern_arabic", "modern_classic"], LIV + ["dining", "majlis"], "premium", 6900, C(0.9),
     "Display cabinet, overall {dims}: round-headed solid-oak carcass, three oak shelves, one arched glazed door (5 mm toughened glass) with a slim oak frame and a brass knob, recessed plinth; wall fixing supplied.",
     "خزانة عرض، الأبعاد الكلية {dims}: هيكل من البلوط الصلب برأس مقوس، ثلاثة رفوف من البلوط، باب زجاجي مقوس واحد (زجاج مقسى 5 مم) بإطار بلوط رفيع ومقبض نحاسي، وقاعدة غائرة؛ مع أدوات التثبيت بالحائط.",
     vgrain=["wood"])
proc("STL-SPL-CRV-045", "stool", "furniture", "CRV", "Turned solid-oak spool stool, 45 cm",
     "مقعد صغير مخروط من البلوط الصلب على شكل بكرة، 45 سم", "stool_spool", {},
     {"wood": WOOD}, {"wood": OAK}, WC + ["scandinavian", "bohemian"], LIV + ["master_bedroom", "entrance"], "economy", 750, C(0.3),
     "Stool or side table, overall {dims}: turned from laminated solid oak, wide top and foot joined by a waisted column, natural oil.",
     "مقعد صغير أو طاولة جانبية، الأبعاد الكلية {dims}: مخروط من البلوط الصلب المصفح، سطح وقاعدة عريضان يربطهما عمود مخصّر، تشطيب بالزيت الطبيعي.",
     seats=1, seat_h=0.45)

# ================================================================== LIGHTING
proc("FLP-PLT-CRV-160", "floor_lamp", "lighting", "CRV", "Floor lamp with pleated linen shade, oak base",
     "أباجورة أرضية بغطاء كتان مكسّر وقاعدة بلوط", "floor_lamp_pleated", {},
     {"wood": WOOD, "metal": [BRS, BLK], "shade": [OAT, LIN, WHT, TER], "bulb": [BLB]}, {"wood": OAK, "metal": BRS, "shade": OAT, "bulb": BLB},
     WC + ["modern_classic"], LIV + ["master_bedroom"], "mid", 1450, C(),
     "Floor lamp, overall {dims}: solid-oak round base, brushed-brass stem, pleated oat linen empire shade (460 mm at the bottom), E27 LED 9 W 2700 K, inline foot switch.",
     "أباجورة أرضية، الأبعاد الكلية {dims}: قاعدة دائرية من البلوط الصلب، ساق نحاسية مصقولة، غطاء إمباير من الكتان المكسّر شوفاني (460 مم من الأسفل)، لمبة LED E27 بقوة 9 واط و2700 كلفن، ومفتاح قدم على السلك.")
proc("TLP-RIB-CRV-058", "table_lamp", "lighting", "CRV", "Ribbed ceramic table lamp with linen drum shade",
     "أباجورة طاولة خزفية مضلعة بغطاء كتان أسطواني", "table_lamp_ceramic", {},
     {"ceramic": [CTR, CER], "metal": [BRS, BLK], "shade": [OAT, LIN, WHT], "bulb": [BLB]}, {"ceramic": CER, "metal": BRS, "shade": LIN, "bulb": BLB},
     WC + ["modern_classic", "bohemian"], LIV + ["master_bedroom"], "mid", 980, C(),
     "Table lamp, overall {dims}: ribbed glazed-stoneware gourd base, brass neck, natural linen drum shade (380 mm), E27 LED 7 W 2700 K, cord switch.",
     "أباجورة طاولة، الأبعاد الكلية {dims}: قاعدة على شكل قرعة من الحجر الخزفي المزجج المضلع، رقبة نحاسية، غطاء أسطواني من الكتان الطبيعي (380 مم)، لمبة LED E27 بقوة 7 واط و2700 كلفن، ومفتاح على السلك.")
proc("PND-DRM-CRV-060", "pendant", "lighting", "CRV", "Large linen drum pendant, 60 cm",
     "إضاءة معلقة أسطوانية كبيرة من الكتان، 60 سم", "pendant_drum", {},
     {"shade": [OAT, LIN, WHT, CML], "glass": [OPL], "metal": [BRS, BLK]}, {"shade": LIN, "glass": OPL, "metal": BRS},
     WC + ["modern_classic", "scandinavian"], LIV + ["dining", "master_bedroom"], "mid", 1350, C(),
     "Pendant, overall {dims} as hung: natural linen drum shade 600 x 300 mm with an opal acrylic bottom diffuser, brass spider and ceiling canopy, fabric cord (drop adjustable); three E27 LED 7 W 2700 K.",
     "إضاءة معلقة، الأبعاد الكلية {dims} كما هي معلقة: غطاء أسطواني من الكتان الطبيعي 600 × 300 مم بناشر سفلي من الأكريليك الأوبال، حامل وقاعدة سقف نحاسية، سلك قماشي (ارتفاع التعليق قابل للتعديل)؛ ثلاث لمبات LED E27 بقوة 7 واط و2700 كلفن.")
proc("PND-BWL-CRV-045", "pendant", "lighting", "CRV", "Alabaster-look bowl pendant on brass rods, 45 cm",
     "إضاءة معلقة على شكل وعاء بمظهر المرمر على قضبان نحاسية، 45 سم", "pendant_bowl", {},
     {"glass": [OPL], "metal": [BRS, BLK], "bulb": [BLB]}, {"glass": OPL, "metal": BRS, "bulb": BLB},
     WC + ["modern_classic", "modern_arabic"], LIV + ["dining", "entrance", "majlis"], "mid", 1750, C(),
     "Pendant, overall {dims} as hung: 450 mm opal glass bowl with an alabaster-look finish on three brushed-brass rods from a round brass canopy, E27 LED 9 W 2700 K inside. Not real alabaster.",
     "إضاءة معلقة، الأبعاد الكلية {dims} كما هي معلقة: وعاء زجاج أوبال بقطر 450 مم بمظهر المرمر على ثلاثة قضبان نحاسية مصقولة من قاعدة سقف نحاسية دائرية، بداخله لمبة LED E27 بقوة 9 واط و2700 كلفن. ليس مرمرًا حقيقيًا.")
proc("WSC-PLS-CRV-030", "wall_sconce", "lighting", "CRV", "Half-moon plaster wall sconce, 30 cm",
     "إضاءة جدارية جبسية على شكل نصف قمر، 30 سم", "sconce_plaster", {},
     {"panel": [PLS], "metal": [BRS, BLK], "bulb": [BLB]}, {"panel": PLS, "metal": BRS, "bulb": BLB},
     WC + ["modern_arabic", "modern"], LIV + ["entrance", "master_bedroom", "majlis"], "economy", 690, C(),
     "Wall sconce, overall {dims}: half-moon shell in cast plaster with a limewash finish (paintable to match the wall), brass back plate, LED strip 6 W 2700 K giving up-and-down light; hard-wired.",
     "إضاءة جدارية، الأبعاد الكلية {dims}: غلاف على شكل نصف قمر من الجبس المصبوب بتشطيب جيري (قابل للدهان بلون الجدار)، لوح خلفي نحاسي، شريط LED بقوة 6 واط و2700 كلفن بإضاءة للأعلى وللأسفل؛ توصيل كهربائي ثابت.")
proc("FLP-PPR-CRV-150", "floor_lamp", "lighting", "CRV", "Rice-paper lantern floor lamp on an oak tripod",
     "أباجورة أرضية بفانوس ورق أرز على حامل ثلاثي من البلوط", "lantern_paper", {"H": 1.50, "Dg": 0.50, "tripod": True},
     {"shade": [PAP], "wood": WOOD, "metal": [BRS, BLK], "bulb": [BLB]}, {"shade": PAP, "wood": OAK, "metal": BLK, "bulb": BLB},
     WC + ["scandinavian", "bohemian"], LIV + ["master_bedroom"], "mid", 1150, C(),
     "Floor lamp, overall {dims}: 500 mm mulberry-paper globe on a spiral wire frame, solid-oak tripod, black rod, E27 LED 9 W 2700 K, inline switch.",
     "أباجورة أرضية، الأبعاد الكلية {dims}: كرة من ورق التوت بقطر 500 مم على إطار سلكي حلزوني، حامل ثلاثي من البلوط الصلب، قضيب أسود، لمبة LED E27 بقوة 9 واط و2700 كلفن، ومفتاح على السلك.")
proc("TLP-PPR-CRV-045", "table_lamp", "lighting", "CRV", "Rice-paper globe table lamp on an oak base",
     "أباجورة طاولة بكرة ورق أرز على قاعدة بلوط", "lantern_paper", {"H": 0.45, "Dg": 0.32, "tripod": False},
     {"shade": [PAP], "wood": WOOD, "metal": [BRS, BLK], "bulb": [BLB]}, {"shade": PAP, "wood": OAK, "metal": BLK, "bulb": BLB},
     WC + ["scandinavian", "bohemian"], LIV + ["master_bedroom", "children_bedroom"], "economy", 520, C(),
     "Table lamp, overall {dims}: 320 mm mulberry-paper globe on a wire frame, turned solid-oak base, E27 LED 6 W 2700 K, cord switch.",
     "أباجورة طاولة، الأبعاد الكلية {dims}: كرة من ورق التوت بقطر 320 مم على إطار سلكي، قاعدة مخروطة من البلوط الصلب، لمبة LED E27 بقوة 6 واط و2700 كلفن، ومفتاح على السلك.")

# ================================================================== TEXTILES
proc("RUG-WRM-STR-300", "rug", "textiles", "STR", "Hand-knotted ivory wool rug with sand border, 200 x 300",
     "سجادة صوف عاجية معقودة يدويًا بإطار رملي، 200 × 300", "rug_plain", {"W": 2.0, "L": 3.0, "t": 0.014},
     {"fabric": [WRM]}, {"fabric": WRM}, WC + ["modern", "modern_classic"], LIV + ["master_bedroom", "majlis"], "premium", 5200, C(),
     "Rug {dims}: hand-knotted wool, low even pile, ivory field with a sand band and a fine clay line inside the border (original design), natural colour variation (abrash) of hand-spun wool.",
     "سجادة {dims}: صوف معقود يدويًا بوبر منخفض متساوٍ، أرضية عاجية مع شريط رملي وخط رفيع بلون الطين داخل الإطار (تصميم أصلي)، مع تفاوت طبيعي في اللون للصوف المغزول يدويًا.",
     mod="bedroom")
proc("RUG-ORG-CRV-260", "rug", "textiles", "CRV", "Organic-shaped ivory loop-pile rug, 200 x 260",
     "سجادة بشكل عضوي بوبر حلقي عاجي، 200 × 260", "rug_organic", {},
     {"fabric": [BCL, OAT, CML]}, {"fabric": BCL}, WC + ["modern", "scandinavian"], LIV + ["master_bedroom", "children_bedroom"], "mid", 3900, C(),
     "Rug {dims}: hand-tufted wool loop pile in ivory with a softly irregular organic outline, latex and cotton backing; non-slip underlay recommended.",
     "سجادة {dims}: صوف بوبر حلقي معقود يدويًا (تافتد) بلون عاجي بشكل عضوي غير منتظم قليلًا، ببطانة من اللاتكس والقطن؛ يُنصح بقاعدة مانعة للانزلاق.")
proc("CUS-WRM-STR-050", "throw_cushion", "textiles", "STR", "Sofa cushion set of three, rust, oat and camel",
     "طقم وسائد كنبة من ثلاث قطع، صدئي وشوفاني وبلون الجمل", "cushion_trio", {},
     {"cushion": UPH, "fabric": UPH}, {"cushion": RST, "fabric": CML}, WC + ["bohemian", "scandinavian"], LIV + ["master_bedroom"], "economy", 420, C(),
     "Three feather-filled cushions as styled, group {dims}: two 500 x 500 mm (rust and oat linen-look covers in the material choice) and one 300 x 500 mm lumbar in camel; zipped, removable covers.",
     "ثلاث وسائد محشوة بالريش كما هي منسقة، المجموعة {dims}: وسادتان 500 × 500 مم (أغطية بمظهر الكتان صدئي وشوفاني حسب اختيار الخامة) ووسادة أسفل الظهر 300 × 500 مم بلون الجمل؛ أغطية بسحاب قابلة للفك.")
proc("THR-CML-STR-050", "throw", "textiles", "STR", "Folded wool-blend throw with fringe, camel, 130 x 170",
     "بطانية مطوية من خليط الصوف بأطراف مهدبة، بلون الجمل، 130 × 170", "throw_folded", {"W": 0.50, "D": 0.34, "n": 4},
     {"fabric": UPH, "rope": [COT, JUT]}, {"fabric": CML, "rope": JUT}, WC + ["bohemian", "scandinavian"], LIV + ["master_bedroom"], "economy", 320, C(),
     "Throw 1300 x 1700 mm (shown folded, {dims}): camel wool-and-cotton blend with knotted fringe on the short ends; dry clean or gentle wash.",
     "بطانية 1300 × 1700 مم (معروضة مطوية، {dims}): خليط صوف وقطن بلون الجمل بأطراف معقودة على الجانبين القصيرين؛ تنظيف جاف أو غسيل لطيف.",
     mod="boho")
proc("CUR-CML-STR-140", "curtain", "textiles", "STR", "Camel linen ripple-fold curtain, 140 x 280",
     "ستارة كتان بلون الجمل بطيات متموجة، 140 × 280", "curtain", {"W": 1.4, "H": 2.8, "seed": 13},
     {"fabric": [CML, OAT, LIN, WHT, RST]}, {"fabric": CML}, WC + ["modern", "bohemian"], LIV + ["master_bedroom", "majlis"], "mid", 690, C(),
     "Curtain panel finished {dims}: camel linen-blend with a light-filtering lining, ripple-fold tape on a ceiling track; price per panel, made to measure.",
     "لوح ستارة بالمقاس النهائي {dims}: خليط كتان بلون الجمل ببطانة تخفف الضوء، شريط طيات متموجة على مجرى سقفي؛ السعر للوح، تفصيل حسب المقاس.",
     mod="drape")

# ================================================================== DECOR
proc("VAS-RIB-CRV-042", "vase", "decor", "CRV", "Ribbed stoneware vases, set of three",
     "مزهريات من الحجر الخزفي المضلع، طقم من ثلاث قطع", "vases_ribbed", {},
     {"ceramic": [CER, CTR]}, {"ceramic": CER}, WC + ["scandinavian", "modern_arabic"], LIV + ["dining", "entrance", "master_bedroom"], "economy", 480, C(),
     "Three glazed stoneware vases with vertical ribs, grouped {dims}: tall bottle 420 mm, medium 290 mm and low 150 mm, white satin glaze (terracotta glaze option); watertight.",
     "ثلاث مزهريات من الحجر الخزفي المزجج بتضليع عمودي، المجموعة {dims}: زجاجة طويلة 420 مم، ومتوسطة 290 مم، ومنخفضة 150 مم، بطلاء أبيض نصف لامع (يتوفر بطلاء تيراكوتا)؛ مانعة لتسرب الماء.")
proc("SCU-PBL-CRV-040", "sculpture", "decor", "CRV", "Stacked travertine pebble sculpture on oak block",
     "منحوتة حصى ترافرتين متراصة على قاعدة بلوط", "sculpture_pebbles", {},
     {"stone": [TRV, MW], "wood": WOOD}, {"stone": TRV, "wood": OAK}, WC + ["modern", "scandinavian"], LIV + ["entrance", "home_office"], "economy", 390, C(),
     "Table sculpture, overall {dims}: four honed travertine pebbles stacked and pinned on a solid-oak block.",
     "منحوتة طاولة، الأبعاد الكلية {dims}: أربع حصى من الترافرتين المطفي متراصة ومثبتة بمسامير على قاعدة من البلوط الصلب.")
proc("ART-ARC-STR-090", "wall_art", "decor", "STR", "Abstract arches painting, oak floater frame, 90 x 120",
     "لوحة أقواس تجريدية بإطار بلوط عائم، 90 × 120", "canvas_framed", {"W": 0.9, "H": 1.2},
     {"panel": [ARC], "wood": WOOD + [BLK]}, {"panel": ARC, "wood": OAK},
     WC + ["modern_arabic", "bohemian"], LIV + ["master_bedroom", "dining", "entrance"], "mid", 1250, C(),
     "Wall art, overall {dims}: original painting of overlapping arches in terracotta, sand and umber with an ochre sun (giclee print on stretched canvas), solid-oak floater frame.",
     "لوحة جدارية، الأبعاد الكلية {dims}: لوحة أصلية لأقواس متداخلة بألوان التيراكوتا والرملي والبني الترابي مع شمس مغرة (طباعة جيكليه على قماش مشدود)، بإطار عائم من البلوط الصلب.",
     mod="bedroom")
proc("MIR-ORG-CRV-090", "mirror", "decor", "CRV", "Organic-shaped wall mirror, oak frame, 90 x 110",
     "مرآة جدارية بشكل عضوي بإطار بلوط، 90 × 110", "mirror_organic", {},
     {"wood": WOOD, "glass": [MIR]}, {"wood": OAK, "glass": MIR}, WC + ["modern", "scandinavian"], LIV + ["entrance", "master_bedroom"], "mid", 1650, C(0.6),
     "Wall mirror, overall {dims}: organic pebble outline, 5 mm silver mirror in a 40 mm solid-oak frame, hung on a concealed French cleat.",
     "مرآة جدارية، الأبعاد الكلية {dims}: شكل عضوي يشبه الحصاة، مرآة فضية 5 مم في إطار من البلوط الصلب بعرض 40 مم، تُعلّق على حامل فرنسي مخفي.")
proc("CDL-TRY-STR-040", "candleholder", "decor", "STR", "Oak tray with three pillar candles",
     "صينية بلوط بثلاث شموع عمودية", "candles_tray", {},
     {"wood": WOOD, "candle": [CER]}, {"wood": OAK, "candle": CER}, WC + ["scandinavian", "modern"], LIV + ["dining", "entrance"], "economy", 260, C(),
     "Tray with candles, overall {dims}: solid-oak tray with a raised rim and three unscented ivory pillar candles (100, 150 and 200 mm). LED flameless candles of the same size are a safer alternative.",
     "صينية بشموع، الأبعاد الكلية {dims}: صينية من البلوط الصلب بحافة مرتفعة وثلاث شموع عمودية عاجية بدون رائحة (100 و150 و200 مم). الشموع الكهربائية LED بنفس المقاس بديل أكثر أمانًا.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "10-living-warm-contemporary",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (Home Centre, Pan Home, IKEA KSA, Western Furniture, West Elm and Crate & Barrel KSA franchises, Riyadh and Jeddah upholstery and joinery workshops), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(HERE, "batch_10_living_warm.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
