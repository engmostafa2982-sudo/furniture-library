"""Writes batch_02_living_arabic.json (Modern Arabic living room, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_02.py"""
import json, os

WAL, OAK, LIN, TER, LEA = "MAT-WOD-WAL-066", "MAT-WOD-OAK-049", "MAT-FAB-LIN-066", "MAT-FAB-TER-085", "MAT-LEA-TAN-029"
BRS, BLK, TRV, CER, PLS = "MAT-MET-BRS-007", "MAT-MET-BLK-046", "MAT-STN-TRV-009", "MAT-CER-WHT-001", "MAT-PLS-LIM-001"
GLS, OPL, BLB, SAD = "MAT-GLS-CLR-001", "MAT-GLS-OPL-001", "MAT-LGT-BLB-001", "MAT-TEX-SAD-001"
ARB = ["modern_arabic"]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, vgrain=None):
    src = {"kind": "procedural", "builder": f"arabic.{fn}", "params": params}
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


single = lambda s: {"method": "single", "slot": s}

# ------------------------------------------------------------------ furniture (procedural)
proc("MJL-3-ARB-240", "majlis_seating", "furniture", "ARB", "Floor majlis seating unit, 240 cm",
     "جلسة عربية أرضية 240 سم", "majlis", {},
     {"base": [WAL, OAK], "fabric": [LIN, TER, LEA], "cushion": [TER, LIN, LEA]},
     {"base": WAL, "fabric": LIN, "cushion": TER}, ARB + ["bohemian"], ["living", "majlis"], "mid", 4800, C(0.9),
     "Floor majlis seating unit 2400 x 800 mm, seat height 300 mm: recessed solid-walnut plinth 100 mm, high-density foam seat mattress 200 mm with welted linen-look cover, three upright back cushions 170 mm thick leaning on the wall. Covers removable.",
     "جلسة عربية أرضية 2400 × 800 مم بارتفاع جلوس 300 مم: قاعدة من خشب الجوز الصلب بارتفاع 100 مم مع تجويف سفلي، مرتبة جلوس من إسفنج عالي الكثافة سماكة 200 مم بغطاء قماش بمظهر الكتان مع حواف بارزة، وثلاث وسائد ظهر قائمة سماكة 170 مم تستند إلى الجدار. الأغطية قابلة للفك.",
     seats=3)
proc("SOF-3-ARB-260", "sofa", "furniture", "ARB", "Low 3-seat sofa on walnut plinth, 260 cm",
     "كنبة ثلاثية منخفضة على قاعدة من خشب الجوز 260 سم", "sofa_plinth", {},
     {"fabric": [LIN, TER, LEA], "cushion": [LIN, TER, LEA], "base": [WAL, OAK]},
     {"fabric": LIN, "cushion": LIN, "base": WAL}, ARB + ["warm_contemporary", "modern"], ["living", "majlis"], "premium", 7900, C(0.9, 0, 0.1, 0.1),
     "Low three-seat sofa 2600 x 980 x 740 mm, seat height 420 mm: kiln-dried hardwood frame, sinuous springs, HR foam seat cushions with fibre wrap, welted linen-look covers, slim track arms, recessed solid-walnut plinth 100 mm.",
     "كنبة ثلاثية منخفضة 2600 × 980 × 740 مم بارتفاع جلوس 420 مم: هيكل من الخشب الصلب المجفف، نوابض متعرجة، وسائد جلوس من إسفنج عالي المرونة مغلفة بالألياف، أغطية بمظهر الكتان بحواف بارزة، ذراعان نحيفان، وقاعدة غائرة من خشب الجوز الصلب بارتفاع 100 مم.",
     seats=3)
proc("POF-RND-ARB-055", "pouf", "furniture", "ARB", "Round leather pouf, stitched gores, 55 cm",
     "بوف دائري من الجلد بخياطات طولية 55 سم", "pouf_round", {},
     {"leather": [LEA, TER, LIN]}, {"leather": LEA}, ARB + ["bohemian", "warm_contemporary"], ["living", "majlis"], "mid", 950, C(0.45, 0.45, 0.45, 0.45),
     "Round pouf, diameter 550 mm, height 400 mm, full-grain tan leather in eight stitched gores with welted top and bottom seams, firm foam and fibre fill.",
     "بوف دائري بقطر 550 مم وارتفاع 400 مم، من الجلد الطبيعي العسلي في ثماني شرائح مخيطة مع حواف بارزة أعلى وأسفل، حشوة من الإسفنج المتماسك والألياف.")
