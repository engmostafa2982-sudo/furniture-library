"""Writes batch_07_living_boho.json (living room, bohemian, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_07.py
30 procedural designs (owned) + 10 Poly Haven models (CC0)."""
import json, os

OAK, OAK2, WAL = "MAT-WOD-OAK-068", "MAT-WOD-OAK-049", "MAT-WOD-WAL-066"
RTN, SEA, BMB, CAN = "MAT-RTN-NAT-011", "MAT-RTN-SEA-007", "MAT-BMB-SPL-013", "MAT-CAN-WEB-001"
JUT, COT, TER = "MAT-ROP-JUT-002", "MAT-ROP-COT-002", "MAT-CER-TER-006"
RST, MUD, MUS, TRC, LIN, OAT, WHT = "MAT-FAB-RST-066", "MAT-FAB-MUD-001", "MAT-FAB-MUS-066", "MAT-FAB-TER-085", "MAT-FAB-LIN-066", "MAT-FAB-OAT-066", "MAT-FAB-WHT-066"
KLM, BNO, JTR, BOH = "MAT-TEX-KLM-001", "MAT-TEX-BNO-001", "MAT-TEX-JUT-001", "MAT-ART-BOH-001"
BRS, BLK = "MAT-MET-BRS-007", "MAT-MET-BLK-046"
GLS, MIR, BLB, CER, TAN = "MAT-GLS-CLR-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001", "MAT-CER-WHT-001", "MAT-LEA-TAN-029"
BO = ["bohemian"]
LIV = ["living"]
O = ["original"]
WOOD = [OAK, OAK2, WAL]
WEAVE = [RTN, SEA, BMB]
UPH = [RST, TRC, MUS, LIN, OAT, MUD]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="boho"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})


def ph(code, typ, section, fam, en, ar, pid, seg, slots, styles, rooms, tier, price, clr, spec_en, spec_ar, res="2k", rot=0, extra=None):
    src = {"kind": "polyhaven", "id": pid, "res": res, "rot_z": rot, "segment": seg}
    if extra: src.update(extra)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": {k: "original" for k in slots}, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en, "spec_ar": spec_ar})
    for k, v in (extra or {}).get("slot_materials", {}).items():   # library material replaces the source's
        items[-1]["slots"][k] = [v]; items[-1]["default_materials"][k] = v


def single(slot): return {"method": "single", "slot": slot}


# ================================================================== SEATING
proc("SOF-LOW-STR-220", "sofa", "furniture", "STR", "Low three-seat sofa, rust linen, 220 cm",
     "كنبة ثلاثية منخفضة بقماش كتان صدئي، 220 سم", "build",
     {"W": 2.2, "D": 0.98, "H": 0.72, "seats": 3, "seat_h": 0.40, "arm_w": 0.16, "arm_h": 0.56, "leg_h": 0.06, "slack": True, "seed": 11},
     {"fabric": UPH, "cushion": UPH, "legs": WOOD}, {"fabric": RST, "cushion": RST, "legs": OAK}, BO + ["warm_contemporary"], LIV + ["majlis"], "mid", 4900, C(0.9),
     "Three-seat sofa 2200 x 980 x 710 mm, seat height about 400 mm: low hardwood frame on short oak block feet, loose-fitted seat and back cushions (feather-wrapped foam), washed rust linen-blend cover, removable.",
     "كنبة ثلاثية 2200 × 980 × 710 مم وارتفاع الجلوس حوالي 400 مم: هيكل خشب صلب منخفض على أرجل بلوط قصيرة، وسائد جلوس وظهر مريحة (إسفنج مغلف بالريش)، وكسوة كتان مغسول بلون صدئي قابلة للفك.",
     seats=3, seat_h=0.40, mod="sofa_straight")
proc("ARM-CAN-STR-064", "armchair", "furniture", "STR", "Oak and Vienna cane lounge armchair",
     "كرسي استرخاء من البلوط وقش الكانا (الخيزران المنسوج)", "chair_cane", {},
     {"frame": WOOD, "cane": [CAN]}, {"frame": OAK, "cane": CAN}, BO + ["scandinavian", "warm_contemporary"], LIV + ["master_bedroom"], "mid", 1850, C(0.6),
     "Lounge armchair 600 x 700 x 785 mm, seat height 440 mm: solid-oak frame with rounded rails and raked back posts, natural Vienna cane (hexagonal rattan webbing) seat and back panels, open arms; add a seat pad for long sitting.",
     "كرسي استرخاء 600 × 700 × 785 مم وارتفاع الجلوس 440 مم: إطار من البلوط الصلب بحواف مستديرة وقوائم خلفية مائلة، مقعد وظهر من شبك الكانا الطبيعي (روطان منسوج سداسي)، ومساند ذراع مفتوحة؛ يُضاف له وسادة للجلوس الطويل.",
     seats=1, seat_h=0.44)
