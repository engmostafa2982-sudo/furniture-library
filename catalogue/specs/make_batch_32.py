"""Writes batch_32_modern_core.json: 40 modern pieces for the main furniture types: 14 sofas and armchairs
composed with the parametric sofa kit (sofa_kit.sofa) from new modern recipes, and 26 pieces from new
builders in tools/procedural/modern_b32.py (beds, dining tables, sideboards, TV units, wardrobes,
floor lamps, consoles, desks, bedsides and a task chair).
Run: python3 -I catalogue/specs/make_batch_32.py. All prices are estimates (price_est)."""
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

SEC.update({"sofa": "furniture", "bed": "furniture", "floor_lamp": "lighting", "office_chair": "furniture", "nightstand": "furniture",
            "tv_unit": "furniture"})
BCLG = "MAT-BCL-GRY-001"

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, vg=None, mod="modern_b32"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, vgrain=vg, mod=mod, fam="MOD", seats=seats, seat_h=seat_h)

UPH = lambda first: [first] + [m for m in (CHF, FOG, STN, BCL, VGR, LBK, OAT) if m != first][:4]
def SOFA(code, typ, en, ar, spec_en, spec_ar, params, slots, rooms, price, seats, seat_h):
    N(code, typ, "sofa", en, ar, spec_en, spec_ar, slots, rooms, price, params=params, clr=C(0.9 if typ == "sofa" else 0.6), seats=seats, seat_h=seat_h, mod="sofa_kit")

# ---------------------------------------------------------------- sofas (sofa kit recipes)
SOFA("SOF-CHN-MDR-240", "sofa", "Channel-back sofa on a plinth, grey", "كنبة ضهر قنوات على قاعدة، رمادي",
     "Three-seat sofa: tight back sewn in vertical channels, slim track arms, bench seat, on a recessed black plinth, grey woven fabric",
     "كنبة 3 مقاعد: ضهر ثابت مخيط قنوات طولية، مساند رفيعة، قعدة واحدة، على قاعدة سودا داخلة، قماش رمادي",
     {"W": 2.40, "D": 0.95, "H": 0.78, "seat_h": 0.43, "arm": "track", "arm_w": 0.12, "arm_h": 0.58, "back": "channel", "seat": "bench", "base": "plinth", "plinth_h": 0.08, "plinth_inset": 0.06, "soft": 0.02},
     {"upholstery": UPH(CHF), "wood": [PBK, SMK, WAL]}, LIV, 7600, 3, 0.43)
SOFA("SOF-SLP-MDR-220", "sofa", "Sloped-arm sofa on steel sled legs", "كنبة بمساند مايلة على رجول زحافة حديد",
     "Three-seat sofa: sloped arms, tight back, two seat cushions, on black steel sled legs, light grey fabric",
     "كنبة 3 مقاعد: مساند مايلة، ضهر ثابت، خداديتين قعدة، على رجول زحافة حديد أسود، قماش رمادي فاتح",
     {"W": 2.20, "D": 0.92, "H": 0.80, "seat_h": 0.44, "arm": "slope", "arm_w": 0.16, "arm_h": 0.62, "back": "tight", "base": "legs", "leg": "sled", "leg_h": 0.14, "soft": 0.025},
     {"upholstery": UPH(FOG), "metal": [MBK, CHRM, SST]}, LIV, 6900, 3, 0.44)
SOFA("SOF-LOW-MDR-260", "sofa", "Low block-arm sofa, bench seat, boucle", "كنبة واطية بمساند بلوك، قعدة واحدة، بوكليه",
     "Low four-seat sofa: wide block arms level with a low tight back, one long bench seat, on a recessed plinth, ivory-grey boucle",
     "كنبة واطية 4 مقاعد: مساند بلوك عريضة على مستوى ضهر ثابت واطي، قعدة واحدة طويلة، على قاعدة داخلة، بوكليه رمادي عاجي",
     {"W": 2.60, "D": 1.00, "H": 0.68, "seat_h": 0.40, "arm": "block", "arm_w": 0.26, "arm_h": 0.56, "back": "low", "seat": "bench", "base": "plinth", "plinth_h": 0.06, "plinth_inset": 0.05, "soft": 0.03},
     {"upholstery": UPH(BCL), "wood": [PBK, SMK]}, LIV, 8400, 4, 0.40)
