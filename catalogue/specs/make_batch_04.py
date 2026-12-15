"""Writes batch_04_dining_office_modern.json (dining room + home office, modern, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_04.py"""
import json, os

WAL, OAK, LIN, TER, LEA = "MAT-WOD-WAL-066", "MAT-WOD-OAK-068", "MAT-FAB-LIN-066", "MAT-FAB-TER-085", "MAT-LEA-TAN-029"
BRS, BLK, TRV, CER, PLS = "MAT-MET-BRS-007", "MAT-MET-BLK-046", "MAT-STN-TRV-009", "MAT-CER-WHT-001", "MAT-PLS-LIM-001"
GLS, OPL, BLB = "MAT-GLS-CLR-001", "MAT-GLS-OPL-001", "MAT-LGT-BLB-001"
OAT, WHT, MIR = "MAT-FAB-OAT-066", "MAT-FAB-WHT-066", "MAT-GLS-MIR-001"
CHR, LBK, MRB = "MAT-FAB-CHR-066", "MAT-LEA-BLK-029", "MAT-STN-MRB-014"
HRB, WR2 = "MAT-TEX-HRB-001", "MAT-TEX-WRG-002"
M = ["modern"]
DIN, OFF = ["dining"], ["home_office"]
O = ["original"]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, vgrain=None, mod="dining_office"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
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

# ================================================================== DINING: tables
proc("DTB-REC-STR-200", "dining_table", "furniture", "STR", "Oak dining table on black steel sled frames, 200 x 100",
     "طاولة طعام من البلوط على قاعدتين من الحديد الأسود، 200 × 100", "dining_table_sled", {},
     {"top": [OAK, WAL], "metal": [BLK, BRS]}, {"top": OAK, "metal": BLK}, M + ["scandinavian"], DIN, "premium", 5200, C(0.9, 0.9, 0.9, 0.9),
     "Dining table 2000 x 1000 x 750 mm, seats 6-8: 35 mm solid-oak top with softened edges, two closed sled frames in 60 x 20 mm black powder-coated steel, centre rail.",
     "طاولة طعام 2000 × 1000 × 750 مم لستة إلى ثمانية أشخاص: سطح من خشب البلوط الصلب بسماكة 35 مم بحواف ناعمة، وقاعدتان مغلقتان من الحديد المطلي بالبودرة الأسود 60 × 20 مم مع عارضة وسطية.")
proc("DTB-OVL-CRV-240", "dining_table", "furniture", "CRV", "Racetrack walnut dining table, twin pedestals, 240 x 110",
     "طاولة طعام بيضاوية من الجوز على قاعدتين، 240 × 110", "dining_table_oval", {},
     {"top": [WAL, OAK, MRB], "base": [WAL, OAK, BLK]}, {"top": WAL, "base": WAL}, M + ["modern_classic", "warm_contemporary"], DIN + ["majlis"], "luxury", 9500, C(0.9, 0.9, 0.9, 0.9),
     "Dining table 2400 x 1100 x 750 mm, seats 8-10: racetrack (stadium) top in walnut veneer 40 mm, two turned oval walnut pedestals on flared feet, leaving the ends free for chairs.",
     "طاولة طعام 2400 × 1100 × 750 مم لثمانية إلى عشرة أشخاص: سطح بيضاوي بقشرة الجوز بسماكة 40 مم على قاعدتين بيضاويتين مخروطتين من الجوز، مع مساحة حرة للكراسي عند الطرفين.")
proc("DTB-RND-CRV-120", "dining_table", "furniture", "CRV", "Round marble dining table, fluted oak pedestal, 120 cm",
     "طاولة طعام دائرية بسطح رخام وقاعدة مضلعة من البلوط، 120 سم", "dining_table_round", {},
     {"top": [MRB, TRV, OAK], "base": [OAK, WAL]}, {"top": MRB, "base": OAK}, M + ["warm_contemporary", "modern_classic"], DIN, "premium", 6800, C(0.9, 0.9, 0.9, 0.9),
     "Round dining table, diameter 1200 mm, height 750 mm, seats 4-5: 30 mm polished crema-marble top, 400 mm fluted solid-oak column on a round plinth.",
     "طاولة طعام دائرية بقطر 1200 مم وارتفاع 750 مم لأربعة إلى خمسة أشخاص: سطح من رخام الكريما المصقول بسماكة 30 مم، وعمود مضلع من البلوط الصلب بقطر 400 مم على قاعدة دائرية.", vgrain=["base"])

