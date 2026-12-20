"""Writes batch_14_dining_scandi.json (dining, Scandinavian, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_14.py
40 procedural designs (owned): 32 new builders in tools/procedural/scandi_dining.py, 8 reused.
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
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="scandi_dining"):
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
DN = ["dining"]
LW = [WOK, OAK, OAK49, SMK]          # light woods first
PNT = [PWH, PSG, CHRP]
UPF = [FOG, STN, OAT, CHRF, SGEF, BCL]
MET = [PWH, PBK]

TCK, CRD_, NSR, NRD = "MAT-FAB-TCK-001", "MAT-CRD-PAP-001", "MAT-TEX-NSR-001", "MAT-ART-NRD-001"
WAX = "MAT-WAX-IVR-001"
SEAT = UPF + [TCK]

# ================================================================== TABLES
proc("DTB-EXT-STR-180", "dining_table", "furniture", "STR", "Extending oak dining table, 180 to 230 cm",
     "طاولة طعام قابلة للتمديد من البلوط، 180 إلى 230 سم", "table_extend", {},
     {"top": LW, "body": LW, "legs": LW}, {"top": WOK, "body": WOK, "legs": WOK}, SC + ["warm_contemporary"], DN, "premium", 5900, C(0.9, 0.9, 0.6, 0.6),
     "Extending dining table shown closed, {dims}: 30 mm solid-oak top in white-oiled finish with softened corners, split at the centre over a 500 mm butterfly leaf stored in the frame (opens to 2300 mm, seats 6 to 8), recessed apron, four solid-oak round tapered legs.",
     "طاولة طعام قابلة للتمديد معروضة مغلقة، {dims}: سطح من البلوط الصلب بسماكة 30 مم بتشطيب الزيت الأبيض وزوايا ناعمة، مقسوم في المنتصف فوق امتداد فراشة بعرض 500 مم مخزن داخل الإطار (تمتد إلى 2300 مم وتتسع لـ 6 إلى 8 أشخاص)، وإطار غائر، وأربع أرجل دائرية مستدقة من البلوط الصلب.")
proc("DTB-RND-CRV-110", "dining_table", "furniture", "CRV", "Round oak dining table on splayed legs, 110 cm",
     "طاولة طعام دائرية من البلوط على أرجل مائلة، 110 سم", "table_round_splay", {},
     {"top": LW + [PWH], "legs": LW}, {"top": WOK, "legs": WOK}, SC, DN + ["living"], "mid", 3400, C(0.9, 0.9, 0.9, 0.9),
     "Round dining table, {dims}: 28 mm solid-oak top with a chamfered underside edge in white-oiled finish, ring apron, four splayed round solid-oak legs; seats 4.",
     "طاولة طعام دائرية، {dims}: سطح من البلوط الصلب بسماكة 28 مم بحافة سفلية مشطوفة وتشطيب الزيت الأبيض، وإطار دائري، وأربع أرجل دائرية مائلة من البلوط الصلب؛ تتسع لـ 4 أشخاص.")
proc("DTB-OVL-CRV-200", "dining_table", "furniture", "CRV", "Oval solid-oak dining table, 200 cm",
     "طاولة طعام بيضاوية من البلوط الصلب، 200 سم", "table_oval", {},
     {"top": LW, "legs": LW}, {"top": OAK49, "legs": OAK49}, SC + ["warm_contemporary"], DN, "premium", 6800, C(0.9, 0.9, 0.6, 0.6),
     "Oval dining table, {dims}: 30 mm solid-oak super-elliptic top in natural matt lacquer, slim inset apron, four splayed round legs set towards the ends so six chairs fit without straddling a leg; seats 6.",
     "طاولة طعام بيضاوية، {dims}: سطح من البلوط الصلب بسماكة 30 مم بشكل بيضاوي مربع الأطراف وورنيش طبيعي مطفي، وإطار رفيع غائر، وأربع أرجل دائرية مائلة قريبة من الطرفين لتتسع لستة كراسي دون أن تعيق أي رجل الجالس؛ تتسع لـ 6 أشخاص.")
proc("DTB-TRS-STR-220", "dining_table", "furniture", "STR", "Solid oak trestle dining table, 220 cm",
     "طاولة طعام من البلوط الصلب على حوامل، 220 سم", "desk_trestle", {"W": 2.20, "D": 0.95, "H": 0.75, "top_t": 0.035},
     {"top": LW, "legs": LW, "metal": [PBK]}, {"top": OAK49, "legs": OAK49, "metal": PBK}, SC + ["warm_contemporary"], DN, "premium", 5200, C(0.9, 0.9, 0.6, 0.6),
     "Trestle dining table, {dims}: 35 mm solid-oak top in natural matt lacquer on two A-frame solid-oak trestles tied by a black steel stretcher; ends free for a chair at each end; seats 8. Knocks down for delivery.",
     "طاولة طعام على حوامل، {dims}: سطح من البلوط الصلب بسماكة 35 مم بورنيش طبيعي مطفي على حاملين على شكل A من البلوط الصلب يربطهما قضيب من الصلب الأسود؛ الطرفان خاليان لكرسي في كل طرف؛ تتسع لـ 8 أشخاص. قابلة للفك للتوصيل.", mod="scandi_office")
proc("DTB-DRP-STR-120", "dining_table", "furniture", "STR", "Gateleg drop-leaf table, oak, 40 to 120 cm",
     "طاولة بجناحين قابلين للطي على أرجل بوابية، بلوط، 40 إلى 120 سم", "table_dropleaf", {},
     {"top": LW + [PWH], "body": LW + [PWH], "legs": LW + [PWH]}, {"top": WOK, "body": WOK, "legs": WOK}, SC, DN + ["living", "entrance"], "mid", 2300, C(0.8, 0.8, 0.2, 0.2),
     "Gateleg table shown open, {dims}: oak-veneered top with two rounded leaves on swing-out gate legs, solid-oak legs and stretchers; folds to 400 x 800 mm against a wall; seats 4 open, 2 with one leaf.",
     "طاولة بأرجل بوابية معروضة مفتوحة، {dims}: سطح بقشرة البلوط بجناحين مستديرين على أرجل بوابية تدور للخارج، وأرجل وعوارض من البلوط الصلب؛ تطوى إلى 400 × 800 مم بجانب الجدار؛ تتسع لـ 4 أشخاص مفتوحة، ولشخصين بجناح واحد.")

# ================================================================== SEATING
proc("DCH-CRD-CRV-052", "chair", "furniture", "CRV", "Oak dining chair with curved crest rail and paper-cord seat",
     "كرسي طعام من البلوط بعارضة علوية منحنية ومقعد من الحبل الورقي", "chair_cord", {},
     {"wood": LW + [PBK], "legs": LW + [PBK], "seat": [CRD_]}, {"wood": OAK49, "legs": OAK49, "seat": CRD_}, SC, DN, "mid", 1450, C(0.6, 0.3, 0, 0),
     "Dining chair, {dims}, seat height 450 mm: solid oak in natural matt lacquer, back legs rising into a steam-bent curved crest rail with a centre splat, hand-woven natural paper-cord seat on round rails. Original design for this library.",
     "كرسي طعام، {dims}، ارتفاع المقعد 450 مم: بلوط صلب بورنيش طبيعي مطفي، والأرجل الخلفية ترتفع لتتصل بعارضة علوية منحنية بالبخار مع لوح أوسط، ومقعد منسوج يدويًا من الحبل الورقي الطبيعي على عوارض دائرية. تصميم أصلي لهذه المكتبة.", seats=1, seat_h=0.45)
proc("DCH-BNT-CRV-050", "chair", "furniture", "CRV", "Oak dining chair with bent backrest and upholstered seat",
     "كرسي طعام من البلوط بظهر منحنٍ ومقعد منجد", "chair_bentback", {},
     {"wood": LW, "legs": LW, "seat": SEAT}, {"wood": WOK, "legs": WOK, "seat": FOG}, SC + ["modern"], DN, "mid", 1050, C(0.6, 0.3, 0, 0),
     "Dining chair, {dims}, seat height 465 mm: four splayed solid-oak legs on a seat frame, upholstered seat pad in fog-grey woven fabric (removable cover), curved bent-oak backrest on two rising back posts.",
     "كرسي طعام، {dims}، ارتفاع المقعد 465 مم: أربع أرجل مائلة من البلوط الصلب على إطار المقعد، ووسادة مقعد منجدة بقماش منسوج رمادي ضبابي (غطاء قابل للفك)، وظهر منحنٍ من البلوط المثني على قائمين خلفيين.", seats=1, seat_h=0.465)
proc("DCH-CAR-CRV-058", "chair", "furniture", "CRV", "Oak dining armchair (carver) with upholstered seat",
     "كرسي طعام بمساند ذراعين من البلوط بمقعد منجد", "chair_carver", {},
     {"wood": LW, "legs": LW, "seat": SEAT}, {"wood": OAK49, "legs": OAK49, "seat": FOG}, SC + ["warm_contemporary"], DN, "premium", 1650, C(0.6, 0.3, 0.1, 0.1),
     "Dining armchair for the table ends, {dims}, seat height 465 mm, arm height 660 mm (sits at the table end; the arms do not slide under a standard 80 mm apron): solid-oak frame, flat arms on the front legs, curved crest rail with three slats, upholstered seat pad in fog-grey woven fabric.",
     "كرسي طعام بذراعين لطرفي الطاولة، {dims}، ارتفاع المقعد 465 مم وارتفاع الذراع 660 مم (يوضع عند طرف الطاولة؛ لا تدخل الذراعان تحت إطار قياسي بارتفاع 80 مم): إطار من البلوط الصلب، ومساند ذراعين مسطحة على الأرجل الأمامية، وعارضة علوية منحنية بثلاثة ألواح، ووسادة مقعد منجدة بقماش منسوج رمادي ضبابي.", seats=1, seat_h=0.465)
proc("DCH-PLY-CRV-048", "chair", "furniture", "CRV", "Stacking chair, oak plywood on black steel",
     "كرسي قابل للتكديس، خشب رقائقي بقشرة البلوط على صلب أسود", "chair_ply_stack", {},
     {"wood": LW + [PWH, PSG], "metal": [PBK, PWH], "trim": [PBK]}, {"wood": WOK, "metal": PBK, "trim": PBK}, SC + ["modern"], DN + ["home_office"], "economy", 690, C(0.6, 0.3, 0, 0),
     "Stacking chair, {dims}, seat height 460 mm: moulded oak-veneered plywood seat and curved back on a 21 mm black powder-coated steel tube frame, felt glides; stacks 6 high.",
     "كرسي قابل للتكديس، {dims}، ارتفاع المقعد 460 مم: مقعد وظهر منحنٍ من الخشب الرقائقي المصبوب بقشرة البلوط على إطار من أنابيب الصلب المطلي بالبودرة السوداء بقطر 21 مم، ولبادات أسفل الأرجل؛ يكدس حتى 6 كراسي.", seats=1, seat_h=0.46)
proc("DCH-LDR-CRV-046", "chair", "furniture", "CRV", "Painted ladder-back chair with paper-cord seat",
     "كرسي بظهر سلمي مدهون بمقعد من الحبل الورقي", "chair_ladder", {},
     {"wood": [PSG, PWH, CHRP] + LW, "legs": [PSG, PWH, CHRP] + LW, "seat": [CRD_]}, {"wood": PSG, "legs": PSG, "seat": CRD_}, SC, DN + ["entrance", "master_bedroom"], "mid", 980, C(0.6, 0.3, 0, 0),
     "Ladder-back chair, {dims}, seat height 450 mm: solid beech, turned legs, three curved ladder slats, double front stretchers, painted sage (white or charcoal on request), hand-woven natural paper-cord seat.",
     "كرسي بظهر سلمي، {dims}، ارتفاع المقعد 450 مم: خشب الزان الصلب، وأرجل مخروطة، وثلاثة ألواح منحنية في الظهر، وعارضتان أماميتان، مدهون بلون المريمية (أبيض أو فحمي عند الطلب)، ومقعد منسوج يدويًا من الحبل الورقي الطبيعي.", seats=1, seat_h=0.45)
proc("BEN-PLK-STR-160", "bench", "furniture", "STR", "Solid oak plank dining bench, 160 cm",
     "مقعد طعام طويل من لوح البلوط الصلب، 160 سم", "bench_plank", {},
     {"wood": LW, "legs": LW}, {"wood": OAK49, "legs": OAK49}, SC + ["warm_contemporary"], DN + ["entrance"], "mid", 1600, C(0.4, 0.4, 0, 0),
     "Backless dining bench, {dims}, seat height 450 mm: 40 mm solid-oak plank seat with eased edges in natural matt lacquer on four splayed round legs with a long centre stretcher; seats 2 to 3; pairs with DTB-EXT-STR-180 and DTB-TRS-STR-220.",
     "مقعد طعام بلا ظهر، {dims}، ارتفاع المقعد 450 مم: لوح من البلوط الصلب بسماكة 40 مم بحواف ناعمة وورنيش طبيعي مطفي على أربع أرجل دائرية مائلة بعارضة وسطى طويلة؛ يتسع لشخصين إلى ثلاثة؛ يناسب DTB-EXT-STR-180 وDTB-TRS-STR-220.", seats=3, seat_h=0.45)
proc("BEN-BCK-STR-140", "bench", "furniture", "STR", "Oak dining bench with slatted back and cushion, 140 cm",
     "مقعد طعام من البلوط بظهر شرائح ووسادة، 140 سم", "bench_back", {},
     {"wood": LW, "legs": LW, "fabric": SEAT}, {"wood": WOK, "legs": WOK, "fabric": TCK}, SC, DN + ["entrance"], "mid", 2900, C(0.5, 0, 0, 0),
     "Dining bench with back, {dims}, seat height 450 mm: solid-oak frame, slatted back leaning 8 degrees, slatted deck, loose seat cushion in washed ticking-stripe linen with welted edges; seats 2.",
     "مقعد طعام بظهر، {dims}، ارتفاع المقعد 450 مم: إطار من البلوط الصلب، وظهر من الشرائح مائل 8 درجات، وقاعدة شرائح، ووسادة مقعد منفصلة من الكتان المغسول بخطوط زرقاء بحواف مبرْوزة؛ يتسع لشخصين.", seats=2, seat_h=0.45)

# ================================================================== STORAGE
proc("SBD-OAK-STR-180", "sideboard", "furniture", "STR", "Oak and white sideboard with drawers, 180 cm",
     "بوفيه من البلوط والأبيض بأدراج، 180 سم", "sideboard_scandi", {},
     {"body": LW, "door": PNT + LW, "drawer": LW + PNT, "legs": LW}, {"body": WOK, "door": PWH, "drawer": WOK, "legs": WOK}, SC, DN + ["living"], "premium", 5400, C(0.9, 0, 0, 0),
     "Sideboard, {dims}: oak-veneered carcass on a solid-oak leg frame, two white lacquered doors (adjustable shelf behind each) either side of three oak drawers, all handle-less with finger notches, soft-close hinges and runners.",
     "بوفيه، {dims}: هيكل بقشرة البلوط على إطار أرجل من البلوط الصلب، وبابان مطليان باللاكيه الأبيض (خلف كل منهما رف قابل للتعديل) على جانبي ثلاثة أدراج من البلوط، كلها بلا مقابض بتجاويف للأصابع، ومفصلات ومجاري إغلاق هادئ.")
proc("CAB-HIB-STR-100", "cabinet", "furniture", "STR", "Oak highboard with glass upper doors, 100 cm",
     "خزانة عالية من البلوط بأبواب علوية زجاجية، 100 سم", "cabinet_highboard", {},
     {"body": LW + PNT, "door": LW + PNT, "glass": [GLS], "legs": LW}, {"body": WOK, "door": WOK, "glass": GLS, "legs": WOK}, SC, DN + ["living"], "premium", 4200, C(0.9, 0, 0, 0),
     "Highboard, {dims}: oak-veneered cabinet on four round oak legs, upper section with clear tempered-glass doors in slim oak frames and a glass shelf, lower section with two handle-less doors and an adjustable shelf. Fix to the wall with the anti-tip kit.",
     "خزانة عالية، {dims}: خزانة بقشرة البلوط على أربع أرجل دائرية من البلوط، والقسم العلوي بأبواب من الزجاج المقسى الشفاف في إطارات بلوط رفيعة ورف زجاجي، والقسم السفلي ببابين بلا مقابض ورف قابل للتعديل. تُثبت بالجدار بطقم منع الانقلاب.")
proc("CAB-VIT-STR-080", "cabinet", "furniture", "STR", "Solid oak glass vitrine, 80 cm",
     "خزانة عرض زجاجية من البلوط الصلب، 80 سم", "display_vitrine", {},
     {"wood": LW + [PBK], "legs": LW + [PBK], "glass": [GLS]}, {"wood": WOK, "legs": WOK, "glass": GLS}, SC + ["modern"], DN + ["living"], "premium", 3900, C(0.8, 0, 0, 0),
     "Glass vitrine, {dims}: solid-oak posts, top and base, clear tempered glass on three sides and in the hinged front door (oak pull), three 8 mm glass shelves; LED strip under the top on request. Fix to the wall with the anti-tip kit.",
     "خزانة عرض زجاجية، {dims}: قوائم وسطح وقاعدة من البلوط الصلب، وزجاج مقسى شفاف على ثلاثة جوانب وفي الباب الأمامي المفصلي (بمقبض بلوط)، وثلاثة رفوف زجاجية بسماكة 8 مم؛ شريط LED أسفل السطح عند الطلب. تُثبت بالجدار بطقم منع الانقلاب.")
proc("SHF-PLR-STR-100", "shelf", "furniture", "STR", "Wall-hung oak plate rack, 100 cm",
     "رف أطباق جداري من البلوط، 100 سم", "plate_rack", {},
     {"wood": LW + [PWH, PSG], "side": LW + [PWH, PSG], "ceramic": [CER]}, {"wood": WOK, "side": WOK, "ceramic": CER}, SC, DN, "economy", 950, C(),
     "Plate rack, {dims}: solid oak, shaped sides, top shelf, lower shelf with a double row of oak dowels that hold plates upright, hanging rail for fixing to solid or block wall. Plates and bowls shown for styling.",
     "رف أطباق، {dims}: بلوط صلب، وجانبان مشكلان، ورف علوي، ورف سفلي بصفين من الأوتاد الخشبية لتثبيت الأطباق رأسيًا، وعارضة تعليق للتثبيت على جدار مصمت أو بلوك. الأطباق والأوعية للتنسيق.", vgrain=["side"])
proc("TRL-SRV-STR-075", "trolley", "furniture", "STR", "Oak serving trolley with two trays",
     "عربة تقديم من البلوط بصينيتين", "trolley_serving_oak", {},
     {"wood": LW, "legs": LW, "metal": [PBK], "trim": [PBK]}, {"wood": WOK, "legs": WOK, "metal": PBK, "trim": PBK}, SC, DN + ["living"], "mid", 1350, C(),
     "Serving trolley, {dims}: two solid-oak trays with raised rims on four round oak legs, two 120 mm wheels with grey rubber tyres at one end, oak push bar at the other.",
     "عربة تقديم، {dims}: صينيتان من البلوط الصلب بحواف مرتفعة على أربع أرجل دائرية من البلوط، وعجلتان بقطر 120 مم بإطارات مطاطية رمادية في طرف، ومقبض دفع من البلوط في الطرف الآخر.")
proc("CNS-OAK-STR-120", "console", "furniture", "STR", "Oak dining console with drawers, 120 cm",
     "كونسول طعام من البلوط بأدراج، 120 سم", "console_scandi", {},
     {"top": LW, "body": LW + PNT, "drawer": LW + PNT, "legs": LW}, {"top": WOK, "body": WOK, "drawer": WOK, "legs": WOK}, SC, DN + ["entrance", "living"], "mid", 2200, C(0.8, 0, 0, 0),
     "Console, {dims}: solid-oak top, slim apron with two handle-less drawers (cutlery inserts on request), lower slatted shelf, four round tapered legs.",
     "كونسول، {dims}: سطح من البلوط الصلب، وإطار رفيع بدرجين بلا مقابض (فواصل أدوات المائدة عند الطلب)، ورف سفلي من الشرائح، وأربع أرجل دائرية مستدقة.")

# ================================================================== LIGHTING
proc("PND-OPL-CRV-040", "pendant", "lighting", "CRV", "Opal glass globe pendant with oak neck, 40 cm",
     "ثريا معلقة كروية من الزجاج الأوبال برقبة بلوط، 40 سم", "pendant_opal_oak", {},
     {"glass": [OPL], "wood": LW, "metal": MET, "trim": [PWH, PBK], "bulb": [BLB]}, {"glass": OPL, "wood": WOK, "metal": PWH, "trim": PWH, "bulb": BLB}, SC + ["modern"], DN + ["living", "entrance"], "mid", 890, C(),
     "Pendant, {dims} at 900 mm drop: mouth-blown opal glass globe with a turned solid-oak neck, white textile cable and canopy; E27 LED 8 W 2700 K, dimmable. Hang 700 to 800 mm above the table top. Hard-wired.",
     "ثريا معلقة، {dims} بتدلٍ 900 مم: كرة من الزجاج الأوبال المنفوخ بالفم برقبة مخروطة من البلوط الصلب، وكابل نسيجي أبيض وقاعدة سقف؛ لمبة LED E27 بقدرة 8 واط و2700 كلفن قابلة للتعتيم. تُعلق على ارتفاع 700 إلى 800 مم فوق سطح الطاولة. توصيل مباشر.")
proc("PND-CNE-CRV-045", "pendant", "lighting", "CRV", "White cone pendant with oak crown, 45 cm",
     "ثريا معلقة مخروطية بيضاء بتاج من البلوط، 45 سم", "pendant_cone_white", {},
     {"metal": MET + [PSG], "wood": LW, "trim": [PWH, PBK], "bulb": [BLB]}, {"metal": PWH, "wood": WOK, "trim": PWH, "bulb": BLB}, SC, DN + ["living"], "economy", 650, C(),
     "Pendant, {dims} at 900 mm drop: spun aluminium cone shade in matt white (white inside for glare-free downlight), turned oak crown, textile cable and canopy; E27 LED 8 W 2700 K. Hard-wired.",
     "ثريا معلقة، {dims} بتدلٍ 900 مم: غطاء مخروطي من الألمنيوم المشكل بالدوران بلون أبيض مطفي (أبيض من الداخل لإضاءة سفلية بلا وهج)، وتاج مخروط من البلوط، وكابل نسيجي وقاعدة سقف؛ لمبة LED E27 بقدرة 8 واط و2700 كلفن. توصيل مباشر.")
proc("PND-LNR-STR-120", "pendant", "lighting", "STR", "Linear oak LED pendant, 120 cm",
     "ثريا معلقة خطية من البلوط بإضاءة LED، 120 سم", "pendant_linear_oak", {},
     {"wood": LW, "glass": [OPL], "metal": MET, "trim": [PWH, PBK]}, {"wood": WOK, "glass": OPL, "metal": PWH, "trim": PWH}, SC + ["modern"], DN + ["home_office"], "premium", 1800, C(),
     "Linear pendant for 180 to 230 cm tables, {dims} at 900 mm drop: solid-oak bar with an opal acrylic diffuser, integrated LED 24 W 2700 K 2000 lm, dimmable (0-10 V or phase), two textile cables to slim white canopies. Hard-wired.",
     "ثريا خطية للطاولات بطول 180 إلى 230 سم، {dims} بتدلٍ 900 مم: قضيب من البلوط الصلب بناشر أكريليك أوبال، وإضاءة LED مدمجة بقدرة 24 واط و2700 كلفن و2000 لومن قابلة للتعتيم (0-10 فولت أو بالطور)، وكابلان نسيجيان إلى قاعدتي سقف بيضاوين رفيعتين. توصيل مباشر.")
proc("PND-TRI-STR-090", "pendant", "lighting", "STR", "Trio pendant, opal domes on oak cups, 90 cm",
     "ثريا ثلاثية، قباب زجاج أوبال على أكواب بلوط، 90 سم", "pendant_trio", {},
     {"glass": [OPL], "wood": LW, "metal": MET, "trim": [PWH, PBK], "bulb": [BLB]}, {"glass": OPL, "wood": WOK, "metal": PWH, "trim": PWH, "bulb": BLB}, SC, DN + ["entrance"], "mid", 1450, C(),
     "Cluster pendant, {dims} at 1000 mm drop: three 200 mm opal glass domes on turned oak cups hung at staggered drops from a white linear canopy (drops adjustable on site); 3 x G9 LED 3 W 2700 K. Hard-wired.",
     "ثريا عنقودية، {dims} بتدلٍ 1000 مم: ثلاث قباب من الزجاج الأوبال بقطر 200 مم على أكواب مخروطة من البلوط معلقة بارتفاعات متدرجة من قاعدة سقف خطية بيضاء (الارتفاعات قابلة للتعديل في الموقع)؛ 3 لمبات LED G9 بقدرة 3 واط و2700 كلفن. توصيل مباشر.")
proc("WSC-OPL-CRV-020", "wall_light", "lighting", "CRV", "Oak and opal globe wall light",
     "إضاءة جدارية من البلوط بكرة أوبال", "sconce_oak_opal", {},
     {"wood": LW, "glass": [OPL], "metal": MET, "bulb": [BLB]}, {"wood": WOK, "glass": OPL, "metal": PWH, "bulb": BLB}, SC, DN + ["entrance", "master_bedroom"], "economy", 520, C(),
     "Wall light, {dims}: solid-oak back plate, short white steel arm, 150 mm opal glass globe; G9 LED 3 W 2700 K. Mount centre at 1700 to 1800 mm beside a sideboard or mirror. Hard-wired.",
     "إضاءة جدارية، {dims}: لوح خلفي من البلوط الصلب، وذراع قصيرة من الصلب الأبيض، وكرة من الزجاج الأوبال بقطر 150 مم؛ لمبة LED G9 بقدرة 3 واط و2700 كلفن. يُركب مركزها على ارتفاع 1700 إلى 1800 مم بجانب بوفيه أو مرآة. توصيل مباشر.")
proc("TLP-CDL-CRV-028", "table_lamp", "lighting", "CRV", "Cordless rechargeable table lamp, white and oak",
     "مصباح طاولة لاسلكي قابل للشحن، أبيض وبلوط", "lamp_cordless", {},
     {"wood": LW, "metal": MET + [PSG], "bulb": [BLB]}, {"wood": WOK, "metal": PWH, "bulb": BLB}, SC + ["modern"], DN + ["living", "master_bedroom"], "economy", 420, C(),
     "Cordless table lamp, {dims}: white powder-coated steel dome shade and stem on a turned solid-oak base, integrated LED 2.5 W 2700 K, three-step touch dimmer, battery about 10 hours, USB-C charging. IP44.",
     "مصباح طاولة لاسلكي، {dims}: غطاء قبة وساق من الصلب المطلي بالبودرة البيضاء على قاعدة مخروطة من البلوط الصلب، وإضاءة LED مدمجة بقدرة 2.5 واط و2700 كلفن، ومعتم لمسي بثلاث درجات، وبطارية نحو 10 ساعات، وشحن USB-C. حماية IP44.")

# ================================================================== TEXTILES
proc("RUG-NSR-STR-340", "rug", "textiles", "STR", "Striped flat-weave wool dining rug, 240 x 340",
     "سجادة طعام صوف منسوجة مسطحة مخططة، 240 × 340", "rug_plain", {"W": 2.4, "L": 3.4, "t": 0.008},
     {"fabric": [NSR, SCN, "MAT-TEX-HRB-001"]}, {"fabric": NSR}, SC, DN + ["living"], "premium", 3800, C(),
     "Flat-weave dining rug, {dims}: hand-loomed wool on a cotton warp, ivory with wide oat bands, paired charcoal pinstripes and sage end bands, charcoal bound edges; 8 mm and flat so chairs slide easily. Sized for a 180 to 220 cm table with chairs pulled out. Original design for this library.",
     "سجادة طعام منسوجة مسطحة، {dims}: صوف منسوج يدويًا على سدى قطني، عاجي بأشرطة شوفانية عريضة وخطوط فحمية رفيعة مزدوجة وأشرطة طرفية بلون المريمية، وحواف مثبتة باللون الفحمي؛ بسماكة 8 مم ومسطحة لتنزلق الكراسي بسهولة. مقاسها لطاولة 180 إلى 220 سم مع سحب الكراسي. تصميم أصلي لهذه المكتبة.", mod="bedroom")
proc("CUR-NAT-STR-140", "curtain", "textiles", "STR", "Natural linen curtain panel, 140 cm",
     "لوح ستارة من الكتان الطبيعي، 140 سم", "curtain", {"W": 1.40, "H": 2.70, "seed": 14},
     {"fabric": [LIN, WHT, FOG, OAT]}, {"fabric": LIN}, SC, DN + ["living", "master_bedroom"], "economy", 450, C(),
     "Curtain panel, {dims}: washed linen-look fabric in natural beige, unlined (light-filtering), ripple-fold heading on a ceiling track, 100% fullness, weighted hem. Price per panel; track not included.",
     "لوح ستارة، {dims}: قماش بمظهر الكتان المغسول بلون بيج طبيعي، بلا بطانة (مخفف للضوء)، برأس تموجي على سكة سقفية، وامتلاء 100%، وحافة سفلية مثقلة. السعر للوح؛ السكة غير مشمولة.", mod="drape")
proc("BLD-RMN-STR-120", "blind", "textiles", "STR", "Linen Roman blind, 120 cm",
     "ستارة رومانية من الكتان، 120 سم", "roman_blind", {},
     {"fabric": [LIN, WHT, FOG, TCK], "metal": MET}, {"fabric": WHT, "metal": PWH}, SC, DN + ["master_bedroom", "home_office"], "economy", 650, C(),
     "Roman blind shown part-lowered (950 mm), {dims}: off-white linen-look fabric with a cotton lining, three soft folds, white aluminium headrail with cord-lock and child-safety cleat. Made to measure; price for 1.2 x 1.6 m.",
     "ستارة رومانية معروضة منخفضة جزئيًا (950 مم)، {dims}: قماش بمظهر الكتان أبيض مكسور ببطانة قطنية، وثلاث طيات ناعمة، وسكة علوية من الألمنيوم الأبيض بقفل حبل ومثبت أمان للأطفال. تُصنع حسب المقاس؛ السعر لمقاس 1.2 × 1.6 م.")
proc("TRN-TCK-STR-200", "table_runner", "textiles", "STR", "Ticking-stripe linen table runner, 40 x 200",
     "مفرش طاولة طولي من الكتان بخطوط، 40 × 200", "table_runner", {"W": 0.40, "L": 2.00},
     {"fabric": [TCK, LIN, WHT, FOG]}, {"fabric": TCK}, SC, DN, "economy", 160, C(),
     "Table runner, {dims}: washed linen in off-white with an ink-blue ticking stripe, 15 mm double hems. For tables 1.8 to 2.4 m.",
     "مفرش طاولة طولي، {dims}: كتان مغسول أبيض مكسور بخطوط زرقاء حبرية، بحواف مزدوجة 15 مم. للطاولات من 1.8 إلى 2.4 م.", mod="dining_office")
proc("CUS-SEA-STR-040", "cushion", "textiles", "STR", "Chair seat pads with ties, set of two, 40 cm",
     "وسائد مقاعد كراسي بأربطة، طقم من اثنتين، 40 سم", "seat_pads", {},
     {"fabric": [TCK, FOG, LIN, SGEF, CHRF]}, {"fabric": TCK}, SC, DN + ["home_office"], "economy", 180, C(),
     "Seat pads, {dims} for the set as shown: two 40 x 40 cm pads, 35 mm foam, piped edges, two ties at the back corners, zipped removable covers in washed ticking-stripe linen. For DCH-CRD-CRV-052 and DCH-LDR-CRV-046.",
     "وسائد مقاعد، {dims} للطقم كما هو معروض: وسادتان بمقاس 40 × 40 سم، وإسفنج 35 مم، وحواف مبرْوزة، وربطتان في الزاويتين الخلفيتين، وأغطية قابلة للفك بسحاب من الكتان المغسول بخطوط. تناسب DCH-CRD-CRV-052 وDCH-LDR-CRV-046.")
proc("PLM-LIN-STR-045", "placemat", "textiles", "STR", "Linen placemats and napkins, set of four",
     "مفارش أطباق ومناديل من الكتان، طقم من أربعة", "placemats", {},
     {"fabric": [LIN, WHT, FOG, SGEF, TCK]}, {"fabric": LIN}, SC, DN, "economy", 190, C(),
     "Placemats, {dims} as stacked: four 45 x 33 cm washed linen placemats with mitred hems and matching napkins (two shown folded on top), machine washable.",
     "مفارش أطباق، {dims} مكدسة: أربعة مفارش من الكتان المغسول بمقاس 45 × 33 سم بحواف مشطوفة الزوايا ومناديل مطابقة (اثنان معروضان مطويين في الأعلى)، قابلة للغسل في الغسالة.")

# ================================================================== DECOR
proc("BWL-OAK-CRV-032", "bowl", "decor", "CRV", "Turned solid-oak serving bowl, 32 cm",
     "وعاء تقديم مخروط من البلوط الصلب، 32 سم", "bowl_turned", {},
     {"wood": LW}, {"wood": OAK49}, SC + ["warm_contemporary"], DN + ["living"], "economy", 320, C(),
     "Serving bowl, {dims}: turned from one piece of solid oak, low foot, food-safe oil finish; hand wash.",
     "وعاء تقديم، {dims}: مخروط من قطعة واحدة من البلوط الصلب، بقاعدة منخفضة، وتشطيب بزيت آمن للطعام؛ يُغسل يدويًا.")
proc("VAS-BUD-CRV-020", "vase", "decor", "CRV", "Stoneware bud vases, set of three",
     "مزهريات صغيرة من الخزف الحجري، طقم من ثلاث", "vases_bud", {},
     {"ceramic": [CER, CTR, PLS]}, {"ceramic": CER}, SC + ["modern"], DN + ["living", "master_bedroom"], "economy", 260, C(),
     "Bud vases, {dims} as grouped: tall bottle (255 mm), round flask (135 mm) and short cylinder (120 mm) in white-glazed stoneware.",
     "مزهريات صغيرة، {dims} كمجموعة: زجاجة طويلة (255 مم) وقارورة مستديرة (135 مم) وأسطوانة قصيرة (120 مم) من الخزف الحجري المزجج بالأبيض.")
proc("CDL-OAK-CRV-030", "candle_holder", "decor", "CRV", "Turned oak candle holders with taper candles, set of three",
     "حاملات شموع مخروطة من البلوط مع شموع رفيعة، طقم من ثلاثة", "candle_holders_oak", {},
     {"wood": LW + [PBK], "candle": [WAX, CER]}, {"wood": WOK, "candle": WAX}, SC, DN + ["living"], "economy", 240, C(),
     "Candle holders, {dims} as grouped: three turned solid-oak holders (70, 100 and 160 mm) for 22 mm taper candles; ivory unscented taper candles shown. Never leave burning candles unattended.",
     "حاملات شموع، {dims} كمجموعة: ثلاثة حاملات مخروطة من البلوط الصلب (70 و100 و160 مم) لشموع رفيعة بقطر 22 مم؛ الشموع الرفيعة العاجية بلا رائحة معروضة. لا تترك الشموع مشتعلة دون مراقبة.")
proc("DEC-TBW-CRV-028", "tableware", "decor", "CRV", "Stoneware place setting for styling",
     "طقم أطباق من الخزف الحجري للتنسيق", "tableware_set", {},
     {"ceramic": [CER, PLS, CTR]}, {"ceramic": CER}, SC + ["modern"], DN, "economy", 210, C(),
     "Place setting, {dims} as shown: dinner plate 270 mm, side plate 210 mm and bowl 150 mm in white reactive-glaze stoneware, with a second dinner plate; dishwasher safe. Price per setting.",
     "طقم مائدة لشخص، {dims} كما هو معروض: طبق رئيسي 270 مم، وطبق جانبي 210 مم، ووعاء 150 مم من الخزف الحجري بطلاء أبيض متفاعل، مع طبق رئيسي ثانٍ؛ آمن لغسالة الصحون. السعر لطقم واحد.")
proc("ART-NRD-STR-050", "art", "decor", "STR", "Framed print, Nordic lake, 50 x 70 in oak",
     "لوحة مطبوعة مؤطرة، بحيرة شمالية، 50 × 70 بإطار بلوط", "print_framed", {"W": 0.50, "H": 0.70, "mount": 0.0, "frame": 0.022, "depth": 0.025},
     {"panel": [NRD], "fabric": [WHT], "wood": LW + [PWH, PBK], "glass": [GLS]}, {"panel": NRD, "fabric": WHT, "wood": WOK, "glass": GLS}, SC, DN + ["living", "master_bedroom"], "economy", 420, C(),
     "Framed print, overall {dims}: original screen-print style design for this library (forest ridge, lake, sage meadow and a low ochre sun) in a white margin, giclee on 240 g matt paper, slim white-oiled oak frame, acrylic glazing, hung with D-rings.",
     "لوحة مؤطرة، الأبعاد الكلية {dims}: تصميم أصلي بأسلوب الطباعة الحريرية لهذه المكتبة (تلال غابات وبحيرة ومرج بلون المريمية وشمس مغرة منخفضة) بهامش أبيض، طباعة جيكلي على ورق مطفي 240 جم، وإطار رفيع من البلوط بزيت أبيض، وزجاج أكريليك، تُعلق بحلقات D.", mod="kids")
proc("MIR-OAK-CRV-060", "mirror", "decor", "CRV", "Round mirror in solid oak frame, 60 cm",
     "مرآة دائرية بإطار من البلوط الصلب، 60 سم", "mirror_round_oak", {},
     {"wood": LW + [PWH, PBK], "glass": [MIR]}, {"wood": WOK, "glass": MIR}, SC, DN + ["entrance", "master_bedroom"], "economy", 690, C(),
     "Wall mirror, {dims}: 4 mm silver mirror glass with safety backing in a solid-oak ring frame with a softened profile, French cleat for hanging.",
     "مرآة حائط، {dims}: زجاج مرآة فضي بسماكة 4 مم بطبقة أمان خلفية في إطار دائري من البلوط الصلب بحواف ناعمة، يُعلق بقطعة تثبيت مائلة.")
proc("DEC-CRF-CRV-025", "carafe", "decor", "CRV", "Glass water carafe with two tumblers",
     "دورق ماء زجاجي مع كوبين", "carafe_set", {},
     {"glass": [GLS, "MAT-GLS-BRZ-001"]}, {"glass": GLS}, SC + ["modern"], DN + ["master_bedroom"], "economy", 160, C(),
     "Water set, {dims} as grouped: 1 L mouth-blown clear borosilicate carafe and two 250 ml tumblers; dishwasher safe.",
     "طقم ماء، {dims} كمجموعة: دورق شفاف من زجاج البوروسيليكات المنفوخ بالفم سعة 1 لتر وكوبان سعة 250 مل؛ آمن لغسالة الصحون.")
proc("DEC-BRD-STR-050", "serving_board", "decor", "STR", "Solid oak serving board with handle, 50 cm",
     "لوح تقديم من البلوط الصلب بمقبض، 50 سم", "board_serving", {},
     {"wood": LW, "leather": [TAN, BLKL]}, {"wood": OAK49, "leather": TAN}, SC + ["warm_contemporary"], DN, "economy", 150, C(),
     "Serving board, {dims}: 22 mm edge-grain solid oak with a rounded handle and a tan leather hanging loop, food-safe oil finish; hand wash.",
     "لوح تقديم، {dims}: بلوط صلب بسماكة 22 مم بمقبض مستدير وحلقة تعليق من الجلد البني، وتشطيب بزيت آمن للطعام؛ يُغسل يدويًا.")

# ================================================================== ARCHITECTURAL
proc("WNS-BDB-STR-120", "wainscot", "architectural", "STR", "Painted beadboard wainscot, 1.2 m module, 1.1 m high",
     "تكسية جدارية سفلية بألواح مخددة مدهونة، وحدة 1.2 م، ارتفاع 1.1 م", "wainscot", {},
     {"panel": PNT + [PSG, "MAT-PNT-SKY-001"], "trim": PNT + [PSG, "MAT-PNT-SKY-001"]}, {"panel": PSG, "trim": PSG}, SC + ["modern_classic"], DN + ["entrance", "children_bedroom"], "mid", 780, C(),
     "Wainscot module, {dims}: 12 mm MDF tongue-and-groove beadboard at 100 mm centres, moulded dado cap at 1100 mm, 120 mm skirting, painted sage in washable eggshell (any colour). Bonded and pinned to the wall; price per 1.2 m module, supply and install (estimate).",
     "وحدة تكسية جدارية، {dims}: ألواح MDF مخددة بلسان وتجويف بسماكة 12 مم كل 100 مم، وحلية علوية على ارتفاع 1100 مم، ووزرة 120 مم، مدهونة بلون المريمية بطلاء نصف مطفي قابل للغسل (أي لون). تُلصق وتُثبت بالمسامير على الجدار؛ السعر لوحدة 1.2 م توريد وتركيب (تقدير).", vgrain=["panel"])
proc("BNQ-OAK-STR-220", "banquette", "architectural", "STR", "Built-in dining banquette with drawers, 2.2 m",
     "مقعد طعام مدمج بالجدار بأدراج، 2.2 م", "builtin_banquette", {"seat_h": 0.445},
     {"body": PNT + [PSG], "drawer": LW + PNT, "top": LW, "fabric": SEAT}, {"body": PWH, "drawer": WOK, "top": WOK, "fabric": FOG}, SC, DN, "premium", 9800, C(0.6, 0, 0, 0),
     "Built-in banquette, {dims}, seat height 470 mm: white lacquered MDF base on a recessed plinth with two wide oak-veneered drawers, solid-oak seat lid, beadboard back with oak cap, loose seat cushion and three back cushions in fog-grey woven fabric. Made to measure on site; price supply and install for 2.2 m (Riyadh or Jeddah joinery workshop, estimate).",
     "مقعد مدمج، {dims}، ارتفاع المقعد 470 مم: قاعدة من MDF مطلية باللاكيه الأبيض على قاعدة غائرة بدرجين عريضين بقشرة البلوط، وغطاء مقعد من البلوط الصلب، وظهر بألواح مخددة بغطاء علوي من البلوط، ووسادة مقعد منفصلة وثلاث وسائد ظهر بقماش منسوج رمادي ضبابي. يُصنع حسب المقاس في الموقع؛ السعر توريد وتركيب لطول 2.2 م (ورشة نجارة في الرياض أو جدة، تقدير).", seats=3, seat_h=0.47)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "14-dining-scandinavian",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (IKEA KSA, Home Centre, Pan Home, H&M Home and Zara Home KSA, Saudi lighting showrooms, Riyadh and Jeddah joinery workshops), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(HERE, "batch_14_dining_scandi.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
