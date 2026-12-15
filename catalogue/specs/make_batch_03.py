"""Writes batch_03_bedroom_warm.json (master bedroom, warm contemporary, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_03.py"""
import json, os

WAL, OAK, LIN, TER, LEA = "MAT-WOD-WAL-066", "MAT-WOD-OAK-068", "MAT-FAB-LIN-066", "MAT-FAB-TER-085", "MAT-LEA-TAN-029"
BRS, BLK, TRV, CER, PLS = "MAT-MET-BRS-007", "MAT-MET-BLK-046", "MAT-STN-TRV-009", "MAT-CER-WHT-001", "MAT-PLS-LIM-001"
GLS, OPL, BLB = "MAT-GLS-CLR-001", "MAT-GLS-OPL-001", "MAT-LGT-BLB-001"
OAT, WHT, MIR = "MAT-FAB-OAT-066", "MAT-FAB-WHT-066", "MAT-GLS-MIR-001"
WRG, JUT, CNV = "MAT-TEX-WRG-001", "MAT-TEX-JUT-001", "MAT-ART-CNV-001"
WC = ["warm_contemporary"]
BED = ["master_bedroom"]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, vgrain=None):
    src = {"kind": "procedural", "builder": f"bedroom.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})


def ph(code, typ, section, fam, en, ar, pid, seg, slots, styles, rooms, tier, price, clr, spec_en, spec_ar, res="2k", rot=0, seats=None):
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": {"kind": "polyhaven", "id": pid, "res": res, "rot_z": rot, "segment": seg},
                  "slots": slots, "default_materials": {k: "original" for k in slots}, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})


single = lambda s: {"method": "single", "slot": s}
NB = " Mattress and bedding are shown for presentation and are not included in the price."
NB_AR = " المرتبة والمفارش معروضة للعرض فقط وغير مشمولة في السعر."

# ------------------------------------------------------------------ furniture (procedural)
proc("BED-KNG-STR-192", "bed", "furniture", "STR", "Upholstered king bed, panel headboard, 180 x 200",
     "سرير كينج منجد بلوح رأس مستقيم، 180 × 200", "bed_panel", {},
     {"fabric": [OAT, LIN, TER], "bedding": [WHT], "cushion": [TER, OAT, LEA], "legs": [OAK, WAL]},
     {"fabric": OAT, "bedding": WHT, "cushion": TER, "legs": OAK}, WC + ["modern"], BED, "premium", 6500, C(0.8, 0, 0.6, 0.6),
     "King bed frame for a 1800 x 2000 mm mattress, frame overall 1930 x 2190 x 1100 mm (2200 x 2330 mm with the bedding shown): fully upholstered side and foot rails 300 mm high with welted seams, 100 mm deep panel headboard 1100 mm high, recessed solid-oak plinth 60 mm, slatted base." + NB,
     "هيكل سرير كينج لمرتبة 1800 × 2000 مم، المقاس الكلي 1930 × 2190 × 1100 مم (2200 × 2330 مم مع المفارش المعروضة): جوانب ومقدمة منجدة بالكامل بارتفاع 300 مم بحواف بارزة، لوح رأس منجد بسماكة 100 مم وارتفاع 1100 مم، قاعدة غائرة من خشب البلوط الصلب 60 مم، وقاعدة شرائح." + NB_AR)
proc("BED-QEN-CRV-170", "bed", "furniture", "CRV", "Queen bed, curved channel-tufted headboard, walnut frame, 160 x 200",
     "سرير كوين بلوح رأس منحني بخياطة طولية وإطار من الجوز، 160 × 200", "bed_channel", {},
     {"fabric": [OAT, LIN, TER], "bedding": [WHT], "cushion": [TER, OAT, LEA], "wood": [WAL, OAK]},
     {"fabric": OAT, "bedding": WHT, "cushion": TER, "wood": WAL}, WC, BED, "premium", 5800, C(0.8, 0, 0.6, 0.6),
     "Queen bed frame for a 1600 x 2000 mm mattress, frame overall 1710 x 2180 x 1210 mm (1960 x 2310 mm with the bedding shown): curved-corner headboard with vertical channel tufting, solid-walnut side and foot rails on tapered square legs, slatted base, centre support leg." + NB,
     "هيكل سرير كوين لمرتبة 1600 × 2000 مم، المقاس الكلي 1710 × 2180 × 1210 مم (1960 × 2310 مم مع المفارش المعروضة): لوح رأس بزوايا منحنية وخياطة طولية منجدة، جوانب ومقدمة من خشب الجوز الصلب على أرجل مربعة مستدقة، قاعدة شرائح، ورجل دعم وسطية." + NB_AR)
