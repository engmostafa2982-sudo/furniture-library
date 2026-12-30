"""make_batch_62.py -> batch_62_futuristic_n.json: 40 futuristic pieces (living, majlis, dining,
bedroom, lighting, decor): faceted low-poly forms, helixes and twisted stacks. 21 new builders in
tools/procedural/fut_b62.py and 19 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b62"):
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
SEC.update({"storage_unit": "furniture"})
MAJ = ["majlis"]
KR1 = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG]}
# ---------------------------------------------------------------- living
N("SOF-FCT-FUT-230", "sofa", "sofa_faceted", "Faceted low-poly sofa", "كنبة أوجه مقطوعة",
  "Sofa: an upholstered body cut into flat facets like a low-poly sculpture, with faceted arms and back, on a recessed gloss plinth",
  "كنبة: جسم منجد مقطوع أوجه مسطحة زي منحوتة متعددة الأوجه، بمساند وضهر مقطوعين أوجه، على قاعدة لامعة داخلة",
  {"fabric": UP(), "base": [BLK, CHRM]}, LIV + OFF, 11200, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-FCT-FUT-280", "sofa", "sofa_faceted", "Long faceted sofa, grey boucle", "كنبة أوجه طويلة، بوكليه رمادي",
  "Sofa 280 cm: the faceted sofa in grey boucle", "كنبة 280 سم: نفس الكنبة بوكليه رمادي",
  {"fabric": UP(BCLG), "base": [BLK, CHRM]}, LIV + MAJ, 13300, {"W": 2.80}, clr=C(0.9), seats=4, seat_h=0.42)
N("ARM-FCT-FUT-084", "armchair", "chair_faceted", "Faceted heptagon tub chair", "فوتيه حوض سباعي الأوجه",
  "Lounge chair: a gloss low-poly faceted tub of seven cut planes with a white leather seat", "فوتيه: حوض لامع مقطوع 7 أوجه بقعدة جلد أبيض",
  {"shell": SH(), "fabric": UP()}, LIV + BED + OFF, 5300, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-FCT-FUT-090", "armchair", "chair_faceted", "Wide faceted tub chair, black", "فوتيه حوض أوجه عريض، أسود",
  "Lounge chair 90 cm: the faceted tub in black gloss with grey boucle", "فوتيه 90 سم: نفس الحوض أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG)}, LIV + MAJ, 5800, {"W": 0.90}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-GEM-FUT-100", "coffee_table", "coffee_faceted_gem", "Faceted gem coffee table", "ترابيزة قهوة جوهرة مقطوعة",
  "Coffee table: a gloss octagonal gem block with a flat top and sloping cut facets down to a smaller base", "ترابيزة قهوة: بلوك جوهرة لامع مثمن بسطح مستوي وأوجه مايلة لتحت لقاعدة أصغر",
  {"shell": SH()}, LIV + MAJ, 3600, clr=C(0.6))
N("CTB-GEM-FUT-080", "coffee_table", "coffee_faceted_gem", "Small faceted gem coffee table, black", "ترابيزة قهوة جوهرة صغيرة، أسود",
  "Coffee table 80 cm: the gem table in black gloss", "ترابيزة قهوة 80 سم: نفس الترابيزة أسود لامع",
  {"shell": SH(GBK)}, LIV + BED, 3000, {"W": 0.86, "H": 0.34}, clr=C(0.6))
N("STB-HLX-FUT-042", "side_table", "side_helix_column", "Twin helix side table", "ترابيزة جنب حلزون مزدوج",
  "Side table: a gloss disc top on a column of two polished helix rods twisting round each other, on a round foot", "ترابيزة جنب: سطح قرص لامع على عمود من سيخين حلزون مصقولين ملفوفين على بعض، على قاعدة مدورة",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + BED + OFF, 1350, clr=C(0.2))
N("STB-HLX-FUT-036", "side_table", "side_helix_column", "Small twin helix side table, black", "ترابيزة جنب حلزون صغيرة، أسود",
  "Side table 36 cm: the twin helix table in black with black rods", "ترابيزة جنب 36 سم: نفس الترابيزة أسود بأسياخ سودا",
  {"shell": SH(GBK), "metal": [BLK, CHRM]}, LIV + BED, 1200, {"Dm": 0.36, "H": 0.55}, clr=C(0.2))
N("CNS-FCT-FUT-130", "console", "console_faceted", "Faceted wedge leg console", "كونسول رجول إسفين مقطوعة",
  "Console: a gloss top on two faceted solid legs cut like low-poly wedges, wide at the top and narrow at the floor", "كونسول: سطح لامع على رجلين مصمتين مقطوعين زي إسفين، عريضين فوق وضيقين عند الأرض",
  {"shell": SH()}, ENT + LIV + DIN, 3900, clr=C(0.4))
N("CNS-FCT-FUT-100", "console", "console_faceted", "Short faceted console, black", "كونسول أوجه قصير، أسود",
  "Console 100 cm: the faceted wedge console in black gloss", "كونسول 100 سم: نفس الكونسول أسود لامع",
  {"shell": SH(GBK)}, ENT + BED, 3200, {"W": 1.00}, clr=C(0.4))
N("OST-TWS-FUT-060", "storage_unit", "bookcase_twist_stack", "Twisting box shelf tower", "برج رفوف صناديق ملفوف",
  "Shelf tower: a column of six open square gloss box shelves, each turned 9 degrees on the one below so the stack twists", "برج رفوف: عمود 6 صناديق رفوف مربعة لامعة مفتوحة، كل واحد لافف 9 درجات عن اللي تحته فالعمود كله ملفوف",
  {"shell": SH()}, LIV + OFF + KIDS + ENT, 3400, clr=C(0.4))
N("OST-TWS-FUT-045", "storage_unit", "bookcase_twist_stack", "Slim twisting shelf tower, black", "برج رفوف ملفوف رفيع، أسود",
  "Shelf tower 45 cm: the twisting tower, slimmer, in black gloss", "برج رفوف 45 سم: نفس البرج أرفع أسود لامع",
  {"shell": SH(GBK)}, LIV + BED + OFF, 2700, {"W": 0.45, "H": 1.50}, clr=C(0.4))
N("TVU-FCT-FUT-200", "tv_unit", "tv_unit_faceted", "Faceted front media unit", "وحدة تلفزيون بوشوش أوجه",
  "Media unit: a gloss low unit whose push-open fronts are cut into faceted low-poly triangles in relief, on a recessed plinth", "وحدة تلفزيون: وحدة لامعة واطية وشوشها بالضغط مقطوعة مثلثات بارزة متعددة الأوجه، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "base": [BLK, CHRM]}, LIV + BED, 6000, clr=C(0.6))
N("TVU-FCT-FUT-240", "tv_unit", "tv_unit_faceted", "Long faceted media unit, black", "وحدة تلفزيون أوجه طويلة، أسود",
  "Media unit 240 cm: the faceted front unit in black gloss", "وحدة تلفزيون 240 سم: نفس الوحدة أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "base": [BLK, CHRM]}, LIV + MAJ, 7100, {"W": 2.40}, clr=C(0.6))
# ---------------------------------------------------------------- dining / majlis
N("DTB-FCT-FUT-190", "dining_table", "dining_faceted_base", "Faceted twin pedestal dining table", "ترابيزة سفرة بقاعدتين مقطوعتين",
  "Dining table: a gloss top on two faceted low-poly hexagonal pedestal bases", "ترابيزة سفرة: سطح لامع على قاعدتين سداسيتين مقطوعتين أوجه",
  {"top": SH(), "base": SH()}, DIN, 9200, clr=C(0.9), seats=6)
N("DTB-FCT-FUT-230", "dining_table", "dining_faceted_base", "Long faceted pedestal dining table, black", "ترابيزة سفرة قواعد مقطوعة طويلة، أسود",
  "Dining table 230 cm: the faceted pedestal table in black gloss", "ترابيزة سفرة 230 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK)}, DIN, 10900, {"W": 2.30, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-FCT-FUT-050", "dining_chair", "dining_chair_faceted", "Faceted shell dining chair", "كرسي سفرة صدفة مقطوعة",
  "Dining chair: a gloss faceted shell, seat and back cut as flat planes with a clipped-corner back, a white seat pad, on four slim splayed legs", "كرسي سفرة: صدفة لامعة مقطوعة أوجه، قعدة وضهر مسطحين بضهر أركانه مقصوصة، بمخدة قعدة بيضا، على 4 رجول رفيعة مايلة",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, DIN + OFF, 1400, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-FCT-FUT-051", "dining_chair", "dining_chair_faceted", "Faceted shell dining chair, black", "كرسي سفرة مقطوع، أسود",
  "Dining chair: the faceted chair in black gloss with black legs", "كرسي سفرة: نفس الكرسي أسود لامع برجول سودا",
  {"shell": SH(GBK), "fabric": UP(LBK), "metal": [BLK, CHRM]}, DIN, 1400, clr=C(0.3), seats=1, seat_h=0.46)
N("CTB-OCT-FUT-070", "coffee_table", "majlis_tea_faceted", "Faceted octagon majlis tea table", "ترابيزة شاي مجلس مثمنة مقطوعة",
  "Majlis tea table: a low gloss faceted octagonal drum with a flat top, 32 cm high", "ترابيزة شاي مجلس: درام مثمن لامع واطي مقطوع أوجه بسطح مستوي، ارتفاعه 32 سم",
  {"shell": SH()}, MAJ + LIV, 1800, clr=C(0.4))
N("CTB-OCT-FUT-090", "coffee_table", "majlis_tea_faceted", "Large faceted majlis tea table, black", "ترابيزة شاي مجلس مثمنة كبيرة، أسود",
  "Majlis tea table 90 cm: the octagon drum in black gloss", "ترابيزة شاي مجلس 90 سم: نفس الدرام أسود لامع",
  {"shell": SH(GBK)}, MAJ, 2300, {"Dm": 0.90}, clr=C(0.4))
# ---------------------------------------------------------------- bedroom
N("BED-FCT-FUT-180", "bed", "bed_faceted_headboard", "Low-poly faceted headboard bed, king", "سرير بضهر مثلثات بارزة، كينج",
  "Bed: an upholstered base and a headboard of faceted upholstered triangles at three depths, like a low-poly relief, on a recessed plinth",
  "سرير: قاعدة منجدة وضهر من مثلثات منجدة بـ3 أعماق مختلفة زي نحت بارز متعدد الأوجه، على قاعدة داخلة",
  {"fabric": [WHT, BCLG, FOG], "base": [BLK, CHRM], **BDF}, BED, 14600, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-FCT-FUT-160", "bed", "bed_faceted_headboard", "Faceted headboard bed, queen, grey", "سرير ضهر مثلثات كوين، رمادي",
  "Bed 160: the faceted headboard bed in grey boucle", "سرير 160: نفس السرير بوكليه رمادي",
  {"fabric": [BCLG, WHT], "base": [BLK, CHRM], **BDF}, BED, 13200, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NST-FCT-FUT-046", "nightstand", "nightstand_faceted", "Faceted pentagon bedside table", "كومودينو خماسي مقطوع",
  "Bedside table: a gloss faceted pentagonal prism with a push-open drawer", "كومودينو: منشور خماسي لامع مقطوع أوجه بدرج بالضغط",
  {"shell": SH(), "door": SH(GBK)}, BED + KIDS, 1400, clr=C(0.2))
N("NST-FCT-FUT-040", "nightstand", "nightstand_faceted", "Small faceted bedside table, black", "كومودينو مقطوع صغير، أسود",
  "Bedside table 40 cm: the faceted nightstand in black with a white drawer", "كومودينو 40 سم: نفس الكومودينو أسود بدرج أبيض",
  {"shell": SH(GBK), "door": SH()}, BED, 1250, {"W": 0.40, "H": 0.46}, clr=C(0.2))
# ---------------------------------------------------------------- lighting
N("PND-HLX-FUT-040", "pendant", "pendant_helix", "Helix LED tube pendant", "نجفة أنبوب LED حلزوني",
  "Pendant: an opal LED tube wound as an open three-turn helix, on one cable", "نجفة: أنبوب LED أوبال ملفوف حلزون مفتوح 3 لفات، بكابل واحد",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + DIN + MAJ + ENT, 2600, clr=C(0.0))
N("PND-HLX-FUT-060", "pendant", "pendant_helix", "Large helix pendant, black", "نجفة حلزون كبيرة، أسود",
  "Pendant 60 cm: the helix pendant with black fittings, for a stairwell or double height", "نجفة 60 سم: نفس النجفة بتركيبات سودا، لبير سلم أو سقف دبل",
  {"glass": [GOP], "metal": [BLK, CHRM]}, ENT + MAJ + LIV, 3400, {"Dm": 0.60}, clr=C(0.0))
N("PND-FCD-FUT-030", "pendant", "pendant_faceted_drop", "Faceted gem opal pendant", "نجفة جوهرة أوبال مقطوعة",
  "Pendant: a faceted opal glass drop like a cut gem, on one cable", "نجفة: نقطة زجاج أوبال مقطوعة أوجه زي جوهرة، بكابل واحد",
  {"glass": [GOP], "metal": [CHRM, BLK]}, DIN + BED + ENT, 1300, clr=C(0.0))
N("PND-FCD-FUT-020", "pendant", "pendant_faceted_drop", "Small faceted gem pendant, black", "نجفة جوهرة صغيرة، أسود",
  "Pendant 20 cm: the gem pendant with a black cap, for hanging in groups", "نجفة 20 سم: نفس النجفة بغطا أسود، للتعليق مجموعات",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + DIN, 950, {"Dm": 0.20}, clr=C(0.0))
N("FLP-HLX-FUT-150", "floor_lamp", "floor_lamp_helix", "Helix LED floor lamp", "لمبة أرضية حلزون LED",
  "Floor lamp: an opal LED tube wound as a tall slim helix round a polished rod, on a round foot", "لمبة أرضية: أنبوب LED أوبال ملفوف حلزون عالي رفيع حوالين سيخ مصقول، على قاعدة مدورة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + OFF, 2300, clr=C(0.1))
N("FLP-HLX-FUT-120", "floor_lamp", "floor_lamp_helix", "Short helix floor lamp, black", "لمبة حلزون قصيرة، أسود",
  "Floor lamp 120 cm: the helix lamp on a black rod and foot", "لمبة أرضية 120 سم: نفس اللمبة على سيخ وقاعدة سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS + LIV, 1900, {"H": 1.20}, clr=C(0.1))
N("TLP-FCT-FUT-042", "table_lamp", "table_lamp_faceted", "Faceted gem table lamp", "أباجورة جوهرة مقطوعة",
  "Table lamp: a faceted opal glass gem shade on a faceted gloss base", "أباجورة: غطا جوهرة زجاج أوبال مقطوع أوجه على قاعدة لامعة مقطوعة",
  {"glass": [GOP], "shell": SH()}, BED + LIV + OFF, 760, clr=C(0.1))
N("TLP-FCT-FUT-034", "table_lamp", "table_lamp_faceted", "Small faceted lamp, black base", "أباجورة مقطوعة صغيرة، قاعدة سودا",
  "Table lamp 34 cm: the gem lamp on a black base", "أباجورة 34 سم: نفس الأباجورة على قاعدة سودا",
  {"glass": [GOP], "shell": SH(GBK)}, BED + KIDS, 650, {"H": 0.34}, clr=C(0.1))
N("WSC-FCT-FUT-024", "wall_light", "wall_light_faceted", "Faceted half-gem wall light", "أبليك نص جوهرة مقطوع",
  "Wall light: a faceted gloss half-gem on the wall with an opal LED glowing round its edge", "أبليك: نص جوهرة لامع مقطوع أوجه على الحيطة بـLED أوبال منور حوالين حرفه",
  {"shell": SH(), "light": [GOP]}, BED + ENT + LIV + BTH, 680, clr=C(0.1))
# ---------------------------------------------------------------- bath / decor / rugs
N("MIR-FCT-FUT-090", "mirror", "mirror_faceted", "Faceted polygon wall mirror", "مراية حيطة مضلعة مقطوعة",
  "Wall mirror: an irregular faceted polygon mirror like a cut gem, on a gloss backing plate", "مراية حيطة: مراية مضلعة غير منتظمة زي جوهرة مقطوعة، على لوح خلفي لامع",
  {"glass": [MIR], "shell": [GBK, GWH]}, ENT + BED + LIV + BTH, 1500, clr=C(0.1))
N("MIR-FCT-FUT-120", "mirror", "mirror_faceted", "Large faceted wall mirror", "مراية مضلعة كبيرة",
  "Wall mirror 120 cm: the faceted polygon mirror, larger", "مراية حيطة 120 سم: نفس المراية أكبر",
  {"glass": [MIR], "shell": [GBK, GWH]}, ENT + LIV + MAJ, 2100, {"W": 0.90, "H": 1.20}, clr=C(0.1))
N("VAS-FCT-FUT-032", "vase", "vase_faceted", "Faceted low-poly vase", "فازة مقطوعة أوجه",
  "Vase: a gloss ceramic vessel cut into seven flat facets like a low-poly gem, with a small mouth", "فازة: آنية سيراميك لامعة مقطوعة 7 أوجه مسطحة زي جوهرة، ببق صغير",
  {"ceramic": [CER, GBK]}, LIV + ENT + DIN, 450, clr=C(0.1))
N("VAS-FCT-FUT-044", "vase", "vase_faceted", "Tall faceted vase, black", "فازة مقطوعة عالية، أسود",
  "Vase 44 cm: the faceted vase in black gloss", "فازة 44 سم: نفس الفازة أسود لامع",
  {"ceramic": [GBK, CER]}, LIV + ENT + MAJ, 560, {"H": 0.44}, clr=C(0.1))
N("SCU-HLX-FUT-044", "sculpture", "sculpture_helix_pair", "Double helix sculpture", "تمثال حلزون مزدوج",
  "Sculpture: two polished helix rods twisting round each other on a gloss disc base", "تمثال: سيخين حلزون مصقولين ملفوفين على بعض على قاعدة قرص لامعة",
  {"metal": [CHRM, BLK], "shell": SH()}, LIV + OFF + ENT, 880, clr=C(0.0))
N("RUG-FCT-FUT-200", "rug", "rug_faceted", "Low-poly triangle rug", "سجادة مثلثات",
  "Rug 200 x 140 cm: a rounded field with a low-poly triangle pattern in a second tone", "سجادة 200 × 140 سم: أرضية مدورة الأركان بنقشة مثلثات بلون تاني",
  KR1(WHT, CHF), LIV + OFF + BED, 2100, clr=C(0.0))
N("RUG-FCT-FUT-280", "rug", "rug_faceted", "Large low-poly triangle rug, charcoal", "سجادة مثلثات كبيرة، فحمي",
  "Rug 280 x 200 cm: the triangle rug on a charcoal field", "سجادة 280 × 200 سم: نفس السجادة على أرضية فحمي",
  KR1(CHF, WHT), LIV + MAJ, 3600, {"W": 2.80, "D": 2.00}, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "62-futuristic-n", "items": items}, open(os.path.join(HERE, "batch_62_futuristic_n.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