proc("STB-TRY-ARB-070", "tray_table", "furniture", "ARB", "Brass tray table on walnut stand, 70 cm",
     "طاولة صينية نحاسية على حامل من خشب الجوز 70 سم", "tray_table", {},
     {"metal": [BRS], "frame": [WAL, OAK, BLK]}, {"metal": BRS, "frame": WAL}, ARB + ["bohemian", "modern_classic"], ["living", "majlis"], "mid", 1650, C(0.4, 0.4, 0.4, 0.4),
     "Tray table, overall diameter 700 mm, height 500 mm: hand-spun aged-brass tray 2.5 mm with 30 mm raised rim and engraved concentric rings, on a solid-walnut stand 480 x 480 mm with scalloped arched aprons and lower stretchers.",
     "طاولة صينية بقطر كلي 700 مم وارتفاع 500 مم: صينية من النحاس الأصفر المعتق مشغولة يدوياً سماكة 2.5 مم بحافة مرتفعة 30 مم ونقوش دائرية متحدة المركز، على حامل من خشب الجوز الصلب 480 × 480 مم بأطراف مقوسة مزخرفة وروابط سفلية.")
proc("SCR-3-ARB-137", "room_divider", "furniture", "ARB", "Three-panel mashrabiya folding screen, 180 cm",
     "قاطع مشربية قابل للطي بثلاث ألواح 180 سم", "screen3", {},
     {"panel": [WAL, OAK, BLK], "metal": [BRS]}, {"panel": WAL, "metal": BRS}, ARB + ["modern_classic"], ["living", "majlis", "entrance"], "mid", 3200, C(0.3, 0.1, 0.05, 0.05),
     "Folding screen of three panels 500 x 1800 x 26 mm, walnut-veneered MDF, CNC-cut eight-point-star mashrabiya lattice in a round-headed window, framed edges, aged-brass barrel hinges. Shown folded at 30 degrees.",
     "قاطع قابل للطي من ثلاث ألواح 500 × 1800 × 26 مم، خشب MDF بقشرة الجوز، شبك مشربية بنجمة ثمانية مقصوص بالـ CNC داخل نافذة بقوس نصف دائري، حواف مؤطرة، ومفصلات أسطوانية من النحاس المعتق. معروض بزاوية طي 30 درجة.",
     vgrain=["panel"])
proc("STB-MSH-ARB-045", "side_table", "furniture", "ARB", "Mashrabiya cube side table, travertine top, 45 cm",
     "طاولة جانبية مكعبة بشبك مشربية وسطح ترافرتين 45 سم", "lattice_side_table", {},
     {"body": [WAL, OAK, BLK], "top": [TRV, WAL]}, {"body": WAL, "top": TRV}, ARB + ["modern_classic", "warm_contemporary"], ["living", "majlis", "master_bedroom"], "mid", 1450, C(0.3),
     "Side table 450 x 450 x 500 mm: four walnut mashrabiya lattice sides 18 mm, inner shelf, honed and filled beige travertine top 30 mm.",
     "طاولة جانبية 450 × 450 × 500 مم: أربعة جوانب من شبك المشربية بخشب الجوز سماكة 18 مم، رف داخلي، وسطح من حجر الترافرتين البيج المصقول والمعبأ سماكة 30 مم.")
proc("CNS-ARC-ARB-140", "console", "furniture", "ARB", "Arched walnut console, travertine top, 140 cm",
     "كونسول بأقواس من خشب الجوز وسطح ترافرتين 140 سم", "console_arch", {},
     {"body": [WAL, OAK, BLK], "top": [TRV, WAL]}, {"body": WAL, "top": TRV}, ARB + ["modern_classic"], ["living", "entrance", "majlis"], "premium", 3600, C(0.6),
     "Console 1400 x 380 x 800 mm: solid-walnut end frames 45 mm with round-arch openings, front apron with five arched scallops, lower shelf, honed beige travertine top 30 mm.",
     "كونسول 1400 × 380 × 800 مم: جانبان من خشب الجوز الصلب سماكة 45 مم بفتحات مقوسة، واجهة أمامية بخمسة أقواس، رف سفلي، وسطح من الترافرتين البيج المصقول سماكة 30 مم.")
proc("BKC-ARC-ARB-090", "bookcase", "furniture", "ARB", "Arched bookcase, walnut with plaster back, 90 cm",
     "مكتبة مقوسة من خشب الجوز بظهر جصي 90 سم", "bookcase_arch", {},
     {"body": [WAL, OAK], "panel": [PLS, WAL, TER]}, {"body": WAL, "panel": PLS}, ARB + ["modern_classic", "warm_contemporary"], ["living", "majlis", "home_office"], "premium", 4200, C(0.9),
     "Round-headed bookcase 900 x 350 x 2000 mm: walnut-veneered carcass 28 mm in one continuous arch, four fixed shelves, solid base, back panel finished in smooth lime plaster. Wall fixing required.",
     "مكتبة بقوس نصف دائري 900 × 350 × 2000 مم: هيكل بقشرة الجوز سماكة 28 مم على شكل قوس متصل، أربعة رفوف ثابتة، قاعدة مصمتة، ولوح خلفي بلياسة جيرية ناعمة. يلزم التثبيت بالجدار.",
     vgrain=["body"])
