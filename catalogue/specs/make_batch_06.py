"""Writes batch_06_entrance_classic.json (entrance / foyer, modern classic, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_06.py
31 procedural designs (owned) + 9 Poly Haven models (CC0)."""
import json, os

WAL, OAK = "MAT-WOD-WAL-066", "MAT-WOD-OAK-068"
PW = "MAT-PNT-WHT-001"
MW, MB, MC, TRV = "MAT-STN-WHT-021", "MAT-STN-BLK-016", "MAT-STN-MRB-014", "MAT-STN-TRV-009"
NVY, EMR, LIN, OAT, CHR = "MAT-FAB-NVY-084", "MAT-FAB-EMR-084", "MAT-FAB-LIN-066", "MAT-FAB-OAT-066", "MAT-FAB-CHR-066"
BRS, BLK = "MAT-MET-BRS-007", "MAT-MET-BLK-046"
GLS, MIR, BLB, CER = "MAT-GLS-CLR-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001", "MAT-CER-WHT-001"
RUN, MED, COI = "MAT-TEX-RUN-001", "MAT-TEX-MED-001", "MAT-TEX-COI-001"
MC_ = ["modern_classic"]
ENT = ["entrance"]
O = ["original"]
WOOD = [WAL, OAK, PW]
UPH = [NVY, EMR, LIN, OAT, CHR]
STONE = [MW, MB, MC, TRV]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, seats=None, vgrain=None, mod="entrance"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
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


# ================================================================== FURNITURE (procedural)
proc("CNS-FLT-CLS-140", "console", "furniture", "CLS", "Fluted pedestal console, black marble top, 140 cm",
     "كونسول بقاعدتين مضلعتين وسطح رخام أسود، 140 سم", "console_fluted", {},
     {"top": STONE, "body": WOOD, "metal": [BRS]}, {"top": MB, "body": PW, "metal": BRS}, MC_ + ["modern"], ENT + ["living", "dining"], "premium", 3200, C(0.6),
     "Console 1400 x 400 x 800 mm: two fluted pedestal ends (semicircular flutes on three faces) in white satin lacquer on MDF, aged-brass plinth caps, lower shelf, polished black marble top 30 mm.",
     "كونسول 1400 × 400 × 800 مم: قاعدتان طرفيتان بتضليع نصف دائري على ثلاثة أوجه، لاكيه أبيض نصف لامع على MDF، قواعد نحاسية معتّقة، رف سفلي، وسطح رخام أسود مصقول بسماكة 30 مم.")
proc("CNW-FLT-CLS-100", "wall_console", "furniture", "CLS", "Floating wall console with fluted drawer, walnut, 100 cm",
     "كونسول معلق على الحائط بدرج مضلع، جوز، 100 سم", "console_floating", {},
     {"body": WOOD, "front": WOOD, "handle": [BRS]}, {"body": WAL, "front": WAL, "handle": BRS}, MC_ + ["modern", "warm_contemporary"], ENT + ["living"], "mid", 1350, C(0.6),
     "Wall-hung console 1010 x 390 x 220 mm, mounted with the top at about 850 mm: walnut-veneer case, full-width fluted drawer front on soft-close runners, two aged-brass knobs; concealed steel wall cleat rated 40 kg.",
     "كونسول معلق 1010 × 390 × 220 مم يُركّب بحيث يكون سطحه على ارتفاع حوالي 850 مم: هيكل قشرة جوز، واجهة درج مضلعة بعرض كامل على مجاري إغلاق هادئ، مقبضان نحاسيان معتّقان؛ حامل جداري فولاذي مخفي لحمولة 40 كغ.")
proc("BEN-TUF-CLS-120", "bench", "furniture", "CLS", "Diamond-tufted velvet bench, turned walnut legs, 120 cm",
     "بنش مخملي بتنجيد معيّن بالأزرار وأرجل جوز مخروطة، 120 سم", "bench_tufted", {},
     {"fabric": UPH, "wood": WOOD, "metal": [BRS]}, {"fabric": NVY, "wood": WAL, "metal": BRS}, MC_, ENT + ["master_bedroom", "living"], "mid", 2400, C(0.5),
     "Bench 1210 x 460 x 490 mm, seat height about 470 mm: diamond button-tufted top in navy velvet-look microfibre with piped edges, walnut apron, four turned walnut legs with aged-brass ferrules.",
     "بنش 1210 × 460 × 490 مم وارتفاع الجلوس حوالي 470 مم: سطح منجّد بتنجيد معيّن بالأزرار من قماش ميكروفايبر كحلي بمظهر المخمل مع حواف بارزة، إطار من الجوز، وأربع أرجل جوز مخروطة بأطراف نحاسية معتّقة.",
     seats=2)
proc("BEN-SHO-CLS-100", "bench", "furniture", "CLS", "Shoe bench with two slatted shelves and seat pad, 100 cm",
     "بنش أحذية برفين من الشرائح ومقعد منجّد، 100 سم", "bench_shoe", {},
     {"wood": WOOD, "cushion": UPH}, {"wood": WAL, "cushion": EMR}, MC_ + ["warm_contemporary"], ENT, "mid", 1150, C(0.6),
     "Shoe bench 1000 x 380 x 490 mm: walnut-veneer frame, two open slatted shelves (about 8 pairs), back panel, boxed and piped seat pad 60 mm in emerald velvet-look microfibre.",
     "بنش أحذية 1000 × 380 × 490 مم: إطار بقشرة الجوز، رفّان مفتوحان من الشرائح (حوالي 8 أزواج)، لوح خلفي، ومقعد منجّد بسماكة 60 مم بحواف بارزة من ميكروفايبر أخضر زمردي بمظهر المخمل.",
     seats=2)
