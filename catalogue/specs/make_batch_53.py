"""Writes batch_53_futuristic_e.json: 40 futuristic pieces (living, majlis, dining, bedroom, office,
bathroom, lighting, decor): corner shells, hoops, mirror chrome, wave shelves and capsules. 24 new
builders in tools/procedural/fut_b53.py and 16 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_53.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b53"):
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
SEC.update({"serving_trolley": "furniture", "incense_burner": "decor", "candle_holder": "decor", "mirror_cabinet": "sanitary",
            "floor_cushion": "textiles", "nightstand": "furniture"})
MAJ = ["majlis"]
# ---------------------------------------------------------------- living
N("SOF-CSH-FUT-260", "sofa", "sofa_corner_shell", "Corner shell sofa, gloss white and white leather", "كنبة زاوية قشرة، أبيض لامع وجلد أبيض",
  "Corner sofa 260 x 180 cm: a moulded gloss shell back running along two sides with a large rounded inside corner, loose white leather seat and back cushions inside, on a recessed plinth",
  "كنبة زاوية 260 × 180 سم: ضهر قشرة لامع مشكل ماشي على جنبين بزاوية داخلية مدورة كبيرة، مخدات قعدة وضهر جلد أبيض جوه، على قاعدة داخلة",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM]}, LIV + MAJ, 21500, {"A": 2.60, "B": 1.80}, clr=C(1.0), seats=4, seat_h=0.42)
N("SOF-CSH-FUT-300", "sofa", "sofa_corner_shell", "Large corner shell sofa, black and grey", "كنبة زاوية قشرة كبيرة، أسود ورمادي",
  "Corner sofa 300 x 180 cm: the corner shell sofa in black gloss with grey boucle cushions", "كنبة زاوية 300 × 180 سم: نفس الكنبة القشرة أسود لامع بمخدات بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM]}, LIV + MAJ, 24800, {"A": 3.00, "B": 1.80}, clr=C(1.0), seats=5, seat_h=0.42)
N("ARM-HOP-FUT-105", "armchair", "chair_hoop_lounge", "Hoop lounge chair, chrome and white", "فوتيه حلقة، كروم وأبيض",
  "Lounge chair: a deep upholstered seat and tilted back cushion held inside a large polished floor hoop on a weighted disc base",
  "فوتيه: قعدة عميقة منجدة ومخدة ضهر مايلة جوه حلقة أرضية كبيرة مصقولة على قاعدة قرص تقيلة",
  {"metal": [CHRM, BLK], "fabric": UP(), "base": [CHRM, GBK, BLK]}, LIV + BED, 6900, clr=C(0.7), seats=1, seat_h=0.45)
N("ARM-HOP-FUT-095", "armchair", "chair_hoop_lounge", "Compact hoop lounge chair, black", "فوتيه حلقة صغير، أسود",
  "Lounge chair 95 cm: the hoop chair in black with grey boucle cushions", "فوتيه 95 سم: نفس فوتيه الحلقة أسود بمخدات بوكليه رمادي",
  {"metal": [BLK, CHRM], "fabric": UP(BCLG), "base": [GBK, BLK]}, LIV + BED + OFF, 6200, {"Dm": 0.95, "H": 1.10}, clr=C(0.7), seats=1, seat_h=0.43)
N("POF-RST-FUT-055", "pouf", "pouf_ring_stack", "Stacked rings pouf, white", "بوف حلقات متراصة، أبيض",
  "Pouf: three stacked soft upholstered rings of slightly varying size with a gloss top disc", "بوف: 3 حلقات منجدة ناعمة متراصة بأحجام مختلفة شوية بقرص لامع فوق",
  {"fabric": UP(), "shell": SH()}, LIV + BED + KIDS, 1300, clr=C(0.2))
N("POF-RST-FUT-045", "pouf", "pouf_ring_stack", "Small stacked rings pouf, grey", "بوف حلقات صغير، رمادي",
  "Pouf 45 cm: the ring stack pouf in grey boucle with a black top", "بوف 45 سم: نفس البوف بوكليه رمادي بسطح أسود",
  {"fabric": UP(BCLG), "shell": SH(GBK)}, LIV + KIDS + BED, 1100, {"Dm": 0.45, "H": 0.40}, clr=C(0.2))
N("CTB-GBX-FUT-100", "coffee_table", "coffee_glass_box", "Clear glass box coffee table with LED", "ترابيزة قهوة صندوق زجاج بإضاءة LED",
  "Coffee table: a clear glass box, top and four sides, with a polished floating tray shelf inside and LED light along its lower edges",
  "ترابيزة قهوة: صندوق زجاج شفاف، سطح و4 جوانب، جواه رف صينية مصقول طاير وإضاءة LED على الحروف التحتانية",
  {"glass": [CLR], "metal": [CHRM, BLK], "light": [GOP]}, LIV, 4200, clr=C(0.5))
N("CTB-GBX-FUT-120", "coffee_table", "coffee_glass_box", "Long glass box coffee table, black tray", "ترابيزة قهوة صندوق زجاج طويلة، صينية سودا",
  "Coffee table 120 cm: the glass box table with a black tray", "ترابيزة قهوة 120 سم: نفس الترابيزة الزجاج بصينية سودا",
  {"glass": [CLR], "metal": [BLK, CHRM], "light": [GOP]}, LIV + MAJ, 4900, {"W": 1.20, "D": 0.65}, clr=C(0.5))
N("STB-MRD-FUT-042", "side_table", "side_mirror_drum", "Mirror chrome drum side table", "ترابيزة جنب درام كروم مراية",
  "Side table: a drum clad in polished mirror-chrome with a gloss-white top disc and a fine shadow gap", "ترابيزة جنب: درام متغلف كروم مراية مصقول بقرص أبيض لامع فوق وفاصل ظل رفيع",
  {"metal": [CHRM, SST], "shell": SH()}, LIV + BED, 1600, clr=C(0.2))
N("STB-MRD-FUT-034", "side_table", "side_mirror_drum", "Small mirror drum side table, black top", "ترابيزة جنب درام مراية صغيرة، سطح أسود",
  "Side table 34 cm: the mirror drum with a black gloss top", "ترابيزة جنب 34 سم: نفس الدرام المراية بسطح أسود لامع",
  {"metal": [CHRM, SST], "shell": SH(GBK)}, LIV + BED + ENT, 1350, {"Dm": 0.34, "H": 0.52}, clr=C(0.2))
N("CNS-HRG-FUT-120", "console", "console_half_ring", "Half-ring gloss console", "كونسول نص دايرة لامع",
  "Console: a half-ring gloss shelf in plan, deep at its centre and fading to points at the wall, on one slim polished column; fix to the wall",
  "كونسول: رف لامع على شكل نص دايرة، عميق في النص وبيرفع لحد نقطة عند الحيطة، على عمود واحد رفيع مصقول؛ يتثبت في الحيطة",
  {"shell": SH(), "metal": [CHRM, BLK]}, ENT + LIV, 2600, clr=C(0.3))
N("SBD-MRF-FUT-180", "sideboard", "sideboard_mirror_front", "Mirror chrome front sideboard", "بوفيه بضلف كروم مراية",
  "Sideboard: a soft-cornered gloss-white carcass with three push-open doors in polished mirror-chrome, on a recessed plinth",
  "بوفيه: جسم أبيض لامع بأركان ناعمة بـ3 ضلف كروم مراية مصقول بتتفتح بالضغط، على قاعدة داخلة",
  {"shell": SH(), "metal": [CHRM, SST], "base": [BLK, CHRM]}, DIN + LIV, 7800, clr=C(0.8))
N("SBD-MRF-FUT-220", "sideboard", "sideboard_mirror_front", "Long mirror front sideboard, black", "بوفيه ضلف مراية طويل، أسود",
  "Sideboard 220 cm: four mirror-chrome doors on a black gloss carcass", "بوفيه 220 سم: 4 ضلف كروم مراية على جسم أسود لامع",
  {"shell": SH(GBK), "metal": [CHRM, SST], "base": [BLK, CHRM]}, DIN + LIV + MAJ, 9200, {"W": 2.20, "n": 4}, clr=C(0.8))
# ---------------------------------------------------------------- dining
N("DTB-CPD-FUT-180", "dining_table", "dining_cantilever_pedestal", "Offset pedestal gloss dining table", "ترابيزة سفرة رجل واحدة مزاحة لامعة",
  "Dining table: a soft-edged gloss-white slab top balanced on one sculpted offset pedestal that sweeps from a wide floor plate up to the underside",
  "ترابيزة سفرة: سطح أبيض لامع بحروف ناعمة متوازن على رجل واحدة منحوتة مزاحة بتطلع من قاعدة عريضة على الأرض لحد تحت السطح",
  {"top": SH(), "base": SH()}, DIN, 9800, clr=C(0.9), seats=6)
N("DTB-CPD-FUT-220", "dining_table", "dining_cantilever_pedestal", "Long offset pedestal dining table, black", "ترابيزة سفرة رجل مزاحة طويلة، أسود",
  "Dining table 220 cm: the offset pedestal table in black gloss", "ترابيزة سفرة 220 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK)}, DIN, 11800, {"W": 2.20, "D": 1.00}, clr=C(0.9), seats=8)
N("DCH-RGB-FUT-048", "dining_chair", "dining_chair_ring_back", "Ring back dining chair, chrome and white", "كرسي سفرة بضهر حلقة، كروم وأبيض",
  "Dining chair: a white leather seat on four slim polished legs with a polished ring back holding a round upholstered back pad",
  "كرسي سفرة: قعدة جلد أبيض على 4 رجول رفيعة مصقولة بضهر حلقة مصقولة شايلة مخدة ضهر مدورة منجدة",
  {"metal": [CHRM, BLK], "fabric": UP()}, DIN + OFF, 1450, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-RGB-FUT-049", "dining_chair", "dining_chair_ring_back", "Ring back dining chair, black and grey", "كرسي سفرة ضهر حلقة، أسود ورمادي",
  "Dining chair: the ring back chair in black with grey boucle", "كرسي سفرة: نفس الكرسي أسود ببوكليه رمادي",
  {"metal": [BLK, CHRM], "fabric": UP(BCLG)}, DIN, 1450, clr=C(0.3), seats=1, seat_h=0.46)
N("TRL-CPS-FUT-070", "serving_trolley", "trolley_capsule", "Capsule serving trolley", "ترولي تقديم كبسولة",
  "Serving trolley for tea and coffee: two gloss capsule trays on a polished tube frame of two rounded loops, with soft castors",
  "ترولي تقديم للشاي والقهوة: صينيتين كبسولة لامعين على فريم مواسير مصقول من لفتين مدورين، بعجل ناعم",
  {"shell": SH(), "metal": [CHRM, BLK]}, DIN + MAJ + LIV, 2100, clr=C(0.4))
# ---------------------------------------------------------------- bedroom
N("BED-WCN-FUT-180", "bed", "bed_wave_canopy", "Wave canopy headboard bed, king", "سرير بضهر موجة مظلة، كينج",
  "Bed: a gloss-white headboard that rises and curls forward over the pillows as a half canopy with an LED line under its lip, on a floating white leather base",
  "سرير: ضهر أبيض لامع بيطلع ويلف لقدام فوق المخدات زي نص مظلة بخط LED تحت حافته، على قاعدة جلد أبيض طايرة",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 16800, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-WCN-FUT-160", "bed", "bed_wave_canopy", "Wave canopy bed, queen, black", "سرير ضهر موجة كوين، أسود",
  "Bed 160: the wave canopy bed in black gloss with a grey boucle base", "سرير 160: نفس السرير أسود لامع بقاعدة بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 15200, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NST-ORB-FUT-046", "nightstand", "nightstand_orb", "Orb bedside table, gloss white", "كومودينو كرة، أبيض لامع",
  "Bedside table: a gloss sphere flattened top and bottom with a grip cut into its curved drawer front, on a recessed polished disc",
  "كومودينو: كرة لامعة مبططة من فوق ومن تحت بمسكة محفورة في وش الدرج المدور، على قرص مصقول داخل",
  {"shell": SH(), "base": [CHRM, BLK]}, BED + KIDS, 1900, clr=C(0.2))
N("NST-ORB-FUT-040", "nightstand", "nightstand_orb", "Small orb bedside table, black", "كومودينو كرة صغير، أسود",
  "Bedside table 40 cm: the orb nightstand in black gloss", "كومودينو 40 سم: نفس الكومودينو الكرة أسود لامع",
  {"shell": SH(GBK), "base": [CHRM, BLK]}, BED, 1700, {"Dm": 0.40, "H": 0.46}, clr=C(0.2))
N("MIR-FCP-FUT-180", "mirror", "mirror_floor_capsule", "Floor capsule mirror with LED halo", "مراية أرضية كبسولة بهالة LED",
  "Floor mirror: a tall capsule mirror in a slim polished frame on a weighted disc stand, with an LED halo glowing behind it",
  "مراية أرضية: مراية كبسولة طويلة في فريم رفيع مصقول على قاعدة قرص تقيلة، بهالة LED بتنور من وراها",
  {"glass": [MIR], "metal": [CHRM, BLK], "light": [GOP], "base": [CHRM, GBK]}, BED + ENT, 3900, clr=C(0.2))
# ---------------------------------------------------------------- office
N("BKC-WVS-FUT-120", "bookcase", "bookcase_wave_shelves", "Wave shelf gloss bookcase", "مكتبة رفوف موجة لامعة",
  "Bookcase: two soft gloss side panels with five shelves that dip in a gentle wave between them, and a back panel",
  "مكتبة: جنبين لامعين ناعمين بـ5 رفوف بتنزل في موجة هادية بينهم، وضهر",
  {"shell": SH(), "back": [GBK, GWH, SLDT]}, OFF + LIV, 4600, clr=C(0.5))
N("BKC-WVS-FUT-090", "bookcase", "bookcase_wave_shelves", "Narrow wave shelf bookcase, black", "مكتبة رفوف موجة ضيقة، أسود",
  "Bookcase 90 cm: the wave shelf bookcase in black gloss with a white back", "مكتبة 90 سم: نفس المكتبة أسود لامع بضهر أبيض",
  {"shell": SH(GBK), "back": [GWH, GBK]}, OFF + KIDS + BED, 3800, {"W": 0.90, "H": 1.60, "n": 4}, clr=C(0.5))
N("DSK-RLG-FUT-140", "desk", "desk_ring_legs", "Hoop leg gloss desk", "مكتب برجول حلقة لامع",
  "Desk: a soft-cornered gloss-white top on two polished rounded hoop legs", "مكتب: سطح أبيض لامع بأركان ناعمة على رجلين حلقة مدورة مصقولة",
  {"shell": SH(), "metal": [CHRM, BLK]}, OFF + BED, 3400, clr=C(0.5))
N("DSK-RLG-FUT-120", "desk", "desk_ring_legs", "Compact hoop leg desk, black", "مكتب رجول حلقة صغير، أسود",
  "Desk 120 cm: the hoop leg desk in black gloss on chrome", "مكتب 120 سم: نفس المكتب أسود لامع على كروم",
  {"shell": SH(GBK), "metal": [CHRM, BLK]}, OFF + BED + KIDS, 2900, {"W": 1.20, "D": 0.60}, clr=C(0.5))
# ---------------------------------------------------------------- lighting
N("PND-HTR-FUT-080", "chandelier", "chandelier_halo_tiers", "Tilted halo rings chandelier", "نجفة حلقات هالة مايلة",
  "Chandelier: three opal LED rings tilted at different angles around one centre, hung from a single canopy on a fine cable",
  "نجفة: 3 حلقات LED أوبال مايلين بزوايا مختلفة حوالين نقطة واحدة، متعلقين من قاعدة سقف واحدة بكابل رفيع",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + DIN + ENT + MAJ, 5600, clr=C(0.0))
N("PND-HTR-FUT-120", "chandelier", "chandelier_halo_tiers", "Large tilted halo chandelier", "نجفة حلقات هالة كبيرة",
  "Chandelier 120 cm: the tilted halo rings in a larger size with a black canopy", "نجفة 120 سم: نفس حلقات الهالة المايلة بحجم أكبر بقاعدة سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, LIV + MAJ + ENT, 7900, {"Dm": 1.20}, clr=C(0.0))
N("PND-CPC-FUT-035", "pendant", "pendant_capsule_cluster", "Capsule cluster pendant, three lights", "نجفة عنقود كبسولات، 3 لمبات",
  "Pendant cluster: three vertical opal capsules of different lengths on fine cables from one round canopy", "عنقود نجف: 3 كبسولات أوبال رأسية بأطوال مختلفة على كابلات رفيعة من قاعدة سقف مدورة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, DIN + BED + ENT, 2400, clr=C(0.0))
N("FLP-ORC-FUT-140", "floor_lamp", "floor_lamp_orb_column", "Orb column floor lamp", "لمبة أرضية عمود وكرة",
  "Floor lamp: a slim polished column on a round base carrying a large opal orb at its top", "لمبة أرضية: عمود رفيع مصقول على قاعدة مدورة شايل كرة أوبال كبيرة فوق",
  {"metal": [CHRM, BLK], "glass": [GOP]}, LIV + BED + ENT, 1900, clr=C(0.1))
N("FLP-ORC-FUT-170", "floor_lamp", "floor_lamp_orb_column", "Tall orb column floor lamp, black", "لمبة أرضية عمود وكرة عالية، أسود",
  "Floor lamp 170 cm: the orb column lamp in black", "لمبة أرضية 170 سم: نفس اللمبة أسود",
  {"metal": [BLK, CHRM], "glass": [GOP]}, LIV + MAJ, 2200, {"H": 1.70}, clr=C(0.1))
N("TLP-CPG-FUT-036", "table_lamp", "table_lamp_capsule_glow", "Capsule glow table lamp", "أباجورة كبسولة منورة",
  "Table lamp: a vertical opal glass capsule standing in a low polished cup base", "أباجورة: كبسولة زجاج أوبال رأسية واقفة في قاعدة كوباية واطية مصقولة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, BED + LIV + KIDS, 690, clr=C(0.1))
# ---------------------------------------------------------------- bathroom
N("BSN-PDC-FUT-045", "basin", "basin_pedestal_cone", "Cone pedestal gloss basin", "حوض برجل مخروطية لامع",
  "Freestanding basin: a gloss ceramic bowl on a single slender cone pedestal in one seamless piece", "حوض مستقل: طاسة سيراميك لامعة على رجل مخروطية رفيعة واحدة قطعة واحدة من غير لحام",
  {"ceramic": [CER, GBK]}, BTH, 3900, clr=C(0.2))
N("BSN-PDC-FUT-040", "basin", "basin_pedestal_cone", "Small cone pedestal basin, black", "حوض برجل مخروطية صغير، أسود",
  "Freestanding basin 40 cm: the cone pedestal basin in black gloss", "حوض مستقل 40 سم: نفس الحوض أسود لامع",
  {"ceramic": [GBK, CER]}, BTH, 3600, {"Dm": 0.40, "H": 0.86}, clr=C(0.2))
N("MRC-CPL-FUT-080", "mirror_cabinet", "mirror_cabinet_capsule_led", "LED halo mirror cabinet", "دولاب مراية بهالة LED",
  "Bathroom mirror cabinet: a wall-hung soft-cornered cabinet with a single mirrored door framed by an LED halo glow; fix with its underside about 1.20 m above the floor",
  "دولاب مراية للحمام: دولاب معلق بأركان ناعمة بضلفة مراية واحدة حواليها هالة LED؛ يتركب وتحته على ارتفاع حوالي 1.20 م",
  {"shell": SH(), "glass": [MIR], "light": [GOP]}, BTH, 2800, clr=C(0.1))
# ---------------------------------------------------------------- decor / majlis
N("DEC-MBK-FUT-026", "incense_burner", "mabkhara_capsule", "Capsule mabkhara, gloss white and chrome", "مبخرة كبسولة، أبيض لامع وكروم",
  "Incense burner (mabkhara): a gloss ceramic capsule body with a polished perforated dome lid and a small pedestal foot",
  "مبخرة: جسم كبسولة سيراميك لامع بغطا قبة مصقول مخرم ورجل صغيرة",
  {"shell": [CER, GBK], "metal": [CHRM, BLK]}, MAJ + ENT + LIV, 450, clr=C(0.0))
N("DEC-MBK-FUT-032", "incense_burner", "mabkhara_capsule", "Tall capsule mabkhara, black", "مبخرة كبسولة عالية، أسود",
  "Mabkhara 32 cm: the capsule incense burner in black gloss with a chrome lid", "مبخرة 32 سم: نفس المبخرة أسود لامع بغطا كروم",
  {"shell": [GBK, CER], "metal": [CHRM, BLK]}, MAJ + ENT, 520, {"H": 0.32}, clr=C(0.0))
N("CDL-LOR-FUT-020", "candle_holder", "candle_led_orbs", "LED orb candles, set of three", "طقم 3 شموع LED كرة",
  "LED candles: three opal glass orbs of falling size, each sitting in a small polished collar", "شموع LED: 3 كور زجاج أوبال بأحجام متدرجة، كل واحدة قاعدة في طوق صغير مصقول",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + MAJ + BED + DIN, 380, clr=C(0.0))
N("CUS-PDH-FUT-065", "floor_cushion", "majlis_cushion_pod", "Majlis floor pod with gloss handle", "قعدة أرضية مجلس بمسكة لامعة",
  "Majlis floor pod: a soft rounded-square white leather floor cushion with a gloss capsule handle set into its top back edge",
  "قعدة أرضية للمجلس: مخدة أرضية مربعة مدورة ناعمة جلد أبيض بمسكة كبسولة لامعة في حرفها الخلفي فوق",
  {"fabric": UP(), "shell": SH(GBK)}, MAJ + LIV + KIDS, 950, clr=C(0.1), seats=1, seat_h=0.42)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "53-futuristic-e", "items": items}, open(os.path.join(HERE, "batch_53_futuristic_e.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
