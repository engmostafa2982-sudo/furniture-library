"""Writes batch_38_contemporary_a.json: 40 contemporary pieces (soft curves, rounded plans, oak,
boucle, travertine, plaster). 23 new builders in tools/procedural/contemp_b38.py, 6 new sofa and
armchair recipes on the sofa kit, and 11 second sizes or finishes of the new builders.
Run: python3 -I catalogue/specs/make_batch_38.py. All prices are estimates (price_est)."""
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

SEC.update({"sofa": "furniture", "armchair": "furniture", "dining_chair": "furniture", "bench": "furniture", "pouf": "furniture", "bed": "furniture",
            "nightstand": "furniture", "dresser": "furniture", "coffee_table": "furniture", "side_table": "furniture", "dining_table": "furniture",
            "console": "furniture", "sideboard": "furniture", "tv_unit": "furniture", "bookcase": "furniture", "desk": "furniture",
            "floor_lamp": "lighting", "pendant": "lighting", "wall_sconce": "lighting", "table_lamp": "lighting",
            "mirror": "decor", "vase": "decor", "sculpture": "decor", "rug": "textiles"})
CTM = ["warm_contemporary", "modern"]
OAKL, PLS, BCLO, BCLS, SNDF, TAUV = "MAT-WOD-OAK-049", "MAT-PLS-LIM-001", "MAT-BCL-OAT-001", "MAT-BCL-SGE-001", "MAT-FAB-SND-066", "MAT-FAB-TAU-084"
TERP, RSTF, STNS = "MAT-PNT-TER-001", "MAT-FAB-RST-066", "MAT-STN-SND-001"
SOFTF = lambda first: [first] + [m for m in (BCLO, OAT, SNDF, STN, BCL, TAUV, CHF) if m != first][:4]

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b38"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)

def SOFA(code, typ, en, ar, spec_en, spec_ar, params, slots, rooms, price, seats, seat_h):
    N(code, typ, "sofa", en, ar, spec_en, spec_ar, slots, rooms, price, params=params, clr=C(0.9 if typ == "sofa" else 0.6), seats=seats, seat_h=seat_h, mod="sofa_kit")

# ---------------------------------------------------------------- sofas (kit)
SOFA("SOF-RND-CRV-240", "sofa", "Soft round-arm sofa on a plinth, oat boucle", "كنبة بمساند مدورة ناعمة على قاعدة، بوكليه شوفاني",
     "Three-seat sofa: deep fully rounded arms, soft tight back, two plump seat cushions, on a recessed oak plinth, oat boucle",
     "كنبة 3 مقاعد: مساند مدورة بالكامل عميقة، ضهر ثابت طري، خداديتين قعدة منفوخين، على قاعدة بلوط داخلة، بوكليه شوفاني",
     {"W": 2.40, "D": 1.00, "H": 0.76, "seat_h": 0.42, "seat_t": 0.16, "arm": "round", "arm_w": 0.24, "arm_h": 0.60, "back": "tight", "back_t": 0.22, "seat_n": 2, "base": "plinth", "plinth_h": 0.06, "plinth_inset": 0.08, "soft": 0.07},
     {"upholstery": SOFTF(BCLO), "wood": [OAK, WAL, OAKL]}, LIV, 8200, 3, 0.42)
SOFA("SOF-RND-CRV-200", "sofa", "Two-seat soft round-arm sofa, sand", "كنبة مقعدين بمساند مدورة ناعمة، رملي",
     "Two-seat sofa: deep rounded arms, soft tight back, bench seat, on low oak bun feet, sand woven fabric",
     "كنبة مقعدين: مساند مدورة عميقة، ضهر ثابت طري، قعدة واحدة، على رجول بلوط مدورة واطية، قماش رملي",
     {"W": 2.00, "D": 0.96, "H": 0.76, "seat_h": 0.42, "seat_t": 0.16, "arm": "round", "arm_w": 0.22, "arm_h": 0.58, "back": "tight", "back_t": 0.22, "seat": "bench", "base": "legs", "leg": "bun", "leg_h": 0.07, "soft": 0.07},
     {"upholstery": SOFTF(SNDF), "wood": [OAK, WAL]}, LIV + BED, 6200, 2, 0.42)
