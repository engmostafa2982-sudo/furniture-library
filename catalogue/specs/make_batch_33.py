"""Writes batch_33_modern_accents.json: 40 modern pieces from 35 new builders in
tools/procedural/modern_b33.py (coffee and side tables, benches, poufs, lamps, pendants, mirrors, wall
art, vases, planters and accessories); five are second sizes or finishes of those builders.
Run: python3 -I catalogue/specs/make_batch_33.py. All prices are estimates (price_est)."""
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

SEC.update({"floor_lamp": "lighting", "planter": "decor", "bookends": "decor", "magazine_rack": "decor", "pouf": "furniture",
            "vase": "decor", "wall_art": "decor", "bench": "furniture", "pendant": "lighting", "table_lamp": "lighting",
            "coffee_table": "furniture", "side_table": "furniture"})
TERP, TERC = "MAT-PNT-TER-001", "MAT-CER-TER-006"

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, vg=None):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, vgrain=vg, mod="modern_b33", fam="MOD", seats=seats, seat_h=seat_h)

N("CTB-SQL-MDR-100", "coffee_table", "coffee_square_low", "Low square coffee table, black marble on a shadow-gap base", "ترابيزة قهوة مربعة واطية، رخام أسود على قاعدة بفاصل ضل",
  "Low square coffee table: a 6 cm black marble-look sintered-stone top chamfered underneath so it reads thin, over a smaller black lacquered base box with a deep shadow gap",
  "ترابيزة قهوة مربعة واطية: سطح حجر ملبد شكل الرخام الأسود 6 سم مشطوف من تحت فيبان رفيع، فوق قاعدة صندوق أصغر لاكيه أسود بفاصل ضل عميق",
  {"top": [SBLK, SWHT, TRV, WAL], "base": [PBK, PWH, CON]}, LIV, 4600, clr=C(0.45, 0.45, 0.45, 0.45))
N("CTB-RNG-MDR-095", "coffee_table", "coffee_ring_glass", "Round glass coffee table on a chrome ring", "ترابيزة قهوة مدورة زجاج على حلقة كروم",
  "Round coffee table: a 12 mm clear tempered glass disc resting on a polished chrome ring on three bent-rod legs",
  "ترابيزة قهوة مدورة: ديسك زجاج سيكوريت شفاف 12 مم على حلقة كروم لامع فوق 3 رجول سيخ متني",
  {"glass": [CLR, BRZ], "metal": [CHRM, MBK, BRS]}, LIV, 2900, clr=C(0.45, 0.45, 0.45, 0.45))
N("CTB-NST-MDR-090", "coffee_table", "coffee_nesting_pair", "Nesting coffee tables, walnut and black steel", "ترابيزتين قهوة متداخلين، جوز وحديد أسود",
  "Pair of nesting coffee tables: walnut tops on slim black steel frames open at one side, the smaller slides under the larger",
  "ترابيزتين قهوة بيدخلوا في بعض: أسطح جوز على فريمات حديد أسود رفيعة مفتوحة من جنب، والصغيرة بتدخل تحت الكبيرة",
  {"top": [WAL, SMK, PWH, SWHT], "metal": [MBK, BRS, CHRM]}, LIV, 2700, clr=C(0.45))
N("CTB-TWL-MDR-120", "coffee_table", "coffee_two_level", "Two-level coffee table, walnut and white", "ترابيزة قهوة بمستويين، جوز وأبيض",
  "Coffee table: two overlapping rectangular walnut tops at different heights on a recessed white plinth and a white block",
  "ترابيزة قهوة: سطحين جوز مستطيلين متداخلين على ارتفاعين، على قاعدة بيضا داخلة وبلوك أبيض",
  {"top": [WAL, PWH, SBLK], "base": [PWH, PBK, CON]}, LIV, 3800, clr=C(0.45))
