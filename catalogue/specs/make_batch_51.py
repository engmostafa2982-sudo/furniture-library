"""Writes batch_51_futuristic_c.json: 40 futuristic pieces (living, dining, bedroom, entrance, children,
bathroom, lighting, decor): islands, rings, glass slabs, capsules and halo lights. 24 new builders in
tools/procedural/fut_b51.py and 16 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_51.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b51"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, FUT, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, mod=mod, fam="FUT", seats=seats, seat_h=seat_h)

BD = {"bedding": [WHT, OAT, STN], "cushion": [OAT, BCL, STN, SNDF]}
SEC.update({"sofa": "furniture", "pouf": "furniture", "ottoman": "furniture", "chair": "furniture", "wall_desk": "furniture",
            "cabinet": "furniture", "console": "furniture", "bookcase": "furniture", "wall_art": "decor"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}
SEC.update({"office_chair": "furniture", "wall_shelf": "furniture", "rug": "textiles", "umbrella_stand": "decor", "vanity": "furniture",
            "mirror_cabinet": "sanitary", "floor_seat": "furniture", "throw_cushion": "textiles", "wall_art": "decor", "clock": "decor",
            "tray": "decor", "ceiling_light": "lighting", "shoe_cabinet": "furniture", "bunk_bed": "furniture"})
KB = {"bedding": [WHT, SKY, OAT], "cushion": [OAT, SGE, SKY, SNDF]}

FUT = ["modern"]
GWH, LWH, BCLG, BCLC, SLDW, SLDT = "MAT-PNT-GWH-001", "MAT-LEA-WHT-029", "MAT-BCL-GRY-001", "MAT-BCL-CHR-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001"
SEC.update({"bath": "sanitary", "vase": "decor", "sculpture": "decor", "wall_nightstand": "furniture", "tv_unit": "furniture",
            "pouf": "furniture", "stool": "furniture", "floor_lamp": "lighting", "vanity": "furniture", "sofa": "furniture"})
SH = lambda first=GWH: [first] + [m for m in (GWH, GBK, SLDW) if m != first]
UP = lambda first=LWH: [first] + [m for m in (LWH, BCLG, FOG, LBK, VGR) if m != first]
BDF = {"bedding": [WHT, FOG, STN], "cushion": [FOG, BCLG, LWH]}
FUT = ["modern"]
GWH, LWH, BCLG, BCLC, SLDW, SLDT = "MAT-PNT-GWH-001", "MAT-LEA-WHT-029", "MAT-BCL-GRY-001", "MAT-BCL-CHR-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001"
SEC.update({"bath": "sanitary", "vase": "decor", "sculpture": "decor", "wall_nightstand": "furniture", "tv_unit": "furniture",
            "pouf": "furniture", "stool": "furniture", "floor_lamp": "lighting", "vanity": "furniture", "sofa": "furniture"})
SH = lambda first=GWH: [first] + [m for m in (GWH, GBK, SLDW) if m != first]
UP = lambda first=LWH: [first] + [m for m in (LWH, BCLG, FOG, LBK, VGR) if m != first]
BDF = {"bedding": [WHT, FOG, STN], "cushion": [FOG, BCLG, LWH]}
SEC.update({"chaise_longue": "furniture", "wall_console": "furniture", "planter": "decor", "basin": "sanitary", "kids_bed": "furniture"})
KIDS = ["children_bedroom"]
KBF = {"bedding": [WHT, FOG, "MAT-FAB-SKY-066"], "cushion": [FOG, "MAT-FAB-SKY-066", BCLG]}
SEC.update({"ottoman": "furniture", "dresser": "furniture", "dressing_table": "furniture", "coat_stand": "furniture",
            "clock": "decor", "kids_desk": "furniture", "kids_chair": "furniture", "wc_wall_hung": "sanitary", "wall_shoe_cabinet": "furniture"})
# ---------------------------------------------------------------- living
N("SOF-ISL-FUT-260", "sofa", "sofa_island_low", "Low island sofa with bolster back", "كنبة جزيرة واطية بضهر مخدة أسطوانة",
  "Island sofa: a deep low armless seat in white leather on a recessed LED-lit plinth, with one long round bolster resting on a slim gloss backrest blade",
  "كنبة جزيرة: قعدة عميقة واطية من غير مساند جلد أبيض على قاعدة داخلة منورة LED، بمخدة أسطوانة طويلة ساندة على شفرة ضهر لامعة رفيعة",
  {"fabric": UP(), "shell": SH(), "base": [BLK, CHRM], "light": [GOP]}, LIV + ["majlis"], 13800, clr=C(0.8), seats=3, seat_h=0.38)
N("SOF-ISL-FUT-320", "sofa", "sofa_island_low", "Long island sofa, grey boucle and black", "كنبة جزيرة طويلة، بوكليه رمادي وأسود",
  "Island sofa 320 cm: the low island sofa in grey boucle with a black gloss blade", "كنبة جزيرة 320 سم: نفس الكنبة الجزيرة بوكليه رمادي بشفرة أسود لامع",
  {"fabric": UP(BCLG), "shell": SH(GBK), "base": [BLK, CHRM], "light": [GOP]}, LIV + ["majlis"], 16900, {"W": 3.20, "D": 1.20}, clr=C(0.8), seats=4, seat_h=0.38)
N("ARM-SSW-FUT-080", "armchair", "armchair_shell_swivel", "Gloss shell swivel lounge chair", "فوتيه قشرة لامع دوار",
  "Swivel lounge chair: a gloss-white C-shaped outer shell wrapping an upholstered white leather seat and back, on a polished disc swivel base",
  "فوتيه دوار: قشرة خارجية لامعة على شكل C ملفوفة حوالين قعدة وضهر جلد أبيض منجد، على قاعدة قرص مصقولة بتلف",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, SST, BLK]}, LIV + BED, 6200, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-SSW-FUT-086", "armchair", "armchair_shell_swivel", "Gloss shell swivel chair, black and grey", "فوتيه قشرة دوار، أسود ورمادي",
  "Swivel lounge chair 86 cm: the shell swivel in black gloss with a grey boucle interior", "فوتيه دوار 86 سم: نفس الفوتيه القشرة أسود لامع من برا وبوكليه رمادي من جوا",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [CHRM, BLK]}, LIV + OFF, 6600, {"W": 0.86, "D": 0.82}, clr=C(0.6), seats=1, seat_h=0.40)
N("POF-DSC-FUT-070", "ottoman", "ottoman_disc_float", "Floating disc ottoman, white leather", "أوتومان قرص طاير، جلد أبيض",
  "Ottoman: a thick round upholstered disc on a smaller polished disc base, so it hovers", "أوتومان: قرص منجد مدور سميك على قاعدة قرص مصقول أصغر، فيبان طاير",
  {"fabric": UP(), "metal": [CHRM, BLK]}, LIV + BED, 1900, clr=C(0.4))
N("POF-DSC-FUT-050", "ottoman", "ottoman_disc_float", "Small floating disc ottoman, grey boucle", "أوتومان قرص طاير صغير، بوكليه رمادي",
  "Ottoman 50 cm: the floating disc in grey boucle", "أوتومان 50 سم: نفس القرص الطاير بوكليه رمادي",
  {"fabric": UP(BCLG), "metal": [CHRM, BLK]}, LIV + BED + KIDS, 1450, {"Dm": 0.50, "H": 0.42}, clr=C(0.4))
N("STB-CNG-FUT-045", "side_table", "side_cone_glass", "Cone and glass side table, chrome", "ترابيزة جنب مخروط وزجاج، كروم",
  "Side table: a clear glass disc top on a slender inverted polished cone", "ترابيزة جنب: سطح قرص زجاج شفاف على مخروط مقلوب رفيع مصقول",
  {"glass": [CLR], "metal": [CHRM, BLK, SST]}, LIV + BED, 1100, clr=C(0.2))
N("STB-CNG-FUT-055", "side_table", "side_cone_glass", "Tall cone and glass side table, black", "ترابيزة جنب مخروط وزجاج عالية، أسود",
  "Side table 55 cm: the cone table in black with a clear glass top", "ترابيزة جنب 55 سم: نفس الترابيزة المخروط أسود بسطح زجاج شفاف",
  {"glass": [CLR], "metal": [BLK, CHRM]}, LIV + BED + OFF, 1150, {"Dm": 0.55, "H": 0.60}, clr=C(0.2))
N("CNS-GWF-FUT-120", "console", "console_glass_waterfall", "Glass waterfall console with chrome shelf", "كونسول زجاج شلال برف كروم",
  "Console: a waterfall of 12 mm clear glass, top and two legs in one bent line, with a polished floating shelf between the legs",
  "كونسول: شلال زجاج شفاف 12 مم، السطح والرجلين في خط واحد متني، برف مصقول طاير بين الرجلين",
  {"glass": [CLR], "metal": [CHRM, BLK]}, ENT + LIV, 3400, clr=C(0.4))
N("TVU-MWP-FUT-240", "tv_unit", "media_wall_panel", "Gloss media wall with floating drawer", "حيطة تلفزيون لامعة بدرج طاير",
  "Media wall: a full gloss-white wall panel with a soft-cornered floating media drawer and a recessed LED line above it",
  "حيطة تلفزيون: لوح حيطة كامل أبيض لامع بدرج ميديا طاير بأركان ناعمة وخط LED غاطس فوقه",
  {"panel": SH(), "shell": SH(GBK), "light": [GOP]}, LIV + BED, 9800, clr=C(0.5))
N("TVU-MWP-FUT-300", "tv_unit", "media_wall_panel", "Wide gloss media wall, black and white", "حيطة تلفزيون لامعة عريضة، أسود وأبيض",
  "Media wall 300 cm: the media wall in black gloss with a white floating drawer", "حيطة تلفزيون 300 سم: نفس الحيطة أسود لامع بدرج طاير أبيض",
  {"panel": SH(GBK), "shell": SH(), "light": [GOP]}, LIV + ["majlis"], 12400, {"W": 3.00, "H": 1.80}, clr=C(0.5))
# ---------------------------------------------------------------- dining
N("DTB-RNG-FUT-130", "dining_table", "dining_ring_base", "Round glass table on crossed rings", "ترابيزة سفرة زجاج مدورة على حلقات متقاطعة",
  "Round dining table: a 15 mm clear glass top on two vertical polished rings crossing at right angles", "ترابيزة سفرة مدورة: سطح زجاج شفاف 15 مم على حلقتين رأسيتين مصقولين متقاطعين بزاوية قايمة",
  {"glass": [CLR], "metal": [CHRM, BLK, SST]}, DIN, 7400, clr=C(0.8, 0.8, 0.8, 0.8), seats=4)
N("DTB-RNG-FUT-110", "dining_table", "dining_ring_base", "Small round glass ring table, black", "ترابيزة زجاج مدورة صغيرة على حلقات، أسود",
  "Round dining table 110 cm: the ring-base table on black rings", "ترابيزة سفرة مدورة 110 سم: نفس الترابيزة على حلقات سودا",
  {"glass": [CLR], "metal": [BLK, CHRM]}, DIN + OFF, 6200, {"Dm": 1.10}, clr=C(0.8, 0.8, 0.8, 0.8), seats=4)
N("BEN-CPD-FUT-160", "bench", "bench_capsule_dining", "Capsule dining bench on hoops", "بنش سفرة كبسولة على حلقات",
  "Dining bench: a gloss capsule seat slab on two polished hoop legs", "بنش سفرة: لوح قعدة كبسولة لامع على رجلين حلقات مصقولة",
  {"shell": SH(), "metal": [CHRM, BLK]}, DIN + ENT, 2600, clr=C(0.5), seats=3, seat_h=0.46)
N("BEN-CPD-FUT-120", "bench", "bench_capsule_dining", "Short capsule bench, black", "بنش كبسولة قصير، أسود",
  "Bench 120 cm: the capsule bench in black gloss", "بنش 120 سم: نفس البنش الكبسولة أسود لامع",
  {"shell": SH(GBK), "metal": [CHRM, BLK]}, DIN + ENT + BED, 2200, {"W": 1.20}, clr=C(0.5), seats=2, seat_h=0.46)
# ---------------------------------------------------------------- bedroom
N("DRS-CPS-FUT-140", "dresser", "dresser_capsule", "Capsule dresser, gloss white", "دريسر كبسولة، أبيض لامع",
  "Dresser: a soft-cornered gloss chest with three full-width push-open drawers marked by fine grooves, on a recessed polished plinth",
  "دريسر: صندوق لامع بأركان ناعمة بـ3 أدراج بعرضه بتتفتح بالضغط معلمة بحزوز رفيعة، على قاعدة مصقولة داخلة",
  {"shell": SH(), "base": [CHRM, BLK]}, BED, 5400, clr=C(0.6))
N("DRS-CPS-FUT-100", "dresser", "dresser_capsule", "Tall capsule chest, black", "شيفونيرة كبسولة عالية، أسود",
  "Chest 100 cm: the capsule dresser, taller with five drawers, in black gloss", "شيفونيرة 100 سم: نفس الدريسر الكبسولة أعلى بـ5 أدراج أسود لامع",
  {"shell": SH(GBK), "base": [CHRM, BLK]}, BED, 4900, {"W": 1.00, "H": 1.20, "rows": 5}, clr=C(0.6))
N("DTM-HLO-FUT-100", "dressing_table", "dressing_halo_mirror", "Dressing table with halo mirror", "تسريحة بمراية هالة",
  "Dressing table: a slim gloss capsule top with a drawer on polished rod legs, with a round LED halo mirror standing on its back edge",
  "تسريحة: سطح كبسولة لامع رفيع بدرج على رجول أسياخ مصقولة، ومراية مدورة بهالة LED واقفة على حرفها الخلفي",
  {"shell": SH(), "metal": [CHRM, BLK], "glass": [MIR], "light": [GOP]}, BED, 4600, clr=C(0.8))
N("BEN-FLC-FUT-140", "bench", "bench_float_capsule", "Floating capsule bed-end bench", "بنش آخر السرير كبسولة طاير",
  "Bed-end bench: a white leather capsule cushion on a gloss capsule shell that hovers over a recessed polished plinth",
  "بنش آخر السرير: مخدة كبسولة جلد أبيض على قشرة كبسولة لامعة طايرة فوق قاعدة مصقولة داخلة",
  {"fabric": UP(), "shell": SH(), "base": [CHRM, BLK]}, BED + ENT, 2900, clr=C(0.5), seats=2, seat_h=0.45)
N("BEN-FLC-FUT-160", "bench", "bench_float_capsule", "Long floating capsule bench, grey and black", "بنش كبسولة طاير طويل، رمادي وأسود",
  "Bench 160 cm: the floating capsule bench with a grey boucle cushion on black gloss", "بنش 160 سم: نفس البنش بمخدة بوكليه رمادي على أسود لامع",
  {"fabric": UP(BCLG), "shell": SH(GBK), "base": [CHRM, BLK]}, BED + LIV, 3300, {"W": 1.60}, clr=C(0.5), seats=2, seat_h=0.45)
# ---------------------------------------------------------------- entrance
N("SCW-CPS-FUT-100", "wall_shoe_cabinet", "shoe_cabinet_capsule_wall", "Wall capsule shoe cabinet with LED glow", "جزامة حيطة كبسولة بإضاءة LED",
  "Shoe cabinet: a wall-hung soft-cornered gloss capsule with two push-open tilt flaps and an LED glow below, underside 20 cm above the floor",
  "جزامة: كبسولة لامعة بأركان ناعمة متعلقة على الحيطة بضلفتين قلابة بالضغط وإضاءة LED تحتها، على ارتفاع 20 سم من الأرض",
  {"shell": SH(), "light": [GOP]}, ENT, 2800, clr=C(0.5))
N("SCW-CPS-FUT-140", "wall_shoe_cabinet", "shoe_cabinet_capsule_wall", "Wide wall capsule shoe cabinet, black", "جزامة حيطة كبسولة عريضة، أسود",
  "Shoe cabinet 140 cm: the wall capsule in black gloss", "جزامة 140 سم: نفس الكبسولة أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, ENT, 3400, {"W": 1.40}, clr=C(0.5))
N("CST-HLO-FUT-175", "coat_stand", "coat_stand_halo", "Halo ring coat stand, chrome", "شماعة واقفة بحلقات، كروم",
  "Coat stand: a polished pole on a heavy disc base with three horizontal ring hooks at staggered heights", "شماعة واقفة: عمود مصقول على قاعدة قرص تقيلة بـ3 حلقات تعليق أفقية على ارتفاعات متدرجة",
  {"metal": [CHRM, BLK, SST], "base": SH(GBK)}, ENT + BED, 1250, clr=C(0.3))
# ---------------------------------------------------------------- lighting
N("PND-SPG-FUT-040", "pendant", "pendant_split_globe", "Split globe pendant, opal and chrome", "نجفة كورة مقسومة، أوبال وكروم",
  "Pendant: an opal glass globe split at its equator by a polished band, on a single cable", "نجفة: كورة زجاج أوبال مقسومة من النص بحزام مصقول، على كابل واحد",
  {"glass": [GOP], "metal": [CHRM, BLK]}, DIN + BED + ENT, 1350, clr=C(0.0))
N("PND-SPG-FUT-030", "pendant", "pendant_split_globe", "Small split globe pendant, black band", "نجفة كورة مقسومة صغيرة، حزام أسود",
  "Pendant 30 cm: the split globe with a black band", "نجفة 30 سم: نفس الكورة المقسومة بحزام أسود",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS + BTH, 990, {"Dm": 0.30}, clr=C(0.0))
N("PND-WVR-FUT-120", "pendant", "pendant_wave_ribbon", "Wave ribbon LED pendant", "نجفة شريط موجة LED",
  "Linear pendant: a slim opal LED tube that rises and falls in one gentle wave, hung on two cables", "نجفة طولية: ماسورة LED أوبال رفيعة بتطلع وتنزل في موجة واحدة هادية، متعلقة بكابلين",
  {"glass": [GOP], "metal": [CHRM, BLK]}, DIN + OFF, 2300, clr=C(0.0))
N("WSC-RNP-FUT-036", "wall_light", "wall_light_ring_pin", "LED ring wall light on a pin", "أبليك حلقة LED على مسمار",
  "Wall light: an opal LED ring held edge-on to the room on a short polished pin", "أبليك: حلقة LED أوبال متمسكة قدام الحيطة على مسمار مصقول قصير",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + ENT, 1150, clr=C(0.1))
N("FLP-DSK-FUT-150", "floor_lamp", "floor_lamp_disc_stack", "Stacked LED discs floor lamp", "أباجورة أرضية أقراص LED متراصة",
  "Floor lamp: a polished stem on a round base carrying three opal LED discs of falling size up its top third", "أباجورة أرضية: ساق مصقولة على قاعدة مدورة شايلة 3 أقراص LED أوبال بأحجام متدرجة في التلت اللي فوق",
  {"metal": [CHRM, BLK], "glass": [GOP]}, LIV + BED + ENT, 2200, clr=C(0.3))
N("TLP-GDM-FUT-040", "table_lamp", "table_lamp_gloss_dome", "Gloss dome table lamp, white and chrome", "أباجورة قبة لامعة، أبيض وكروم",
  "Table lamp: a gloss dome cap with an opal diffuser underneath on a slim polished stem and round base", "أباجورة: غطا قبة لامع بموزع أوبال تحته على ساق رفيعة مصقولة وقاعدة مدورة",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + OFF, 950, clr=C(0.1))
N("TLP-GDM-FUT-030", "table_lamp", "table_lamp_gloss_dome", "Small gloss dome table lamp, black", "أباجورة قبة لامعة صغيرة، أسود",
  "Table lamp 30 cm: the gloss dome lamp in black", "أباجورة 30 سم: نفس أباجورة القبة أسود",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS, 780, {"H": 0.30, "Dm": 0.24}, clr=C(0.1))
# ---------------------------------------------------------------- decor
N("SCU-DRP-FUT-036", "sculpture", "sculpture_drop", "Polished teardrop sculpture", "مجسم نقطة مصقول",
  "Table sculpture: a polished teardrop balanced point-down in a shallow gloss cup", "مجسم ترابيزة: نقطة مصقولة متوازنة على سنها في كوباية لامعة واطية",
  {"metal": [CHRM, SST, BLK], "base": SH(GBK)}, LIV + OFF + ENT, 850, clr=C(0.1))
N("CLK-ORB-FUT-045", "clock", "clock_orbit_wall", "Orbit dot wall clock, gloss white", "ساعة حيطة نقط مدار، أبيض لامع",
  "Wall clock: a gloss disc face ringed by twelve small polished dots, with slim bar hands", "ساعة حيطة: وش قرص لامع حواليه 12 نقطة مصقولة صغيرة، بعقارب رفيعة",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + OFF + KIDS, 650, clr=C(0.1))
N("CLK-ORB-FUT-030", "clock", "clock_orbit_wall", "Small orbit dot wall clock, black", "ساعة حيطة نقط صغيرة، أسود",
  "Wall clock 30 cm: the orbit dot clock in black gloss", "ساعة حيطة 30 سم: نفس الساعة أسود لامع",
  {"shell": SH(GBK), "metal": [CHRM, BLK]}, BED + OFF + ENT, 520, {"Dm": 0.30}, clr=C(0.1))
N("RUG-RHL-FUT-200", "rug", "rug_round_halo", "Round halo rug, white and grey", "سجادة مدورة هالة، أبيض ورمادي",
  "Round rug: a plain low-pile field with one wide soft halo ring and a fine inner ring in a second tone", "سجادة مدورة: أرضية سادة وبر قصير بحلقة هالة عريضة وحلقة رفيعة جوا بلون تاني",
  {"fabric": [WHT, FOG, CHF], "accent": [FOG, CHF, STN]}, LIV + BED + KIDS, 2400, clr=C(0.0))
N("RUG-RHL-FUT-260", "rug", "rug_round_halo", "Large round halo rug, charcoal", "سجادة مدورة هالة كبيرة، فحمي",
  "Round rug 260 cm: the halo rug in charcoal with a fog-grey halo", "سجادة مدورة 260 سم: نفس سجادة الهالة فحمي بهالة رمادي فاتح",
  {"fabric": [CHF, FOG], "accent": [FOG, WHT]}, LIV + ["majlis"], 3600, {"Dm": 2.60}, clr=C(0.0))
# ---------------------------------------------------------------- children
N("KDS-POD-FUT-090", "kids_desk", "kids_desk_pod", "Children's pod desk, gloss white", "مكتب أطفال بود، أبيض لامع",
  "Children's desk: a rounded gloss top with a raised soft back lip on a single gloss side panel and a polished column", "مكتب أطفال: سطح لامع مدور بحافة خلفية مرفوعة ناعمة على جنب لوح لامع واحد وعمود مصقول",
  {"shell": SH(), "metal": [CHRM, BLK]}, KIDS, 1900, clr=C(0.7))
N("KCH-POD-FUT-040", "kids_chair", "kids_chair_pod", "Children's pod chair, gloss white", "كرسي أطفال بود، أبيض لامع",
  "Children's chair: a small moulded gloss shell on a polished disc base, with no sharp edges", "كرسي أطفال: قشرة صغيرة مشكلة لامعة على قاعدة قرص مصقول، من غير حروف حادة",
  {"shell": SH(), "metal": [CHRM, BLK]}, KIDS, 690, clr=C(0.4), seats=1, seat_h=0.34)
N("KCH-POD-FUT-041", "kids_chair", "kids_chair_pod", "Children's pod chair, slate grey", "كرسي أطفال بود، رمادي إردوازي",
  "Children's chair: the pod chair in slate solid surface", "كرسي أطفال: نفس الكرسي البود حجر صناعي رمادي إردوازي",
  {"shell": [SLDT, GWH, GBK], "metal": [CHRM, BLK]}, KIDS, 720, clr=C(0.4), seats=1, seat_h=0.34)
# ---------------------------------------------------------------- bathroom
N("WCW-CPS-FUT-054", "wc_wall_hung", "wc_wall_capsule", "Wall-hung capsule WC, gloss white", "تواليت معلق كبسولة، أبيض لامع",
  "Wall-hung WC: a seamless gloss ceramic capsule bowl with a slim flat soft-close seat and lid, rim at 40 cm",
  "تواليت معلق: قاعدة كبسولة سيراميك لامع من غير فواصل بقاعدة وغطا رفيعين مستويين بيقفلوا بهدوء، الحافة على 40 سم",
  {"ceramic": [CER, GBK], "seat": [GWH, GBK]}, BTH, 2900, clr=C(0.6, 0.0, 0.2, 0.2))
N("WCW-CPS-FUT-055", "wc_wall_hung", "wc_wall_capsule", "Wall-hung capsule WC, black gloss", "تواليت معلق كبسولة، أسود لامع",
  "Wall-hung WC: the capsule WC in black gloss ceramic with a black seat", "تواليت معلق: نفس التواليت الكبسولة سيراميك أسود لامع بقاعدة سودا",
  {"ceramic": [GBK, CER], "seat": [GBK, GWH]}, BTH, 3300, clr=C(0.6, 0.0, 0.2, 0.2))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "51-futuristic-c", "items": items}, open(os.path.join(HERE, "batch_51_futuristic_c.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
