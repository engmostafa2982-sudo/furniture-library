"""Writes batch_39_contemporary_b.json: 40 contemporary pieces. 21 new builders in
tools/procedural/contemp_b39.py; 12 new sizes/finishes of the batch 10 warm-living builders
(curved and modular sofas, shell chair, plinth and mushroom tables, arch cabinet, pill console,
pleated lamp, bowl pendant); 7 second sizes or finishes of the new builders.
Run: python3 -I catalogue/specs/make_batch_39.py. All prices are estimates (price_est)."""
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

SEC.update({"sofa": "furniture", "armchair": "furniture", "dining_chair": "furniture", "bench": "furniture", "pouf": "furniture", "stool": "furniture",
            "coffee_table": "furniture", "side_table": "furniture", "dining_table": "furniture", "console": "furniture", "cabinet": "furniture",
            "desk": "furniture", "wardrobe": "furniture", "coat_stand": "furniture", "vanity": "sanitary",
            "floor_lamp": "lighting", "pendant": "lighting", "wall_sconce": "lighting",
            "mirror": "decor", "bowl": "decor", "throw_cushion": "textiles"})
CTM = ["warm_contemporary", "modern"]
OAKL, PLS, BCLO, BCLS, SNDF, TAUV = "MAT-WOD-OAK-049", "MAT-PLS-LIM-001", "MAT-BCL-OAT-001", "MAT-BCL-SGE-001", "MAT-FAB-SND-066", "MAT-FAB-TAU-084"
TERP, RSTF, STNS = "MAT-PNT-TER-001", "MAT-FAB-RST-066", "MAT-STN-SND-001"
SOFTF = lambda first: [first] + [m for m in (BCLO, OAT, SNDF, STN, BCL, TAUV, CHF) if m != first][:4]

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b39"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)
W = lambda *a, **k: N(*a, mod="warm_living", **k)

# ---------------------------------------------------------------- seating (new)
N("ARM-CRO-CRV-074", "armchair", "lounge_curved_oak", "Curved oak-frame lounge chair, oat", "كرسي لاونج بفريم بلوط مقوس، شوفاني",
  "Lounge chair: two solid oak side frames each in one continuous curve from front foot into the arm, deep seat and tilted back cushion, oat fabric",
  "كرسي لاونج: جنبين بلوط مصمت كل واحد قوس واحد من الرجل القدامية للمسند، قعدة عميقة وخدادية ضهر مايلة، قماش شوفاني",
  {"wood": [OAK, WAL, SMK], "fabric": SOFTF(OAT)}, LIV + BED, 3400, clr=C(0.6), seats=1, seat_h=0.38)
N("ARM-CRO-CRV-078", "armchair", "lounge_curved_oak", "Wide curved-frame lounge chair, walnut and boucle", "كرسي لاونج عريض بفريم مقوس، جوز وبوكليه",
  "Lounge chair: the curved side-frame design at 78 cm in walnut with ivory boucle cushions", "كرسي لاونج: نفس تصميم الجناب المقوسة 78 سم جوز بخداديات بوكليه أوف وايت",
  {"wood": [WAL, OAK], "fabric": SOFTF(BCL)}, LIV, 3900, {"W": 0.78, "D": 0.82}, clr=C(0.6), seats=1, seat_h=0.38)
N("SOF-SWP-CRV-220", "sofa", "sofa_bench_curved_back", "Sweep-back sofa, soft squircle plan, sand", "كنبة بضهر نازل في المساند، شكل مربع ناعم، رملي",
  "Three-seat sofa: a soft squircle-plan base and seat with a low back whose top edge sweeps down in one curve into the arms, recessed plinth, sand fabric",
  "كنبة 3 مقاعد: قاعدة وقعدة بشكل مربع ناعم الأركان وضهر واطي حرفه فوق نازل في قوس واحد للمساند، قاعدة داخلة، قماش رملي",
  {"fabric": SOFTF(SNDF), "cushion": SOFTF(SNDF), "base": [OAK, PBK]}, LIV, 7400, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-SWP-CRV-260", "sofa", "sofa_bench_curved_back", "Large sweep-back sofa, oat boucle", "كنبة كبيرة بضهر نازل في المساند، بوكليه شوفاني",
  "Four-seat sofa 2.6 m: the sweep-back squircle design in oat boucle", "كنبة 4 مقاعد 2.6 متر: نفس تصميم الضهر النازل بوكليه شوفاني",
  {"fabric": SOFTF(BCLO), "cushion": SOFTF(BCLO), "base": [OAK, PBK]}, LIV + MAJ, 8800, {"W": 2.60, "D": 0.98}, clr=C(0.9), seats=4, seat_h=0.42)