proc("TVU-MSH-ARB-220", "tv_unit", "furniture", "ARB", "Mashrabiya TV unit with brass pulls, 220 cm",
     "وحدة تلفزيون بأبواب مشربية ومقابض نحاسية 220 سم", "tv_lattice", {},
     {"body": [WAL, OAK], "door": [WAL, OAK, BLK], "drawer": [WAL, OAK], "handle": [BRS, BLK]},
     {"body": WAL, "door": WAL, "drawer": WAL, "handle": BRS}, ARB + ["modern_classic", "warm_contemporary"], ["living", "majlis", "master_bedroom"], "premium", 5200, C(0.9),
     "Low TV unit 2200 x 450 x 520 mm: walnut-veneered carcass on recessed plinth 80 mm, two hinged doors with CNC mashrabiya lattice fronts, two centre drawers on soft-close runners, aged-brass bar pulls, cable outlets in the back panel.",
     "وحدة تلفزيون منخفضة 2200 × 450 × 520 مم: هيكل بقشرة الجوز على قاعدة غائرة 80 مم، بابان مفصليان بواجهات مشربية مقصوصة بالـ CNC، درجان في المنتصف بمجاري إغلاق هادئ، مقابض طولية من النحاس المعتق، وفتحات أسلاك في اللوح الخلفي.")
proc("CTB-OCT-ARB-110", "coffee_table", "furniture", "ARB", "Octagonal travertine coffee table, arched walnut base, 110 cm",
     "طاولة قهوة مثمنة من الترافرتين بقاعدة مقوسة من خشب الجوز 110 سم", "coffee_octagon", {},
     {"top": [TRV, WAL], "base": [WAL, OAK, TRV]}, {"top": TRV, "base": WAL}, ARB + ["modern_classic", "warm_contemporary"], ["living", "majlis"], "premium", 4800, C(0.45, 0.45, 0.45, 0.45),
     "Octagonal coffee table, 1100 mm across flats, height 380 mm: honed beige travertine top 35 mm with chamfered edge on a square solid-walnut drum base 680 mm with a round-arch opening on each side.",
     "طاولة قهوة مثمنة بعرض 1100 مم بين الأضلاع وارتفاع 380 مم: سطح من الترافرتين البيج المصقول سماكة 35 مم بحافة مشطوفة، على قاعدة مربعة من خشب الجوز الصلب 680 مم بفتحة مقوسة في كل جانب.")

# ------------------------------------------------------------------ lighting (procedural)
proc("PND-LNT-ARB-030", "pendant", "lighting", "ARB", "Pierced brass lantern pendant, 30 cm",
     "فانوس معلق من النحاس المخرّم 30 سم", "pendant_lantern", {},
     {"metal": [BRS, BLK], "bulb": [BLB]}, {"metal": BRS, "bulb": BLB}, ARB + ["bohemian", "modern_classic"], ["living", "majlis", "entrance", "dining"], "mid", 950, C(),
     "Octagonal pendant lantern 300 mm across, body 320 mm, overall drop 1150 mm: aged-brass sheet pierced with an eight-point-star lattice, cast finials, 600 mm rod and ceiling canopy. E27, LED 8 W 2700 K, 230 V; casts a patterned light.",
     "فانوس معلق مثمن بعرض 300 مم وارتفاع جسم 320 مم وتدلٍّ كلي 1150 مم: صفائح من النحاس المعتق مخرّمة بنقش النجمة الثمانية، نهايات مصبوبة، ذراع 600 مم وقاعدة سقفية. قاعدة E27 بمصباح LED قدرة 8 واط 2700 كلفن، 230 فولت؛ يعطي ظلالاً منقوشة.")
proc("FLP-LNT-ARB-032", "floor_lamp", "lighting", "ARB", "Mashrabiya floor lantern, 140 cm",
     "فانوس أرضي بشبك مشربية 140 سم", "floor_lantern", {},
     {"frame": [WAL, OAK, BLK], "shade": [LIN, OPL]}, {"frame": WAL, "shade": LIN}, ARB + ["modern_classic"], ["living", "majlis", "entrance", "master_bedroom"], "mid", 1350, C(0.2),
     "Floor lantern 320 x 320 x 1400 mm: solid-walnut posts and stepped crown and base, four mashrabiya lattice panels, inner linen diffuser cylinder. E27, LED 9 W 2700 K, foot switch, 230 V.",
     "فانوس أرضي 320 × 320 × 1400 مم: قوائم وتاج وقاعدة متدرجة من خشب الجوز الصلب، أربعة ألواح من شبك المشربية، واسطوانة ناشرة للضوء من الكتان. قاعدة E27 بمصباح LED قدرة 9 واط 2700 كلفن، مفتاح قدم، 230 فولت.",
     vgrain=["frame"])