proc("SHC-PNL-CLS-090", "shoe_cabinet", "furniture", "CLS", "Shoe cabinet, two raised-panel doors, 90 cm",
     "خزانة أحذية ببابين بحشوات بارزة، 90 سم", "shoe_cabinet_panel", {},
     {"body": WOOD, "door": WOOD, "handle": [BRS]}, {"body": PW, "door": PW, "handle": BRS}, MC_, ENT, "mid", 2100, C(0.7),
     "Shoe cabinet 910 x 400 x 1100 mm: white satin lacquer on MDF, two doors with applied frame mouldings and raised fields, stepped plinth and two-step top, four adjustable shelves (about 16 pairs), aged-brass knobs, anti-tip wall fixing.",
     "خزانة أحذية 910 × 400 × 1100 مم: لاكيه أبيض نصف لامع على MDF، بابان بإطارات بارزة وحشوات مرتفعة، قاعدة متدرجة وسطح بدرجتين، أربعة رفوف قابلة للتعديل (حوالي 16 زوجًا)، مقابض نحاسية معتّقة، وتثبيت جداري مانع للانقلاب.")
proc("SHC-TLT-CLS-080", "shoe_cabinet", "furniture", "CLS", "Slim tilt-out shoe cabinet, three compartments, walnut, 80 cm",
     "خزانة أحذية نحيفة بثلاث حجرات قلابة، جوز، 80 سم", "shoe_cabinet_tilt", {},
     {"body": WOOD, "drawer": WOOD, "handle": [BRS]}, {"body": WAL, "drawer": WAL, "handle": BRS}, MC_ + ["modern"], ENT, "mid", 1250, C(0.5),
     "Slim shoe cabinet 820 x 290 x 1200 mm (240 mm carcass depth for narrow halls): walnut veneer, three tilt-out compartments with moulded fronts (about 12 pairs), aged-brass bar pulls, tapered legs; must be fixed to the wall.",
     "خزانة أحذية نحيفة 820 × 290 × 1200 مم (عمق الهيكل 240 مم للممرات الضيقة): قشرة جوز، ثلاث حجرات قلابة بواجهات بإطارات (حوالي 12 زوجًا)، مقابض نحاسية معتّقة، أرجل مستدقة؛ يجب تثبيتها على الحائط.")
proc("SBD-PNL-CLS-160", "sideboard", "furniture", "CLS", "Hall sideboard, four panelled doors, white marble top, 160 cm",
     "بوفيه مدخل بأربعة أبواب بحشوات وسطح رخام أبيض، 160 سم", "hall_cabinet", {},
     {"body": WOOD, "door": WOOD, "top": STONE, "handle": [BRS]}, {"body": PW, "door": PW, "top": MW, "handle": BRS}, MC_, ENT + ["dining", "living"], "premium", 4600, C(0.8),
     "Sideboard 1620 x 460 x 850 mm: white satin lacquer, four doors with moulded raised panels, base moulding on turned bun feet, polished white marble top 30 mm, aged-brass knobs, two adjustable shelves.",
     "بوفيه 1620 × 460 × 850 مم: لاكيه أبيض نصف لامع، أربعة أبواب بحشوات بارزة بإطارات، حلية سفلية على أرجل كروية مخروطة، سطح رخام أبيض مصقول بسماكة 30 مم، مقابض نحاسية معتّقة، ورفّان قابلان للتعديل.")
proc("HTR-BEN-CLS-100", "hall_tree", "furniture", "CLS", "Hall tree with bench, arched mirror and brass hooks, 100 cm",
     "وحدة مدخل بمقعد ومرآة مقوسة وعلاقات نحاسية، 100 سم", "hall_tree", {},
     {"wood": WOOD, "cushion": UPH, "mirror": [MIR], "metal": [BRS]}, {"wood": WAL, "cushion": NVY, "mirror": MIR, "metal": BRS}, MC_, ENT, "premium", 2900, C(0.7),
     "Hall tree 1050 x 410 x 1950 mm: walnut-veneer bench with storage shelf and piped seat pad (seat 460 mm), tall back panel with a moulded arched mirror 500 x 780 mm, five aged-brass double coat hooks, crown cornice; fixed to the wall.",
     "وحدة مدخل 1050 × 410 × 1950 مم: مقعد بقشرة الجوز مع رف تخزين ووسادة جلوس بحواف بارزة (ارتفاع 460 مم)، لوح خلفي طويل بمرآة مقوسة بإطار 500 × 780 مم، خمس علاقات نحاسية مزدوجة، وكورنيش علوي؛ تُثبت على الحائط.",
     seats=2)
