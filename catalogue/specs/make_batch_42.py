"""Writes batch_42_contemporary_e.json: 40 contemporary pieces (bathroom, dining, office, entrance,
majlis, children's bedroom, lighting, decor). 18 new builders in tools/procedural/contemp_b42.py and
22 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_42.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b42"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
SEC.update({"sofa": "furniture", "pouf": "furniture", "ottoman": "furniture", "chair": "furniture", "wall_desk": "furniture",
            "cabinet": "furniture", "console": "furniture", "bookcase": "furniture", "wall_art": "decor"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
SEC.update({"vanity": "furniture", "bathtub": "sanitary", "towel_ladder": "sanitary", "stool": "furniture", "credenza": "furniture",
            "desk": "furniture", "coat_hook": "decor", "floor_seat": "furniture", "kids_chair": "furniture", "storage_unit": "furniture",
            "wall_sconce": "lighting", "kids_desk": "furniture"})
# ---------------------------------------------------------------- bathroom
N("VAN-WRD-CRV-100", "vanity", "vanity_wall_rounded", "Wall-hung rounded vanity with oval vessel basin, oak", "وحدة حوض معلقة بأركان مدورة وحوض بيضاوي فوق الرخامة، بلوط",
  "Bathroom vanity: a wall-hung rounded-corner two-drawer oak box with a shadow-gap pull, a travertine top, an oval ceramic vessel basin and a wall spout; top at 85 cm",
  "وحدة حوض: علبة بلوط معلقة بأركان مدورة ودرجين بمقبض فاصل ضل، رخامة ترافرتين، حوض سيراميك بيضاوي فوق الرخامة وحنفية حيطة؛ السطح على 85 سم",
  {"body": [OAK, WAL, PWH], "top": [TRV, SWHT], "basin": [CER], "metal": [BRS, MBK, CHRM]}, BTH, 5800, clr=C(0.7))
N("VAN-WRD-CRV-080", "vanity", "vanity_wall_rounded", "Compact rounded wall vanity, white", "وحدة حوض معلقة صغيرة مدورة، أبيض",
  "Bathroom vanity 80 cm: the rounded wall-hung design in white lacquer with a white stone top and black spout",
  "وحدة حوض 80 سم: نفس التصميم المعلق المدور لاكيه أبيض برخامة بيضا وحنفية سودا",
  {"body": [PWH, OAK], "top": [SWHT, TRV], "basin": [CER], "metal": [MBK, BRS]}, BTH, 4600, {"W": 0.80}, clr=C(0.7))
N("VAN-WRD-CRV-120", "vanity", "vanity_wall_rounded", "Wide rounded wall vanity, walnut", "وحدة حوض معلقة عريضة مدورة، جوز",
  "Bathroom vanity 120 cm: the rounded wall-hung design in walnut with a travertine top and brushed-brass spout",
  "وحدة حوض 120 سم: نفس التصميم المعلق المدور جوز برخامة ترافرتين وحنفية نحاس مطفي",
  {"body": [WAL, OAK], "top": [TRV], "basin": [CER], "metal": [BRS]}, BTH, 6900, {"W": 1.20}, clr=C(0.7))
N("TUB-OVL-CRV-170", "bathtub", "bathtub_oval_freestanding", "Freestanding soft oval bathtub, 170 cm", "بانيو قايم بيضاوي ناعم، 170 سم",
  "Freestanding bathtub: a soft oval one-piece solid-surface tub with a thin rolled rim and a gently tapered outside (waste and filler not included)",
  "بانيو قايم: بانيو بيضاوي ناعم قطعة واحدة سوليد سيرفس بحافة رفيعة ملفوفة وجنب بيضيق شوية (الصرف والخلاط مش ضمنه)",
  {"shell": [SLDW, SLDN]}, BTH, 9500, clr=C(0.6, 0.3, 0.3, 0.3))
N("TUB-OVL-CRV-150", "bathtub", "bathtub_oval_freestanding", "Compact freestanding oval bathtub, 150 cm, sand", "بانيو قايم بيضاوي صغير، 150 سم، رملي",
  "Freestanding bathtub 150 cm: the soft oval design in sand solid surface", "بانيو قايم 150 سم: نفس التصميم البيضاوي سوليد سيرفس رملي",
  {"shell": [SLDN, SLDW]}, BTH, 8200, {"W": 1.50, "D": 0.75}, clr=C(0.6, 0.3, 0.3, 0.3))
N("LDR-LEA-CRV-045", "towel_ladder", "towel_ladder_lean", "Leaning oak towel ladder", "سلم فوط بلوط مسنود",
  "Towel ladder: two slim round oak rails leaning against the wall with five round rungs", "سلم فوط: قضيبين بلوط مدورين رفيعين مسنودين على الحيطة بـ5 درجات مدورة",
  {"wood": [OAK, WAL, TEA]}, BTH + BED, 520, clr=C(0.3))
N("LDR-LEA-CRV-035", "towel_ladder", "towel_ladder_lean", "Narrow leaning towel ladder, teak", "سلم فوط ضيق مسنود، تيك",
  "Towel ladder 35 cm: the leaning design in teak", "سلم فوط 35 سم: نفس التصميم المسنود تيك",
  {"wood": [TEA, OAK]}, BTH, 450, {"W": 0.35, "H": 1.40}, clr=C(0.3))
N("STL-BTH-CRV-034", "stool", "bath_stool_round", "Round slatted bath stool, teak", "كرسي حمام مدور شرائح، تيك",
  "Bath stool: a round slatted teak seat on three slim round legs under a round apron", "كرسي حمام: قعدة تيك مدورة شرائح على 3 رجول مدورة رفيعة تحت حزام مدور",
  {"wood": [TEA, OAK]}, BTH, 480, clr=C(0.3), seats=1, seat_h=0.45)
N("STL-BTH-CRV-030", "stool", "bath_stool_round", "Low round bath stool, oak", "كرسي حمام مدور واطي، بلوط",
  "Bath stool: the round slatted design at 40 cm high in oiled oak", "كرسي حمام: نفس التصميم المدور الشرائح بارتفاع 40 سم بلوط مزيت",
  {"wood": [OAK, TEA]}, BTH + BED, 420, {"Dm": 0.30, "H": 0.40}, clr=C(0.3), seats=1, seat_h=0.40)
# ---------------------------------------------------------------- dining / office
N("DCH-ARC-CRV-050", "dining_chair", "dining_chair_arched_back", "Arched-back upholstered dining chair, oat", "كرسي سفرة منجد بضهر مقوس، شوفاني",
  "Dining chair: a fully upholstered seat and a separate arched upholstered back on a slim oak frame", "كرسي سفرة: قعدة منجدة بالكامل وضهر منجد مقوس منفصل على فريم بلوط رفيع",
  {"fabric": SOFTF(OAT), "wood": [OAK, WAL]}, DIN, 1450, clr=C(0.6), seats=1, seat_h=0.46)
N("DCH-ARC-CRV-052", "dining_chair", "dining_chair_arched_back", "Arched-back dining chair, sage boucle and walnut", "كرسي سفرة بضهر مقوس، بوكليه مريمية وجوز",
  "Dining chair: the arched-back design in sage boucle on walnut", "كرسي سفرة: نفس تصميم الضهر المقوس بوكليه مريمية على جوز",
  {"fabric": SOFTF(BCLS), "wood": [WAL, OAK]}, DIN, 1550, {"W": 0.52}, clr=C(0.6), seats=1, seat_h=0.46)
N("DCH-ARC-CRV-048", "dining_chair", "dining_chair_arched_back", "Arched-back dining chair, taupe velvet", "كرسي سفرة بضهر مقوس، قطيفة توب",
  "Dining chair: the arched-back design in taupe velvet on a black-stained frame", "كرسي سفرة: نفس تصميم الضهر المقوس قطيفة توب على فريم مصبوغ أسود",
  {"fabric": [TAUV, VIVR, VGR], "wood": [PBK, WAL]}, DIN, 1500, {"W": 0.48}, clr=C(0.6), seats=1, seat_h=0.46)
N("CRD-FLT-CRV-180", "credenza", "credenza_fluted_rounded", "Fluted rounded-end credenza, oak", "كريدنزا بأطراف مدورة وأبواب مضلعة، بلوط",
  "Credenza: a long low case with rounded vertical ends and four vertically fluted doors on a recessed dark plinth",
  "كريدنزا: علبة طويلة واطية بأطراف طولية مدورة و4 أبواب مضلعة طولي على قاعدة غامقة داخلة",
  {"body": [OAK, WAL, PLS], "door": [OAK, WAL, PLS], "base": [PBK, OAK]}, DIN + LIV + OFF, 6400, clr=C(0.7))
N("CRD-FLT-CRV-220", "credenza", "credenza_fluted_rounded", "Long fluted credenza, walnut", "كريدنزا طويلة مضلعة، جوز",
  "Credenza 220 cm: the fluted rounded-end design in walnut", "كريدنزا 220 سم: نفس التصميم المضلع بالأطراف المدورة جوز",
  {"body": [WAL, OAK], "door": [WAL, OAK], "base": [PBK]}, DIN + LIV, 7800, {"W": 2.20}, clr=C(0.7))
N("CRD-FLT-CRV-150", "credenza", "credenza_fluted_rounded", "Fluted credenza, plaster", "كريدنزا مضلعة، جبس",
  "Credenza 150 cm: the fluted rounded-end design in limewash plaster finish with oak-free plinth", "كريدنزا 150 سم: نفس التصميم المضلع تشطيب جبس جيري",
  {"body": [PLS, PWH], "door": [PLS, PWH], "base": [OAK, PBK]}, DIN + LIV + ENT, 5600, {"W": 1.50}, clr=C(0.7))
N("DSK-RND-CRV-140", "desk", "desk_rounded_cable", "Rounded writing desk with drawer, oak", "مكتب كتابة بأركان مدورة ودرج، بلوط",
  "Writing desk: a rounded-rectangle oak top with a slim drawer box, two rounded panel legs and a brass cable grommet",
  "مكتب كتابة: سطح بلوط مستطيل بأركان مدورة بدرج رفيع، ورجلين ألواح مدورة وفتحة كابلات نحاس",
  {"top": [OAK, WAL, PWH], "body": [OAK, WAL, PWH], "metal": [BRS, MBK]}, OFF, 3400, clr=C(0.9, 0, 0.3, 0.3))
N("DSK-RND-CRV-120", "desk", "desk_rounded_cable", "Compact rounded desk, white and oak", "مكتب صغير بأركان مدورة، أبيض وبلوط",
  "Writing desk 120 cm: the rounded design with an oak top on white legs", "مكتب كتابة 120 سم: نفس التصميم المدور بسطح بلوط على رجول بيضا",
  {"top": [OAK, PWH], "body": [PWH, OAK], "metal": [MBK, BRS]}, OFF + BED, 2800, {"W": 1.20, "D": 0.60}, clr=C(0.9, 0, 0.3, 0.3))
# ---------------------------------------------------------------- entrance / majlis
N("BEN-CUB-CRV-120", "bench", "entrance_bench_cubbies", "Entrance bench with shoe cubbies, oak", "بنش مدخل بخانات جزم، بلوط",
  "Entrance bench: a rounded-corner oak base with three open shoe cubbies under a loose upholstered seat pad",
  "بنش مدخل: قاعدة بلوط بأركان مدورة فيها 3 خانات جزم مفتوحة تحت مرتبة قعدة منجدة",
  {"body": [OAK, WAL, PWH], "fabric": SOFTF(OAT)}, ENT, 2300, clr=C(0.6), seats=2, seat_h=0.47)
N("BEN-CUB-CRV-100", "bench", "entrance_bench_cubbies", "Short entrance bench with cubbies, white", "بنش مدخل قصير بخانات، أبيض",
  "Entrance bench 100 cm: the cubby design in white lacquer with a sand pad", "بنش مدخل 100 سم: نفس تصميم الخانات لاكيه أبيض بمرتبة رملي",
  {"body": [PWH, OAK], "fabric": SOFTF(SNDF)}, ENT + KIDS, 1950, {"W": 1.00}, clr=C(0.6), seats=2, seat_h=0.47)
N("HKR-PEG-CRV-090", "coat_hook", "wall_rail_round_pegs", "Oak wall rail with round pegs and shelf", "شماعة حيطة بلوط بأوتاد مدورة ورف",
  "Entrance wall rail: a slim rounded oak shelf over a back rail with five round-headed pegs, fixed at 1.65 m",
  "شماعة مدخل: رف بلوط رفيع مدور فوق قضيب ضهر بـ5 أوتاد راسها مدورة، بتتركب على 1.65 م",
  {"wood": [OAK, WAL, PWH]}, ENT + BED, 480, clr=C(0.4))
N("HKR-PEG-CRV-060", "coat_hook", "wall_rail_round_pegs", "Short wall peg rail, walnut", "شماعة حيطة قصيرة بأوتاد، جوز",
  "Entrance wall rail 60 cm: the round-peg design in walnut with three pegs", "شماعة مدخل 60 سم: نفس تصميم الأوتاد المدورة جوز بـ3 أوتاد",
  {"wood": [WAL, OAK]}, ENT + KIDS, 380, {"W": 0.60, "n": 3}, clr=C(0.4))
N("FLS-MAJ-CRV-180", "floor_seat", "majlis_floor_seat", "Contemporary majlis floor seat, oat", "جلسة أرضية مجلس كونتمبراري، شوفاني",
  "Majlis floor seat: a thick rounded-edge floor mattress with piping and a deep rounded back cushion against the wall, oat fabric",
  "جلسة أرضية مجلس: مرتبة أرضية تخينة بحواف مدورة وبايبينج ومسند ضهر عميق مدور على الحيطة، قماش شوفاني",
  {"fabric": SOFTF(OAT), "cushion": SOFTF(SNDF)}, MAJ, 2200, clr=C(0.8), seats=2, seat_h=0.20)
N("FLS-MAJ-CRV-240", "floor_seat", "majlis_floor_seat", "Long majlis floor seat, sand linen", "جلسة أرضية مجلس طويلة، كتان رملي",
  "Majlis floor seat 240 cm: the rounded floor-seat design in sand linen with taupe back cushion", "جلسة أرضية مجلس 240 سم: نفس التصميم كتان رملي بمسند ضهر توب",
  {"fabric": SOFTF(SNDF), "cushion": [TAUV, OAT]}, MAJ, 2800, {"W": 2.40}, clr=C(0.8), seats=3, seat_h=0.20)
N("FLS-MAJ-CRV-120", "floor_seat", "majlis_floor_seat", "Majlis corner floor seat, sage", "جلسة أرضية مجلس قصيرة، مريمية",
  "Majlis floor seat 120 cm: the floor-seat design in sage boucle for corners and short walls", "جلسة أرضية مجلس 120 سم: نفس التصميم بوكليه مريمية للأركان والحيطان القصيرة",
  {"fabric": SOFTF(BCLS), "cushion": SOFTF(BCLO)}, MAJ + KIDS, 1650, {"W": 1.20}, clr=C(0.8), seats=1, seat_h=0.20)
N("CTB-TEA-CRV-070", "coffee_table", "tea_table_round_low", "Low round majlis tea table, oak", "ترابيزة شاي مجلس مدورة واطية، بلوط",
  "Majlis tea table: a low round tray top with a raised rim on a slim recessed round drum, 32 cm high",
  "ترابيزة شاي مجلس: سطح صينية مدور واطي بحافة مرفوعة على درام مدور رفيع داخل، ارتفاع 32 سم",
  {"top": [OAK, WAL, TRV], "base": [OAK, PLS, PBK]}, MAJ + LIV, 1400, clr=C(0.4))
N("CTB-TEA-CRV-090", "coffee_table", "tea_table_round_low", "Large round majlis tea table, travertine", "ترابيزة شاي مجلس مدورة كبيرة، ترافرتين",
  "Majlis tea table 90 cm: the tray design with a travertine top on a plaster drum", "ترابيزة شاي مجلس 90 سم: نفس تصميم الصينية بسطح ترافرتين على درام جبس",
  {"top": [TRV, OAK], "base": [PLS, OAK]}, MAJ + LIV, 2300, {"Dm": 0.90}, clr=C(0.4))
# ---------------------------------------------------------------- children
N("KDS-RND-CRV-090", "kids_desk", "kids_desk_rounded", "Child's rounded desk, oak", "مكتب أطفال بأركان مدورة، بلوط",
  "Child's desk: a rounded-corner top at 60 cm on four round splayed oak legs with a shallow open shelf", "مكتب أطفال: سطح بأركان مدورة على 60 سم على 4 رجول بلوط مدورة مفرودة برف مفتوح ضحل",
  {"top": [OAK, PWH], "wood": [OAK, WAL]}, KIDS, 1300, clr=C(0.7))
N("KDS-RND-CRV-100", "kids_desk", "kids_desk_rounded", "Child's rounded desk, white top", "مكتب أطفال مدور، سطح أبيض",
  "Child's desk 100 cm: the rounded design with a white top on oak legs, 65 cm high", "مكتب أطفال 100 سم: نفس التصميم المدور بسطح أبيض على رجول بلوط، ارتفاع 65 سم",
  {"top": [PWH, OAK], "wood": [OAK]}, KIDS, 1450, {"W": 1.00, "D": 0.55, "H": 0.65}, clr=C(0.7))
N("KCH-RND-CRV-036", "kids_chair", "kids_chair_rounded", "Child's rounded chair, oak", "كرسي أطفال مدور، بلوط",
  "Child's chair: a rounded-corner solid seat at 32 cm and a rounded back panel on four round oak legs", "كرسي أطفال: قعدة مصمتة بأركان مدورة على 32 سم ولوح ضهر مدور على 4 رجول بلوط مدورة",
  {"wood": [OAK, WAL], "seat": [OAK, PWH, PSG]}, KIDS, 420, clr=C(0.4), seats=1, seat_h=0.32)
N("KCH-RND-CRV-040", "kids_chair", "kids_chair_rounded", "Child's rounded chair, sage seat", "كرسي أطفال مدور، قعدة مريمية",
  "Child's chair: the rounded design at 36 cm seat height with a sage-painted seat and back", "كرسي أطفال: نفس التصميم المدور بقعدة على 36 سم وقعدة وضهر دهان مريمية",
  {"wood": [OAK], "seat": [PSG, PSK, PWH]}, KIDS, 450, {"W": 0.40, "D": 0.40, "H": 0.66, "seat_h": 0.36}, clr=C(0.4), seats=1, seat_h=0.36)
N("KWR-ARC-CRV-090", "wardrobe", "kids_wardrobe_arched", "Child's arched wardrobe, white", "دولاب أطفال بسقف مقوس، أبيض",
  "Child's wardrobe: a low two-door wardrobe whose top ends in a single round arch, with round oak knobs, on a recessed plinth",
  "دولاب أطفال: دولاب واطي ببابين سقفه بيخلص بقوس مدور واحد، بأكر بلوط مدورة، على قاعدة داخلة",
  {"body": [PWH, OAK, PSG], "knob": [OAK, WAL], "base": [OAK, PBK]}, KIDS, 3300, clr=C(0.7))
N("KWR-ARC-CRV-100", "wardrobe", "kids_wardrobe_arched", "Child's arched wardrobe, oak", "دولاب أطفال مقوس، بلوط",
  "Child's wardrobe 100 cm: the arched design in oak, 170 cm high", "دولاب أطفال 100 سم: نفس التصميم المقوس بلوط، ارتفاع 170 سم",
  {"body": [OAK, PWH], "knob": [WAL, OAK], "base": [PBK, OAK]}, KIDS, 3700, {"W": 1.00, "H": 1.70}, clr=C(0.7))
N("TOY-BIN-CRV-100", "storage_unit", "toy_bench_bins", "Toy storage bench with three bins, oak", "بنش تخزين ألعاب بـ3 صناديق، بلوط",
  "Toy storage bench: a rounded-corner oak seat on solid sides over three open-front bins", "بنش تخزين ألعاب: قعدة بلوط بأركان مدورة على جنبين مصمتين فوق 3 صناديق واجهتها مفتوحة",
  {"body": [OAK, PWH], "bin": [PWH, PSG, PSK, OAK]}, KIDS, 1250, clr=C(0.6), seats=2, seat_h=0.42)
N("TOY-BIN-CRV-080", "storage_unit", "toy_bench_bins", "Small toy bench, white with sky bins", "بنش ألعاب صغير، أبيض بصناديق سماوي",
  "Toy storage bench 80 cm: the bin design in white with sky-blue bins", "بنش تخزين ألعاب 80 سم: نفس تصميم الصناديق أبيض بصناديق سماوي",
  {"body": [PWH, OAK], "bin": [PSK, PSG, PWH]}, KIDS, 1050, {"W": 0.80}, clr=C(0.6), seats=2, seat_h=0.42)
# ---------------------------------------------------------------- lighting / decor
N("WSC-PIL-CRV-036", "wall_sconce", "sconce_pill_glass", "Opal pill wall light, brass", "أبليك حيطة كبسولة أوبال، نحاسي",
  "Wall light: a vertical opal glass pill on a slim round brushed-brass back plate", "أبليك حيطة: كبسولة زجاج أوبال طولية على قرص ضهر نحاس مطفي رفيع",
  {"glass": [GOP], "metal": [BRS, MBK]}, BTH + BED + ENT, 780, clr=C(0.2))
N("WSC-PIL-CRV-028", "wall_sconce", "sconce_pill_glass", "Small opal pill wall light, black", "أبليك كبسولة أوبال صغير، أسود",
  "Wall light: the opal pill at 28 cm on a matt black plate", "أبليك حيطة: نفس الكبسولة الأوبال 28 سم على قرص أسود مطفي",
  {"glass": [GOP], "metal": [MBK, BRS]}, BTH + BED + KIDS, 680, {"H": 0.28}, clr=C(0.2))
N("PND-DMO-CRV-050", "pendant", "pendant_dome_oak", "Oak-veneer dome pendant, 50 cm", "نجفة قبة قشرة بلوط، 50 سم",
  "Pendant: a shallow oak-veneer dome shade with an opal diffuser underneath on a single cable", "نجفة: شيد قبة واطي قشرة بلوط بموزع ضوء أوبال تحت على سلك واحد",
  {"wood": [OAK, WAL], "glass": [GOP], "metal": [MBK, BRS]}, DIN + LIV + KIDS, 1450, clr=C(0.3))
N("PND-DMO-CRV-070", "pendant", "pendant_dome_oak", "Large walnut-veneer dome pendant, 70 cm", "نجفة قبة قشرة جوز كبيرة، 70 سم",
  "Pendant 70 cm: the dome shade in walnut veneer over a dining table", "نجفة 70 سم: نفس شيد القبة قشرة جوز فوق ترابيزة سفرة",
  {"wood": [WAL, OAK], "glass": [GOP], "metal": [BRS, MBK]}, DIN + MAJ, 1950, {"Dm": 0.70}, clr=C(0.3))
N("VAS-PBL-CRV-020", "vase", "vases_pebble_set", "Pebble stoneware vase set of three, ivory", "طقم 3 فازات حصاية ستونوير، أوف وايت",
  "Vase set: three flattened pebble-shaped stoneware vases of falling size with small necks, matt ivory glaze",
  "طقم فازات: 3 فازات ستونوير مفلطحة شكل حصاية بأحجام متدرجة برقبة صغيرة، تزجيج أوف وايت مطفي",
  {"ceramic": [CER, TERP, PLS]}, LIV + BED + ENT, 560, clr=C(0.2))
N("VAS-PBL-CRV-015", "vase", "vases_pebble_set", "Pebble vase pair, terracotta", "زوج فازات حصاية، تيراكوتا",
  "Vase pair: the two larger pebble vases in terracotta", "زوج فازات: أكبر فازتين حصاية تيراكوتا",
  {"ceramic": [TERP, CER]}, LIV + MAJ + DIN, 420, {"n": 2}, clr=C(0.2))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "42-contemporary-e", "items": items}, open(os.path.join(HERE, "batch_42_contemporary_e.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