proc("HCH-EGG-CRV-092", "hanging_chair", "furniture", "CRV", "Rattan egg chair on steel stand with cushions",
     "كرسي بيضاوي معلق من الروطان على حامل فولاذي مع وسائد", "egg_chair", {},
     {"rattan": WEAVE, "metal": [BLK, BRS], "cushion": UPH}, {"rattan": RTN, "metal": BLK, "cushion": OAT}, BO, LIV + ["master_bedroom"], "mid", 2400, C(0.6, 0.3, 0.3, 0.3),
     "Hanging egg chair about 920 x 835 x 1960 mm overall: hand-woven natural rattan shell 920 x 1220 mm with front opening, round seat cushion and back cushion in oatmeal cotton, black powder-coated steel C-stand on a 680 mm base disc, chain and swivel hook; load 120 kg.",
     "كرسي بيضاوي معلق بأبعاد كلية حوالي 920 × 835 × 1960 مم: قشرة روطان طبيعي منسوج يدويًا 920 × 1220 مم بفتحة أمامية، وسادة جلوس دائرية ووسادة ظهر بقطن بلون الشوفان، حامل فولاذي على شكل C بطلاء أسود على قاعدة قرصية 680 مم، سلسلة وخطاف دوار؛ الحمولة 120 كغ.",
     seats=1)
proc("POF-BRD-CRV-050", "pouf", "furniture", "CRV", "Hand-braided jute pouf, 50 cm",
     "بوف من حبال الجوت المضفرة يدويًا، 50 سم", "pouf_braided", {},
     {"rope": [JUT, COT]}, {"rope": JUT}, BO + ["warm_contemporary", "modern_arabic"], LIV + ["majlis", "master_bedroom"], "economy", 420, C(0.4),
     "Round pouf diameter 500 mm, height 380 mm: natural jute rope about 25 mm coiled and stitched by hand over a firm EPS-bead / foam core; doubles as a footrest or side seat.",
     "بوف دائري بقطر 500 مم وارتفاع 380 مم: حبل جوت طبيعي بسماكة حوالي 25 مم ملفوف ومخيط يدويًا حول حشوة متماسكة من الإسفنج وحبيبات الستايروفوم؛ يُستخدم مسندًا للقدمين أو مقعدًا جانبيًا.",
     seats=1)
proc("POF-MUD-STR-045", "pouf", "furniture", "STR", "Mud-cloth print cube pouf, 45 cm",
     "بوف مكعب بنقشة المَد كلوث (طين أفريقي)، 45 سم", "pouf_cube", {"S": 0.45, "H": 0.40},
     {"fabric": [MUD] + UPH}, {"fabric": MUD}, BO, LIV + ["master_bedroom", "children_bedroom"], "economy", 380, C(0.4),
     "Cube pouf 450 x 450 x 400 mm: printed cotton canvas cover with a hand-drawn mud-cloth motif (charcoal on ecru), self-piped edges, firm foam fill, zipped removable cover.",
     "بوف مكعب 450 × 450 × 400 مم: كسوة قماش قطني مطبوع بنقشة المَد كلوث المرسومة يدويًا (فحمي على بيج)، حواف بارزة من نفس القماش، حشوة إسفنج متماسك، وكسوة بسحاب قابلة للفك.",
     seats=1, mod="bedroom")
proc("CUS-FLR-STR-060", "floor_cushion", "textiles", "STR", "Tufted floor cushion, rust linen, 60 cm",
     "وسادة أرضية مزررة بقماش كتان صدئي، 60 سم", "floor_cushion", {"S": 0.6, "T": 0.16},
     {"fabric": UPH}, {"fabric": RST}, BO + ["modern_arabic"], LIV + ["majlis", "children_bedroom"], "economy", 260, C(0.3),
     "Floor cushion 600 x 600 x 160 mm: rust washed-linen cover, button-tufted, polyester-fibre and foam fill, carry handle.",
     "وسادة أرضية 600 × 600 × 160 مم: كسوة كتان مغسول بلون صدئي، مزررة، حشوة ألياف بوليستر وإسفنج، ومقبض للحمل.",
     seats=1, mod="arabic")

# ================================================================== TABLES / STORAGE
proc("STB-RTN-CRV-042", "side_table", "furniture", "CRV", "Woven seagrass drum side table, oak top, 42 cm",
     "طاولة جانبية أسطوانية من عشب البحر المنسوج بسطح بلوط، 42 سم", "side_table_rattan", {},
     {"rattan": WEAVE, "top": WOOD}, {"rattan": SEA, "top": OAK}, BO + ["warm_contemporary"], LIV + ["master_bedroom"], "economy", 480, C(0.3),
     "Side table diameter 420 mm (top 456 mm), height 500 mm: hand-woven seagrass over a waisted rattan-pole frame, removable solid-oak top 28 mm with a rounded edge.",
     "طاولة جانبية بقطر 420 مم (السطح 456 مم) وارتفاع 500 مم: عشب بحري منسوج يدويًا على إطار من أعواد الروطان بخصر ضيق، وسطح بلوط صلب قابل للفك بسماكة 28 مم بحافة مستديرة.")
proc("BKC-LDR-STR-062", "bookcase", "furniture", "STR", "Leaning ladder shelf, solid oak, 4 shelves, 180 cm",
     "رف سلّمي مائل من البلوط الصلب بأربعة رفوف، 180 سم", "ladder_shelf", {},
     {"wood": WOOD}, {"wood": OAK}, BO + ["scandinavian"], LIV + ["home_office", "master_bedroom"], "mid", 950, C(0.5),
     "Ladder shelf 620 x 420 x 1800 mm leaning against the wall: two round solid-oak rails 42 mm, four shelves getting shallower towards the top, each with a low back lip; anti-tip wall strap included.",
     "رف سلّمي 620 × 420 × 1800 مم يستند على الحائط: قائمان دائريان من البلوط الصلب بقطر 42 مم، أربعة رفوف يقل عمقها كلما ارتفعت، لكل رف حافة خلفية منخفضة؛ مع حزام تثبيت جداري مانع للانقلاب.",
     vgrain=["wood"])