SOFA("SOF-LSE-CRV-260", "sofa", "Deep loose-cushion sofa, rounded arms, linen", "كنبة عميقة بخداديات سايبة ومساند مدورة، كتان",
     "Four-seat sofa: low rounded arms, plump loose back cushions, three seat cushions, recessed plinth, natural linen-look fabric",
     "كنبة 4 مقاعد: مساند مدورة واطية، خداديات ضهر سايبة منفوخة، 3 خداديات قعدة، قاعدة داخلة، قماش شكل الكتان طبيعي",
     {"W": 2.60, "D": 1.02, "H": 0.80, "seat_h": 0.43, "seat_t": 0.17, "arm": "round", "arm_w": 0.20, "arm_h": 0.58, "back": "loose", "seat_n": 3, "base": "plinth", "plinth_h": 0.07, "plinth_inset": 0.05, "soft": 0.06},
     {"upholstery": SOFTF(LIN), "wood": [OAK, PBK]}, LIV + MAJ, 8900, 4, 0.43)
SOFA("SOF-CHN-CRV-230", "sofa", "Channel-back sofa, rounded arms, taupe velvet", "كنبة ضهر قنوات بمساند مدورة، قطيفة توب",
     "Three-seat sofa: tight back in vertical channels, rounded arms, bench seat, on a recessed plinth, taupe velvet",
     "كنبة 3 مقاعد: ضهر ثابت قنوات طولية، مساند مدورة، قعدة واحدة، على قاعدة داخلة، قطيفة توب",
     {"W": 2.30, "D": 0.96, "H": 0.78, "seat_h": 0.43, "arm": "round", "arm_w": 0.22, "arm_h": 0.60, "back": "channel", "tuft_n": 8, "seat": "bench", "base": "plinth", "plinth_h": 0.07, "plinth_inset": 0.04, "soft": 0.045},
     {"upholstery": [TAUV, VIVR, VGR, VCGN], "wood": [OAK, PBK, WAL]}, LIV, 8600, 3, 0.43)
for code, en, ar, p, sl, price in (
    ("ARM-RND-CRV-090", "Soft round-arm armchair on a plinth, oat boucle", "فوتيه بمساند مدورة ناعمة على قاعدة، بوكليه شوفاني",
     {"arm": "round", "arm_w": 0.20, "arm_h": 0.58, "back": "tight", "back_t": 0.20, "seat_t": 0.16, "base": "plinth", "plinth_h": 0.06, "plinth_inset": 0.07, "soft": 0.07, "H": 0.76, "seat_h": 0.42}, {"upholstery": SOFTF(BCLO), "wood": [OAK, WAL]}, 3800),
    ("ARM-CHN-CRV-085", "Channel-back armchair, rounded arms, velvet", "فوتيه ضهر قنوات بمساند مدورة، قطيفة",
     {"arm": "round", "arm_w": 0.18, "arm_h": 0.60, "back": "channel", "tuft_n": 4, "seat": "bench", "base": "plinth", "plinth_h": 0.07, "plinth_inset": 0.04, "soft": 0.045, "H": 0.78, "seat_h": 0.43}, {"upholstery": [TAUV, VIVR, VGR], "wood": [OAK, PBK]}, 3900)):
    W = int(code[-3:]) / 100
    pp = {"W": W, "D": 0.90, "back_n": 1, "seat_n": 1}; pp.update(p)
    SOFA(code, "armchair", en, ar, en.split(",")[0] + ": a one-seat member of the matching sofa recipe in this batch",
         ar.split("،")[0] + ": كرسي واحد من نفس عيلة الكنبة المقابلة في الدفعة دي", pp, sl, LIV + BED, price, 1, pp["seat_h"])
