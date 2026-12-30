"""Writes batch_37_modern_finish.json: 40 modern pieces. 12 are new sofa and armchair recipes on the
library sofa kit (sofa_kit.sofa); 15 are new builders in tools/procedural/modern_b37.py (dining and
coffee tables, a glass side table, filing cabinet, slim shoe cabinet, hall stand, towel radiator,
bathroom wall cabinet, cube shelves, lighting, planter); 13 are second sizes or finishes of those.
Run: python3 -I catalogue/specs/make_batch_37.py. All prices are estimates (price_est)."""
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

SEC.update({"sofa": "furniture", "armchair": "furniture", "dining_table": "furniture", "coffee_table": "furniture", "side_table": "furniture",
            "storage_cabinet": "furniture", "shoe_cabinet": "furniture", "hall_stand": "furniture", "towel_radiator": "sanitary",
            "bathroom_cabinet": "sanitary", "wall_shelf": "furniture", "ceiling_light": "lighting", "pendant": "lighting",
            "wall_light": "lighting", "table_lamp": "lighting", "planter": "decor"})
BCLG = "MAT-BCL-GRY-001"
CHRF, GRGW, CMLF, OLVF = "MAT-FAB-CHR-066", "MAT-FAB-GRG-066", "MAT-FAB-CML-066", "MAT-FAB-OLV-084"

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="modern_b37"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="MOD", seats=seats, seat_h=seat_h)

UPH = lambda first: [first] + [m for m in (CHF, FOG, STN, BCL, VGR, LBK, OAT) if m != first][:4]

def SOFA(code, typ, en, ar, spec_en, spec_ar, params, slots, rooms, price, seats, seat_h):
    N(code, typ, "sofa", en, ar, spec_en, spec_ar, slots, rooms, price, params=params, clr=C(0.9 if typ == "sofa" else 0.6), seats=seats, seat_h=seat_h, mod="sofa_kit")

# ---------------------------------------------------------------- sofas
SOFA("SOF-TPR-MDR-220", "sofa", "Track-arm sofa on tapered walnut legs, oat", "كنبة بمساند رفيعة على رجول جوز مسلوبة، شوفاني",
     "Three-seat sofa: slim track arms, loose back cushions, two seat cushions, on tapered walnut legs, oat woven fabric",
     "كنبة 3 مقاعد: مساند رفيعة، خداديات ضهر سايبة، خداديتين قعدة، على رجول جوز مسلوبة، قماش شوفاني",
     {"W": 2.20, "D": 0.92, "H": 0.80, "seat_h": 0.44, "arm": "track", "arm_w": 0.13, "arm_h": 0.60, "back": "loose", "seat_n": 2, "base": "legs", "leg": "taper", "leg_h": 0.16, "soft": 0.025},
     {"upholstery": UPH(OAT), "wood": [WAL, SMK, PBK]}, LIV, 6800, 3, 0.44)
SOFA("SOF-LVS-MDR-160", "sofa", "Two-seat block-arm sofa on a plinth, charcoal", "كنبة مقعدين بمساند بلوك على قاعدة، فحمي",
     "Two-seat sofa (loveseat): block arms, tight back, bench seat, on a recessed black plinth, charcoal wool-look fabric",
     "كنبة مقعدين: مساند بلوك، ضهر ثابت، قعدة واحدة، على قاعدة سودا داخلة، قماش شكل الصوف فحمي",
     {"W": 1.60, "D": 0.90, "H": 0.74, "seat_h": 0.43, "arm": "block", "arm_w": 0.18, "arm_h": 0.58, "back": "tight", "seat": "bench", "base": "plinth", "plinth_h": 0.07, "plinth_inset": 0.05, "soft": 0.025},
     {"upholstery": UPH(CHF), "wood": [PBK, SMK]}, LIV + OFF + BED, 5200, 2, 0.43)