SOFA("SOF-ARL-MDR-200", "sofa", "Armless sofa on square legs, charcoal", "كنبة من غير مساند على رجول مربعة، فحمي",
     "Armless two-seat sofa: loose back cushions on a tight frame, two seat cushions, on square black-stained legs, charcoal wool",
     "كنبة مقعدين من غير مساند: خداديات ضهر سايبة على فريم ثابت، خداديتين قعدة، على رجول مربعة مصبوغة أسود، صوف فحمي",
     {"W": 2.00, "D": 0.90, "H": 0.78, "seat_h": 0.44, "arm": "none", "back": "loose", "base": "legs", "leg": "square", "leg_h": 0.14, "soft": 0.025},
     {"upholstery": UPH(CHF), "wood": [PBK, WAL, SMK]}, LIV + OFF + BED, 5400, 2, 0.44)
SOFA("SOF-RND-MDR-230", "sofa", "Round-arm sofa on block feet, stone", "كنبة بمساند مدورة على رجول بلوك، لون حجري",
     "Three-seat sofa: fully rounded arms, tight back, two seat cushions, on low black block feet, stone-coloured fabric",
     "كنبة 3 مقاعد: مساند مدورة بالكامل، ضهر ثابت، خداديتين قعدة، على رجول بلوك سودا واطية، قماش لون حجري",
     {"W": 2.30, "D": 0.95, "H": 0.76, "seat_h": 0.43, "arm": "round", "arm_w": 0.22, "arm_h": 0.60, "back": "tight", "base": "legs", "leg": "block", "leg_h": 0.08, "soft": 0.03},
     {"upholstery": UPH(STN), "wood": [PBK, WAL]}, LIV, 7200, 3, 0.43)
SOFA("SOF-PAD-MDR-240", "sofa", "Pad-arm sofa on X-frame legs, grey velvet", "كنبة بمساند مخدة على رجول X، قطيفة رمادي",
     "Three-seat sofa: thin padded arms, loose back cushions, three seat cushions, on black-stained wood X-frame legs, grey velvet",
     "كنبة 3 مقاعد: مساند مبطنة رفيعة، خداديات ضهر سايبة، 3 خداديات قعدة، على رجول X خشب مصبوغ أسود، قطيفة رمادي",
     {"W": 2.40, "D": 0.92, "H": 0.80, "seat_h": 0.44, "arm": "pad", "arm_w": 0.10, "arm_h": 0.60, "back": "loose", "base": "legs", "leg": "xframe", "leg_h": 0.16, "soft": 0.025},
     {"upholstery": UPH(VGR), "wood": [PBK, WAL, SMK]}, LIV, 7900, 3, 0.44)
SOFA("SOF-TRK-MDR-300", "sofa", "Large track-arm sofa, contrast welts, metal legs", "كنبة كبيرة بمساند رفيعة وكرانيش بلون مختلف، رجول معدن",
     "Large four-seat sofa, 3 m: slim track arms, loose back and seat cushions with black contrast welts, on black metal legs, light grey fabric",
     "كنبة كبيرة 4 مقاعد 3 متر: مساند رفيعة، خداديات ضهر وقعدة سايبة بكرانيش سودا، على رجول معدن أسود، قماش رمادي فاتح",
     {"W": 3.00, "D": 0.98, "H": 0.80, "seat_h": 0.44, "arm": "track", "arm_w": 0.14, "arm_h": 0.60, "back": "loose", "base": "legs", "leg": "metal", "leg_h": 0.14, "soft": 0.02, "welt_accent": True},
     {"upholstery": UPH(FOG), "accent": [VBK, CHF], "metal": [MBK, CHRM]}, LIV + MAJ, 9600, 4, 0.44)