# ================================================================== DINING: seating
proc("DCH-UPH-STR-048", "dining_chair", "furniture", "STR", "Upholstered dining chair, oak legs",
     "كرسي طعام منجد بأرجل من البلوط", "dining_chair_upholstered", {},
     {"fabric": [OAT, CHR, TER, LEA], "legs": [OAK, WAL, BLK]}, {"fabric": OAT, "legs": OAK}, M + ["scandinavian", "warm_contemporary"], DIN, "mid", 950, C(0.6),
     "Dining chair 490 x 590 x 870 mm, seat height 480 mm: welted upholstered seat and padded back, solid-oak tapered legs with raked rear legs.",
     "كرسي طعام 490 × 590 × 870 مم بارتفاع جلوس 480 مم: مقعد منجد بحواف بارزة وظهر مبطن، وأرجل مستدقة من البلوط الصلب مع ميل للأرجل الخلفية.", seats=1)
proc("DCH-TUB-CRV-058", "dining_chair", "furniture", "CRV", "Tub dining armchair, curved upholstered back",
     "كرسي طعام بذراعين وظهر منجد منحني", "dining_armchair_tub", {},
     {"fabric": [OAT, CHR, TER, LBK], "legs": [OAK, WAL, BRS]}, {"fabric": CHR, "legs": WAL}, M + ["modern_classic", "warm_contemporary"], DIN + ["home_office"], "mid", 1450, C(0.6),
     "Dining armchair 580 x 540 x 780 mm, seat height 480 mm, arm height 660 mm (clears a 750 mm table apron): one continuous curved upholstered back-and-arm shell, welted seat, turned solid-walnut legs.",
     "كرسي طعام بذراعين 580 × 540 × 780 مم بارتفاع جلوس 480 مم وارتفاع ذراع 660 مم (يدخل تحت طاولة 750 مم): ظهر وذراعان في قطعة منجدة منحنية واحدة، مقعد بحواف بارزة، وأرجل مخروطة من الجوز الصلب.", seats=1)
proc("DCH-WOD-CRV-047", "dining_chair", "furniture", "CRV", "Solid oak dining chair, curved back rail",
     "كرسي طعام من البلوط الصلب بظهر منحني", "dining_chair_wood", {},
     {"wood": [OAK, WAL]}, {"wood": OAK}, M + ["scandinavian"], DIN + ["home_office"], "mid", 780, C(0.6),
     "Dining chair 470 x 500 x 760 mm, seat height 460 mm: solid-oak shaped seat, splayed round tapered legs with stretchers, steam-bent curved back rail on two spindles.",
     "كرسي طعام 470 × 500 × 760 مم بارتفاع جلوس 460 مم: مقعد من البلوط الصلب، أرجل دائرية مستدقة مائلة مع عوارض، وظهر منحني بالبخار على عمودين.", seats=1)
proc("BEN-DIN-STR-160", "bench", "furniture", "STR", "Solid oak dining bench, 160 cm",
     "مقعد طعام طويل من البلوط الصلب 160 سم", "dining_bench", {},
     {"wood": [OAK, WAL]}, {"wood": OAK}, M + ["scandinavian"], DIN + ["entrance"], "mid", 1600, C(0.6),
     "Dining bench 1600 x 380 x 450 mm, seats 2-3: 40 mm solid-oak top on two slab ends joined by a through stretcher.",
     "مقعد طعام 1600 × 380 × 450 مم لشخصين إلى ثلاثة: سطح من البلوط الصلب بسماكة 40 مم على جانبين مصمتين متصلين بعارضة.", seats=3)

# ================================================================== DINING: storage
proc("SBD-4DR-STR-200", "sideboard", "furniture", "STR", "Walnut sideboard, four doors, black steel base, 200 cm",
     "بوفيه من الجوز بأربعة أبواب وقاعدة حديد أسود 200 سم", "sideboard_doors", {},
     {"body": [WAL, OAK], "door": [WAL, OAK], "handle": [BLK, BRS], "metal": [BLK, BRS]},
     {"body": WAL, "door": WAL, "handle": BLK, "metal": BLK}, M, DIN + ["living"], "premium", 5400, C(0.9),
     "Sideboard 2000 x 480 x 780 mm (case depth 450 mm): walnut-veneer case and four soft-close doors with adjustable shelves inside, slim black steel bar pulls, black powder-coated steel frame base 160 mm.",
     "بوفيه 2000 × 480 × 780 مم (عمق الجسم 450 مم): جسم وأربعة أبواب بإغلاق هادئ بقشرة الجوز مع رفوف داخلية قابلة للتعديل، مقابض رفيعة من الحديد الأسود، وقاعدة من الحديد المطلي الأسود بارتفاع 160 مم.", vgrain=["door"])