SOFA("SOF-CHN-MDR-200", "sofa", "Channel-back two-seat sofa on metal legs, boucle", "كنبة مقعدين ضهر قنوات على رجول معدن، بوكليه",
     "Two-seat sofa: tight channel-stitched back, slim track arms, bench seat, on black metal legs, ivory boucle",
     "كنبة مقعدين: ضهر ثابت مخيط قنوات، مساند رفيعة، قعدة واحدة، على رجول معدن سودا، بوكليه أوف وايت",
     {"W": 2.00, "D": 0.90, "H": 0.78, "seat_h": 0.43, "arm": "track", "arm_w": 0.12, "arm_h": 0.58, "back": "channel", "seat": "bench", "base": "legs", "leg": "metal", "leg_h": 0.14, "soft": 0.02},
     {"upholstery": UPH(BCL), "metal": [MBK, BRS, CHRM]}, LIV + BED, 6400, 2, 0.43)
SOFA("SOF-RND-MDR-260", "sofa", "Large round-arm sofa, velvet, on a plinth", "كنبة كبيرة بمساند مدورة، قطيفة، على قاعدة",
     "Four-seat sofa 2.6 m: fully rounded arms, loose back cushions, bench seat, on a recessed plinth, slate velvet",
     "كنبة 4 مقاعد 2.6 متر: مساند مدورة بالكامل، خداديات ضهر سايبة، قعدة واحدة، على قاعدة داخلة، قطيفة سليت",
     {"W": 2.60, "D": 1.00, "H": 0.76, "seat_h": 0.42, "arm": "round", "arm_w": 0.24, "arm_h": 0.60, "back": "loose", "seat": "bench", "base": "plinth", "plinth_h": 0.06, "plinth_inset": 0.05, "soft": 0.03},
     {"upholstery": [VSLT, VGR, VTAU, VCGN], "wood": [PBK, SMK]}, LIV, 9400, 4, 0.42)
SOFA("SOF-SLP-MDR-180", "sofa", "Sloped-arm two-seat sofa on square legs, camel", "كنبة مقعدين بمساند مايلة على رجول مربعة، جملي",
     "Two-seat sofa: sloped arms, tight back, two seat cushions, on square black legs, camel woven fabric",
     "كنبة مقعدين: مساند مايلة، ضهر ثابت، خداديتين قعدة، على رجول مربعة سودا، قماش جملي",
     {"W": 1.80, "D": 0.90, "H": 0.80, "seat_h": 0.44, "arm": "slope", "arm_w": 0.15, "arm_h": 0.62, "back": "tight", "base": "legs", "leg": "square", "leg_h": 0.14, "soft": 0.025},
     {"upholstery": [CMLF, CHF, FOG, OAT], "wood": [PBK, WAL]}, LIV + OFF, 5600, 2, 0.44)
SOFA("SOF-ARL-MDR-260", "sofa", "Armless low lounge sofa, greige", "كنبة لاونج واطية من غير مساند، جريج",
     "Armless four-seat sofa: low loose back cushions, long bench seat, on low black block feet, greige fabric; pairs as a modular run",
     "كنبة 4 مقاعد من غير مساند: خداديات ضهر سايبة واطية، قعدة طويلة واحدة، على رجول بلوك سودا واطية، قماش جريج؛ ينفع تتركب جنب بعض",
     {"W": 2.60, "D": 1.00, "H": 0.70, "seat_h": 0.41, "arm": "none", "back": "loose", "seat": "bench", "base": "legs", "leg": "block", "leg_h": 0.06, "soft": 0.03},
     {"upholstery": [GRGW, CHF, BCL, OAT], "wood": [PBK, SMK]}, LIV, 7200, 4, 0.41)
SOFA("SOF-SHL-MDR-200", "sofa", "Shelter-arm two-seat sofa, cognac leather", "كنبة مقعدين بمساند عالية، جلد كونياك",
     "Two-seat sofa: shelter arms at back height, tight back, bench seat, on black metal legs, cognac leather",
     "كنبة مقعدين: مساند عالية بارتفاع الضهر، ضهر ثابت، قعدة واحدة، على رجول معدن سودا، جلد كونياك",
     {"W": 2.00, "D": 0.90, "H": 0.76, "seat_h": 0.43, "arm": "shelter", "arm_w": 0.13, "arm_h": 0.76, "back": "tight", "seat": "bench", "base": "legs", "leg": "metal", "leg_h": 0.12, "soft": 0.015},
     {"upholstery": [LCAR, LTN, LBK], "metal": [MBK, BRS]}, LIV + OFF, 9800, 2, 0.43)