N("STB-CST-MDR-045", "side_table", "side_c_steel", "C-shaped sofa side table, black steel", "ترابيزة جنب كنبة على شكل C، حديد أسود",
  "C-shaped side table that slides under a sofa: top, back and foot bent from one band of matt black steel, with a walnut inlay on the top",
  "ترابيزة جنب على شكل C بتدخل تحت الكنبة: السطح والضهر والقاعدة متنيين من شريحة حديد واحدة أسود مطفي، وعلى السطح تطعيم جوز",
  {"metal": [MBK, PWH, BRS], "top": [WAL, SBLK, SWHT]}, LIV + BED, 950)
N("STB-DRT-MDR-042", "side_table", "side_drum_tray", "Rod drum side table with brass tray", "ترابيزة جنب أسطوانة أسياخ بصينية نحاس",
  "Side table: a round brushed-brass tray top on a slim drum of vertical black steel rods",
  "ترابيزة جنب: سطح صينية نحاس مطفي مدورة على أسطوانة رفيعة من أسياخ حديد أسود طولية",
  {"top": [BRS, SST, MBK], "metal": [MBK, BRS]}, LIV + BED, 1150)
N("STB-SPL-MDR-038", "side_table", "side_cylinder_split", "Split cylinder side table, marble and walnut", "ترابيزة جنب أسطوانة مقسومة، رخام وجوز",
  "Side table: a solid cylinder split into a white marble top half and a walnut bottom half with a slim recessed waist",
  "ترابيزة جنب: أسطوانة مصمتة مقسومة نص فوق رخام أبيض ونص تحت جوز، وبينهم وسط رفيع داخل",
  {"top": [SWHT, SBLK, TRV], "base": [WAL, PBK, SMK]}, LIV + BED, 1650)
N("STB-TRI-MDR-048", "side_table", "side_triangle", "Triangular side table, smoked oak on black legs", "ترابيزة جنب مثلث، بلوط مدخن على رجول سودا",
  "Side table: a rounded triangular smoked-oak top on three slim black steel legs joined by a low triangular frame",
  "ترابيزة جنب: سطح مثلث بأركان مدورة بلوط مدخن على 3 رجول حديد أسود رفيعة مربوطة بفريم مثلث واطي",
  {"top": [SMK, WAL, PWH, SBLK], "metal": [MBK, BRS]}, LIV + BED, 890)
N("BEN-WTF-MDR-140", "bench", "bench_waterfall", "Waterfall bench, black oak", "بنش ووترفول، بلوط أسود",
  "Waterfall bench: one continuous 4 cm black-stained oak board folding down at both ends, with a hidden steel stretcher",
  "بنش ووترفول: لوح بلوط مصبوغ أسود 4 سم متصل بينزل للأرض من الطرفين، بعارضة حديد مخفية",
  {"wood": [PBK, WAL, SMK], "metal": [MBK]}, ENT + DIN + BED, 1950, clr=C(0.5), seats=2, seat_h=0.45)
N("BEN-UPS-MDR-130", "bench", "bench_upholstered_steel", "Upholstered bench on a steel frame, boucle", "بنش منجد على فريم حديد، بوكليه",
  "Bench: a tailored boucle seat pad on a slim black steel frame of two rectangular ends and a bottom rail",
  "بنش: خدادية قعدة بوكليه على فريم حديد أسود رفيع من جنبين مستطيلين وعارضة تحت",
  {"fabric": [BCL, CHF, LBK, VGR], "metal": [MBK, BRS, CHRM]}, ENT + BED, 2100, clr=C(0.5), seats=2, seat_h=0.46)
N("POF-CYL-MDR-050", "pouf", "pouf_cylinder_band", "Drum pouf with leather band, grey", "بوف أسطوانة بشريط جلد، رمادي",
  "Pouf: an upholstered grey drum with a black leather band round the middle", "بوف: أسطوانة منجدة رمادي بشريط جلد أسود في النص",
  {"fabric": [CHF, FOG, BCL], "leather": [LBK, LTN, LGR]}, LIV + BED, 780, seats=1, seat_h=0.42)