proc("NST-2DR-STR-050", "nightstand", "furniture", "STR", "Two-drawer oak nightstand, 50 cm",
     "كومودينو من البلوط بدرجين 50 سم", "nightstand_2dr", {},
     {"body": [OAK, WAL], "drawer": [OAK, WAL], "handle": [BRS, BLK], "legs": [OAK, WAL]},
     {"body": OAK, "drawer": OAK, "handle": BRS, "legs": OAK}, WC + ["scandinavian", "modern"], BED + ["children_bedroom"], "mid", 1400, C(0.5),
     "Nightstand 500 x 400 x 560 mm: solid oak and oak veneer, two soft-close drawers, aged-brass knobs, tapered square legs 160 mm.",
     "كومودينو 500 × 400 × 560 مم: خشب بلوط صلب وقشرة بلوط، درجان بإغلاق هادئ، مقابض من النحاس المعتق، وأرجل مربعة مستدقة بارتفاع 160 مم.", vgrain=["legs"])
proc("NST-RND-CRV-045", "nightstand", "furniture", "CRV", "Rounded walnut nightstand with niche, travertine top, 45 cm",
     "كومودينو من الجوز بزوايا دائرية وفتحة مفتوحة وسطح ترافرتين 45 سم", "nightstand_round", {},
     {"body": [WAL, OAK], "drawer": [WAL, OAK], "top": [TRV, WAL]},
     {"body": WAL, "drawer": WAL, "top": TRV}, WC, BED, "mid", 1600, C(0.5),
     "Nightstand 450 x 400 x 500 mm: walnut veneer case with 70 mm radius corners, push-open drawer over an open niche, recessed plinth, 30 mm honed travertine top.",
     "كومودينو 450 × 400 × 500 مم: جسم بقشرة الجوز بزوايا دائرية نصف قطرها 70 مم، درج يفتح بالضغط فوق فتحة مفتوحة، قاعدة غائرة، وسطح ترافرتين مطفي بسماكة 30 مم.")
proc("DRS-6DR-STR-160", "dresser", "furniture", "STR", "Six-drawer fluted oak dresser, 160 cm",
     "تسريحة أدراج من البلوط بستة أدراج مضلعة 160 سم", "dresser_fluted", {},
     {"body": [OAK, WAL], "drawer": [OAK, WAL], "handle": [BRS, BLK], "legs": [OAK, WAL]},
     {"body": OAK, "drawer": OAK, "handle": BRS, "legs": OAK}, WC, BED, "premium", 4800, C(0.9),
     "Dresser 1600 x 480 x 800 mm: oak veneer case, six soft-close drawers with vertically fluted solid-oak fronts, aged-brass knobs, tapered legs 140 mm.",
     "خزانة أدراج 1600 × 480 × 800 مم: جسم بقشرة البلوط، ستة أدراج بإغلاق هادئ بواجهات من البلوط الصلب مضلعة طوليًا، مقابض من النحاس المعتق، وأرجل مستدقة بارتفاع 140 مم.", vgrain=["legs"])
proc("WRD-3DR-STR-150", "wardrobe", "furniture", "STR", "Three-door oak wardrobe, 150 x 240 cm",
     "دولاب ملابس من البلوط بثلاثة أبواب 150 × 240 سم", "wardrobe_hinged", {},
     {"body": [OAK, WAL], "door": [OAK, WAL], "handle": [BRS, BLK]},
     {"body": OAK, "door": OAK, "handle": BRS}, WC + ["modern"], BED, "premium", 6900, C(0.9),
     "Hinged wardrobe 1500 x 600 x 2400 mm: oak veneer carcass and three full-height doors on soft-close hinges, 600 mm aged-brass bar pulls, hanging rail and shelves inside, recessed plinth 80 mm.",
     "دولاب ملابس بأبواب مفصلية 1500 × 600 × 2400 مم: هيكل وثلاثة أبواب بطول كامل بقشرة البلوط على مفصلات بإغلاق هادئ، مقابض طويلة من النحاس المعتق 600 مم، قضيب تعليق ورفوف داخلية، وقاعدة غائرة 80 مم.", vgrain=["door"])