proc("SBD-FLT-CRV-180", "sideboard", "furniture", "CRV", "Rounded oak sideboard, fluted doors, travertine top, 180 cm",
     "بوفيه من البلوط بأطراف دائرية وأبواب مضلعة وسطح ترافرتين 180 سم", "sideboard_rounded", {},
     {"body": [OAK, WAL], "door": [OAK, WAL], "top": [TRV, MRB, OAK]},
     {"body": OAK, "door": OAK, "top": TRV}, M + ["warm_contemporary"], DIN + ["living", "entrance"], "luxury", 6200, C(0.9),
     "Sideboard 1810 x 480 x 800 mm: oak-veneer case with half-round ends, three push-open doors with vertically fluted solid-oak fronts, 30 mm honed travertine top, recessed plinth.",
     "بوفيه 1810 × 480 × 800 مم: جسم بقشرة البلوط بأطراف نصف دائرية، ثلاثة أبواب تفتح بالضغط بواجهات مضلعة من البلوط الصلب، سطح ترافرتين مطفي 30 مم، وقاعدة غائرة.", vgrain=["door"])
proc("CAB-DSP-STR-100", "display_cabinet", "furniture", "STR", "Glass display cabinet, black steel frame, 100 x 190",
     "دولاب عرض زجاجي بإطار حديد أسود 100 × 190", "display_cabinet", {},
     {"metal": [BLK, BRS], "glass": [GLS], "wood": [OAK, WAL]}, {"metal": BLK, "glass": GLS, "wood": OAK}, M, DIN + ["living", "home_office"], "premium", 3900, C(0.9),
     "Display cabinet 1000 x 440 x 1900 mm (incl. pulls): 20 mm black steel frame, tempered glass sides, back and two hinged doors, four oak shelves, oak plinth.",
     "دولاب عرض 1000 × 440 × 1900 مم (مع المقابض): إطار من الحديد الأسود 20 مم، جوانب وظهر وبابان من الزجاج المقسى، أربعة رفوف من البلوط، وقاعدة من البلوط.")
proc("TRL-SRV-STR-072", "serving_trolley", "furniture", "STR", "Tea and serving trolley, brass frame, oak trays",
     "عربة تقديم شاي بإطار نحاسي وصواني من البلوط", "serving_trolley", {},
     {"top": [OAK, WAL, TRV], "metal": [BRS, BLK]}, {"top": OAK, "metal": BRS}, M + ["modern_arabic", "warm_contemporary"], DIN + ["majlis", "living"], "mid", 1250, C(0.5),
     "Serving trolley 780 x 400 x 790 mm (690 mm without the handle): two removable oak trays with raised rims, 18 mm aged-brass tube frame, push handle, four soft castors (two braking).",
     "عربة تقديم 780 × 400 × 790 مم (690 مم بدون المقبض): صينيتان من البلوط قابلتان للإزالة بحواف مرتفعة، إطار من أنابيب النحاس المعتق 18 مم، مقبض دفع، وأربع عجلات ناعمة (اثنتان بفرامل).")

# ================================================================== OFFICE: desks + storage
proc("DSK-WRT-STR-140", "desk", "furniture", "STR", "Oak writing desk, black steel legs, 140 x 70",
     "مكتب كتابة من البلوط بأرجل حديد أسود 140 × 70", "desk_writing", {},
     {"top": [OAK, WAL], "drawer": [OAK, WAL], "metal": [BLK, BRS]}, {"top": OAK, "drawer": OAK, "metal": BLK}, M + ["scandinavian"], OFF + ["children_bedroom", "master_bedroom"], "mid", 2400, C(0.9),
     "Writing desk 1400 x 700 x 750 mm: 30 mm oak-veneer top, slim apron with one push-open drawer, tapered square black steel legs.",
     "مكتب كتابة 1400 × 700 × 750 مم: سطح بقشرة البلوط 30 مم، درج واحد يفتح بالضغط، وأرجل مربعة مستدقة من الحديد الأسود.")
proc("DSK-EXE-STR-180", "desk", "furniture", "STR", "Walnut executive desk with three-drawer pedestal, 180 x 85",
     "مكتب تنفيذي من الجوز بوحدة ثلاثة أدراج 180 × 85", "desk_executive", {},
     {"body": [WAL, OAK], "drawer": [WAL, OAK], "handle": [BLK, BRS]}, {"body": WAL, "drawer": WAL, "handle": BLK}, M + ["modern_classic"], OFF, "luxury", 6500, C(1.0),
     "Executive desk 1800 x 850 x 750 mm: 40 mm walnut-veneer top, right-hand pedestal with three soft-close drawers (bottom drawer takes A4 files), panel leg on the left, modesty panel, black steel pulls.",
     "مكتب تنفيذي 1800 × 850 × 750 مم: سطح بقشرة الجوز 40 مم، وحدة أدراج يمنى بثلاثة أدراج بإغلاق هادئ (الدرج السفلي لملفات A4)، رجل جانبية مصمتة يسارًا، لوح أمامي، ومقابض من الحديد الأسود.")