# ---------------------------------------------------------------- seating
N("ARM-BRL-CRV-084", "armchair", "armchair_barrel", "Barrel swivel lounge chair, boucle", "كرسي لاونج برميل دوار، بوكليه",
  "Lounge chair: a round upholstered drum whose back wraps round and steps down to low arms, loose round seat cushion, on a recessed swivel disc, ivory boucle",
  "كرسي لاونج: درام منجد مدور ضهره بيلف ويوطى لمساند واطية، خدادية قعدة مدورة سايبة، على قرص دوار داخل، بوكليه أوف وايت",
  {"fabric": SOFTF(BCL), "cushion": SOFTF(BCL), "base": [OAK, PBK, BRS]}, LIV + BED, 3600, clr=C(0.6), seats=1, seat_h=0.43)
N("ARM-BRL-CRV-077", "armchair", "armchair_barrel", "Compact barrel chair, sage boucle, fixed", "كرسي برميل صغير، بوكليه مريمية، ثابت",
  "Compact barrel chair: the same wrap-round drum at 76 cm on a fixed recessed base, sage boucle", "كرسي برميل صغير: نفس الدرام الملفوف 76 سم على قاعدة ثابتة داخلة، بوكليه مريمية",
  {"fabric": [BCLS, BCLO, OAT], "cushion": [BCLS, BCLO, OAT], "base": [OAK, PBK]}, LIV + BED + OFF, 2900, {"R": 0.38, "H": 0.72, "swivel": False}, clr=C(0.6), seats=1, seat_h=0.43)
N("DCH-CRV-CRV-056", "dining_chair", "chair_curved_oak", "Curved-back dining chair, oak and oat", "كرسي سفرة ضهر مقوس، بلوط وشوفاني",
  "Dining chair: solid oak legs and seat frame, an upholstered seat and a curved upholstered back shell that wraps into short arms",
  "كرسي سفرة: رجول وفريم قعدة بلوط مصمت، قعدة منجدة وضهر صدفة منجد مقوس بيلف لمساند قصيرة",
  {"wood": [OAK, WAL, SMK], "fabric": SOFTF(OAT)}, DIN, 1450, clr=C(0.5), seats=1, seat_h=0.46)
N("DCH-CRV-CRV-058", "dining_chair", "chair_curved_oak", "Curved-back dining armchair, walnut and boucle", "كرسي سفرة بمساند ضهر مقوس، جوز وبوكليه",
  "Dining armchair: a wider walnut-framed version with a boucle seat and wrap-round back", "كرسي سفرة بمساند: نسخة أعرض بفريم جوز وقعدة وضهر ملفوف بوكليه",
  {"wood": [WAL, OAK], "fabric": SOFTF(BCL)}, DIN, 1750, {"W": 0.60, "D": 0.58}, clr=C(0.5), seats=1, seat_h=0.46)
N("BEN-ARC-CRV-160", "bench", "bench_arc", "Curved upholstered bench, oat", "بنش منجد مقوس، شوفاني",
  "Curved bench: an arc-shaped upholstered seat on a slim recessed oak plinth of the same curve; for a bed end or round table",
  "بنش مقوس: قعدة منجدة على شكل قوس على قاعدة بلوط رفيعة داخلة بنفس الانحناء؛ لآخر السرير أو ترابيزة مدورة",
  {"fabric": SOFTF(OAT), "wood": [OAK, WAL, PBK]}, BED + LIV + DIN, 2400, clr=C(0.5), seats=2, seat_h=0.46)
N("POF-RNG-CRV-072", "pouf", "pouf_ring", "Dimpled round pouf, boucle", "بوف مدور بتجويف، بوكليه",
  "Round pouf: a soft upholstered drum with a deep central dimple and a rounded top edge, on a hidden base", "بوف مدور: درام منجد طري بتجويف عميق في النص وحرف فوق مدور، على قاعدة مخفية",
  {"fabric": SOFTF(BCL), "base": [PBK]}, LIV + BED, 1350, clr=C(0.3))
N("POF-RNG-CRV-055", "pouf", "pouf_ring", "Small dimpled pouf, taupe velvet", "بوف صغير بتجويف، قطيفة توب",
  "Small round pouf: the same dimpled drum at 55 cm in taupe velvet", "بوف مدور صغير: نفس الدرام بالتجويف 55 سم قطيفة توب",
  {"fabric": [TAUV, VIVR, VGR], "base": [PBK]}, LIV + BED, 950, {"R": 0.275, "H": 0.40, "hole": 0.07}, clr=C(0.3))