proc("WRD-SLD-STR-240", "wardrobe", "furniture", "STR", "Sliding-door wardrobe, fluted oak doors, 240 x 240 cm",
     "دولاب ملابس بأبواب منزلقة من البلوط المضلع 240 × 240 سم", "wardrobe_sliding", {},
     {"body": [OAK, WAL], "door": [OAK, WAL], "handle": [BLK, BRS], "metal": [BLK, BRS]},
     {"body": OAK, "door": OAK, "handle": BLK, "metal": BLK}, WC + ["modern"], BED, "luxury", 9800, C(0.7),
     "Sliding wardrobe 2400 x 650 x 2400 mm: oak veneer carcass, two sliding doors with vertically fluted oak faces on a black top track, recessed black finger pulls, interior rails and shelving, recessed plinth.",
     "دولاب ملابس بأبواب منزلقة 2400 × 650 × 2400 مم: هيكل بقشرة البلوط، بابان منزلقان بواجهات بلوط مضلعة طوليًا على مسار علوي أسود، مقابض غائرة سوداء، قضبان تعليق ورفوف داخلية، وقاعدة غائرة.", vgrain=["door"])
proc("BEN-UPH-STR-140", "bench", "furniture", "STR", "Upholstered bed-end bench, oak frame, 140 cm",
     "مقعد طرف السرير منجد بإطار من البلوط 140 سم", "bench_upholstered", {},
     {"fabric": [OAT, LIN, TER, LEA], "frame": [OAK, WAL]},
     {"fabric": OAT, "frame": OAK}, WC + ["scandinavian"], BED + ["entrance"], "mid", 1900, C(0.5),
     "Bench 1400 x 420 x 460 mm, seat height 460 mm: solid-oak frame with tapered legs, rails and a low stretcher; welted foam seat cushion with removable cover.",
     "مقعد 1400 × 420 × 460 مم بارتفاع جلوس 460 مم: إطار من البلوط الصلب بأرجل مستدقة وروابط جانبية ورابط سفلي، ووسادة جلوس إسفنجية بحواف بارزة وغطاء قابل للفك.", seats=2)
proc("VNT-2DR-STR-110", "dressing_table", "furniture", "STR", "Oak dressing table with two drawers, 110 cm",
     "طاولة زينة من البلوط بدرجين 110 سم", "dressing_table", {},
     {"body": [OAK, WAL], "drawer": [OAK, WAL], "handle": [BRS, BLK], "legs": [OAK, WAL]},
     {"body": OAK, "drawer": OAK, "handle": BRS, "legs": OAK}, WC + ["scandinavian"], BED, "mid", 2600, C(0.8),
     "Dressing table / desk 1100 x 450 x 760 mm: solid-oak top 25 mm, apron with two drawers, aged-brass knobs, tapered square legs. Pair with MIR-RND-CRV-080 above.",
     "طاولة زينة / مكتب 1100 × 450 × 760 مم: سطح من البلوط الصلب 25 مم، حزام بدرجين، مقابض من النحاس المعتق، وأرجل مربعة مستدقة. تُنسق مع المرآة MIR-RND-CRV-080 فوقها.", vgrain=["legs"])
proc("POF-CUB-STR-045", "pouf", "furniture", "STR", "Upholstered cube pouf, 45 cm", "بوف مكعب منجد 45 سم", "pouf_cube", {},
     {"fabric": [OAT, LIN, TER, LEA]}, {"fabric": OAT}, WC + ["modern", "scandinavian"], BED + ["living"], "economy", 750, C(0.3),
     "Cube pouf 450 x 450 x 420 mm: high-density foam on a timber base, welted upholstery with removable cover.",
     "بوف مكعب 450 × 450 × 420 مم: إسفنج عالي الكثافة على قاعدة خشبية، تنجيد بحواف بارزة وغطاء قابل للفك.")
proc("SHF-FLT-STR-090", "wall_shelf", "furniture", "STR", "Floating oak wall shelf, 90 cm", "رف جداري عائم من البلوط 90 سم", "shelf_floating", {},
     {"wood": [OAK, WAL]}, {"wood": OAK}, WC + ["scandinavian", "modern"], BED + ["living", "home_office", "children_bedroom"], "economy", 290, C(),
     "Floating shelf 900 x 220 x 40 mm, solid oak, concealed steel bracket rated 20 kg (fixing to masonry).",
     "رف عائم 900 × 220 × 40 مم من البلوط الصلب، مع دعامة فولاذية مخفية لحمل 20 كجم (تثبيت على جدار بناء).")