SOFA("SOF-SHL-MDR-220", "sofa", "Shelter-arm sofa on a plinth, black leather", "كنبة بمساند عالية على قاعدة، جلد أسود",
     "Three-seat sofa: shelter arms at full back height, tight back, bench seat, on a recessed plinth, black leather",
     "كنبة 3 مقاعد: مساند عالية بارتفاع الضهر، ضهر ثابت، قعدة واحدة، على قاعدة داخلة، جلد أسود",
     {"W": 2.20, "D": 0.92, "H": 0.76, "seat_h": 0.43, "arm": "shelter", "arm_w": 0.14, "arm_h": 0.76, "back": "tight", "seat": "bench", "base": "plinth", "plinth_h": 0.07, "plinth_inset": 0.05, "soft": 0.015},
     {"upholstery": [LBK, LGR, LTN, LCAR], "wood": [PBK, SMK]}, LIV + OFF, 11500, 3, 0.43)
# ---------------------------------------------------------------- armchairs (sofa kit recipes)
for code, en, ar, p, sl, price in (
    ("ARM-TRK-MDR-082", "Track-arm armchair on metal legs, grey", "فوتيه بمساند رفيعة على رجول معدن، رمادي",
     {"arm": "track", "arm_w": 0.12, "arm_h": 0.60, "back": "loose", "base": "legs", "leg": "metal", "leg_h": 0.14, "soft": 0.02}, {"upholstery": UPH(FOG), "metal": [MBK, CHRM]}, 3200),
    ("ARM-SLP-MDR-085", "Sloped-arm armchair on sled legs, charcoal", "فوتيه بمساند مايلة على رجول زحافة، فحمي",
     {"arm": "slope", "arm_w": 0.15, "arm_h": 0.62, "back": "tight", "base": "legs", "leg": "sled", "leg_h": 0.14, "soft": 0.025}, {"upholstery": UPH(CHF), "metal": [MBK, CHRM]}, 3400),
    ("ARM-BLK-MDR-090", "Block-arm armchair on a plinth, boucle", "فوتيه بمساند بلوك على قاعدة، بوكليه",
     {"arm": "block", "arm_w": 0.20, "arm_h": 0.56, "back": "low", "seat": "bench", "base": "plinth", "plinth_h": 0.06, "plinth_inset": 0.05, "soft": 0.03, "H": 0.70, "seat_h": 0.41}, {"upholstery": UPH(BCL), "wood": [PBK, SMK]}, 3900),
    ("ARM-RND-MDR-088", "Round-arm armchair on block feet, stone", "فوتيه بمساند مدورة على رجول بلوك، حجري",
     {"arm": "round", "arm_w": 0.18, "arm_h": 0.60, "back": "tight", "base": "legs", "leg": "block", "leg_h": 0.08, "soft": 0.03}, {"upholstery": UPH(STN), "wood": [PBK, WAL]}, 3600),
    ("ARM-PAD-MDR-080", "Pad-arm armchair on X-frame legs, velvet", "فوتيه بمساند مخدة على رجول X، قطيفة",
     {"arm": "pad", "arm_w": 0.09, "arm_h": 0.60, "back": "loose", "base": "legs", "leg": "xframe", "leg_h": 0.16, "soft": 0.025}, {"upholstery": UPH(VGR), "wood": [PBK, WAL, SMK]}, 3500),
    ("ARM-SHL-MDR-084", "Shelter-arm armchair, black leather", "فوتيه بمساند عالية، جلد أسود",
     {"arm": "shelter", "arm_w": 0.13, "arm_h": 0.76, "back": "tight", "seat": "bench", "base": "plinth", "plinth_h": 0.07, "plinth_inset": 0.05, "soft": 0.015, "H": 0.76}, {"upholstery": [LBK, LGR, LTN], "wood": [PBK, SMK]}, 4900)):
    W = int(code[-3:]) / 100
    pp = {"W": W, "D": 0.88, "H": 0.80, "seat_h": 0.44, "back_n": 1, "seat_n": 1}; pp.update(p)
    SOFA(code, "armchair", en, ar, en.split(",")[0] + ": a one-seat member of the same family as the matching sofa recipe in this batch",
         ar.split("،")[0] + ": كرسي واحد من نفس عيلة الكنبة المقابلة في الدفعة دي", pp, sl, LIV + BED + OFF, price, 1, pp["seat_h"])