proc("TVU-CAN-STR-160", "tv_unit", "furniture", "STR", "Oak media console with cane doors, 160 cm",
     "وحدة تلفزيون من البلوط بأبواب من شبك الكانا، 160 سم", "media_cane", {},
     {"body": WOOD, "frame": WOOD, "cane": [CAN], "handle": WOOD + [BRS]}, {"body": OAK, "frame": OAK, "cane": CAN, "handle": OAK}, BO + ["scandinavian", "warm_contemporary"], LIV + ["master_bedroom"], "mid", 2900, C(0.6),
     "Media console 1600 x 420 x 600 mm: oak-veneer case on tapered solid-oak legs (160 mm), four framed doors with natural Vienna cane panels (remote signals pass through), round oak knobs, two adjustable shelves, rear cable cut-outs.",
     "وحدة تلفزيون 1600 × 420 × 600 مم: هيكل بقشرة البلوط على أرجل بلوط صلب مستدقة (160 مم)، أربعة أبواب بإطارات وحشوات من شبك الكانا الطبيعي (تمر من خلالها إشارة الريموت)، مقابض بلوط دائرية، رفان قابلان للتعديل، وفتحات خلفية للأسلاك.")
proc("DEC-LDR-STR-046", "blanket_ladder", "decor", "STR", "Leaning blanket ladder with mud-cloth throw, 165 cm",
     "سلم بطانيات مائل مع بطانية بنقشة المَد كلوث، 165 سم", "blanket_ladder", {},
     {"wood": WOOD + [BMB], "fabric": [MUD] + UPH, "rope": [COT, JUT]}, {"wood": OAK, "fabric": MUD, "rope": COT}, BO + ["scandinavian"], LIV + ["master_bedroom"], "economy", 520, C(0.3),
     "Blanket ladder 460 x 255 x 1655 mm leaning on the wall: round solid-oak rails 36 mm and five rungs; shown with a 130 x 170 cm printed cotton throw with tied fringe folded over the middle rung.",
     "سلم بطانيات 460 × 255 × 1655 مم يستند على الحائط: قائمان دائريان من البلوط الصلب بقطر 36 مم وخمس درجات؛ معروض مع بطانية قطنية مطبوعة 130 × 170 سم بأطراف مهدبة مطوية على الدرجة الوسطى.",
     vgrain=["wood"])

# ================================================================== LIGHTING
proc("PND-RTN-CRV-050", "pendant", "lighting", "CRV", "Woven rattan dome pendant, 50 cm",
     "إضاءة معلقة قبة من الروطان المنسوج، 50 سم", "pendant_rattan_dome", {},
     {"rattan": WEAVE, "metal": [BLK, BRS], "bulb": [BLB]}, {"rattan": RTN, "metal": BLK, "bulb": BLB}, BO + ["warm_contemporary", "scandinavian"], LIV + ["dining", "master_bedroom"], "economy", 620, C(),
     "Pendant diameter 500 mm, shade height 300 mm, drop 800 mm (adjustable): hand-woven natural rattan dome, black steel cap and ceiling canopy, black braided cord, E27 LED 9 W 2700 K globe.",
     "إضاءة معلقة بقطر 500 مم وارتفاع غطاء 300 مم وتدلي 800 مم (قابل للتعديل): قبة روطان طبيعي منسوج يدويًا، غطاء علوي وقاعدة سقفية من الحديد الأسود، سلك مضفر أسود، لمبة E27 LED كروية بقدرة 9 واط و2700 كلفن.")
proc("PND-SEA-CRV-070", "pendant", "lighting", "CRV", "Wide seagrass hat pendant, jute-bound rim, 70 cm",
     "إضاءة معلقة عريضة من عشب البحر على شكل قبعة بحافة جوت، 70 سم", "pendant_seagrass", {},
     {"rattan": WEAVE, "rope": [JUT, COT], "metal": [BLK, BRS], "bulb": [BLB]}, {"rattan": SEA, "rope": JUT, "metal": BLK, "bulb": BLB}, BO, LIV + ["dining"], "economy", 690, C(),
     "Pendant diameter 700 mm, shade height 170 mm, drop 800 mm: hand-woven seagrass shallow cone, jute-wrapped rim, black steel cap, E27 LED 9 W 2700 K globe. Hang above a coffee or dining table.",
     "إضاءة معلقة بقطر 700 مم وارتفاع غطاء 170 مم وتدلي 800 مم: مخروط ضحل من عشب البحر المنسوج يدويًا، حافة ملفوفة بالجوت، غطاء علوي من الحديد الأسود، لمبة E27 LED كروية 9 واط و2700 كلفن. تُعلّق فوق طاولة القهوة أو الطعام.")