proc("PED-3DR-STR-040", "drawer_pedestal", "furniture", "STR", "Mobile drawer pedestal, oak, three drawers",
     "وحدة أدراج متحركة من البلوط بثلاثة أدراج", "drawer_pedestal", {},
     {"body": [OAK, WAL], "drawer": [OAK, WAL], "handle": [BLK, BRS], "metal": [BLK]}, {"body": OAK, "drawer": OAK, "handle": BLK, "metal": BLK}, M, OFF, "mid", 1100, C(0.5),
     "Mobile pedestal 400 x 530 x 600 mm (incl. pulls): oak-veneer case, pencil drawer and two drawers (bottom takes A4 files), black pulls, four castors; fits under a 750 mm desk.",
     "وحدة أدراج متحركة 400 × 530 × 600 مم (مع المقابض): جسم بقشرة البلوط، درج أقلام ودرجان (السفلي لملفات A4)، مقابض سوداء، وأربع عجلات؛ تدخل تحت مكتب بارتفاع 750 مم.")
proc("BKC-OPN-STR-090", "bookcase", "furniture", "STR", "Open oak bookcase, 90 x 200",
     "مكتبة مفتوحة من البلوط 90 × 200", "bookcase_open", {},
     {"wood": [OAK, WAL], "metal": [BLK, OAK]}, {"wood": OAK, "metal": BLK}, M + ["scandinavian"], OFF + ["living", "children_bedroom"], "mid", 1900, C(0.6),
     "Bookcase 900 x 350 x 2000 mm: 25 mm solid-oak sides, top and five shelves, black powder-coated steel back panel, recessed plinth; wall fixing included.",
     "مكتبة 900 × 350 × 2000 مم: جوانب وسطح وخمسة رفوف من البلوط الصلب 25 مم، ظهر من الحديد المطلي الأسود، وقاعدة غائرة؛ مع تثبيت جداري.")
proc("CRD-SLD-STR-160", "credenza", "furniture", "STR", "Low office credenza, sliding doors, 160 cm",
     "خزانة مكتبية منخفضة بأبواب منزلقة 160 سم", "credenza_low", {},
     {"body": [OAK, WAL], "door": [OAK, WAL], "metal": [BLK]}, {"body": OAK, "door": WAL, "metal": BLK}, M, OFF + ["living", "dining"], "premium", 3600, C(0.7),
     "Credenza 1600 x 460 x 650 mm: oak-veneer case, two walnut sliding doors with recessed grips, adjustable shelves, black steel plinth 80 mm.",
     "خزانة 1600 × 460 × 650 مم: جسم بقشرة البلوط، بابان منزلقان بقشرة الجوز بمقابض غائرة، رفوف قابلة للتعديل، وقاعدة من الحديد الأسود 80 مم.", vgrain=["door"])
proc("SHF-BRK-STR-120", "wall_shelf", "furniture", "STR", "Two-tier oak wall shelf on black brackets, 120 cm",
     "رف جداري من البلوط بطبقتين على حوامل سوداء 120 سم", "wall_shelf_bracket", {},
     {"wood": [OAK, WAL], "metal": [BLK, BRS]}, {"wood": OAK, "metal": BLK}, M + ["scandinavian"], OFF + ["dining", "children_bedroom"], "economy", 650, C(),
     "Wall shelving 1200 x 250 x 500 mm (bracket bottom to top board), two 30 mm solid-oak boards 350 mm apart on six black steel L-brackets; load 20 kg per board on masonry.",
     "رفوف جدارية 1200 × 250 × 500 مم: لوحان من البلوط الصلب 30 مم بينهما 350 مم على ستة حوامل حديد سوداء؛ حمولة 20 كجم لكل لوح على جدار بناء.")

# ================================================================== OFFICE: seating
proc("OCH-TSK-CRV-066", "office_chair", "furniture", "CRV", "Ergonomic task chair, charcoal upholstery",
     "كرسي مكتب مريح بتنجيد فحمي", "task_chair", {},
     {"fabric": [CHR, OAT, TER], "metal": [BLK]}, {"fabric": CHR, "metal": BLK}, M, OFF + ["children_bedroom"], "mid", 1800, C(0.7),
     "Task chair 610 x 680 x 910 mm, seat height 490 mm (gas lift 420-530 mm): upholstered seat on a black shell, curved upholstered back on a steel spine, padded loop armrests, five-star black aluminium base with twin-wheel castors.",
     "كرسي مكتب 610 × 680 × 910 مم بارتفاع جلوس 490 مم (رافعة غاز 420-530 مم): مقعد منجد على هيكل أسود، ظهر منحني منجد على عمود فولاذي، مساند ذراع مبطنة، وقاعدة خماسية من الألمنيوم الأسود بعجلات مزدوجة.", seats=1)