# ---------------------------------------------------------------- beds
BEDS = {"bedding": [WHT, STN, OAT], "cushion": [CHF, FOG, STN, VBK]}
N("BED-PNL-MDR-180", "bed", "bed_panel_low", "Low platform bed, walnut frame, upholstered panel", "سرير منصة واطي، فريم جوز ولوح منجد",
  "King bed (180 x 200 mattress): solid walnut frame with a wide flat ledge all round, a low upholstered headboard panel in a walnut surround, on a recessed plinth; shown made up",
  "سرير كينج (مرتبة 180 × 200): فريم جوز مصمت بحرف مسطح عريض حوالين السرير، ضهر واطي منجد جوه برواز جوز، على قاعدة داخلة؛ معروض بالمفارش",
  {"wood": [WAL, SMK, PBK], "fabric": [CHF, FOG, STN, BCL], "legs": [PBK], **BEDS}, BED, 8900, clr=C(0.7, 0, 0.6, 0.6))
N("BED-HLO-MDR-180", "bed", "bed_halo", "Rounded-top upholstered bed with metal outline", "سرير منجد بضهر مدور ببرواز معدن",
  "King bed (180 x 200 mattress): a tall rounded-corner upholstered headboard traced by a thin brushed-metal line, a tailored box base on slim recessed feet; shown made up",
  "سرير كينج (مرتبة 180 × 200): ضهر منجد عالي بأركان مدورة حواليه خط معدن مطفي رفيع، وقاعدة صندوق منجدة على رجول رفيعة داخلة؛ معروض بالمفارش",
  {"fabric": [FOG, BCL, VGR, CHF], "metal": [BRS, MBK, CHRM], **BEDS}, BED, 9800, clr=C(0.7, 0, 0.6, 0.6))
N("BED-STL-MDR-160", "bed", "bed_steel_frame", "Black steel frame bed with cushion headboard", "سرير فريم حديد أسود بضهر خدادية",
  "Queen bed (160 x 200 mattress): slim black steel square-tube frame on four legs, a single wide upholstered cushion held in the steel headboard frame, slatted deck; shown made up",
  "سرير كوين (مرتبة 160 × 200): فريم مواسير حديد أسود مربعة رفيعة على 4 رجول، خدادية منجدة عريضة جوه فريم الضهر الحديد، وقاعدة شرايح؛ معروض بالمفارش",
  {"metal": [MBK, BRS], "fabric": [CHF, FOG, LBK, BCL], "wood": [SMK, WAL], **BEDS}, BED, 6400, params={"mw": 1.60}, clr=C(0.7, 0, 0.6, 0.6))
# ---------------------------------------------------------------- dining
N("DTB-CRS-MDR-110", "dining_table", "table_cross_base", "Round dining table on a cross slab base", "ترابيزة سفرة مدورة على قاعدة ألواح متقاطعة",
  "Round four-seat dining table: white marble-look sintered-stone top on a cross base of two interlocking black-lacquered slabs",
  "ترابيزة سفرة مدورة 4 أفراد: سطح حجر ملبد شكل الرخام الأبيض على قاعدة من لوحين متقاطعين لاكيه أسود",
  {"top": [SWHT, SBLK, WAL], "base": [PBK, PWH, WAL]}, DIN, 5400, clr=C(0.9, 0.9, 0.9, 0.9))