N("POF-SQR-MDR-055", "pouf", "pouf_square_tailored", "Square tailored pouf, boucle", "بوف مربع منجد، بوكليه",
  "Square pouf: a tailored boucle cube with welts on four small recessed metal glides", "بوف مربع: مكعب منجد بوكليه بكرانيش على 4 رجول معدن صغيرة داخلة",
  {"fabric": [BCL, CHF, VGR, LBK], "metal": [MBK, BRS]}, LIV + BED, 850, seats=1, seat_h=0.40)
N("TLP-MSM-MDR-032", "table_lamp", "table_lamp_mushroom_metal", "Metal mushroom table lamp, matt black", "أباجورة مشروم معدن، أسود مطفي",
  "Table lamp: a spun-metal mushroom dome on a slim stem and flat base, matt black, E14", "أباجورة: قبة مشروم معدن مشكل على ساق رفيعة وقاعدة مسطحة، أسود مطفي، E14",
  {"metal": [MBK, PWH, BRS, CHRM], "bulb": [BLB]}, LIV + BED + OFF, 690)
N("TLP-CUB-MDR-020", "table_lamp", "table_lamp_cube_glass", "Opal glass cube table lamp", "أباجورة مكعب زجاج أوبال",
  "Table lamp: a 20 cm cube of opal glass on a thin square black metal tray base, LED", "أباجورة: مكعب زجاج أوبال 20 سم على قاعدة صينية معدن أسود مربعة رفيعة، LED",
  {"glass": [GOP], "metal": [MBK, BRS, CHRM]}, LIV + BED, 590)
N("TLP-CNS-MDR-055", "table_lamp", "table_lamp_cone_stem", "Cone-shade table lamp on a marble base", "أباجورة بأباجورة مخروط على قاعدة رخام",
  "Table lamp: an upturned tapered white linen shade on a thin chrome stem from a black marble cylinder base, E27",
  "أباجورة: أباجورة كتان أبيض مخروط مقلوب على ساق كروم رفيعة من قاعدة أسطوانة رخام أسود، E27",
  {"base": [SBLK, SWHT, CON], "metal": [CHRM, MBK, BRS], "shade": [WHT, CHF], "bulb": [BLB]}, LIV + BED, 950)
N("TLP-ARC-MDR-045", "table_lamp", "table_lamp_arc_disc", "Quarter-arc disc table lamp, brushed brass", "أباجورة ربع قوس بديسك، نحاس مطفي",
  "Table lamp: a quarter-circle flat brushed-brass arm rising from a disc base to a small downward disc shade, LED",
  "أباجورة: دراع نحاس مطفي مسطح ربع دايرة طالع من قاعدة ديسك لحد ديسك صغير نوره لتحت، LED",
  {"metal": [BRS, MBK, CHRM], "glass": [GOP]}, LIV + BED + OFF, 820)
N("PND-CYL-MDR-012", "pendant", "pendant_cylinder_tube", "Slim cylinder pendant, matt black", "نجفة أسطوانة رفيعة، أسود مطفي",
  "Pendant: a slim 12 cm vertical matt black cylinder open at the bottom with a recessed opal disc, LED; hung singly or in rows",
  "نجفة: أسطوانة رفيعة 12 سم أسود مطفي مفتوحة من تحت بديسك أوبال داخل، LED؛ بتتعلق لوحدها أو في صف",
  {"metal": [MBK, PWH, BRS], "glass": [GOP], "base": [MBK, PWH]}, DIN + BED + OFF, 520)
N("PND-SCR-MDR-070", "pendant", "pendant_saucer_wide", "Wide saucer pendant, white", "نجفة صحن عريض، أبيض",
  "Pendant: a wide 70 cm shallow saucer of spun steel in matt white with an opal disc closing the opening, E27",
  "نجفة: صحن عريض 70 سم قليل العمق حديد مشكل أبيض مطفي وديسك أوبال قافل الفتحة، E27",
  {"metal": [PWH, MBK, PCH], "glass": [GOP], "base": [PWH, MBK]}, DIN + LIV, 1250)