proc("TLP-CER-ARB-040", "table_lamp", "lighting", "ARB", "Ceramic gourd table lamp, linen drum shade",
     "أباجورة بقاعدة سيراميك على شكل قرعة وغطاء كتان أسطواني", "table_lamp", {},
     {"base": [CER, TER], "metal": [BRS, BLK], "shade": [LIN, TER], "bulb": [BLB]},
     {"base": CER, "metal": BRS, "shade": LIN, "bulb": BLB}, ARB + ["warm_contemporary", "modern_classic"], ["living", "majlis", "master_bedroom"], "mid", 690, C(),
     "Table lamp, overall height 660 mm: glazed white ceramic gourd base 245 mm diameter, aged-brass neck, harp and finial, linen drum shade 400 x 270 mm. E27, LED 8 W 2700 K, inline switch, 230 V.",
     "أباجورة بارتفاع كلي 660 مم: قاعدة من السيراميك الأبيض المزجج على شكل قرعة بقطر 245 مم، رقبة وحامل ونهاية من النحاس المعتق، غطاء أسطواني من الكتان 400 × 270 مم. قاعدة E27 بمصباح LED قدرة 8 واط 2700 كلفن، مفتاح على السلك، 230 فولت.")
proc("WSC-ARC-ARB-016", "wall_light", "lighting", "ARB", "Arched brass wall sconce, opal glass",
     "إضاءة جدارية نحاسية بقوس وزجاج أوبال", "wall_sconce", {},
     {"metal": [BRS, BLK], "glass": [OPL, GLS]}, {"metal": BRS, "glass": OPL}, ARB + ["modern_classic", "warm_contemporary"], ["living", "majlis", "entrance", "master_bedroom"], "mid", 480, C(),
     "Wall sconce 160 x 145 x 420 mm: aged-brass round-arch backplate with raised rim, curved arm, opal glass cylinder 76 x 186 mm. G9 LED 4 W 2700 K, 230 V, concealed box fixing.",
     "إضاءة جدارية 160 × 145 × 420 مم: لوح خلفي بقوس نصف دائري من النحاس المعتق بإطار بارز، ذراع منحنٍ، أسطوانة زجاج أوبال 76 × 186 مم. مصباح G9 LED قدرة 4 واط 2700 كلفن، 230 فولت، تثبيت على علبة مخفية.")

# ------------------------------------------------------------------ textiles (procedural)
proc("RUG-SAD-ARB-200", "rug", "textiles", "ARB", "Sadu-style flat-weave rug, 200 x 300 cm",
     "سجادة منسوجة مسطحة بطابع السدو 200 × 300 سم", "rug", {},
     {"fabric": [SAD], "fill": [LIN]}, {"fabric": SAD, "fill": LIN}, ARB + ["bohemian"], ["living", "majlis", "entrance"], "mid", 3800, C(),
     "Flat-weave wool rug 2000 x 3000 mm, thickness 9 mm, original Sadu-style design (geometric bands, triangles and diamonds in black, madder red, natural white and camel), bound selvedges, knotted warp fringes 70 mm on both ends.",
     "سجادة صوف منسوجة مسطحة 2000 × 3000 مم بسماكة 9 مم، بتصميم أصلي بطابع السدو (أشرطة هندسية ومثلثات ومعينات بالأسود والأحمر الفوي والأبيض الطبيعي ولون الجمل)، حواف جانبية مقفلة، وأهداب معقودة 70 مم في الطرفين.")
proc("CUS-FLR-ARB-060", "floor_cushion", "textiles", "ARB", "Tufted floor cushion, terracotta, 60 cm",
     "وسادة أرضية مزررة بلون طيني 60 سم", "floor_cushion", {},
     {"fabric": [TER, LIN, LEA]}, {"fabric": TER}, ARB + ["bohemian"], ["living", "majlis", "children_bedroom"], "economy", 280, C(),
     "Square floor cushion 600 x 600 x 160 mm, woven terracotta upholstery fabric, welted edges, centre tuft with covered buttons both sides, removable cover with zip, fibre and foam-chip fill.",
     "وسادة أرضية مربعة 600 × 600 × 160 مم، قماش تنجيد منسوج بلون طيني، حواف بارزة، تزرير في المنتصف بأزرار مكسوة من الجهتين، غطاء قابل للفك بسحاب، وحشوة من الألياف وقطع الإسفنج.")
proc("CUR-WAV-STR-140", "curtain", "textiles", "STR", "Linen ripple-fold curtain panel, 140 x 260 cm",
     "ستارة كتان بطيات موجية 140 × 260 سم", "curtain", {},
     {"fabric": [LIN, TER]}, {"fabric": LIN}, ARB + ["warm_contemporary", "scandinavian", "modern"], ["living", "majlis", "master_bedroom", "dining"], "mid", 650, C(0.1),
     "Curtain panel, finished width 1400 mm, drop 2600 mm: natural linen-look woven fabric, ripple-fold heading tape (100% fullness), weighted hem 40 mm. Price per panel, made to measure; track and installation excluded.",
     "ستارة بعرض نهائي 1400 مم وطول 2600 مم: قماش منسوج بمظهر الكتان الطبيعي، شريط علوي بطيات موجية (امتلاء 100%)، حاشية سفلية مثقلة 40 مم. السعر للوح الواحد حسب المقاس، لا يشمل المجرى والتركيب.")