# ---------------------------------------------------------------- bedroom
BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
N("BED-WRP-CRV-180", "bed", "bed_wrap_rounded", "Wrap-around upholstered bed, oat boucle", "سرير منجد ملفوف، بوكليه شوفاني",
  "King bed (180 x 200 mattress): the upholstered headboard wraps forward round both head corners into thick rounded side rails, on a recessed plinth, oat boucle; shown made up",
  "سرير كينج (مرتبة 180 × 200): الضهر المنجد بيلف لقدام حوالين الركنتين ويكمل في جوانب تخينة مدورة، على قاعدة داخلة، بوكليه شوفاني؛ معروض بالمفارش",
  dict({"frame": SOFTF(BCLO), "base": [PBK, OAK]}, **BD), BED, 11800, clr=C(0.6, 0, 0.6, 0.6))
N("BED-WRP-CRV-160", "bed", "bed_wrap_rounded", "Wrap-around upholstered queen bed, sand", "سرير كوين منجد ملفوف، رملي",
  "Queen bed (160 x 200 mattress): the same wrap-round headboard and rounded rails in sand fabric; shown made up", "سرير كوين (مرتبة 160 × 200): نفس الضهر الملفوف والجوانب المدورة بقماش رملي؛ معروض بالمفارش",
  dict({"frame": SOFTF(SNDF), "base": [PBK, OAK]}, **BD), BED, 9800, {"mw": 1.60, "head_h": 1.00}, clr=C(0.6, 0, 0.6, 0.6))
N("NST-PIL-CRV-050", "nightstand", "nightstand_pill", "Pill-shaped nightstand, oak", "كومودينو شكل كبسولة، بلوط",
  "Nightstand: pill-shaped plan with rounded ends, two drawers with finger-pull grooves, solid top, recessed plinth", "كومودينو: شكل كبسولة بأطراف مدورة، درجين بمجرى للصوابع، سطح مصمت، قاعدة داخلة",
  {"body": [OAK, WAL, PWH], "top": [OAK, TRV, WAL], "base": [PBK, OAK]}, BED, 1650, clr=C(0.5))
N("NST-PIL-CRV-060", "nightstand", "nightstand_pill", "Wide pill nightstand, plaster white and travertine", "كومودينو كبسولة عريض، أبيض جبسي وترافرتين",
  "Wide nightstand 60 cm: the pill-shaped case in plaster-white lacquer with a travertine-look top", "كومودينو عريض 60 سم: نفس الكبسولة لاكيه أبيض جبسي بسطح شكل الترافرتين",
  {"body": [PWH, GRG], "top": [TRV, SWHT], "base": [PBK]}, BED, 1950, {"W": 0.60, "D": 0.40, "H": 0.52}, clr=C(0.5))
N("DRS-RND-CRV-140", "dresser", "dresser_rounded", "Rounded-end dresser, six drawers, oak", "تسريحة أدراج بأطراف مدورة، 6 أدراج، بلوط",
  "Dresser: a long case with fully rounded ends, two columns of three drawers with shadow-gap pulls, solid top, recessed plinth",
  "دولاب أدراج: علبة طويلة بأطراف مدورة بالكامل، عمودين في كل واحد 3 أدراج بمقابض فاصل ضل، سطح مصمت، قاعدة داخلة",
  {"body": [OAK, WAL, PWH], "top": [OAK, TRV, WAL], "base": [PBK, OAK]}, BED, 4600, clr=C(0.6))
N("DRS-RND-CRV-170", "dresser", "dresser_rounded", "Long rounded-end dresser, walnut", "دولاب أدراج طويل بأطراف مدورة، جوز",
  "Dresser 170 cm: the rounded-end case in walnut with eight drawers in two columns", "دولاب أدراج 170 سم: نفس العلبة بالأطراف المدورة جوز بـ8 أدراج في عمودين",
  {"body": [WAL, OAK], "top": [WAL, TRV], "base": [PBK]}, BED, 5600, {"W": 1.70, "H": 0.85, "n": 4}, clr=C(0.6))