N("PND-LIN-MDR-120", "pendant", "pendant_linear_bar", "Linear LED bar pendant, black", "نجفة بار LED طولية، أسود",
  "Linear pendant: a slim 1.2 m black aluminium bar with an opal LED diffuser, hung on two fine wires over a dining table, dimmable",
  "نجفة طولية: بار ألومنيوم أسود رفيع 1.2 متر بناشر LED أوبال، متعلق بسلكين رفيعين فوق ترابيزة السفرة، بيتعتم",
  {"metal": [MBK, PWH, BRS], "glass": [GOP], "base": [MBK, PWH]}, DIN + OFF, 1650)
N("PND-GCY-MDR-018", "pendant", "pendant_glass_cylinder", "Ribbed glass cylinder pendant, chrome cap", "نجفة أسطوانة زجاج مضلع، غطا كروم",
  "Pendant: a clear glass cylinder with a polished chrome cap and an exposed filament lamp, E27",
  "نجفة: أسطوانة زجاج شفاف بغطا كروم لامع ولمبة فتيلة ظاهرة، E27",
  {"glass": [CLR, BRZ], "metal": [CHRM, MBK, BRS], "bulb": [BLB], "base": [CHRM, MBK]}, DIN + ENT, 690)
N("MIR-ARS-MDR-070", "mirror", "mirror_arch_slim", "Slim-framed arched mirror, black", "مراية قوس بفريم رفيع، أسود",
  "Wall mirror: a tall round-headed mirror in a 12 mm matt black steel frame", "مراية حيطة: مراية طويلة راسها قوس في فريم حديد أسود مطفي 12 مم",
  {"glass": [MIR], "metal": [MBK, BRS, CHRM]}, ENT + BED + BTH, 1350)
N("MIR-OFS-MDR-060", "mirror", "mirror_offset_rect", "Offset-panel mirror, terracotta border", "مراية بلوح مزاح، حرف طوبي",
  "Wall mirror: a frameless rectangle laid over a slightly offset lacquered panel that shows as a coloured border on two sides",
  "مراية حيطة: مستطيل من غير فريم فوق لوح لاكيه مزاح سنة فبيبان كحرف ملون من ناحيتين",
  {"glass": [MIR], "panel": [TERP, PBK, GRG]}, ENT + BED, 1050)
N("MIR-SHF-MDR-070", "mirror", "mirror_round_shelf", "Round mirror with walnut ledge", "مراية مدورة برف جوز",
  "Wall mirror: a round frameless mirror with a thin walnut shelf ledge across its lower third", "مراية حيطة: مراية مدورة من غير فريم برف جوز رفيع معدي على التلت اللي تحت",
  {"glass": [MIR], "wood": [WAL, SMK, PBK]}, ENT + BTH + BED, 1150)
N("ART-CIR-MDR-080", "wall_art", "art_relief_circles", "White relief art, overlapping circles", "لوحة بارزة بيضا، دواير متداخلة",
  "Wall art: a white panel with a raised relief of overlapping circles in a slim black float frame", "لوحة حيطة: لوح أبيض عليه دواير بارزة متداخلة في فريم أسود رفيع",
  {"panel": [PWH, GRG], "relief": [PWH, GRG], "frame": [PBK, WAL, BRS]}, LIV + BED + OFF, 1450)
N("ART-STR-MDR-120", "wall_art", "art_panel_stripes", "Colour-band canvas, grey and terracotta", "لوحة كانفاس بأشرطة ألوان، رمادي وطوبي",
  "Wall art: a stretched canvas of broad horizontal colour bands (printed), deep stretcher, no frame", "لوحة حيطة: كانفاس مشدود بأشرطة ألوان أفقية عريضة (مطبوع)، شاسيه عميق، من غير فريم",
  {"canvas": [PWH, GRG], "band": [TERP, PCH, GRG]}, LIV + OFF + DIN, 1250)
