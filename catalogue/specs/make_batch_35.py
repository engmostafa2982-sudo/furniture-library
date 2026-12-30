"""Writes batch_35_modern_furniture.json: 40 modern pieces from 23 new builders in
tools/procedural/modern_b35.py (dining and lounge seating, a daybed, storage, desks, lighting and
bathroom accessories); 16 are second sizes or finishes of those builders.
Run: python3 -I catalogue/specs/make_batch_35.py. All prices are estimates (price_est)."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SMK, WAL, OAK, WOK = "MAT-WOD-SMK-068", "MAT-WOD-WAL-066", "MAT-WOD-OAK-068", "MAT-WOD-WOK-068"
BLK, MBK, SST, CHRM, BRS, BSA = "MAT-MET-BLK-046", "MAT-MET-MBK-001", "MAT-MET-SST-001", "MAT-MET-CHR-001", "MAT-MET-BRS-007", "MAT-MET-BSA-001"
PWH, GRG, PCH, PBK, PSG, PSK = "MAT-PNT-WHT-001", "MAT-PNT-GRG-001", "MAT-PNT-CHR-001", "MAT-PNT-BLK-001", "MAT-PNT-SGE-001", "MAT-PNT-SKY-001"
CON, SLDW, SLDS, SLDN = "MAT-CON-GRY-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001", "MAT-SLD-SND-001"
CHF, STN, FOG, OAT, LIN, GRGF, BLKF, SGE, MUS, SKY = ("MAT-FAB-CHR-066", "MAT-FAB-STN-066", "MAT-FAB-FOG-066", "MAT-FAB-OAT-066", "MAT-FAB-LIN-066",
                                                  "MAT-FAB-GRG-066", "MAT-FAB-BLK-066", "MAT-FAB-SGE-066", "MAT-FAB-MUS-066", "MAT-FAB-SKY-066")
BCL, WAF = "MAT-FAB-BCL-001", "MAT-FAB-WAF-001"
VGR, VBK, VTAU, VSLT, VIVR, VCGN = "MAT-FAB-GRY-084", "MAT-FAB-BLK-084", "MAT-FAB-TAU-084", "MAT-FAB-SLT-084", "MAT-FAB-IVR-084", "MAT-FAB-CGN-084"
LBK, LTN, LGR, LCAR, LCRM = "MAT-LEA-BLK-029", "MAT-LEA-TAN-029", "MAT-LEA-GRY-029", "MAT-LEA-CAR-029", "MAT-LEA-CRM-029"
FEL, FELC = "MAT-FEL-GRY-001", "MAT-FEL-CHR-001"
GOP, MIR, WAX, PAP = "MAT-GLS-OPL-001", "MAT-GLS-MIR-001", "MAT-WAX-IVR-001", "MAT-PAP-RIC-001"
CER = "MAT-CER-WHT-001"
TGRY, TWHT, SWHT, SBLK = "MAT-TIL-GRY-001", "MAT-TIL-WHT-001", "MAT-STN-WHT-021", "MAT-STN-BLK-016"
RWG2, RHRB, RNSR, RMOD, RSCN = "MAT-TEX-WRG-002", "MAT-TEX-HRB-001", "MAT-TEX-NSR-001", "MAT-TEX-MOD-001", "MAT-TEX-SCN-001"
MOD = ["modern"]; MAJ = ["majlis"]; WRM = ["warm_contemporary"]; SCN = ["scandinavian"]
KIDS = ["children_bedroom"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, spec_en, spec_ar,
         clr=None, vgrain=None, mod="saudi_b28", fam="ARB", seats=None, seat_h=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": seats, "seat_height": seat_h, "clearance": clr or C(), "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})



CLR, BRZ, GBK, TEA, BLB = "MAT-GLS-CLR-001", "MAT-GLS-BRZ-001", "MAT-PNT-GBK-001", "MAT-WOD-TEA-068", "MAT-LGT-BLB-001"
TRV, LTN2 = "MAT-STN-TRV-009", "MAT-LEA-TAN-029"
LIV, BED, OFF, ENT, DIN, BTH = ["living"], ["master_bedroom"], ["home_office"], ["entrance"], ["dining"], ["bathroom"]
SEC = {"bookcase": "furniture", "cabinet": "furniture", "credenza": "furniture", "desk": "furniture", "wall_desk": "furniture",
       "table_lamp": "lighting", "pedestal": "furniture", "shelving": "furniture", "secretary": "furniture", "wall_lamp": "lighting",
       "clock": "decor", "side_table": "furniture", "dining_table": "furniture", "bench": "furniture", "sideboard": "furniture",
       "pendant": "lighting", "wall_light": "lighting", "trolley": "furniture", "console": "furniture", "armchair": "furniture",
       "stool": "furniture", "mirror": "decor", "wall_console": "furniture", "shoe_cabinet": "furniture", "coat_stand": "furniture",
       "umbrella_stand": "decor", "wardrobe": "furniture", "dressing_table": "furniture", "coffee_table": "furniture"}
TIER = lambda p: "budget" if p < 700 else "mid" if p < 2500 else "premium" if p < 7000 else "luxury"

SEC.update({"chair": "furniture", "dining_chair": "furniture", "ceiling_light": "lighting", "chandelier": "lighting", "lantern": "lighting",
            "bowl": "decor", "sculpture": "decor", "candle_holder": "decor", "tray": "decor", "coat_hook": "decor", "dresser": "furniture",
            "display_cabinet": "furniture", "blanket_chest": "furniture", "ottoman": "furniture", "tray_table": "furniture",
            "wall_shelf": "furniture", "room_divider": "furniture", "headboard": "furniture"})
WHT, WAX = "MAT-FAB-WHT-066", "MAT-WAX-IVR-001"

SEC.update({"dining_chair": "furniture", "armchair": "furniture", "daybed": "furniture", "bookcase": "furniture", "sideboard": "furniture",
            "tv_unit": "furniture", "console": "furniture", "desk": "furniture", "bench": "furniture", "coat_hook": "decor",
            "room_divider": "furniture", "floor_lamp": "lighting", "ceiling_light": "lighting", "wall_light": "lighting",
            "towel_ladder": "sanitary", "stool": "furniture", "mirror_cabinet": "sanitary"})
FLT = "MAT-GLS-FLT-001"
TERP, OCHF = "MAT-PNT-TER-001", "MAT-FAB-OCH-066"
CHRF, GRGW, IVRF = "MAT-FAB-CHR-066", "MAT-FAB-GRG-066", "MAT-FAB-WHT-066"
BCLC, BCLO = "MAT-BCL-CHR-001", "MAT-BCL-OAT-001"

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, vg=None):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, vgrain=vg, mod="modern_b35", fam="MOD", seats=seats, seat_h=seat_h)

CH = C(0.6, 0.0, 0.1, 0.1)
# ---------------------------------------------------------------- dining chairs
N("DCH-ROD-MDR-046", "dining_chair", "chair_rod_pad", "Rod-frame dining chair, black and charcoal", "كرسي سفرة فريم أسياخ، أسود وفحمي",
  "Dining chair: a bent 12 mm black steel rod frame carrying an upholstered seat pad and a separate padded back panel in charcoal fabric",
  "كرسي سفرة: فريم أسياخ حديد أسود 12 مم متني شايل خدادية قعدة منجدة وضهر مبطن منفصل قماش فحمي",
  {"metal": [MBK, BRS, CHRM], "fabric": [CHRF, GRGW, BCL, LBK]}, DIN, 890, clr=CH, seats=1, seat_h=0.46)
N("DCH-ROD-MDR-047", "dining_chair", "chair_rod_pad", "Rod-frame dining chair, brass and ivory boucle", "كرسي سفرة فريم أسياخ، نحاس وبوكليه أوف وايت",
  "Dining chair: a bent brushed-brass rod frame with an ivory boucle seat pad and back panel", "كرسي سفرة: فريم أسياخ نحاس مطفي متني بخدادية قعدة وضهر بوكليه أوف وايت",
  {"metal": [BRS, MBK], "fabric": [BCL, BCLO, VIVR]}, DIN, 1050, clr=CH, seats=1, seat_h=0.46)
N("DCH-UPS-MDR-048", "dining_chair", "chair_upholstered_slim", "Slim upholstered dining chair, greige", "كرسي سفرة منجد رفيع، جريج",
  "Dining chair: fully upholstered seat and straight round-topped back in greige fabric on four slim tapered black steel legs",
  "كرسي سفرة: قعدة وضهر مستقيم راسه مدورة منجدين بالكامل قماش جريج على 4 رجول حديد أسود رفيعة مسلوبة",
  {"fabric": [GRGW, CHRF, BCL, VSLT], "metal": [MBK, BRS]}, DIN, 980, clr=CH, seats=1, seat_h=0.47)
N("DCH-UPS-MDR-049", "dining_chair", "chair_upholstered_slim", "Slim upholstered dining chair, black leather", "كرسي سفرة منجد رفيع، جلد أسود",
  "Dining chair: fully upholstered in black leather on four slim tapered polished-chrome legs", "كرسي سفرة: منجد بالكامل جلد أسود على 4 رجول كروم لامع رفيعة مسلوبة",
  {"fabric": [LBK, LTN, LGR], "metal": [CHRM, MBK]}, DIN + OFF, 1450, clr=CH, seats=1, seat_h=0.47)
N("DCH-BRD-MDR-046", "dining_chair", "chair_board_back", "Board-back dining chair, walnut on black steel", "كرسي سفرة بضهر لوح، جوز على حديد أسود",
  "Dining chair: a solid walnut seat and single curved walnut board back on a black square-tube steel frame",
  "كرسي سفرة: قعدة جوز مصمت وضهر لوح جوز واحد مقوس على فريم حديد أسود مربع",
  {"wood": [WAL, SMK, PBK, OAK], "metal": [MBK, PWH]}, DIN + OFF, 790, clr=CH, seats=1, seat_h=0.45)
N("DCH-TUB-MDR-056", "dining_chair", "chair_tub_dining", "Tub dining armchair, oat boucle on walnut", "كرسي سفرة بإيدين حوض، بوكليه شوفاني على جوز",
  "Dining armchair: a rounded upholstered tub wrapping into low arms, loose seat cushion, in oat boucle on four slim walnut legs",
  "كرسي سفرة بإيدين: حوض مدور منجد بيلف لإيدين واطيين، خدادية قعدة سايبة، بوكليه شوفاني على 4 رجول جوز رفيعة",
  {"fabric": [BCLO, BCL, BCLC, VTAU], "wood": [WAL, SMK, PBK]}, DIN + OFF, 1650, clr=C(0.6, 0.0, 0.1, 0.1), seats=1, seat_h=0.47)
N("DCH-TUB-MDR-057", "dining_chair", "chair_tub_dining", "Tub dining armchair, slate velvet on black", "كرسي سفرة بإيدين حوض، قطيفة سليت على أسود",
  "Dining armchair: a rounded tub in slate velvet with a loose seat cushion on four black-stained legs", "كرسي سفرة بإيدين: حوض مدور قطيفة سليت بخدادية قعدة سايبة على 4 رجول مصبوغة أسود",
  {"fabric": [VSLT, VBK, VCGN], "wood": [PBK, WAL]}, DIN, 1750, clr=C(0.6, 0.0, 0.1, 0.1), seats=1, seat_h=0.47)
# ---------------------------------------------------------------- lounge / daybed
N("ARM-CUB-MDR-080", "armchair", "lounge_cube", "Cube lounge chair, charcoal", "كرسي لاونج مكعب، فحمي",
  "Lounge chair: a crisp upholstered cube with equal-height back and arms and a loose seat cushion in charcoal fabric on a recessed black plinth",
  "كرسي لاونج: مكعب منجد حاد بضهر وإيدين نفس الارتفاع وخدادية قعدة سايبة قماش فحمي على قاعدة سودا داخلة",
  {"fabric": [CHRF, GRGW, BCL, LBK], "base": [PBK, MBK]}, LIV + OFF, 3200, clr=C(0.8, 0.1, 0.1, 0.1), seats=1, seat_h=0.42)
N("ARM-CUB-MDR-090", "armchair", "lounge_cube", "Wide cube lounge chair, ivory boucle", "كرسي لاونج مكعب عريض، بوكليه أوف وايت",
  "Lounge chair 90 cm wide: an upholstered cube in ivory boucle with a loose seat cushion on a recessed black plinth",
  "كرسي لاونج عرض 90 سم: مكعب منجد بوكليه أوف وايت بخدادية قعدة سايبة على قاعدة سودا داخلة",
  {"fabric": [BCL, BCLO, VIVR], "base": [PBK, PWH]}, LIV + BED, 3600, {"W": 0.90, "D": 0.86}, clr=C(0.8, 0.1, 0.1, 0.1), seats=1, seat_h=0.42)
N("ARM-LFR-MDR-078", "armchair", "lounge_low_frame", "Low frame lounge chair, walnut and black leather straps", "كرسي لاونج واطي بفريم، جوز وأحزمة جلد أسود",
  "Low lounge chair: square-section walnut frame with a reclined back, black leather strap supports and loose greige seat and back cushions",
  "كرسي لاونج واطي: فريم جوز مربع بضهر مايل وأحزمة جلد أسود تحت القعدة وخداديات قعدة وضهر سايبة جريج",
  {"wood": [WAL, SMK, OAK], "fabric": [GRGW, CHRF, BCL], "leather": [LBK, LTN]}, LIV, 3400, clr=C(0.8, 0.1, 0.1, 0.1), seats=1, seat_h=0.36)
N("ARM-LFR-MDR-079", "armchair", "lounge_low_frame", "Low frame lounge chair, black oak and tan", "كرسي لاونج واطي بفريم، بلوط أسود وجملي",
  "Low lounge chair: black-stained oak frame, tan leather straps, charcoal cushions", "كرسي لاونج واطي: فريم بلوط مصبوغ أسود، أحزمة جلد جملي، خداديات فحمي",
  {"wood": [PBK, WAL], "fabric": [CHRF, GRGW], "leather": [LTN, LBK]}, LIV + OFF, 3400, clr=C(0.8, 0.1, 0.1, 0.1), seats=1, seat_h=0.36)
N("DBD-STL-MDR-195", "daybed", "daybed_steel", "Steel daybed with bolsters, charcoal", "ديبد حديد بخداديات أسطوانة، فحمي",
  "Daybed: slim black steel frame with a tall back rail, 16 cm tailored mattress in charcoal fabric and two contrast bolsters",
  "ديبد: فريم حديد أسود رفيع بدرابزين ضهر عالي، مرتبة 16 سم مفصلة قماش فحمي وخداديتين أسطوانة بلون مختلف",
  {"metal": [MBK, BRS, PWH], "fabric": [CHRF, GRGW, BCL], "accent": [GRGW, OCHF, LTN]}, LIV + OFF + BED, 4600, clr=C(0.8), seats=2, seat_h=0.42)
N("DBD-STL-MDR-200", "daybed", "daybed_steel", "Steel daybed, brass and ivory", "ديبد حديد، نحاس وأوف وايت",
  "Daybed: brushed-brass steel frame, ivory boucle mattress, two greige bolsters", "ديبد: فريم حديد نحاسي مطفي، مرتبة بوكليه أوف وايت، خداديتين أسطوانة جريج",
  {"metal": [BRS, MBK], "fabric": [BCL, IVRF], "accent": [GRGW, CHRF]}, LIV + BED, 5200, {"W": 2.0, "D": 0.90}, clr=C(0.8), seats=2, seat_h=0.42)
# ---------------------------------------------------------------- storage
N("BKC-CUB-MDR-120", "bookcase", "bookcase_cube_grid", "Cube-grid bookcase 3 x 3, white with terracotta backs", "مكتبة شبكة مكعبات 3 × 3، أبيض بظهور طوبي",
  "Bookcase: an open grid of nine equal cubbies in white lacquer, some backed with terracotta panels, on a recessed plinth",
  "مكتبة: شبكة مفتوحة من 9 مكعبات متساوية لاكيه أبيض، بعضها بظهر طوبي، على قاعدة داخلة",
  {"wood": [PWH, PBK, WAL, OAK], "panel": [TERP, PCH, PSG, WAL]}, LIV + OFF, 2600)
N("BKC-CUB-MDR-160", "bookcase", "bookcase_cube_grid", "Cube-grid bookcase 4 x 4, walnut", "مكتبة شبكة مكعبات 4 × 4، جوز",
  "Bookcase: a 4 x 4 grid of open cubbies in walnut veneer with black-lacquered backs to some, on a recessed plinth",
  "مكتبة: شبكة 4 × 4 مكعبات مفتوحة قشرة جوز وبعضها بظهر لاكيه أسود، على قاعدة داخلة",
  {"wood": [WAL, SMK, PWH], "panel": [PBK, PCH]}, LIV + OFF, 3900, {"W": 1.60, "H": 1.60, "n": 4, "m": 4})
N("SBD-DGR-MDR-160", "sideboard", "sideboard_drawer_grid", "Drawer-grid sideboard, white on black frame", "بوفيه شبكة أدراج، أبيض على فريم أسود",
  "Sideboard: a full front of twelve equal drawers with routed finger-pull grooves in white lacquer on a slim black steel frame",
  "بوفيه: واجهة كاملة 12 درج متساوي بمجرى سحب محفور لاكيه أبيض على فريم حديد أسود رفيع",
  {"wood": [PWH, PBK, WAL, SMK], "metal": [MBK, BRS]}, DIN + LIV, 4800)
N("SBD-DGR-MDR-200", "sideboard", "sideboard_drawer_grid", "Long drawer-grid sideboard, walnut", "بوفيه شبكة أدراج طويل، جوز",
  "Sideboard 200 cm: fifteen drawers in a 5 x 3 grid in walnut veneer with finger-pull grooves on a black steel frame",
  "بوفيه 200 سم: 15 درج شبكة 5 × 3 قشرة جوز بمجرى سحب على فريم حديد أسود",
  {"wood": [WAL, SMK, PBK], "metal": [MBK, BRS]}, DIN + LIV, 6400, {"W": 2.0, "n": 5})
N("TVU-DRL-MDR-220", "tv_unit", "tv_unit_drawers_long", "Long TV unit with marble top, black", "وحدة تلفزيون طويلة بسطح رخام، أسود",
  "Low TV unit: a long black-lacquered box with two push-open drawers and a centre open bay, a thin white marble top slab, recessed plinth",
  "وحدة تلفزيون واطية: صندوق طويل لاكيه أسود بدرجين بالضغط وفتحة مفتوحة في النص، سطح رخام أبيض رفيع، قاعدة داخلة",
  {"wood": [PBK, PWH, WAL], "top": [SWHT, TRV, SBLK, WAL], "base": [PBK, MBK]}, LIV, 4200)
N("TVU-DRL-MDR-180", "tv_unit", "tv_unit_drawers_long", "TV unit with walnut top, white, 180 cm", "وحدة تلفزيون بسطح جوز، أبيض، 180 سم",
  "Low TV unit 180 cm: white lacquer box with two drawers and an open bay under a walnut top slab", "وحدة تلفزيون واطية 180 سم: صندوق لاكيه أبيض بدرجين وفتحة مفتوحة تحت سطح جوز",
  {"wood": [PWH, PBK], "top": [WAL, SMK], "base": [PBK]}, LIV + BED, 3300, {"W": 1.80})
N("CNS-WTF-MDR-120", "console", "console_waterfall", "Waterfall console, travertine-look and black", "كونسول ووترفول، شكل ترافرتين وأسود",
  "Console: one 3 cm travertine-look sintered-stone slab folding down at both ends, a black lacquered shelf between",
  "كونسول: لوح حجر ملبد شكل الترافرتين 3 سم متصل نازل من الطرفين، ورف لاكيه أسود بينهم",
  {"wood": [TRV, SWHT, SBLK, WAL], "shelf": [PBK, WAL, PWH]}, ENT + LIV, 3600, clr=C(0.6))
N("CNS-WTF-MDR-150", "console", "console_waterfall", "Long waterfall console, walnut", "كونسول ووترفول طويل، جوز",
  "Console 150 cm: one continuous 3 cm walnut slab folding down at both ends with a lower walnut shelf", "كونسول 150 سم: لوح جوز 3 سم متصل نازل من الطرفين برف جوز تحت",
  {"wood": [WAL, SMK, PBK], "shelf": [WAL, SMK, PBK]}, ENT + LIV, 3900, {"W": 1.50}, clr=C(0.6))
# ---------------------------------------------------------------- desks / entrance
N("DSK-LCR-MDR-150", "desk", "desk_l_steel", "L-shaped corner desk, white on black steel", "مكتب ركنة L، أبيض على حديد أسود",
  "Corner desk 150 x 140 cm: two thin white tops meeting at a right angle on a black square-tube steel frame with a cable tray",
  "مكتب ركنة 150 × 140 سم: سطحين أبيض رفيعين متقابلين بزاوية قايمة على فريم حديد أسود مربع بمجرى كابلات",
  {"top": [PWH, WAL, OAK, PBK], "metal": [MBK, PWH]}, OFF, 2600, clr=C(0.9))
N("DSK-LCR-MDR-170", "desk", "desk_l_steel", "Large L-shaped desk, walnut", "مكتب ركنة L كبير، جوز",
  "Corner desk 170 x 150 cm: walnut tops on a black steel frame with a cable tray", "مكتب ركنة 170 × 150 سم: أسطح جوز على فريم حديد أسود بمجرى كابلات",
  {"top": [WAL, SMK], "metal": [MBK]}, OFF, 3300, {"W": 1.70, "D": 1.50, "d": 0.70}, clr=C(0.9))
N("DSK-LDG-MDR-100", "desk", "desk_wall_ledge", "Ledge desk with hanging drawer, oak and black", "مكتب لوح بدرج معلق، بلوط وأسود",
  "Ledge desk: a thin oak top with a shallow hanging drawer and a low back upstand, wall-fixed at the back and carried on two slim black legs at the front",
  "مكتب لوح: سطح بلوط رفيع بدرج قليل العمق معلق وحرف ضهر واطي، متثبت في الحيطة من ورا وعلى رجلين سودا رفيعين قدام",
  {"wood": [OAK, WAL, PWH], "metal": [MBK, BRS]}, OFF + BED, 1450, {"D": 0.55}, clr=C(0.9))
N("DSK-LDG-MDR-120", "desk", "desk_wall_ledge", "Ledge desk 120 cm, white", "مكتب لوح 120 سم، أبيض",
  "Ledge desk 120 cm: white lacquer top with a hanging drawer, wall-fixed, on two slim white legs", "مكتب لوح 120 سم: سطح لاكيه أبيض بدرج معلق، متثبت في الحيطة، على رجلين أبيض رفيعين",
  {"wood": [PWH, PBK], "metal": [PWH, MBK]}, OFF + BED, 1600, {"W": 1.20, "D": 0.58}, clr=C(0.9))
N("BEN-SLT-MDR-100", "bench", "shoe_bench_slatted", "Slatted shoe bench, oak on black steel", "بنش جزم شرائح، بلوط على حديد أسود",
  "Entrance bench: slatted oak top over an open shoe shelf on black steel end frames", "بنش مدخل: سطح شرائح بلوط فوق رف جزم مفتوح على جناب حديد أسود",
  {"wood": [OAK, WAL, PBK], "metal": [MBK, PWH]}, ENT, 950, clr=C(0.6), seats=2, seat_h=0.48)
N("BEN-SLT-MDR-120", "bench", "shoe_bench_slatted", "Slatted shoe bench 120 cm, walnut", "بنش جزم شرائح 120 سم، جوز",
  "Entrance bench 120 cm: slatted walnut top over an open shoe shelf on black steel end frames", "بنش مدخل 120 سم: سطح شرائح جوز فوق رف جزم مفتوح على جناب حديد أسود",
  {"wood": [WAL, SMK], "metal": [MBK]}, ENT, 1150, {"W": 1.20}, clr=C(0.6), seats=2, seat_h=0.48)
N("HKR-RAL-MDR-090", "coat_hook", "coat_rail_wall", "Wall coat rail with shelf, oak and black pegs", "شماعة حيطة برف، بلوط ومشابك سودا",
  "Wall coat rail: flat oak board with five round black pegs and a slim hat shelf on top, fixed with the shelf at 180 cm",
  "شماعة حيطة: لوح بلوط مسطح بـ5 مشابك سودا مدورة ورف برانيط رفيع فوق، بتتركب والرف على 180 سم",
  {"wood": [OAK, WAL, PWH], "metal": [MBK, BRS]}, ENT + BED, 520)
N("SCR-FLT-MDR-150", "room_divider", "room_divider_panels", "Fluted-glass room divider, black frame", "بارتشن زجاج مضلع، فريم أسود",
  "Room divider: three hinged black steel frame panels filled with fluted (reeded) glass, standing in a shallow zig-zag",
  "بارتشن: 3 ألواح فريم حديد أسود بمفصلات مليانة زجاج مضلع، واقفة زجزاج خفيف",
  {"metal": [MBK, BRS], "glass": [FLT, BRZ, GOP]}, LIV + BED + OFF, 3800)
# ---------------------------------------------------------------- lighting
N("FLP-DRM-MDR-160", "floor_lamp", "floor_lamp_tall_drum", "Tall drum floor lamp, linen on marble", "لمبة أرضية بأباجورة درام طويلة، كتان على رخام",
  "Floor lamp: a tall straight white linen drum shade on a thin black stem from a heavy black marble base, E27",
  "لمبة أرضية: أباجورة درام مستقيمة طويلة كتان أبيض على ساق سودا رفيعة من قاعدة رخام أسود تقيلة، E27",
  {"base": [SBLK, SWHT, CON], "metal": [MBK, BRS, CHRM], "shade": [WHT, CHF, GRGW], "bulb": [BLB]}, LIV + BED, 1350)
N("FLP-BWL-MDR-175", "floor_lamp", "floor_lamp_bowl_uplight", "Bowl uplighter floor lamp, matt black", "لمبة أرضية بطاسة نورها لفوق، أسود مطفي",
  "Uplighter floor lamp: a shallow matt black metal bowl facing up on a slim stem with a flat disc base, dimmable LED",
  "لمبة أرضية نورها لفوق: طاسة معدن أسود مطفي قليلة العمق مقلوبة لفوق على ساق رفيعة وقاعدة ديسك، LED بيتعتم",
  {"metal": [MBK, PWH, BRS], "glass": [GOP]}, LIV + OFF, 1150)
N("FLP-BWL-MDR-180", "floor_lamp", "floor_lamp_bowl_uplight", "Bowl uplighter floor lamp, brushed brass", "لمبة أرضية بطاسة نورها لفوق، نحاس مطفي",
  "Uplighter floor lamp: a wide brushed-brass bowl facing up on a slim stem, dimmable LED", "لمبة أرضية نورها لفوق: طاسة نحاس مطفي عريضة على ساق رفيعة، LED بيتعتم",
  {"metal": [BRS, MBK], "glass": [GOP]}, LIV, 1450, {"H": 1.80, "Dm": 0.48})
N("CLG-DSC-MDR-050", "ceiling_light", "ceiling_disc_flush", "Slim disc flush ceiling light, white", "لمبة سقف ديسك رفيع، أبيض",
  "Flush ceiling light: a slim 50 cm round disc with an opal diffuser and thin white edge ring, LED", "لمبة سقف لازقة: ديسك مدور رفيع 50 سم بناشر أوبال وحلقة حرف بيضا رفيعة، LED",
  {"metal": [PWH, MBK, BRS], "glass": [GOP]}, BED + LIV + OFF, 690)
N("CLG-DSC-MDR-080", "ceiling_light", "ceiling_disc_flush", "Large slim disc ceiling light, black edge", "لمبة سقف ديسك رفيع كبير، حرف أسود",
  "Flush ceiling light: an 80 cm slim disc with an opal diffuser and black edge ring, dimmable LED", "لمبة سقف لازقة: ديسك رفيع 80 سم بناشر أوبال وحلقة حرف سودا، LED بيتعتم",
  {"metal": [MBK, PWH], "glass": [GOP]}, LIV + DIN, 1150, {"Dm": 0.80, "H": 0.09})
N("WLT-BOX-MDR-018", "wall_light", "wall_box_updown", "Up-down box wall light, black", "أبليك صندوق نور فوق وتحت، أسود",
  "Wall light: a square matt black metal box casting light up and down through frosted ends, LED; mount at about 1.8 m",
  "أبليك: صندوق معدن أسود مطفي مربع نوره طالع لفوق ونازل لتحت من أطراف مصنفرة، LED؛ يتركب على 1.8 متر تقريباً",
  {"metal": [MBK, PWH, BRS], "glass": [GOP]}, LIV + ENT + BED, 420)
N("WLT-BOX-MDR-025", "wall_light", "wall_box_updown", "Tall up-down box wall light, white", "أبليك صندوق طويل نور فوق وتحت، أبيض",
  "Wall light: a taller 25 cm square box in white casting light up and down, LED", "أبليك: صندوق مربع أطول 25 سم أبيض نوره لفوق ولتحت، LED",
  {"metal": [PWH, MBK], "glass": [GOP]}, ENT + LIV, 480, {"H": 0.25, "W": 0.09, "D": 0.09})
# ---------------------------------------------------------------- bathroom
N("LDR-STL-MDR-050", "towel_ladder", "towel_ladder", "Leaning towel ladder, matt black", "سلم فوط مسنود، أسود مطفي",
  "Towel ladder: two flat black steel side rails with five round rungs, leaning against the wall", "سلم فوط: جنبين حديد أسود مسطح بـ5 درجات مدورة، مسنود على الحيطة",
  {"metal": [MBK, BRS, PWH, CHRM]}, BTH + BED, 480)
N("STL-BTH-MDR-042", "stool", "bath_stool_slatted", "Slatted teak bath stool", "كرسي حمام شرائح تيك",
  "Bath stool: slatted teak top on four splayed square legs, for the shower or bath side", "كرسي حمام: سطح شرائح تيك على 4 رجول مربعة مفتوحة، للدش أو جنب البانيو",
  {"wood": [TEA, OAK, PBK]}, BTH, 450, seats=1, seat_h=0.45)
N("MRC-LED-MDR-070", "mirror_cabinet", "mirror_cabinet_led", "LED mirror cabinet, two doors", "كابينة مراية بإضاءة LED، ضلفتين",
  "Bathroom mirror cabinet: a flush white box with two mirrored doors and frosted LED strips along the top and bottom, IP44",
  "كابينة مراية حمام: صندوق أبيض لازق بضلفتين مراية وشرائح LED مصنفرة فوق وتحت، IP44",
  {"case": [PWH, PBK, OAK], "glass": [MIR], "light": [GOP]}, BTH, 1650)
N("MRC-LED-MDR-090", "mirror_cabinet", "mirror_cabinet_led", "Wide LED mirror cabinet, black case", "كابينة مراية LED عريضة، علبة سودا",
  "Bathroom mirror cabinet 90 cm: black case, two mirrored doors, frosted LED strips top and bottom, IP44", "كابينة مراية حمام 90 سم: علبة سودا، ضلفتين مراية، شرائح LED مصنفرة فوق وتحت، IP44",
  {"case": [PBK, PWH], "glass": [MIR], "light": [GOP]}, BTH, 2100, {"W": 0.90})

items = [i for i in items if i]
assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "35-modern-furniture", "items": items}, open(os.path.join(HERE, "batch_35_modern_furniture.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