proc("OCH-EXE-CRV-068", "office_chair", "furniture", "CRV", "High-back executive chair, channel-stitched leather",
     "كرسي تنفيذي بظهر عالٍ من الجلد بخياطة طولية", "executive_chair", {},
     {"leather": [LBK, LEA], "metal": [BLK, BRS]}, {"leather": LBK, "metal": BLK}, M + ["modern_classic"], OFF, "premium", 3200, C(0.8),
     "Executive chair 680 x 710 x 1200 mm, seat height 500 mm: channel-stitched full-grain leather seat and reclined high back, leather arm pads on steel loop arms, tilt mechanism, five-star base with castors.",
     "كرسي تنفيذي 680 × 710 × 1200 مم بارتفاع جلوس 500 مم: مقعد وظهر عالٍ مائل من الجلد الطبيعي بخياطة طولية، مساند ذراع جلدية على أذرع فولاذية، آلية إمالة، وقاعدة خماسية بعجلات.", seats=1)

# ================================================================== LIGHTING
proc("PND-LIN-STR-150", "pendant", "lighting", "STR", "Linear LED pendant, black, 150 cm",
     "إضاءة معلقة خطية LED سوداء 150 سم", "pendant_linear", {},
     {"metal": [BLK, BRS], "glass": [OPL]}, {"metal": BLK, "glass": OPL}, M, DIN + ["home_office"], "mid", 1500, C(),
     "Linear pendant 1500 x 50 x 60 mm (overall height 1060 mm with cables and canopies), 40 W LED 3000 K, dimmable, opal diffuser; black aluminium profile on two 1.0 m adjustable steel cables (cable drop 1.0 m). For tables 1.8-2.4 m.",
     "إضاءة معلقة خطية 1500 × 50 × 60 مم، LED بقدرة 40 واط 3000 كلفن قابلة للتعتيم بناشر أوبال؛ هيكل ألمنيوم أسود على سلكين قابلين للضبط بطول 1.0 م (إجمالي التدلي 1060 مم). لطاولات 1.8-2.4 م.")
proc("PND-DOM-CRV-045", "pendant", "lighting", "CRV", "Dome pendant, black with brass cap, 45 cm",
     "إضاءة معلقة قبة سوداء بغطاء نحاسي 45 سم", "pendant_dome", {},
     {"metal": [BLK], "base": [BRS, BLK], "bulb": [BLB]}, {"metal": BLK, "base": BRS, "bulb": BLB}, M + ["scandinavian"], DIN + ["home_office"], "mid", 850, C(),
     "Dome pendant, diameter 450 mm, shade height 260 mm, overall height 1064 mm: spun steel, matt black outside and white inside, aged-brass cap, E27 (bulb shown), 0.8 m braided cord.",
     "إضاءة معلقة على شكل قبة بقطر 450 مم وارتفاع 260 مم: فولاذ مشكل أسود مطفي من الخارج وأبيض من الداخل، غطاء من النحاس المعتق، قاعدة E27 (اللمبة معروضة)، وسلك مجدول 0.8 م.")
proc("PND-CLU-CRV-055", "pendant", "lighting", "CRV", "Five-globe opal glass cluster pendant",
     "ثريا عناقيد بخمس كرات زجاج أوبال", "pendant_cluster", {},
     {"metal": [BLK, BRS], "glass": [OPL, GLS], "base": [BRS, BLK]}, {"metal": BLK, "glass": OPL, "base": BRS}, M + ["warm_contemporary"], DIN + ["entrance", "living"], "premium", 2200, C(),
     "Cluster pendant, canopy diameter 550 mm, overall height 1150 mm as shown: five mouth-blown opal-glass globes 150-220 mm at staggered drops, aged-brass sleeves, G9 LED 3 W each, cords adjustable to 1.5 m.",
     "ثريا عناقيد بقطر قاعدة 550 مم: خمس كرات من زجاج الأوبال المنفوخ 150-220 مم بارتفاعات متدرجة، أكمام من النحاس المعتق، LED G9 بقدرة 3 واط لكل كرة، وأسلاك قابلة للضبط حتى 1.5 م.")
proc("CLG-LIN-STR-120", "ceiling_light", "lighting", "STR", "Linear LED ceiling panel, black frame, 120 cm",
     "لوحة إضاءة سقفية خطية LED بإطار أسود 120 سم", "ceiling_linear", {},
     {"metal": [BLK], "glass": [OPL]}, {"metal": BLK, "glass": OPL}, M, OFF, "economy", 700, C(),
     "Surface-mounted LED panel 1200 x 300 x 50 mm, 36 W, 4000 K, UGR < 19 (glare-controlled for screen work), opal diffuser, black aluminium frame.",
     "لوحة LED سطحية 1200 × 300 × 50 مم بقدرة 36 واط و4000 كلفن، UGR أقل من 19 (مناسبة للعمل على الشاشات)، ناشر أوبال وإطار ألمنيوم أسود.")