N("BEN-PIL-CRV-160", "bench", "dining_bench_rounded", "Pill-shaped dining bench, oak", "بنش سفرة شكل كبسولة، بلوط",
  "Dining bench: a pill-shaped solid oak seat on two rounded panel legs set in from the ends", "بنش سفرة: قعدة بلوط مصمت شكل كبسولة على رجلين لوح بأحرف مدورة داخلين عن الأطراف",
  {"top": [OAK, WAL, SMK], "base": [OAK, WAL, SMK]}, DIN + ENT, 1650, clr=C(0.5), seats=3, seat_h=0.46)
N("DCH-SHL-CRV-054", "dining_chair", "chair_soft_shell", "Soft-shell dining chair on oak legs, oat", "كرسي سفرة صدفة ناعمة على رجول بلوط، شوفاني",
  "Dining chair: one upholstered shell forming seat, rounded back and short arms, on four slim tapered oak legs, oat fabric",
  "كرسي سفرة: صدفة منجدة واحدة بتعمل القعدة والضهر المدور ومساند قصيرة، على 4 رجول بلوط رفيعة مسلوبة، قماش شوفاني",
  {"fabric": SOFTF(OAT), "wood": [OAK, WAL, SMK]}, DIN + OFF, 1350, clr=C(0.5), seats=1, seat_h=0.47)
N("DCH-SHL-CRV-056", "dining_chair", "chair_soft_shell", "Soft-shell dining chair, taupe velvet, walnut legs", "كرسي سفرة صدفة ناعمة، قطيفة توب، رجول جوز",
  "Dining chair: the soft upholstered shell in taupe velvet on walnut legs", "كرسي سفرة: نفس الصدفة المنجدة قطيفة توب على رجول جوز",
  {"fabric": [TAUV, VIVR, VGR], "wood": [WAL, OAK]}, DIN, 1450, {"W": 0.56}, clr=C(0.5), seats=1, seat_h=0.47)
N("STL-SQC-CRV-040", "stool", "stool_soft_cube", "Soft-cube stool, plaster finish", "إسكملة مكعب ناعم، تشطيب جبس",
  "Stool: a squircle-plan solid block with softly rounded edges in limewash plaster finish; bathroom or bedroom", "إسكملة: بلوك مصمت بشكل مربع ناعم الأركان بأحرف مدورة تشطيب جبس جيري؛ للحمام أو أوضة النوم",
  {"body": [PLS, TRV, OAK, TERP]}, BTH + BED, 850)
# ---------------------------------------------------------------- seating (warm-living builders, new sizes)
W("SOF-CRV-CRV-240", "sofa", "sofa_curved", "Curved sofa 2.4 m, oat boucle", "كنبة مقوسة 2.4 متر، بوكليه شوفاني",
  "Crescent sofa: one continuous curved back on an upholstered base, three sector seat cushions, recessed oak plinth, oat boucle",
  "كنبة هلال: ضهر مقوس واحد متصل على قاعدة منجدة، 3 خداديات قعدة على شكل قطاعات، قاعدة بلوط داخلة، بوكليه شوفاني",
  {"fabric": SOFTF(BCLO), "cushion": SOFTF(BCLO), "legs": [OAK, WAL, PBK]}, LIV, 8600, {"W": 2.4, "R": 2.2, "seats": 3}, clr=C(0.9), seats=3, seat_h=0.42)
W("SOF-CRV-CRV-340", "sofa", "sofa_curved", "Large curved sofa 3.4 m, sand", "كنبة مقوسة كبيرة 3.4 متر، رملي",
  "Crescent sofa 3.4 m: the continuous curved back with four sector seat cushions, sand fabric, oak plinth", "كنبة هلال 3.4 متر: نفس الضهر المقوس المتصل بـ4 خداديات قعدة، قماش رملي، قاعدة بلوط",
  {"fabric": SOFTF(SNDF), "cushion": SOFTF(SNDF), "legs": [OAK, WAL]}, LIV + MAJ, 11800, {"W": 3.4, "R": 3.2, "seats": 4}, clr=C(0.9), seats=4, seat_h=0.42)
