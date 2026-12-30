"""Writes batch_40_contemporary_c.json: 40 contemporary pieces (bedroom, bathroom, lighting,
textiles, decor). 21 new builders in tools/procedural/contemp_b40.py, 16 second sizes or finishes
of them, and 3 curtain panels on the library curtain builder (arabic.curtain).
Run: python3 -I catalogue/specs/make_batch_40.py. All prices are estimates (price_est)."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="contemp_b40"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, CTM, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="CRV", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
# ---------------------------------------------------------------- bedroom
N("BED-LCH-CRV-180", "bed", "bed_low_channel", "Low channel-headboard bed, oat", "سرير واطي بضهر قنوات، شوفاني",
  "King bed (180 x 200 mattress): a rounded-corner upholstered frame and a low headboard of vertical soft channels, on a recessed plinth, oat fabric; shown made up",
  "سرير كينج (مرتبة 180 × 200): فريم منجد بأركان مدورة وضهر واطي من قنوات طرية طولية، على قاعدة داخلة، قماش شوفاني؛ معروض بالمفارش",
  dict({"frame": SOFTF(OAT), "base": [PBK, OAK]}, **BD), BED, 8900, clr=C(0.6, 0, 0.6, 0.6))
N("BED-LCH-CRV-160", "bed", "bed_low_channel", "Low channel-headboard queen bed, boucle", "سرير كوين واطي بضهر قنوات، بوكليه",
  "Queen bed (160 x 200 mattress): the low channel-headboard design in ivory boucle; shown made up", "سرير كوين (مرتبة 160 × 200): نفس تصميم الضهر القنوات الواطي بوكليه أوف وايت؛ معروض بالمفارش",
  dict({"frame": SOFTF(BCL), "base": [PBK, OAK]}, **BD), BED, 7600, {"mw": 1.60, "n": 8}, clr=C(0.6, 0, 0.6, 0.6))
N("BED-FLT-CRV-180", "bed", "bed_oak_floating", "Floating oak platform bed, pillow headboard", "سرير منصة بلوط عايم، ضهر مخدة",
  "King bed (180 x 200 mattress): a solid oak platform with rounded corners that appears to float on a deeply recessed dark plinth, an upholstered pillow headboard on an oak back panel; shown made up",
  "سرير كينج (مرتبة 180 × 200): منصة بلوط مصمت بأركان مدورة شكلها عايم على قاعدة غامقة داخلة كتير، وضهر مخدة منجد على لوح ضهر بلوط؛ معروض بالمفارش",
  dict({"wood": [OAK, WAL, SMK], "base": [PBK], "fabric": SOFTF(OAT)}, **BD), BED, 10400, clr=C(0.6, 0, 0.6, 0.6))
N("BED-FLT-CRV-160", "bed", "bed_oak_floating", "Floating walnut platform queen bed", "سرير كوين منصة جوز عايم",
  "Queen bed (160 x 200 mattress): the floating platform design in walnut with a sand pillow headboard; shown made up", "سرير كوين (مرتبة 160 × 200): نفس تصميم المنصة العايمة جوز بضهر مخدة رملي؛ معروض بالمفارش",
  dict({"wood": [WAL, OAK], "base": [PBK], "fabric": SOFTF(SNDF)}, **BD), BED, 8800, {"mw": 1.60}, clr=C(0.6, 0, 0.6, 0.6))
N("NST-DRM-CRV-045", "nightstand", "nightstand_drum", "Round drum nightstand, oak", "كومودينو درام مدور، بلوط",
  "Nightstand: a round drum with one curved-front drawer and a shadow-gap pull, on a recessed round plinth", "كومودينو: درام مدور بدرج واحد واجهته مقوسة ومقبض فاصل ضل، على قاعدة مدورة داخلة",
  {"body": [OAK, WAL, PWH, PLS], "base": [PBK, OAK]}, BED, 1350, clr=C(0.5))
N("NST-DRM-CRV-040", "nightstand", "nightstand_drum", "Small drum nightstand, plaster", "كومودينو درام صغير، جبس",
  "Nightstand: the 40 cm round drum in limewash plaster finish", "كومودينو: نفس الدرام المدور 40 سم تشطيب جبس جيري",
  {"body": [PLS, PWH, OAK], "base": [PBK]}, BED, 1150, {"Dm": 0.40, "H": 0.50}, clr=C(0.5))
N("CHS-TLR-CRV-080", "chest", "chest_tall_rounded", "Tall rounded-corner chest, five drawers, oak", "شوفونيرة طويلة بأركان مدورة، 5 أدراج، بلوط",
  "Tall chest: five drawers with shadow-gap pulls in a case with rounded vertical corners, on a recessed plinth", "شوفونيرة طويلة: 5 أدراج بمقابض فاصل ضل في علبة بأركان طولية مدورة، على قاعدة داخلة",
  {"body": [OAK, WAL, PWH], "base": [PBK, OAK]}, BED, 3800, clr=C(0.6))
N("CHS-TLR-CRV-100", "chest", "chest_tall_rounded", "Wide rounded-corner chest, walnut", "شوفونيرة عريضة بأركان مدورة، جوز",
  "Chest 100 cm: six drawers in the rounded-corner case, walnut", "شوفونيرة 100 سم: 6 أدراج في نفس العلبة بالأركان المدورة، جوز",
  {"body": [WAL, OAK], "base": [PBK]}, BED, 4500, {"W": 1.00, "H": 1.30, "n": 6}, clr=C(0.6))
N("DTM-OVL-CRV-110", "dressing_table", "dressing_table_oval_mirror", "Dressing table with oval mirror, oak", "تسريحة بمراية بيضاوي، بلوط",
  "Dressing table: a rounded-end oak top with a slim drawer box on four slim round legs, with an oval mirror on a stand fixed at the back",
  "تسريحة: سطح بلوط بأطراف مدورة ودرج رفيع على 4 رجول مدورة رفيعة، ومراية بيضاوي على حامل مثبت ورا",
  {"wood": [OAK, WAL, PWH], "glass": [MIR]}, BED, 3200, clr=C(0.7))
N("BEN-PLU-CRV-140", "bench", "bench_pill_upholstered", "Upholstered pill bench, oat boucle", "بنش منجد شكل كبسولة، بوكليه شوفاني",
  "Bed-end bench: a fully upholstered pill-shaped seat on four slim round oak legs, oat boucle", "بنش آخر السرير: قعدة منجدة بالكامل شكل كبسولة على 4 رجول بلوط مدورة رفيعة، بوكليه شوفاني",
  {"fabric": SOFTF(BCLO), "wood": [OAK, WAL]}, BED + ENT, 1950, clr=C(0.5), seats=2, seat_h=0.46)
N("BEN-PLU-CRV-110", "bench", "bench_pill_upholstered", "Short upholstered pill bench, taupe velvet", "بنش منجد كبسولة قصير، قطيفة توب",
  "Bench 110 cm: the upholstered pill seat in taupe velvet on walnut legs", "بنش 110 سم: نفس القعدة الكبسولة قطيفة توب على رجول جوز",
  {"fabric": [TAUV, VIVR, VGR], "wood": [WAL, OAK]}, BED + ENT, 1650, {"W": 1.10, "D": 0.40}, clr=C(0.5), seats=2, seat_h=0.46)
N("ARM-SLP-CRV-062", "armchair", "chair_slipper_round", "Rounded slipper chair, oat", "كرسي سليبر مدور، شوفاني",
  "Slipper chair: an armless upholstered chair with a rounded tapering back flowing into a deep seat, on short round oak legs", "كرسي سليبر: كرسي منجد من غير مساند بضهر مدور بيضيق لفوق ماشي في قعدة عميقة، على رجول بلوط مدورة قصيرة",
  {"fabric": SOFTF(OAT), "wood": [OAK, WAL]}, BED + LIV, 2400, clr=C(0.6), seats=1, seat_h=0.43)
N("ARM-SLP-CRV-066", "armchair", "chair_slipper_round", "Rounded slipper chair, sage boucle", "كرسي سليبر مدور، بوكليه مريمية",
  "Slipper chair: the rounded armless design at 66 cm in sage boucle", "كرسي سليبر: نفس التصميم المدور من غير مساند 66 سم بوكليه مريمية",
  {"fabric": [BCLS, BCLO, OAT], "wood": [OAK, WAL]}, BED + LIV, 2600, {"W": 0.66, "D": 0.70}, clr=C(0.6), seats=1, seat_h=0.43)
# ---------------------------------------------------------------- bath
N("BSN-DOM-CRV-040", "basin", "basin_dome_round", "Round dome countertop basin, matt white", "حوض فوق الرخامة مدور قبة، أبيض مطفي",
  "Countertop basin 40 cm: a round vessel whose outside rises in a soft dome to a thin rim, matt white ceramic; waste and tap separate",
  "حوض فوق الرخامة 40 سم: حوض مدور جسمه الخارجي طالع قبة ناعمة لحرف رفيع، سيراميك أبيض مطفي؛ الصرف والخلاط منفصلين",
  {"ceramic": [CER, PLS, TRV]}, BTH, 1250)
N("BSN-DOM-CRV-034", "basin", "basin_dome_round", "Small dome basin, travertine-look", "حوض قبة صغير، شكل الترافرتين",
  "Countertop basin 34 cm: the dome vessel in travertine-look cast stone", "حوض فوق الرخامة 34 سم: نفس الحوض القبة حجر مصبوب شكل الترافرتين",
  {"ceramic": [TRV, CER]}, BTH, 1450, {"R": 0.17, "H": 0.13})
N("TWR-RNG-CRV-020", "towel_ring", "towel_ring_round", "Round towel ring, brushed brass", "حلقة فوط مدورة، نحاس مطفي",
  "Towel ring: a solid round ring hung from a short arm on a round wall rose, brushed brass", "حلقة فوط: حلقة مدورة مصمتة متعلقة بدراع قصير على قاعدة حيطة مدورة، نحاس مطفي",
  {"metal": [BRS, MBK, CHRM]}, BTH, 260)
N("MIR-PSH-CRV-055", "mirror", "mirror_pill_shelf", "Pill mirror with ledge shelf, oak", "مراية كبسولة برف صغير، بلوط",
  "Bathroom mirror: a pill-shaped mirror on a thin rounded-end oak ledge shelf at its base", "مراية حمام: مراية شكل كبسولة على رف بلوط رفيع بأطراف مدورة تحتها",
  {"glass": [MIR], "wood": [OAK, WAL, PWH]}, BTH + ENT, 950)
# ---------------------------------------------------------------- lighting
N("PND-OVC-CRV-060", "pendant", "pendant_ovoid_cluster", "Three-ovoid opal pendant, brass canopy", "نجفة 3 بيضاوي أوبال، قاعدة نحاس",
  "Pendant: three opal glass ovoids at staggered heights hung from a pill-shaped brass canopy, E14", "نجفة: 3 بيضاوي زجاج أوبال على ارتفاعات مختلفة متعلقين من قاعدة نحاس شكل كبسولة، E14",
  {"glass": [GOP], "base": [BRS, PWH, MBK]}, DIN + BED + LIV, 1650)
N("PND-OVC-CRV-090", "pendant", "pendant_ovoid_cluster", "Five-ovoid opal pendant for a long table", "نجفة 5 بيضاوي أوبال لترابيزة طويلة",
  "Pendant: five opal ovoids along a 90 cm pill canopy over a long dining table, E14", "نجفة: 5 بيضاوي أوبال على قاعدة كبسولة 90 سم فوق ترابيزة سفرة طويلة، E14",
  {"glass": [GOP], "base": [BRS, PWH, MBK]}, DIN, 2400, {"W": 0.90, "n": 5})
N("FLP-PPC-CRV-130", "floor_lamp", "floor_lamp_paper_column", "Paper column floor lamp", "لامبدير عمود ورق",
  "Floor lamp: a tall cylinder of ribbed rice paper on a slim round oak foot ring, E27", "لامبدير: أسطوانة طويلة من ورق الأرز المضلع على حلقة قدم بلوط مدورة رفيعة، E27",
  {"shade": [PAP, LIN], "base": [OAK, PBK, PWH], "bulb": [BLB]}, LIV + BED, 890)
N("FLP-PPC-CRV-160", "floor_lamp", "floor_lamp_paper_column", "Tall paper column floor lamp", "لامبدير عمود ورق طويل",
  "Floor lamp: the ribbed paper column at 160 cm, 35 cm across", "لامبدير: نفس العمود الورق المضلع 160 سم وقطره 35 سم",
  {"shade": [PAP, LIN], "base": [OAK, PBK], "bulb": [BLB]}, LIV, 1150, {"H": 1.60, "Dm": 0.35})
N("TLP-ORB-CRV-036", "table_lamp", "table_lamp_orb_plinth", "Opal orb lamp on a travertine plinth", "أباجورة كورة أوبال على قاعدة ترافرتين",
  "Table lamp: an opal glass orb resting in a shallow cup on a rounded-square travertine-look plinth, E14", "أباجورة: كورة زجاج أوبال مرتاحة في كاس واطي على قاعدة مربعة مدورة الأركان شكل الترافرتين، E14",
  {"glass": [GOP], "base": [TRV, OAK, SBLK, PLS]}, BED + LIV, 690)
N("CLG-DOM-CRV-040", "ceiling_light", "ceiling_dome_soft", "Soft opal dome flush ceiling light", "لمبة سقف لازقة قبة أوبال ناعمة",
  "Flush ceiling light: a soft opal glass dome in a slim plaster-white rim, LED", "لمبة سقف لازقة: قبة زجاج أوبال ناعمة في إطار أبيض جبسي رفيع، LED",
  {"glass": [GOP], "metal": [PWH, BRS]}, BED + ENT + BTH, 650)
N("CLG-DOM-CRV-060", "ceiling_light", "ceiling_dome_soft", "Large soft opal dome ceiling light", "لمبة سقف قبة أوبال ناعمة كبيرة",
  "Flush ceiling light: the 60 cm soft opal dome with a brass rim, LED", "لمبة سقف لازقة: نفس القبة الأوبال 60 سم بإطار نحاس، LED",
  {"glass": [GOP], "metal": [BRS, PWH]}, LIV + BED, 950, {"Dm": 0.60, "H": 0.15})
# ---------------------------------------------------------------- decor / textiles
N("MIR-WAV-CRV-070", "mirror", "mirror_wavy", "Wavy-edge oval mirror, brass", "مراية بيضاوي بحرف مموج، نحاس",
  "Wall mirror: an oval with a softly wavy edge in a slim continuous brushed-brass frame", "مراية حيطة: بيضاوي بحرف مموج ناعم في برواز نحاس مطفي رفيع متصل",
  {"frame": [BRS, OAK, PWH, MBK], "glass": [MIR]}, ENT + BED + BTH, 1150)
N("MIR-WAV-CRV-090", "mirror", "mirror_wavy", "Large wavy-edge mirror, oak", "مراية كبيرة بحرف مموج، بلوط",
  "Wall mirror: the wavy-edge oval at 90 x 120 cm in an oak frame", "مراية حيطة: نفس البيضاوي المموج 90 × 120 سم في برواز بلوط",
  {"frame": [OAK, BRS, PWH], "glass": [MIR]}, ENT + LIV, 1550, {"W": 0.90, "H": 1.20, "n": 7})
N("ART-PLA-CRV-070", "wall_art", "art_plaster_arcs", "Plaster arcs relief art, oak frame", "لوحة أقواس جبس بارزة، برواز بلوط",
  "Wall art: a framed plaster panel with three nested raised arcs in low relief, oak frame", "لوحة حيطة: لوح جبس في برواز عليه 3 أقواس متداخلة بارزة نقش واطي، برواز بلوط",
  {"panel": [PLS, PWH], "relief": [PLS, PWH], "frame": [OAK, WAL, PWH]}, LIV + BED + ENT, 850)
N("VAS-AMP-CRV-045", "vase", "vase_amphora_soft", "Soft amphora vase, matt glaze", "فازة أمفورا ناعمة، جليز مطفي",
  "Vase: a soft amphora-like body with a narrow neck and wide rolled lip, matt sand glaze", "فازة: جسم ناعم شكل الأمفورا برقبة ضيقة وشفة عريضة ملفوفة، جليز رملي مطفي",
  {"ceramic": [CER, TERP, PLS, GRG]}, LIV + ENT + DIN, 520)
N("VAS-AMP-CRV-030", "vase", "vase_amphora_soft", "Small soft amphora vase", "فازة أمفورا ناعمة صغيرة",
  "Vase: the soft amphora form at 30 cm in matt white glaze", "فازة: نفس شكل الأمفورا الناعم 30 سم جليز أبيض مطفي",
  {"ceramic": [CER, PLS, TERP]}, LIV + BED, 320, {"H": 0.30, "R": 0.09})
N("CDL-SPH-CRV-030", "candleholder", "candle_spheres", "Sphere candles on an oak tray", "شموع كور على صينية بلوط",
  "Candle set: three ivory sphere candles of different sizes on a round oak tray", "طقم شموع: 3 شموع كور عاجي بمقاسات مختلفة على صينية بلوط مدورة",
  {"wax": [WAX], "wood": [OAK, WAL, TRV]}, LIV + BED + BTH, 260)
N("TRY-OVL-CRV-050", "tray", "tray_oval_oak", "Oval oak tray with finger slots", "صينية بلوط بيضاوي بفتحات للصوابع",
  "Tray: a solid oak oval tray with a softly raised rim and two finger slots", "صينية: صينية بلوط مصمت بيضاوي بحرف مرفوع ناعم وفتحتين للصوابع",
  {"wood": [OAK, WAL, SMK]}, LIV + BED + DIN, 290)
N("RUG-PBR-CRV-200", "rug", "rug_pebble_round", "Round rug with carved pebbles, oat", "سجادة مدورة بزلط محفور، شوفاني",
  "Round rug 200 cm: a soft circle with three carved pebble shapes in a lower pile, oat and stone", "سجادة مدورة 200 سم: دايرة ناعمة عليها 3 أشكال زلط محفورة بوبر أوطى، شوفاني وحجري",
  {"field": [OAT, STN, BCL, SNDF], "pebble": [STN, OAT, SNDF]}, LIV + BED, 2600)
N("RUG-PBR-CRV-160", "rug", "rug_pebble_round", "Small round pebble rug, sand", "سجادة مدورة صغيرة بزلط، رملي",
  "Round rug 160 cm: the carved-pebble design in sand and oat", "سجادة مدورة 160 سم: نفس تصميم الزلط المحفور رملي وشوفاني",
  {"field": [SNDF, OAT], "pebble": [OAT, STN]}, BED, 1750, {"Dm": 1.60, "seed": 9})
N("THR-KNT-CRV-060", "throw", "throw_soft_folded", "Chunky knit throw, folded, oat", "بطانية تريكو تخينة متطبقة، شوفاني",
  "Throw 130 x 170 cm: a heavy soft knit throw, shown folded in a neat stack", "بطانية 130 × 170 سم: تريكو تقيل طري، معروضة متطبقة بشكل مرتب",
  {"fabric": SOFTF(OAT)}, LIV + BED, 420)
N("THR-KNT-CRV-061", "throw", "throw_soft_folded", "Chunky knit throw, folded, sage", "بطانية تريكو تخينة متطبقة، مريمية",
  "Throw 130 x 170 cm: the heavy knit throw in sage, folded", "بطانية 130 × 170 سم: نفس التريكو التقيل لون مريمية، متطبقة",
  {"fabric": [SGE, OAT, STN]}, LIV + BED, 420, None)
N("CUR-SHR-CRV-140", "curtain", "curtain", "Sheer curtain panel, warm white (wave fold)", "ستارة شفافة، أبيض دافي (طية موجة)",
  "Ripple-fold sheer curtain panel 140 cm finished width, 270 cm drop, warm white voile", "ستارة شفافة طية موجة عرض نهائي 140 سم ونزول 270 سم، فوال أبيض دافي",
  {"fabric": [IVS, GAU]}, LIV + BED + DIN, 480, {"W": 1.4, "H": 2.7, "seed": 31}, mod="arabic")
N("CUR-LIN-CRV-140", "curtain", "curtain", "Linen-look curtain panel, oat (wave fold)", "ستارة شكل الكتان، شوفاني (طية موجة)",
  "Ripple-fold linen-look curtain panel 140 cm finished width, 270 cm drop, oat, lined", "ستارة شكل الكتان طية موجة عرض نهائي 140 سم ونزول 270 سم، شوفاني، ببطانة",
  {"fabric": [OAT, LIN, SNDF]}, LIV + BED + DIN, 690, {"W": 1.4, "H": 2.7, "seed": 37}, mod="arabic")
N("CUR-DIM-CRV-140", "curtain", "curtain", "Dim-out curtain panel, sand (wave fold)", "ستارة نص معتمة، رملي (طية موجة)",
  "Ripple-fold dim-out curtain panel 140 cm finished width, 270 cm drop, sand", "ستارة نص معتمة طية موجة عرض نهائي 140 سم ونزول 270 سم، رملي",
  {"fabric": [SNDF, STN, TAUV]}, BED, 780, {"W": 1.4, "H": 2.7, "seed": 41}, mod="arabic")

N("ART-PLA-CRV-090", "wall_art", "art_plaster_arcs", "Large plaster arcs relief art, white frame", "لوحة أقواس جبس بارزة كبيرة، برواز أبيض",
  "Wall art: the nested-arcs plaster relief at 90 x 120 cm in a white frame", "لوحة حيطة: نفس الأقواس الجبس المتداخلة 90 × 120 سم في برواز أبيض",
  {"panel": [PLS, PWH], "relief": [PLS, PWH], "frame": [PWH, OAK]}, LIV + DIN, 1150, {"W": 0.90, "H": 1.20})
N("TLP-ORB-CRV-030", "table_lamp", "table_lamp_orb_plinth", "Small opal orb lamp, oak plinth", "أباجورة كورة أوبال صغيرة، قاعدة بلوط",
  "Table lamp: a smaller opal orb on a rounded-square oak plinth, E14", "أباجورة: كورة أوبال أصغر على قاعدة بلوط مربعة مدورة الأركان، E14",
  {"glass": [GOP], "base": [OAK, WAL, TRV]}, BED + OFF, 560, {"R": 0.10})

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "40-contemporary-c", "items": items}, open(os.path.join(HERE, "batch_40_contemporary_c.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
