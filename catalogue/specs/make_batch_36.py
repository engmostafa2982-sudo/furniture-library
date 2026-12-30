"""Writes batch_36_modern_bedroom_decor.json: 40 modern pieces from 21 new builders in
tools/procedural/modern_b36.py (beds, bedside tables, a glass-door wardrobe, dressing table with
mirror, bed-end bench, lighting, mirrors, wall art and decor); 18 are second sizes or finishes.
Run: python3 -I catalogue/specs/make_batch_36.py. All prices are estimates (price_est)."""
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

SEC.update({"bed": "furniture", "nightstand": "furniture", "wall_nightstand": "furniture", "wardrobe": "furniture",
            "dressing_table": "furniture", "bench": "furniture", "pendant": "lighting", "table_lamp": "lighting",
            "wall_light": "lighting", "floor_lamp": "lighting", "mirror": "decor", "wall_art": "decor", "sculpture": "decor",
            "books": "decor", "lantern": "decor"})
CHRF, GRGW, IVRF, SNDF = "MAT-FAB-CHR-066", "MAT-FAB-GRG-066", "MAT-FAB-WHT-066", "MAT-FAB-SND-066"
BCLO, BCLC = "MAT-BCL-OAT-001", "MAT-BCL-CHR-001"
PLST = "MAT-PNT-GRG-001" if False else PWH
BD = {"bedding": [WHT, STN, OAT], "cushion": [CHF, FOG, STN, VBK]}

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod="modern_b36", fam="MOD", seats=seats, seat_h=seat_h)

BC = C(0.7, 0.0, 0.6, 0.6)
# ---------------------------------------------------------------- beds
N("BED-PLN-MDR-180", "bed", "bed_plinth_recessed", "Floating platform bed, charcoal, 180 x 200", "سرير منصة طاير، فحمي، 180 × 200",
  "Platform bed for a 180 x 200 cm mattress: a solid upholstered surround on a deeply recessed black plinth so it seems to float, tall plain headboard panel, in charcoal fabric (shown with bedding)",
  "سرير منصة لمرتبة 180 × 200 سم: إطار منجد مصمت على قاعدة سودا داخلة جداً فيبان طاير، ضهر عالي سادة، قماش فحمي (معروض بالمفارش)",
  {"fabric": [CHRF, GRGW, BCL, VSLT], "base": [PBK, MBK], **BD}, BED, 6900, clr=BC)
N("BED-PLN-MDR-160", "bed", "bed_plinth_recessed", "Floating platform bed, greige, 160 x 200", "سرير منصة طاير، جريج، 160 × 200",
  "Platform bed for a 160 x 200 cm mattress: upholstered surround and tall headboard in greige on a recessed black plinth (shown with bedding)",
  "سرير منصة لمرتبة 160 × 200 سم: إطار وضهر عالي منجد جريج على قاعدة سودا داخلة (معروض بالمفارش)",
  {"fabric": [GRGW, BCL, CHRF], "base": [PBK], **BD}, BED, 5900, {"W": 1.60}, clr=BC)
N("BED-PLN-MDR-200", "bed", "bed_plinth_recessed", "Floating platform bed, ivory boucle, king 200 x 200", "سرير منصة طاير، بوكليه أوف وايت، كينج 200 × 200",
  "King platform bed for a 200 x 200 cm mattress: ivory boucle surround and headboard on a recessed black plinth (shown with bedding)",
  "سرير منصة كينج لمرتبة 200 × 200 سم: إطار وضهر بوكليه أوف وايت على قاعدة سودا داخلة (معروض بالمفارش)",
  {"fabric": [BCL, BCLO, GRGW], "base": [PBK], **BD}, BED, 8200, {"W": 2.00, "H": 1.10}, clr=BC)
N("BED-CNP-MDR-180", "bed", "bed_steel_canopy", "Steel canopy bed, black, 180 x 200", "سرير بأعمدة حديد (كانوبي)، أسود، 180 × 200",
  "Canopy bed for a 180 x 200 cm mattress: thin black square-tube steel half-tester frame: head posts carrying a top frame 70 cm over the head end, low foot posts, walnut platform and a greige headboard pad (shown with bedding)",
  "سرير كانوبي لمرتبة 180 × 200 سم: فريم حديد أسود مربع رفيع نص كانوبي: عمودين عند الراس شايلين فريم فوق 70 سم فوق الراس وعمودين واطيين عند الرجلين، منصة جوز وخدادية ضهر جريج (معروض بالمفارش)",
  {"metal": [MBK, BRS, PWH], "wood": [WAL, SMK, PBK, OAK], "fabric": [GRGW, CHRF, BCL], **BD}, BED, 7400, clr=BC)