# ---------------------------------------------------------------- tables / storage
N("CTB-OVT-CRV-130", "coffee_table", "coffee_oval_tiered", "Oval two-tier coffee table, oak", "ترابيزة قهوة بيضاوي دورين، بلوط",
  "Coffee table: an oval top over a smaller oval shelf, joined by a curved solid panel at each end", "ترابيزة قهوة: سطح بيضاوي فوق رف بيضاوي أصغر، مربوطين بلوح مقوس مصمت في كل طرف",
  {"top": [OAK, WAL, TRV], "base": [OAK, WAL, PBK]}, LIV, 2900, clr=C(0.45, 0.45, 0.45, 0.45))
N("CTB-OVT-CRV-110", "coffee_table", "coffee_oval_tiered", "Small oval two-tier coffee table, travertine-look", "ترابيزة قهوة بيضاوي دورين صغيرة، شكل الترافرتين",
  "Coffee table 110 cm: the oval two-tier form in travertine-look sintered stone", "ترابيزة قهوة 110 سم: نفس الشكل البيضاوي بدورين حجر ملبد شكل الترافرتين",
  {"top": [TRV, SWHT], "base": [TRV, SWHT]}, LIV, 3600, {"W": 1.10, "D": 0.65}, clr=C(0.45, 0.45, 0.45, 0.45))
N("STB-HRG-CRV-040", "side_table", "side_hourglass", "Hourglass side table, plaster", "ترابيزة جنب ساعة رملية، جبس",
  "Side table: a solid turned hourglass body with a flat round top and foot, in limewash plaster finish", "ترابيزة جنب: جسم مخروط مصمت شكل الساعة الرملية بسطح وقدم مدورين، تشطيب جبس جيري",
  {"body": [PLS, TRV, OAK, TERP]}, LIV + BED, 1150)
N("DTB-CNE-CRV-120", "dining_table", "table_cone_pedestal", "Round dining table on a cone pedestal, oak", "ترابيزة سفرة مدورة على قاعدة مخروط، بلوط",
  "Round dining table 120 cm for four to five: a thin oak top on a solid cone pedestal flaring to a wide foot", "ترابيزة سفرة مدورة 120 سم لـ4 أو 5: سطح بلوط رفيع على قاعدة مخروط مصمتة بتوسع لقدم عريضة",
  {"top": [OAK, WAL, TRV], "base": [OAK, PLS, WAL]}, DIN, 4800, clr=C(0.8, 0.8, 0.8, 0.8))
N("DTB-CNE-CRV-140", "dining_table", "table_cone_pedestal", "Large cone-pedestal dining table, travertine-look", "ترابيزة سفرة كبيرة على قاعدة مخروط، شكل الترافرتين",
  "Round dining table 140 cm for six: travertine-look top on a plaster-finish cone pedestal", "ترابيزة سفرة مدورة 140 سم لـ6: سطح شكل الترافرتين على قاعدة مخروط تشطيب جبس",
  {"top": [TRV, OAK], "base": [PLS, TRV]}, DIN, 6200, {"Dm": 1.40, "base_d": 0.58}, clr=C(0.8, 0.8, 0.8, 0.8))
N("CNS-DML-CRV-120", "console", "console_demilune", "Demilune console, oak", "كونسول نص دايرة، بلوط",
  "Console: a half-round top with a deep curved apron on a single curved panel leg following the front arc, flat to the wall",
  "كونسول: سطح نص دايرة بإطار مقوس عميق على رجل لوح واحدة مقوسة ماشية مع القوس القدامي، لازق في الحيطة",
  {"top": [OAK, WAL, TRV], "base": [OAK, WAL, PLS]}, ENT + LIV, 2600, clr=C(0.6))
N("SBD-CVX-CRV-180", "sideboard", "sideboard_convex", "Bow-front sideboard, three doors, oak", "بوفيه بواجهة مقوسة، 3 ضلف، بلوط",
  "Sideboard: a gently bowed front of three doors with vertical shadow gaps, flat back, thin top following the bow, recessed plinth",
  "بوفيه: واجهة مقوسة بسيط من 3 ضلف بفواصل ضل طولية، ضهر مسطح، سطح رفيع ماشي مع القوس، قاعدة داخلة",
  {"body": [OAK, WAL, PWH], "top": [OAK, TRV, WAL], "base": [PBK, OAK]}, DIN + LIV, 5200, clr=C(0.8))