W("SOF-MOD-CRV-240", "sofa", "sofa_modular", "Low modular sofa, two modules, linen", "كنبة مودولار واطية موديولين، كتان",
  "Low modular sofa: two deep upholstered modules with box seat and back cushions, wide low rounded arms, recessed oak plinth bars, linen-look fabric",
  "كنبة مودولار واطية: موديولين منجدين عميقين بخداديات قعدة وضهر بوكس، مساند واطية عريضة مدورة، عوارض قاعدة بلوط داخلة، قماش شكل الكتان",
  {"fabric": SOFTF(LIN), "cushion": SOFTF(LIN), "legs": [OAK, PBK]}, LIV + BED, 7200, {"n": 2}, clr=C(0.9), seats=2, seat_h=0.41)
W("SOF-MOD-CRV-430", "sofa", "sofa_modular", "Low modular sofa, four modules, stone", "كنبة مودولار واطية 4 موديولات، حجري",
  "Low modular sofa: four deep modules in stone-coloured fabric with wide low rounded arms", "كنبة مودولار واطية: 4 موديولات عميقة بقماش لون حجري ومساند واطية عريضة مدورة",
  {"fabric": SOFTF(STN), "cushion": SOFTF(STN), "legs": [OAK, PBK]}, LIV + MAJ, 12400, {"n": 4}, clr=C(0.9), seats=4, seat_h=0.41)
W("ARM-SHL-CRV-080", "armchair", "armchair_shell", "Compact tub shell chair, sage boucle", "كرسي صدفة توب صغير، بوكليه مريمية",
  "Low tub armchair: a continuous rounded back-and-arm shell, loose seat cushion, on a recessed oak ring plinth, sage boucle", "فوتيه توب واطي: صدفة ضهر ومساند مدورة متصلة، خدادية قعدة سايبة، على حلقة قاعدة بلوط داخلة، بوكليه مريمية",
  {"fabric": [BCLS, BCLO, OAT], "cushion": [BCLS, BCLO, OAT], "legs": [OAK, WAL]}, LIV + BED, 2900, {"R": 0.36, "H": 0.68}, clr=C(0.6), seats=1, seat_h=0.42)
# ---------------------------------------------------------------- tables (new)
N("DTB-PIL-CRV-220", "dining_table", "dining_pill_two_pedestal", "Racetrack dining table on two oval pedestals, oak", "ترابيزة سفرة بيضاوي مستطيل على قاعدتين بيضاوي، بلوط",
  "Dining table 220 x 100 cm for eight: a pill-shaped top on two oval pedestals with wider oval feet, set in from the ends", "ترابيزة سفرة 220 × 100 سم لـ8: سطح كبسولة على قاعدتين بيضاوي بأقدام بيضاوي أعرض، داخلين عن الأطراف",
  {"top": [OAK, WAL, TRV], "base": [OAK, WAL, PLS]}, DIN, 7400, clr=C(0.8, 0.8, 0.8, 0.8))
N("DTB-PIL-CRV-260", "dining_table", "dining_pill_two_pedestal", "Long racetrack dining table, travertine-look", "ترابيزة سفرة بيضاوي مستطيل طويلة، شكل الترافرتين",
  "Dining table 260 x 110 cm for ten: travertine-look top on plaster-finish oval pedestals", "ترابيزة سفرة 260 × 110 سم لـ10: سطح شكل الترافرتين على قواعد بيضاوي تشطيب جبس",
  {"top": [TRV, OAK], "base": [PLS, TRV, OAK]}, DIN, 10800, {"W": 2.60, "D": 1.10}, clr=C(0.8, 0.8, 0.8, 0.8))
N("CTB-CLD-CRV-120", "coffee_table", "coffee_cloud", "Cloud coffee table, plaster finish", "ترابيزة قهوة سحابة، تشطيب جبس",
  "Coffee table: a soft cloud-outline top resting on a smaller solid block of the same outline, set back for a shadow line, limewash plaster finish",
  "ترابيزة قهوة: سطح بحدود سحابة ناعمة على بلوك مصمت أصغر بنفس الشكل داخل لعمل خط ضل، تشطيب جبس جيري",
  {"top": [PLS, TRV, OAK], "base": [PLS, TRV, OAK]}, LIV, 3300, clr=C(0.45, 0.45, 0.45, 0.45))
N("CTB-CLD-CRV-090", "coffee_table", "coffee_cloud", "Small cloud coffee table, oak", "ترابيزة قهوة سحابة صغيرة، بلوط",
  "Coffee table 90 cm: the cloud-outline form in solid oak", "ترابيزة قهوة 90 سم: نفس شكل السحابة بلوط مصمت",
  {"top": [OAK, WAL], "base": [OAK, WAL]}, LIV + BED, 2600, {"W": 0.90, "D": 0.65, "H": 0.32, "seed": 9}, clr=C(0.45, 0.45, 0.45, 0.45))