N("BED-CNP-MDR-160", "bed", "bed_steel_canopy", "Steel canopy bed, brass, 160 x 200", "سرير كانوبي حديد، نحاسي، 160 × 200",
  "Canopy bed for a 160 x 200 cm mattress: brushed-brass finish steel half-tester frame over the head end with low foot posts, black-stained platform, ivory headboard pad (shown with bedding)",
  "سرير كانوبي لمرتبة 160 × 200 سم: فريم حديد بلون نحاس مطفي نص كانوبي فوق الراس وعمودين واطيين عند الرجلين، منصة مصبوغة أسود، خدادية ضهر أوف وايت (معروض بالمفارش)",
  {"metal": [BRS, MBK], "wood": [PBK, WAL], "fabric": [BCL, IVRF], **BD}, BED, 6900, {"W": 1.60}, clr=BC)
N("BED-WNG-MDR-180", "bed", "bed_wing_headboard", "Wing-headboard bed, slate velvet, 180 x 200", "سرير بضهر بأجنحة، قطيفة سليت، 180 × 200",
  "Bed for a 180 x 200 cm mattress: a wide upholstered headboard wrapping forward in two short wings, slim upholstered frame, low black legs, in slate velvet (shown with bedding)",
  "سرير لمرتبة 180 × 200 سم: ضهر منجد عريض بيلف لقدام بجناحين قصيرين، إطار منجد رفيع، رجول سودا واطية، قطيفة سليت (معروض بالمفارش)",
  {"fabric": [VSLT, GRGW, BCL, VTAU], "metal": [MBK, BRS], **BD}, BED, 7600, clr=BC)
N("BED-WNG-MDR-160", "bed", "bed_wing_headboard", "Wing-headboard bed, oat boucle, 160 x 200", "سرير بضهر بأجنحة، بوكليه شوفاني، 160 × 200",
  "Bed for a 160 x 200 cm mattress: winged upholstered headboard and slim frame in oat boucle on low brass legs (shown with bedding)",
  "سرير لمرتبة 160 × 200 سم: ضهر منجد بأجنحة وإطار رفيع بوكليه شوفاني على رجول نحاس واطية (معروض بالمفارش)",
  {"fabric": [BCLO, BCL], "metal": [BRS, MBK], **BD}, BED, 6700, {"W": 1.60, "H": 1.10}, clr=BC)
# ---------------------------------------------------------------- bedside / storage
N("NST-DRM-MDR-045", "nightstand", "nightstand_drum", "Drum bedside table, black oak", "كومودينو أسطوانة، بلوط أسود",
  "Bedside table: a round drum in black-stained oak with an open front niche shelf, on a recessed base ring", "كومودينو: أسطوانة بلوط مصبوغ أسود بفتحة رف مفتوحة قدام، على قاعدة حلقة داخلة",
  {"body": [PBK, WAL, PWH, SMK], "base": [PBK, MBK]}, BED, 1150)
N("NST-DRM-MDR-040", "nightstand", "nightstand_drum", "Small drum bedside table, white", "كومودينو أسطوانة صغير، أبيض",
  "Bedside table: a 40 cm white lacquered drum with an open niche, on a recessed base ring", "كومودينو: أسطوانة 40 سم لاكيه أبيض بفتحة مفتوحة، على قاعدة حلقة داخلة",
  {"body": [PWH, PBK], "base": [PWH, PBK]}, BED, 980, {"Dm": 0.40, "H": 0.50})
N("NSW-DRW-MDR-045", "wall_nightstand", "nightstand_wall_drawer", "Floating bedside drawer, walnut", "درج كومودينو معلق، جوز",
  "Floating bedside drawer: a single wall-hung walnut box with a push-open drawer and a slim overhanging top; mount at about 45 cm",
  "درج كومودينو معلق: صندوق جوز واحد على الحيطة بدرج بالضغط وسطح رفيع طالع سنة؛ يتركب على 45 سم تقريباً",
  {"body": [WAL, PBK, PWH, OAK], "top": [WAL, SBLK, SWHT]}, BED, 690)