# ------------------------------------------------------------------ decor (procedural)
proc("DEC-MBK-ARB-015", "incense_burner", "decor", "ARB", "Walnut and brass mabkhara (incense burner)",
     "مبخرة من خشب الجوز والنحاس", "mabkhara", {},
     {"wood": [WAL, OAK], "metal": [BRS]}, {"wood": WAL, "metal": BRS}, ARB, ["living", "majlis", "entrance"], "economy", 350, C(),
     "Mabkhara (incense burner) 150 x 150 x 236 mm: stepped square solid-walnut body, aged-brass bands and corner studs, removable brass bowl for coal and oud.",
     "مبخرة 150 × 150 × 236 مم: جسم مربع متدرج من خشب الجوز الصلب، أحزمة وزوايا من النحاس المعتق، ووعاء نحاسي قابل للإزالة للفحم والعود.")
proc("DEC-DLH-ARB-022", "coffee_pot", "decor", "ARB", "Brass dallah (Arabic coffee pot)",
     "دلة قهوة عربية نحاسية", "dallah", {},
     {"metal": [BRS]}, {"metal": BRS}, ARB, ["living", "majlis", "dining"], "economy", 420, C(),
     "Dallah (Arabic coffee pot), height 300 mm, capacity approx. 1 L: spun aged-brass body on a stepped foot, tall neck, crescent beak spout, stepped lid with finial, cast handle. Decorative and serving use.",
     "دلة قهوة عربية بارتفاع 300 مم وسعة تقريبية 1 لتر: جسم من النحاس المعتق المشكل بالدوران على قاعدة متدرجة، رقبة طويلة، صنبور هلالي، غطاء متدرج بنهاية زخرفية، ومقبض مصبوب. للزينة والتقديم.")
proc("ART-GEO-ARB-090", "wall_art", "decor", "ARB", "Geometric star relief wall panel, 90 cm",
     "لوحة جدارية بنقش النجمة الهندسية البارز 90 سم", "wall_art", {},
     {"panel": [PLS, TER, LIN], "wood": [WAL, OAK, BRS]}, {"panel": PLS, "wood": WAL}, ARB + ["modern_classic"], ["living", "majlis", "entrance", "dining"], "mid", 1100, C(),
     "Wall panel 900 x 900 x 45 mm: smooth lime-plaster backing board with a raised CNC-cut walnut lattice of eight-point stars, walnut frame 35 mm, concealed French-cleat fixing.",
     "لوحة جدارية 900 × 900 × 45 مم: لوح خلفي بلياسة جيرية ناعمة عليه شبك بارز من خشب الجوز مقصوص بالـ CNC بنقش النجوم الثمانية، إطار من الجوز 35 مم، وتثبيت مخفي.")

# ------------------------------------------------------------------ Poly Haven (CC0, scanned / pro-modelled)
O = ["original"]
ph("CTB-GEO-ARB-120", "coffee_table", "furniture", "ARB", "Square coffee table, geometric fretwork base, 120 cm",
   "طاولة قهوة مربعة بقاعدة مفرغة هندسية 120 سم", "modern_coffee_table_02",
   {"method": "materials", "map": {"modern_coffee_table_02_base": "base", "modern_coffee_table_02_wood": "wood"}},
   {"base": O + [BLK], "wood": O + [WAL, OAK]}, ARB + ["modern", "warm_contemporary"], ["living", "majlis"], "mid", 2900, C(0.45, 0.45, 0.45, 0.45),
   "Square coffee table 1200 x 1200 x 370 mm: black lacquered top and sides over an open geometric fretwork frame in solid wood.",
   "طاولة قهوة مربعة 1200 × 1200 × 370 مم: سطح وجوانب بطلاء أسود فوق إطار مفرغ بنقش هندسي من الخشب الصلب.", res="4k")
ph("PND-LNT-CLS-058", "pendant", "lighting", "CLS", "Ornate lantern chandelier, 58 cm",
   "ثريا فانوس مزخرفة 58 سم", "lantern_chandelier_01",
   {"method": "materials", "map": {"lantern_chandelier_01": "metal", "lantern_chandelier_01_glass": "glass", "lantern_chandelier_01_lamp": "bulb"}},
   {"metal": O, "glass": O, "bulb": O}, ARB + ["modern_classic"], ["living", "majlis", "entrance", "dining"], "premium", 2400, C(),
   "Lantern chandelier 580 x 575 mm, height 880 mm: cast and wrought metal frame in antique bronze finish with scroll arms, seeded glass panels, single E27 lamp, LED 10 W 2700 K, 230 V.",
   "ثريا فانوس 580 × 575 مم وارتفاع 880 مم: هيكل معدني مصبوب ومشغول بتشطيب برونزي عتيق مع أذرع حلزونية، ألواح زجاج، مصباح واحد E27 بقدرة LED 10 واط 2700 كلفن، 230 فولت.")