N("TVU-PIL-CRV-200", "tv_unit", "media_pill_low", "Low pill-shaped media unit, oak", "وحدة تلفزيون واطية شكل كبسولة، بلوط",
  "Low media unit: pill-shaped plan with rounded ends, two centre flap doors and an open shelf in each rounded end, recessed plinth",
  "وحدة تلفزيون واطية: شكل كبسولة بأطراف مدورة، ضلفتين قلاب في النص ورف مفتوح في كل طرف مدور، قاعدة داخلة",
  {"body": [OAK, WAL, PWH], "base": [PBK, OAK]}, LIV, 3900, clr=C(0.9))
N("TVU-PIL-CRV-240", "tv_unit", "media_pill_low", "Long pill media unit, plaster white", "وحدة تلفزيون كبسولة طويلة، أبيض جبسي",
  "Low media unit 240 cm: the pill-shaped form in plaster-white lacquer", "وحدة تلفزيون واطية 240 سم: نفس الكبسولة لاكيه أبيض جبسي",
  {"body": [PWH, GRG, OAK], "base": [PBK]}, LIV, 4500, {"W": 2.40, "D": 0.44}, clr=C(0.9))
N("BKC-RNE-CRV-120", "bookcase", "bookcase_round_end", "Round-end open bookcase, oak", "مكتبة مفتوحة بأطراف مدورة، بلوط",
  "Bookcase: open shelving whose outer uprights are half-round ends, so every shelf is pill-shaped at the sides; solid back panel",
  "مكتبة: رفوف مفتوحة قوايمها الطرفية نص دايرة، فكل رف شكله كبسولة من الجنب؛ لوح ضهر مصمت",
  {"wood": [OAK, WAL, PWH], "back": [OAK, PWH, GRG]}, LIV + OFF, 3400, clr=C(0.6))
N("DSK-PIL-CRV-140", "desk", "desk_pill", "Pill-top desk, oak", "مكتب سطح كبسولة، بلوط",
  "Desk: a pill-shaped top with a slim drawer box under it, on two rounded solid panel legs set in from the ends", "مكتب: سطح كبسولة ودرج رفيع تحته، على رجلين لوح مصمتين بأحرف مدورة داخلين عن الأطراف",
  {"top": [OAK, WAL, PWH], "base": [OAK, WAL, PWH]}, OFF + BED, 2700, clr=C(0.8))
# ---------------------------------------------------------------- lighting
N("FLP-GLB-CRV-155", "floor_lamp", "floor_lamp_globe_stem", "Opal globe floor lamp, travertine base", "لامبدير كورة أوبال، قاعدة ترافرتين",
  "Floor lamp: a large opal glass globe on a slim straight brass stem and a heavy round travertine-look base, E27", "لامبدير: كورة زجاج أوبال كبيرة على ساق نحاس رفيعة مستقيمة وقاعدة مدورة تقيلة شكل الترافرتين، E27",
  {"glass": [GOP], "metal": [BRS, MBK], "base": [TRV, SBLK, OAK]}, LIV + BED, 1550)
N("PND-MSH-CRV-045", "pendant", "pendant_mushroom", "Opal mushroom pendant", "نجفة مشروم أوبال",
  "Pendant: a wide shallow opal glass mushroom cap over a smaller opal diffuser dome, on a white cord, E27", "نجفة: غطا مشروم زجاج أوبال عريض واطي فوق قبة أوبال أصغر، على سلك أبيض، E27",
  {"glass": [GOP], "base": [PWH, BRS], "metal": [BRS, PWH]}, DIN + LIV + BED, 1150)
N("PND-MSH-CRV-060", "pendant", "pendant_mushroom", "Large opal mushroom pendant", "نجفة مشروم أوبال كبيرة",
  "Pendant: the opal mushroom form at 60 cm for a dining table", "نجفة: نفس المشروم الأوبال 60 سم لترابيزة السفرة",
  {"glass": [GOP], "base": [PWH, BRS], "metal": [BRS, PWH]}, DIN + LIV, 1550, {"Dm": 0.60, "H": 0.30})