SOFA("SOF-TRK-MDR-240", "sofa", "Track-arm sofa with contrast welts, olive velvet", "كنبة بمساند رفيعة وكرانيش لون مختلف، قطيفة زيتي",
     "Three-seat sofa: slim track arms, loose back and seat cushions with black contrast welts, on black metal legs, olive velvet",
     "كنبة 3 مقاعد: مساند رفيعة، خداديات ضهر وقعدة سايبة بكرانيش سودا، على رجول معدن سودا، قطيفة زيتي",
     {"W": 2.40, "D": 0.95, "H": 0.80, "seat_h": 0.44, "arm": "track", "arm_w": 0.13, "arm_h": 0.60, "back": "loose", "base": "legs", "leg": "metal", "leg_h": 0.14, "soft": 0.02, "welt_accent": True},
     {"upholstery": [OLVF, VSLT, VGR], "accent": [VBK, CHF], "metal": [MBK, BRS]}, LIV, 8200, 3, 0.44)
for code, en, ar, p, sl, price in (
    ("ARM-TPR-MDR-078", "Track-arm armchair on tapered walnut legs, oat", "فوتيه بمساند رفيعة على رجول جوز مسلوبة، شوفاني",
     {"arm": "track", "arm_w": 0.12, "arm_h": 0.60, "back": "loose", "base": "legs", "leg": "taper", "leg_h": 0.16, "soft": 0.025}, {"upholstery": UPH(OAT), "wood": [WAL, SMK]}, 3100),
    ("ARM-CHN-MDR-080", "Channel-back armchair on metal legs, boucle", "فوتيه ضهر قنوات على رجول معدن، بوكليه",
     {"arm": "track", "arm_w": 0.11, "arm_h": 0.58, "back": "channel", "seat": "bench", "base": "legs", "leg": "metal", "leg_h": 0.14, "soft": 0.02}, {"upholstery": UPH(BCL), "metal": [MBK, BRS]}, 3600),
    ("ARM-SLP-MDR-080", "Sloped-arm armchair on square legs, camel", "فوتيه بمساند مايلة على رجول مربعة، جملي",
     {"arm": "slope", "arm_w": 0.14, "arm_h": 0.62, "back": "tight", "base": "legs", "leg": "square", "leg_h": 0.14, "soft": 0.025}, {"upholstery": [CMLF, CHF, OAT], "wood": [PBK, WAL]}, 3200),
    ("ARM-SHL-MDR-080", "Shelter-arm armchair, cognac leather", "فوتيه بمساند عالية، جلد كونياك",
     {"arm": "shelter", "arm_w": 0.12, "arm_h": 0.76, "back": "tight", "seat": "bench", "base": "legs", "leg": "metal", "leg_h": 0.12, "soft": 0.015, "H": 0.76}, {"upholstery": [LCAR, LTN, LBK], "metal": [MBK, BRS]}, 5200)):
    W = int(code[-3:]) / 100
    pp = {"W": W, "D": 0.88, "H": 0.80, "seat_h": 0.44, "back_n": 1, "seat_n": 1}; pp.update(p)
    SOFA(code, "armchair", en, ar, en.split(",")[0] + ": a one-seat member of the same family as the matching sofa recipe in this batch",
         ar.split("،")[0] + ": كرسي واحد من نفس عيلة الكنبة المقابلة في الدفعة دي", pp, sl, LIV + BED + OFF, price, 1, pp["seat_h"])
# ---------------------------------------------------------------- tables
N("DTB-FLD-MDR-130", "dining_table", "table_fluted_drum", "Round dining table on a fluted drum base, white and walnut", "ترابيزة سفرة مدورة على قاعدة درام مضلعة، أبيض وجوز",
  "Round dining table 130 cm for six: a 4 cm walnut top on a single fluted white drum base with a recessed foot",
  "ترابيزة سفرة مدورة 130 سم لـ6: سطح جوز 4 سم على قاعدة درام واحدة مضلعة بيضا بقدم داخلة",
  {"top": [WAL, SWHT, TRV, PBK], "base": [PWH, PBK, CON]}, DIN, 6400, clr=C(0.8, 0.8, 0.8, 0.8))