proc("FLP-ARC-CRV-200", "floor_lamp", "lighting", "CRV", "Arc floor lamp, marble base, black dome shade",
     "مصباح أرضي مقوس بقاعدة رخام وغطاء قبة أسود", "floor_lamp_arc", {},
     {"base": [MRB, TRV], "metal": [BLK, BRS], "bulb": [BLB]}, {"base": MRB, "metal": BLK, "bulb": BLB}, M, OFF + ["living", "dining"], "mid", 1900, C(),
     "Arc floor lamp, overall 400 x 1650 x 1860 mm: 300 x 300 x 100 mm crema-marble base (22 kg), steel arc reaching 1.3 m forward of the base, 400 mm black dome shade, E27 (bulb shown), foot dimmer.",
     "مصباح أرضي مقوس بمقاس كلي 400 × 1650 × 1860 مم: قاعدة من رخام الكريما 300 × 300 × 100 مم (22 كجم)، قوس فولاذي يمتد 1.3 م للأمام، غطاء قبة أسود 400 مم، قاعدة E27 (اللمبة معروضة)، ومفتاح تعتيم بالقدم.")
proc("TLP-DSK-STR-045", "table_lamp", "lighting", "STR", "Minimal LED desk lamp, black",
     "مصباح مكتب LED بسيط أسود", "desk_lamp_minimal", {},
     {"metal": [BLK, BRS], "bulb": [BLB]}, {"metal": BLK, "bulb": BLB}, M, OFF + ["children_bedroom"], "economy", 450, C(),
     "Desk lamp, base diameter 160 mm, height 440 mm, reach 290 mm: weighted steel base, slim upright and arm, flat round head with 7 W LED disc 3000 K, touch dimmer.",
     "مصباح مكتب بقطر قاعدة 160 مم وارتفاع 440 مم وامتداد 290 مم: قاعدة فولاذية ثقيلة، ساق وذراع رفيعان، رأس دائري مسطح بقرص LED بقدرة 7 واط 3000 كلفن، ومفتاح تعتيم باللمس.")

# ================================================================== TEXTILES
proc("RUG-HRB-STR-350", "rug", "textiles", "STR", "Flat-weave herringbone wool rug, 250 x 350",
     "سجادة صوف منسوجة مسطحة بنقشة عظم السمك 250 × 350", "rug_plain", {"W": 2.5, "L": 3.5, "t": 0.008},
     {"fabric": [HRB]}, {"fabric": HRB}, M + ["scandinavian"], DIN + ["living"], "premium", 3800, C(),
     "Flat-weave wool rug 2500 x 3500 mm, 8 mm, grey/ivory herringbone with ivory inset line and charcoal binding; sized for a 200 cm table with chairs pulled out. Original design for this library.",
     "سجادة صوف منسوجة مسطحة 2500 × 3500 مم بسماكة 8 مم، نقشة عظم السمك رمادي وعاجي بخط داخلي عاجي وحافة فحمية؛ مناسبة لطاولة 200 سم مع سحب الكراسي. تصميم أصلي لهذه المكتبة.", mod="bedroom")
proc("RUG-WOL-STR-240", "rug", "textiles", "STR", "Low-pile charcoal wool rug, 170 x 240",
     "سجادة صوف قصيرة الوبر فحمية 170 × 240", "rug_plain", {"W": 1.7, "L": 2.4, "t": 0.010},
     {"fabric": [WR2]}, {"fabric": WR2}, M, OFF + ["living", "master_bedroom"], "mid", 2200, C(),
     "Low cut-pile wool rug 1700 x 2400 mm, 10 mm, charcoal with an ivory inset line; firm enough for chair castors with a castor mat. Original design for this library.",
     "سجادة صوف قصيرة الوبر 1700 × 2400 مم بسماكة 10 مم، لون فحمي بخط داخلي عاجي. تصميم أصلي لهذه المكتبة.", mod="bedroom")
proc("CUR-CHR-STR-140", "curtain", "textiles", "STR", "Ripple-fold curtain panel, charcoal, 140 x 270",
     "ستارة بطيات متموجة لون فحمي 140 × 270", "curtain", {"W": 1.40, "H": 2.70, "seed": 9},
     {"fabric": [CHR, OAT, LIN]}, {"fabric": CHR}, M, OFF + ["dining"], "mid", 900, C(),
     "Curtain panel 1400 mm wide (flat 2800 mm), drop 2700 mm, ripple-fold heading on a ceiling track, charcoal wool-look weave with dim-out lining (screen glare control), weighted hem.",
     "ستارة بعرض 1400 مم (2800 مم مفرودة) وطول 2700 مم، بطيات متموجة على مجرى سقفي، نسيج فحمي بمظهر الصوف مع بطانة معتمة جزئيًا (للتقليل من وهج الشاشة)، وحافة سفلية مثقلة.", mod="arabic")