N("NSW-DRW-MDR-055", "wall_nightstand", "nightstand_wall_drawer", "Wide floating bedside drawer, black and marble", "درج كومودينو معلق عريض، أسود ورخام",
  "Floating bedside drawer 55 cm: black lacquered box with a push-open drawer and a white marble top", "درج كومودينو معلق 55 سم: صندوق لاكيه أسود بدرج بالضغط وسطح رخام أبيض",
  {"body": [PBK, PWH], "top": [SWHT, TRV]}, BED, 950, {"W": 0.55, "D": 0.35})
N("NST-FRT-MDR-045", "nightstand", "nightstand_frame_tray", "Steel frame bedside table with tray top, black and walnut", "كومودينو فريم حديد بسطح صينية، أسود وجوز",
  "Bedside table: open black square-bar steel frame with a walnut tray top and lower walnut shelf", "كومودينو: فريم حديد أسود مربع مفتوح بسطح صينية جوز ورف جوز تحت",
  {"metal": [MBK, BRS, PWH], "top": [WAL, PBK, PWH]}, BED + LIV, 790)
N("NST-FRT-MDR-040", "nightstand", "nightstand_frame_tray", "Steel frame bedside table, white", "كومودينو فريم حديد، أبيض",
  "Bedside table 40 cm: white steel frame with a white lacquered tray top and shelf", "كومودينو 40 سم: فريم حديد أبيض بسطح صينية ورف لاكيه أبيض",
  {"metal": [PWH, MBK], "top": [PWH, OAK]}, BED, 690, {"W": 0.40, "D": 0.35, "H": 0.52})
N("WRD-GLS-MDR-120", "wardrobe", "wardrobe_glass_doors", "Smoked-glass wardrobe, two doors, black", "دولاب زجاج مدخن، ضلفتين، أسود",
  "Wardrobe 120 cm: black case with black aluminium-framed smoked-glass hinged doors showing a hanging rail and shelves, recessed plinth",
  "دولاب 120 سم: علبة سودا بضلف زجاج مدخن بفريم ألومنيوم أسود بتبين ماسورة التعليق والرفوف، قاعدة داخلة",
  {"metal": [MBK, BRS], "glass": [BRZ, GBK, CLR], "body": [PBK, WAL, PWH]}, BED, 6900, clr=C(0.9))
N("WRD-GLS-MDR-180", "wardrobe", "wardrobe_glass_doors", "Smoked-glass wardrobe, three doors, walnut inside", "دولاب زجاج مدخن، 3 ضلف، جوز من جوا",
  "Wardrobe 180 cm: walnut case with three bronze-framed smoked-glass doors, hanging rail and shelves", "دولاب 180 سم: علبة جوز بـ3 ضلف زجاج مدخن بفريم برونزي، ماسورة تعليق ورفوف",
  {"metal": [BRS, MBK], "glass": [BRZ, GBK], "body": [WAL, PBK]}, BED, 9800, {"W": 1.80, "n": 3}, clr=C(0.9))
N("DTM-RND-MDR-100", "dressing_table", "dressing_mirror_table", "Dressing table with round mirror, walnut and brass", "تسريحة بمراية مدورة، جوز ونحاس",
  "Dressing table: slim walnut top with two drawers on four tapered legs, a 70 cm round mirror on a flat brass stand rising from the back edge",
  "تسريحة: سطح جوز رفيع بدرجين على 4 رجول مسلوبة، ومراية مدورة 70 سم على حامل نحاس مسطح طالع من الحرف اللي ورا",
  {"body": [WAL, PBK, PWH, OAK], "metal": [BRS, MBK], "glass": [MIR]}, BED, 3200, clr=C(0.8))
N("DTM-RND-MDR-090", "dressing_table", "dressing_mirror_table", "Dressing table with round mirror, white and black", "تسريحة بمراية مدورة، أبيض وأسود",
  "Dressing table 90 cm: white lacquered top and drawers on tapered legs, 60 cm round mirror on a black stand", "تسريحة 90 سم: سطح وأدراج لاكيه أبيض على رجول مسلوبة، مراية مدورة 60 سم على حامل أسود",
  {"body": [PWH, PBK], "metal": [MBK, BRS], "glass": [MIR]}, BED, 2800, {"W": 0.90, "Mh": 0.60}, clr=C(0.8))