N("DTB-FLD-MDR-110", "dining_table", "table_fluted_drum", "Small round fluted dining table, black", "ترابيزة سفرة مدورة مضلعة صغيرة، أسود",
  "Round dining table 110 cm for four: black marble-look top on a black fluted drum base", "ترابيزة سفرة مدورة 110 سم لـ4: سطح شكل الرخام الأسود على قاعدة درام مضلعة سودا",
  {"top": [SBLK, WAL], "base": [PBK, PWH]}, DIN, 5200, {"Dm": 1.10, "base_d": 0.48}, clr=C(0.8, 0.8, 0.8, 0.8))
N("DTB-SLB-MDR-200", "dining_table", "table_slab_legs", "Slab-leg dining table, smoked oak", "ترابيزة سفرة برجول لوح، بلوط مدخن",
  "Dining table 200 x 95 cm for eight: a smoked-oak top on two thick solid slab legs set in from the ends, joined by a slim rail",
  "ترابيزة سفرة 200 × 95 سم لـ8: سطح بلوط مدخن على رجلين لوح تخان مصمتين داخلين عن الأطراف، مربوطين بعارضة رفيعة",
  {"top": [SMK, WAL, OAK, PBK], "base": [SMK, WAL, PBK, CON]}, DIN, 6900, clr=C(0.8, 0.8, 0.6, 0.6))
N("DTB-SLB-MDR-240", "dining_table", "table_slab_legs", "Long slab-leg dining table, travertine-look", "ترابيزة سفرة طويلة برجول لوح، شكل ترافرتين",
  "Dining table 240 x 100 cm for ten: travertine-look sintered-stone top and slab legs, steel rail", "ترابيزة سفرة 240 × 100 سم لـ10: سطح ورجول لوح حجر ملبد شكل الترافرتين، عارضة حديد",
  {"top": [TRV, SWHT, SBLK], "base": [TRV, SWHT, SBLK]}, DIN, 11500, {"W": 2.40, "D": 1.00}, clr=C(0.8, 0.8, 0.6, 0.6))
N("CTB-DRM-MDR-090", "coffee_table", "coffee_drum_stone", "Stone drum coffee table, travertine-look", "ترابيزة قهوة درام حجر، شكل ترافرتين",
  "Round coffee table: a solid low 90 cm drum in travertine-look sintered stone with a shadow-gap foot", "ترابيزة قهوة مدورة: درام واطي مصمت 90 سم حجر ملبد شكل الترافرتين بقدم بفاصل ضل",
  {"stone": [TRV, SWHT, SBLK, CON], "base": [PBK, MBK]}, LIV, 4300, clr=C(0.45, 0.45, 0.45, 0.45))
N("CTB-DRM-MDR-070", "coffee_table", "coffee_drum_stone", "Small concrete drum coffee table", "ترابيزة قهوة درام خرسانة صغيرة",
  "Round coffee table: a 70 cm low drum in concrete-look fibre cement with a shadow-gap foot", "ترابيزة قهوة مدورة: درام واطي 70 سم فايبر سمنت شكل الخرسانة بقدم بفاصل ضل",
  {"stone": [CON, TRV], "base": [PBK]}, LIV + BED, 2600, {"Dm": 0.70, "H": 0.34}, clr=C(0.45, 0.45, 0.45, 0.45))
N("STB-GLC-MDR-042", "side_table", "side_glass_cube", "Glass cube side table with marble tray", "ترابيزة جنب مكعب زجاج بصينية رخام",
  "Side table: a cube of 12 mm clear glass panels bonded at the edges, open at the back, with a black marble tray inside", "ترابيزة جنب: مكعب ألواح زجاج شفاف 12 مم ملزوقة من الأحرف، مفتوح من ورا، وجواه صينية رخام أسود",
  {"glass": [CLR, BRZ], "stone": [SBLK, SWHT, TRV]}, LIV + BED, 1350)