ph("LNT-HNG-CLS-012", "lantern", "decor", "CLS", "Small hanging brass lantern with glass",
   "فانوس نحاسي صغير معلق بزجاج", "brass_diya_lantern",
   {"method": "materials", "map": {"brass_diya_lantern": "metal", "brass_diya_lantern.001": "metal", "brass_diya_lantern_glass": "glass", "brass_diya_lantern_flame": "_drop"}},
   {"metal": O, "glass": O}, ARB + ["bohemian"], ["living", "majlis", "entrance"], "economy", 260, C(),
   "Hanging candle lantern, diameter 123 mm, height 380 mm including chain: brass body and chain, glass panels. For tea-light or LED candle.",
   "فانوس شموع معلق بقطر 123 مم وارتفاع 380 مم مع السلسلة: جسم وسلسلة من النحاس وألواح زجاجية. لشمعة صغيرة أو شمعة LED.")
ph("CDL-SET-CLS-105", "candle_holder", "decor", "CLS", "Brass candelabra set of three",
   "طقم شمعدانات نحاسية من ثلاث قطع", "brass_candleholders",
   {"method": "materials", "map": {"brass_candleholders_01": "metal", "brass_candleholders_02": "metal", "brass_candleholders_03": "metal",
                                   "brass_candleholders_candles": "fill", "brass_candleholders_flame": "_drop"}},
   {"metal": O, "fill": O}, ARB + ["modern_classic"], ["living", "majlis", "dining"], "mid", 520, C(),
   "Set of three cast-brass candle holders (single, three-arm and five-arm), heights 300 to 835 mm, with ivory pillar candles. Set footprint 1050 x 365 mm as arranged.",
   "طقم من ثلاثة شمعدانات نحاسية مصبوبة (فردي، بثلاثة أذرع، وبخمسة أذرع) بارتفاعات من 300 إلى 835 مم مع شموع عاجية. مساحة الطقم 1050 × 365 مم كما هو مرتب.")
ph("VAS-BRS-CLS-023", "vase", "decor", "CLS", "Tall brass vase, 69 cm", "مزهرية نحاسية طويلة 69 سم", "brass_vase_01",
   single("metal"), {"metal": O}, ARB + ["modern_classic"], ["living", "majlis", "entrance"], "mid", 650, C(),
   "Floor or console vase, spun brass with engraved bands, diameter 227 mm, height 692 mm.", "مزهرية أرضية أو للكونسول من النحاس المشكل بالدوران بأحزمة محفورة، بقطر 227 مم وارتفاع 692 مم.")
ph("VAS-EWR-CLS-021", "vase", "decor", "CLS", "Brass ewer, 53 cm", "إبريق نحاسي للزينة 53 سم", "brass_vase_02",
   single("metal"), {"metal": O}, ARB + ["modern_classic"], ["living", "majlis", "entrance"], "mid", 480, C(),
   "Decorative brass ewer with long neck and handle, diameter 210 mm, height 529 mm.", "إبريق زينة من النحاس برقبة طويلة ومقبض، بقطر 210 مم وارتفاع 529 مم.")
ph("VAS-BRS-CLS-008", "vase", "decor", "CLS", "Small engraved brass vase, 20 cm", "مزهرية نحاسية صغيرة محفورة 20 سم", "brass_vase_03",
   single("metal"), {"metal": O}, ARB + ["modern_classic", "bohemian"], ["living", "majlis", "master_bedroom"], "economy", 120, C(),
   "Small brass bud vase with chased decoration, diameter 83 mm, height 200 mm.", "مزهرية صغيرة من النحاس بزخرفة مطروقة، بقطر 83 مم وارتفاع 200 مم.")
ph("DEC-JAR-CLS-030", "lidded_jar", "decor", "CLS", "Lidded brass jar, 30 cm", "وعاء نحاسي بغطاء 30 سم", "brass_pot_01",
   single("metal"), {"metal": O}, ARB + ["modern_classic"], ["living", "majlis", "dining"], "economy", 380, C(),
   "Decorative lidded brass jar with turned finial, diameter 302 mm, height 291 mm.", "وعاء زينة من النحاس بغطاء ونهاية مخروطة، بقطر 302 مم وارتفاع 291 مم.")
ph("VAS-CER-CRV-020", "vase", "decor", "CRV", "White ceramic vase with spout, 40 cm", "مزهرية سيراميك بيضاء بفوهة 40 سم", "ceramic_vase_01",
   single("body"), {"body": O}, ARB + ["warm_contemporary", "scandinavian"], ["living", "majlis", "entrance"], "economy", 220, C(),
   "Glazed white stoneware vase with pinched spout, diameter 204 mm, height 400 mm.", "مزهرية من الفخار الحجري المزجج الأبيض بفوهة مقروصة، بقطر 204 مم وارتفاع 400 مم.")