proc("TLP-TER-CRV-040", "table_lamp", "lighting", "CRV", "Terracotta gourd table lamp, rattan shade, 62 cm",
     "أباجورة طاولة بقاعدة فخارية على شكل قرعة وغطاء روطان، 62 سم", "lamp_terracotta", {},
     {"ceramic": [TER, CER], "metal": [BRS, BLK], "shade": WEAVE + [LIN], "bulb": [BLB]}, {"ceramic": TER, "metal": BRS, "shade": RTN, "bulb": BLB}, BO + ["modern_arabic"], LIV + ["master_bedroom"], "economy", 560, C(),
     "Table lamp diameter 400 mm (shade), height 620 mm: unglazed matt terracotta gourd base 280 mm, aged-brass neck, hand-woven rattan drum shade 400/320 x 240 mm, E27 LED 7 W 2700 K, in-line switch.",
     "أباجورة طاولة بقطر 400 مم (الغطاء) وارتفاع 620 مم: قاعدة فخار طبيعي غير مزجج على شكل قرعة 280 مم، رقبة نحاسية معتّقة، غطاء أسطواني من الروطان المنسوج 400/320 × 240 مم، لمبة E27 LED بقدرة 7 واط و2700 كلفن، ومفتاح على السلك.")
proc("FLP-TRI-STR-050", "floor_lamp", "lighting", "STR", "Oak tripod floor lamp, woven rattan shade, 162 cm",
     "أباجورة أرضية ثلاثية الأرجل من البلوط بغطاء روطان منسوج، 162 سم", "floor_lamp_tripod", {"H": 1.62, "shade_d": 0.50, "shade_h": 0.32},
     {"legs": WOOD, "metal": [BRS, BLK], "shade": WEAVE + [LIN], "bulb": [BLB]}, {"legs": OAK, "metal": BRS, "shade": SEA, "bulb": BLB}, BO + ["scandinavian"], LIV + ["master_bedroom"], "mid", 890, C(0.3),
     "Floor lamp diameter about 500 mm, height 1620 mm: three solid-oak legs on a brass hub, hand-woven seagrass drum shade 500 x 320 mm, E27 LED 12 W 2700 K, foot switch.",
     "أباجورة أرضية بقطر حوالي 500 مم وارتفاع 1620 مم: ثلاث أرجل من البلوط الصلب على وصلة نحاسية، غطاء أسطواني من عشب البحر المنسوج 500 × 320 مم، لمبة E27 LED بقدرة 12 واط و2700 كلفن، ومفتاح قدم.",
     mod="bedroom")
proc("WSC-RTN-CRV-030", "wall_sconce", "lighting", "CRV", "Rattan cone wall sconce, brass arm",
     "إضاءة جدارية بغطاء مخروطي من الروطان وذراع نحاسية", "sconce_rattan", {},
     {"metal": [BRS, BLK], "rattan": WEAVE, "bulb": [BLB]}, {"metal": BRS, "rattan": RTN, "bulb": BLB}, BO, LIV + ["master_bedroom"], "economy", 390, C(),
     "Wall sconce 300 x 360 x 245 mm (projection about 360 mm): aged-brass round backplate 120 mm and curved arm, hand-woven rattan cone shade 300 mm, E14 LED 4 W 2700 K. Mount with the backplate centre at about 1.7 m.",
     "إضاءة جدارية 300 × 360 × 245 مم (بروز حوالي 360 مم): قاعدة دائرية نحاسية معتّقة 120 مم وذراع منحنية، غطاء مخروطي من الروطان المنسوج 300 مم، لمبة E14 LED بقدرة 4 واط و2700 كلفن. تُركّب بحيث يكون مركز القاعدة على ارتفاع حوالي 1.7 م.")
proc("LNT-MRC-CRV-030", "lantern", "lighting", "CRV", "Pierced brass Moroccan floor lantern, 70 cm",
     "فانوس مغربي أرضي من النحاس المخرّم، 70 سم", "lantern_moroccan", {},
     {"metal": [BRS, BLK], "bulb": [BLB]}, {"metal": BRS, "bulb": BLB}, BO + ["modern_arabic"], LIV + ["majlis", "entrance"], "economy", 540, C(),
     "Floor lantern about 360 x 410 mm at the base, height 700 mm (body 300 mm across flats): hexagonal hand-pierced aged-brass body (star and dot piercing casts patterned light), domed top with ring, stepped base, battery LED pillar candle 2200 K.",
     "فانوس أرضي بقاعدة حوالي 360 × 410 مم وارتفاع 700 مم (الجسم 300 مم بين الأضلاع): جسم سداسي من النحاس المعتّق المخرّم يدويًا (تخريم نجمي ونقطي يعطي ظلالًا مزخرفة)، سقف قبّي بحلقة، قاعدة متدرجة، وشمعة LED بالبطارية بدرجة 2200 كلفن.")

# ================================================================== TEXTILES
proc("RUG-KLM-STR-300", "rug", "textiles", "STR", "Flatweave wool kilim rug, rust and indigo, 200 x 300",
     "سجادة كليم صوف منسوجة مسطحة، صدئي ونيلي، 200 × 300", "rug_plain", {"W": 2.0, "L": 3.0, "t": 0.006},
     {"fabric": [KLM]}, {"fabric": KLM}, BO + ["modern_arabic"], LIV + ["majlis", "dining"], "mid", 2600, C(),
     "Kilim 2000 x 3000 x 6 mm: hand-woven flatweave wool on cotton warp, rust field with stepped indigo and ochre lozenges and a zigzag border, reversible; anti-slip underlay recommended.",
     "سجادة كليم 2000 × 3000 × 6 مم: صوف منسوج يدويًا نسجًا مسطحًا على سدى قطني، أرضية صدئية بمعيّنات متدرجة نيلية ومغرية وإطار متعرج، تُستخدم على الوجهين؛ يُنصح بطبقة مانعة للانزلاق.",
     mod="bedroom")