N("BEN-BED-MDR-140", "bench", "bench_bed_end", "Channel-stitched bed-end bench, charcoal", "بنش آخر السرير بخياطة قنوات، فحمي",
  "End-of-bed bench: a long tailored top in charcoal fabric with channel stitching across it, on a slim black steel sled base",
  "بنش آخر السرير: سطح طويل مفصل قماش فحمي بخياطة قنوات بالعرض، على قاعدة زحافة حديد أسود رفيعة",
  {"fabric": [CHRF, GRGW, BCL, VSLT], "metal": [MBK, BRS]}, BED, 2100, clr=C(0.6), seats=2, seat_h=0.46)
N("BEN-BED-MDR-160", "bench", "bench_bed_end", "Bed-end bench, ivory boucle, 160 cm", "بنش آخر السرير، بوكليه أوف وايت، 160 سم",
  "End-of-bed bench 160 cm: channel-stitched ivory boucle top on a brushed-brass sled base", "بنش آخر السرير 160 سم: سطح بوكليه أوف وايت بخياطة قنوات على قاعدة زحافة نحاس مطفي",
  {"fabric": [BCL, BCLO], "metal": [BRS, MBK]}, BED, 2500, {"W": 1.60}, clr=C(0.6), seats=2, seat_h=0.46)
# ---------------------------------------------------------------- lighting
N("PND-STK-MDR-045", "pendant", "pendant_stacked_discs", "Stacked-disc pendant, matt black", "نجفة ديسكات فوق بعض، أسود مطفي",
  "Pendant: three thin spun-metal discs of falling size stacked with gaps on a central stem, matt black with an opal lamp below, E27",
  "نجفة: 3 ديسكات معدن رفيعة بأحجام بتصغر فوق بعض بفواصل على ساق في النص، أسود مطفي ولمبة أوبال تحت، E27",
  {"metal": [MBK, PWH, BRS], "glass": [GOP], "base": [MBK, PWH]}, DIN + LIV, 1250)
N("PND-STK-MDR-060", "pendant", "pendant_stacked_discs", "Large stacked-disc pendant, brass", "نجفة ديسكات كبيرة، نحاس",
  "Pendant 60 cm: three brushed-brass discs stacked on a central stem with an opal lamp below, E27", "نجفة 60 سم: 3 ديسكات نحاس مطفي فوق بعض على ساق في النص ولمبة أوبال تحت، E27",
  {"metal": [BRS, MBK], "glass": [GOP], "base": [BRS, MBK]}, DIN, 1650, {"Dm": 0.60})
N("TLP-DOM-MDR-026", "table_lamp", "table_lamp_glass_dome", "Glass dome table lamp, black base", "أباجورة قبة زجاج، قاعدة سودا",
  "Table lamp: a clear glass dome over a short black metal column with an exposed filament lamp, on a flat round base, E14",
  "أباجورة: قبة زجاج شفاف فوق عمود معدن أسود قصير ولمبة فتيلة ظاهرة، على قاعدة مدورة مسطحة، E14",
  {"glass": [CLR, BRZ], "metal": [MBK, BRS, CHRM], "bulb": [BLB]}, LIV + BED, 690)
N("WLT-SWG-MDR-055", "wall_light", "wall_swing_disc", "Swing-arm disc wall light, black", "أبليك دراع متحرك بديسك، أسود",
  "Swing-arm wall light: round wall plate, slim 55 cm pivoting arm and a downward disc head with opal diffuser, LED; for bedsides and reading",
  "أبليك دراع متحرك: قاعدة حيطة مدورة، دراع رفيع 55 سم بيلف وراس ديسك نوره لتحت بناشر أوبال، LED؛ للسراير والقراية",
  {"metal": [MBK, PWH, BRS], "glass": [GOP]}, BED + LIV + OFF, 690)
N("WLT-SWG-MDR-040", "wall_light", "wall_swing_disc", "Short swing-arm disc wall light, brass", "أبليك دراع متحرك قصير بديسك، نحاس",
  "Swing-arm wall light with a 40 cm brushed-brass arm and disc head, LED", "أبليك دراع متحرك بدراع نحاس مطفي 40 سم وراس ديسك، LED",
  {"metal": [BRS, MBK], "glass": [GOP]}, BED, 720, {"L": 0.40})