# ---------------------------------------------------------------- storage / entrance / bath
N("CAB-LAT-MDR-090", "storage_cabinet", "lateral_file_cabinet", "Lateral filing cabinet, white steel", "دولاب ملفات عرضي، حديد أبيض",
  "Lateral filing cabinet: low powder-coated steel case with two wide drawers for hanging files, recessed pulls and a lock; doubles as a desk-side credenza",
  "دولاب ملفات عرضي: علبة حديد الكتروستاتيك واطية بدرجين عراض للملفات المعلقة، مقابض داخلة وقفل؛ ينفع كريدنزا جنب المكتب",
  {"body": [PWH, PBK, PCH], "metal": [MBK, SST]}, OFF, 2400, clr=C(0.8))
N("CAB-LAT-MDR-120", "storage_cabinet", "lateral_file_cabinet", "Wide lateral filing cabinet, black", "دولاب ملفات عرضي عريض، أسود",
  "Lateral filing cabinet 120 cm: black steel case with three wide drawers and a lock", "دولاب ملفات عرضي 120 سم: علبة حديد سودا بـ3 أدراج عراض وقفل",
  {"body": [PBK, PCH], "metal": [SST, BRS]}, OFF, 3100, {"W": 1.20, "H": 1.00, "n": 3}, clr=C(0.8))
N("SHC-FLP-MDR-080", "shoe_cabinet", "shoe_cabinet_flip", "Slim tilt-out shoe cabinet, white", "جزامة رفيعة بضلف قلاب، أبيض",
  "Slim shoe cabinet 24 cm deep: three tilt-out flaps with shadow-gap pulls, white lacquer, recessed plinth; holds about 18 pairs",
  "جزامة رفيعة عمق 24 سم: 3 ضلف قلاب بمقابض فاصل ضل، لاكيه أبيض، قاعدة داخلة؛ تشيل حوالي 18 جوز",
  {"body": [PWH, PBK, OAK], "base": [PBK, PWH]}, ENT, 1650, clr=C(0.6))
N("SHC-FLP-MDR-120", "shoe_cabinet", "shoe_cabinet_flip", "Wide slim shoe cabinet, walnut", "جزامة رفيعة عريضة، جوز",
  "Slim shoe cabinet 120 cm: three tilt-out walnut flaps, 24 cm deep, recessed black plinth", "جزامة رفيعة 120 سم: 3 ضلف قلاب جوز، عمق 24 سم، قاعدة سودا داخلة",
  {"body": [WAL, PBK], "base": [PBK]}, ENT, 2300, {"W": 1.20}, clr=C(0.6))
N("HST-BEN-MDR-100", "hall_stand", "hall_stand", "Hall stand with bench and hooks, black and oak", "ستاند مدخل ببنش وشماعات، أسود وبلوط",
  "Hall stand: slim black steel frame combining an oak bench seat, a shoe shelf under it, an oak back board and five coat hooks on a top rail",
  "ستاند مدخل: فريم حديد أسود رفيع بيجمع قعدة بنش بلوط ورف جزم تحتها ولوح ضهر بلوط و5 شماعات على عارضة فوق",
  {"metal": [MBK, PWH], "wood": [OAK, WAL, PBK]}, ENT, 1850, clr=C(0.6), seats=2, seat_h=0.47)
N("TWR-RAD-MDR-050", "towel_radiator", "towel_radiator", "Electric towel radiator, matt black", "سخان فوط كهربا، أسود مطفي",
  "Electric towel radiator 50 x 120 cm: flat horizontal bars between round side tubes, matt black, wall-mounted 10 cm off the floor",
  "سخان فوط كهربا 50 × 120 سم: عوارض مسطحة أفقية بين مواسير جانبية مدورة، أسود مطفي، يتركب على الحيطة على 10 سم من الأرض",
  {"metal": [MBK, PWH, CHRM, BRS]}, BTH, 1650)
N("TWR-RAD-MDR-060", "towel_radiator", "towel_radiator", "Tall electric towel radiator, chrome", "سخان فوط كهربا طويل، كروم",
  "Electric towel radiator 60 x 160 cm with 14 flat bars, polished chrome", "سخان فوط كهربا 60 × 160 سم بـ14 عارضة مسطحة، كروم لامع",
  {"metal": [CHRM, MBK]}, BTH, 1950, {"W": 0.60, "H": 1.60, "n": 14})