proc("TRN-LIN-STR-180", "table_runner", "textiles", "STR", "Linen table runner, 40 x 180",
     "مفرش طاولة طولي من الكتان 40 × 180", "table_runner", {},
     {"fabric": [OAT, LIN, TER, CHR]}, {"fabric": TER}, M + ["warm_contemporary"], DIN, "economy", 180, C(),
     "Table runner 1800 x 400 mm, stonewashed linen-look weave, 15 mm double-stitched hems.",
     "مفرش طاولة طولي 1800 × 400 مم من نسيج بمظهر الكتان المغسول، بحواف مزدوجة الخياطة 15 مم.")

# ================================================================== DECOR (procedural)
proc("DEC-CLK-CRV-040", "clock", "decor", "CRV", "Minimal wall clock, oak rim, 40 cm",
     "ساعة حائط بسيطة بإطار من البلوط 40 سم", "wall_clock_minimal", {},
     {"wood": [OAK, WAL], "panel": [CER], "metal": [BLK, BRS]}, {"wood": OAK, "panel": CER, "metal": BLK}, M + ["scandinavian"], OFF + DIN + ["entrance"], "economy", 320, C(),
     "Wall clock, diameter 400 mm, depth 46 mm: solid-oak rim, matt white dial, black baton markers and hands, silent quartz movement (AA). No branding.",
     "ساعة حائط بقطر 400 مم وعمق 46 مم: إطار من البلوط الصلب، ميناء أبيض مطفي، علامات وعقارب سوداء، وحركة كوارتز صامتة (بطارية AA). بدون علامة تجارية.")
proc("BWL-CER-CRV-032", "bowl", "decor", "CRV", "Footed ceramic serving bowl, 32 cm",
     "وعاء تقديم خزفي بقاعدة 32 سم", "fruit_bowl_footed", {},
     {"body": [CER]}, {"body": CER}, M + ["scandinavian", "warm_contemporary"], DIN + ["living"], "economy", 220, C(),
     "Footed serving / fruit bowl, diameter 320 mm, height 120 mm, white glazed stoneware.",
     "وعاء تقديم أو فاكهة بقاعدة بقطر 320 مم وارتفاع 120 مم من الخزف الأبيض المزجج.")
proc("CDL-GLS-CRV-032", "candleholder", "decor", "CRV", "Glass hurricane on oak base with pillar candle",
     "فانوس شمعة زجاجي على قاعدة من البلوط مع شمعة", "hurricane_candle", {},
     {"glass": [GLS], "wood": [OAK, WAL], "bulb": [BLB, CER]}, {"glass": GLS, "wood": OAK, "bulb": CER}, M + ["warm_contemporary"], DIN + ["living", "majlis"], "economy", 260, C(),
     "Hurricane, base diameter 184 mm, height 320 mm: clear blown-glass cylinder on a turned oak base, ivory pillar candle 70 x 150 mm (LED candle recommended).",
     "فانوس بقطر قاعدة 184 مم وارتفاع 320 مم: أسطوانة زجاج شفاف منفوخ على قاعدة مخروطة من البلوط، وشمعة عاجية 70 × 150 مم (يُنصح بشمعة LED).")
proc("DEC-PIN-STR-090", "pinboard", "decor", "STR", "Felt pinboard, oak frame, 90 x 60",
     "لوحة دبابيس من اللباد بإطار من البلوط 90 × 60", "pinboard_felt", {},
     {"fabric": [CHR, OAT, TER], "wood": [OAK, WAL]}, {"fabric": CHR, "wood": OAK}, M, OFF + ["children_bedroom"], "economy", 380, C(),
     "Pinboard 900 x 600 x 26 mm: 20 mm wool-felt over a pinnable board in a solid-oak frame, keyhole fixings.",
     "لوحة دبابيس 900 × 600 × 26 مم: لباد صوفي 20 مم على لوح قابل للتثبيت بإطار من البلوط الصلب، مع فتحات تعليق.")