N("DTB-STL-MDR-200", "dining_table", "table_frame_steel", "Dining table on a slim black steel frame", "ترابيزة سفرة على فريم حديد أسود رفيع",
  "Six-seat dining table: 3 cm smoked-oak top on a slim black steel frame of square corner legs and a recessed apron",
  "ترابيزة سفرة 6 أفراد: سطح بلوط مدخن 3 سم على فريم حديد أسود رفيع برجول مربعة في الأركان ومريلة داخلة",
  {"top": [SMK, WAL, SWHT, SBLK], "metal": [MBK, SST]}, DIN, 5200, clr=C(0.9, 0.9, 0.6, 0.6))
N("DTB-OVP-MDR-220", "dining_table", "table_oval_pedestal", "Racetrack dining table on two pedestals", "ترابيزة سفرة بيضاوية على قاعدتين",
  "Eight-seat dining table: racetrack top in walnut over two elliptical tapered pedestals in black lacquer",
  "ترابيزة سفرة 8 أفراد: سطح بيضاوي جوز على قاعدتين بيضاويتين مسلوبتين لاكيه أسود",
  {"top": [WAL, SWHT, SBLK, SMK], "base": [PBK, PWH, WAL]}, DIN, 9400, clr=C(0.9, 0.9, 0.6, 0.6))
N("DTB-TRV-MDR-220", "dining_table", "table_trestle_v", "Dining table on V steel trestles", "ترابيزة سفرة على حوامل V حديد",
  "Eight-seat dining table: 5 cm solid oak top, black-stained, on two V-shaped black steel trestles tied by a slim rail",
  "ترابيزة سفرة 8 أفراد: سطح بلوط مصمت 5 سم مصبوغ أسود، على حاملين حديد أسود على شكل V مربوطين بعارضة رفيعة",
  {"top": [PBK, WAL, SMK, CON], "metal": [MBK, SST]}, DIN, 8200, clr=C(0.9, 0.9, 0.6, 0.6))
# ---------------------------------------------------------------- storage
N("SBD-FLS-MDR-220", "sideboard", "sideboard_flush_long", "Long low sideboard, routed doors, steel base", "بوفيه طويل واطي، أبواب بمسكات محفورة، قاعدة حديد",
  "Long low sideboard: four flush doors with routed top-edge grooves in greige lacquer, adjustable shelves, on a slim black steel base frame",
  "بوفيه طويل واطي: 4 أبواب بمسكات محفورة على الحرف اللي فوق لاكيه جريج، أرفف بتتظبط، على شاسيه حديد أسود رفيع",
  {"body": [GRG, PWH, PCH, WAL], "door": [GRG, PWH, PCH, WAL], "legs": [MBK, BRS]}, DIN + LIV, 6200, clr=C(0.6))
N("SBD-TMB-MDR-180", "sideboard", "sideboard_tambour", "Tambour sideboard, black reeds", "بوفيه تامبور، أضلاع سودا",
  "Sideboard: two sliding tambour fronts of half-round reeds in black-stained oak that meet at the centre, walnut top, recessed plinth",
  "بوفيه: واجهتين تامبور بتتزحلق من أضلاع نص دايرة بلوط مصبوغ أسود بيتقابلوا في النص، سطح جوز، قاعدة داخلة",
  {"body": [WAL, PBK, PWH], "door": [PBK, WAL, PWH], "legs": [PBK]}, DIN + LIV, 7400, clr=C(0.6))
