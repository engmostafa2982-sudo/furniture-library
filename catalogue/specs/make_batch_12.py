"""Writes batch_12_bedroom_classic.json (master bedroom, modern classic, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_12.py
40 procedural designs (owned): 36 new builders in tools/procedural/classic_bed.py, 4 reused.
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
         spec_en, spec_ar, seats=None, seat_h=None, vgrain=None, mod="classic_bed"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})






GRG, PWH, CHR = "MAT-PNT-GRG-001", "MAT-PNT-WHT-001", "MAT-PNT-CHR-001"
CRM, WMB, BMB_ = "MAT-STN-MRB-014", "MAT-STN-WHT-021", "MAT-STN-BLK-016"
NVY, EMR, CHP, TAU = "MAT-FAB-NVY-084", "MAT-FAB-EMR-084", "MAT-FAB-CHP-084", "MAT-FAB-TAU-084"
IVS, TRD, SLK, BOT = "MAT-FAB-IVS-001", "MAT-TEX-TRD-001", "MAT-TEX-SLK-001", "MAT-ART-BOT-001"
GAU = "MAT-FAB-GAU-001"
MC = ["modern_classic"]
BR = ["master_bedroom"]
LAQ = [GRG, PWH, CHR, WAL]
VEL = [CHP, TAU, NVY, EMR, BCL, OAT, STN]
STONE = [WMB, CRM, BMB_, TRV]
BED = {"bedding": [WHT, LIN, OAT], "cushion": [CHP, TAU, NVY, EMR, OAT]}
NOTE_BED_EN = " Price is for the bed frame; mattress and bedding are shown for styling and are not included."
NOTE_BED_AR = " السعر لهيكل السرير فقط؛ المرتبة والمفارش معروضة للتنسيق وغير مشمولة."
ANTI_EN = " Fix to the wall with the anti-tip kit."
ANTI_AR = " يُثبت بالجدار بطقم منع الانقلاب."

# ================================================================== BEDS
proc("BED-TUF-CLS-180", "bed", "furniture", "CLS", "King bed with tall diamond-tufted wingback headboard, 180 x 200",
     "سرير كينج بظهر عالٍ مكسو بتنجيد معيّن وأجنحة جانبية، 180 × 200", "bed_tufted_wing", {},
     {"fabric": VEL, "legs": [WAL, GRG, PWH], **BED}, {"fabric": CHP, "legs": WAL, "bedding": WHT, "cushion": TAU}, MC, BR, "premium", 8900, C(0.7, 0, 0.6, 0.6),
     "Bed for a 180 x 200 cm mattress, overall {dims}: 1.6 m headboard in champagne velvet-look fabric, diamond button-tufted, with welted side wings angled forward; fully upholstered side and foot rails, solid-wood slatted deck, turned walnut bun feet. Removable fabric on request." + NOTE_BED_EN,
     "سرير لمرتبة 180 × 200 سم، الأبعاد الكلية {dims}: ظهر بارتفاع 1.6 م بقماش بمظهر المخمل بلون الشمباني، بتنجيد معيّن بأزرار، وجناحان جانبيان ببرواز مائلان للأمام؛ جوانب ونهاية منجدة بالكامل، وقاعدة شرائح من الخشب الصلب، وأرجل كروية مخروطة من الجوز. القماش قابل للفك عند الطلب." + NOTE_BED_AR)
proc("BED-PNL-CLS-200", "bed", "furniture", "CLS", "Super-king lacquered bed with moulded headboard and upholstered inset, 200 x 200",
     "سرير سوبر كينج ملكّ بظهر ببراويز وحشوة منجدة، 200 × 200", "bed_panel_moulded", {},
     {"frame": LAQ, "fabric": VEL, "metal": [BRS], "legs": LAQ, **BED}, {"frame": GRG, "fabric": TAU, "metal": BRS, "legs": GRG, "bedding": WHT, "cushion": CHP}, MC, BR, "luxury", 11500, C(0.7, 0, 0.6, 0.6),
     "Bed for a 200 x 200 cm mattress, overall {dims}: MDF and solid-beech frame in greige satin lacquer; headboard with a raised-centre (chapeau) top and projecting cap moulding, bolection moulding round an upholstered taupe velvet-look inset; rails with an applied bead, tapered legs in aged-brass sabots, slatted deck with centre support." + NOTE_BED_EN,
     "سرير لمرتبة 200 × 200 سم، الأبعاد الكلية {dims}: هيكل من MDF وخشب الزان الصلب بطلاء لاكيه نصف لامع بلون الجريج؛ ظهر بحافة علوية مرتفعة في الوسط وكورنيش بارز، وبرواز بارز حول حشوة منجدة بقماش بمظهر المخمل بلون التوب؛ جوانب بخرزة مضافة، وأرجل مستدقة بأحذية من النحاس المعتق، وقاعدة شرائح بدعامة وسطية." + NOTE_BED_AR)
proc("BED-ARC-CRV-180", "bed", "furniture", "CRV", "King bed with arched channel-tufted velvet headboard, 180 x 200",
     "سرير كينج بظهر مقوس بتنجيد قنوات من المخمل، 180 × 200", "bed_arch_channel", {},
     {"fabric": VEL, "metal": [BRS], **BED}, {"fabric": NVY, "metal": BRS, "bedding": WHT, "cushion": CHP}, MC + ["modern"], BR, "premium", 7600, C(0.7, 0, 0.6, 0.6),
     "Bed for a 180 x 200 cm mattress, overall {dims}: segmental-arch headboard 1.5 m high in vertical channel tufting, deep navy velvet-look fabric; fully upholstered welted base on a recessed polished-brass plinth (stainless steel with brass PVD finish), slatted deck." + NOTE_BED_EN,
     "سرير لمرتبة 180 × 200 سم، الأبعاد الكلية {dims}: ظهر بقوس قطاعي بارتفاع 1.5 م بتنجيد قنوات عمودية، بقماش بمظهر المخمل بلون كحلي غامق؛ قاعدة منجدة بالكامل ببرواز على قاعدة غائرة من النحاس اللامع (ستانلس ستيل بطلاء PVD نحاسي)، وقاعدة شرائح." + NOTE_BED_AR)
proc("HBD-PNL-CLS-200", "headboard", "furniture", "CLS", "Wall headboard, three tufted velvet panels with lacquered cap, 200 cm",
     "ظهر سرير جداري، ثلاثة ألواح مخمل منجدة بأزرار بغطاء ملكّ، 200 سم", "headboard_wall_panels", {},
     {"fabric": VEL, "frame": LAQ}, {"fabric": CHP, "frame": PWH}, MC, BR, "mid", 3400, C(0, 0, 0, 0),
     "Wall-mounted headboard for a king or super-king bed, overall {dims}: three upright diamond button-tufted panels in champagne velvet-look fabric on plywood backs, under a white satin-lacquered moulded capping shelf; hung on concealed French cleats, bottom edge about 300 mm above the floor (fixings for solid or block wall; cavity anchors in gypsum board).",
     "ظهر سرير جداري لسرير كينج أو سوبر كينج، الأبعاد الكلية {dims}: ثلاثة ألواح قائمة بتنجيد معيّن بأزرار بقماش بمظهر المخمل بلون الشمباني على ظهر من الخشب الرقائقي، تحت رف تغطية ببرواز مطلي بلاكيه أبيض نصف لامع؛ تُعلق على حوامل فرنسية مخفية، والحافة السفلية على ارتفاع 300 مم تقريبًا من الأرض (مثبتات للجدار المصمت أو البلوك؛ مثبتات تجويف لألواح الجبس).")

# ================================================================== NIGHTSTANDS
proc("NST-MRB-CLS-055", "nightstand", "furniture", "CLS", "Three-drawer lacquered nightstand with marble top, 55 cm",
     "كومودينو ملكّ بثلاثة أدراج وسطح رخام، 55 سم", "nightstand_classic", {},
     {"body": LAQ, "drawer": LAQ, "handle": [BRS], "legs": LAQ, "top": STONE}, {"body": GRG, "drawer": GRG, "handle": BRS, "legs": GRG, "top": WMB}, MC, BR, "mid", 2450, C(0.5, 0, 0, 0),
     "Bedside chest, overall {dims}: greige satin-lacquered case on turned beech legs, three drawers with raised moulded fronts on soft-close runners, aged-brass bail pulls, 20 mm polished white marble top with a moulded edge.",
     "كومودينو، الأبعاد الكلية {dims}: هيكل مطلي بلاكيه جريج نصف لامع على أرجل مخروطة من الزان، وثلاثة أدراج بواجهات ببراويز بارزة على مجاري إغلاق هادئ، ومقابض معلقة من النحاس المعتق، وسطح رخام أبيض مصقول بسماكة 20 مم بحافة مشكّلة.")
proc("NST-FLT-CLS-050", "nightstand", "furniture", "CLS", "Fluted walnut nightstand with brass ring pulls, 50 cm",
     "كومودينو من الجوز بأدراج مضلعة ومقابض حلقية نحاسية، 50 سم", "nightstand_fluted", {},
     {"body": [WAL, GRG, CHR], "drawer": [WAL, GRG, CHR], "handle": [BRS], "legs": [WAL, GRG, CHR], "metal": [BRS]}, {"body": WAL, "drawer": WAL, "handle": BRS, "legs": WAL, "metal": BRS}, MC + ["warm_contemporary"], BR, "mid", 1850, C(0.5, 0, 0, 0),
     "Bedside table, overall {dims}: walnut-veneered case, two drawers with vertically fluted fronts on soft-close runners, aged-brass ring pulls, solid-walnut tapered legs in brass sabots.",
     "طاولة سرير، الأبعاد الكلية {dims}: هيكل بقشرة الجوز، ودرجان بواجهات مضلعة عموديًا على مجاري إغلاق هادئ، ومقابض حلقية من النحاس المعتق، وأرجل مستدقة من الجوز الصلب بأحذية نحاسية.")
proc("NST-PED-CRV-045", "nightstand", "furniture", "CRV", "Round pedestal bedside table, fluted column and marble top, 45 cm",
     "طاولة سرير دائرية بعمود مضلع وسطح رخام، 45 سم", "nightstand_pedestal", {},
     {"top": STONE, "body": LAQ, "metal": [BRS]}, {"top": CRM, "body": PWH, "metal": BRS}, MC, BR + ["living"], "mid", 1650, C(0.4, 0, 0, 0),
     "Pedestal side table, overall {dims}: 30 mm polished crema marble top, fluted column and stepped round plinth in white satin-lacquered MDF, aged-brass collar. Felt pads under the plinth.",
     "طاولة جانبية بقاعدة، الأبعاد الكلية {dims}: سطح رخام كريما مصقول بسماكة 30 مم، وعمود مضلع وقاعدة دائرية متدرجة من MDF مطلي بلاكيه أبيض نصف لامع، وطوق من النحاس المعتق. لبادات أسفل القاعدة.")

# ================================================================== STORAGE
proc("DRS-MLD-CLS-160", "dresser", "furniture", "CLS", "Six-drawer lacquered dresser with marble top, 160 cm",
     "تسريحة أدراج ملكّة بستة أدراج وسطح رخام، 160 سم", "dresser_classic", {},
     {"body": LAQ, "drawer": LAQ, "handle": [BRS], "legs": LAQ, "top": STONE}, {"body": GRG, "drawer": GRG, "handle": BRS, "legs": GRG, "top": WMB}, MC, BR, "premium", 6200, C(0.8, 0, 0, 0),
     "Dresser, overall {dims}: greige satin-lacquered case on a moulded plinth and turned bun feet, six drawers with raised moulded fronts on soft-close runners, aged-brass bail pulls, 20 mm polished white marble top." + ANTI_EN,
     "خزانة أدراج، الأبعاد الكلية {dims}: هيكل مطلي بلاكيه جريج نصف لامع على قاعدة ببرواز وأرجل كروية مخروطة، وستة أدراج بواجهات ببراويز بارزة على مجاري إغلاق هادئ، ومقابض معلقة من النحاس المعتق، وسطح رخام أبيض مصقول بسماكة 20 مم." + ANTI_AR)
proc("DRS-TLL-CLS-090", "dresser", "furniture", "CLS", "Tall lacquered chest of drawers with cornice, 90 cm",
     "دولاب أدراج طويل ملكّ بكورنيش، 90 سم", "chest_tall", {},
     {"body": LAQ, "drawer": LAQ, "handle": [BRS], "legs": LAQ}, {"body": GRG, "drawer": GRG, "handle": BRS, "legs": GRG}, MC, BR, "premium", 4300, C(0.8, 0, 0, 0),
     "Tall chest, overall {dims}: greige satin-lacquered case with moulded plinth and stepped cornice on turned bun feet, two small drawers over four graduated full-width drawers, raised moulded fronts, soft-close runners, aged-brass bail pulls." + ANTI_EN,
     "دولاب أدراج طويل، الأبعاد الكلية {dims}: هيكل مطلي بلاكيه جريج نصف لامع بقاعدة ببرواز وكورنيش متدرج على أرجل كروية مخروطة، ودرجان صغيران فوق أربعة أدراج متدرجة بعرض كامل، بواجهات ببراويز بارزة على مجاري إغلاق هادئ، ومقابض معلقة من النحاس المعتق." + ANTI_AR)
proc("WRD-PNL-CLS-200", "wardrobe", "furniture", "CLS", "Four-door lacquered wardrobe with moulded panels and cornice, 200 cm",
     "دولاب ملابس ملكّ بأربعة أبواب ببراويز وكورنيش، 200 سم", "wardrobe_classic", {},
     {"body": LAQ, "door": LAQ, "handle": [BRS]}, {"body": GRG, "door": GRG, "handle": BRS}, MC, BR, "luxury", 14500, C(0.9, 0, 0, 0),
     "Wardrobe, overall {dims}: greige satin-lacquered MDF case on a moulded plinth with frieze and stepped cornice; four doors each with two raised moulded panels on soft-close hinges, aged-brass bar pulls at the meeting stiles; inside two hanging rails, a shelf bay and a drawer pack (not modelled). Delivered flat and assembled on site." + ANTI_EN,
     "دولاب ملابس، الأبعاد الكلية {dims}: هيكل من MDF مطلي بلاكيه جريج نصف لامع على قاعدة ببرواز بإفريز وكورنيش متدرج؛ أربعة أبواب لكل منها لوحان ببراويز بارزة على مفصلات إغلاق هادئ، ومقابض قضيب من النحاس المعتق عند الأبواب المتقابلة؛ من الداخل عمودا تعليق وقسم رفوف ومجموعة أدراج (غير منمذجة). يُسلم مفككًا ويُركب في الموقع." + ANTI_AR)
proc("WRD-MIR-CLS-150", "wardrobe", "furniture", "CLS", "Three-door lacquered wardrobe with mirrored centre door, 150 cm",
     "دولاب ملابس ملكّ بثلاثة أبواب وباب أوسط بمرآة، 150 سم", "wardrobe_mirror", {},
     {"body": LAQ, "door": LAQ, "handle": [BRS], "glass": [MIR]}, {"body": PWH, "door": PWH, "handle": BRS, "glass": MIR}, MC, BR, "premium", 11200, C(0.9, 0, 0, 0),
     "Wardrobe, overall {dims}: white satin-lacquered MDF case with moulded plinth, frieze and stepped cornice; outer doors with two raised moulded panels, centre door with a 5 mm bevelled silver mirror (safety-backed) in a moulded frame, soft-close hinges, aged-brass bar pulls; inside a hanging rail and shelves (not modelled)." + ANTI_EN,
     "دولاب ملابس، الأبعاد الكلية {dims}: هيكل من MDF مطلي بلاكيه أبيض نصف لامع بقاعدة ببرواز وإفريز وكورنيش متدرج؛ بابان خارجيان لكل منهما لوحان ببراويز بارزة، وباب أوسط بمرآة فضية مشطوفة الحواف بسماكة 5 مم (بغشاء أمان) داخل برواز، ومفصلات إغلاق هادئ، ومقابض قضيب من النحاس المعتق؛ من الداخل عمود تعليق ورفوف (غير منمذجة)." + ANTI_AR)
proc("TVU-FLT-CLS-160", "tv_unit", "furniture", "CLS", "Low lacquered media cabinet with fluted doors and marble top, 160 cm",
     "وحدة تلفزيون منخفضة ملكّة بأبواب مضلعة وسطح رخام، 160 سم", "tv_unit_classic", {},
     {"body": LAQ, "door": LAQ, "drawer": LAQ, "handle": [BRS], "legs": LAQ, "top": STONE}, {"body": GRG, "door": GRG, "drawer": GRG, "handle": BRS, "legs": GRG, "top": WMB}, MC, BR + ["living"], "premium", 4900, C(0.6, 0, 0, 0),
     "Media cabinet for the bedroom, overall {dims}: greige satin-lacquered case on turned legs, two vertically fluted doors (one shelf behind each) flanking two raised-panel drawers, aged-brass ring pulls, 20 mm white marble top, cable outlets in the back. Takes a TV up to 65 in on the wall above.",
     "وحدة تلفزيون لغرفة النوم، الأبعاد الكلية {dims}: هيكل مطلي بلاكيه جريج نصف لامع على أرجل مخروطة، وبابان مضلعان عموديًا (خلف كل منهما رف) على جانبي درجين ببراويز، ومقابض حلقية من النحاس المعتق، وسطح رخام أبيض بسماكة 20 مم، وفتحات كابلات في الظهر. تناسب شاشة حتى 65 بوصة معلقة على الجدار فوقها.")

# ================================================================== SEATING
proc("ARM-WNG-CLS-080", "armchair", "furniture", "CLS", "Wingback armchair with rolled arms, velvet",
     "كرسي بذراعين بظهر مجنّح وذراعين ملفوفين، مخمل", "chair_wingback", {},
     {"fabric": VEL, "cushion": VEL, "legs": [WAL, GRG, PWH]}, {"fabric": EMR, "cushion": EMR, "legs": WAL}, MC, BR + ["living"], "premium", 3900, C(0.6, 0, 0.1, 0.1),
     "Armchair, overall {dims}: beech frame with webbing and foam, shaped wings sweeping into rolled arms, raked back, welted seat cushion with feather wrap, emerald velvet-look fabric; turned walnut front legs, splayed back legs.",
     "كرسي بذراعين، الأبعاد الكلية {dims}: هيكل من الزان بأحزمة وإسفنج، وجناحان مشكّلان يمتدان إلى ذراعين ملفوفين، وظهر مائل، ووسادة مقعد ببرواز ملفوفة بالريش، بقماش بمظهر المخمل بلون أخضر زمردي؛ أرجل أمامية مخروطة من الجوز وأرجل خلفية مائلة.",
     seats=1, seat_h=0.46)
proc("ARM-BRG-CLS-066", "armchair", "furniture", "CLS", "Bergere-style armchair, lacquered frame and oval medallion back",
     "كرسي بذراعين على طراز بيرجير بإطار ملكّ وظهر بيضاوي", "chair_bergere", {},
     {"frame": LAQ, "fabric": VEL + [LIN]}, {"frame": PWH, "fabric": CHP}, MC, BR + ["living"], "mid", 3300, C(0.6, 0, 0.1, 0.1),
     "Armchair, overall {dims}: solid-beech frame in white satin lacquer with an oval medallion back, open arms with padded rests on curved supports, turned front legs and splayed back legs; seat and back upholstered in champagne velvet-look fabric.",
     "كرسي بذراعين، الأبعاد الكلية {dims}: إطار من الزان الصلب مطلي بلاكيه أبيض نصف لامع بظهر بيضاوي، وذراعان مفتوحتان بمساند منجدة على دعامات منحنية، وأرجل أمامية مخروطة وخلفية مائلة؛ المقعد والظهر منجدان بقماش بمظهر المخمل بلون الشمباني.",
     seats=1, seat_h=0.46)
proc("CHL-ROL-CLS-170", "chaise_longue", "furniture", "CLS", "Chaise longue with scroll arm and bolster, 170 cm",
     "شيزلونج بذراع ملفوفة ووسادة أسطوانية، 170 سم", "chaise_longue", {},
     {"fabric": VEL, "cushion": VEL, "legs": [WAL, GRG, PWH], "metal": [BRS]}, {"fabric": TAU, "cushion": TAU, "legs": WAL, "metal": BRS}, MC, BR + ["living"], "premium", 5200, C(0.6, 0, 0.3, 0.1),
     "Chaise longue, overall {dims}: beech frame, scroll arm at the left end and a half back sweeping down along the seat, welted seat cushion and bolster, taupe velvet-look fabric; turned walnut legs with aged-brass ferrules. Right-hand arm version on request.",
     "شيزلونج، الأبعاد الكلية {dims}: هيكل من الزان، وذراع ملفوفة في الطرف الأيسر ونصف ظهر ينحدر على طول المقعد، ووسادة مقعد ببرواز ووسادة أسطوانية، بقماش بمظهر المخمل بلون التوب؛ أرجل مخروطة من الجوز بأطواق من النحاس المعتق. نسخة بالذراع يمينًا عند الطلب.",
     seats=1, seat_h=0.44)
proc("BEN-TUF-CLS-140", "bench", "furniture", "CLS", "Bed-end bench, diamond-tufted velvet top, 140 cm",
     "بنش لنهاية السرير بسطح مخمل منجد بأزرار، 140 سم", "bench_tufted", {"W": 1.40, "D": 0.46, "H": 0.47},
     {"fabric": VEL, "wood": [WAL, GRG, PWH], "metal": [BRS]}, {"fabric": CHP, "wood": WAL, "metal": BRS}, MC, BR + ["entrance"], "mid", 2600, C(0.5, 0, 0, 0),
     "Bench, overall {dims}: diamond button-tufted champagne velvet-look top on a walnut apron frame, four turned legs with aged-brass ferrules; seats two to three.",
     "بنش، الأبعاد الكلية {dims}: سطح بتنجيد معيّن بأزرار بقماش بمظهر المخمل بلون الشمباني على إطار من الجوز، وأربع أرجل مخروطة بأطواق من النحاس المعتق؛ يتسع لشخصين أو ثلاثة.",
     seats=3, seat_h=0.47, mod="entrance")
proc("VNT-MRB-CLS-120", "dressing_table", "furniture", "CLS", "Lacquered dressing table with three drawers and marble top, 120 cm",
     "طاولة زينة ملكّة بثلاثة أدراج وسطح رخام، 120 سم", "vanity_classic", {},
     {"body": LAQ, "drawer": LAQ, "handle": [BRS], "legs": LAQ, "top": STONE}, {"body": PWH, "drawer": PWH, "handle": BRS, "legs": PWH, "top": WMB}, MC, BR, "premium", 4400, C(0.8, 0, 0, 0),
     "Dressing table, overall {dims}: white satin-lacquered apron with three raised-panel drawers (wide centre drawer with a felt-lined tray), aged-brass bail pulls, four turned legs, 20 mm polished white marble top. Pair with the moulded wall mirror and tufted stool.",
     "طاولة زينة، الأبعاد الكلية {dims}: إطار مطلي بلاكيه أبيض نصف لامع بثلاثة أدراج ببراويز (الأوسط عريض بصينية مبطنة باللباد)، ومقابض معلقة من النحاس المعتق، وأربع أرجل مخروطة، وسطح رخام أبيض مصقول بسماكة 20 مم. تُنسق مع المرآة الجدارية ذات البرواز والكرسي المنجد.")
proc("STL-TUF-CRV-045", "stool", "furniture", "CRV", "Round tufted vanity stool with brass ring, 45 cm",
     "كرسي زينة دائري منجد بأزرار بحلقة نحاسية، 45 سم", "stool_tufted", {},
     {"fabric": VEL, "legs": LAQ + [WAL], "metal": [BRS]}, {"fabric": CHP, "legs": PWH, "metal": BRS}, MC, BR, "economy", 950, C(0.4, 0, 0, 0),
     "Vanity stool, overall {dims}: button-tufted round seat in champagne velvet-look fabric, four turned beech legs in white satin lacquer joined by an aged-brass ring stretcher.",
     "كرسي زينة، الأبعاد الكلية {dims}: مقعد دائري منجد بأزرار بقماش بمظهر المخمل بلون الشمباني، وأربع أرجل مخروطة من الزان مطلية بلاكيه أبيض نصف لامع موصولة بحلقة من النحاس المعتق.",
     seats=1, seat_h=0.47)
proc("POF-TUF-STR-080", "ottoman", "furniture", "STR", "Square tufted velvet ottoman, 80 cm",
     "بف مربع منجد بأزرار من المخمل، 80 سم", "ottoman_tufted", {},
     {"fabric": VEL, "legs": [WAL, GRG, PWH]}, {"fabric": TAU, "legs": WAL}, MC, BR + ["living"], "mid", 2100, C(0.4, 0.4, 0.4, 0.4),
     "Ottoman, overall {dims}: diamond button-tufted top over a welted base, taupe velvet-look fabric, turned walnut bun feet. Use as a footstool or, with a tray, as a soft coffee table.",
     "بف، الأبعاد الكلية {dims}: سطح بتنجيد معيّن بأزرار فوق قاعدة ببرواز، بقماش بمظهر المخمل بلون التوب، وأرجل كروية مخروطة من الجوز. يُستخدم مسندًا للقدمين أو، مع صينية، طاولة قهوة ناعمة.",
     seats=1, seat_h=0.42)

# ================================================================== LIGHTING
proc("PND-ARM-CLS-072", "chandelier", "lighting", "CLS", "Six-arm aged-brass chandelier with linen shades and crystal drops",
     "ثريا بستة أذرع من النحاس المعتق بأغطية كتان وقطرات كريستال", "chandelier_arms", {},
     {"metal": [BRS], "shade": [WHT, LIN, OAT], "bulb": [BLB], "glass": [GLS], "candle": [CER]}, {"metal": BRS, "shade": WHT, "bulb": BLB, "glass": GLS, "candle": CER}, MC, BR + ["living", "dining", "majlis"], "premium", 3800, C(),
     "Chandelier, overall {dims} as hung (chain adjustable to 1.0 m): turned aged-brass stem and bowl, six scrolled arms, ivory candle sleeves with 6 x E14 LED candle bulbs 4 W 2700 K under small tapered linen shades, faceted K9 crystal drops; dimmable. For ceilings 2.8 m and higher; needs a ceiling box rated 15 kg.",
     "ثريا، الأبعاد الكلية {dims} كما هي معلقة (السلسلة قابلة للتعديل حتى 1.0 م): ساق ووعاء مخروطان من النحاس المعتق، وستة أذرع ملتفة، وأكمام شموع عاجية بست لمبات LED شمعية E14 بقوة 4 واط و2700 كلفن تحت أغطية كتان صغيرة مستدقة، وقطرات كريستال K9 مشطوفة؛ قابلة للتعتيم. لأسقف بارتفاع 2.8 م فأكثر؛ تحتاج علبة سقف تتحمل 15 كجم.")
proc("PND-DRM-CLS-060", "pendant", "lighting", "CLS", "Linen drum pendant with crystal drop fringe, 60 cm",
     "إضاءة معلقة أسطوانية من الكتان بإطار من قطرات الكريستال، 60 سم", "pendant_drum_crystal", {},
     {"shade": [WHT, LIN, OAT, CHP], "glass": [GLS], "metal": [BRS], "bulb": [BLB]}, {"shade": LIN, "glass": GLS, "metal": BRS, "bulb": BLB}, MC, BR + ["living", "dining"], "mid", 2300, C(),
     "Pendant, overall {dims} as hung (rod drop adjustable): 600 mm tapered linen drum with a fabric diffuser, a fringe of 40 faceted K9 crystal drops round the bottom rim, aged-brass rods and canopy; 3 x E27 LED 9 W 2700 K, dimmable.",
     "إضاءة معلقة، الأبعاد الكلية {dims} كما هي معلقة (ارتفاع القضيب قابل للتعديل): أسطوانة كتان مستدقة بقطر 600 مم بناشر قماشي، وحافة من 40 قطرة كريستال K9 مشطوفة حول الحافة السفلية، وقضبان وقاعدة سقف من النحاس المعتق؛ 3 لمبات LED E27 بقوة 9 واط و2700 كلفن، قابلة للتعتيم.")
proc("TLP-CRY-CLS-068", "table_lamp", "lighting", "CLS", "Faceted crystal column table lamp with linen shade, 68 cm",
     "أباجورة بعمود كريستال مشطوف وغطاء كتان، 68 سم", "lamp_crystal_column", {},
     {"glass": [GLS], "metal": [BRS], "shade": [WHT, LIN, OAT, CHP], "bulb": [BLB]}, {"glass": GLS, "metal": BRS, "shade": WHT, "bulb": BLB}, MC, BR + ["living"], "mid", 1250, C(),
     "Table lamp, overall {dims}: faceted K9 crystal baluster column on a square aged-brass plinth, tapered off-white linen drum shade 400 mm; E27 LED 9 W 2700 K, inline switch. Sold singly.",
     "أباجورة، الأبعاد الكلية {dims}: عمود من كريستال K9 مشطوف على قاعدة مربعة من النحاس المعتق، وغطاء أسطواني مستدق من الكتان الأبيض الكريمي بقطر 400 مم؛ لمبة LED E27 بقوة 9 واط و2700 كلفن، مفتاح على السلك. تُباع بالقطعة.")
proc("TLP-BAL-CLS-064", "table_lamp", "lighting", "CLS", "Turned brass baluster lamp with pleated empire shade, 64 cm",
     "أباجورة بعمود نحاسي مخروط وغطاء مكسر على طراز الإمباير، 64 سم", "lamp_brass_baluster", {},
     {"base": STONE, "metal": [BRS], "shade": [WHT, LIN, OAT, CHP], "bulb": [BLB]}, {"base": WMB, "metal": BRS, "shade": OAT, "bulb": BLB}, MC, BR + ["living"], "mid", 1100, C(),
     "Table lamp, overall {dims}: turned aged-brass baluster on a round white-marble foot, knife-pleated oat linen empire shade 400 mm; E27 LED 9 W 2700 K, dimmer switch on the cord.",
     "أباجورة، الأبعاد الكلية {dims}: عمود مخروط من النحاس المعتق على قاعدة دائرية من الرخام الأبيض، وغطاء كتان بلون الشوفان بطيات حادة على طراز الإمباير بقطر 400 مم؛ لمبة LED E27 بقوة 9 واط و2700 كلفن، مفتاح تعتيم على السلك.")
proc("WSC-DBL-CLS-040", "wall_light", "lighting", "CLS", "Two-arm brass wall sconce with linen shades",
     "إضاءة جدارية بذراعين من النحاس بأغطية كتان", "sconce_double", {},
     {"metal": [BRS], "shade": [WHT, LIN, OAT], "bulb": [BLB], "candle": [CER]}, {"metal": BRS, "shade": WHT, "bulb": BLB, "candle": CER}, MC, BR + ["living", "entrance", "dining"], "economy", 780, C(),
     "Wall sconce, overall {dims}: oval aged-brass backplate, two scrolled arms with ivory candle sleeves and 2 x E14 LED candle bulbs 4 W 2700 K under small tapered linen shades; hard-wired, centre about 1.6 m above the floor (1.45 m beside a bed).",
     "إضاءة جدارية، الأبعاد الكلية {dims}: قاعدة بيضاوية من النحاس المعتق، وذراعان ملتفتان بأكمام شموع عاجية ولمبتين LED شمعيتين E14 بقوة 4 واط و2700 كلفن تحت أغطية كتان صغيرة مستدقة؛ توصيل كهربائي ثابت، والمركز على ارتفاع 1.6 م تقريبًا من الأرض (1.45 م بجانب السرير).")
proc("FLP-SWG-CLS-145", "floor_lamp", "lighting", "CLS", "Swing-arm brass reading floor lamp with marble base",
     "أباجورة أرضية للقراءة بذراع متحركة من النحاس وقاعدة رخام", "floor_lamp_swing", {},
     {"base": STONE, "metal": [BRS], "shade": [WHT, LIN, OAT], "bulb": [BLB]}, {"base": WMB, "metal": BRS, "shade": WHT, "bulb": BLB}, MC, BR + ["living", "home_office"], "mid", 1650, C(),
     "Floor lamp, overall {dims}: round white-marble base, slim aged-brass stem and swing arm (turns 180 degrees) with a short drop to a tapered linen shade; E27 LED 9 W 2700 K, foot switch. Place beside the armchair or chaise for reading.",
     "أباجورة أرضية، الأبعاد الكلية {dims}: قاعدة دائرية من الرخام الأبيض، وساق نحيفة وذراع متحركة من النحاس المعتق (تدور 180 درجة) بنزول قصير إلى غطاء كتان مستدق؛ لمبة LED E27 بقوة 9 واط و2700 كلفن، مفتاح قدم. توضع بجانب الكرسي أو الشيزلونج للقراءة.")

# ================================================================== TEXTILES
proc("RUG-TRD-STR-340", "rug", "textiles", "STR", "Transitional medallion rug, ivory and slate blue, 240 x 340",
     "سجادة بميدالية بتصميم انتقالي، عاجي وأزرق رمادي، 240 × 340", "rug_plain", {"W": 2.4, "L": 3.4, "t": 0.012},
     {"fabric": [TRD, SLK, "MAT-TEX-RUN-001"]}, {"fabric": TRD}, MC, BR + ["living", "majlis"], "luxury", 6800, C(), mod="bedroom",
     spec_en="Rug {dims}: hand-tufted New Zealand wool with viscose highlights, cut pile 10 mm; ivory field with a lobed outline medallion in slate blue and champagne, corner quarter-medallions, slate border with a scrolling vine (original design). Non-slip underlay recommended.",
     spec_ar="سجادة {dims}: صوف نيوزيلندي معقود بالإبرة بلمسات من الفيسكوز، وبر مقصوص 10 مم؛ أرضية عاجية بميدالية مفصّصة بخطوط بالأزرق الرمادي والشمباني، وأرباع ميداليات في الأركان، وإطار أزرق رمادي بغصن ملتف (تصميم أصلي). يُنصح بقاعدة مانعة للانزلاق.")
proc("RUG-SLK-STR-300", "rug", "textiles", "STR", "Silk-look abstract rug, ivory and silver grey, 200 x 300",
     "سجادة تجريدية بمظهر الحرير، عاجي ورمادي فضي، 200 × 300", "rug_plain", {"W": 2.0, "L": 3.0, "t": 0.010},
     {"fabric": [SLK, TRD, "MAT-TEX-MOD-001"]}, {"fabric": SLK}, MC + ["modern"], BR + ["living"], "premium", 4600, C(), mod="bedroom",
     spec_en="Rug {dims}: hand-loomed viscose (art silk) cut pile with a directional sheen, ivory and silver-grey cloud ground with soft taupe veining (original design). Viscose marks with water: dry-clean only; best in low-traffic bedrooms.",
     spec_ar="سجادة {dims}: فيسكوز (حرير صناعي) منسوج على النول اليدوي بوبر مقصوص ولمعة اتجاهية، أرضية سحابية عاجية ورمادية فضية بعروق ناعمة بلون التوب (تصميم أصلي). يتأثر الفيسكوز بالماء: تنظيف جاف فقط؛ يناسب غرف النوم قليلة الحركة.")
proc("CUR-VLV-STR-140", "curtain", "textiles", "STR", "Champagne velvet curtain panel with blackout lining, 140 cm",
     "لوح ستارة مخمل بلون الشمباني ببطانة معتمة، 140 سم", "curtain", {"W": 1.40, "H": 2.70, "seed": 12},
     {"fabric": [CHP, TAU, NVY, EMR]}, {"fabric": CHP}, MC, BR + ["living", "majlis"], "premium", 980, C(), mod="drape",
     spec_en="Curtain panel finished {dims}: velvet-look polyester face in champagne with a blackout lining, ripple-fold tape on a ceiling track; price per panel, made to measure. Pair with the ivory sheer.",
     spec_ar="لوح ستارة بالمقاس النهائي {dims}: وجه من البوليستر بمظهر المخمل بلون الشمباني ببطانة معتمة، شريط طيات متموجة على مجرى سقفي؛ السعر للوح، تفصيل حسب المقاس. يُنسق مع الستارة الشفافة العاجية.")
proc("CUR-IVS-STR-140", "curtain", "textiles", "STR", "Ivory linen-look sheer curtain panel, 140 cm",
     "لوح ستارة شفاف بمظهر الكتان، عاجي، 140 سم", "curtain", {"W": 1.40, "H": 2.70, "seed": 13},
     {"fabric": [IVS, GAU]}, {"fabric": IVS}, MC + ["warm_contemporary", "modern"], BR + ["living", "majlis", "dining"], "economy", 420, C(), mod="drape",
     spec_en="Curtain panel finished {dims}: unlined linen-look polyester voile in ivory that filters daylight, weighted hem, ripple-fold tape on a ceiling track; price per panel, made to measure.",
     spec_ar="لوح ستارة بالمقاس النهائي {dims}: فوال بوليستر بمظهر الكتان بلون عاجي بدون بطانة يمرر ضوء النهار، بحاشية مثقلة، وشريط طيات متموجة على مجرى سقفي؛ السعر للوح، تفصيل حسب المقاس.")
proc("CUS-CLS-STR-050", "throw_cushion", "textiles", "STR", "Velvet cushion trio: two piped squares and a bolster",
     "ثلاث وسائد مخمل: مربعتان ببرواز ووسادة أسطوانية", "cushions_classic", {},
     {"cushion": VEL, "fabric": VEL}, {"cushion": CHP, "fabric": TAU}, MC, BR + ["living"], "economy", 650, C(),
     "Cushion set, as grouped {dims}: two 500 x 500 mm squares with self piping in champagne velvet-look fabric and a 560 mm x 190 mm diameter bolster in taupe with gathered ends and covered buttons; feather-fibre inners, zipped removable covers.",
     "طقم وسائد، المجموعة {dims}: وسادتان مربعتان 500 × 500 مم ببرواز من نفس القماش بمظهر المخمل بلون الشمباني، ووسادة أسطوانية بطول 560 مم وقطر 190 مم بلون التوب بأطراف مجمعة وأزرار مكسوة؛ حشوة من الريش والألياف، وأغطية بسحاب قابلة للفك.")
proc("THR-QLT-STR-056", "throw", "textiles", "STR", "Diamond-quilted velvet throw, champagne, 130 x 180",
     "بطانية مخمل مبطنة بخياطة معيّنة، شمباني، 130 × 180", "throw_quilted", {},
     {"fabric": VEL}, {"fabric": CHP}, MC, BR + ["living"], "economy", 690, C(),
     "Throw 1300 x 1800 mm (shown folded, {dims}): velvet-look polyester face with a diamond-quilted light wadding and a matching satin back; machine washable at 30 degrees.",
     "بطانية 1300 × 1800 مم (معروضة مطوية، {dims}): وجه بوليستر بمظهر المخمل بحشوة خفيفة مبطنة بخياطة معيّنة وظهر ساتان مطابق؛ تُغسل في الغسالة على 30 درجة.")

# ================================================================== DECOR
proc("MIR-SBR-CRV-090", "mirror", "decor", "CRV", "Sunburst wall mirror, aged brass, 90 cm",
     "مرآة جدارية على شكل شمس، نحاس معتق، 90 سم", "mirror_sunburst", {},
     {"metal": [BRS], "glass": [MIR]}, {"metal": BRS, "glass": MIR}, MC + ["modern_arabic"], BR + ["living", "entrance"], "mid", 1450, C(),
     "Wall mirror, overall {dims}: 360 mm round mirror in a beaded bezel, 24 tapered steel rays of alternating length with ball ends, aged-brass finish; hangs on a single keyhole bracket.",
     "مرآة جدارية، الأبعاد الكلية {dims}: مرآة دائرية بقطر 360 مم داخل إطار بخرز، و24 شعاعًا مستدقًا من الصلب بأطوال متناوبة بأطراف كروية، بتشطيب نحاسي معتق؛ تُعلق على حامل واحد.")
proc("MIR-MLD-CLS-080", "mirror", "decor", "CLS", "Moulded lacquered wall mirror with crest, 80 x 105",
     "مرآة جدارية ببرواز ملكّ وتاج علوي، 80 × 105", "mirror_moulded", {},
     {"frame": LAQ + [BRS], "glass": [MIR]}, {"frame": PWH, "glass": MIR}, MC, BR + ["entrance", "dining"], "mid", 1600, C(),
     "Wall mirror, overall {dims}: 5 mm bevelled silver mirror in a moulded MDF frame with a raised-centre crest and inner bead, white satin lacquer; hangs on two D-rings, for over the dressing table or dresser.",
     "مرآة جدارية، الأبعاد الكلية {dims}: مرآة فضية مشطوفة الحواف بسماكة 5 مم داخل برواز من MDF بتاج علوي مرتفع في الوسط وخرزة داخلية، بطلاء لاكيه أبيض نصف لامع؛ تُعلق بحلقتين، فوق طاولة الزينة أو الخزانة.")
proc("MIR-CHV-CLS-062", "mirror", "decor", "CLS", "Cheval floor mirror on turned stand",
     "مرآة أرضية متأرجحة على حامل مخروط", "mirror_cheval", {},
     {"frame": LAQ, "glass": [MIR], "metal": [BRS]}, {"frame": PWH, "glass": MIR, "metal": BRS}, MC, BR, "mid", 2400, C(0.8, 0, 0, 0),
     "Floor mirror, overall {dims}: 500 x 1300 mm mirror in a moulded frame that tilts between two turned uprights on splayed feet, brass pivot knobs, solid beech in white satin lacquer; freestanding.",
     "مرآة أرضية، الأبعاد الكلية {dims}: مرآة 500 × 1300 مم داخل برواز تميل بين قائمين مخروطين على قاعدتين مائلتين، بمقابض محورية نحاسية، من الزان الصلب مطلي بلاكيه أبيض نصف لامع؛ قائمة بذاتها.")
proc("VAS-GNG-CRV-046", "vase", "decor", "CRV", "Pair of lidded porcelain ginger jars on brass stands",
     "زوج من جرار الزنجبيل الخزفية بأغطية على قواعد نحاسية", "vases_ginger", {},
     {"ceramic": [CER], "metal": [BRS]}, {"ceramic": CER, "metal": BRS}, MC + ["modern_arabic"], BR + ["living", "entrance", "dining"], "mid", 980, C(),
     "Two ginger jars, grouped {dims}: gloss white-glazed porcelain (460 and 340 mm tall with lids), aged-brass lid knobs and low turned stands. Decorative; not for food.",
     "جرتان للزنجبيل، المجموعة {dims}: خزف بورسلين مزجج بالأبيض اللامع (بارتفاع 460 و340 مم بالأغطية)، ومقابض أغطية وقواعد مخروطة منخفضة من النحاس المعتق. للزينة؛ غير مخصصة للطعام.")
proc("ART-BOT-CLS-056", "wall_art", "decor", "CLS", "Botanical study print in gilt moulded frame, 40 x 55",
     "طبعة دراسة نباتية في برواز مذهب، 40 × 55", "art_gilded", {},
     {"panel": [BOT], "body": [PWH], "frame": [BRS] + LAQ}, {"panel": BOT, "body": PWH, "frame": BRS}, MC, BR + ["living", "entrance"], "economy", 720, C(),
     "Framed print, overall {dims}: 400 x 550 mm giclee print of an original botanical study (sepia ink and sage wash) behind an 80 mm white mount, moulded frame in aged-brass gilt finish, museum glass; hangs on two D-rings. Hang in pairs.",
     "طبعة مؤطرة، الأبعاد الكلية {dims}: طبعة جيكليه 400 × 550 مم لدراسة نباتية أصلية (حبر بني داكن وغسلة خضراء رمادية) خلف حافة بيضاء بعرض 80 مم، وبرواز بتشطيب مذهب نحاسي معتق، وزجاج متحفي؛ يُعلق بحلقتين. يُعلق كزوج.")
proc("DEC-TRY-CRV-040", "tray", "decor", "CRV", "Oval marble vanity tray with perfume bottles",
     "صينية زينة بيضاوية من الرخام مع زجاجات عطر", "tray_vanity", {},
     {"stone": STONE, "metal": [BRS], "glass": [GLS]}, {"stone": WMB, "metal": BRS, "glass": GLS}, MC, BR, "economy", 540, C(),
     "Vanity set, grouped {dims}: oval polished white-marble tray with an aged-brass gallery rim and handles, three glass perfume bottles with faceted stoppers and a lidded brass trinket box (styling set).",
     "طقم زينة، المجموعة {dims}: صينية بيضاوية من الرخام الأبيض المصقول بحافة وقبضتين من النحاس المعتق، وثلاث زجاجات عطر بسدادات مشطوفة وعلبة نحاسية صغيرة بغطاء (طقم تنسيق).")
proc("DEC-JWL-STR-030", "jewellery_box", "decor", "STR", "Lacquered jewellery box with velvet lid and brass mounts",
     "صندوق مجوهرات ملكّ بغطاء مخمل وتركيبات نحاسية", "jewellery_box", {},
     {"body": LAQ, "fabric": VEL, "metal": [BRS]}, {"body": PWH, "fabric": TAU, "metal": BRS}, MC, BR, "economy", 480, C(),
     "Jewellery box, overall {dims}: white-lacquered wooden case with a padded velvet-look lid panel, aged-brass corner mounts, ball feet and clasp; velvet-lined trays inside.",
     "صندوق مجوهرات، الأبعاد الكلية {dims}: صندوق خشبي مطلي باللاكيه الأبيض بلوح غطاء منجد بقماش بمظهر المخمل، وزوايا وأرجل كروية وقفل من النحاس المعتق؛ صواني مبطنة بالمخمل من الداخل.")

# ================================================================== ARCHITECTURAL
proc("CEM-ROS-CRV-060", "ceiling_medallion", "architectural", "CRV", "Plaster ceiling rosette with leaf ring, 60 cm",
     "زخرفة سقف (وردة) من الجبس بحلقة أوراق، 60 سم", "ceiling_rosette", {},
     {"panel": [PLS]}, {"panel": PLS}, MC + ["modern_arabic"], BR + ["living", "dining", "majlis", "entrance"], "economy", 260, C(),
     "Ceiling rosette, overall {dims}: cast fibrous plaster (GRG) with stepped rings, a ring of 16 raised leaves and a central boss with a 60 mm hole for a pendant or chandelier drop; bonded and screwed to the ceiling, painted with the ceiling. Price supply only.",
     "زخرفة سقف، الأبعاد الكلية {dims}: جبس مسلح بالألياف (GRG) مصبوب بحلقات متدرجة وحلقة من 16 ورقة بارزة ومركز بفتحة 60 مم لتعليق الثريا أو الإضاءة؛ تُلصق وتُثبت بمسامير في السقف وتُدهن مع السقف. السعر للتوريد فقط.")
proc("CRN-LED-CLS-240", "cornice", "architectural", "CLS", "Gypsum LED cove cornice, one 2.4 m run",
     "كورنيش جبس بإضاءة LED مخفية، قطعة 2.4 م", "cornice_led_cove", {},
     {"panel": [PLS], "bulb": [BLB]}, {"panel": PLS, "bulb": BLB}, MC + ["modern", "warm_contemporary"], BR + ["living", "majlis", "dining"], "economy", 290, C(),
     "LED cove cornice, {dims} per run: gypsum-board soffit tray and front fascia with a small bead, open 60 mm below the ceiling so a 2700 K LED strip (14 W/m, included) washes the ceiling; fixed to the wall and ceiling on a galvanised-steel frame, jointed, taped and painted on site. Price per 2.4 m run, supply and install (Saudi fit-out rate, estimate).",
     "كورنيش إضاءة مخفية، {dims} للقطعة: صينية سفلية وواجهة أمامية من ألواح الجبس بخرزة صغيرة، مفتوحة بمسافة 60 مم أسفل السقف ليغمر شريط LED بدرجة 2700 كلفن (14 واط/م، مشمول) السقف بالضوء؛ يُثبت بالجدار والسقف على إطار من الصلب المجلفن، ويُعالج ويُدهن في الموقع. السعر لكل 2.4 م توريد وتركيب (سعر تشطيب سعودي، تقدير).")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "12-bedroom-modern-classic",
           "notes": "Prices are ESTIMATES (est=true) from typical Saudi retail ranges for comparable products (Home Centre, Pan Home, Midas, Western Furniture, Al Mutlaq, IKEA KSA, H&M Home and Zara Home KSA, Riyadh and Jeddah joinery and gypsum fit-out workshops), Dec 2026; not sourced quotes.",
           "items": items},
          open(os.path.join(HERE, "batch_12_bedroom_classic.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