# ================================================================== Poly Haven (CC0)
ph("TLP-ARM-STR-089", "table_lamp", "lighting", "STR", "Spring-balanced architect desk lamp, orange", "مصباح مكتب معماري بذراع زنبركي، برتقالي", "desk_lamp_arm_01",
   {"method": "materials", "map": {"desk_lamp_arm_01": "metal", "desk_lamp_arm_01_light": "bulb"}}, {"metal": O, "bulb": O},
   M + ["scandinavian"], OFF + ["children_bedroom"], "economy", 380, C(),
   "Architect desk lamp, spring-balanced two-section arm, orange enamelled steel, aluminium reflector, E27; reach about 600 mm, height about 890 mm extended (dimensions as modelled).",
   "مصباح مكتب معماري بذراع زنبركي من قسمين، فولاذ مطلي بالمينا البرتقالية، عاكس ألمنيوم، قاعدة E27؛ امتداد حوالي 600 مم وارتفاع حوالي 890 مم.")
ph("CAB-DRW-STR-114", "storage_cabinet", "furniture", "STR", "Steel-frame drawer cabinet, light wood drawers", "خزانة أدراج بإطار فولاذي وأدراج خشبية فاتحة", "drawer_cabinet",
   single("body"), {"body": O}, M + ["scandinavian"], OFF + ["living", "dining"], "premium", 3400, C(0.8),
   "Drawer cabinet 1141 x 488 x 1881 mm: black steel frame, light-wood drawers and open shelves.",
   "خزانة أدراج 1141 × 488 × 1881 مم: إطار فولاذي أسود، أدراج خشبية فاتحة ورفوف مفتوحة.")
ph("DEC-CHS-STR-055", "decor_object", "decor", "STR", "Chess set on marble-look board", "طقم شطرنج على لوح بمظهر الرخام", "chess_set",
   {"method": "materials", "map": {"chess_set_board": "base", "chess_set_pieces_white": "body", "chess_set_pieces_black": "body"}}, {"base": O, "body": O},
   M + ["modern_classic"], OFF + ["living", "majlis"], "economy", 450, C(),
   "Chess set, board 553 x 553 mm, king height 112 mm, black and white pieces.", "طقم شطرنج بلوح 553 × 553 مم وارتفاع الملك 112 مم، قطع سوداء وبيضاء.")
ph("DEC-JUG-CRV-021", "pitcher", "decor", "CRV", "Porcelain jug with tulip decoration", "إبريق بورسلين بزخرفة التوليب", "jug_01",
   single("body"), {"body": O}, ["warm_contemporary", "bohemian"], DIN + ["living"], "economy", 120, C(),
   "Porcelain water jug / vase 275 x 168 x 211 mm, white glaze with painted tulips.", "إبريق ماء أو مزهرية من البورسلين 275 × 168 × 211 مم، طلاء أبيض بزخرفة توليب مرسومة.")
ph("DEC-TEA-CRV-092", "tableware", "decor", "CRV", "Porcelain tea set for two with tray plates", "طقم شاي بورسلين لشخصين مع أطباق", "tea_set_01",
   single("body"), {"body": O}, ["modern_classic", "modern_arabic"], DIN + ["majlis", "living"], "economy", 480, C(),
   "Tea set, layout 918 x 484 mm: teapot with lid, sugar bowl with lid, two cups and saucers, two serving plates; white porcelain with gold rims and grey floral print.",
   "طقم شاي بمساحة عرض 918 × 484 مم: إبريق بغطاء، سكرية بغطاء، فنجانان مع صحنين، وطبقا تقديم؛ بورسلين أبيض بحواف ذهبية وزخرفة زهور رمادية.")
ph("SCU-HRS-CRV-042", "sculpture", "decor", "CRV", "Bronze-finish horse head bust, 42 cm", "تمثال رأس حصان بلمسة برونزية 42 سم", "horse_head",
   single("metal"), {"metal": O}, M + ["modern_classic", "modern_arabic"], OFF + ["living", "majlis", "entrance"], "mid", 950, C(),
   "Horse-head sculpture 215 x 334 x 419 mm, dark bronze finish on a square base.", "منحوتة رأس حصان 215 × 334 × 419 مم بلمسة برونزية داكنة على قاعدة مربعة.")
ph("BWL-BRS-CRV-037", "bowl", "decor", "CRV", "Wide brass bowl with handles, 37 cm", "وعاء نحاسي عريض بمقبضين 37 سم", "brass_pot_02",
   single("metal"), {"metal": O}, ["modern_arabic", "warm_contemporary"], DIN + ["majlis", "entrance"], "economy", 320, C(),
   "Brass bowl 367 x 302 x 109 mm with two side handles; centrepiece for dates or fruit.", "وعاء نحاسي 367 × 302 × 109 مم بمقبضين جانبيين؛ قطعة وسطية للتمر أو الفاكهة.")

json.dump({"batch": "04-dining-office-modern",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (Home Centre, Pan Home, IKEA KSA, Midas, Danube Home), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_04_dining_office_modern.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