N("ART-TRP-MDR-150", "wall_art", "art_triptych_shapes", "Geometric triptych, black and white", "لوحة 3 أجزاء هندسية، أسود وأبيض",
  "Wall art: three square framed panels in a row, each with one flat geometric shape (circle, half-circle, square) in black on white",
  "لوحة حيطة: 3 لوحات مربعة في صف، كل واحدة عليها شكل هندسي مسطح واحد (دايرة، نص دايرة، مربع) أسود على أبيض",
  {"panel": [PWH, GRG], "shape": [PBK, TERP, BRS], "frame": [PBK, WAL]}, LIV + DIN + OFF, 1650)
N("VAS-CYL-MDR-055", "vase", "vase_cylinder_tall", "Tall cylinder vase, matt black", "فازة أسطوانة طويلة، أسود مطفي",
  "Tall straight cylinder vase in matt black glazed ceramic", "فازة أسطوانة طويلة مستقيمة سيراميك مزجج أسود مطفي", {"ceramic": [PBK, CER, CON]}, LIV + ENT + DIN, 420)
N("VAS-GEO-MDR-034", "vase", "vases_geometric_trio", "Three geometric vases, white", "3 فازات هندسية، أبيض",
  "Three vases of pure solids (sphere with a short neck, cone, squat cylinder) in matt white ceramic", "3 فازات بأشكال هندسية بحتة (كورة برقبة قصيرة، مخروط، أسطوانة قصيرة) سيراميك أبيض مطفي",
  {"ceramic": [CER, PBK, CON]}, LIV + DIN + BED, 520)
N("PLT-CYL-MDR-040", "planter", "planter_cylinder_stand", "Cylinder planter on a steel stand", "قصرية أسطوانة على حامل حديد",
  "Indoor planter: a straight concrete-look fibrestone cylinder pot in a slim four-leg black steel stand (shown empty)", "قصرية داخلية: أسطوانة فايبر ستون شكل الخرسانة في حامل حديد أسود رفيع بـ4 رجول (معروضة فاضية)",
  {"pot": [CON, PWH, PBK, TERC], "metal": [MBK, BRS]}, LIV + ENT + OFF, 650)
N("PLT-TRG-MDR-090", "planter", "planter_trough", "Trough planter, charcoal", "قصرية مستطيلة، فحمي",
  "Indoor planter: a long rectangular trough in charcoal fibrestone on a recessed plinth (shown empty)", "قصرية داخلية: حوض مستطيل طويل فايبر ستون فحمي على قاعدة داخلة (معروضة فاضية)",
  {"pot": [PCH, CON, PWH]}, LIV + ENT, 890)
N("TRY-LEA-MDR-045", "tray", "tray_round_leather", "Round leather valet tray, black", "صينية جلد مدورة، أسود",
  "Round valet tray in stitched black leather with a soft upturned rim", "صينية مدورة جلد أسود مخيط بحرف طري مرفوع", {"leather": [LBK, LTN, LGR]}, ENT + BED + LIV, 290)
N("CDL-RNG-MDR-030", "candle_holder", "candle_holder_ring", "Ring candle holder with five tapers, brass", "شمعدان حلقة بـ5 شمع رفيع، نحاس",
  "Candle holder: a flat brushed-brass ring carrying five taper candles in small cups", "شمعدان: حلقة نحاس مطفي مسطحة شايلة 5 شمعات رفيعة في كوبايات صغيرة",
  {"metal": [BRS, MBK, SST], "wax": [WAX]}, DIN + LIV, 390)
N("DEC-BKS-MDR-030", "bookends", "bookends_slab", "L-slab bookends, black marble", "حاملات كتب L، رخام أسود",
  "Pair of heavy L-shaped bookends in black marble", "زوج حاملات كتب تقيلة على شكل L رخام أسود", {"stone": [SBLK, SWHT, TRV, CON]}, OFF + LIV, 340)