proc("CST-TRN-CLS-045", "coat_stand", "furniture", "CLS", "Turned walnut coat stand with brass hooks, 180 cm",
     "علاقة ملابس قائمة من الجوز المخروط بعلاقات نحاسية، 180 سم", "coat_stand", {},
     {"wood": WOOD, "metal": [BRS]}, {"wood": WAL, "metal": BRS}, MC_ + ["warm_contemporary"], ENT + ["master_bedroom"], "economy", 650, C(0.3, 0, 0.3, 0.3),
     "Coat stand diameter about 360 mm at the feet, height 1800 mm: turned solid-walnut pole with finial, four curved legs with brass feet, eight aged-brass hooks in two tiers.",
     "علاقة ملابس بقطر حوالي 360 مم عند القاعدة وارتفاع 1800 مم: عمود من الجوز الصلب المخروط مع رأس زخرفي، أربع أرجل منحنية بأطراف نحاسية، وثماني علاقات نحاسية معتّقة على مستويين.",
     vgrain=["wood"])
proc("POF-DRM-CRV-045", "pouf", "furniture", "CRV", "Velvet drum ottoman on brass base, 45 cm",
     "بوف أسطواني مخملي على قاعدة نحاسية، 45 سم", "pouf_drum", {},
     {"fabric": UPH, "metal": [BRS]}, {"fabric": EMR, "metal": BRS}, MC_ + ["bohemian"], ENT + ["living", "master_bedroom"], "economy", 780, C(0.4),
     "Round ottoman diameter 450 mm, height 430 mm: emerald velvet-look microfibre with piping top and bottom, high-density foam, recessed aged-brass base ring.",
     "بوف دائري بقطر 450 مم وارتفاع 430 مم: ميكروفايبر أخضر زمردي بمظهر المخمل مع حواف بارزة أعلى وأسفل، إسفنج عالي الكثافة، وقاعدة حلقية نحاسية معتّقة غائرة.",
     seats=1)
proc("PLN-MRB-CLS-032", "plinth", "furniture", "CLS", "Fluted marble display pedestal, 100 cm",
     "قاعدة عرض رخامية مضلعة، 100 سم", "pedestal_column", {},
     {"stone": STONE}, {"stone": MW}, MC_, ENT + ["living", "majlis"], "premium", 2800, C(0.3),
     "Display pedestal 320 x 320 x 1000 mm: polished white marble, stepped square base, fluted column shaft (20 flutes) and square cap 320 mm for a vase or sculpture; weight about 120 kg.",
     "قاعدة عرض 320 × 320 × 1000 مم: رخام أبيض مصقول، قاعدة مربعة متدرجة، عمود مضلع (20 تضليعة) وتاج مربع 320 مم لوضع مزهرية أو مجسم؛ الوزن حوالي 120 كغ.")

# ================================================================== FURNITURE (Poly Haven, CC0)
ph("CNS-CRV-CLS-154", "console", "furniture", "CLS", "Carved baroque console, ebonised wood, 154 cm", "كونسول باروكي منحوت بخشب داكن، 154 سم",
   "ClassicConsole_01", single("wood"), {"wood": O}, MC_, ENT + ["living", "majlis"], "luxury", 4800, C(0.6),
   "Console about 1543 x 589 x 949 mm (dimensions as modelled): carved solid wood with cabriole legs, scrolled apron and serpentine top, ebonised finish.",
   "كونسول بأبعاد حوالي 1543 × 589 × 949 مم (حسب النموذج): خشب صلب منحوت بأرجل مقوسة وإطار ملفوف وسطح متموج، بتشطيب داكن.")
ph("ARM-CRV-CLS-067", "armchair", "furniture", "CLS", "Carved classic armchair, sage upholstery", "كرسي كلاسيكي منحوت بتنجيد أخضر مريمي",
   "GreenChair_01", single("body"), {"body": O}, MC_, ENT + ["living", "master_bedroom"], "premium", 3200, C(0.6),
   "Armchair about 673 x 664 x 1059 mm (dimensions as modelled): carved dark-stained frame with scrolled arms and cabriole legs, sage-green upholstered seat, back and arm pads.",
   "كرسي بأبعاد حوالي 673 × 664 × 1059 مم (حسب النموذج): إطار منحوت مصبوغ داكن بذراعين ملفوفين وأرجل مقوسة، مقعد وظهر ومساند منجّدة بلون أخضر مريمي.")
ph("FTB-RND-CLS-106", "foyer_table", "furniture", "CLS", "Round pedestal foyer table, mahogany, 106 cm", "طاولة مدخل دائرية بقاعدة مركزية، ماهوجني، 106 سم",
   "round_wooden_table_01", {"method": "objects", "objects": {"round_wooden_table_01": "wood", "round_wooden_table_01_bolts": "metal"}, "rest_slot": "wood"},
   {"wood": O, "metal": O}, MC_ + ["warm_contemporary"], ENT + ["dining"], "premium", 2600, C(0.5, 0.5, 0.5, 0.5),
   "Round centre table for a foyer, diameter about 1063 mm, height about 764 mm: mahogany-stained solid wood top on a turned pedestal with four splayed feet. Source model uniformly scaled x0.76 from its modelled size.",
   "طاولة وسطية دائرية للمدخل بقطر حوالي 1063 مم وارتفاع حوالي 764 مم: سطح خشب صلب مصبوغ بلون الماهوجني على قاعدة مركزية مخروطة بأربع أرجل مائلة. النموذج المصدر مُصغّر بنسبة 0.76.",
   extra={"scale": 0.76})