# ------------------------------------------------------------------ lighting (procedural)
proc("TLP-SPH-CRV-038", "table_lamp", "lighting", "CRV", "Bedside lamp, travertine sphere base, linen shade",
     "أباجورة بقاعدة كروية من الترافرتين وغطاء كتان", "table_lamp_sphere", {},
     {"base": [TRV, CER], "metal": [BRS, BLK], "shade": [WHT, OAT], "bulb": [BLB]},
     {"base": TRV, "metal": BRS, "shade": WHT, "bulb": BLB}, WC, BED + ["living"], "mid", 850, C(),
     "Table lamp, height 560 mm: honed travertine sphere base 200 mm, aged-brass stem and fittings, tapered off-white linen drum shade 380 mm, E27 LED 8 W 2700 K, inline switch.",
     "أباجورة بارتفاع 560 مم: قاعدة كروية من الترافرتين المطفي بقطر 200 مم، ساق وتجهيزات من النحاس المعتق، غطاء كتان أبيض مائل للعاجي مستدق بقطر 380 مم، مصباح LED E27 بقدرة 8 واط 2700 كلفن، ومفتاح على السلك.")
proc("WSC-RDG-STR-011", "wall_sconce", "lighting", "STR", "Brass wall reading lamp, swing arm",
     "مصباح قراءة جداري نحاسي بذراع", "wall_reading_lamp", {},
     {"metal": [BRS, BLK], "glass": [OPL]}, {"metal": BRS, "glass": OPL}, WC + ["modern"], BED, "mid", 650, C(),
     "Bedside wall reading lamp: 110 mm round wall plate, 380 mm arm, aged-brass dome shade with opal diffuser, LED 6 W 2700 K, hard-wired with switch.",
     "مصباح قراءة جداري بجانب السرير: قاعدة جدارية دائرية 110 مم، ذراع 380 مم، غطاء قبة من النحاس المعتق مع ناشر ضوء أبيض حليبي، LED بقدرة 6 واط 2700 كلفن، توصيل مباشر مع مفتاح.")
proc("FLP-TRP-STR-050", "floor_lamp", "lighting", "STR", "Tripod floor lamp, oak legs, linen shade",
     "أباجورة أرضية بثلاث أرجل من البلوط وغطاء كتان", "floor_lamp_tripod", {},
     {"legs": [OAK, WAL], "metal": [BRS, BLK], "shade": [WHT, OAT], "bulb": [BLB]},
     {"legs": OAK, "metal": BRS, "shade": WHT, "bulb": BLB}, WC + ["scandinavian"], BED + ["living"], "mid", 1200, C(),
     "Floor lamp, height 1620 mm: three solid-oak legs on a 500 mm spread, aged-brass hub and stem, off-white linen drum shade 500 mm, E27 LED 10 W 2700 K, foot switch.",
     "أباجورة أرضية بارتفاع 1620 مم: ثلاث أرجل من البلوط الصلب بانفراج 500 مم، وصلة وساق من النحاس المعتق، غطاء كتان أبيض مائل للعاجي بقطر 500 مم، مصباح LED E27 بقدرة 10 واط 2700 كلفن، ومفتاح قدم.")
proc("CLG-FLS-CRV-045", "ceiling_light", "lighting", "CRV", "Flush ceiling light, opal dome, brass ring, 45 cm",
     "إضاءة سقف ملاصقة بقبة زجاج حليبي وحلقة نحاسية 45 سم", "ceiling_flush", {},
     {"metal": [BRS, BLK], "glass": [OPL]}, {"metal": BRS, "glass": OPL}, WC + ["modern"], BED + ["living", "children_bedroom", "entrance"], "mid", 900, C(),
     "Flush ceiling light, diameter 450 mm, projection 160 mm: aged-brass canopy and ring, hand-blown opal glass dome, 3 x E27 LED 8 W 2700 K, dimmable.",
     "إضاءة سقف ملاصقة بقطر 450 مم وبروز 160 مم: قاعدة وحلقة من النحاس المعتق، قبة زجاج حليبي منفوخ يدويًا، 3 مصابيح LED E27 بقدرة 8 واط 2700 كلفن، قابلة للتعتيم.")

# ------------------------------------------------------------------ textiles (procedural)
proc("RUG-WOL-STR-200", "rug", "textiles", "STR", "Loop-pile wool rug, oatmeal with taupe border, 200 x 300",
     "سجادة صوف بعقد حلقية بلون الشوفان وإطار رمادي بني 200 × 300", "rug_plain", {},
     {"fabric": [WRG]}, {"fabric": WRG}, WC + ["scandinavian", "modern"], BED + ["living"], "premium", 3900, C(),
     "Rug 2000 x 3000 mm, 12 mm: hand-loomed loop-pile New Zealand wool, oatmeal field with a 40 mm tonal taupe border band, cotton backing, bound edges.",
     "سجادة 2000 × 3000 مم بسماكة 12 مم: صوف نيوزيلندي بعقد حلقية منسوج يدويًا، أرضية بلون الشوفان مع شريط إطار رمادي بني بعرض 40 مم، بطانة قطنية، وحواف مخيطة.")