proc("RUG-BNO-STR-230", "rug", "textiles", "STR", "Beni Ourain-style shaggy wool rug, 160 x 230",
     "سجادة صوف كثيفة الوبر بطراز بني ورين، 160 × 230", "rug_plain", {"W": 1.6, "L": 2.3, "t": 0.025},
     {"fabric": [BNO]}, {"fabric": BNO}, BO + ["scandinavian", "modern"], LIV + ["master_bedroom"], "mid", 2200, C(),
     "Rug 1600 x 2300 mm, pile 25 mm: hand-knotted undyed ivory wool with an irregular charcoal lattice of diamonds in the Beni Ourain manner.",
     "سجادة 1600 × 2300 مم بارتفاع وبر 25 مم: صوف عاجي غير مصبوغ معقود يدويًا بشبكة معيّنات فحمية غير منتظمة على طراز بني ورين.",
     mod="bedroom")
proc("RUG-JUT-CRV-120", "rug", "textiles", "CRV", "Round braided jute rug, 120 cm",
     "سجادة جوت مضفرة دائرية، 120 سم", "rug_round", {"Dm": 1.2, "t": 0.012},
     {"fabric": [JTR]}, {"fabric": JTR}, BO + ["warm_contemporary", "scandinavian"], LIV + ["entrance", "children_bedroom"], "economy", 420, C(),
     "Round rug diameter 1200 mm, 12 mm: hand-braided natural jute stitched in a spiral; for layering over a larger rug or under a reading chair.",
     "سجادة دائرية بقطر 1200 مم وسماكة 12 مم: جوت طبيعي مضفر يدويًا مخيط بشكل حلزوني؛ للاستخدام فوق سجادة أكبر أو تحت كرسي القراءة.",
     mod="bedroom")
proc("CUR-LIN-STR-140", "curtain", "textiles", "STR", "Rust linen ripple-fold curtain panel, 140 x 260",
     "ستارة كتان صدئية بطيات متموجة، 140 × 260", "curtain", {"W": 1.4, "H": 2.6},
     {"fabric": UPH}, {"fabric": RST}, BO + ["warm_contemporary"], LIV + ["master_bedroom"], "mid", 680, C(),
     "Curtain panel finished 1400 x 2600 mm: washed rust linen-blend (about 220 g/m2), unlined, ripple-fold tape for a ceiling track; price per panel, made to measure.",
     "ستارة بمقاس نهائي 1400 × 2600 مم: قماش كتان مغسول بلون صدئي (حوالي 220 غ/م²)، بدون بطانة، بشريط طيات متموجة لمجرى سقفي؛ السعر لكل ستارة، تفصيل حسب المقاس.",
     mod="drape")
proc("CUS-TSL-STR-048", "throw_cushion", "textiles", "STR", "Mud-cloth cushion with corner tassels, 48 cm",
     "وسادة بنقشة المَد كلوث مع شراشيب في الزوايا، 48 سم", "cushion_tassel", {},
     {"fabric": [MUD] + UPH, "rope": [COT, JUT]}, {"fabric": MUD, "rope": COT}, BO, LIV + ["master_bedroom"], "economy", 140, C(),
     "Cushion 480 x 480 mm with feather-blend pad: printed cotton canvas cover with mud-cloth motif, four ecru cotton tassels, hidden zip.",
     "وسادة 480 × 480 مم مع حشوة مخلوطة بالريش: كسوة قماش قطني مطبوع بنقشة المَد كلوث، أربعة شراشيب قطنية بيج، وسحاب مخفي.")
proc("THR-FRG-STR-050", "throw", "textiles", "STR", "Folded cotton throw with fringe, mustard, 130 x 170",
     "بطانية قطنية مطوية بأطراف مهدبة، خردلي، 130 × 170", "throw_folded", {},
     {"fabric": UPH, "rope": [COT, JUT]}, {"fabric": MUS, "rope": COT}, BO + ["scandinavian", "warm_contemporary"], LIV + ["master_bedroom"], "economy", 220, C(),
     "Throw 1300 x 1700 mm (shown folded to 500 x 340 mm): mustard waffle cotton with knotted fringe on the short ends; machine washable.",
     "بطانية 1300 × 1700 مم (معروضة مطوية 500 × 340 مم): قطن خردلي بنسيج وافل مع أطراف مهدبة معقودة في الطرفين القصيرين؛ قابلة للغسل في الغسالة.")

# ================================================================== DECOR
proc("ART-MCR-STR-060", "wall_art", "decor", "STR", "Macramé wall hanging on oak dowel, 72 x 78",
     "معلقة جدارية مكرميه على عصا بلوط، 72 × 78", "macrame", {},
     {"wood": WOOD, "rope": [COT, JUT]}, {"wood": OAK, "rope": COT}, BO, LIV + ["master_bedroom", "children_bedroom"], "economy", 260, C(),
     "Wall hanging 720 x 44 x 775 mm (dowel 720 mm, cords 600 mm wide): 5 mm natural cotton cord lark's-headed onto a solid-oak dowel, seven rows of square-knot net, V-cut fringe; hangs from one nail.",
     "معلقة جدارية 720 × 44 × 775 مم (العصا 720 مم والحبال بعرض 600 مم): حبل قطني طبيعي 5 مم معقود على عصا من البلوط الصلب، سبعة صفوف من شبكة العقد المربعة، وأطراف مقصوصة على شكل V؛ تُعلّق على مسمار واحد.")