ph("CLK-GRF-CLS-063", "clock", "furniture", "CLS", "Grandfather (longcase) clock, walnut, 219 cm", "ساعة أرضية طويلة (جراندفاذر)، جوز، 219 سم",
   "vintage_grandfather_clock_01", {"method": "materials", "map": {"vintage_grandfather_clock_01": "wood", "vintage_grandfather_clock_01_glass": "glass"}},
   {"wood": O, "glass": O + [GLS]}, MC_, ENT + ["living", "majlis"], "luxury", 6500, C(0.5),
   "Longcase clock about 626 x 427 x 2191 mm (dimensions as modelled): walnut-stained case with hood, glazed dial door and pendulum door; quartz or mechanical movement to order. Fix to the wall.",
   "ساعة أرضية بأبعاد حوالي 626 × 427 × 2191 مم (حسب النموذج): صندوق مصبوغ بلون الجوز مع غطاء علوي وباب زجاجي للمينا وباب للبندول؛ حركة كوارتز أو ميكانيكية حسب الطلب. تُثبت على الحائط.",
   extra={"slot_materials": {"glass": GLS}})

# ================================================================== LIGHTING
ph("PND-CHD-CLS-075", "pendant", "lighting", "CLS", "Eight-arm brass chandelier with pleated shades", "ثريا نحاسية بثمانية أذرع وأغطية قماشية",
   "Chandelier_01", {"method": "materials", "map": {"basecolor_classic_chandelier_1": "metal", "lamps_classic_chandelier_1": "bulb"}},
   {"metal": O, "bulb": O + [BLB]}, MC_, ENT + ["dining", "living"], "premium", 2900, C(),
   "Chandelier about 746 x 816 x 798 mm (dimensions as modelled, drop adjustable by chain): aged-brass frame with scrolled arms and cut-glass column, ivory fabric shades, 8 x E14 LED 4 W 2700 K.",
   "ثريا بأبعاد حوالي 746 × 816 × 798 مم (حسب النموذج، والتدلي قابل للتعديل بالسلسلة): إطار نحاسي معتّق بأذرع ملفوفة وعمود زجاجي مقطوع، أغطية قماشية عاجية، 8 لمبات E14 LED بقدرة 4 واط و2700 كلفن.",
   extra={"slot_materials": {"bulb": BLB}})
ph("PND-CRY-CLS-078", "pendant", "lighting", "CLS", "Crystal candle chandelier, brass, 18 lights", "ثريا كريستال بشموع، نحاسي، 18 لمبة",
   "Chandelier_03", {"method": "materials", "map": {"Chandelier_03": "metal", "Chandelier_03_glass": "glass"}},
   {"metal": O, "glass": O + [GLS]}, MC_, ENT + ["dining", "majlis"], "luxury", 4200, C(),
   "Chandelier about 780 x 785 x 1041 mm (dimensions as modelled): two tiers of brass candle arms with cut-crystal drops and bobeches, candle-flame LED bulbs E14 2700 K. Double-height foyers: hang with the bottom at least 2.2 m above the floor.",
   "ثريا بأبعاد حوالي 780 × 785 × 1041 مم (حسب النموذج): طبقتان من أذرع الشموع النحاسية مع قطرات كريستال مقطوع وصحون شموع، لمبات LED على شكل لهب E14 بدرجة 2700 كلفن. في المداخل مزدوجة الارتفاع: تُعلّق بحيث لا يقل أسفلها عن 2.2 م عن الأرض.",
   extra={"slot_materials": {"glass": GLS}})
proc("PND-HAL-CLS-045", "pendant", "lighting", "CLS", "Hall lantern pendant, brass and clear glass, 45 cm",
     "فانوس معلق للمدخل، نحاس وزجاج شفاف، 45 سم", "lantern_hall", {},
     {"metal": [BRS, BLK], "glass": [GLS], "bulb": [BLB]}, {"metal": BRS, "glass": GLS, "bulb": BLB}, MC_ + ["modern_arabic"], ENT + ["dining"], "mid", 1650, C(),
     "Hall lantern 450 x 450 x 700 mm plus 550 mm chain: aged-brass four-sided frame with clear glass panes, onion roof and finial, three candle-flame LED bulbs E14 2700 K, ceiling rose 120 mm.",
     "فانوس معلق 450 × 450 × 700 مم مع سلسلة 550 مم: إطار نحاسي معتّق رباعي الأوجه بألواح زجاج شفاف، سقف بصلي ورأس زخرفي، ثلاث لمبات LED على شكل لهب E14 بدرجة 2700 كلفن، وقاعدة سقفية 120 مم.")
proc("WSC-SHD-CLS-018", "wall_light", "lighting", "CLS", "Brass wall sconce with pleated linen shade",
     "إضاءة جدارية نحاسية بغطاء كتان مكسّر", "sconce_shade", {},
     {"metal": [BRS, BLK], "shade": [LIN, OAT], "bulb": [BLB]}, {"metal": BRS, "shade": LIN, "bulb": BLB}, MC_ + ["warm_contemporary"], ENT + ["living", "master_bedroom"], "economy", 520, C(),
     "Wall sconce 185 x 330 x 290 mm (projection 330 mm): round aged-brass backplate over a recessed box, curved arm, candle sleeve and small pleated linen empire shade, E14 LED 4 W 2700 K. Mount with the backplate centre at about 1.65 m.",
     "إضاءة جدارية 185 × 330 × 290 مم (بروز 330 مم): قاعدة دائرية نحاسية معتّقة فوق علبة كهرباء، ذراع منحنية، حامل شمعة وغطاء كتان مكسّر صغير، لمبة E14 LED بقدرة 4 واط و2700 كلفن. تُركّب بحيث يكون مركز القاعدة على ارتفاع حوالي 1.65 م.")