N("WSC-GLB-CRV-016", "wall_sconce", "sconce_globe_plate", "Globe wall light on a round plate", "أبليك كورة على قاعدة مدورة",
  "Wall light: an opal glass globe held off a round brass back plate by a short arm, E14", "أبليك: كورة زجاج أوبال بعيدة عن قاعدة نحاس مدورة بدراع قصير، E14",
  {"glass": [GOP], "metal": [BRS, PWH, MBK]}, BED + LIV + ENT, 520)
N("TLP-PBL-CRV-042", "table_lamp", "table_lamp_pebble", "Pebble ceramic table lamp, pleated shade", "أباجورة سيراميك شكل زلطة، شيد مكسر",
  "Table lamp: a smooth flattened pebble-shaped ceramic base with a pleated linen drum shade, E27", "أباجورة: قاعدة سيراميك ناعمة شكل زلطة مفلطحة وشيد كتان مكسر أسطواني، E27",
  {"base": [CER, TERP, PLS], "shade": [LIN, OAT], "metal": [BRS, MBK]}, BED + LIV, 690)
# ---------------------------------------------------------------- decor / textiles
N("MIR-DBL-CRV-080", "mirror", "mirror_double_circle", "Double-circle wall mirror, oak frame", "مراية حيطة دايرتين، برواز بلوط",
  "Wall mirror: two overlapping circles of different sizes in one slim continuous oak frame", "مراية حيطة: دايرتين متداخلتين بمقاسات مختلفة في برواز بلوط رفيع واحد",
  {"frame": [OAK, BRS, PWH, WAL], "glass": [MIR]}, ENT + BED + LIV, 1250)
N("VAS-BUB-CRV-030", "vase", "vases_bubble", "Bubble vase set of three, matt ceramic", "طقم 3 فازات فقاعات، سيراميك مطفي",
  "Vase set: three bubble vases of stacked soft spheres in matt ceramic, three heights", "طقم فازات: 3 فازات من كور ناعمة فوق بعض سيراميك مطفي، 3 ارتفاعات",
  {"ceramic": [CER, TERP, PLS, GRG]}, LIV + BED + DIN, 420)
N("SCU-RNG-CRV-036", "sculpture", "sculpture_ring_base", "Ring sculpture on a block base", "مجسم حلقة على قاعدة بلوك",
  "Sculpture: a thick soft-section ring standing in a slot in a block base, oak ring on a travertine-look base", "مجسم: حلقة تخينة بأحرف ناعمة واقفة في مجرى في قاعدة بلوك، حلقة بلوط على قاعدة شكل الترافرتين",
  {"ring": [OAK, PLS, BRS, WAL], "base": [TRV, SBLK, OAK]}, LIV + OFF, 380)
N("RUG-RRB-CRV-200", "rug", "rug_rounded_border", "Rounded-corner rug with carved border, oat", "سجادة أركانها مدورة ببرواز محفور، شوفاني",
  "Rug 200 x 300 cm: a rounded-corner rectangle with a carved low-pile border band inset from the edge, oat wool-look pile",
  "سجادة 200 × 300 سم: مستطيل أركانه مدورة ببرواز وبر واطي محفور داخل عن الحرف، وبر شكل الصوف شوفاني",
  {"field": [OAT, STN, BCL, SNDF], "border": [STN, OAT, CHF]}, LIV + BED, 3200)
N("RUG-RRB-CRV-160", "rug", "rug_rounded_border", "Small rounded-corner bordered rug, sand", "سجادة صغيرة أركانها مدورة ببرواز، رملي",
  "Rug 160 x 230 cm: the rounded-corner carved-border design in sand and stone", "سجادة 160 × 230 سم: نفس التصميم بالأركان المدورة والبرواز المحفور رملي وحجري",
  {"field": [SNDF, OAT], "border": [STN, OAT]}, BED + LIV, 2100, {"W": 1.60, "L": 2.30, "r": 0.20})

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "38-contemporary-a", "items": items}, open(os.path.join(HERE, "batch_38_contemporary_a.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