N("SHF-BOX-MDR-060", "wall_shelf", "wall_shelf_box", "Box wall shelf with divider, white", "رف حيطة صندوق بفاصل، أبيض",
  "Wall shelf: an open white-lacquered box with one off-centre divider, hung on a hidden cleat", "رف حيطة: صندوق مفتوح لاكيه أبيض بفاصل واحد مش في النص، متعلق على كلات مخفي",
  {"wood": [PWH, PBK, WAL]}, LIV + BED + OFF, 420)
N("DEC-MAG-MDR-040", "magazine_rack", "magazine_rack_steel", "Steel rod magazine rack with leather sling", "حامل مجلات أسياخ حديد بحزام جلد",
  "Magazine rack: a bent black steel rod frame on two loop legs holding a black leather sling", "حامل مجلات: فريم أسياخ حديد أسود متني على رجلين حلقة شايل حزام جلد أسود",
  {"metal": [MBK, BRS], "leather": [LBK, LTN]}, LIV + OFF, 450)
N("CTB-SQL-MDR-120", "coffee_table", "coffee_square_low", "Large low square coffee table, travertine", "ترابيزة قهوة مربعة كبيرة واطية، ترافرتين",
  "Low square coffee table, 120 cm: travertine top chamfered underneath over a smaller white base box with a shadow gap",
  "ترابيزة قهوة مربعة واطية 120 سم: سطح ترافرتين مشطوف من تحت فوق قاعدة صندوق أصغر بيضا بفاصل ضل",
  {"top": [TRV, SWHT, SBLK], "base": [PWH, PBK]}, LIV, 5400, params={"S": 1.20}, clr=C(0.45, 0.45, 0.45, 0.45))
N("PND-CYL-MDR-016", "pendant", "pendant_cylinder_tube", "Wider cylinder pendant, brushed brass", "نجفة أسطوانة أعرض، نحاس مطفي",
  "Pendant: a 16 cm brushed-brass cylinder open at the bottom with a recessed opal disc, LED", "نجفة: أسطوانة نحاس مطفي 16 سم مفتوحة من تحت بديسك أوبال داخل، LED",
  {"metal": [BRS, MBK], "glass": [GOP], "base": [BRS, MBK]}, DIN + BED, 640, params={"Dm": 0.16, "L": 0.30})
N("BEN-WTF-MDR-180", "bench", "bench_waterfall", "Long waterfall bench, walnut", "بنش ووترفول طويل، جوز",
  "Waterfall bench, 180 cm: one continuous 4 cm walnut board folding down at both ends, hidden steel stretcher", "بنش ووترفول 180 سم: لوح جوز 4 سم متصل بينزل للأرض من الطرفين، بعارضة حديد مخفية",
  {"wood": [WAL, PBK, SMK], "metal": [MBK]}, DIN + ENT, 2600, params={"W": 1.80}, clr=C(0.5), seats=3, seat_h=0.45)
N("MIR-ARS-MDR-090", "mirror", "mirror_arch_slim", "Wide arched floor-length mirror, brass", "مراية قوس عريضة بالطول، نحاس",
  "Wall mirror: a 90 x 190 cm round-headed mirror in a 12 mm brushed-brass frame; fix to the wall", "مراية حيطة: مراية 90 × 190 سم راسها قوس في فريم نحاس مطفي 12 مم؛ لازم تتثبت في الحيطة",
  {"glass": [MIR], "metal": [BRS, MBK]}, ENT + BED, 2100, params={"W": 0.90, "H": 1.90})
N("VAS-CYL-MDR-035", "vase", "vase_cylinder_tall", "Short wide cylinder vase, white", "فازة أسطوانة قصيرة عريضة، أبيض",
  "Short wide cylinder vase, 22 x 35 cm, matt white glazed ceramic", "فازة أسطوانة قصيرة عريضة 22 × 35 سم، سيراميك مزجج أبيض مطفي", {"ceramic": [CER, PBK, CON]}, LIV + DIN, 360, params={"Dm": 0.22, "H": 0.35})

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "33-modern-accents", "items": items}, open(os.path.join(HERE, "batch_33_modern_accents.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
