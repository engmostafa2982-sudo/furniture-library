"""Writes batch_52_futuristic_d.json: 40 futuristic pieces (living, majlis, bedroom, children, office,
entrance, bathroom, lighting, decor): tube frames, cantilevers, LED shelving and relief waves. 22 new
builders in tools/procedural/fut_b52.py and 18 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_52.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b52"):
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
SEC.update({"display_cabinet": "furniture", "wall_shelf": "furniture", "storage_unit": "furniture", "towel_radiator": "sanitary",
            "floor_seat": "furniture", "nesting_tables": "furniture"})
MAJ = ["majlis"]
KR = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG], "accent2": [CHF, b, WHT]}
# ---------------------------------------------------------------- living
N("SOF-TBF-FUT-220", "sofa", "sofa_tube_frame", "Tube-frame floating sofa, chrome and white", "كنبة فريم مواسير بقعدة طايرة، كروم وأبيض",
  "Sofa: a continuous polished tube frame of two rounded side loops joined by rails, carrying a thick floating seat slab and a separate back slab in white leather",
  "كنبة: فريم مواسير مصقول متصل من لفتين جانبيتين مدورين متوصلين بقضبان، شايل لوح قعدة سميك طاير ولوح ضهر منفصل جلد أبيض",
  {"metal": [CHRM, BLK, SST], "fabric": UP()}, LIV + OFF, 9800, clr=C(0.8), seats=3, seat_h=0.42)
N("SOF-TBF-FUT-180", "sofa", "sofa_tube_frame", "Compact tube-frame sofa, black and grey", "كنبة فريم مواسير صغيرة، أسود ورمادي",
  "Sofa 180 cm: the tube-frame sofa in black with grey boucle slabs", "كنبة 180 سم: نفس كنبة المواسير أسود بألواح بوكليه رمادي",
  {"metal": [BLK, CHRM], "fabric": UP(BCLG)}, LIV + OFF + BED, 8400, {"W": 1.80}, clr=C(0.8), seats=2, seat_h=0.42)
N("ARM-CNZ-FUT-068", "armchair", "lounge_cantilever_z", "Z-cantilever gloss lounge chair", "فوتيه كابولي على شكل Z لامع",
  "Lounge chair: a moulded gloss shell bent in a Z, back and seat over a base blade that runs forward on the floor, with a white leather seat pad",
  "فوتيه: قشرة مشكلة لامعة متنية على شكل Z، ضهر وقعدة فوق شفرة قاعدة ماشية لقدام على الأرض، بمخدة قعدة جلد أبيض",
  {"shell": SH(), "fabric": UP()}, LIV + BED + OFF, 4600, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-CNZ-FUT-072", "armchair", "lounge_cantilever_z", "Wide Z-cantilever lounge chair, black", "فوتيه كابولي Z عريض، أسود",
  "Lounge chair 72 cm: the Z-cantilever chair in black gloss with a grey boucle pad", "فوتيه 72 سم: نفس الفوتيه Z أسود لامع بمخدة بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG)}, LIV + OFF, 4900, {"W": 0.72}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-TRF-FUT-100", "coffee_table", "coffee_trefoil", "Trefoil gloss coffee table", "ترابيزة قهوة 3 فصوص لامعة",
  "Coffee table: a three-lobed gloss-white top with softly rounded edges on a recessed central drum", "ترابيزة قهوة: سطح أبيض لامع بـ3 فصوص بحروف مدورة ناعمة على درام في النص داخل",
  {"shell": SH(), "base": [CHRM, GBK, BLK]}, LIV + MAJ, 3600, clr=C(0.5))
N("CTB-TRF-FUT-080", "coffee_table", "coffee_trefoil", "Small trefoil coffee table, black", "ترابيزة قهوة 3 فصوص صغيرة، أسود",
  "Coffee table 80 cm: the trefoil table in black gloss on chrome", "ترابيزة قهوة 80 سم: نفس الترابيزة أسود لامع على كروم",
  {"shell": SH(GBK), "base": [CHRM, BLK]}, LIV + BED, 3100, {"W": 0.80}, clr=C(0.5))
N("STB-NSC-FUT-060", "nesting_tables", "nesting_capsule_pair", "Capsule nesting tables, set of two", "طقم 2 ترابيزة متداخلين كبسولة",
  "Nesting side tables: two gloss capsule tops on bent polished rod frames, the smaller sliding under the larger", "ترابيزات متداخلة: سطحين كبسولة لامعين على فريمات أسياخ مصقولة متنية، الصغيرة بتدخل تحت الكبيرة",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + BED, 1900, clr=C(0.3))
N("CAB-VTL-FUT-090", "display_cabinet", "vitrine_led", "LED glass display vitrine", "فاترينة زجاج بإضاءة LED",
  "Display vitrine: a clear glass case on a gloss soft-cornered plinth and top, with glass shelves lit by LED lines under each",
  "فاترينة عرض: صندوق زجاج شفاف على قاعدة وسقف لامعين بأركان ناعمة، برفوف زجاج منورة بخطوط LED تحت كل واحد",
  {"shell": SH(), "glass": [CLR], "light": [GOP]}, LIV + DIN + ENT, 6900, clr=C(0.6))
N("CAB-VTL-FUT-060", "display_cabinet", "vitrine_led", "Narrow LED vitrine, black", "فاترينة LED ضيقة، أسود",
  "Display vitrine 60 cm: the LED vitrine with a black gloss plinth and top", "فاترينة عرض 60 سم: نفس الفاترينة بقاعدة وسقف أسود لامع",
  {"shell": SH(GBK), "glass": [CLR], "light": [GOP]}, LIV + DIN + OFF, 5400, {"W": 0.60, "D": 0.40}, clr=C(0.6))
N("SHF-FLL-FUT-140", "wall_shelf", "shelves_floating_led", "Floating LED wall shelves, gloss white", "رفوف حيطة طايرة بإضاءة LED، أبيض لامع",
  "Wall shelving: four soft-cornered gloss shelves floating at staggered lengths, each with an LED line glowing on the wall beneath it",
  "رفوف حيطة: 4 رفوف لامعة بأركان ناعمة طايرة بأطوال متبادلة، تحت كل واحد خط LED بينور على الحيطة",
  {"shell": SH(), "light": [GOP]}, LIV + OFF + BED, 2600, clr=C(0.3))
N("SHF-FLL-FUT-100", "wall_shelf", "shelves_floating_led", "Floating LED shelves, three, black", "3 رفوف طايرة LED، أسود",
  "Wall shelving 100 cm: three floating LED shelves in black gloss", "رفوف حيطة 100 سم: 3 رفوف طايرة LED أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, OFF + BED + KIDS, 1900, {"W": 1.00, "H": 0.90, "n": 3}, clr=C(0.3))
N("ART-WVR-FUT-100", "wall_art", "art_wave_relief", "Wave ridge relief panel, gloss white", "لوح بارز موجات، أبيض لامع",
  "Wall art: a gloss panel of seven horizontal ridges that swell and narrow in a slow wave across it", "لوحة حيطة: لوح لامع عليه 7 حروف أفقية بتتخن وتضيق في موجة هادية بعرضه",
  {"panel": SH()}, LIV + ENT + OFF, 1700, clr=C(0.2))
N("ART-WVR-FUT-150", "wall_art", "art_wave_relief", "Large wave ridge relief, black", "لوح بارز موجات كبير، أسود",
  "Wall art 150 x 100 cm: the wave relief with nine ridges in black gloss", "لوحة حيطة 150 × 100 سم: نفس اللوح البارز بـ9 حروف أسود لامع",
  {"panel": SH(GBK)}, LIV + MAJ, 2300, {"W": 1.50, "n": 9}, clr=C(0.2))
N("VAS-RNH-FUT-030", "vase", "vase_ring_hole", "Ring hole disc vase, gloss white", "فازة قرص بفتحة دايرة، أبيض لامع",
  "Vase: a gloss ceramic upright disc pierced by a round hole", "فازة: قرص سيراميك لامع واقف مخرم بدايرة",
  {"ceramic": [CER, GBK]}, LIV + ENT + BED, 520, clr=C(0.1))
N("VAS-RNH-FUT-040", "vase", "vase_ring_hole", "Large ring hole vase, black", "فازة قرص بفتحة كبيرة، أسود",
  "Vase 40 cm: the ring hole vase in black gloss ceramic", "فازة 40 سم: نفس الفازة سيراميك أسود لامع",
  {"ceramic": [GBK, CER]}, LIV + ENT + DIN, 640, {"W": 0.40, "H": 0.42, "T": 0.10}, clr=C(0.1))
# ---------------------------------------------------------------- majlis
N("FLS-SHL-FUT-200", "floor_seat", "majlis_shell_seat", "Futuristic majlis shell seat", "قعدة مجلس قشرة فيوتشرستك",
  "Majlis low seat: a long gloss shell back that curves round at both ends over a low white leather seat, on a recessed LED-lit plinth, seat 30 cm",
  "قعدة مجلس واطية: ضهر قشرة لامع طويل بيلف عند الطرفين فوق قعدة واطية جلد أبيض، على قاعدة داخلة منورة LED، القعدة 30 سم",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP]}, MAJ + LIV, 11500, clr=C(0.9), seats=3, seat_h=0.30)
N("FLS-SHL-FUT-280", "floor_seat", "majlis_shell_seat", "Long majlis shell seat, black and grey", "قعدة مجلس قشرة طويلة، أسود ورمادي",
  "Majlis seat 280 cm: the shell seat in black gloss with grey boucle", "قعدة مجلس 280 سم: نفس القعدة القشرة أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP]}, MAJ, 14800, {"W": 2.80}, clr=C(0.9), seats=4, seat_h=0.30)
N("CTB-TDL-FUT-080", "coffee_table", "tea_disc_low", "Low tea disc table, gloss white", "ترابيزة شاي قرص واطية، أبيض لامع",
  "Low majlis tea table: a gloss disc with a raised soft rim on a recessed polished drum", "ترابيزة شاي مجلس واطية: قرص لامع بحافة مرفوعة ناعمة على درام مصقول داخل",
  {"shell": SH(), "base": [CHRM, BLK]}, MAJ + LIV, 2200, clr=C(0.5))
N("CTB-TDL-FUT-060", "coffee_table", "tea_disc_low", "Small tea disc table, black", "ترابيزة شاي قرص صغيرة، أسود",
  "Tea table 60 cm: the tea disc in black gloss", "ترابيزة شاي 60 سم: نفس القرص أسود لامع",
  {"shell": SH(GBK), "base": [CHRM, BLK]}, MAJ + BED, 1800, {"Dm": 0.60, "H": 0.30}, clr=C(0.5))
# ---------------------------------------------------------------- bedroom
N("BED-CNW-FUT-180", "bed", "bed_cantilever_wings", "Cantilever bed with bedside wings, king", "سرير كابولي بأجنحة كومودينو، كينج",
  "Bed: a gloss-white frame cantilevered off a small central plinth with an LED glow, a soft rounded white leather headboard with integrated floating gloss bedside wings lit from below",
  "سرير: فريم أبيض لامع طالع كابولي من قاعدة صغيرة في النص بإضاءة LED، ضهر جلد أبيض مدور ناعم بأجنحة كومودينو لامعة طايرة متصلة ومنورة من تحت",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 15900, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-CNW-FUT-160", "bed", "bed_cantilever_wings", "Cantilever bed with wings, queen, black", "سرير كابولي بأجنحة كوين، أسود",
  "Bed 160: the cantilever bed in black gloss with a grey boucle headboard", "سرير 160: نفس السرير الكابولي أسود لامع بضهر بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 14200, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
# ---------------------------------------------------------------- children
N("KWR-CAP-FUT-100", "wardrobe", "kids_wardrobe_capsule", "Children's capsule wardrobe, gloss white", "دولاب أطفال كبسولة، أبيض لامع",
  "Children's wardrobe: a soft-cornered gloss cabinet with two round-cornered push-open doors and circular finger pulls, on a recessed plinth",
  "دولاب أطفال: دولاب لامع بأركان ناعمة بضلفتين أركانهم مدورة بتتفتح بالضغط وفتحات مسك مدورة، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "base": [BLK, CHRM]}, KIDS, 4900, clr=C(0.7))
N("KWR-CAP-FUT-080", "wardrobe", "kids_wardrobe_capsule", "Small capsule wardrobe, white and slate", "دولاب كبسولة صغير، أبيض وإردوازي",
  "Children's wardrobe 80 cm: the capsule wardrobe with slate grey doors", "دولاب أطفال 80 سم: نفس الدولاب الكبسولة بضلف رمادي إردوازي",
  {"shell": SH(), "door": [SLDT, GWH], "base": [BLK, CHRM]}, KIDS, 4200, {"W": 0.80, "H": 1.40}, clr=C(0.7))
N("RUG-PLN-FUT-160", "rug", "kids_rug_planet", "Children's planet rug", "سجادة أطفال كوكب",
  "Children's round rug: a planet with one tilted ring band and two small moons in second tones", "سجادة أطفال مدورة: كوكب بحزام حلقة مايل وقمرين صغيرين بألوان تانية",
  KR(WHT, FOG), KIDS, 1600, clr=C(0.0))
N("RUG-PLN-FUT-200", "rug", "kids_rug_planet", "Large planet rug, charcoal", "سجادة كوكب كبيرة، فحمي",
  "Children's round rug 200 cm: the planet rug on a charcoal field", "سجادة أطفال مدورة 200 سم: نفس سجادة الكوكب على أرضية فحمي",
  KR(CHF, FOG), KIDS, 2300, {"Dm": 2.00}, clr=C(0.0))
# ---------------------------------------------------------------- office
N("OST-CPT-FUT-090", "storage_unit", "storage_capsule_tall", "Tall capsule office storage with LED niche", "دولاب مكتب كبسولة عالي بنيش LED",
  "Office storage: a tall soft-cornered gloss cabinet with two push-open doors below and an open rounded niche above lit by an LED line",
  "دولاب مكتب: دولاب عالي لامع بأركان ناعمة بضلفتين بالضغط تحت ونيش مدور مفتوح فوق منور بخط LED",
  {"shell": SH(), "door": SH(), "light": [GOP]}, OFF + LIV, 3900, clr=C(0.7))
N("OST-CPT-FUT-120", "storage_unit", "storage_capsule_tall", "Wide capsule office storage, black", "دولاب مكتب كبسولة عريض، أسود",
  "Office storage 120 cm: the capsule storage in black gloss", "دولاب مكتب 120 سم: نفس الدولاب الكبسولة أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "light": [GOP]}, OFF, 4600, {"W": 1.20}, clr=C(0.7))
N("DSK-LGL-FUT-160", "desk", "desk_l_gloss", "Gloss L-shaped corner desk", "مكتب زاوية L لامع",
  "Corner desk: a gloss-white L-top with a large inside radius, on a gloss waterfall end panel and a soft-cornered drawer pod under the return",
  "مكتب زاوية: سطح L أبيض لامع بزاوية داخلية مدورة كبيرة، على جنب شلال لامع ووحدة أدراج بأركان ناعمة تحت الجزء الراجع",
  {"shell": SH()}, OFF, 5600, clr=C(0.9))
N("TLP-ALD-FUT-048", "table_lamp", "table_lamp_arc_led", "Arc LED desk lamp, chrome", "أباجورة مكتب قوس LED، كروم",
  "Desk lamp: a polished round base with a thin tube that arcs up and over, ending in a slim opal LED head facing down",
  "أباجورة مكتب: قاعدة مدورة مصقولة بماسورة رفيعة بتطلع وتلف لفوق، آخرها راس LED أوبال رفيعة باصة لتحت",
  {"metal": [CHRM, BLK], "glass": [GOP]}, OFF + BED + KIDS, 890, clr=C(0.1))
N("TLP-ALD-FUT-040", "table_lamp", "table_lamp_arc_led", "Small arc LED desk lamp, black", "أباجورة مكتب قوس LED صغيرة، أسود",
  "Desk lamp 40 cm: the arc LED lamp in black", "أباجورة مكتب 40 سم: نفس أباجورة القوس أسود",
  {"metal": [BLK, CHRM], "glass": [GOP]}, OFF + KIDS, 790, {"H": 0.40}, clr=C(0.1))
# ---------------------------------------------------------------- lighting
N("PND-RST-FUT-060", "pendant", "pendant_rings_stack", "Stacked rings LED pendant", "نجفة حلقات LED متراصة",
  "Pendant: three horizontal opal LED rings of falling size stacked into a cone, hung on three cables", "نجفة: 3 حلقات LED أوبال أفقية بأحجام متدرجة متراصة على شكل مخروط، متعلقة بـ3 كابلات",
  {"glass": [GOP], "metal": [CHRM, BLK]}, DIN + LIV + ENT, 3200, clr=C(0.0))
N("PND-RST-FUT-090", "pendant", "pendant_rings_stack", "Large stacked rings pendant, four rings", "نجفة حلقات متراصة كبيرة، 4 حلقات",
  "Pendant 90 cm: the stacked rings pendant with four rings and black cables", "نجفة 90 سم: نفس النجفة بـ4 حلقات وكابلات سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, DIN + ENT + MAJ, 4400, {"Dm": 0.90, "n": 4}, clr=C(0.0))
N("CLG-WVP-FUT-090", "ceiling_light", "ceiling_wave_panel", "Wave LED flush ceiling panel", "إضاءة سقف لوح موجة LED",
  "Flush ceiling light: a soft-cornered gloss panel with an opal LED face shaped like a slow wave across its underside", "إضاءة سقف: لوح لامع بأركان ناعمة بوش LED أوبال على شكل موجة هادية تحته",
  {"shell": SH(), "glass": [GOP]}, BED + OFF + ENT, 1600, clr=C(0.0))
N("WSC-CPV-FUT-040", "wall_light", "sconce_capsule_vertical", "Vertical capsule LED wall light", "أبليك كبسولة رأسي LED",
  "Wall light: a vertical gloss capsule with an opal LED slot down its face", "أبليك: كبسولة رأسية لامعة بفتحة LED أوبال على وشها",
  {"shell": SH(), "glass": [GOP]}, BED + ENT + BTH + LIV, 780, clr=C(0.1))
N("WSC-CPV-FUT-060", "wall_light", "sconce_capsule_vertical", "Tall capsule LED wall light, black", "أبليك كبسولة رأسي عالي، أسود",
  "Wall light 60 cm: the capsule sconce in black gloss", "أبليك 60 سم: نفس الأبليك الكبسولة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP]}, ENT + LIV + DIN, 950, {"H": 0.60, "W": 0.14}, clr=C(0.1))
# ---------------------------------------------------------------- bathroom
N("TWR-LOP-FUT-050", "towel_radiator", "towel_warmer_loop", "Rounded loop towel warmer, chrome", "سخان فوط لفة مدورة، كروم",
  "Towel warmer: a tall rounded loop of polished tube with five horizontal bars inside, wall fixed", "سخان فوط: لفة عالية مدورة من ماسورة مصقولة جواها 5 قضبان أفقية، متثبت على الحيطة",
  {"metal": [CHRM, BLK, SST]}, BTH, 1900, clr=C(0.3))
N("TUB-CPR-FUT-170", "bath", "bathtub_capsule_rect", "Floating capsule bathtub", "بانيو كبسولة طاير",
  "Freestanding bathtub: a soft capsule-cornered gloss shell with straight sides, a thin rim and a recessed plinth that makes it float",
  "بانيو مستقل: قشرة لامعة بأركان كبسولة ناعمة وجوانب مستقيمة، حافة رفيعة وقاعدة داخلة بتخليه يبان طاير",
  {"ceramic": [CER, GBK, SLDW], "base": [BLK, CHRM]}, BTH, 12400, clr=C(0.8))
# ---------------------------------------------------------------- entrance
N("BEN-SHC-FUT-120", "bench", "bench_shoe_capsule", "Capsule shoe bench with niche", "بنش جزم كبسولة بنيش",
  "Entrance shoe bench: a gloss capsule with a white leather top pad and a long open rounded shoe niche, on a recessed plinth",
  "بنش جزم للمدخل: كبسولة لامعة بمخدة جلد أبيض فوق ونيش جزم مدور طويل مفتوح، على قاعدة داخلة",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM]}, ENT, 2700, clr=C(0.5), seats=2, seat_h=0.46)

N("DSK-LGL-FUT-140", "desk", "desk_l_gloss", "Compact gloss L-desk, black", "مكتب زاوية L صغير، أسود",
  "Corner desk 140 cm: the L-desk in black gloss with a 110 cm return", "مكتب زاوية 140 سم: نفس مكتب L أسود لامع بجزء راجع 110 سم",
  {"shell": SH(GBK)}, OFF + BED, 4900, {"W": 1.40, "R": 1.10}, clr=C(0.9))
N("CLG-WVP-FUT-060", "ceiling_light", "ceiling_wave_panel", "Small wave ceiling panel, black", "إضاءة سقف لوح موجة صغير، أسود",
  "Flush ceiling light 60 cm: the wave panel in black gloss", "إضاءة سقف 60 سم: نفس لوح الموجة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP]}, BTH + ENT + KIDS, 1200, {"W": 0.60, "D": 0.36}, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "52-futuristic-d", "items": items}, open(os.path.join(HERE, "batch_52_futuristic_d.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