N("STB-PST-CRV-050", "side_table", "side_pill_stack", "Stacked pill side table, travertine-look", "ترابيزة جنب كبسولتين فوق بعض، شكل الترافرتين",
  "Side table: two stacked pill-shaped solid blocks of different size, the upper offset, in travertine-look stone", "ترابيزة جنب: بلوكين مصمتين شكل كبسولة بمقاسين مختلفين فوق بعض والعلوي مزاح، حجر شكل الترافرتين",
  {"body": [TRV, PLS, OAK]}, LIV + BED, 1450)
N("STB-DRT-CRV-045", "side_table", "side_drum_tray", "Upholstered drum side table with oak tray", "ترابيزة جنب درام منجدة بصينية بلوط",
  "Side table: a slim upholstered boucle drum with a removable round oak tray top with a raised lip", "ترابيزة جنب: درام بوكليه منجد رفيع بسطح صينية بلوط مدورة بتتشال بحرف مرفوع",
  {"fabric": SOFTF(BCL), "wood": [OAK, WAL]}, LIV + BED, 980)
N("DSK-CRT-CRV-150", "desk", "desk_curved_return", "Desk with a curved return, oak", "مكتب بطرف مقوس، بلوط",
  "Desk: a top whose right end curves back into a short rounded return, on a solid curved panel at that end and a slim round leg at the other",
  "مكتب: سطح طرفه اليمين بيلف لورا في جزء مدور قصير، على لوح مقوس مصمت في الطرف ده ورجل مدورة رفيعة في الطرف التاني",
  {"top": [OAK, WAL, PWH], "base": [OAK, WAL, PWH]}, OFF, 3100, clr=C(0.8))
# ---------------------------------------------------------------- tables / storage (warm-living builders, new sizes)
W("CTB-PLN-CRV-080", "coffee_table", "coffee_round_plinth", "Small round plinth coffee table, travertine-look", "ترابيزة قهوة مدورة على قاعدة صغيرة، شكل الترافرتين",
  "Round coffee table 80 cm: a thick top on a recessed round plinth, travertine-look", "ترابيزة قهوة مدورة 80 سم: سطح تخين على قاعدة مدورة داخلة، شكل الترافرتين",
  {"top": [TRV, OAK, PLS], "base": [TRV, OAK, PLS]}, LIV + BED, 2600, {"Dm": 0.80, "H": 0.34, "base_d": 0.46}, clr=C(0.45, 0.45, 0.45, 0.45))
W("STB-MUS-CRV-038", "side_table", "side_mushroom", "Small mushroom side table, oak", "ترابيزة جنب مشروم صغيرة، بلوط",
  "Side table: a round top on a thick turned stem flaring to a round foot, solid oak", "ترابيزة جنب: سطح مدور على ساق تخينة مخروطة بتوسع لقدم مدورة، بلوط مصمت",
  {"wood": [OAK, WAL, SMK]}, LIV + BED, 990, {"Dt": 0.38, "H": 0.48})
W("CAB-ARC-CRV-120", "cabinet", "cabinet_arch", "Wide arch-top glass cabinet, oak", "دولاب عرض عريض راسه قوس، بلوط",
  "Display cabinet: an arch-topped oak case with glazed doors and inner shelves, brass handles", "دولاب عرض: علبة بلوط راسها قوس بضلف زجاج ورفوف جوه، مقابض نحاس",
  {"wood": [OAK, WAL, SMK], "glass": [CLR], "handle": [BRS, MBK]}, LIV + DIN + BED, 4600, {"W": 1.20, "H": 1.80}, clr=C(0.8))
W("CNS-PIL-CRV-120", "console", "console_pill", "Pill console 120, walnut", "كونسول كبسولة 120، جوز",
  "Console: a pill-shaped top on rounded solid panel legs, walnut", "كونسول: سطح كبسولة على رجول لوح مصمتة مدورة، جوز",
  {"wood": [WAL, OAK, PWH]}, ENT + LIV, 2400, {"W": 1.20})