proc("RUG-RND-CRV-150", "rug", "textiles", "CRV", "Round braided jute rug, 150 cm", "سجادة جوت مضفرة دائرية 150 سم", "rug_round", {},
     {"fabric": [JUT]}, {"fabric": JUT}, WC + ["bohemian", "scandinavian"], BED + ["living", "children_bedroom"], "economy", 1100, C(),
     "Round rug, diameter 1500 mm, 12 mm: hand-braided natural jute coil, stitched, non-slip underlay recommended.",
     "سجادة دائرية بقطر 1500 مم وسماكة 12 مم: جوت طبيعي مضفّر يدويًا بشكل حلزوني ومخيط، يوصى بطبقة سفلية مانعة للانزلاق.")
proc("CUR-BLK-STR-140", "curtain", "textiles", "STR", "Blackout linen-look curtain, ripple fold, 140 x 260",
     "ستارة معتمة بمظهر الكتان بطيات متموجة 140 × 260", "curtain", {"W": 1.40, "H": 2.60, "seed": 9},
     {"fabric": [OAT, LIN, WHT]}, {"fabric": OAT}, WC + ["modern"], BED + ["living"], "mid", 650, C(),
     "Curtain panel, finished 1400 x 2600 mm: linen-look polyester with blackout lining, ripple-fold header on track carriers, weighted hem. Price per panel.",
     "ستارة بمقاس نهائي 1400 × 2600 مم: قماش بوليستر بمظهر الكتان مع بطانة معتمة، رأس بطيات متموجة على حاملات المسار، وحاشية مثقلة. السعر للقطعة.")
proc("CUS-SET-STR-065", "throw_cushion", "textiles", "STR", "Bed cushion set: two euro shams and a lumbar",
     "طقم وسائد سرير: وسادتان كبيرتان ووسادة مستطيلة", "cushion_set", {},
     {"cushion": [OAT, LIN, WHT], "fabric": [TER, OAT, LEA]}, {"cushion": OAT, "fabric": TER}, WC, BED + ["living"], "economy", 520, C(),
     "Cushion set: two 650 x 650 mm euro shams and one 550 x 320 mm lumbar cushion, feather-fibre inners, zipped removable covers.",
     "طقم وسائد: وسادتان مربعتان 650 × 650 مم ووسادة مستطيلة 550 × 320 مم، حشوة ريش وألياف، وأغطية بسحاب قابلة للفك.")

# ------------------------------------------------------------------ decor (procedural)
proc("MIR-ARC-CRV-060", "mirror", "decor", "CRV", "Arched full-length floor mirror, oak frame, 60 x 180",
     "مرآة أرضية طويلة مقوسة بإطار من البلوط 60 × 180", "mirror_floor", {},
     {"frame": [OAK, WAL], "glass": [MIR]}, {"frame": OAK, "glass": MIR}, WC + ["scandinavian", "modern_arabic"], BED + ["entrance"], "mid", 1350, C(0.6),
     "Floor mirror 600 x 1800 mm, arched top: 45 mm solid-oak frame, 4 mm silvered glass on MDF backing, leans at 8 degrees with anti-tip wall strap.",
     "مرآة أرضية 600 × 1800 مم بقمة مقوسة: إطار من البلوط الصلب 45 مم، زجاج فضي 4 مم على ظهر MDF، تستند بزاوية 8 درجات مع حزام تثبيت جداري.", vgrain=["frame"])
proc("MIR-RND-CRV-080", "mirror", "decor", "CRV", "Round wall mirror, slim brass frame, 80 cm",
     "مرآة جدارية دائرية بإطار نحاسي رفيع 80 سم", "mirror_round", {},
     {"metal": [BRS, BLK], "glass": [MIR]}, {"metal": BRS, "glass": MIR}, WC + ["modern", "modern_arabic"], BED + ["entrance", "living"], "mid", 950, C(),
     "Round wall mirror, diameter 800 mm: 18 mm aged-brass metal frame, 4 mm silvered glass, French-cleat fixing.",
     "مرآة جدارية دائرية بقطر 800 مم: إطار معدني رفيع بتشطيب نحاسي معتق 18 مم، زجاج فضي 4 مم، وتثبيت بحامل جداري مائل.")