proc("WSC-CND-CLS-038", "wall_light", "lighting", "CLS", "Two-arm candle wall sconce, aged brass",
     "إضاءة جدارية بذراعين وشمعتين، نحاس معتّق", "sconce_candle", {},
     {"metal": [BRS, BLK], "candle": [CER, PW], "bulb": [BLB]}, {"metal": BRS, "candle": CER, "bulb": BLB}, MC_, ENT + ["dining", "living"], "economy", 680, C(),
     "Wall sconce 400 x 220 x 390 mm: oval aged-brass backplate with drop finial, two scrolled arms with drip pans, ivory candle sleeves, 2 x E14 candle-flame LED 3 W 2700 K.",
     "إضاءة جدارية 400 × 220 × 390 مم: قاعدة بيضاوية نحاسية معتّقة مع زخرفة متدلية، ذراعان ملفوفان بصحنين، أكمام شموع عاجية، ولمبتان E14 LED على شكل لهب بقدرة 3 واط و2700 كلفن.")
proc("TLP-JAR-CLS-042", "table_lamp", "lighting", "CLS", "Ceramic ginger-jar table lamp, linen drum shade, 70 cm",
     "أباجورة طاولة بقاعدة خزفية على شكل جرة وغطاء كتان، 70 سم", "lamp_ginger_jar", {},
     {"ceramic": [CER], "metal": [BRS, BLK], "shade": [LIN, OAT], "bulb": [BLB]}, {"ceramic": CER, "metal": BRS, "shade": LIN, "bulb": BLB}, MC_, ENT + ["living", "master_bedroom"], "mid", 980, C(),
     "Table lamp 420 x 420 x 710 mm: gloss white glazed ceramic ginger-jar body on an aged-brass plinth, brass stem and finial, tapered linen drum shade 300/420 x 280 mm, E27 LED 9 W 2700 K, in-line dimmer.",
     "أباجورة طاولة 420 × 420 × 710 مم: قاعدة خزفية بيضاء لامعة على شكل جرة فوق قاعدة نحاسية معتّقة، ساق ورأس نحاسيان، غطاء كتان مستدق 300/420 × 280 مم، لمبة E27 LED بقدرة 9 واط و2700 كلفن، مع مفتاح تعتيم على السلك.")
proc("FLP-COL-CLS-046", "floor_lamp", "lighting", "CLS", "Fluted brass column floor lamp, marble base, 163 cm",
     "أباجورة أرضية بعمود نحاسي مضلع وقاعدة رخام، 163 سم", "floor_lamp_column", {},
     {"base": STONE, "metal": [BRS, BLK], "shade": [LIN, OAT], "bulb": [BLB]}, {"base": MB, "metal": BRS, "shade": LIN, "bulb": BLB}, MC_, ENT + ["living", "master_bedroom"], "mid", 1450, C(0.3),
     "Floor lamp diameter 460 mm (shade), height 1630 mm: polished black marble disc base 320 mm, fluted aged-brass column, linen empire shade 300/460 x 320 mm, E27 LED 12 W 2700 K, foot switch.",
     "أباجورة أرضية بقطر 460 مم (الغطاء) وارتفاع 1630 مم: قاعدة قرصية من الرخام الأسود المصقول 320 مم، عمود نحاسي مضلع معتّق، غطاء كتان 300/460 × 320 مم، لمبة E27 LED بقدرة 12 واط و2700 كلفن، مفتاح قدم.")

# ================================================================== DECOR
proc("MIR-ARC-CLS-090", "mirror", "decor", "CLS", "Arched brass wall mirror, bevelled, 90 x 150",
     "مرآة جدارية مقوسة بإطار نحاسي وحواف مشطوفة، 90 × 150", "mirror_arch", {},
     {"metal": [BRS, BLK], "mirror": [MIR]}, {"metal": BRS, "mirror": MIR}, MC_ + ["modern", "modern_arabic"], ENT + ["living", "master_bedroom"], "mid", 1500, C(),
     "Wall mirror 900 x 30 x 1500 mm: round-headed arch, slim aged-brass frame 22 mm with an inner bead, 6 mm bevelled silver mirror on MDF backing, two French-cleat hangers.",
     "مرآة جدارية 900 × 30 × 1500 مم: قوس نصف دائري، إطار نحاسي معتّق رفيع 22 مم مع حافة داخلية، مرآة فضية بسماكة 6 مم بحواف مشطوفة على ظهر MDF، وحاملان جداريان.")
