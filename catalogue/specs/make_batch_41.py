"""Writes batch_41_contemporary_d.json: 40 contemporary pieces (living, majlis, dining, office,
entrance, lighting, children's bedroom). 18 new builders in tools/procedural/contemp_b41.py and 22
second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_41.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b41"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
SEC.update({"sofa": "furniture", "pouf": "furniture", "ottoman": "furniture", "chair": "furniture", "wall_desk": "furniture",
            "cabinet": "furniture", "console": "furniture", "bookcase": "furniture", "wall_art": "decor"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
# ---------------------------------------------------------------- living / majlis
N("SOF-FLM-CRV-240", "sofa", "sofa_floor_majlis", "Low contemporary majlis sofa, oat", "كنبة مجلس واطية كونتمبراري، شوفاني",
  "Low majlis sofa: a thick rounded floor-level seat on a slim oak plinth with a round back bolster and two round end bolsters, oat fabric",
  "كنبة مجلس واطية: قعدة تخينة مدورة قريبة من الأرض على قاعدة بلوط رفيعة بمسند ضهر مدور ومسندين جنب مدورين، قماش شوفاني",
  {"fabric": SOFTF(OAT), "cushion": SOFTF(SNDF), "wood": [OAK, WAL, PBK]}, MAJ + LIV, 6200, clr=C(0.8), seats=3, seat_h=0.36)
N("SOF-FLM-CRV-300", "sofa", "sofa_floor_majlis", "Long low majlis sofa, boucle", "كنبة مجلس واطية طويلة، بوكليه",
  "Long low majlis sofa 300 cm: the floor-level design in ivory boucle with sand bolsters",
  "كنبة مجلس واطية طويلة 300 سم: نفس التصميم القريب من الأرض بوكليه أوف وايت بمساند رملي",
  {"fabric": SOFTF(BCL), "cushion": SOFTF(SNDF), "wood": [OAK, WAL]}, MAJ + LIV, 7400, {"W": 3.00}, clr=C(0.8), seats=4, seat_h=0.36)
N("SOF-FLM-CRV-200", "sofa", "sofa_floor_majlis", "Low majlis loveseat, taupe velvet", "كنبة مجلس واطية لفردين، قطيفة توب",
  "Low majlis loveseat 200 cm: the floor-level design in taupe velvet on a walnut plinth",
  "كنبة مجلس واطية لفردين 200 سم: نفس التصميم القريب من الأرض قطيفة توب على قاعدة جوز",
  {"fabric": [TAUV, VIVR, VGR], "cushion": [VIVR, TAUV], "wood": [WAL, OAK]}, MAJ + LIV, 5200, {"W": 2.00}, clr=C(0.8), seats=2, seat_h=0.36)
N("ARM-LTL-CRV-078", "armchair", "chair_lounge_tilt", "Soft tilt-back lounge chair, oat boucle", "كرسي استرخاء طري بضهر مايل، بوكليه شوفاني",
  "Lounge chair: one soft upholstered body with a rounded tilted back and low rounded arms, on a recessed oak disc base",
  "كرسي استرخاء: جسم منجد طري واحد بضهر مدور مايل ومساند واطية مدورة، على قاعدة قرص بلوط داخلة",
  {"fabric": SOFTF(BCLO), "cushion": SOFTF(BCLO), "base": [OAK, WAL, PBK]}, LIV + BED, 3600, clr=C(0.7), seats=1, seat_h=0.38)
N("ARM-LTL-CRV-084", "armchair", "chair_lounge_tilt", "Wide tilt-back lounge chair, sage boucle", "كرسي استرخاء عريض بضهر مايل، بوكليه مريمية",
  "Lounge chair 84 cm: the tilt-back design in sage boucle on a walnut disc",
  "كرسي استرخاء 84 سم: نفس تصميم الضهر المايل بوكليه مريمية على قرص جوز",
  {"fabric": SOFTF(BCLS), "cushion": SOFTF(BCLS), "base": [WAL, OAK]}, LIV + BED, 3900, {"W": 0.84, "D": 0.90}, clr=C(0.7), seats=1, seat_h=0.38)
N("ARM-LTL-CRV-076", "armchair", "chair_lounge_tilt", "Tilt-back lounge chair, sand linen", "كرسي استرخاء بضهر مايل، كتان رملي",
  "Lounge chair: the tilt-back design in sand linen on a black disc base",
  "كرسي استرخاء: نفس تصميم الضهر المايل كتان رملي على قاعدة قرص سودا",
  {"fabric": SOFTF(SNDF), "cushion": SOFTF(SNDF), "base": [PBK, OAK]}, LIV + BED, 3300, {"W": 0.76, "D": 0.84}, clr=C(0.7), seats=1, seat_h=0.38)
N("POF-OVL-CRV-110", "ottoman", "ottoman_oval_tufted", "Oval ottoman, oat boucle", "أوتومان بيضاوي، بوكليه شوفاني",
  "Ottoman: an oval upholstered top with a soft crowned seat on a smaller oval oak plinth",
  "أوتومان: سطح منجد بيضاوي بقعدة طرية مرفوعة على قاعدة بلوط بيضاوي أصغر",
  {"fabric": SOFTF(BCLO), "wood": [OAK, WAL, PBK]}, LIV + MAJ, 2300, clr=C(0.5))
N("POF-OVL-CRV-090", "ottoman", "ottoman_oval_tufted", "Small oval ottoman, taupe velvet", "أوتومان بيضاوي صغير، قطيفة توب",
  "Ottoman 90 cm: the oval design in taupe velvet on walnut",
  "أوتومان 90 سم: نفس التصميم البيضاوي قطيفة توب على جوز",
  {"fabric": [TAUV, VIVR, VGR], "wood": [WAL, OAK]}, LIV + MAJ + BED, 1900, {"W": 0.90, "D": 0.60}, clr=C(0.5))
N("CTB-SPL-CRV-100", "coffee_table", "coffee_round_split_level", "Split-level round coffee table, oak", "ترابيزة قهوة مدورة بمستويين، بلوط",
  "Coffee table: a round top in two half-discs at two heights, the rear half 6 cm higher, on a solid round drum base",
  "ترابيزة قهوة: سطح مدور من نصين دايرة على ارتفاعين، النص الورّاني أعلى 6 سم، على قاعدة درام مدورة مصمتة",
  {"top": [OAK, TRV, WAL], "base": [OAK, PLS, PBK]}, LIV + MAJ, 2900, clr=C(0.5, 0.5, 0.5, 0.5))
N("CTB-SPL-CRV-085", "coffee_table", "coffee_round_split_level", "Split-level round coffee table, travertine", "ترابيزة قهوة مدورة بمستويين، ترافرتين",
  "Coffee table 85 cm: the split-level round design with travertine tops on a limewash plaster drum",
  "ترابيزة قهوة 85 سم: نفس التصميم المدور بمستويين بأسطح ترافرتين على درام جبس جيري",
  {"top": [TRV, OAK], "base": [PLS, OAK]}, LIV + MAJ, 3400, {"Dm": 0.85}, clr=C(0.5, 0.5, 0.5, 0.5))
N("STB-RLG-CRV-045", "side_table", "side_table_ring_legs", "Side table with ring-tied legs, oak", "ترابيزة جنب برجول مربوطة بحلقة، بلوط",
  "Side table: a round top on three bent oak legs that sweep inward and pass through a lower ring",
  "ترابيزة جنب: سطح مدور على 3 رجول بلوط منحنية بتدخل لجوا وتعدي في حلقة تحت",
  {"top": [OAK, TRV, WAL], "wood": [OAK, WAL, PBK]}, LIV + BED, 1100, clr=C(0.3))
N("STB-RLG-CRV-040", "side_table", "side_table_ring_legs", "Small ring-leg side table, walnut and travertine", "ترابيزة جنب صغيرة برجول وحلقة، جوز وترافرتين",
  "Side table 40 cm: the ring-leg design with a travertine top on walnut legs",
  "ترابيزة جنب 40 سم: نفس تصميم الحلقة بسطح ترافرتين على رجول جوز",
  {"top": [TRV, OAK], "wood": [WAL, OAK]}, LIV + BED, 1250, {"Dm": 0.40, "H": 0.50}, clr=C(0.3))
N("ART-SFT-CRV-060", "wall_art", "art_soft_shapes", "Framed soft-shapes print, sand and sage", "لوحة أشكال طرية بفريم، رملي ومريمية",
  "Wall art: a framed print of two overlapping soft organic shapes in sand and sage on warm paper, oak frame",
  "لوحة حيطة: طباعة بفريم لشكلين عضويين طريين متداخلين رملي ومريمية على ورق دافي، فريم بلوط",
  {"frame": [OAK, WAL, PBK], "paper": [PAP], "shape_a": [SNDF, TERP], "shape_b": [SGE, TAUV]}, LIV + BED + ENT, 650, clr=C(0.3))
N("ART-SFT-CRV-090", "wall_art", "art_soft_shapes", "Large framed soft-shapes print, terracotta and taupe", "لوحة أشكال طرية كبيرة، تيراكوتا وتوب",
  "Wall art 90 x 120 cm: the soft-shapes print in terracotta and taupe, black frame",
  "لوحة حيطة 90 × 120 سم: نفس طباعة الأشكال الطرية تيراكوتا وتوب، فريم أسود",
  {"frame": [PBK, OAK], "paper": [PAP], "shape_a": [TERP, SNDF], "shape_b": [TAUV, SGE]}, LIV + MAJ + DIN, 1100, {"W": 0.90, "H": 1.20}, clr=C(0.3))
# ---------------------------------------------------------------- dining / office / entrance
N("DTB-OVS-CRV-200", "dining_table", "dining_oval_slab_base", "Oval dining table on slab base, oak", "ترابيزة سفرة بيضاوي على قاعدة لوح، بلوط",
  "Dining table for 6-8: an oval oak top on a single long rounded slab base set well in from the ends",
  "ترابيزة سفرة لـ6-8: سطح بلوط بيضاوي على قاعدة لوح واحد طويل مدور الأطراف داخل بعيد عن الطرفين",
  {"top": [OAK, WAL, TRV], "base": [OAK, PLS, PBK]}, DIN, 6800, clr=C(0.9, 0.9, 0.9, 0.9), seats=8)
N("DTB-OVS-CRV-240", "dining_table", "dining_oval_slab_base", "Long oval dining table, travertine and plaster", "ترابيزة سفرة بيضاوي طويلة، ترافرتين وجبس",
  "Dining table for 8-10: the 240 cm oval in travertine on a limewash plaster slab",
  "ترابيزة سفرة لـ8-10: نفس البيضاوي 240 سم ترافرتين على لوح جبس جيري",
  {"top": [TRV, OAK], "base": [PLS, OAK]}, DIN, 9800, {"W": 2.40, "D": 1.15}, clr=C(0.9, 0.9, 0.9, 0.9), seats=10)
N("DTB-OVS-CRV-160", "dining_table", "dining_oval_slab_base", "Compact oval dining table, walnut", "ترابيزة سفرة بيضاوي صغيرة، جوز",
  "Dining table for 4-6: the 160 cm oval in walnut on a walnut slab",
  "ترابيزة سفرة لـ4-6: نفس البيضاوي 160 سم جوز على لوح جوز",
  {"top": [WAL, OAK], "base": [WAL, PBK]}, DIN, 5200, {"W": 1.60, "D": 0.95}, clr=C(0.9, 0.9, 0.9, 0.9), seats=6)
N("VCH-RND-CRV-048", "chair", "bar_chair_round_back", "Round-back vanity and desk chair, oat", "كرسي تسريحة ومكتب بضهر مدور، شوفاني",
  "Low chair for a dressing table or wall desk: a round upholstered seat with a low curved back band on four slim splayed oak legs",
  "كرسي واطي لتسريحة أو مكتب حيطة: قعدة منجدة مدورة بشريط ضهر مقوس واطي على 4 رجول بلوط رفيعة مفرودة",
  {"fabric": SOFTF(OAT), "wood": [OAK, WAL]}, BED + OFF, 1150, clr=C(0.5), seats=1, seat_h=0.46)
N("VCH-RND-CRV-045", "chair", "bar_chair_round_back", "Round-back vanity chair, boucle and walnut", "كرسي تسريحة بضهر مدور، بوكليه وجوز",
  "Vanity chair: the round-back design at 45 cm in ivory boucle on walnut legs",
  "كرسي تسريحة: نفس تصميم الضهر المدور 45 سم بوكليه أوف وايت على رجول جوز",
  {"fabric": SOFTF(BCL), "wood": [WAL, OAK]}, BED, 1100, {"W": 0.45, "D": 0.47}, clr=C(0.5), seats=1, seat_h=0.46)
N("DKW-FLT-CRV-120", "wall_desk", "desk_floating_shelf", "Floating wall desk with drawer, oak", "مكتب حيطة عايم بدرج، بلوط",
  "Wall desk: a rounded-corner oak shelf desk hung on the wall at 75 cm with a slim drawer under the front and a low rounded upstand at the back",
  "مكتب حيطة: سطح بلوط بأركان مدورة متعلق على الحيطة على ارتفاع 75 سم بدرج رفيع تحت الواجهة وحافة مدورة واطية ورا",
  {"wood": [OAK, WAL, PWH]}, OFF + BED, 1600, clr=C(0.8))
N("DKW-FLT-CRV-100", "wall_desk", "desk_floating_shelf", "Compact floating wall desk, white", "مكتب حيطة عايم صغير، أبيض",
  "Wall desk 100 cm: the floating design in white lacquer", "مكتب حيطة 100 سم: نفس التصميم العايم لاكيه أبيض",
  {"wood": [PWH, OAK]}, OFF + BED + KIDS, 1300, {"W": 1.00, "D": 0.45}, clr=C(0.8))
N("CNS-CWL-CRV-140", "console", "console_curved_wall", "Bow-front plaster console", "كونسول بواجهة مقوسة، جبس",
  "Console: a bow-front solid-panel console in limewash plaster with an oak top and an open recessed shelf near the floor",
  "كونسول: كونسول ألواح مصمتة بواجهة مقوسة جبس جيري بسطح بلوط ورف مفتوح داخل قريب من الأرض",
  {"top": [OAK, TRV, WAL], "body": [PLS, OAK, PWH]}, ENT + LIV, 3600, clr=C(0.5))
N("CNS-CWL-CRV-120", "console", "console_curved_wall", "Bow-front oak console", "كونسول بلوط بواجهة مقوسة",
  "Console 120 cm: the bow-front design all in oak", "كونسول 120 سم: نفس تصميم الواجهة المقوسة كله بلوط",
  {"top": [OAK, WAL], "body": [OAK, WAL]}, ENT + LIV, 3200, {"W": 1.20}, clr=C(0.5))
N("HCB-PIL-CRV-100", "cabinet", "hall_cabinet_pill_doors", "Hall cabinet with pill-relief doors, oak", "دولاب مدخل بأبواب عليها كبسولة بارزة، بلوط",
  "Hall cabinet: two doors whose fronts carry a raised pill-shaped panel, on a recessed dark plinth",
  "دولاب مدخل: بابين على واجهتهم لوح بارز شكل كبسولة، على قاعدة غامقة داخلة",
  {"body": [OAK, WAL, PWH], "base": [PBK, OAK], "relief": [OAK, WAL, PWH]}, ENT + LIV, 3400, clr=C(0.7))
N("HCB-PIL-CRV-120", "cabinet", "hall_cabinet_pill_doors", "Hall cabinet with pill-relief doors, sand lacquer", "دولاب مدخل بأبواب كبسولة، لاكيه رملي",
  "Hall cabinet 120 cm: the pill-relief design in limewash plaster finish", "دولاب مدخل 120 سم: نفس تصميم الكبسولة البارزة تشطيب جبس جيري",
  {"body": [PLS, PWH], "base": [OAK, PBK], "relief": [PLS, PWH]}, ENT + DIN, 3900, {"W": 1.20}, clr=C(0.7))
N("MIR-RLD-CRV-070", "mirror", "mirror_round_shelf_ledge", "Round mirror with oak ledge", "مراية مدورة برف بلوط",
  "Entrance mirror: a round frameless mirror with a slim rounded oak ledge shelf crossing its lower third",
  "مراية مدخل: مراية مدورة من غير برواز برف بلوط رفيع مدور معدي على التلت اللي تحت",
  {"glass": [MIR], "wood": [OAK, WAL, TRV]}, ENT + BTH + BED, 950, clr=C(0.3))
N("MIR-RLD-CRV-090", "mirror", "mirror_round_shelf_ledge", "Large round mirror with walnut ledge", "مراية مدورة كبيرة برف جوز",
  "Mirror 90 cm: the round ledge mirror with a walnut ledge", "مراية 90 سم: نفس المراية المدورة برف جوز",
  {"glass": [MIR], "wood": [WAL, OAK]}, ENT + LIV, 1250, {"Dm": 0.90}, clr=C(0.3))
N("BKC-ARN-CRV-100", "bookcase", "bookcase_arched_niches", "Bookcase with arched niches, plaster", "مكتبة بنيشات مقوسة، جبس",
  "Bookcase: a solid case with three stacked open niches, each with an arched top, in limewash plaster on a recessed plinth",
  "مكتبة: علبة مصمتة فيها 3 نيشات مفتوحة فوق بعض كل واحدة سقفها مقوس، جبس جيري على قاعدة داخلة",
  {"body": [PLS, PWH, OAK], "base": [OAK, PBK]}, LIV + OFF + DIN, 3800, clr=C(0.6))
N("BKC-ARN-CRV-080", "bookcase", "bookcase_arched_niches", "Narrow arched-niche bookcase, oak", "مكتبة ضيقة بنيشات مقوسة، بلوط",
  "Bookcase 80 cm: the arched-niche design in oak", "مكتبة 80 سم: نفس تصميم النيشات المقوسة بلوط",
  {"body": [OAK, WAL], "base": [PBK, OAK]}, LIV + OFF + BED, 3300, {"W": 0.80}, clr=C(0.6))
N("MIR-RLD-CRV-055", "mirror", "mirror_round_shelf_ledge", "Small round bathroom mirror with travertine ledge", "مراية حمام مدورة صغيرة برف ترافرتين",
  "Bathroom mirror 55 cm: the round ledge mirror with a travertine ledge for small toiletries", "مراية حمام 55 سم: نفس المراية المدورة برف ترافرتين للحاجات الصغيرة",
  {"glass": [MIR], "wood": [TRV, OAK]}, BTH + ENT, 820, {"Dm": 0.55}, clr=C(0.3))
# ---------------------------------------------------------------- lighting
N("FLP-ARG-CRV-190", "floor_lamp", "floor_lamp_arc_globe", "Brass arc floor lamp with opal globe", "أباجورة أرضي قوس نحاسي بكورة أوبال",
  "Arc floor lamp: a slim brushed-brass arc rising from a round travertine base and ending in an opal glass globe",
  "أباجورة أرضي قوس: قوس نحاسي مطفي رفيع طالع من قاعدة ترافرتين مدورة وبيخلص بكورة زجاج أوبال",
  {"metal": [BRS, MBK], "base": [TRV, SBLK], "glass": [GOP]}, LIV + MAJ, 2600, clr=C(0.4))
N("FLP-ARG-CRV-170", "floor_lamp", "floor_lamp_arc_globe", "Black arc floor lamp with opal globe", "أباجورة أرضي قوس أسود بكورة أوبال",
  "Arc floor lamp 170 cm: the arc-globe design in matt black with a black stone base", "أباجورة أرضي قوس 170 سم: نفس تصميم القوس والكورة أسود مطفي بقاعدة حجر أسود",
  {"metal": [MBK, BRS], "base": [SBLK, TRV], "glass": [GOP]}, LIV + BED, 2300, {"H": 1.70, "reach": 0.90}, clr=C(0.4))
N("PND-TRR-CRV-060", "pendant", "pendant_tiered_rings", "Tiered opal ring pendant, 60 cm", "نجفة حلقات أوبال متدرجة، 60 سم",
  "Pendant: three concentric soft-section opal LED rings stepped down in height on thin suspension wires",
  "نجفة: 3 حلقات أوبال ليد متحدة المركز بمقطع طري ومتدرجة في الارتفاع على أسلاك تعليق رفيعة",
  {"glass": [GOP], "base": [BRS, MBK, PWH]}, LIV + DIN + MAJ, 3200, clr=C(0.3))
N("PND-TRR-CRV-090", "pendant", "pendant_tiered_rings", "Tiered opal ring pendant, 90 cm", "نجفة حلقات أوبال متدرجة، 90 سم",
  "Pendant 90 cm: the tiered-ring design over a dining table or majlis", "نجفة 90 سم: نفس تصميم الحلقات المتدرجة فوق ترابيزة سفرة أو مجلس",
  {"glass": [GOP], "base": [BRS, MBK]}, DIN + MAJ, 4600, {"Dm": 0.90}, clr=C(0.3))
N("TLP-CNS-CRV-050", "table_lamp", "table_lamp_cone_shade", "Ceramic table lamp with wide cone shade", "أباجورة سيراميك بشيد مخروطي عريض",
  "Table lamp: a solid ivory ceramic cylinder base with a soft rounded top and a wide shallow linen cone shade",
  "أباجورة: قاعدة سيراميك أوف وايت أسطوانية مصمتة بسطح مدور طري وشيد كتان مخروطي عريض وواطي",
  {"base": [CER, TERP, PLS], "shade": [LIN, OAT], "metal": [BRS, MBK]}, LIV + BED, 750, clr=C(0.2))
N("TLP-CNS-CRV-040", "table_lamp", "table_lamp_cone_shade", "Small terracotta table lamp, cone shade", "أباجورة تيراكوتا صغيرة بشيد مخروطي",
  "Table lamp 40 cm: the cone-shade design on a terracotta base", "أباجورة 40 سم: نفس تصميم الشيد المخروطي على قاعدة تيراكوتا",
  {"base": [TERP, CER], "shade": [OAT, LIN], "metal": [BRS]}, BED + OFF, 620, {"H": 0.42}, clr=C(0.2))
# ---------------------------------------------------------------- children's bedroom
N("BED-KRN-CRV-090", "bed", "kids_bed_rounded", "Child's rounded oak single bed", "سرير أطفال سنجل بلوط بأركان مدورة",
  "Child's single bed (90 x 200 mattress): a rounded-corner oak frame with a low arched headboard and footboard on short round legs; shown made up",
  "سرير أطفال سنجل (مرتبة 90 × 200): فريم بلوط بأركان مدورة بضهر ورجلين مقوسين واطيين على رجول مدورة قصيرة؛ معروض بالمفارش",
  dict({"wood": [OAK, PWH, WAL]}, **KB), KIDS, 3200, clr=C(0.6, 0, 0.6, 0))
N("BED-KRN-CRV-120", "bed", "kids_bed_rounded", "Child's rounded bed 120, white", "سرير أطفال مدور 120، أبيض",
  "Child's bed (120 x 200 mattress): the rounded design in white lacquer; shown made up", "سرير أطفال (مرتبة 120 × 200): نفس التصميم المدور لاكيه أبيض؛ معروض بالمفارش",
  dict({"wood": [PWH, OAK]}, **KB), KIDS, 3600, {"mw": 1.20}, clr=C(0.6, 0, 0.6, 0))
N("POF-PBL-CRV-055", "pouf", "pouf_kids_pebble", "Pebble floor pouf, sage", "بوف أرضي شكل حصاية، مريمية",
  "Floor pouf: a soft pebble-shaped upholstered seat with a gently crowned top, sage boucle",
  "بوف أرضي: قعدة منجدة طرية شكل حصاية بسطح مرفوع شوية، بوكليه مريمية",
  {"fabric": [BCLS, SKY, BCLO, SNDF]}, KIDS + LIV, 480, clr=C(0.3), seats=1, seat_h=0.32)
N("POF-PBL-CRV-065", "pouf", "pouf_kids_pebble", "Large pebble floor pouf, oat", "بوف أرضي حصاية كبير، شوفاني",
  "Floor pouf 65 cm: the pebble design in oat boucle", "بوف أرضي 65 سم: نفس تصميم الحصاية بوكليه شوفاني",
  {"fabric": [BCLO, BCLS, SNDF]}, KIDS + LIV + BED, 560, {"W": 0.65, "D": 0.52, "H": 0.34}, clr=C(0.3), seats=1, seat_h=0.34)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "41-contemporary-d", "items": items}, open(os.path.join(HERE, "batch_41_contemporary_d.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