# ---------------------------------------------------------------- storage / entrance / bath (new)
N("WRD-RND-CRV-160", "wardrobe", "wardrobe_rounded", "Rounded-corner wardrobe, three doors, oak", "دولاب هدوم بأركان مدورة، 3 ضلف، بلوط",
  "Wardrobe: a tall case with fully rounded front corners, flush doors with vertical shadow gaps and recessed finger pulls, recessed plinth",
  "دولاب هدوم: علبة طويلة بأركان قدامية مدورة بالكامل، ضلف مسطحة بفواصل ضل طولية ومقابض صوابع داخلة، قاعدة داخلة",
  {"body": [OAK, PWH, WAL], "base": [PBK, OAK]}, BED, 7800, clr=C(0.9))
N("WRD-RND-CRV-220", "wardrobe", "wardrobe_rounded", "Wide rounded-corner wardrobe, plaster white", "دولاب هدوم عريض بأركان مدورة، أبيض جبسي",
  "Wardrobe 220 cm: the rounded-corner design with four doors in plaster-white lacquer", "دولاب هدوم 220 سم: نفس تصميم الأركان المدورة بـ4 ضلف لاكيه أبيض جبسي",
  {"body": [PWH, GRG, OAK], "base": [PBK]}, BED, 9800, {"W": 2.20, "n": 4}, clr=C(0.9))
N("BEN-SHR-CRV-100", "bench", "shoe_bench_rounded", "Rounded shoe bench with pad, oak", "بنش جزم بأطراف مدورة بمخدة، بلوط",
  "Entrance shoe bench: a rounded-end solid box with an open shoe shelf below and an upholstered oat pad on top", "بنش جزم للمدخل: صندوق مصمت بأطراف مدورة برف جزم مفتوح تحت ومخدة منجدة شوفاني فوق",
  {"wood": [OAK, WAL, PWH], "fabric": SOFTF(OAT)}, ENT, 1750, clr=C(0.5), seats=2, seat_h=0.48)
N("CST-RND-CRV-175", "coat_stand", "coat_stand_round", "Round oak coat stand", "شماعة واقفة بلوط مدورة",
  "Coat stand: a single round oak pole on a heavy round base with five round-ended pegs near the top", "شماعة واقفة: عمود بلوط مدور واحد على قاعدة مدورة تقيلة و5 مسامير بأطراف مدورة قرب فوق",
  {"wood": [OAK, WAL, PBK], "base": [OAK, PBK, TRV]}, ENT + BED, 690)
N("VAN-PIL-CRV-100", "vanity", "vanity_pill_front", "Wall-hung vanity with rounded corners, oak", "وحدة حوض معلقة بأركان مدورة، بلوط",
  "Wall-hung vanity 100 cm: a box with rounded front corners, two drawers with shadow-gap pulls, travertine-look top; basin and tap separate",
  "وحدة حوض معلقة 100 سم: علبة بأركان قدامية مدورة، درجين بمقابض فاصل ضل، سطح شكل الترافرتين؛ الحوض والخلاط منفصلين",
  {"body": [OAK, WAL, PWH], "top": [TRV, SWHT, PLS]}, BTH, 3600)
N("VAN-PIL-CRV-140", "vanity", "vanity_pill_front", "Wide rounded vanity, plaster white", "وحدة حوض عريضة بأركان مدورة، أبيض جبسي",
  "Wall-hung vanity 140 cm for two basins: the rounded-corner design in plaster-white lacquer with a white stone-look top", "وحدة حوض معلقة 140 سم لحوضين: نفس الأركان المدورة لاكيه أبيض جبسي بسطح شكل الحجر الأبيض",
  {"body": [PWH, GRG, OAK], "top": [SWHT, TRV]}, BTH, 4600, {"W": 1.40})
N("MIR-SRL-CRV-070", "mirror", "mirror_soft_rect_led", "Soft-rectangle LED halo mirror", "مراية مستطيل ناعم بإضاءة LED خلفية",
  "Bathroom mirror: a soft rounded rectangle on a recessed back box with a warm LED halo strip behind it", "مراية حمام: مستطيل بأركان مدورة ناعمة على علبة خلفية داخلة بشريط LED دافي وراها",
  {"glass": [MIR], "body": [PWH, MBK], "led": [GOP]}, BTH, 1450)
# ---------------------------------------------------------------- lighting / decor
N("PND-PLG-CRV-045", "pendant", "pendant_pleated_globe", "Pleated globe pendant, paper", "نجفة كورة مكسرة، ورق",
  "Pendant: a round pleated paper globe on a slim brass fitting, E27", "نجفة: كورة ورق مكسرة مدورة على تركيبة نحاس رفيعة، E27",
  {"shade": [PAP, LIN], "base": [PWH, BRS], "metal": [BRS, PWH], "bulb": [BLB]}, BED + LIV + DIN, 650)