N("BWC-OPN-MDR-060", "bathroom_cabinet", "bath_open_wall_cabinet", "Bathroom wall cabinet, mirror door and open shelves", "دولاب حمام حيطة، ضلفة مراية ورفوف مفتوحة",
  "Bathroom wall cabinet: one mirrored door on the left half and open shelves on the right, in moisture-resistant white lacquer",
  "دولاب حمام حيطة: ضلفة مراية على النص الشمال ورفوف مفتوحة على اليمين، لاكيه أبيض مقاوم للرطوبة",
  {"body": [PWH, PBK, OAK], "glass": [MIR]}, BTH, 1150)
N("SHF-CUB-MDR-090", "wall_shelf", "wall_cube_shelves", "Offset cube wall shelves, set of three, walnut", "رفوف حيطة مكعبات مزاحة، طقم 3، جوز",
  "Wall shelves: three open walnut boxes hung in an offset diagonal arrangement on hidden fixings", "رفوف حيطة: 3 صناديق جوز مفتوحة متعلقة بترتيب مايل مزاح على تثبيت مخفي",
  {"wood": [WAL, PWH, PBK, OAK]}, LIV + BED + OFF, 690)
# ---------------------------------------------------------------- lighting / accessories
N("CLG-GLB-MDR-060", "ceiling_light", "ceiling_globe_cluster", "Three-globe ceiling light, brass", "لمبة سقف 3 كور، نحاس",
  "Ceiling light: a slim round brass canopy plate with three short rods ending in opal glass globes at different heights, E14",
  "لمبة سقف: قاعدة نحاس مدورة رفيعة بـ3 أسياخ قصيرة آخرها كور زجاج أوبال على ارتفاعات مختلفة، E14",
  {"metal": [BRS, MBK, CHRM], "glass": [GOP]}, BED + ENT + DIN, 1350)
N("PND-CNC-MDR-030", "pendant", "pendant_cone_concrete", "Concrete cone pendant", "نجفة مخروط خرسانة",
  "Pendant: a tall narrow cone shade of cast concrete with a white inside, on a black fabric cord, E27", "نجفة: أباجورة مخروط طويل ضيق خرسانة مصبوبة بيضا من جوا، على سلك قماش أسود، E27",
  {"shade": [CON, PCH, PWH], "inner": [PWH], "base": [MBK, PWH], "bulb": [BLB]}, DIN + OFF, 590)
N("PND-CNC-MDR-040", "pendant", "pendant_cone_concrete", "Wide concrete cone pendant, charcoal", "نجفة مخروط خرسانة عريضة، فحمي",
  "Pendant: a 40 cm charcoal concrete cone with a white inside, E27", "نجفة: مخروط خرسانة فحمي 40 سم أبيض من جوا، E27",
  {"shade": [PCH, CON], "inner": [PWH], "base": [MBK], "bulb": [BLB]}, DIN, 750, {"Dm": 0.40, "H": 0.38})
N("WLT-HMN-MDR-030", "wall_light", "wall_half_moon", "Half-moon up-down wall light, white", "أبليك نص قمر نور فوق وتحت، أبيض",
  "Wall light: a half-moon spun-metal shade against a flat plate washing light up and down the wall, white, LED", "أبليك: أباجورة نص قمر معدن مشكل على قاعدة مسطحة بتنور الحيطة لفوق ولتحت، أبيض، LED",
  {"metal": [PWH, MBK, BRS], "glass": [GOP]}, LIV + ENT + BED, 450)
N("WLT-HMN-MDR-040", "wall_light", "wall_half_moon", "Large half-moon wall light, black", "أبليك نص قمر كبير، أسود",
  "Wall light: a 40 cm half-moon shade in matt black washing light up and down, LED", "أبليك: أباجورة نص قمر 40 سم أسود مطفي بتنور لفوق ولتحت، LED",
  {"metal": [MBK, PWH], "glass": [GOP]}, LIV + ENT, 560, {"W": 0.40, "H": 0.20, "D": 0.12})