proc("MIR-RND-CLS-080", "mirror", "decor", "CLS", "Round mirror with moulded brass frame, 80 cm",
     "مرآة دائرية بإطار نحاسي مشكّل، 80 سم", "mirror_round_moulded", {},
     {"frame": [BRS, WAL, PW], "mirror": [MIR]}, {"frame": BRS, "mirror": MIR}, MC_, ENT + ["living", "dining"], "mid", 1100, C(),
     "Round wall mirror diameter 800 mm, depth 45 mm: classic stepped cushion-moulding frame 70 mm in aged-brass finish, bevelled silver mirror.",
     "مرآة جدارية دائرية بقطر 800 مم وعمق 45 مم: إطار كلاسيكي متدرج بعرض 70 مم بتشطيب نحاسي معتّق، ومرآة فضية بحواف مشطوفة.")
proc("MIR-FLR-CLS-080", "mirror", "decor", "CLS", "Moulded-frame leaner mirror, white, 80 x 190",
     "مرآة أرضية مائلة بإطار مشكّل، أبيض، 80 × 190", "mirror_leaner", {},
     {"frame": WOOD + [BRS], "mirror": [MIR]}, {"frame": PW, "mirror": MIR}, MC_, ENT + ["master_bedroom"], "mid", 1700, C(0.6),
     "Floor mirror 800 x 1890 mm, frame 75 mm with ogee ridge and inner bead in white satin lacquer, 5 mm silver mirror; leans about 7 degrees against the wall (footprint depth about 270 mm); anti-slip feet and wall safety strap.",
     "مرآة أرضية 800 × 1890 مم، إطار 75 مم بحلية بارزة وحافة داخلية بلاكيه أبيض نصف لامع، مرآة فضية 5 مم؛ تميل حوالي 7 درجات على الحائط (عمق الأثر حوالي 270 مم)، مع أرجل مانعة للانزلاق وحزام أمان جداري.")
proc("VAS-AMP-CRV-034", "vase", "decor", "CRV", "Tall amphora floor vase, white glaze, 60 cm",
     "مزهرية أرضية طويلة على شكل أمفورا، طلاء أبيض، 60 سم", "vase_amphora", {},
     {"ceramic": [CER]}, {"ceramic": CER}, MC_ + ["modern_arabic"], ENT + ["living", "majlis"], "economy", 420, C(),
     "Floor vase diameter 340 mm, height 600 mm: amphora profile with rolled lip, gloss white glazed stoneware, watertight.",
     "مزهرية أرضية بقطر 340 مم وارتفاع 600 مم: شكل أمفورا بحافة ملفوفة، خزف حجري بطلاء أبيض لامع، مانعة لتسرب الماء.")
ph("VAS-CER-CRV-026", "vase", "decor", "CRV", "Blue-and-white ceramic jar, 44 cm", "جرة خزفية بنقوش زرقاء وبيضاء، 44 سم",
   "antique_ceramic_vase_01", single("ceramic"), {"ceramic": O}, MC_ + ["bohemian"], ENT + ["living", "majlis"], "economy", 380, C(),
   "Glazed ceramic jar about 255 x 255 x 440 mm (dimensions as modelled), hand-painted blue floral pattern on white with a blue rim and foot; decor or planter with liner.",
   "جرة خزفية مطلية بأبعاد حوالي 255 × 255 × 440 مم (حسب النموذج)، بنقوش زهرية زرقاء مرسومة يدويًا على أرضية بيضاء مع حافة وقاعدة زرقاوين؛ للديكور أو كأصيص مع بطانة.")
proc("CDL-BRS-CRV-030", "candle_holder", "decor", "CRV", "Pair of turned brass candlesticks, 30 / 24 cm",
     "زوج شمعدانات نحاسية مخروطة، 30 / 24 سم", "candlesticks", {},
     {"metal": [BRS], "candle": [CER, PW]}, {"metal": BRS, "candle": CER}, MC_, ENT + ["dining", "living"], "economy", 320, C(),
     "Pair of candlesticks 300 and 240 mm, base 90 mm: turned solid aged brass, supplied with ivory taper candles 200 mm (shown).",
     "زوج شمعدانات بارتفاع 300 و240 مم وقاعدة 90 مم: نحاس صلب مخروط معتّق، مع شموع رفيعة عاجية بطول 200 مم (معروضة).")
proc("BWL-BRS-CRV-030", "bowl", "decor", "CRV", "Footed brass decorative bowl, 30 cm",
     "وعاء زينة نحاسي بقاعدة، 30 سم", "bowl_footed_brass", {},
     {"metal": [BRS]}, {"metal": BRS}, MC_ + ["modern_arabic"], ENT + ["living", "dining"], "economy", 280, C(),
     "Footed bowl diameter 306 mm, height 141 mm: spun aged brass with rolled rim; console catch-all or display bowl.",
     "وعاء بقاعدة بقطر 306 مم وارتفاع 141 مم: نحاس معتّق مشكّل بالدوران بحافة ملفوفة؛ للمفاتيح على الكونسول أو للعرض.")
proc("UMB-BRS-CRV-025", "umbrella_stand", "decor", "CRV", "Brass umbrella stand with reeded bands, 50 cm",
     "حامل مظلات نحاسي بأحزمة مضلعة، 50 سم", "umbrella_stand", {},
     {"metal": [BRS, BLK]}, {"metal": BRS}, MC_, ENT, "economy", 450, C(),
     "Umbrella stand diameter 258 mm, height 500 mm: aged-brass cylinder with rolled rim, two reeded bands and a removable drip tray.",
     "حامل مظلات بقطر 258 مم وارتفاع 500 مم: أسطوانة نحاسية معتّقة بحافة ملفوفة، حزامان مضلعان، وصينية تقطير قابلة للإزالة.")