N("FLP-LAR-MDR-190", "floor_lamp", "floor_lamp_line_arc", "Line arc LED floor lamp, black", "لمبة أرضية قوس خط LED، أسود",
  "Floor lamp: one thin black line rising from a flat square steel base and bending in a smooth arc over a seat, integrated dimmable LED in the tip",
  "لمبة أرضية: خط أسود رفيع طالع من قاعدة حديد مربعة مسطحة ومتني في قوس ناعم فوق الكنبة، LED مدمج في الطرف بيتعتم",
  {"metal": [MBK, PWH, BRS], "base": [MBK, SBLK, PWH], "glass": [GOP]}, LIV, 1650)
N("FLP-LAR-MDR-170", "floor_lamp", "floor_lamp_line_arc", "Shorter line arc floor lamp, white", "لمبة أرضية قوس خط أقصر، أبيض",
  "Floor lamp: a white line arc with a shorter 90 cm reach on a white marble base, integrated LED", "لمبة أرضية: قوس خط أبيض بمدى أقصر 90 سم على قاعدة رخام أبيض، LED مدمج",
  {"metal": [PWH, MBK], "base": [SWHT, PWH], "glass": [GOP]}, LIV + BED, 1550, {"H": 1.70, "reach": 0.90})
# ---------------------------------------------------------------- mirrors / art / decor
N("MIR-ORG-MDR-070", "mirror", "mirror_organic", "Organic pebble wall mirror, frameless", "مراية حيطة شكل حصاية، من غير فريم",
  "Wall mirror: an irregular pebble-shaped frameless mirror on a slim black back panel", "مراية حيطة: مراية شكل حصاية غير منتظمة من غير فريم على لوح ضهر أسود رفيع",
  {"glass": [MIR], "panel": [PBK, PWH]}, ENT + BED + BTH, 980)
N("MIR-ORG-MDR-090", "mirror", "mirror_organic", "Large organic pebble mirror", "مراية حصاية كبيرة",
  "Wall mirror 90 x 130 cm: an irregular pebble-shaped frameless mirror on a back panel", "مراية حيطة 90 × 130 سم: مراية شكل حصاية غير منتظمة من غير فريم على لوح ضهر",
  {"glass": [MIR], "panel": [PBK, PWH]}, ENT + LIV, 1450, {"W": 0.90, "H": 1.30, "seed": 9})
N("MIR-RCT-MDR-060", "mirror", "mirror_rect_thin", "Full-length thin-frame mirror, black", "مراية بالطول بفريم رفيع، أسود",
  "Full-length wall mirror 60 x 170 cm in a 10 mm black metal frame with rounded corners; fix to the wall", "مراية حيطة بالطول 60 × 170 سم في فريم معدن أسود 10 مم بأركان مدورة؛ لازم تتثبت في الحيطة",
  {"glass": [MIR], "metal": [MBK, BRS, PWH]}, BED + ENT, 1150)
N("MIR-RCT-MDR-080", "mirror", "mirror_rect_thin", "Wide full-length mirror, brass", "مراية بالطول عريضة، نحاس",
  "Full-length wall mirror 80 x 180 cm in a 10 mm brushed-brass frame with rounded corners", "مراية حيطة بالطول 80 × 180 سم في فريم نحاس مطفي 10 مم بأركان مدورة",
  {"glass": [MIR], "metal": [BRS, MBK]}, BED + ENT, 1450, {"W": 0.80, "H": 1.80})
N("ART-WIR-MDR-070", "wall_art", "art_line_wire", "Wire line drawing in a box frame", "رسمة خط سلك في فريم بوكس",
  "Wall art: one continuous bent black wire line (an abstract flowing wave) floating in a deep white box frame", "لوحة حيطة: خط سلك أسود واحد متني (موجة تجريدية) طاير جوا فريم بوكس أبيض عميق",
  {"frame": [PWH, PBK, WAL], "panel": [PWH, GRG], "wire": [MBK, BRS]}, LIV + BED + OFF, 890)
N("ART-WIR-MDR-050", "wall_art", "art_line_wire", "Small wire line drawing, black frame", "رسمة خط سلك صغيرة، فريم أسود",
  "Wall art 50 x 65 cm: a bent brass wire line in a deep black box frame", "لوحة حيطة 50 × 65 سم: خط سلك نحاس متني في فريم بوكس أسود عميق",
  {"frame": [PBK, WAL], "panel": [PBK, PWH], "wire": [BRS, MBK]}, BED + OFF, 650, {"W": 0.50, "H": 0.65, "seed": 8})