N("TLP-TUB-MDR-045", "table_lamp", "table_lamp_tube", "Opal tube table lamp, black cradle", "أباجورة أنبوبة أوبال، حامل أسود",
  "Table lamp: a vertical opal glass tube in a slim black metal cradle on a round base, LED, light all round", "أباجورة: أنبوبة زجاج أوبال طولية في حامل معدن أسود رفيع على قاعدة مدورة، LED، نور من كل ناحية",
  {"glass": [GOP], "metal": [MBK, BRS, CHRM]}, LIV + BED + OFF, 650)
N("TLP-TUB-MDR-060", "table_lamp", "table_lamp_tube", "Tall opal tube table lamp, brass", "أباجورة أنبوبة أوبال طويلة، نحاس",
  "Table lamp: a 60 cm opal tube in a brushed-brass cradle, LED", "أباجورة: أنبوبة أوبال 60 سم في حامل نحاس مطفي، LED",
  {"glass": [GOP], "metal": [BRS, MBK]}, LIV + BED, 750, {"H": 0.60})
N("PLT-BWL-MDR-060", "planter", "planter_low_bowl", "Low bowl planter, concrete-look", "قصرية طاسة واطية، شكل الخرسانة",
  "Indoor planter: a wide low 60 cm fibrestone bowl on a recessed foot ring (shown empty)", "قصرية داخلية: طاسة عريضة واطية 60 سم فايبر ستون على حلقة قدم داخلة (معروضة فاضية)",
  {"pot": [CON, PCH, PWH, PBK]}, LIV + ENT, 690)

N("STB-GLC-MDR-050", "side_table", "side_glass_cube", "Large glass cube side table, bronze glass", "ترابيزة جنب مكعب زجاج كبيرة، زجاج برونزي",
  "Side table 50 cm: a cube of 12 mm bronze-tinted glass panels, open at the back, with a travertine-look tray inside", "ترابيزة جنب 50 سم: مكعب ألواح زجاج برونزي 12 مم، مفتوح من ورا، وجواه صينية شكل الترافرتين",
  {"glass": [BRZ, CLR], "stone": [TRV, SBLK]}, LIV, 1650, {"S": 0.50, "H": 0.48})
N("SHF-CUB-MDR-120", "wall_shelf", "wall_cube_shelves", "Large offset cube shelves, white", "رفوف مكعبات مزاحة كبيرة، أبيض",
  "Wall shelves: three larger 34 cm open boxes in white lacquer hung in an offset diagonal", "رفوف حيطة: 3 صناديق مفتوحة أكبر 34 سم لاكيه أبيض متعلقة بترتيب مايل مزاح",
  {"wood": [PWH, PBK, OAK]}, LIV + OFF, 890, {"W": 1.20, "H": 0.80, "s": 0.34, "D": 0.24})
N("BWC-OPN-MDR-080", "bathroom_cabinet", "bath_open_wall_cabinet", "Wide bathroom wall cabinet, oak", "دولاب حمام حيطة عريض، بلوط",
  "Bathroom wall cabinet 80 cm: a mirrored door on the left half and open shelves on the right, in moisture-resistant oak veneer", "دولاب حمام حيطة 80 سم: ضلفة مراية على النص الشمال ورفوف مفتوحة على اليمين، قشرة بلوط مقاومة للرطوبة",
  {"body": [OAK, PWH, PBK], "glass": [MIR]}, BTH, 1450, {"W": 0.80})
N("CLG-GLB-MDR-080", "ceiling_light", "ceiling_globe_cluster", "Large three-globe ceiling light, black", "لمبة سقف 3 كور كبيرة، أسود",
  "Ceiling light: a black canopy plate with three rods ending in larger opal glass globes at different heights, E14", "لمبة سقف: قاعدة سودا بـ3 أسياخ آخرها كور زجاج أوبال أكبر على ارتفاعات مختلفة، E14",
  {"metal": [MBK, BRS], "glass": [GOP]}, LIV + DIN, 1650, {"W": 0.80, "drop": 0.24})

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "37-modern-finish", "items": items}, open(os.path.join(HERE, "batch_37_modern_finish.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