proc("ART-BSK-CRV-080", "wall_art", "decor", "CRV", "Set of three woven seagrass wall baskets",
     "طقم ثلاث سلال جدارية من عشب البحر المنسوج", "wall_baskets", {},
     {"rattan": WEAVE, "rope": [JUT, COT]}, {"rattan": SEA, "rope": JUT}, BO, LIV + ["dining", "entrance"], "economy", 340, C(),
     "Wall cluster about 790 x 50 x 720 mm: three hand-woven seagrass plates diameter 440, 340 and 260 mm with jute-bound rims and back hanging loops.",
     "مجموعة جدارية بأبعاد حوالي 790 × 50 × 720 مم: ثلاثة أطباق من عشب البحر المنسوج يدويًا بأقطار 440 و340 و260 مم بحواف ملفوفة بالجوت وحلقات تعليق خلفية.")
proc("ART-BOH-STR-050", "wall_art", "decor", "STR", "Abstract arches and sun print, oak floater frame, 50 x 70",
     "لوحة تجريدية بأقواس وشمس بإطار بلوط عائم، 50 × 70", "canvas_framed", {"W": 0.5, "H": 0.7},
     {"panel": [BOH], "wood": WOOD}, {"panel": BOH, "wood": OAK}, BO + ["warm_contemporary"], LIV + ["master_bedroom", "children_bedroom"], "economy", 380, C(),
     "Art print on stretched canvas 500 x 700 mm in a solid-oak floater frame (frame depth 45 mm): nested terracotta, ochre and sage arches under a rising sun; original artwork owned by the library.",
     "لوحة مطبوعة على قماش مشدود 500 × 700 مم في إطار عائم من البلوط الصلب (عمق 45 مم): أقواس متداخلة بألوان الطين والمغرة والمريمية تحت شمس مشرقة؛ تصميم أصلي مملوك للمكتبة.",
     mod="bedroom")
proc("MIR-SUN-CRV-090", "mirror", "decor", "CRV", "Rattan sunburst wall mirror, 90 cm",
     "مرآة جدارية على شكل شمس من الروطان، 90 سم", "mirror_sunburst", {},
     {"mirror": [MIR], "rattan": WEAVE, "wood": WOOD}, {"mirror": MIR, "rattan": RTN, "wood": OAK}, BO, LIV + ["entrance", "master_bedroom"], "economy", 590, C(),
     "Wall mirror diameter about 890 mm, depth 40 mm: round mirror 400 mm in a rattan-wrapped ring, 28 alternating long and short rattan rays on a backing disc, D-ring hanger.",
     "مرآة جدارية بقطر حوالي 890 مم وعمق 40 مم: مرآة دائرية 400 مم في حلقة ملفوفة بالروطان، 28 شعاعًا من الروطان بأطوال متناوبة على قرص خلفي، وحلقة تعليق.")
proc("BSK-BLY-CRV-044", "basket", "decor", "CRV", "Pair of seagrass belly baskets with handles",
     "زوج سلال من عشب البحر بأيدٍ جانبية", "baskets_belly", {},
     {"rattan": WEAVE, "rope": [JUT, COT]}, {"rattan": SEA, "rope": JUT}, BO + ["scandinavian"], LIV + ["children_bedroom", "master_bedroom"], "economy", 290, C(),
     "Two baskets diameter 440 / 340 mm, height 420 / 300 mm (set footprint about 885 x 465 mm): hand-woven seagrass with turned-down cuffs and jute rope handles; for throws, plants (with liner) or toys.",
     "سلتان بقطر 440 / 340 مم وارتفاع 420 / 300 مم (أثر المجموعة حوالي 885 × 465 مم): عشب بحري منسوج يدويًا بحواف مقلوبة وأيدٍ من حبل الجوت؛ للبطانيات أو النباتات (مع بطانة) أو الألعاب.")
proc("VAS-TER-CRV-045", "vase", "decor", "CRV", "Set of three terracotta vessels",
     "طقم ثلاث أوانٍ فخارية", "vases_terracotta", {},
     {"ceramic": [TER, CER]}, {"ceramic": TER}, BO + ["modern_arabic", "warm_contemporary"], LIV + ["majlis", "dining"], "economy", 320, C(),
     "Three unglazed terracotta vessels: bottle 200 x 450 mm, round jar 260 x 260 mm and bud vase 140 x 160 mm (set about 590 x 280 mm); waxed inside, for dried stems.",
     "ثلاث أوانٍ من الفخار غير المزجج: زجاجة 200 × 450 مم، جرة دائرية 260 × 260 مم، ومزهرية صغيرة 140 × 160 مم (أثر الطقم حوالي 590 × 280 مم)؛ مشمعة من الداخل، للنباتات المجففة.")
proc("DEC-BED-STR-095", "decor_object", "decor", "STR", "Wooden bead garland with jute tassels, 95 cm",
     "عقد خرز خشبي بشراشيب جوت، 95 سم", "bead_garland", {},
     {"wood": WOOD, "rope": [JUT, COT]}, {"wood": OAK, "rope": JUT}, BO + ["scandinavian"], LIV + ["children_bedroom", "dining"], "economy", 85, C(),
     "Garland about 900 x 220 mm as laid (cord length about 950 mm): about 40 natural wood beads 18-24 mm on jute cord, jute tassels at both ends; styled on a coffee table or tray.",
     "عقد بأبعاد حوالي 900 × 220 مم كما هو موضوع (طول الحبل حوالي 950 مم): حوالي 40 خرزة خشب طبيعي 18-24 مم على حبل جوت، مع شراشيب جوت في الطرفين؛ يُنسق على طاولة القهوة أو صينية.")
