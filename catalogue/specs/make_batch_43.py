"""Writes batch_43_contemporary_f.json: 40 contemporary pieces (living, bedroom, dining, office,
lighting, textiles, decor). 20 new builders in tools/procedural/contemp_b43.py and 20 second sizes or
finishes of them. Run: python3 -I catalogue/specs/make_batch_43.py. All prices are estimates (price_est)."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b43"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
SEC.update({"sofa": "furniture", "pouf": "furniture", "ottoman": "furniture", "chair": "furniture", "wall_desk": "furniture",
            "cabinet": "furniture", "console": "furniture", "bookcase": "furniture", "wall_art": "decor"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
SEC.update({"daybed": "furniture", "storage_unit": "furniture", "wall_sconce": "lighting", "throw_cushion": "textiles",
            "wall_nightstand": "furniture", "sideboard": "furniture"})
# ---------------------------------------------------------------- living
N("SOF-CMD-CRV-300", "sofa", "sofa_curved_modular", "Curved modular sofa, three modules, oat boucle", "كنبة مقوسة موديولار 3 قطع، بوكليه شوفاني",
  "Curved modular sofa: three soft seat modules on a gentle arc, each with its own curved back, on a recessed dark plinth; modules can be used apart",
  "كنبة مقوسة موديولار: 3 قطع قعدة طرية على قوس هادي كل واحدة بضهرها المقوس، على قاعدة غامقة داخلة؛ القطع ينفع تتفصل",
  {"fabric": SOFTF(BCLO), "base": [PBK, OAK]}, LIV + MAJ, 13500, clr=C(0.9), seats=4, seat_h=0.42)
N("SOF-CMD-CRV-400", "sofa", "sofa_curved_modular", "Large curved modular sofa, four modules, sand", "كنبة مقوسة موديولار كبيرة 4 قطع، رملي",
  "Curved modular sofa: four modules on a wider arc in sand linen for a large living room or majlis",
  "كنبة مقوسة موديولار: 4 قطع على قوس أوسع كتان رملي لليفنج أو مجلس كبير",
  {"fabric": SOFTF(SNDF), "base": [PBK, OAK]}, LIV + MAJ, 17500, {"R": 2.00, "n": 4, "span": 110}, clr=C(0.9), seats=5, seat_h=0.42)
N("SOF-CMD-CRV-220", "sofa", "sofa_curved_modular", "Curved two-module sofa, taupe velvet", "كنبة مقوسة قطعتين، قطيفة توب",
  "Curved modular sofa: two modules on a tight arc in taupe velvet",
  "كنبة مقوسة موديولار: قطعتين على قوس ضيق قطيفة توب",
  {"fabric": [TAUV, VIVR, VGR], "base": [PBK]}, LIV + BED, 9800, {"R": 1.30, "n": 2, "span": 90}, clr=C(0.9), seats=2, seat_h=0.42)
N("ARM-HSH-CRV-086", "armchair", "armchair_horseshoe_low", "Low horseshoe lounge chair, oat", "كرسي استرخاء واطي حدوة، شوفاني",
  "Lounge chair: back and arms in one rounded horseshoe of equal height around a deep loose seat cushion, on a recessed oak plinth",
  "كرسي استرخاء: الضهر والمساند حدوة واحدة مدورة بنفس الارتفاع حوالين مخدة قعدة عميقة، على قاعدة بلوط داخلة",
  {"fabric": SOFTF(OAT), "cushion": SOFTF(OAT), "base": [OAK, WAL, PBK]}, LIV + MAJ, 3800, clr=C(0.7), seats=1, seat_h=0.40)
N("ARM-HSH-CRV-092", "armchair", "armchair_horseshoe_low", "Wide horseshoe lounge chair, ivory boucle", "كرسي استرخاء حدوة عريض، بوكليه أوف وايت",
  "Lounge chair 92 cm: the horseshoe design in ivory boucle on walnut", "كرسي استرخاء 92 سم: نفس تصميم الحدوة بوكليه أوف وايت على جوز",
  {"fabric": SOFTF(BCL), "cushion": SOFTF(BCL), "base": [WAL, OAK]}, LIV + BED, 4200, {"W": 0.92, "D": 0.86}, clr=C(0.7), seats=1, seat_h=0.40)
N("DBD-BOL-CRV-190", "daybed", "daybed_bolster", "Upholstered pill daybed with bolster, oat", "شيزلونج كبسولة منجد بمسند مدور، شوفاني",
  "Daybed: an upholstered pill-shaped top on a slim recessed oak plinth with one round bolster at the end",
  "شيزلونج: سطح منجد شكل كبسولة على قاعدة بلوط رفيعة داخلة بمسند مدور واحد عند الطرف",
  {"fabric": SOFTF(OAT), "cushion": SOFTF(SNDF), "wood": [OAK, WAL]}, LIV + BED + MAJ, 4900, clr=C(0.7), seats=2, seat_h=0.42)
N("DBD-BOL-CRV-170", "daybed", "daybed_bolster", "Compact daybed, sage boucle", "شيزلونج صغير، بوكليه مريمية",
  "Daybed 170 cm: the pill daybed in sage boucle with an oat bolster", "شيزلونج 170 سم: نفس الشيزلونج الكبسولة بوكليه مريمية بمسند شوفاني",
  {"fabric": SOFTF(BCLS), "cushion": SOFTF(BCLO), "wood": [OAK]}, BED + LIV, 4300, {"W": 1.70, "D": 0.75}, clr=C(0.7), seats=2, seat_h=0.42)
N("CTB-PNS-CRV-110", "coffee_table", "coffee_pebble_nesting", "Pebble nesting coffee tables, oak", "ترابيزات قهوة حصاية متداخلة، بلوط",
  "Nesting coffee tables: a large pebble-shaped top and a smaller one 7 cm lower tucked under its edge, each on a solid recessed base",
  "ترابيزات قهوة متداخلة: سطح كبير شكل حصاية وسطح أصغر أوطى 7 سم داخل تحت طرفه، كل واحد على قاعدة مصمتة داخلة",
  {"top": [OAK, WAL, TRV], "base": [OAK, PLS, PBK]}, LIV + MAJ, 3600, clr=C(0.5, 0.5, 0.5, 0.5))
N("CTB-PNS-CRV-130", "coffee_table", "coffee_pebble_nesting", "Large pebble nesting tables, travertine", "ترابيزات حصاية متداخلة كبيرة، ترافرتين",
  "Nesting coffee tables 130 cm: the pebble pair with travertine tops on plaster bases", "ترابيزات قهوة متداخلة 130 سم: نفس الزوج الحصاية بأسطح ترافرتين على قواعد جبس",
  {"top": [TRV, OAK], "base": [PLS, OAK]}, LIV + MAJ, 4800, {"W": 1.30, "D": 0.80}, clr=C(0.5, 0.5, 0.5, 0.5))
N("STB-MSH-CRV-042", "side_table", "side_mushroom_wood", "Turned mushroom side table, oak", "ترابيزة جنب مشروم مخروطة، بلوط",
  "Side table: one turned mushroom form, a soft domed round top over a slim waisted stem and a round foot",
  "ترابيزة جنب: شكل مشروم مخروط قطعة واحدة، سطح مدور مقبب طري فوق ساق رفيعة بوسط ضيق وقاعدة مدورة",
  {"wood": [OAK, WAL, PLS]}, LIV + BED, 1150, clr=C(0.3))
N("STB-MSH-CRV-036", "side_table", "side_mushroom_wood", "Small mushroom side table, walnut", "ترابيزة جنب مشروم صغيرة، جوز",
  "Side table 36 cm: the mushroom form in walnut", "ترابيزة جنب 36 سم: نفس شكل المشروم جوز",
  {"wood": [WAL, OAK]}, LIV + BED, 980, {"Dm": 0.36, "H": 0.44}, clr=C(0.3))
N("CUS-LMB-CRV-060", "throw_cushion", "cushions_lumbar_set", "Lumbar and square cushion set, oat and sand", "طقم خدديات لومبار ومربعة، شوفاني ورملي",
  "Cushion set: one long lumbar cushion leaning in front of two 50 cm square cushions, plain woven fabrics with piped edges",
  "طقم خدديات: خدادية لومبار طويلة مسنودة قدام خدديتين مربعين 50 سم، أقمشة منسوجة سادة بحواف بايبينج",
  {"cushion_a": [OAT, BCLO, SNDF], "cushion_b": [RSTF, SNDF, TAUV]}, LIV + BED + MAJ, 520, clr=C(0.1))
N("CUS-LMB-CRV-061", "throw_cushion", "cushions_lumbar_set", "Lumbar cushion set, sage and ivory", "طقم خدديات لومبار، مريمية وأوف وايت",
  "Cushion set: the lumbar set with ivory boucle squares and a sage lumbar", "طقم خدديات: نفس الطقم بمربعات بوكليه أوف وايت ولومبار مريمية",
  {"cushion_a": [BCL, OAT], "cushion_b": [SGE, BCLS]}, LIV + BED, 540, clr=C(0.1))
N("RUG-WVY-CRV-240", "rug", "rug_wavy_edge", "Wavy-edge two-tone rug, 240 x 170", "سجادة بحرف مموج لونين، 240 × 170",
  "Rug: a soft wavy outline with a slightly lower inner panel in a second tone, hand-tufted wool", "سجادة: حرف مموج طري ولوح داخلي أوطى شوية بلون تاني، صوف تافتد يدوي",
  {"rug": [OAT, SNDF, STN], "inner": [SNDF, OAT, TAUV]}, LIV + BED, 3200, clr=C(0.0))
N("RUG-WVY-CRV-300", "rug", "rug_wavy_edge", "Large wavy-edge rug, 300 x 220, sage", "سجادة كبيرة بحرف مموج، 300 × 220، مريمية",
  "Rug 300 x 220 cm: the wavy two-tone rug in ivory and sage", "سجادة 300 × 220 سم: نفس السجادة المموجة أوف وايت ومريمية",
  {"rug": [OAT, STN], "inner": [SGE, SNDF]}, LIV + MAJ, 4900, {"W": 3.00, "D": 2.20}, clr=C(0.0))
# ---------------------------------------------------------------- dining
N("DTB-TRP-CRV-120", "dining_table", "dining_round_trumpet", "Round trumpet-base dining table, oak", "ترابيزة سفرة مدورة بقاعدة بوق، بلوط",
  "Dining table for 4-5: a round oak top on a single flared trumpet pedestal with a wide round foot",
  "ترابيزة سفرة لـ4-5: سطح بلوط مدور على قاعدة واحدة شكل بوق مفرود بقدم مدور عريض",
  {"top": [OAK, WAL, TRV], "base": [OAK, PLS, PBK]}, DIN, 4200, clr=C(0.9, 0.9, 0.9, 0.9), seats=5)
N("DTB-TRP-CRV-130", "dining_table", "dining_round_trumpet", "Round trumpet-base dining table, travertine", "ترابيزة سفرة مدورة بقاعدة بوق، ترافرتين",
  "Dining table for 5-6: the 130 cm round top in travertine on a limewash plaster trumpet base",
  "ترابيزة سفرة لـ5-6: سطح مدور 130 سم ترافرتين على قاعدة بوق جبس جيري",
  {"top": [TRV, OAK], "base": [PLS, OAK]}, DIN, 6200, {"Dm": 1.30}, clr=C(0.9, 0.9, 0.9, 0.9), seats=6)
N("DCH-TUB-CRV-056", "dining_chair", "dining_tub_chair", "Upholstered tub dining armchair, oat", "كرسي سفرة بمساند تب منجد، شوفاني",
  "Dining armchair: a low upholstered tub whose back curves round into short arms, on four slim round oak legs",
  "كرسي سفرة بمساند: تب منجد واطي ضهره بيلف لمساند قصيرة، على 4 رجول بلوط مدورة رفيعة",
  {"fabric": SOFTF(OAT), "wood": [OAK, WAL]}, DIN + OFF, 1650, clr=C(0.6), seats=1, seat_h=0.47)
N("DCH-TUB-CRV-059", "dining_chair", "dining_tub_chair", "Tub dining armchair, taupe velvet and walnut", "كرسي سفرة تب، قطيفة توب وجوز",
  "Dining armchair: the tub design in taupe velvet on walnut legs", "كرسي سفرة: نفس تصميم التب قطيفة توب على رجول جوز",
  {"fabric": [TAUV, VIVR, VGR], "wood": [WAL, OAK]}, DIN, 1750, {"W": 0.58, "D": 0.57}, clr=C(0.6), seats=1, seat_h=0.47)
N("DCH-TUB-CRV-055", "dining_chair", "dining_tub_chair", "Tub dining armchair, sage boucle", "كرسي سفرة تب، بوكليه مريمية",
  "Dining armchair: the tub design in sage boucle on oak legs", "كرسي سفرة: نفس تصميم التب بوكليه مريمية على رجول بلوط",
  {"fabric": SOFTF(BCLS), "wood": [OAK]}, DIN + BED, 1700, {"W": 0.55, "D": 0.55}, clr=C(0.6), seats=1, seat_h=0.47)
N("SBD-ARC-CRV-180", "sideboard", "sideboard_arched_relief", "Sideboard with arched door panels, plaster", "بوفيه بأبواب عليها أقواس بارزة، جبس",
  "Sideboard: a rounded-corner case with four push-open doors each carrying a raised round-arched panel, on a recessed plinth",
  "بوفيه: علبة بأركان مدورة بـ4 أبواب بتتفتح بالضغط كل باب عليه لوح قوس بارز، على قاعدة داخلة",
  {"body": [PLS, OAK, PWH], "relief": [PLS, OAK, PWH], "base": [OAK, PBK]}, DIN + LIV, 6900, clr=C(0.7))
N("SBD-ARC-CRV-150", "sideboard", "sideboard_arched_relief", "Arched-panel sideboard, oak, three doors", "بوفيه بأقواس بارزة، بلوط، 3 أبواب",
  "Sideboard 150 cm: the arched-panel design in oak with three doors", "بوفيه 150 سم: نفس تصميم الأقواس البارزة بلوط بـ3 أبواب",
  {"body": [OAK, WAL], "relief": [OAK, WAL], "base": [PBK]}, DIN + LIV + ENT, 5900, {"W": 1.50, "n": 3}, clr=C(0.7))
N("CNS-ARL-CRV-130", "console", "console_arch_legs", "Console on arched panel legs, oak", "كونسول على رجول ألواح بفتحات قوس، بلوط",
  "Console: a thick rounded-corner top on two solid panel legs each pierced by a round-topped arch opening",
  "كونسول: سطح تخين بأركان مدورة على رجلين ألواح مصمتة كل واحدة فيها فتحة قوس",
  {"top": [OAK, TRV, WAL], "legs": [OAK, PLS, WAL]}, ENT + LIV, 3300, clr=C(0.5))
N("CNS-ARL-CRV-110", "console", "console_arch_legs", "Arched-leg console, plaster and travertine", "كونسول برجول أقواس، جبس وترافرتين",
  "Console 110 cm: the arched-leg design with a travertine top on plaster legs", "كونسول 110 سم: نفس تصميم رجول الأقواس بسطح ترافرتين على رجول جبس",
  {"top": [TRV, OAK], "legs": [PLS, OAK]}, ENT + DIN, 3600, {"W": 1.10}, clr=C(0.5))
# ---------------------------------------------------------------- bedroom
N("BED-ARH-CRV-180", "bed", "bed_arched_headboard", "Bed with tall arched upholstered headboard, oat", "سرير بضهر منجد عالي مقوس، شوفاني",
  "King bed (180 x 200 mattress): a tall upholstered headboard with a full round-arched top on a slim upholstered frame with low round oak feet; shown made up",
  "سرير كينج (مرتبة 180 × 200): ضهر منجد عالي فوقه قوس دايري كامل على فريم منجد رفيع برجول بلوط مدورة واطية؛ معروض بالمفارش",
  dict({"frame": SOFTF(OAT), "wood": [OAK, WAL]}, **BD), BED, 8400, clr=C(0.6, 0, 0.6, 0.6))
N("BED-ARH-CRV-160", "bed", "bed_arched_headboard", "Queen bed with arched headboard, sage boucle", "سرير كوين بضهر مقوس، بوكليه مريمية",
  "Queen bed (160 x 200 mattress): the arched-headboard design in sage boucle; shown made up", "سرير كوين (مرتبة 160 × 200): نفس تصميم الضهر المقوس بوكليه مريمية؛ معروض بالمفارش",
  dict({"frame": SOFTF(BCLS), "wood": [OAK]}, **BD), BED, 7300, {"mw": 1.60, "head_h": 1.30}, clr=C(0.6, 0, 0.6, 0.6))
N("NSW-PIL-CRV-048", "wall_nightstand", "nightstand_wall_pill", "Wall-hung pill nightstand, oak", "كومودينو معلق شكل كبسولة، بلوط",
  "Wall-hung nightstand: a pill-plan drawer box with a shadow-gap pull, its top at 66 cm", "كومودينو معلق: علبة درج شكل كبسولة بمقبض فاصل ضل، سطحها على 66 سم",
  {"body": [OAK, WAL, PWH, PLS]}, BED, 850, clr=C(0.5))
N("NSW-PIL-CRV-060", "wall_nightstand", "nightstand_wall_pill", "Wide wall-hung pill nightstand, walnut", "كومودينو معلق كبسولة عريض، جوز",
  "Wall-hung nightstand 60 cm: the pill drawer in walnut", "كومودينو معلق 60 سم: نفس الدرج الكبسولة جوز",
  {"body": [WAL, OAK]}, BED, 980, {"W": 0.60, "D": 0.35}, clr=C(0.5))
N("WRD-RED-CRV-150", "wardrobe", "wardrobe_reeded", "Reeded three-door wardrobe, oak", "دولاب 3 أبواب مضلع رفيع، بلوط",
  "Wardrobe: three tall doors cut with fine vertical reeds, a plain top band, slim pulls in the door seams and a recessed plinth",
  "دولاب: 3 أبواب طويلة مضلعة طولي رفيع، شريط فوق سادة، مقابض رفيعة عند فواصل الأبواب وقاعدة داخلة",
  {"body": [OAK, WAL, PWH], "door": [OAK, WAL, PWH], "handle": [BRS, OAK, MBK], "base": [PBK, OAK]}, BED, 9800, clr=C(0.9))
N("WRD-RED-CRV-200", "wardrobe", "wardrobe_reeded", "Reeded four-door wardrobe, white", "دولاب 4 أبواب مضلع، أبيض",
  "Wardrobe 200 cm: the reeded design with four doors in white lacquer and oak pulls", "دولاب 200 سم: نفس التصميم المضلع بـ4 أبواب لاكيه أبيض ومقابض بلوط",
  {"body": [PWH, OAK], "door": [PWH, OAK], "handle": [OAK, BRS], "base": [OAK, PBK]}, BED + KIDS, 12400, {"W": 2.00, "n": 4}, clr=C(0.9))
# ---------------------------------------------------------------- office
N("OST-RND-CRV-160", "storage_unit", "office_storage_rounded", "Rounded-end office storage with niches, oak", "وحدة تخزين مكتب بأطراف مدورة ونيشات، بلوط",
  "Office storage: a low rounded-end case with two doors in the middle and an open rounded niche at each end, on a recessed plinth",
  "وحدة تخزين مكتب: علبة واطية بأطراف مدورة ببابين في النص ونيشة مفتوحة مدورة عند كل طرف، على قاعدة داخلة",
  {"body": [OAK, WAL, PWH], "door": [OAK, WAL, PLS], "base": [PBK, OAK]}, OFF + LIV, 4700, clr=C(0.7))
N("OST-RND-CRV-200", "storage_unit", "office_storage_rounded", "Long rounded office storage, walnut", "وحدة تخزين مكتب طويلة مدورة، جوز",
  "Office storage 200 cm: the rounded-end design in walnut", "وحدة تخزين مكتب 200 سم: نفس التصميم بالأطراف المدورة جوز",
  {"body": [WAL, OAK], "door": [WAL, OAK], "base": [PBK]}, OFF + LIV + DIN, 5600, {"W": 2.00}, clr=C(0.7))
# ---------------------------------------------------------------- lighting / decor
N("FLP-COL-CRV-150", "floor_lamp", "floor_lamp_column", "Linen column floor lamp, oak foot", "أباجورة أرضي عمود كتان، قاعدة بلوط",
  "Floor lamp: a tall linen column shade from 25 cm to the top on a round oak foot; the whole column glows",
  "أباجورة أرضي: شيد كتان عمود طويل من 25 سم لفوق على قاعدة بلوط مدورة؛ العمود كله بينور",
  {"shade": [LIN, PAP, OAT], "wood": [OAK, WAL, PBK]}, LIV + BED + MAJ, 1450, clr=C(0.3))
N("FLP-COL-CRV-120", "floor_lamp", "floor_lamp_column", "Short paper column floor lamp", "أباجورة أرضي عمود ورق قصيرة",
  "Floor lamp 120 cm: the column lamp with a rice-paper shade on a black foot", "أباجورة أرضي 120 سم: نفس العمود بشيد ورق أرز على قاعدة سودا",
  {"shade": [PAP, LIN], "wood": [PBK, OAK]}, BED + LIV, 1150, {"H": 1.20, "Dm": 0.26}, clr=C(0.3))
N("PND-GCS-CRV-050", "pendant", "pendant_globe_cascade", "Opal globe cascade pendant, brass", "نجفة كور أوبال متدرجة، نحاسي",
  "Pendant cluster: five opal glass globes of mixed sizes hung at stepped drops from one round brushed-brass canopy, for stairwells and double-height spaces",
  "نجفة عنقودية: 5 كور زجاج أوبال بأحجام مختلفة متعلقة على ارتفاعات متدرجة من سقفية نحاس مطفي مدورة واحدة، للسلالم والأسقف العالية",
  {"glass": [GOP], "metal": [BRS, MBK]}, ENT + DIN + LIV, 4200, clr=C(0.4))
N("PND-GCS-CRV-035", "pendant", "pendant_globe_cascade", "Three-globe cascade pendant, black", "نجفة 3 كور أوبال متدرجة، أسود",
  "Pendant cluster: three opal globes at stepped drops from a matt black canopy, over a nightstand or side table",
  "نجفة عنقودية: 3 كور أوبال على ارتفاعات متدرجة من سقفية سودا مطفي، فوق كومودينو أو ترابيزة جنب",
  {"glass": [GOP], "metal": [MBK, BRS]}, BED + LIV, 2400, {"n": 3, "Dm": 0.35, "drop": 0.8}, clr=C(0.3))
N("WSC-PLS-CRV-031", "wall_sconce", "sconce_plaster_shell", "Plaster half-bowl wall up-light", "أبليك حيطة نص طبق جبس لفوق",
  "Wall up-light: a half-round limewash plaster bowl open at the top on a small back plate, fixed at 1.8 m",
  "أبليك حيطة: طبق جبس جيري نص دايرة مفتوح لفوق على قرص ضهر صغير، بيتركب على 1.8 م",
  {"plaster": [PLS, PWH, TERP], "metal": [BRS, MBK]}, LIV + BED + ENT + MAJ, 680, clr=C(0.2))
N("MIR-ARO-CRV-070", "mirror", "mirror_arch_oak", "Arched mirror, thick oak frame", "مراية مقوسة ببرواز بلوط تخين",
  "Wall mirror: a round-arched mirror 70 x 120 cm in a thick rounded oak frame", "مراية حيطة: مراية مقوسة 70 × 120 سم في برواز بلوط تخين مدور",
  {"frame": [OAK, WAL, PLS], "glass": [MIR]}, ENT + BED + BTH, 1350, clr=C(0.3))
N("MIR-ARO-CRV-090", "mirror", "mirror_arch_oak", "Large arched mirror, walnut frame", "مراية مقوسة كبيرة، برواز جوز",
  "Wall mirror 90 x 160 cm: the arched mirror in a walnut frame", "مراية حيطة 90 × 160 سم: نفس المراية المقوسة ببرواز جوز",
  {"frame": [WAL, OAK], "glass": [MIR]}, ENT + LIV + DIN, 1850, {"W": 0.90, "H": 1.60}, clr=C(0.3))
N("SCU-ARP-CRV-034", "sculpture", "sculpture_arcs_pair", "Interlocked stone arcs sculpture, travertine", "منحوتة قوسين حجر متشابكين، ترافرتين",
  "Sculpture: two thick travertine half-rings standing interlocked at right angles on a square plinth", "منحوتة: نصين دايرة ترافرتين تخان واقفين متشابكين بزاوية قايمة على قاعدة مربعة",
  {"stone": [TRV, PLS], "base": [PBK, OAK]}, LIV + ENT + OFF, 780, clr=C(0.1))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "43-contemporary-f", "items": items}, open(os.path.join(HERE, "batch_43_contemporary_f.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