ph("ART-FRM-CLS-066", "art", "decor", "CLS", "Townscape oil painting in carved gilt frame, 66 x 77", "لوحة زيتية لمنظر مدينة بإطار مذهّب منحوت، 66 × 77",
   "fancy_picture_frame_02", {"method": "materials", "map": {"fancy_picture_frame_02": "frame", "fancy_picture_frame_02_canvas": "art"}},
   {"frame": O, "art": O}, MC_, ENT + ["living", "dining"], "mid", 1200, C(),
   "Framed painting about 661 x 89 x 771 mm (dimensions as modelled): carved and gilded wooden frame, oil-on-canvas townscape (reproduction print on canvas for supply).",
   "لوحة مؤطرة بأبعاد حوالي 661 × 89 × 771 مم (حسب النموذج): إطار خشبي منحوت ومذهّب، ولوحة زيتية لمنظر مدينة (تُورَّد كنسخة مطبوعة على قماش).")
ph("CLK-MNT-CLS-034", "clock", "decor", "CLS", "Walnut mantel clock, 34 cm", "ساعة رف من الجوز، 34 سم",
   "mantel_clock_01", {"method": "materials", "map": {"mantel_clock_01": "wood", "mantel_clock_01_glass": "glass"}},
   {"wood": O, "glass": O}, MC_, ENT + ["living", "home_office"], "economy", 450, C(),
   "Mantel clock about 342 x 126 x 160 mm (dimensions as modelled): arched walnut case, ivory dial with black numerals behind a glazed bezel, quartz movement.",
   "ساعة رف بأبعاد حوالي 342 × 126 × 160 مم (حسب النموذج): صندوق مقوس من الجوز، مينا عاجية بأرقام سوداء خلف إطار زجاجي، وحركة كوارتز.")

# ================================================================== TEXTILES
proc("RUG-RUN-CLS-250", "rug", "textiles", "CLS", "Classic bordered wool runner, ivory and navy, 80 x 250",
     "سجادة ممر صوف بإطار كلاسيكي، عاجي وكحلي، 80 × 250", "rug_plain", {"W": 0.8, "L": 2.5, "t": 0.01},
     {"fabric": [RUN]}, {"fabric": RUN}, MC_, ENT + ["master_bedroom"], "mid", 1600, C(),
     "Runner 800 x 2500 x 10 mm: hand-tufted cut-pile New Zealand wool, ivory field with tone-on-tone quatrefoil trellis, navy border with gold guard lines and diamonds, cotton backing; anti-slip underlay recommended.",
     "سجادة ممر 800 × 2500 × 10 مم: صوف نيوزيلندي بوبر مقصوص معقود يدويًا، أرضية عاجية بنقش شبكي رباعي البتلات بنفس اللون، إطار كحلي بخطوط ومعيّنات ذهبية، وظهر قطني؛ يُنصح بطبقة مانعة للانزلاق.",
     mod="bedroom")
proc("RUG-MED-CRV-200", "rug", "textiles", "CRV", "Round medallion wool rug, navy and ivory, 200 cm",
     "سجادة صوف دائرية بميدالية وسطية، كحلي وعاجي، 200 سم", "rug_round", {"Dm": 2.0, "t": 0.012},
     {"fabric": [MED]}, {"fabric": MED}, MC_, ENT + ["living", "dining"], "premium", 3400, C(),
     "Round rug diameter 2000 mm, pile 12 mm: hand-tufted cut-pile wool, navy field with an ivory eight-lobed central medallion outlined in gold, leaf ring and ivory border band; sized for a foyer under a round centre table.",
     "سجادة دائرية بقطر 2000 مم وارتفاع وبر 12 مم: صوف بوبر مقصوص معقود يدويًا، أرضية كحلية مع ميدالية وسطية عاجية بثمانية فصوص محددة بالذهبي، حلقة أوراق، وحزام إطار عاجي؛ مقاسها مناسب لمدخل تحت طاولة دائرية.",
     mod="bedroom")
proc("RUG-COI-STR-090", "rug", "textiles", "STR", "Natural coir door mat, 60 x 90",
     "دواسة باب من ألياف جوز الهند الطبيعية، 60 × 90", "rug_plain", {"W": 0.6, "L": 0.9, "t": 0.018},
     {"fabric": [COI]}, {"fabric": COI}, MC_ + ["modern", "scandinavian", "warm_contemporary"], ENT, "economy", 140, C(),
     "Door mat 600 x 900 x 18 mm: natural coir bristles tufted into a black PVC backing; inside the main door.",
     "دواسة باب 600 × 900 × 18 مم: ألياف جوز الهند الطبيعية مزروعة في قاعدة PVC سوداء؛ توضع داخل الباب الرئيسي.",
     mod="bedroom")