ph("VAS-CER-CRV-022", "vase", "decor", "CRV", "Textured white ceramic jar vase, 31 cm", "مزهرية جرة سيراميك بيضاء محببة 31 سم", "ceramic_vase_02",
   single("body"), {"body": O}, ARB + ["warm_contemporary", "scandinavian", "bohemian"], ["living", "majlis", "master_bedroom"], "economy", 240, C(),
   "Textured matt-white stoneware jar vase, diameter 218 mm, height 309 mm.", "مزهرية جرة من الفخار الحجري بلون أبيض مطفي وملمس محبب، بقطر 218 مم وارتفاع 309 مم.")
ph("BWL-WOD-CRV-027", "decorative_plate", "decor", "CRV", "Carved wooden platter, 27 cm", "طبق خشبي منحوت 27 سم", "carved_wooden_plate",
   single("wood"), {"wood": O}, ARB + ["bohemian", "warm_contemporary"], ["living", "majlis", "dining"], "economy", 140, C(),
   "Hand-carved solid-wood platter with chip-carved rim, 272 x 269 x 38 mm.", "طبق من الخشب الصلب منحوت يدوياً بحافة محفورة، 272 × 269 × 38 مم.")
ph("BWL-WOD-CRV-031", "bowl", "decor", "CRV", "Live-edge wooden bowl, 31 cm", "وعاء خشبي بحافة طبيعية 31 سم", "wooden_bowl_01",
   single("wood"), {"wood": O}, ARB + ["bohemian", "warm_contemporary"], ["living", "majlis", "dining"], "economy", 190, C(),
   "Turned root-wood bowl with natural edge, 313 x 309 x 94 mm, oiled finish.", "وعاء من خشب الجذور مخروط بحافة طبيعية، 313 × 309 × 94 مم، بتشطيب زيتي.")
ph("BSK-WCK-CRV-035", "basket", "decor", "CRV", "Woven basket with lid, 35 cm", "سلة منسوجة بغطاء 35 سم", "wicker_basket_02",
   single("rattan"), {"rattan": O}, ARB + ["bohemian", "scandinavian"], ["living", "majlis", "children_bedroom"], "economy", 160, C(),
   "Hand-woven natural fibre storage basket with hinged lid, 347 x 254 x 200 mm.", "سلة تخزين منسوجة يدوياً من الألياف الطبيعية بغطاء مفصلي، 347 × 254 × 200 مم.")
ph("MIR-ARC-CLS-049", "mirror", "decor", "CLS", "Arched gilt-frame wall mirror, 49 x 74 cm", "مرآة جدارية مقوسة بإطار مذهب 49 × 74 سم", "ornate_mirror_01",
   {"method": "single", "slot": "frame", "overrides": [{"slot": "glass", "plane": [1, 0.0058, -1], "tol": 0.0005}]}, {"frame": O, "glass": O}, ARB + ["modern_classic"], ["living", "majlis", "entrance", "master_bedroom"], "mid", 1250, C(),
   "Wall mirror with arched top, carved and gilded frame, overall 486 x 26 x 744 mm, 4 mm silvered glass, D-ring fixings.", "مرآة جدارية بقمة مقوسة وإطار منحوت ومذهب، المقاس الكلي 486 × 26 × 744 مم، زجاج فضي 4 مم، وحلقات تعليق.")
ph("CUS-PR2-STR-094", "throw_cushion", "textiles", "STR", "Chevron throw cushions, pair, 45 cm", "زوج وسائد بنقش متعرج 45 سم", "throw_pillows_01",
   single("cushion"), {"cushion": O}, ARB + ["bohemian"], ["living", "majlis", "master_bedroom"], "economy", 240, C(),
   "Pair of scatter cushions 450 x 450 mm, woven chevron pattern in rust, ochre and charcoal (Sadu-like palette), feather-fibre inners, zip covers.", "زوج وسائد صغيرة 450 × 450 مم بنقش متعرج منسوج بألوان الصدأ والمغرة والفحمي (قريبة من ألوان السدو)، حشوة ريش وألياف، وأغطية بسحاب.")
ph("PLT-FLR-CRV-063", "plant", "decor", "CRV", "Floor plant in terracotta bowl, 135 cm", "نبتة أرضية في حوض فخاري 135 سم", "potted_plant_01",
   {"method": "objects", "objects": {"potted_plant_01_stem": "foliage", "potted_plant_01_leaves": "foliage", "potted_plant_01_pebbles": "soil", "potted_plant_01_pot": "pot"}},
   {"foliage": O, "soil": O, "pot": O}, ARB + ["bohemian", "warm_contemporary", "scandinavian"], ["living", "majlis", "entrance", "home_office"], "mid", 450, C(),
   "Ficus-type indoor floor plant approx. 1350 mm tall in a footed terracotta bowl 630 mm, pebble top dressing. Live plant; specify species with supplier.", "نبتة داخلية أرضية من نوع الفيكس بارتفاع تقريبي 1350 مم في حوض فخاري بقاعدة 630 مم مع حصى للتغطية. نبتة حية؛ يحدد النوع مع المورد.")