proc("ART-CNV-STR-087", "wall_art", "decor", "STR", "Abstract painting on canvas, oak floater frame, 80 x 100",
     "لوحة تجريدية على قماش بإطار عائم من البلوط 80 × 100", "canvas_framed", {},
     {"panel": [CNV], "wood": [OAK, WAL, BLK]}, {"panel": CNV, "wood": OAK}, WC + ["modern"], BED + ["living", "entrance"], "mid", 1400, C(),
     "Original abstract painting in warm earth tones (library artwork), printed and hand-textured on 800 x 1000 mm linen canvas, in a 25 mm oak floater frame, overall 866 x 1066 x 45 mm.",
     "لوحة تجريدية أصلية بألوان ترابية دافئة (من تصميم المكتبة)، مطبوعة ومعالجة يدويًا على قماش كتان 800 × 1000 مم، في إطار عائم من البلوط 25 مم، المقاس الكلي 866 × 1066 × 45 مم.")

# ------------------------------------------------------------------ Poly Haven (CC0, scanned / pro-modelled)
O = ["original"]
ph("ARM-LNG-CRV-101", "armchair", "furniture", "CRV", "Mid-century swivel lounge chair, leather",
   "كرسي استرخاء دوار من منتصف القرن، جلد", "mid_century_lounge_chair",
   {"method": "cluster", "k": 4, "labels": ["frame", "leather", "frame", "metal"]},
   {"metal": O, "leather": O + [LEA], "frame": O + [WAL, OAK]}, WC + ["modern"], BED + ["living", "home_office"], "premium", 3900, C(0.6),
   "Swivel lounge chair, overall 760 x 890 x 880 mm, seat height 370 mm: moulded walnut-veneer shell, buttoned brown leather seat and back cushions, four-star swivel-recline base. Model rescaled x0.75 from the source, which was modelled oversize.",
   "كرسي استرخاء دوار، المقاس الكلي 760 × 890 × 880 مم، ارتفاع المقعد 370 مم: هيكل مقولب بقشرة الجوز، وسائد جلوس وظهر من الجلد البني بأزرار، وقاعدة دوارة رباعية قابلة للإمالة.", seats=1)
ph("PND-GLB-STR-043", "pendant", "lighting", "STR", "Opal globe pendant, 43 cm", "إضاءة معلقة كروية من الزجاج الحليبي 43 سم", "modern_ceiling_lamp_01",
   {"method": "materials", "map": {"modern_ceiling_lamp_01_glass": "glass", "modern_ceiling_lamp_01": "metal", "modern_ceiling_globe": "bulb"}},
   {"metal": O, "glass": O, "bulb": O}, WC + ["modern", "scandinavian"], BED + ["living", "dining"], "mid", 750, C(),
   "Pendant, opal glass globe 430 mm on a satin-nickel ceiling cup, cable drop adjustable to 950 mm, E27 LED 10 W 2700 K.",
   "إضاءة معلقة بكرة زجاج حليبي بقطر 430 مم وقاعدة سقف بلون النيكل المطفي، سلك قابل للضبط حتى 950 مم، مصباح LED E27 بقدرة 10 واط 2700 كلفن.")
ph("DCH-UPH-CLS-043", "chair", "furniture", "CLS", "Buttoned leather side chair (vanity / desk)", "كرسي جانبي جلدي بأزرار (للتسريحة أو المكتب)", "dining_chair_02",
   {"method": "cluster", "k": 3, "labels": ["legs", "leather", "leather"]},
   {"legs": O, "leather": O + [LEA]}, WC + ["modern_classic"], BED + ["dining", "home_office"], "mid", 950, C(0.6),
   "Side chair 434 x 576 x 973 mm: buttoned dark-brown leather-look upholstery, black wooden legs.",
   "كرسي جانبي 434 × 576 × 973 مم: تنجيد بمظهر الجلد البني الداكن بأزرار، وأرجل خشبية سوداء.", seats=1)
ph("STB-PED-CLS-038", "side_table", "furniture", "CLS", "Tall pedestal plant stand, dark wood", "حامل نباتات طويل من الخشب الداكن", "side_table_tall_01",
   single("wood"), {"wood": O}, ["modern_classic"] + WC, BED + ["living", "entrance"], "economy", 420, C(),
   "Pedestal stand diameter 384 mm, height 761 mm: dark-stained solid wood, round top, splayed legs with lower shelf.",
   "حامل بقطر 384 مم وارتفاع 761 مم: خشب صلب مصبوغ داكن، سطح دائري، أرجل مائلة ورف سفلي.")
ph("VAS-CER-STR-011", "vase", "decor", "STR", "Tall square stoneware vase, 41 cm", "مزهرية خزفية مربعة طويلة 41 سم", "ceramic_vase_03",
   single("body"), {"body": O}, WC + ["modern", "scandinavian"], BED + ["living", "entrance"], "economy", 180, C(),
   "Tapered square vase 112 x 112 x 414 mm, matt white stoneware.", "مزهرية مربعة مستدقة 112 × 112 × 414 مم من الخزف الأبيض المطفي.")