proc("BWL-MNG-CRV-040", "bowl", "decor", "CRV", "Hand-turned mango-wood bowl, 40 cm",
     "وعاء من خشب المانجو مخروط يدويًا، 40 سم", "bowl_wood", {},
     {"wood": WOOD}, {"wood": WAL}, BO + ["warm_contemporary", "modern_arabic"], LIV + ["dining", "entrance"], "economy", 240, C(),
     "Bowl diameter 400 mm, height 130 mm: hand-turned solid mango wood on a low foot, food-safe oil finish (shown with walnut-tone material).",
     "وعاء بقطر 400 مم وارتفاع 130 مم: خشب مانجو صلب مخروط يدويًا على قاعدة منخفضة، بتشطيب زيتي آمن للطعام (معروض بخامة بلون الجوز).")

# ================================================================== Poly Haven (CC0)
ph("CTB-PNT-STR-123", "coffee_table", "furniture", "STR", "Carved black-lacquer coffee table with drawer, 123 cm", "طاولة قهوة منحوتة بلاكيه أسود مع درج، 123 سم",
   "CoffeeTable_01", single("wood"), {"wood": O}, BO + ["warm_contemporary"], LIV + ["majlis"], "mid", 1900, C(0.45, 0.45),
   "Coffee table about 1232 x 778 x 420 mm: solid wood in black lacquer with an inset top, one drawer, carved apron and cabriole legs. Source model uniformly scaled x0.8 from its modelled size.",
   "طاولة قهوة بأبعاد حوالي 1232 × 778 × 420 مم: خشب صلب بلاكيه أسود بسطح غائر ودرج واحد وإطار منحوت وأرجل مقوسة. النموذج المصدر مُصغّر بنسبة 0.8.",
   extra={"scale": 0.8})
ph("CTB-TRK-CLS-077", "coffee_table", "furniture", "CLS", "Iron-banded wooden trunk coffee table, 77 cm", "صندوق خشبي بأحزمة حديدية كطاولة قهوة، 77 سم",
   "treasure_chest", {"method": "objects", "objects": {"treasure_chest_bottom": "wood", "treasure_chest_lid": "wood", "treasure_chest_handle_left": "metal",
                                                    "treasure_chest_handle_right": "metal", "treasure_chest_lock": "metal"}, "rest_slot": "wood"},
   {"wood": O, "metal": O}, BO + ["modern_arabic"], LIV + ["majlis", "master_bedroom"], "mid", 1600, C(0.45, 0.1),
   "Storage trunk about 768 x 418 x 494 mm used as a coffee table or bed-end chest: aged pine with iron bands, side handles and hasp, hinged lid. Source model uniformly scaled x0.8 from its modelled size.",
   "صندوق تخزين بأبعاد حوالي 768 × 418 × 494 مم يُستخدم كطاولة قهوة أو صندوق عند نهاية السرير: خشب صنوبر معتّق بأحزمة حديدية ومقابض جانبية وقفل، بغطاء بمفصلات. النموذج المصدر مُصغّر بنسبة 0.8.",
   extra={"scale": 0.8})
ph("DBD-VIN-CLS-197", "daybed", "furniture", "CLS", "Vintage wooden daybed with woven back, mattress and cushions, 197 cm", "سرير نهاري (ديفان) خشبي عتيق بظهر منسوج ومرتبة ووسائد، 197 سم",
   "vintage_day_bed", single("body"), {"body": O}, BO + ["modern_arabic"], LIV + ["majlis", "master_bedroom"], "premium", 5200, C(0.8),
   "Daybed about 1972 x 854 x 1127 mm (dimensions as modelled): weathered wooden frame on tapered legs with a woven-rattan back and end panel, mattress for a 190 x 80 cm sleeping area, floral and plain cushions.",
   "سرير نهاري بأبعاد حوالي 1972 × 854 × 1127 مم (حسب النموذج): إطار خشبي معتّق على أرجل مستدقة بظهر وجانب من الروطان المنسوج، مرتبة لمساحة نوم 190 × 80 سم، ووسائد مزهرة وسادة.")
ph("CAB-PNT-CLS-120", "storage_cabinet", "furniture", "CLS", "Distressed white painted cabinet, two doors and drawers, 120 cm", "خزانة بطلاء أبيض معتّق ببابين ودرجين، 120 سم",
   "painted_wooden_cabinet", single("body"), {"body": O}, BO, LIV + ["dining", "entrance"], "premium", 3800, C(0.7),
   "Cabinet about 1195 x 616 x 1181 mm (dimensions as modelled): solid wood in chipped white paint over a dark base coat, stained top, two drawers with cup pulls over two panelled doors, shaped plinth.",
   "خزانة بأبعاد حوالي 1195 × 616 × 1181 مم (حسب النموذج): خشب صلب بطلاء أبيض متقشر فوق طبقة داكنة وسطح مصبوغ، درجان بمقابض صدفية فوق بابين بحشوات، وقاعدة مشكلة.")