# ================================================================== ARCHITECTURAL
proc("DOR-PNL-CLS-090", "door", "architectural", "CLS", "Six-panel interior door set with architrave, 90 x 220",
     "طقم باب داخلي بست حشوات مع إطار زخرفي، 90 × 220", "door_panel", {},
     {"door": WOOD, "frame": WOOD, "handle": [BRS, BLK]}, {"door": PW, "frame": PW, "handle": BRS}, MC_, ENT + ["living", "master_bedroom", "majlis"], "premium", 2600, C(0.9),
     "Interior door set: solid-core leaf 900 x 2200 x 45 mm with six raised moulded panels, white satin lacquer; lining for a 150 mm wall, 80 mm moulded architrave with bead and cap on the room side; three brass hinges, sash lock, aged-brass lever on rose. Structural opening about 960 x 2230 mm.",
     "طقم باب داخلي: ضلفة مصمتة 900 × 2200 × 45 مم بست حشوات بارزة بإطارات، لاكيه أبيض نصف لامع؛ حلق لجدار 150 مم، وإطار زخرفي 80 مم بحافة وغطاء من جهة الغرفة؛ ثلاث مفصلات نحاسية، قفل، ومقبض نحاسي معتّق على قاعدة دائرية. فتحة إنشائية حوالي 960 × 2230 مم.",
     vgrain=["door", "frame"])
proc("DOR-DBL-CLS-180", "door", "architectural", "CLS", "Solid walnut double entrance door set, 180 x 280",
     "طقم باب مدخل رئيسي مزدوج من الجوز الصلب، 180 × 280", "door_double", {},
     {"door": WOOD, "frame": WOOD, "handle": [BRS, BLK], "threshold": STONE}, {"door": WAL, "frame": WAL, "handle": BRS, "threshold": MB}, MC_ + ["modern_arabic"], ENT, "luxury", 18500, C(1.2, 1.2),
     "Main entrance door set: two solid walnut leaves 900 x 2800 x 65 mm with three tiers of raised moulded panels, 250 mm wall frame with 140 mm moulded architrave and cornice, black marble threshold, aged-brass pull handles 800 mm, multipoint lock (security hardware to the joiner's specification). Opening about 1920 x 2840 mm.",
     "طقم باب مدخل رئيسي: ضلفتان من الجوز الصلب 900 × 2800 × 65 مم بثلاثة مستويات من الحشوات البارزة، حلق لجدار 250 مم مع إطار زخرفي 140 مم وكورنيش، عتبة رخام أسود، مقابض سحب نحاسية معتّقة بطول 800 مم، وقفل متعدد النقاط (التجهيزات الأمنية حسب مواصفات النجار). الفتحة حوالي 1920 × 2840 مم.",
     vgrain=["door", "frame"])
proc("WPN-BOI-CLS-120", "wall_panel", "architectural", "CLS", "Boiserie wall panelling bay with dado rail, 120 x 260",
     "وحدة تجليد جداري (بواسري) مع حزام وسطي، 120 × 260", "boiserie_panel", {},
     {"panel": WOOD}, {"panel": PW}, MC_, ENT + ["living", "dining", "master_bedroom", "majlis"], "mid", 780, C(),
     "One boiserie bay 1200 x 2600 mm (repeat side by side): 12 mm MDF backing, moulded dado rail at 900 mm, skirting 120 mm, a low and a tall applied moulded panel, primed and painted white satin on site. Price per bay supplied and installed.",
     "وحدة تجليد جداري واحدة 1200 × 2600 مم (تتكرر جنبًا إلى جنب): ظهر MDF بسماكة 12 مم، حزام وسطي مشكّل على ارتفاع 900 مم، وزرة 120 مم، وحشوتان بإطارات بارزة (منخفضة وطويلة)، تُدهن بالأبيض نصف اللامع في الموقع. السعر للوحدة شاملًا التوريد والتركيب.")
proc("CRN-COV-CLS-240", "cornice", "architectural", "CLS", "Classic cove cornice, 120 x 150 mm, 2.4 m length",
     "كورنيش سقف كلاسيكي مقعّر، 120 × 150 مم، طول 2.4 م", "cornice", {},
     {"panel": [PW]}, {"panel": PW}, MC_ + ["modern_arabic"], ENT + ["living", "dining", "majlis", "master_bedroom"], "economy", 140, C(),
     "Cornice (crown moulding) 120 mm projection x 150 mm drop, cove with steps and fillets, high-density polyurethane, paint-ready; per 2.4 m length, fixed with adhesive and joint filler.",
     "كورنيش سقف ببروز 120 مم وارتفاع 150 مم، مقعّر مع درجات وأشرطة، بولي يوريثان عالي الكثافة جاهز للدهان؛ السعر لكل طول 2.4 م، ويُثبت بلاصق ومعجون فواصل.")
proc("SKR-TOR-CLS-240", "skirting", "architectural", "CLS", "Classic torus skirting, 150 mm, 2.4 m length",
     "وزرة كلاسيكية بحافة مستديرة، 150 مم، طول 2.4 م", "skirting", {},
     {"panel": WOOD}, {"panel": PW}, MC_, ENT + ["living", "dining", "majlis", "master_bedroom"], "economy", 95, C(),
     "Skirting board 150 x 18 mm with torus-and-ogee top, primed MDF, painted white satin; per 2.4 m length.",
     "وزرة 150 × 18 مم بحافة علوية مستديرة ومقوسة، MDF معالج بأساس ومدهون بالأبيض نصف اللامع؛ السعر لكل طول 2.4 م.")

json.dump({"batch": "06-entrance-modern-classic",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail and joinery ranges for comparable products (Home Centre, Pan Home, Riyadh and Jeddah joinery workshops, marble suppliers), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_06_entrance_classic.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