N("PND-PLG-CRV-060", "pendant", "pendant_pleated_globe", "Large pleated globe pendant, linen", "نجفة كورة مكسرة كبيرة، كتان",
  "Pendant: a 60 cm pleated linen globe on a brass fitting, E27", "نجفة: كورة كتان مكسرة 60 سم على تركيبة نحاس، E27",
  {"shade": [LIN, PAP], "base": [PWH, BRS], "metal": [BRS, PWH], "bulb": [BLB]}, LIV + DIN, 890, {"Dm": 0.60})
N("WSC-HDM-CRV-024", "wall_sconce", "sconce_half_dome", "Half-dome plaster wall light", "أبليك نص قبة جبس",
  "Wall light: a half-dome plaster shade against the wall, open at the bottom for a soft downward wash, LED", "أبليك: أباجورة نص قبة جبس على الحيطة مفتوحة من تحت لنور ناعم نازل، LED",
  {"shade": [PLS, PWH, BRS], "glass": [GOP]}, BED + LIV + ENT, 480)
N("FLP-DTR-CRV-150", "floor_lamp", "floor_lamp_dome_tripod", "Oak tripod floor lamp, pleated dome shade", "لامبدير ترايبود بلوط، شيد قبة مكسر",
  "Floor lamp: an oak tripod with gently splayed legs carrying a wide pleated linen dome shade, E27", "لامبدير: ترايبود بلوط برجول مفتوحة شوية شايل شيد قبة كتان مكسر عريض، E27",
  {"wood": [OAK, WAL], "shade": [LIN, OAT, PAP], "metal": [BRS, MBK]}, LIV + BED, 1250)
W("FLP-PLT-CRV-140", "floor_lamp", "floor_lamp_pleated", "Pleated-shade floor lamp 140, oak", "لامبدير شيد مكسر 140، بلوط",
  "Floor lamp: a slim oak and brass stand with a tall pleated linen shade, 140 cm, E27", "لامبدير: حامل بلوط ونحاس رفيع بشيد كتان مكسر طويل، 140 سم، E27",
  {"wood": [OAK, WAL, SMK], "metal": [BRS, MBK], "shade": [LIN, OAT], "bulb": [BLB]}, LIV + BED, 1150, {"H": 1.40})
W("PND-BWL-CRV-060", "pendant", "pendant_bowl", "Large opal bowl pendant", "نجفة طاسة أوبال كبيرة",
  "Pendant: a wide shallow opal glass bowl on brass suspension, 60 cm, E27", "نجفة: طاسة زجاج أوبال عريضة واطية على تعليقة نحاس، 60 سم، E27",
  {"glass": [GOP], "metal": [BRS, MBK], "bulb": [BLB]}, DIN + LIV, 990, {"Dm": 0.60, "bowl_h": 0.20})
N("MIR-ARF-CRV-070", "mirror", "mirror_arch_floor_soft", "Soft-frame arch floor mirror, oak", "مراية أرضي راسها قوس ببرواز ناعم، بلوط",
  "Floor mirror: a tall arch-topped mirror in a thick rounded-section oak frame, leaning", "مراية أرضي: مراية طويلة راسها قوس في برواز بلوط تخين بقطاع مدور، مسنودة",
  {"frame": [OAK, WAL, PLS, PWH], "glass": [MIR]}, BED + ENT, 1650)
N("BWL-WFT-CRV-042", "bowl", "bowl_wide_footed", "Wide footed bowl, travertine-look", "طبق عريض على قدم، شكل الترافرتين",
  "Decor bowl: a wide shallow bowl on a short solid foot, travertine-look stone", "طبق ديكور: طبق عريض واطي على قدم قصيرة مصمتة، حجر شكل الترافرتين",
  {"bowl": [TRV, CER, OAK, PLS]}, LIV + DIN, 450)
N("CUS-RND-CRV-044", "throw_cushion", "cushions_round_soft", "Round piped cushions, pair, boucle", "خداديات مدورة بكرانيش، جوز، بوكليه",
  "Cushion pair: two round 44 cm soft cushions with a piped edge, leaning together, ivory and oat boucle", "جوز خداديات: خداديتين مدورين 44 سم طريين بكرانيش، مسنودين على بعض، بوكليه أوف وايت وشوفاني",
  {"fabric": SOFTF(BCL)}, LIV + BED, 380)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "39-contemporary-b", "items": items}, open(os.path.join(HERE, "batch_39_contemporary_b.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