N("SBD-BAY-MDR-180", "sideboard", "sideboard_open_box", "Sideboard with a lined open bay, white and terracotta", "بوفيه بخانة مفتوحة مبطنة، أبيض وطوبي",
  "Sideboard: white lacquered box with one off-centre open bay lined in a contrast colour and three flush routed doors, on slim tapered walnut legs",
  "بوفيه: صندوق لاكيه أبيض بخانة مفتوحة مش في النص مبطنة بلون مختلف و3 أبواب بمسكات محفورة، على رجول جوز رفيعة مسلوبة",
  {"body": [PWH, PBK, GRG], "door": [PWH, PBK, GRG], "accent": ["MAT-PNT-TER-001", PCH, WAL], "legs": [WAL, PBK]}, DIN + LIV, 5600, clr=C(0.6))
N("TVU-FLT-MDR-240", "tv_unit", "tv_low_float", "Wall-hung TV unit with flaps, white", "وحدة تلفزيون معلقة بأبواب قلابة، أبيض",
  "Wall-hung TV unit: a long low white-lacquered box with two drop-down flaps with recessed pulls and an open centre slot; fixed to the wall about 20 cm off the floor",
  "وحدة تلفزيون معلقة: صندوق طويل واطي لاكيه أبيض ببابين قلابين بمسكات محفورة وخانة مفتوحة في النص؛ بيتثبت في الحيطة على ارتفاع حوالي 20 سم من الأرض",
  {"body": [PWH, PBK, GRG, WAL], "door": [PWH, PBK, GRG, WAL]}, LIV + BED, 4200, clr=C(0.5))
N("TVU-STN-MDR-220", "tv_unit", "tv_plinth_stone", "TV unit with a stone top, charcoal drawers", "وحدة تلفزيون بسطح حجر، أدراج فحمي",
  "TV unit: charcoal-lacquered case of three routed drawers and an open bay on a recessed plinth, under a full-length 4 cm marble-look sintered-stone top",
  "وحدة تلفزيون: جسم لاكيه فحمي بـ3 أدراج بمسكات محفورة وخانة مفتوحة على قاعدة داخلة، تحت سطح حجر ملبد شكل الرخام 4 سم بطول الوحدة",
  {"body": [PCH, PWH, PBK], "drawer": [PCH, PWH, WAL], "top": [SWHT, SBLK, CON]}, LIV, 6100, clr=C(0.5))
N("TVU-FRM-MDR-200", "tv_unit", "tv_wall_frame", "Steel frame TV unit with a walnut box", "وحدة تلفزيون فريم حديد بصندوق جوز",
  "TV unit: open black steel frame with a walnut top and a long walnut box of two routed flap doors on the bottom rail",
  "وحدة تلفزيون: فريم حديد أسود مفتوح بسطح جوز وصندوق جوز طويل ببابين قلابين بمسكات محفورة على العارضة اللي تحت",
  {"metal": [MBK, BRS], "wood": [WAL, SMK, PWH], "door": [WAL, SMK, PWH]}, LIV + OFF, 3900, clr=C(0.5))
N("WRD-FRM-MDR-160", "wardrobe", "wardrobe_frame_door", "Two-door wardrobe with thin frame doors, greige", "دولاب ضلفتين بأبواب برواز رفيع، جريج",
  "Wardrobe: two tall doors each a slim frame round a recessed panel, greige lacquer, full-height black bar pulls, hanging rail and shelf, on a recessed plinth",
  "دولاب: ضلفتين عاليين كل ضلفة برواز رفيع حوالين لوح داخل، لاكيه جريج، مسكات بار سودا طويلة، شماعة ورف، على قاعدة داخلة",
  {"body": [GRG, PWH, PCH], "door": [GRG, PWH, PCH, WAL], "handle": [MBK, BRS, CHRM]}, BED, 6800, clr=C(0.9), vg=["door"])