ph("BEN-PNT-CLS-117", "bench", "furniture", "CLS", "Red-painted primitive bench with back and shelf, 117 cm", "بنش ريفي مطلي بالأحمر بظهر ورف، 117 سم",
   "painted_wooden_bench", single("wood"), {"wood": O}, BO, LIV + ["entrance", "dining"], "mid", 1700, C(0.5),
   "Bench about 1165 x 497 x 889 mm (dimensions as modelled): solid wood bench with a back rail, scrolled sides and a lower shelf, worn barn-red paint; add seat cushions.",
   "بنش بأبعاد حوالي 1165 × 497 × 889 مم (حسب النموذج): خشب صلب بظهر وجوانب ملفوفة ورف سفلي، بطلاء أحمر ريفي باهت؛ يُضاف له وسائد للجلوس.")
ph("STL-PNT-CLS-038", "stool", "furniture", "CLS", "Distressed painted wooden stool, 58 cm", "مقعد خشبي صغير بطلاء معتّق، 58 سم",
   "painted_wooden_stool", single("wood"), {"wood": O}, BO, LIV + ["children_bedroom", "entrance"], "economy", 450, C(0.3),
   "Stool about 384 x 406 x 578 mm (dimensions as modelled): solid wood with stretchers, chipped grey-white paint over raw wood; also a plant stand.",
   "مقعد بأبعاد حوالي 384 × 406 × 578 مم (حسب النموذج): خشب صلب بعوارض، بطلاء رمادي أبيض متقشر فوق الخشب الخام؛ يصلح أيضًا حاملًا للنباتات.")
ph("SHF-PNT-CLS-051", "wall_shelf", "furniture", "CLS", "Red-painted primitive wall shelf, 51 cm", "رف جداري ريفي مطلي بالأحمر، 51 سم",
   "painted_wooden_shelves", single("wood"), {"wood": O}, BO, LIV + ["dining", "children_bedroom"], "economy", 650, C(),
   "Wall shelf unit about 512 x 367 x 1125 mm (dimensions as modelled): solid wood with a tall shaped back and hanging hole, curved shelves and a lower bin, worn red paint; fix to the wall or stand on a console.",
   "وحدة رفوف جدارية بأبعاد حوالي 512 × 367 × 1125 مم (حسب النموذج): خشب صلب بظهر طويل مشكل وفتحة تعليق، رفوف منحنية وصندوق سفلي، بطلاء أحمر باهت؛ يُثبت على الحائط أو يوضع على كونسول.")
ph("STB-LAC-CRV-060", "side_table", "furniture", "CRV", "Ming-style dark wood stool / side table, 60 cm", "مقعد بطراز مينغ من الخشب الداكن / طاولة جانبية، 60 سم",
   "chinese_stool", single("wood"), {"wood": O}, BO, LIV + ["master_bedroom", "majlis"], "mid", 980, C(0.3),
   "Square stool about 600 x 507 x 631 mm (dimensions as modelled): dark-stained hardwood in the Ming manner, waisted top, round legs with shaped stretchers; used as a side table or occasional seat.",
   "مقعد مربع بأبعاد حوالي 600 × 507 × 631 مم (حسب النموذج): خشب صلب مصبوغ داكن بطراز مينغ، سطح بخصر، أرجل دائرية بعوارض مشكلة؛ يُستخدم كطاولة جانبية أو مقعد إضافي.")
ph("LNT-WOD-CRV-022", "lantern", "lighting", "CRV", "Wooden candle lantern with glass panes, 52 cm", "فانوس خشبي للشموع بألواح زجاجية، 52 سم",
   "wooden_lantern_01", {"method": "materials", "map": {"wooden_lantern_01": "wood", "wooden_lantern_01_glass": "glass"}},
   {"wood": O, "glass": O + [GLS]}, BO + ["scandinavian"], LIV + ["entrance", "dining"], "economy", 280, C(),
   "Lantern about 222 x 235 x 530 mm (dimensions as modelled): weathered wood frame with glass panes, hinged door and rope-style handle; for a pillar candle or battery LED candle.",
   "فانوس بأبعاد حوالي 222 × 235 × 530 مم (حسب النموذج): إطار خشبي معتّق بألواح زجاجية، باب بمفصلات ومقبض؛ لشمعة عمودية أو شمعة LED بالبطارية.",
   extra={"slot_materials": {"glass": GLS}})
ph("DEC-SUI-CLS-080", "decor_object", "decor", "CLS", "Pair of vintage green leather suitcases", "زوج حقائب سفر جلدية عتيقة خضراء",
   "vintage_suitcase", {"method": "objects", "objects": {"vintage_suitcase_01_clasp": "metal", "vintage_suitcase_02_clasp": "metal"}, "rest_slot": "body"}, {"body": O, "metal": O}, BO, LIV + ["master_bedroom", "entrance"], "economy", 650, C(),
   "Two vintage-style suitcases standing side by side, set about 1608 x 239 x 568 mm (each about 800 x 240 x 570 mm, dimensions as modelled): olive-green leather-look case with metal clasps and leather handle; decor or storage.",
   "حقيبتا سفر بطراز عتيق متجاورتان، أبعاد المجموعة حوالي 1608 × 239 × 568 مم (كل منهما حوالي 800 × 240 × 570 مم، حسب النموذج): مظهر جلدي زيتوني مع مشابك معدنية ومقبض جلدي؛ للديكور أو التخزين.")

json.dump({"batch": "07-living-bohemian",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (IKEA KSA, H&M Home, Zara Home, Home Centre, local rattan and carpet shops), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_07_living_boho.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
