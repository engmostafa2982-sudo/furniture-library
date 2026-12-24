"""Writes batch_20_classic_family.json (the classic family: royal, English classic and the art
schools; 40 items). Run: python3 -I catalogue/specs/make_batch_20.py
All 40 are procedural designs (owned): tools/procedural/classic_family.py (new) plus classic_living
(Chesterfield), classic_bed (cushion trio) and bedroom (rug body). Period types (cabriole fauteuil,
canape, bombe commode, sleigh bed, gueridon, partners-type desk, sabre-leg chair, planter's chair,
butler's tray, Deco shell chair, sunray sideboard) are generic forms; none copies a named designer's
piece. The library has no royal / Victorian / Deco style tag, so these carry `modern_classic` (the
nearest of the six library styles); postmodern and neoplastic pieces carry `modern`.
`{dims}` in a spec text is filled from the built item's meta.json (W x D x H in mm)."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
MAH, WAL, TEA = "MAT-WOD-MAH-066", "MAT-WOD-WAL-066", "MAT-WOD-TEA-068"
GLF, BRS, BBZ, NKL = "MAT-MET-GLF-001", "MAT-MET-BRS-007", "MAT-MET-BBZ-001", "MAT-MET-NKL-001"
DEG, GBK, PWH, PBK, BLS = "MAT-PNT-DEG-001", "MAT-PNT-GBK-001", "MAT-PNT-WHT-001", "MAT-PNT-BLK-001", "MAT-PNT-BLS-001"
RED, YEL, BLU, TEAL, SGEP = "MAT-PNT-RED-001", "MAT-PNT-YEL-001", "MAT-PNT-BLU-001", "MAT-PNT-TEA-001", "MAT-PNT-SGE-001"
DMS, BRC, BRG, PWB, TRT = "MAT-FAB-DMS-001", "MAT-FAB-BRC-001", "MAT-FAB-BRG-084", "MAT-FAB-PWB-084", "MAT-FAB-TRT-001"
EMR, NVY, IVV, CHP, LIN = "MAT-FAB-EMR-084", "MAT-FAB-NVY-084", "MAT-FAB-IVR-084", "MAT-FAB-CHP-084", "MAT-FAB-LIN-066"
WHF = "MAT-FAB-WHT-066"
OXB, LTN, LBK = "MAT-LEA-OXB-029", "MAT-LEA-TAN-029", "MAT-LEA-BLK-029"
WMB, CRM, BMB = "MAT-STN-WHT-021", "MAT-STN-MRB-014", "MAT-STN-BLK-016"
GCL, GOP, MIR, CRY, STG, BLB = "MAT-GLS-CLR-001", "MAT-GLS-OPL-001", "MAT-GLS-MIR-001", "MAT-GLS-CRY-001", "MAT-GLS-STN-001", "MAT-LGT-BLB-001"
CAN, WAX = "MAT-CAN-WEB-001", "MAT-WAX-IVR-001"
AUB, DCO = "MAT-TEX-AUB-001", "MAT-TEX-DCO-001"
CLS = ["modern_classic"]; MOD = ["modern"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, vgrain=None, mod="classic_family"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})


def seated(seats, sh):
    items[-1]["seats"] = seats; items[-1]["seat_height"] = sh


LIV = ["living", "majlis"]
# ================================================================== ROYAL (baroque, rococo, empire, Italian classic)
proc("ARM-FTL-ROY-068", "armchair", "furniture", "ROY", "Royal armchair, gilded carved frame, oval back, ivory-gold brocade",
     "فوتيه ملكي، إطار محفور مذهّب، ضهر بيضاوي، بروكار عاجي ودهبي", "armchair_royal", {"oval": True},
     {"frame": [GLF, DEG, WAL], "fabric": [BRC, DMS, IVV, PWB], "cushion": [BRC, DMS, IVV, PWB]}, {"frame": GLF, "fabric": BRC, "cushion": BRC},
     CLS, LIV + ["master_bedroom"], "premium", 6800, C(0.6),
     "Beech frame carved with a serpentine seat rail and cartouche, cabriole legs with knee rosettes, scrolled arm supports and an oval moulded back with a shell crest; water-gilt finish, sprung seat, {dims}.",
     "إطار زان محفور بحزام مقعد متموج وخرطوشة، ورجول كابريول بوردة على الركبة، ومساند إيد ملفوفة، وضهر بيضاوي بإطار مقولب وتاج صدفة؛ تشطيب تذهيب، قعدة سوست، {dims}.")
seated(1, 0.46)
proc("ARM-ARC-ROY-068", "armchair", "furniture", "ROY", "Rococo armchair, duck-egg painted frame, arched back, powder-blue velvet",
     "فوتيه روكوكو، إطار مدهون أزرق فاتح، ضهر مقوس، مخمل أزرق بودري", "armchair_royal", {"oval": False},
     {"frame": [DEG, GLF, PWH], "fabric": [PWB, IVV, CHP, DMS], "cushion": [PWB, IVV, CHP, DMS]}, {"frame": DEG, "fabric": PWB, "cushion": PWB},
     CLS, LIV + ["master_bedroom"], "premium", 5600, C(0.6),
     "Carved beech frame in a chalky duck-egg painted finish, arched upholstered back with a shell crest, cabriole legs, padded arms, powder-blue velvet-look cover, {dims}.",
     "إطار زان محفور بدهان أزرق فاتح مطفي، وضهر مقوس منجّد بتاج صدفة، ورجول كابريول، ومساند إيد منجدة، وقماش مخمل أزرق بودري، {dims}.")
seated(1, 0.46)
proc("SOF-CNP-ROY-210", "sofa", "furniture", "ROY", "Royal canape sofa, gilded carved frame, burgundy damask, 210 cm",
     "كنبة كانابيه ملكي، إطار محفور مذهّب، دمسكو عنابي، 210 سم", "sofa_royal", {},
     {"frame": [GLF, WAL, DEG], "fabric": [DMS, BRC, BRG, IVV], "cushion": [DMS, BRC, BRG, IVV]}, {"frame": GLF, "fabric": DMS, "cushion": DMS},
     CLS, LIV, "luxury", 16500, C(0.8),
     "Three-seat canape: carved serpentine crest with central shell, upholstered back, padded arms on scrolled supports, serpentine seat rail with cartouche, six cabriole legs; gilt finish, burgundy tone-on-tone damask, {dims}.",
     "كنبة كانابيه تلات مقاعد: تاج محفور متموج بصدفة في النص، وضهر منجّد، ومساند إيد على دعامات ملفوفة، وحزام مقعد متموج بخرطوشة، وست رجول كابريول؛ تذهيب ودمسكو عنابي، {dims}.")
seated(3, 0.46)
proc("BEN-CAB-ROY-110", "bench", "furniture", "ROY", "Royal bench on cabriole legs, gilded, damask seat, 110 cm",
     "بنش ملكي على رجول كابريول، مذهّب، قعدة دمسكو، 110 سم", "bench_royal", {},
     {"frame": [GLF, DEG, WAL], "cushion": [DMS, BRC, PWB, BRG]}, {"frame": GLF, "cushion": DMS},
     CLS, LIV + ["master_bedroom", "entrance"], "premium", 4300, C(0.5),
     "Window or bed-end bench: welted upholstered seat on carved serpentine aprons with cartouches, four cabriole legs with knee rosettes, gilt finish, {dims}.",
     "بنش شباك أو آخر السرير: قعدة منجدة بالبايبينج على أحزمة محفورة متموجة بخراطيش، وأربع رجول كابريول بوردة، تذهيب، {dims}.")
seated(2, 0.47)
proc("CNS-GLT-ROY-130", "console", "furniture", "ROY", "Gilded console with white marble top, 130 cm",
     "كونسول مذهّب بسطح رخام أبيض، 130 سم", "console_gilt", {},
     {"top": [WMB, CRM, BMB], "frame": [GLF, DEG]}, {"top": WMB, "frame": GLF},
     CLS, ["entrance", "living", "majlis"], "premium", 7800, C(0.6),
     "Moulded-edge marble top on a carved apron with shell cartouche and end scrolls, four cabriole legs joined by a curved X-stretcher with a turned urn, gilt finish, {dims}.",
     "سطح رخام بحافة مقولبة على حزام محفور بخرطوشة صدفة ولفات في الأطراف، وأربع رجول كابريول بينهم شداد X مقوس وفازة مخروطة، تذهيب، {dims}.")
proc("MIR-CRS-ROY-110", "mirror", "decor", "ROY", "Gilded overmantel mirror with carved crest, 110 x 140 cm",
     "مراية مذهبة بتاج محفور، 110 × 140 سم", "mirror_crested", {},
     {"frame": [GLF, DEG], "glass": [MIR]}, {"frame": GLF, "glass": MIR},
     CLS, ["entrance", "living", "majlis", "dining"], "premium", 4200, C(),
     "Deep stepped moulded frame with a bead and corner rosettes, carved shell-and-scroll crest, 5 mm silvered glass, gilt finish, {dims}; hangs on a French cleat.",
     "إطار مقولب عميق متدرج ببيدة ووردات في الأركان، وتاج محفور صدفة ولفات، ومراية 5 مم، تذهيب، {dims}؛ تتعلق على كليت.")
proc("PND-CHD-ROY-090", "chandelier", "lighting", "ROY", "Crystal chandelier, twelve candle arms, gilded, 90 cm",
     "نجفة كريستال، 12 دراع شمعة، مذهبة، 90 سم", "chandelier_crystal", {},
     {"metal": [GLF, BRS, NKL], "crystal": [CRY], "bulb": [BLB]}, {"metal": GLF, "crystal": CRY, "bulb": BLB},
     CLS, ["majlis", "living", "dining", "entrance"], "luxury", 9800, C(),
     "Two tiers of S-scroll arms (8 + 4) on a turned baluster column, candle cups with E14 candle bulbs, crystal bead festoons and faceted drops, crowning ring, chain and canopy; for ceilings over 3 m, {dims} with 400 mm drop.",
     "دورين أدرع S (8 + 4) على عمود مخروط، وكاسات شمع بلمبات E14 شمعة، وسلاسل خرز كريستال ودلايات مقطوعة، وحلقة تاج، وسلسلة وكاب سقف؛ للأسقف أعلى من 3 م، {dims} مع 400 مم سلسلة.")
proc("DRS-BMB-ROY-110", "dresser", "furniture", "ROY", "Bombe commode, duck-egg painted, marble top, gilt mounts",
     "كومود بومبيه، مدهون أزرق فاتح، سطح رخام، إكسسوار مذهب", "commode_bombe", {},
     {"body": [DEG, MAH, GBK, PWH], "drawer": [DEG, MAH, GBK, PWH], "handle": [GLF, BRS], "top": [WMB, CRM, BMB], "frame": [GLF, BRS]},
     {"body": DEG, "drawer": DEG, "handle": GLF, "top": WMB, "frame": GLF},
     CLS, ["master_bedroom", "living", "entrance"], "luxury", 8900, C(0.7),
     "Two-drawer commode with a serpentine front and swelling sides, carved apron, short cabriole feet with gilt sabots, bail handles and escutcheons, shaped marble top, {dims}.",
     "كومود درجين بواجهة متموجة وجوانب منتفخة، وحزام محفور، ورجول كابريول قصيرة بحذاء مذهب، ومقابض حلقة ومفاتيح، وسطح رخام مشكّل، {dims}.")
proc("BED-SLG-ROY-180", "bed", "furniture", "ROY", "Empire sleigh bed, mahogany with gilt mounts, 180 x 200",
     "سرير مزلقة إمباير، ماهوجني بإكسسوار مذهب، 180 × 200", "bed_sleigh", {"mw": 1.80, "ml": 2.00},
     {"wood": [MAH, WAL, GBK], "metal": [GLF, BRS], "bedding": [WHF, IVV]}, {"wood": MAH, "metal": GLF, "bedding": WHF},
     CLS, ["master_bedroom"], "luxury", 14500, C(0.7, 0.0, 0.6, 0.6),
     "Head and foot boards scrolling outward, deep side rails with gilt rosette mounts and star medallions, plinth feet, slatted deck for a 180 x 200 mattress; French-polished mahogany, {dims}.",
     "لوح راس ورجل ملفوفين لبرا، وجوانب عميقة بوردات مذهبة ونجمة في النص، ورجول قاعدة، وشرايح لمرتبة 180 × 200؛ ماهوجني تلميع فرنساوي، {dims}.")
proc("STB-GRD-ROY-060", "side_table", "furniture", "ROY", "Empire gueridon, marble top on mahogany column, 60 cm",
     "ترابيزة جيريدون إمباير، رخام على عمود ماهوجني، 60 سم", "gueridon", {},
     {"top": [WMB, BMB, CRM], "wood": [MAH, GBK, WAL], "metal": [GLF, BRS]}, {"top": BMB, "wood": MAH, "metal": GLF},
     CLS, LIV + ["master_bedroom", "entrance"], "premium", 3600, C(0.3),
     "Round marble top on a banded apron, turned column with gilt capital and astragal, concave triangular plinth on three gilt ball feet, {dims}.",
     "سطح رخام مدور على حزام بشريط مذهب، وعمود مخروط بتاج وحلقة مذهبة، وقاعدة مثلث مقعرة على تلات رجول كورة مذهبة، {dims}.")
proc("DTB-PED-ROY-240", "dining_table", "furniture", "ROY", "Italian classic dining table, marble on twin pedestals, 240 cm",
     "سفرة كلاسيك إيطالي، رخام على قاعدتين، 240 سم", "table_pedestal_marble", {},
     {"top": [WMB, CRM, BMB], "wood": [MAH, WAL, GBK], "metal": [GLF, BRS]}, {"top": WMB, "wood": MAH, "metal": GLF},
     CLS, ["dining"], "luxury", 18500, C(0.9, 0.9, 0.9, 0.9),
     "40 mm moulded-edge marble top on two turned baluster pedestals with gilt rings, stepped plinths and four scroll feet each, joined by a moulded beam; seats 8, {dims}.",
     "سطح رخام 40 مم بحافة مقولبة على قاعدتين مخروطتين بحلقات مذهبة، وقواعد متدرجة بأربع رجول ملفوفة لكل واحدة، بينهم كمرة مقولبة؛ 8 أشخاص، {dims}.")
seated(8, None)
proc("DCH-ROY-ROY-052", "dining_chair", "furniture", "ROY", "Royal dining chair, carved walnut, damask back and seat",
     "كرسي سفرة ملكي، جوز محفور، ضهر وقعدة دمسكو", "chair_dining_royal", {},
     {"frame": [WAL, GLF, DEG, MAH], "fabric": [DMS, BRC, BRG, PWB], "cushion": [DMS, BRC, BRG, PWB]}, {"frame": WAL, "fabric": DMS, "cushion": DMS},
     CLS, ["dining"], "premium", 2900, C(0.5),
     "High upholstered back in a carved frame with shell crest, serpentine seat rail with cartouche, cabriole front legs with knee rosettes, raked back legs, {dims}.",
     "ضهر عالي منجد في إطار محفور بتاج صدفة، وحزام مقعد متموج بخرطوشة، ورجول كابريول قدام بوردة، ورجول ورا مايلة، {dims}.")
seated(1, 0.48)
proc("CDL-CND-ROY-055", "candle_holder", "decor", "ROY", "Gilded five-light candelabra with ivory candles",
     "شمعدان مذهب خمس شمعات بشمع عاجي", "candelabra", {},
     {"metal": [GLF, BRS, NKL], "wax": [WAX]}, {"metal": GLF, "wax": WAX},
     CLS, ["dining", "majlis", "living"], "mid", 1100, C(),
     "Stepped round foot, turned baluster stem, four S-scroll arms and a central light with drip pans and 22 mm ivory candles, {dims}.",
     "قاعدة مدورة متدرجة، وساق مخروطة، وأربع أدرع S ونور في النص بأطباق شمع وشمع عاجي 22 مم، {dims}.")
proc("PED-COL-ROY-110", "pedestal", "decor", "ROY", "Fluted marble display column, 110 cm",
     "عمود عرض رخام محزز، 110 سم", "column_pedestal", {},
     {"stone": [WMB, CRM, BMB], "metal": [GLF, BRS]}, {"stone": WMB, "metal": GLF},
     CLS, ["entrance", "living", "majlis"], "premium", 3400, C(),
     "Stepped square plinth, torus base, fluted round shaft with gilt astragal, echinus and square top slab for an urn or sculpture, {dims}; solid stone, about 95 kg.",
     "قاعدة مربعة متدرجة، وحلقة، وجسم مدور محزز بحلقة مذهبة، وتاج وبلاطة مربعة فوق لفازة أو تمثال، {dims}؛ حجر مصمت حوالي 95 كجم.")
proc("CUS-DMS-ROY-050", "throw_cushion", "textiles", "ROY", "Damask cushion trio: two squares and a bolster",
     "طقم خداديات دمسكو: اتنين مربع ومسند أسطواني", "cushions_classic", {},
     {"cushion": [DMS, BRC, BRG], "fabric": [BRC, DMS, IVV]}, {"cushion": DMS, "fabric": BRC},
     CLS, LIV + ["master_bedroom"], "mid", 650, C(),
     "Two 50 x 50 cm piped damask squares and a gathered brocade bolster with covered buttons, feather-pad inners, {dims} as placed.",
     "خداديتين 50 × 50 سم دمسكو بالبايبينج، ومسند أسطواني بروكار مكشكش بزراير مكسوة، حشو ريش، {dims} زي ما هي متحطة.", mod="classic_bed")
proc("RUG-AUB-ROY-250", "rug", "textiles", "ROY", "Aubusson-style flat-weave rug, cream and dusty rose, 250 x 350",
     "سجادة منسوجة على طريقة أوبيسون، كريمي ووردي، 250 × 350", "rug_plain", {"W": 2.50, "L": 3.50, "t": 0.008},
     {"fabric": [AUB]}, {"fabric": AUB},
     CLS, LIV + ["master_bedroom", "dining"], "premium", 5200, C(),
     "Flat-weave wool rug in the Aubusson manner: cream field, dusty-rose oval medallion and wreath, blue-grey border with a rose vine; original pattern, {dims}.",
     "سجادة صوف منسوجة على طريقة أوبيسون: أرضية كريمي، وميدالية بيضاوي وردي وإكليل، وبرواز أزرق رمادي بفرع ورد؛ تصميم أصلي، {dims}.", mod="bedroom")
# ================================================================== ENGLISH CLASSIC (Victorian, Georgian, Regency, colonial)
proc("SOF-CHS-ENG-220", "sofa", "furniture", "ENG", "Chesterfield sofa, oxblood leather, 220 cm",
     "كنبة تشسترفيلد، جلد أوكسبلود، 220 سم", "sofa_chesterfield", {},
     {"fabric": [OXB, LTN, LBK, EMR], "cushion": [OXB, LTN, LBK, EMR], "legs": [MAH, WAL]}, {"fabric": OXB, "cushion": OXB, "legs": MAH},
     CLS, LIV + ["home_office"], "luxury", 15800, C(0.8),
     "Back and arms at one height with deep diamond buttoning and a rolled top edge, two loose welted seat cushions, turned bun feet; full-grain aniline leather in oxblood, {dims}.",
     "ضهر ومساند بنفس الارتفاع بتنجيد زراير ماسي عميق وحافة ملفوفة، وخدادتين قعدة بالبايبينج، ورجول كورة مخروطة؛ جلد طبيعي أوكسبلود، {dims}.", mod="classic_living")
seated(3, 0.46)
proc("ARM-WNG-ENG-080", "armchair", "furniture", "ENG", "Wingback armchair, tartan wool, cabriole legs",
     "فوتيه بجناحين، صوف تارتان، رجول كابريول", "chair_wing", {},
     {"fabric": [TRT, OXB, EMR, BRG], "cushion": [TRT, OXB, EMR, BRG], "legs": [MAH, WAL]}, {"fabric": TRT, "cushion": TRT, "legs": MAH},
     CLS, LIV + ["home_office", "master_bedroom"], "premium", 5400, C(0.7),
     "Tall back with shaped wings sweeping into rolled arms, deep loose seat cushion, short cabriole front legs and raked back legs in mahogany, tartan wool cover, {dims}.",
     "ضهر عالي بجناحين مشكّلين نازلين على مساند ملفوفة، وخدادة قعدة عميقة، ورجول كابريول قصيرة قدام ومايلة ورا من الماهوجني، قماش صوف تارتان، {dims}.")
seated(1, 0.46)
proc("BKC-BRK-ENG-180", "bookcase", "furniture", "ENG", "Victorian breakfront bookcase, mahogany, glazed, 180 cm",
     "مكتبة فيكتوري بارزة من النص، ماهوجني، بزجاج، 180 سم", "bookcase_breakfront", {},
     {"wood": [MAH, WAL], "door": [MAH, WAL], "glass": [GCL], "handle": [BRS, BBZ]}, {"wood": MAH, "door": MAH, "glass": GCL, "handle": BRS},
     CLS, ["home_office", "living", "majlis"], "luxury", 16000, C(0.8),
     "Three-section breakfront: projecting centre, raised-panel cupboard base, glazed upper doors with glazing bars, adjustable shelves, moulded waist, frieze and cornice, plinth base; wall-fixed, {dims}.",
     "مكتبة تلات أجزاء بالنص بارز: قاعدة دواليب بحشوات بارزة، وأبواب علوية زجاج بقواطيع، ورفوف متحركة، وكرانيش مقولبة وقاعدة؛ تتثبت في الحيطة، {dims}.")
proc("DSK-PED-ENG-150", "desk", "furniture", "ENG", "Georgian pedestal desk, mahogany with leather inset, 150 cm",
     "مكتب جورجي بقاعدتين، ماهوجني بسطح جلد، 150 سم", "desk_pedestal", {},
     {"wood": [MAH, WAL], "drawer": [MAH, WAL], "handle": [BRS, BBZ], "leather": [OXB, LTN, LBK]}, {"wood": MAH, "drawer": MAH, "handle": BRS, "leather": OXB},
     CLS, ["home_office"], "luxury", 11500, C(0.9, 0.0, 0.0, 0.0),
     "Moulded top with a tooled leather writing inset, kneehole frieze drawer, two pedestals of three graduated cock-beaded drawers with brass bail handles, plinth bases, {dims}.",
     "سطح مقولب بجلد كتابة، ودرج في النص فوق مكان الرجلين، وقاعدتين كل واحدة تلات أدراج متدرجة ببيدة ومقابض حلقة نحاس، {dims}.")
proc("DCH-SBR-ENG-048", "chair", "furniture", "ENG", "Regency sabre-leg chair, mahogany, burgundy seat",
     "كرسي ريجنسي برجول سيف، ماهوجني، قعدة عنابي", "chair_regency", {},
     {"wood": [MAH, GBK, WAL], "fabric": [BRG, TRT, EMR, DMS], "metal": [BRS]}, {"wood": MAH, "fabric": BRG, "metal": BRS},
     CLS, ["dining", "home_office", "living"], "mid", 2400, C(0.5),
     "Sabre legs front and back, broad curved top rail with an inlaid brass line, carved middle bar with rosette, drop-in upholstered seat, {dims}.",
     "رجول سيف قدام وورا، ودراع ضهر عريض مقوس بخط نحاس مطعّم، وعارضة محفورة بوردة، وقعدة منجدة بتتركب، {dims}.")
seated(1, 0.46)
proc("ARM-PLN-ENG-066", "armchair", "furniture", "ENG", "Colonial planter's chair, teak and cane",
     "كرسي بلانتر كولونيال، تيك وخوص", "chair_planter", {},
     {"wood": [TEA, MAH], "cane": [CAN]}, {"wood": TEA, "cane": CAN},
     CLS + ["warm_contemporary"], LIV + ["home_office"], "premium", 3900, C(0.9),
     "Low reclined teak frame with cane-webbed seat and back, long flat arms that extend forward as leg rests, turned front legs, {dims}.",
     "إطار تيك واطي مايل بقعدة وضهر خوص، ومساند إيد طويلة بتطلع لقدام تتحط عليها الرجلين، ورجول قدام مخروطة، {dims}.")
seated(1, 0.36)
proc("STB-BTL-ENG-076", "tray_table", "furniture", "ENG", "Butler's tray table, mahogany on folding stand",
     "ترابيزة صينية بتلر، ماهوجني على حامل بيتطبق", "butler_tray", {},
     {"wood": [MAH, GBK, WAL], "leather": [OXB, LTN], "metal": [BRS]}, {"wood": MAH, "leather": LTN, "metal": BRS},
     CLS, LIV + ["home_office"], "mid", 1900, C(0.4),
     "Lift-off tray with four gallery sides and hand-holds, brass hinges, on a folding X stand with leather straps, {dims}.",
     "صينية بتتشال بأربع جوانب ومسكات، ومفصلات نحاس، على حامل X بيتطبق بأحزمة جلد، {dims}.")
proc("FLP-LIB-ENG-155", "floor_lamp", "lighting", "ENG", "Library floor lamp, reeded brass, pleated shade",
     "أباجورة أرضي مكتبة، نحاس محزز، شيد بليسيه", "floor_lamp_library", {},
     {"metal": [BRS, BBZ, NKL], "shade": [LIN, IVV, EMR], "bulb": [BLB]}, {"metal": BRS, "shade": LIN, "bulb": BLB},
     CLS, LIV + ["home_office", "master_bedroom"], "mid", 2300, C(),
     "Weighted stepped base, reeded brass column with turned collar, harp and finial, knife-pleated linen-look shade, E27, {dims}.",
     "قاعدة تقيلة متدرجة، وعمود نحاس محزز بطوق مخروط، وهارب وتاج، وشيد بليسيه، E27، {dims}.")
proc("POF-BTN-ENG-056", "pouf", "furniture", "ENG", "Victorian buttoned pouf, tartan wool",
     "بوف فيكتوري بزراير، صوف تارتان", "pouf_victorian", {},
     {"fabric": [TRT, OXB, BRG, EMR], "legs": [MAH, WAL]}, {"fabric": TRT, "legs": MAH},
     CLS, LIV + ["master_bedroom", "home_office"], "mid", 1800, C(),
     "Round domed deep-buttoned top, pleated skirt with corded edge, four turned mahogany bun feet, {dims}.",
     "سطح مدور مقبب بزراير عميقة، وجيبة بليسيه بحبل على الحافة، وأربع رجول كورة ماهوجني، {dims}.")
proc("CUS-TRT-ENG-050", "throw_cushion", "textiles", "ENG", "Tartan cushion trio: two squares and a bolster",
     "طقم خداديات تارتان: اتنين مربع ومسند أسطواني", "cushions_classic", {},
     {"cushion": [TRT, BRG, EMR], "fabric": [BRG, TRT, OXB]}, {"cushion": TRT, "fabric": BRG},
     CLS, LIV + ["master_bedroom", "home_office"], "economy", 550, C(),
     "Two 50 x 50 cm piped tartan wool squares and a gathered burgundy velvet bolster with covered buttons, {dims} as placed.",
     "خداديتين 50 × 50 سم صوف تارتان بالبايبينج، ومسند أسطواني مخمل عنابي بزراير، {dims} زي ما هي متحطة.", mod="classic_bed")
proc("MIR-CNV-ENG-060", "mirror", "decor", "ENG", "Regency convex mirror, gilded ball frame, 60 cm",
     "مراية محدبة ريجنسي، إطار مذهب بكور، 60 سم", "mirror_convex", {},
     {"frame": [GLF, BRS], "slip": [GBK, GLF], "mirror": [MIR]}, {"frame": GLF, "slip": GBK, "mirror": MIR},
     CLS, ["entrance", "living", "dining", "home_office"], "mid", 2100, C(),
     "Domed convex glass inside an ebonised slip, deep gilt frame with a moulded outer edge and a concave cove set with applied balls, turned finial, {dims}.",
     "مراية محدبة جوه شريط أسود، وإطار مذهب عميق بحافة مقولبة ومجرى مقعر فيه كور متركبة، وتاج مخروط فوق، {dims}.")
# ================================================================== ART SCHOOLS (Art Deco, Art Nouveau, postmodern, neoplastic)
proc("ARM-SHL-DCO-080", "armchair", "furniture", "DCO", "Art Deco shell chair, emerald velvet channels, brass plinth",
     "كرسي صدفة آرت ديكو، مخمل زمردي بقنوات، قاعدة نحاس", "chair_shell_deco", {},
     {"fabric": [EMR, NVY, BRG, PWB, CHP], "cushion": [EMR, NVY, BRG, PWB, CHP], "metal": [BRS, NKL]}, {"fabric": EMR, "cushion": EMR, "metal": BRS},
     CLS + ["modern"], LIV + ["master_bedroom"], "premium", 6200, C(0.6),
     "Fan back of nine padded channels radiating like a scallop shell, upholstered base with welted seat cushion, stepped round brass plinth, emerald velvet-look cover, {dims}.",
     "ضهر مروحة من تسع قنوات منجدة طالعة زي الصدفة، وقاعدة منجدة بخدادة بالبايبينج، على قاعدة مدورة نحاس متدرجة، مخمل زمردي، {dims}.")
seated(1, 0.44)
proc("SBD-FAN-DCO-180", "sideboard", "furniture", "DCO", "Art Deco sideboard, piano black with brass sunray inlay, 180 cm",
     "بوفيه آرت ديكو، أسود بيانو بتطعيم نحاس شمسي، 180 سم", "sideboard_deco", {},
     {"body": [GBK, WAL, MAH], "door": [GBK, WAL, MAH], "metal": [BRS, NKL], "top": [GBK, BMB, WAL]}, {"body": GBK, "door": GBK, "metal": BRS, "top": GBK},
     CLS + ["modern"], ["dining", "living", "majlis"], "luxury", 9800, C(0.7),
     "Quarter-round ends, four flush doors with slim vertical brass pulls, inlaid brass sunray fan across the centre doors, stepped recessed brass plinth, high-gloss piano lacquer, {dims}.",
     "أطراف ربع دايرة، وأربع ضلف مستوية بمقابض نحاس رفيعة، وتطعيم نحاس على شكل شمس على الضلفتين اللي في النص، وقاعدة نحاس داخلة متدرجة، لاكيه بيانو لامع، {dims}.")
proc("CTB-DRM-DCO-100", "coffee_table", "furniture", "DCO", "Art Deco cocktail table, piano black and reeded brass, 100 cm",
     "ترابيزة وسط آرت ديكو، أسود بيانو ونحاس محزز، 100 سم", "coffee_deco", {},
     {"top": [GBK, BMB, WAL], "body": [GBK, WAL], "metal": [BRS, NKL]}, {"top": GBK, "body": GBK, "metal": BRS},
     CLS + ["modern"], LIV, "premium", 5600, C(0.5, 0.5, 0.5, 0.5),
     "Round lacquered top with a brass edge band, recessed drum dressed with vertical brass reeds, stepped round plinth, {dims}.",
     "سطح مدور لاكيه بشريط نحاس على الحافة، وأسطوانة داخلة عليها عيدان نحاس رأسية، وقاعدة مدورة متدرجة، {dims}.")
proc("PND-TRD-DCO-052", "pendant", "lighting", "DCO", "Art Deco tiered pendant, opal glass and brass, 52 cm",
     "دلاية آرت ديكو متدرجة، زجاج أوبال ونحاس، 52 سم", "pendant_tiered_deco", {},
     {"glass": [GOP], "metal": [BRS, NKL], "bulb": [BLB]}, {"glass": GOP, "metal": BRS, "bulb": BLB},
     CLS + ["modern"], ["dining", "living", "entrance", "majlis"], "premium", 3200, C(),
     "Three stepped opal-glass tiers held by brass bands and spokes over a stepped glass bowl, central stem and ceiling canopy, 3 x E27, {dims} with 550 mm drop.",
     "تلات أدوار زجاج أوبال متدرجة ماسكاها أشرطة ودعامات نحاس فوق طاسة زجاج متدرجة، وعمود في النص وكاب سقف، 3 × E27، {dims} مع 550 مم تدلي.")
proc("MIR-FAN-DCO-090", "mirror", "decor", "DCO", "Art Deco fan mirror, bevelled segments and brass fillets",
     "مراية مروحة آرت ديكو، قطع مشطوفة وفواصل نحاس", "mirror_fan_deco", {},
     {"mirror": [MIR], "metal": [BRS, NKL], "wood": [GBK, MAH]}, {"mirror": MIR, "metal": BRS, "wood": GBK},
     CLS + ["modern"], ["entrance", "living", "dining", "master_bedroom"], "premium", 3800, C(),
     "Round-topped centre mirror ringed by bevelled mirror segments, sunray in the arch and panels at the sides, divided by slim brass fillets on a lacquered backing, {dims}.",
     "مراية في النص راسها مدور حواليها قطع مراية مشطوفة، شكل شمس في القوس وألواح على الجناب، مفصولين بفواصل نحاس رفيعة على ضهر لاكيه، {dims}.")
proc("RUG-DCO-DCO-200", "rug", "textiles", "DCO", "Art Deco rug, navy with gold fans, 200 x 300",
     "سجادة آرت ديكو، كحلي بمراوح دهبي، 200 × 300", "rug_plain", {"W": 2.00, "L": 3.00, "t": 0.012},
     {"fabric": [DCO]}, {"fabric": DCO},
     CLS + ["modern"], LIV + ["master_bedroom", "dining"], "premium", 4200, C(),
     "Hand-tufted wool rug: navy field, gold corner fans and a stepped central diamond in gold and ivory; original pattern, {dims}.",
     "سجادة صوف تافتد يدوي: أرضية كحلي، ومراوح دهبي في الأركان، ومعين متدرج في النص دهبي وعاجي؛ تصميم أصلي، {dims}.", mod="bedroom")
proc("CNS-WHP-NVO-120", "console", "furniture", "NVO", "Art Nouveau console, walnut whiplash stems, 120 cm",
     "كونسول آرت نوفو، سيقان جوز متموجة، 120 سم", "console_whiplash", {},
     {"top": [WAL, MAH, CRM], "wood": [WAL, MAH]}, {"top": WAL, "wood": WAL},
     CLS, ["entrance", "living", "majlis"], "premium", 6400, C(0.6),
     "Top with an undulating front edge on two end frames of twin whiplash stems that swell into the top and root into the floor, undulating apron, low pill-shaped shelf, solid walnut, {dims}.",
     "سطح بحافة قدام متموجة على إطارين كل واحد ساقين متموجين بيتخنوا ناحية السطح وبيتفرعوا على الأرض، وحزام متموج، ورف واطي بيضاوي، جوز مصمت، {dims}.")
proc("TLP-STG-NVO-040", "table_lamp", "lighting", "NVO", "Leaded stained-glass dome lamp, bronze base",
     "أباجورة قبة زجاج معشق، قاعدة برونز", "lamp_stained_dome", {},
     {"shade": [STG], "metal": [BBZ, BRS], "bulb": [BLB]}, {"shade": STG, "metal": BBZ, "bulb": BLB},
     CLS + ["bohemian"], LIV + ["home_office", "master_bedroom"], "premium", 2600, C(),
     "Dome shade of amber and green glass panes divided by lead cames (ribs and rings), bronze-finish base with a swelling stem and domed foot, 2 x E14, {dims}.",
     "شيد قبة من زجاج كهرماني وأخضر مقسوم بشرايح رصاص، وقاعدة برونز بساق منتفخة ورجل مقببة، 2 × E14، {dims}.")
proc("MIR-ORG-NVO-070", "mirror", "decor", "NVO", "Art Nouveau mirror, organic carved walnut frame",
     "مراية آرت نوفو، إطار جوز محفور عضوي", "mirror_organic", {},
     {"frame": [WAL, MAH, GLF, BBZ], "mirror": [MIR]}, {"frame": WAL, "mirror": MIR},
     CLS + ["bohemian"], ["entrance", "living", "master_bedroom"], "mid", 2200, C(),
     "Tall organic outline with a pointed crown flowing into swelling sides, softly carved frame with curling tendrils at the crown and base, {dims}.",
     "شكل عضوي طويل براس مدببة نازلة على جوانب منتفخة، وإطار محفور ناعم بفروع ملفوفة فوق وتحت، {dims}.")
proc("STB-COL-PMO-046", "side_table", "furniture", "PMO", "Postmodern column side table, blush and teal",
     "ترابيزة جنب بوست مودرن عمود، بينك وتيل", "side_column_pomo", {},
     {"body": [BLS, YEL, DEG, PWH], "accent": [TEAL, BLU, RED, GBK], "top": [WMB, CRM, BMB]}, {"body": BLS, "accent": TEAL, "top": WMB},
     MOD + CLS, ["living", "master_bedroom", "entrance"], "mid", 1900, C(0.3),
     "Fat painted column with a contrasting torus band and flared capital, stepped square base, round marble top; a playful classical quotation, {dims}.",
     "عمود مدهون تخين بحلقة بلون مختلف وتاج مفتوح، وقاعدة مربعة متدرجة، وسطح رخام مدور؛ اقتباس كلاسيكي مرح، {dims}.")
proc("DCH-ARC-PMO-056", "chair", "furniture", "PMO", "Postmodern arch chair, teal frame, blush back",
     "كرسي بوست مودرن بقوس، إطار تيل، ضهر بينك", "chair_arch_pomo", {},
     {"frame": [TEAL, BLU, GBK, PWH], "accent": [BLS, YEL, RED, PWH], "fabric": [EMR, BRG, CHP, NVY]}, {"frame": TEAL, "accent": BLS, "fabric": CHP},
     MOD, ["dining", "home_office", "living"], "mid", 2200, C(0.5),
     "Chunky lacquered frame of block legs, flat back panel cut with a large semicircular arch, ball finials, upholstered seat pad, {dims}.",
     "إطار لاكيه تقيل برجول بلوك، وضهر مسطح مقصوص منه قوس نص دايرة كبير، وكور فوق، وقعدة منجدة، {dims}.")
seated(1, 0.47)
proc("BKC-GRD-NPL-120", "bookcase", "furniture", "NPL", "Primary-colour grid bookcase, black frame, 120 cm",
     "مكتبة شبكة ألوان أساسية، إطار أسود، 120 سم", "bookcase_destijl", {},
     {"frame": [PBK, GBK], "red": [RED], "yellow": [YEL], "blue": [BLU], "white": [PWH]},
     {"frame": PBK, "red": RED, "yellow": YEL, "blue": BLU, "white": PWH},
     MOD, ["children_bedroom", "home_office", "living"], "premium", 4800, C(0.6),
     "Asymmetric grid of matt-black slabs whose shelves overshoot the sides, cells closed by red, yellow, blue and white back panels and one blue door; an original neoplastic composition, wall-fixed, {dims}.",
     "شبكة غير متماثلة من ألواح أسود مطفي والرفوف طالعة عن الجناب، وخانات مقفولة بضهر أحمر وأصفر وأزرق وأبيض وضلفة زرقا؛ تكوين أصلي، تتثبت في الحيطة، {dims}.")
proc("STB-PLN-NPL-045", "side_table", "furniture", "NPL", "Primary-plane side table, red, yellow and blue",
     "ترابيزة جنب ألواح ألوان أساسية، أحمر وأصفر وأزرق", "side_planes", {},
     {"frame": [PWH, PBK], "red": [RED], "yellow": [YEL], "blue": [BLU]}, {"frame": PWH, "red": RED, "yellow": YEL, "blue": BLU},
     MOD, ["living", "children_bedroom", "home_office"], "mid", 1600, C(0.3),
     "Interlocking lacquered planes: white base and block, blue and yellow uprights, red top, each offset like a small composition, {dims}.",
     "ألواح لاكيه متداخلة: قاعدة وبلوك أبيض، وقوايم أزرق وأصفر، وسطح أحمر، كل واحد مزاح زي تكوين صغير، {dims}.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "20-classic-family", "items": items},
          open(os.path.join(HERE, "batch_20_classic_family.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