N("WRD-OPN-MDR-200", "wardrobe", "wardrobe_open_combo", "Wardrobe with open hanging section, white and walnut", "دولاب بقسم شماعة مفتوح، أبيض وجوز",
  "Wardrobe system: a closed two-door section beside an open section with hanging rail, shelf and three drawers, white lacquer with walnut drawers, black pulls",
  "دولاب: قسم مقفول بضلفتين جنب قسم مفتوح فيه شماعة ورف و3 أدراج، لاكيه أبيض بأدراج جوز، مسكات سودا",
  {"body": [PWH, GRG, PCH], "door": [PWH, GRG, PCH], "drawer": [WAL, SMK, PWH], "metal": [MBK, BRS]}, BED, 7900, clr=C(0.9))
N("CNS-CNT-MDR-130", "console", "console_cantilever", "Cantilever console, black and walnut", "كونسول كابولي، أسود وجوز",
  "Console: a thin black-lacquered top and floor plate joined by one off-centre upright, with a walnut drawer hung under the top",
  "كونسول: سطح رفيع وقاعدة أرضية لاكيه أسود متوصلين بقايم واحد مش في النص، ودرج جوز متعلق تحت السطح",
  {"body": [PBK, PWH, WAL], "drawer": [WAL, PBK, PWH]}, ENT + LIV, 2900, clr=C(0.5))
N("CNS-FRS-MDR-140", "console", "console_frame_shelf", "Steel frame console, glass top, walnut shelf", "كونسول فريم حديد، سطح زجاج ورف جوز",
  "Console: slim black steel frame with a smoked glass top laid in flush and a thick walnut shelf near the floor",
  "كونسول: فريم حديد أسود رفيع بسطح زجاج مدخن لازق ورف جوز تخين قريب من الأرض",
  {"metal": [MBK, BRS, SST], "glass": [BRZ, CLR], "wood": [WAL, SMK, PBK]}, ENT + LIV, 2600, clr=C(0.5))
N("DSK-FLT-MDR-140", "desk", "desk_floating_drawer", "Slab-end desk with a hung drawer, white", "مكتب بجوانب لوح ودرج متعلق، أبيض",
  "Desk: a thin white-lacquered top on two slab ends, a walnut drawer hung under one side and a recessed modesty panel",
  "مكتب: سطح رفيع لاكيه أبيض على جنبين لوح، ودرج جوز متعلق تحت جنب واحد، ولوح خلفي داخل",
  {"top": [PWH, WAL, PBK], "body": [PWH, PBK, WAL], "drawer": [WAL, PWH, PBK]}, OFF + BED, 2900, clr=C(0.8))
N("DSK-HRL-MDR-120", "desk", "desk_hairline", "Fine steel rod desk, walnut top", "مكتب أسياخ حديد رفيعة، سطح جوز",
  "Desk: a thin walnut top on a frame of fine black steel rods with a low H-stretcher, a low walnut upstand along the back",
  "مكتب: سطح جوز رفيع على فريم أسياخ حديد أسود رفيعة بعارضة H واطية، وحرف جوز واطي من ورا",
  {"top": [WAL, SMK, PWH], "metal": [MBK, BRS, CHRM], "wood": [WAL, SMK, PWH]}, OFF + BED, 2200, clr=C(0.8))
N("NST-CUB-MDR-045", "nightstand", "nightstand_cube_drawer", "Cube bedside with drawer and niche, black", "كومودينو مكعب بدرج وخانة، أسود",
  "Bedside: a black-lacquered cube with one deep drawer (recessed pull) above an open niche, on a slim recessed plinth",
  "كومودينو: مكعب لاكيه أسود بدرج عميق واحد (مسكة محفورة) فوق خانة مفتوحة، على قاعدة رفيعة داخلة",
  {"body": [PBK, PWH, GRG, WAL], "drawer": [PBK, PWH, GRG, WAL]}, BED, 1350)