ph("PLT-FLR-CRV-070", "plant", "decor", "CRV", "Leafy plant in terracotta pot, 84 cm", "نبتة ورقية في أصيص فخاري 84 سم", "potted_plant_02",
   {"method": "objects", "objects": {"potted_plant_02_pot": "pot", "potted_plant_02_leaves": "foliage", "potted_plant_02_dirt": "soil"}},
   {"foliage": O, "soil": O, "pot": O}, ARB + ["bohemian", "warm_contemporary"], ["living", "majlis", "home_office"], "economy", 380, C(),
   "Broad-leaf indoor plant (syngonium type) approx. 840 mm tall, spread 700 mm, in a terracotta pot. Live plant; specify species with supplier.", "نبتة داخلية عريضة الأوراق (من نوع السينجونيوم) بارتفاع تقريبي 840 مم وانتشار 700 مم في أصيص فخاري. نبتة حية؛ يحدد النوع مع المورد.")
ph("PLT-TBL-CRV-018", "plant", "decor", "CRV", "Haworthia succulent in white pot, 27 cm", "نبتة هاورثيا عصارية في أصيص أبيض 27 سم", "potted_plant_04",
   {"method": "objects", "objects": {"potted_plant_04_ground": "soil", "potted_plant_04_dirt": "soil", "potted_plant_04_plant": "foliage", "potted_plant_04_pot": "pot"}},
   {"foliage": O, "soil": O, "pot": O}, ARB + ["scandinavian", "modern", "warm_contemporary"], ["living", "majlis", "home_office", "master_bedroom"], "economy", 85, C(),
   "Haworthia succulent approx. 270 mm tall in a white ceramic pot 185 mm, pebble dressing. Low water; suits bright interiors.", "نبتة هاورثيا عصارية بارتفاع تقريبي 270 مم في أصيص سيراميك أبيض 185 مم مع حصى. قليلة الري؛ تناسب المساحات المضيئة.")
ph("SCU-HRS-CRV-016", "sculpture", "decor", "CRV", "Rearing horse porcelain figure, 22 cm", "تمثال حصان من البورسلين 22 سم", "horse_statue_01",
   {"method": "materials", "map": {"horse_statue_01": "body", "horse_statue_01_base": "base"}},
   {"body": O, "base": O}, ARB + ["modern_classic"], ["living", "majlis", "home_office"], "economy", 260, C(),
   "White glazed porcelain figure of a rearing horse on an oval base, 163 x 108 x 220 mm.", "تمثال من البورسلين الأبيض المزجج لحصان واقف على قائمتيه فوق قاعدة بيضاوية، 163 × 108 × 220 مم.")
ph("BKS-SET-STR-055", "books", "decor", "STR", "Decorative leather-bound book set, 55 cm", "طقم كتب زينة بأغلفة جلدية 55 سم", "book_encyclopedia_set_01",
   {"method": "materials", "map": {"book_encyclopedia_set_01_cover": "body", "book_encyclopedia_set_01_paper": "fill"}},
   {"body": O, "fill": O}, ARB + ["modern_classic"], ["living", "majlis", "home_office"], "economy", 180, C(),
   "Row of decorative hardback volumes with tooled spines, 551 x 163 x 237 mm, for shelf styling.", "صف من المجلدات المجلدة للزينة بكعوب منقوشة، 551 × 163 × 237 مم، لتنسيق الرفوف.")

# the source glTF of the diya lantern gives its glass no transparency (opaque black): use library clear glass
for it in items:
    if it["code"] == "LNT-HNG-CLS-012":
        it["source"]["slot_materials"] = {"glass": GLS}
        it["default_materials"]["glass"] = GLS; it["slots"]["glass"] = [GLS]
    if it["code"] == "SCU-HRS-CRV-016":    # source has patches of flipped normals (QA: 4% inward)
        it["source"]["recalc_normals"] = True
    if it["code"] == "PND-LNT-CLS-058":    # source bulb is an untextured emissive: use the library bulb
        it["source"]["slot_materials"] = {"bulb": BLB}
        it["default_materials"]["bulb"] = BLB; it["slots"]["bulb"] = [BLB]
# upgrade: the linen curtain is now cloth-simulated (tools/procedural/drape.py)
for _it in items:
    if _it["code"] == "CUR-WAV-STR-140": _it["source"]["builder"] = "drape.curtain"

json.dump({"batch": "02-living-modern-arabic",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (Home Centre, Pan Home, IKEA KSA, Saudi majlis workshops and souq brassware), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_02_living_arabic.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