ph("VAS-CER-CRV-018", "vase", "decor", "CRV", "White jug vase with handle, 34 cm", "مزهرية بيضاء على شكل إبريق بمقبض 34 سم", "ceramic_vase_04",
   single("body"), {"body": O}, WC + ["scandinavian", "bohemian"], BED + ["living", "dining"], "economy", 210, C(),
   "Jug vase 181 mm diameter, height 342 mm, textured white glaze.", "مزهرية إبريق بقطر 181 مم وارتفاع 342 مم، طلاء زجاجي أبيض بملمس.")
ph("BWL-WOD-CRV-013", "bowl", "decor", "CRV", "Small rustic wooden bowl, 13 cm", "وعاء خشبي صغير ريفي 13 سم", "wooden_bowl_02",
   single("wood"), {"wood": O}, WC + ["bohemian"], BED + ["living", "entrance"], "economy", 85, C(),
   "Hand-carved wooden catch-all bowl 131 x 125 x 73 mm, oiled finish.", "وعاء خشبي محفور يدويًا 131 × 125 × 73 مم بتشطيب زيتي.")
ph("BSK-WCK-STR-038", "basket", "decor", "STR", "Rectangular woven wicker tray basket, 38 cm", "سلة خوص منسوجة مستطيلة 38 سم", "wicker_basket_01",
   single("rattan"), {"rattan": O}, WC + ["bohemian", "scandinavian"], BED + ["living", "children_bedroom"], "economy", 120, C(),
   "Woven wicker basket 383 x 295 x 117 mm, natural.", "سلة خوص منسوجة 383 × 295 × 117 مم بلون طبيعي.")
ph("CDL-WOD-CLS-010", "candleholder", "decor", "CLS", "Turned wooden candlestick with candle, 22 cm", "شمعدان خشبي مخروط مع شمعة 22 سم", "wooden_candlestick",
   single("wood"), {"wood": O}, WC + ["bohemian"], BED + ["living", "dining"], "economy", 95, C(),
   "Turned wooden candlestick, base 97 mm, height 220 mm including pillar candle.", "شمعدان خشبي مخروط بقاعدة 97 مم وارتفاع 220 مم مع شمعة عمودية.")
ph("FRM-STD-STR-020", "photo_frame", "decor", "STR", "Black standing photo frame, A5", "برواز صور قائم أسود مقاس A5", "standing_picture_frame_01",
   {"method": "materials", "map": {"standing_picture_frame_01_glass": "glass", "standing_picture_frame_01_artwork": "panel", "standing_picture_frame_01": "frame"}},
   {"frame": O, "glass": O, "panel": O}, WC + ["modern", "scandinavian"], BED + ["living", "home_office"], "economy", 75, C(),
   "Standing photo frame 201 x 250 mm, black wood moulding, white mount, glass front, easel back. Print shown is a placeholder.",
   "برواز صور قائم 201 × 250 مم، إطار خشبي أسود، حافة بيضاء، زجاج أمامي، وحامل خلفي. الصورة المعروضة مثال فقط.", rot=-90)
ph("FRM-STD-STR-022", "photo_frame", "decor", "STR", "White-washed standing photo frame, A5", "برواز صور قائم بلون أبيض مطفي مقاس A5", "standing_picture_frame_02",
   {"method": "materials", "map": {"standing_picture_frame_02_glass": "glass", "standing_picture_frame_02_artwork": "panel", "standing_picture_frame_02": "frame"}},
   {"frame": O, "glass": O, "panel": O}, WC + ["scandinavian"], BED + ["living"], "economy", 75, C(),
   "Standing photo frame 217 x 266 mm, white-washed wood moulding, glass front, easel back, off-white linen mount board. Photo not included.",
   "برواز صور قائم 217 × 266 مم، إطار خشبي أبيض مطفي، زجاج أمامي، وحامل خلفي، ولوح خلفي من الكتان الأبيض. الصورة غير مشمولة.", rot=-90)
ph("FRM-HNG-STR-059", "wall_art", "decor", "STR", "Wall frame, black, 59 x 84 (A1)", "إطار جداري أسود 59 × 84 (A1)", "hanging_picture_frame_01",
   {"method": "materials", "map": {"hanging_picture_frame_01_glass": "glass", "hanging_picture_frame_01_artwork": "panel", "hanging_picture_frame_01": "frame"}},
   {"frame": O, "glass": O, "panel": O}, WC + ["modern"], BED + ["living", "home_office"], "economy", 280, C(),
   "Wall frame 594 x 841 mm (A1), slim black moulding, glazed, off-white linen mount board. Artwork not included.",
   "إطار جداري 594 × 841 مم (A1)، إطار أسود رفيع مع زجاج ولوح خلفي من الكتان الأبيض. العمل الفني غير مشمول.")