N("NST-PED-MDR-044", "nightstand", "nightstand_pedestal", "Round pedestal bedside, walnut and black", "كومودينو مدور على عمود، جوز وأسود",
  "Bedside: a round walnut top and push-open drawer drum on a slim black steel column and round foot",
  "كومودينو: سطح جوز مدور ودرج أسطواني بيتفتح بالضغط على عمود حديد أسود رفيع وقاعدة مدورة",
  {"body": [WAL, PWH, PBK], "drawer": [WAL, PWH, PBK], "metal": [MBK, BRS, CHRM]}, BED, 1450)
# ---------------------------------------------------------------- lighting and office chair
N("FLP-ARC-MDR-190", "floor_lamp", "floor_lamp_arc_thin", "Thin arc floor lamp on a marble block", "أباجورة أرضية قوس رفيع على بلوك رخام",
  "Arc floor lamp: a thin black steel rod rising from a square white marble block and arcing over 1.5 m to a small matt black dome shade, E27",
  "أباجورة أرضية قوس: سيخ حديد أسود رفيع طالع من بلوك رخام أبيض مربع وبيعمل قوس 1.5 متر لحد أباجورة قبة صغيرة أسود مطفي، E27",
  {"metal": [MBK, CHRM, BRS], "stone": [SWHT, SBLK, CON], "shade": [MBK, PWH, BRS], "bulb": [BLB]}, LIV, 2400)
N("FLP-COL-MDR-160", "floor_lamp", "floor_lamp_column_led", "LED column floor lamp, black", "أباجورة أرضية عمود LED، أسود",
  "Floor lamp: a slim 12 cm column of opal LED diffuser in a matt black sleeve open at the front, on a thin round base plate, dimmable",
  "أباجورة أرضية: عمود رفيع 12 سم ناشر LED أوبال جوه غلاف أسود مطفي مفتوح من قدام، على قاعدة مدورة رفيعة، بتتعتم",
  {"metal": [MBK, PWH, BRS], "glass": [GOP]}, LIV + BED + OFF, 1450)
N("FLP-GLB-MDR-155", "floor_lamp", "floor_lamp_globe_stand", "Opal globe floor lamp on a marble base", "أباجورة أرضية كورة أوبال على قاعدة رخام",
  "Floor lamp: a 38 cm opal glass globe at the top of a slim black rod on a round black marble base, E27",
  "أباجورة أرضية: كورة زجاج أوبال 38 سم فوق سيخ أسود رفيع على قاعدة رخام أسود مدورة، E27",
  {"metal": [MBK, BRS, CHRM], "glass": [GOP], "stone": [SBLK, SWHT, TRV]}, LIV + BED, 1650)
N("FLP-RDG-MDR-140", "floor_lamp", "floor_lamp_reading_pivot", "Pivot-arm reading floor lamp, black", "أباجورة قراية أرضية بدراع متحرك، أسود",
  "Reading floor lamp: matt black steel stem on a round base, a pivoting arm and a small cylindrical shade angled down, LED",
  "أباجورة قراية أرضية: ساق حديد أسود مطفي على قاعدة مدورة، دراع بيلف، وأباجورة أسطوانة صغيرة مايلة لتحت، LED",
  {"metal": [MBK, CHRM, BRS], "base": [MBK, SBLK], "shade": [MBK, PWH, BRS]}, LIV + OFF + BED, 890)
N("OCH-TSK-MDR-062", "office_chair", "office_chair_task", "Task chair, black and grey", "كرسي مكتب، أسود ورمادي",
  "Task chair: grey upholstered seat and back panel on a black steel spine, loop arms, gas-lift column and five-star base on castors",
  "كرسي مكتب: قعدة وضهر منجدين رمادي على عمود فقري حديد أسود، مساند حلقة، عمود رفع غاز وقاعدة 5 رجول بعجل",
  {"fabric": [CHF, FOG, LBK], "metal": [MBK, CHRM], "base": [MBK, CHRM]}, OFF, 2600, seats=1, seat_h=0.47)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "32-modern-core", "items": items}, open(os.path.join(HERE, "batch_32_modern_core.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