N("ART-PLS-MDR-080", "wall_art", "art_plaster_relief", "Raked plaster relief panel, white", "لوحة جبس بارزة بخطوط، أبيض",
  "Wall art: a textured white plaster panel raked in broad horizontal ridges, in a slim oak float frame", "لوحة حيطة: لوح جبس أبيض محبب بخطوط أفقية عريضة بارزة، في فريم بلوط رفيع",
  {"frame": [OAK, WAL, PBK], "plaster": [PWH, GRG]}, LIV + BED + DIN, 1350)
N("ART-PLS-MDR-120", "wall_art", "art_plaster_relief", "Large raked plaster relief, greige", "لوحة جبس بارزة كبيرة، جريج",
  "Wall art 120 x 90 cm: greige plaster panel raked in horizontal ridges, black float frame", "لوحة حيطة 120 × 90 سم: لوح جبس جريج بخطوط أفقية بارزة، فريم أسود",
  {"frame": [PBK, WAL], "plaster": [GRG, PWH]}, LIV + DIN, 1850, {"W": 1.20, "H": 0.90})
N("SCU-SPH-MDR-034", "sculpture", "sculpture_stacked_spheres", "Stacked spheres sculpture, travertine", "مجسم كور فوق بعض، ترافرتين",
  "Sculpture: three travertine spheres of falling size balanced in a column on a flat black plinth", "مجسم: 3 كور ترافرتين بأحجام بتصغر متوازنة فوق بعض على قاعدة سودا مسطحة",
  {"stone": [TRV, SWHT, SBLK, CON], "base": [PBK, MBK]}, LIV + OFF + ENT, 690)
N("SCU-TWS-MDR-050", "sculpture", "sculpture_twist", "Twisted column sculpture, black marble", "مجسم عمود ملتوي، رخام أسود",
  "Sculpture: a square-section black marble column twisted a quarter turn, on a round base disc", "مجسم: عمود رخام أسود مقطعه مربع ملتوي ربع لفة، على قاعدة ديسك مدورة",
  {"stone": [SBLK, SWHT, TRV], "base": [MBK, BRS]}, LIV + ENT, 890)
N("SCU-TWS-MDR-035", "sculpture", "sculpture_twist", "Small twisted column, white", "عمود ملتوي صغير، أبيض",
  "Sculpture 35 cm: a white marble square column twisted a quarter turn on a brass disc", "مجسم 35 سم: عمود رخام أبيض مربع ملتوي ربع لفة على ديسك نحاس",
  {"stone": [SWHT, TRV], "base": [BRS, MBK]}, LIV + BED + OFF, 590, {"H": 0.35, "W": 0.09})
N("BKS-STK-MDR-024", "books", "books_stack_decor", "Styling book stack, grey and black covers", "رصة كتب ديكور، أغلفة رمادي وأسود",
  "Stack of four plain cloth-bound hardback books for styling shelves and tables (blank covers, no titles)", "رصة 4 كتب مجلدة قماش سادة لتنسيق الرفوف والترابيزات (أغلفة سادة من غير عناوين)",
  {"cover": [CHF, FOG, VBK, STN], "pages": [WHT]}, LIV + OFF + BED, 260)
N("LNT-TUB-MDR-018", "lantern", "lantern_tube_candle", "Glass tube hurricane lantern, black base", "فانوس أنبوبة زجاج، قاعدة سودا",
  "Hurricane lantern: a clear glass tube on a flat black metal base with an ivory pillar candle inside", "فانوس: أنبوبة زجاج شفاف على قاعدة معدن سودا مسطحة وجواه شمعة عمود أوف وايت",
  {"glass": [CLR, BRZ], "metal": [MBK, BRS], "wax": [WAX]}, LIV + DIN + ENT, 350)
N("LNT-TUB-MDR-024", "lantern", "lantern_tube_candle", "Tall glass tube lantern, brass base", "فانوس أنبوبة زجاج طويل، قاعدة نحاس",
  "Hurricane lantern 60 cm: a clear glass tube on a brushed-brass base with a pillar candle", "فانوس 60 سم: أنبوبة زجاج شفاف على قاعدة نحاس مطفي بشمعة عمود",
  {"glass": [CLR, BRZ], "metal": [BRS, MBK], "wax": [WAX]}, LIV + ENT, 450, {"Dm": 0.24, "H": 0.60})

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "36-modern-bedroom-decor", "items": items}, open(os.path.join(HERE, "batch_36_modern_bedroom_decor.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