ph("FRM-HNG-STR-075", "wall_art", "decor", "STR", "Framed photograph, white frame, 75 x 50", "صورة فوتوغرافية مؤطرة بإطار أبيض 75 × 50", "hanging_picture_frame_02",
   {"method": "materials", "map": {"hanging_picture_frame_02_glass": "glass", "hanging_picture_frame_02_artwork": "panel", "hanging_picture_frame_02": "frame"}},
   {"frame": O, "glass": O, "panel": O}, WC + ["scandinavian"], BED + ["living"], "economy", 260, C(),
   "Wall frame 752 x 500 mm, white wood moulding, glazed. Print shown is a placeholder.",
   "إطار جداري 752 × 500 مم، إطار خشبي أبيض مع زجاج. الصورة المعروضة مثال فقط.")
ph("DEC-CLK-CLS-013", "clock", "decor", "CLS", "Twin-bell alarm clock, sage green", "ساعة منبه بجرسين، أخضر مريمي", "alarm_clock_01",
   {"method": "materials", "map": {"alarm_clock_01": "metal", "alarm_clock_01_Glass": "glass"}},
   {"metal": O, "glass": O}, WC + ["scandinavian"], BED + ["children_bedroom"], "economy", 110, C(),
   "Twin-bell alarm clock 132 x 67 x 174 mm, sage-green enamel case, chrome bells, quartz movement.",
   "ساعة منبه بجرسين 132 × 67 × 174 مم، جسم مطلي بالمينا بلون أخضر مريمي، أجراس كروم، وحركة كوارتز.")
ph("SCU-ELP-CRV-011", "sculpture", "decor", "CRV", "Carved wooden elephant, small", "فيل خشبي منحوت صغير", "carved_wooden_elephant",
   single("wood"), {"wood": O}, WC + ["bohemian"], BED + ["living", "children_bedroom"], "economy", 90, C(),
   "Hand-carved wooden elephant figure 109 x 58 x 96 mm.", "مجسم فيل خشبي منحوت يدويًا 109 × 58 × 96 مم.")
ph("DEC-SHL-CRV-014", "decor_object", "decor", "CRV", "Natural conch shell (lambis)", "صدفة بحرية طبيعية (لامبيس)", "lambis_shell",
   single("body"), {"body": O}, WC + ["bohemian"], BED + ["living", "entrance"], "economy", 120, C(),
   "Spider-conch shell 139 x 75 x 47 mm, decorative object.", "صدفة بحرية 139 × 75 × 47 مم، قطعة ديكور.")
ph("PLT-POT-CRV-027", "planter", "decor", "CRV", "Terracotta clay planter, 27 cm", "أصيص من الفخار 27 سم", "planter_pot_clay",
   single("pot"), {"pot": O}, WC + ["bohemian", "scandinavian"], BED + ["living", "entrance"], "economy", 95, C(),
   "Unglazed terracotta planter, diameter 266 mm, height 222 mm, drainage hole.", "أصيص فخار غير مطلي بقطر 266 مم وارتفاع 222 مم مع فتحة تصريف.")
ph("VAS-BRS-STR-008", "vase", "decor", "STR", "Small brass bud vase, 17 cm", "مزهرية نحاسية صغيرة 17 سم", "brass_vase_04",
   single("metal"), {"metal": O}, WC + ["modern_arabic"], BED + ["living", "dining"], "economy", 140, C(),
   "Brass bud vase 82 x 61 x 170 mm.", "مزهرية نحاسية صغيرة 82 × 61 × 170 مم.")


# lounge chair: the source is modelled about 1.4x oversize (1.01 x 1.19 x 1.17 m); scaled to catalogue size
for it in items:
    if it["code"] == "ARM-LNG-CRV-101": it["source"]["scale"] = 0.75

# frames: the source glass imports opaque -> clear library glass; prints without a normal map -> linen mount board
for it in items:
    if it["code"].startswith("FRM-"):
        it["source"]["slot_materials"] = {"glass": "MAT-GLS-CLR-001"}
        if it["code"] in ("FRM-STD-STR-022", "FRM-HNG-STR-059"):
            it["source"]["slot_materials"]["panel"] = "MAT-FAB-WHT-066"

json.dump({"batch": "03-master-bedroom-warm-contemporary",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (Home Centre, Pan Home, IKEA KSA, Midas, Danube Home), Dec 2026; not sourced quotes. Bed prices are for the frame only.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_03_bedroom_warm.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
