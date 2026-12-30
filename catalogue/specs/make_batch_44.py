"""Writes batch_44_contemporary_g.json: 40 contemporary pieces (office, bedroom, children's bedroom,
entrance, bathroom, majlis, lighting, decor). 18 new builders in tools/procedural/contemp_b44.py and
22 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_44.py.
All prices are estimates (price_est)."""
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

SEC.update({"bed": "furniture", "nightstand": "furniture", "chest": "furniture", "dressing_table": "furniture", "bench": "furniture", "armchair": "furniture",
            "basin": "sanitary", "towel_ring": "sanitary", "mirror": "decor", "pendant": "lighting", "floor_lamp": "lighting",
            "table_lamp": "lighting", "ceiling_light": "lighting", "wall_art": "decor", "vase": "decor", "candleholder": "decor", "tray": "decor",
            "rug": "textiles", "throw": "textiles", "curtain": "textiles"})
CTM = ["warm_contemporary", "modern"]
OAKL, PLS, BCLO, BCLS, SNDF, TAUV = "MAT-WOD-OAK-049", "MAT-PLS-LIM-001", "MAT-BCL-OAT-001", "MAT-BCL-SGE-001", "MAT-FAB-SND-066", "MAT-FAB-TAU-084"
TERP, RSTF, STNS = "MAT-PNT-TER-001", "MAT-FAB-RST-066", "MAT-STN-SND-001"
IVS, GAU = "MAT-FAB-IVS-001", "MAT-FAB-GAU-001"
SOFTF = lambda first: [first] + [m for m in (BCLO, OAT, SNDF, STN, BCL, TAUV, CHF) if m != first][:4]

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b44"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
SEC.update({"sofa": "furniture", "pouf": "furniture", "ottoman": "furniture", "chair": "furniture", "wall_desk": "furniture",
            "cabinet": "furniture", "console": "furniture", "bookcase": "furniture", "wall_art": "decor"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
SEC.update({"office_chair": "furniture", "wall_shelf": "furniture", "rug": "textiles", "umbrella_stand": "decor", "vanity": "furniture",
            "mirror_cabinet": "sanitary", "floor_seat": "furniture", "throw_cushion": "textiles", "wall_art": "decor", "clock": "decor",
            "tray": "decor", "ceiling_light": "lighting", "shoe_cabinet": "furniture", "bunk_bed": "furniture"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
# ---------------------------------------------------------------- office
N("OCH-SFT-CRV-062", "office_chair", "office_chair_soft", "Soft upholstered task chair, oat", "كرسي مكتب منجد طري، شوفاني",
  "Task chair: a soft upholstered seat and a separate rounded upholstered back on a slim curved support, gas lift and five-star base on castors",
  "كرسي مكتب: قعدة منجدة طرية وضهر منجد مدور منفصل على دعامة رفيعة مقوسة، رفع غاز وقاعدة نجمة 5 أرجل بعجل",
  {"fabric": SOFTF(OAT), "metal": [MBK, BRS, PWH], "base": [MBK, PWH]}, OFF, 2400, clr=C(0.6), seats=1, seat_h=0.47)
N("OCH-SFT-CRV-063", "office_chair", "office_chair_soft", "Soft task chair, sage boucle, white base", "كرسي مكتب طري، بوكليه مريمية بقاعدة بيضا",
  "Task chair: the soft design in sage boucle on a white base", "كرسي مكتب: نفس التصميم الطري بوكليه مريمية على قاعدة بيضا",
  {"fabric": SOFTF(BCLS), "metal": [PWH, MBK], "base": [PWH, MBK]}, OFF + KIDS, 2500, clr=C(0.6), seats=1, seat_h=0.47)
N("OCH-SFT-CRV-064", "office_chair", "office_chair_soft", "Soft task chair, taupe velvet", "كرسي مكتب طري، قطيفة توب",
  "Task chair: the soft design in taupe velvet on a black base", "كرسي مكتب: نفس التصميم الطري قطيفة توب على قاعدة سودا",
  {"fabric": [TAUV, VIVR, VGR], "metal": [MBK, BRS], "base": [MBK]}, OFF + BED, 2600, clr=C(0.6), seats=1, seat_h=0.47)
N("SHF-RRL-CRV-120", "wall_shelf", "wall_shelves_rounded_rails", "Rail wall shelving, four rounded oak shelves", "رفوف حيطة على قضبان، 4 رفوف بلوط مدورة",
  "Wall shelving: two slim vertical oak rails carrying four rounded-end oak shelves on hidden steel brackets, from 40 cm above the floor",
  "رفوف حيطة: قضيبين بلوط طوليين رفيعين شايلين 4 رفوف بلوط بأطراف مدورة على كوابيل حديد مخفية، من 40 سم فوق الأرض",
  {"wood": [OAK, WAL, PWH], "metal": [MBK, BRS]}, OFF + LIV + KIDS, 1650, clr=C(0.4))
N("SHF-RRL-CRV-090", "wall_shelf", "wall_shelves_rounded_rails", "Narrow rail wall shelving, walnut", "رفوف حيطة ضيقة على قضبان، جوز",
  "Wall shelving 90 cm: the rail design in walnut with three shelves", "رفوف حيطة 90 سم: نفس تصميم القضبان جوز بـ3 رفوف",
  {"wood": [WAL, OAK], "metal": [MBK]}, OFF + BED, 1250, {"W": 0.90, "H": 1.40, "n": 3}, clr=C(0.4))
# ---------------------------------------------------------------- bedroom / kids
N("BED-STR-CRV-180", "bed", "bed_storage_rounded", "Rounded storage bed with side drawers, oat", "سرير تخزين مدور بأدراج جنب، شوفاني",
  "King storage bed (180 x 200 mattress): a rounded-corner upholstered platform with two wide drawers in each side and a softly rounded headboard; shown made up",
  "سرير تخزين كينج (مرتبة 180 × 200): منصة منجدة بأركان مدورة بدرجين عراض في كل جنب وضهر بأركان مدورة طرية؛ معروض بالمفارش",
  dict({"frame": SOFTF(OAT), "wood": [PBK, OAK]}, **BD), BED, 9600, clr=C(0.6, 0, 0.7, 0.7))
N("BED-STR-CRV-160", "bed", "bed_storage_rounded", "Queen storage bed, sand linen", "سرير تخزين كوين، كتان رملي",
  "Queen storage bed (160 x 200 mattress): the rounded storage design in sand linen; shown made up", "سرير تخزين كوين (مرتبة 160 × 200): نفس التصميم المدور كتان رملي؛ معروض بالمفارش",
  dict({"frame": SOFTF(SNDF), "wood": [PBK]}, **BD), BED, 8400, {"mw": 1.60}, clr=C(0.6, 0, 0.7, 0.7))
N("BED-STR-CRV-120", "bed", "bed_storage_rounded", "Child's storage bed 120, sage", "سرير تخزين أطفال 120، مريمية",
  "Child's storage bed (120 x 200 mattress): the rounded storage design in sage boucle with a lower headboard; shown made up",
  "سرير تخزين أطفال (مرتبة 120 × 200): نفس التصميم المدور بوكليه مريمية بضهر أوطى؛ معروض بالمفارش",
  dict({"frame": SOFTF(BCLS), "wood": [OAK]}, **KB), KIDS, 6200, {"mw": 1.20, "head_h": 0.85}, clr=C(0.6, 0, 0.7, 0))
N("BED-BNK-CRV-090", "bed", "kids_bunk_rounded", "Rounded oak bunk bed, 90 x 200", "سرير دورين بلوط بأركان مدورة، 90 × 200",
  "Child's bunk bed: two 90 x 200 cm beds stacked in a rounded-corner oak frame with round posts, a full guard rail on the top bunk and a fixed ladder; both shown made up",
  "سرير أطفال دورين: سريرين 90 × 200 سم فوق بعض في فريم بلوط بأركان مدورة وأعمدة مدورة، حاجز كامل للدور اللي فوق وسلم ثابت؛ الاتنين معروضين بالمفارش",
  dict({"wood": [OAK, PWH]}, **KB), KIDS, 7800, clr=C(0.6, 0, 0.6, 0.6))
N("BED-BNK-CRV-091", "bed", "kids_bunk_rounded", "Rounded bunk bed, white", "سرير دورين مدور، أبيض",
  "Child's bunk bed: the rounded design in white lacquer; both bunks shown made up", "سرير أطفال دورين: نفس التصميم المدور لاكيه أبيض؛ الدورين معروضين بالمفارش",
  dict({"wood": [PWH, OAK]}, **KB), KIDS, 7800, clr=C(0.6, 0, 0.6, 0.6))
N("BKC-KAR-CRV-080", "bookcase", "kids_bookcase_arch", "Child's arched bookcase with book ledges, white", "مكتبة أطفال مقوسة برفوف للكتب، أبيض",
  "Child's bookcase: a low case whose outline ends in a round arch, with open shelves and a front lip on each shelf for picture books",
  "مكتبة أطفال: علبة واطية شكلها بيخلص بقوس مدور، برفوف مفتوحة وحافة قدام كل رف لكتب الصور",
  {"body": [PWH, OAK, PSG], "shelf": [OAK, PWH]}, KIDS, 1450, clr=C(0.6))
N("BKC-KAR-CRV-100", "bookcase", "kids_bookcase_arch", "Wide arched kids' bookcase, oak", "مكتبة أطفال مقوسة عريضة، بلوط",
  "Child's bookcase 100 cm: the arched design in oak, 130 cm high", "مكتبة أطفال 100 سم: نفس التصميم المقوس بلوط، ارتفاع 130 سم",
  {"body": [OAK, PWH], "shelf": [PWH, OAK]}, KIDS, 1750, {"W": 1.00, "H": 1.30}, clr=C(0.6))
N("RUG-CLD-CRV-160", "rug", "kids_rug_cloud", "Cloud-shaped kids' rug, ivory", "سجادة أطفال شكل سحابة، أوف وايت",
  "Child's rug: a soft cloud outline of overlapping rounded lobes, plain wool", "سجادة أطفال: حرف سحابة طري من دواير متداخلة، صوف سادة",
  {"rug": [OAT, SKY, SGE, STN]}, KIDS, 1450, clr=C(0.0))
N("RUG-CLD-CRV-200", "rug", "kids_rug_cloud", "Large cloud rug, sky blue", "سجادة سحابة كبيرة، سماوي",
  "Child's rug 200 cm: the cloud outline in soft sky blue", "سجادة أطفال 200 سم: نفس شكل السحابة سماوي هادي",
  {"rug": [SKY, OAT, SGE]}, KIDS, 1950, {"W": 2.00, "D": 1.40}, clr=C(0.0))
# ---------------------------------------------------------------- entrance
N("SHC-SLR-CRV-100", "shoe_cabinet", "shoe_cabinet_slatted_round", "Slatted rounded-end shoe cabinet, oak", "جزامة بأطراف مدورة وواجهة شرائح، بلوط",
  "Shoe cabinet: a rounded-end case with a front of vertical half-round oak slats with ventilating gaps, a solid top and a recessed plinth",
  "جزامة: علبة بأطراف مدورة بواجهة شرائح بلوط نص مدورة طولية بينها فراغات تهوية، سطح مصمت وقاعدة داخلة",
  {"body": [OAK, WAL, PWH], "slat": [OAK, WAL], "base": [PBK, OAK]}, ENT, 2900, clr=C(0.6))
N("SHC-SLR-CRV-120", "shoe_cabinet", "shoe_cabinet_slatted_round", "Wide slatted shoe cabinet, walnut", "جزامة شرائح عريضة، جوز",
  "Shoe cabinet 120 cm: the slatted rounded-end design in walnut", "جزامة 120 سم: نفس تصميم الشرائح بالأطراف المدورة جوز",
  {"body": [WAL, OAK], "slat": [WAL, OAK], "base": [PBK]}, ENT, 3400, {"W": 1.20}, clr=C(0.6))
N("UMB-RIB-CRV-024", "umbrella_stand", "umbrella_stand_ribbed", "Ribbed ceramic umbrella stand, ivory", "حامل شماسي سيراميك مضلع، أوف وايت",
  "Umbrella stand: a ribbed ceramic cylinder with a soft rolled rim, matt ivory glaze", "حامل شماسي: أسطوانة سيراميك مضلعة بحافة ملفوفة طرية، تزجيج أوف وايت مطفي",
  {"ceramic": [CER, TERP, PLS]}, ENT, 480, clr=C(0.1))
N("UMB-RIB-CRV-028", "umbrella_stand", "umbrella_stand_ribbed", "Wide ribbed umbrella stand, terracotta", "حامل شماسي مضلع عريض، تيراكوتا",
  "Umbrella stand 28 cm: the ribbed cylinder in terracotta", "حامل شماسي 28 سم: نفس الأسطوانة المضلعة تيراكوتا",
  {"ceramic": [TERP, CER]}, ENT, 520, {"Dm": 0.28, "H": 0.55}, clr=C(0.1))
# ---------------------------------------------------------------- bathroom
N("VAN-LEG-CRV-090", "vanity", "vanity_legs_rounded", "Freestanding rounded vanity on legs, oak", "وحدة حوض قايمة على رجول بأركان مدورة، بلوط",
  "Freestanding vanity: a rounded-corner two-drawer oak cabinet on four slim round legs with a travertine top, a round ceramic vessel basin and a deck spout",
  "وحدة حوض قايمة: دولاب بلوط بأركان مدورة ودرجين على 4 رجول مدورة رفيعة، رخامة ترافرتين، حوض سيراميك مدور فوق الرخامة وحنفية على السطح",
  {"body": [OAK, WAL, PWH], "top": [TRV, SWHT], "basin": [CER], "metal": [BRS, MBK, CHRM], "wood": [OAK, WAL]}, BTH, 5200, clr=C(0.7))
N("VAN-LEG-CRV-120", "vanity", "vanity_legs_rounded", "Wide freestanding vanity, walnut", "وحدة حوض قايمة عريضة، جوز",
  "Freestanding vanity 120 cm: the rounded legged design in walnut with a travertine top", "وحدة حوض قايمة 120 سم: نفس التصميم على رجول جوز برخامة ترافرتين",
  {"body": [WAL, OAK], "top": [TRV], "basin": [CER], "metal": [BRS], "wood": [WAL]}, BTH, 6400, {"W": 1.20}, clr=C(0.7))
N("VAN-LEG-CRV-070", "vanity", "vanity_legs_rounded", "Compact vanity on legs, white", "وحدة حوض صغيرة على رجول، أبيض",
  "Freestanding vanity 70 cm: the rounded legged design in white lacquer with a white stone top and black spout", "وحدة حوض قايمة 70 سم: نفس التصميم لاكيه أبيض برخامة بيضا وحنفية سودا",
  {"body": [PWH, OAK], "top": [SWHT, TRV], "basin": [CER], "metal": [MBK, BRS], "wood": [OAK]}, BTH, 4200, {"W": 0.70, "D": 0.46}, clr=C(0.7))
N("MRC-RND-CRV-070", "mirror_cabinet", "mirror_cabinet_rounded", "Rounded mirror cabinet with open niche, oak", "دولاب مراية مدور بنيشة مفتوحة، بلوط",
  "Bathroom mirror cabinet: a wall-hung rounded-corner oak cabinet with two mirrored doors and an open shelf niche below, fixed at 1.2 m",
  "دولاب مراية حمام: دولاب بلوط معلق بأركان مدورة ببابين مراية ونيشة رف مفتوحة تحت، بيتركب على 1.2 م",
  {"body": [OAK, WAL, PWH], "glass": [MIR]}, BTH, 2300, clr=C(0.3))
N("MRC-RND-CRV-090", "mirror_cabinet", "mirror_cabinet_rounded", "Wide rounded mirror cabinet, white", "دولاب مراية مدور عريض، أبيض",
  "Bathroom mirror cabinet 90 cm: the rounded design in white lacquer", "دولاب مراية حمام 90 سم: نفس التصميم المدور لاكيه أبيض",
  {"body": [PWH, OAK], "glass": [MIR]}, BTH, 2700, {"W": 0.90}, clr=C(0.3))
# ---------------------------------------------------------------- majlis
N("FLS-CRN-CRV-220", "floor_seat", "majlis_corner_seat", "Contemporary majlis corner floor seating, oat", "جلسة أرضية ركنة مجلس كونتمبراري، شوفاني",
  "Majlis corner floor seating: two piped floor mattresses meeting in an L, 220 x 160 cm, with back cushions along both walls",
  "جلسة أرضية ركنة للمجلس: مرتبتين أرضيتين ببايبينج متقابلين على شكل L، ‏220 × 160 سم، بمساند ضهر على الحيطتين",
  {"fabric": SOFTF(OAT), "cushion": SOFTF(SNDF)}, MAJ, 4200, clr=C(0.8), seats=4, seat_h=0.20)
N("FLS-CRN-CRV-300", "floor_seat", "majlis_corner_seat", "Large majlis corner floor seating, sand", "جلسة أرضية ركنة كبيرة، رملي",
  "Majlis corner floor seating 300 x 220 cm: the L floor seating in sand linen with taupe back cushions", "جلسة أرضية ركنة 300 × 220 سم: نفس جلسة الـL كتان رملي بمساند توب",
  {"fabric": SOFTF(SNDF), "cushion": [TAUV, OAT]}, MAJ, 5600, {"A": 3.00, "B": 2.20}, clr=C(0.8), seats=6, seat_h=0.20)
N("CUS-BKR-CRV-055", "throw_cushion", "majlis_backrest_row", "Majlis back-rest cushions, set of three, oat", "مساند ضهر مجلس، طقم 3، شوفاني",
  "Majlis back-rest set: three firm upholstered back cushions with rounded tops and contrasting piping, to stand against a wall on floor seating",
  "طقم مساند ضهر مجلس: 3 مساند منجدة جامدة بأطراف فوق مدورة وبايبينج بلون مختلف، تتسند على الحيطة فوق الجلسة الأرضية",
  {"fabric": SOFTF(OAT), "piping": [TAUV, RSTF, SNDF]}, MAJ, 780, clr=C(0.1))
N("CUS-BKR-CRV-056", "throw_cushion", "majlis_backrest_row", "Majlis back-rest cushions, set of four, sage", "مساند ضهر مجلس، طقم 4، مريمية",
  "Majlis back-rest set: four cushions in sage boucle with ivory piping", "طقم مساند ضهر مجلس: 4 مساند بوكليه مريمية ببايبينج أوف وايت",
  {"fabric": SOFTF(BCLS), "piping": [BCL, OAT]}, MAJ, 980, {"n": 4}, clr=C(0.1))
# ---------------------------------------------------------------- lighting / decor
N("PND-LNS-CRV-140", "pendant", "pendant_linear_soft", "Soft linear LED pendant, 140 cm, brass", "نجفة ليد طولية ناعمة، 140 سم، نحاسي",
  "Linear pendant: a long soft-edged opal LED bar in a brushed-brass body on two thin cables, for dining tables and desks",
  "نجفة طولية: بار ليد أوبال طويل بحواف ناعمة في جسم نحاس مطفي على سلكين رفاع، لترابيزات السفرة والمكاتب",
  {"glass": [GOP], "metal": [BRS, MBK, PWH]}, DIN + OFF, 3200, clr=C(0.3))
N("PND-LNS-CRV-100", "pendant", "pendant_linear_soft", "Soft linear LED pendant, 100 cm, black", "نجفة ليد طولية ناعمة، 100 سم، أسود",
  "Linear pendant 100 cm: the soft bar in matt black", "نجفة طولية 100 سم: نفس البار الناعم أسود مطفي",
  {"glass": [GOP], "metal": [MBK, BRS]}, OFF + DIN + KIDS, 2500, {"L": 1.00}, clr=C(0.3))
N("PND-LNS-CRV-180", "pendant", "pendant_linear_soft", "Long soft linear LED pendant, 180 cm", "نجفة ليد طولية ناعمة طويلة، 180 سم",
  "Linear pendant 180 cm: the soft bar in white for long dining tables and majlis", "نجفة طولية 180 سم: نفس البار الناعم أبيض لترابيزات السفرة الطويلة والمجالس",
  {"glass": [GOP], "metal": [PWH, BRS]}, DIN + MAJ, 3900, {"L": 1.80}, clr=C(0.3))
N("TLP-MSG-CRV-034", "table_lamp", "table_lamp_mushroom_glass", "Opal glass mushroom table lamp", "أباجورة مشروم زجاج أوبال",
  "Table lamp: an opal glass mushroom, a wide domed shade on a slim cylindrical opal stem with a brass base disc", "أباجورة: مشروم زجاج أوبال، شيد مقبب عريض على ساق أوبال أسطوانية رفيعة بقاعدة نحاس",
  {"glass": [GOP], "metal": [BRS, MBK]}, BED + LIV + KIDS, 950, clr=C(0.2))
N("TLP-MSG-CRV-026", "table_lamp", "table_lamp_mushroom_glass", "Small opal mushroom lamp, black base", "أباجورة مشروم أوبال صغيرة، قاعدة سودا",
  "Table lamp 26 cm: the opal mushroom on a black base", "أباجورة 26 سم: نفس المشروم الأوبال على قاعدة سودا",
  {"glass": [GOP], "metal": [MBK, BRS]}, BED + KIDS + OFF, 780, {"H": 0.26, "Dm": 0.24}, clr=C(0.2))
N("CLG-SSQ-CRV-050", "ceiling_light", "ceiling_soft_square", "Soft-square flush ceiling light", "إضاءة سقف مربعة بأركان ناعمة",
  "Ceiling light: a flush soft-square opal diffuser with generously rounded corners in a slim white rim", "إضاءة سقف: موزع ضوء أوبال مربع بأركان مدورة كبيرة في إطار أبيض رفيع",
  {"glass": [GOP], "metal": [PWH, BRS, MBK]}, BED + KIDS + ENT + BTH, 950, clr=C(0.0))
N("CLG-SSQ-CRV-070", "ceiling_light", "ceiling_soft_square", "Large soft-square ceiling light, brass rim", "إضاءة سقف مربعة ناعمة كبيرة، إطار نحاسي",
  "Ceiling light 70 cm: the soft-square diffuser with a brushed-brass rim", "إضاءة سقف 70 سم: نفس الموزع المربع الناعم بإطار نحاس مطفي",
  {"glass": [GOP], "metal": [BRS, PWH]}, LIV + DIN + MAJ, 1450, {"W": 0.70}, clr=C(0.0))
N("ART-ARR-CRV-080", "wall_art", "art_arches_relief", "Plaster arches relief art", "لوحة أقواس بارزة جبس",
  "Wall art: a limewash plaster panel with three raised round-topped arches of falling height, in a slim oak float frame",
  "لوحة حيطة: لوح جبس جيري عليه 3 أقواس بارزة بارتفاعات متدرجة، في فريم بلوط رفيع",
  {"frame": [OAK, WAL, PBK], "plaster": [PLS, PWH, TERP]}, LIV + ENT + MAJ, 1200, clr=C(0.2))
N("ART-ARR-CRV-120", "wall_art", "art_arches_relief", "Large arches relief art, terracotta", "لوحة أقواس بارزة كبيرة، تيراكوتا",
  "Wall art 120 x 100 cm: the arches relief with four arches in terracotta plaster, black frame", "لوحة حيطة 120 × 100 سم: نفس الأقواس البارزة بـ4 أقواس جبس تيراكوتا، فريم أسود",
  {"frame": [PBK, OAK], "plaster": [TERP, PLS]}, LIV + DIN + MAJ, 1700, {"W": 1.20, "H": 1.00, "n": 4}, clr=C(0.2))
N("CLK-OAK-CRV-040", "clock", "clock_wall_oak", "Minimal oak wall clock", "ساعة حيطة بلوط بسيطة",
  "Wall clock: a solid oak disc face with no numerals, slim black hands and a small brass centre cap", "ساعة حيطة: وش قرص بلوط مصمت من غير أرقام، عقارب سودا رفيعة وغطا نحاس صغير في النص",
  {"wood": [OAK, WAL, PLS], "metal": [MBK, BRS]}, LIV + OFF + KIDS + DIN, 420, clr=C(0.1))
N("CLK-OAK-CRV-031", "clock", "clock_wall_oak", "Small minimal wall clock, walnut", "ساعة حيطة صغيرة بسيطة، جوز",
  "Wall clock 30 cm: the numeral-free disc clock in walnut with brass hands", "ساعة حيطة 30 سم: نفس ساعة القرص من غير أرقام جوز بعقارب نحاس",
  {"wood": [WAL, OAK], "metal": [BRS, MBK]}, BED + OFF + ENT, 360, {"Dm": 0.30}, clr=C(0.1))
N("TRY-RRC-CRV-050", "tray", "tray_rounded_rect", "Rounded oak tray with finger holds", "صينية بلوط بأركان مدورة بمسكات",
  "Tray: a rounded-rectangle solid oak tray with a low soft rim and cut finger holds", "صينية: صينية بلوط مصمت بأركان مدورة بحافة واطية طرية ومسكات محفورة",
  {"wood": [OAK, WAL, TRV]}, LIV + MAJ + BED, 380, clr=C(0.1))
N("TRY-RRC-CRV-040", "tray", "tray_rounded_rect", "Small rounded tray, walnut", "صينية صغيرة بأركان مدورة، جوز",
  "Tray 40 cm: the rounded tray in walnut", "صينية 40 سم: نفس الصينية المدورة جوز",
  {"wood": [WAL, OAK]}, BED + BTH + ENT, 320, {"W": 0.40, "D": 0.26}, clr=C(0.1))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "44-contemporary-g", "items": items}, open(os.path.join(HERE, "batch_44_contemporary_g.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
