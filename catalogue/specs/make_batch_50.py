"""Writes batch_50_futuristic_b.json: 40 futuristic pieces (living, bedroom, children, office, dining,
bathroom, lighting, decor): pods, rounded cells, LED reveals and glowing rings. 21 new builders in
tools/procedural/fut_b50.py and 19 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_50.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b50"):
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
# ---------------------------------------------------------------- living
N("SOF-ARP-FUT-250", "sofa", "sofa_arc_pods", "Arc pod sectional sofa, white leather", "كنبة مودولار بودات على قوس، جلد أبيض",
  "Curved sectional: three upholstered pod modules set on an arc, each a soft seat with its own rounded back segment, on a shared recessed gloss plinth",
  "كنبة مودولار منحنية: 3 وحدات بود منجدة على قوس، كل واحدة قعدة طرية بضهر مدور لوحده، على قاعدة لامعة داخلة مشتركة",
  {"fabric": UP(), "base": SH(GBK) + [CHRM]}, LIV, 16500, clr=C(0.9), seats=3, seat_h=0.42)
N("SOF-ARP-FUT-340", "sofa", "sofa_arc_pods", "Large arc pod sectional, grey boucle", "كنبة بودات على قوس كبيرة، بوكليه رمادي",
  "Curved sectional with four pods on a wider arc in grey boucle", "كنبة منحنية بـ4 بودات على قوس أوسع بوكليه رمادي",
  {"fabric": UP(BCLG), "base": SH(GBK) + [CHRM]}, LIV + ["majlis"], 21500, {"n": 4, "R": 1.90}, clr=C(0.9), seats=4, seat_h=0.42)
N("CHL-WAV-FUT-160", "chaise_longue", "chaise_wave", "Wave chaise longue, gloss white", "شيزلونج موجة، أبيض لامع",
  "Chaise longue: a single moulded gloss wave rising from foot to head on two chrome blade supports, with a thin white leather pad following the curve",
  "شيزلونج: موجة واحدة مشكلة لامعة طالعة من الرجل للراس على دعامتين كروم رفاع، بمخدة جلد أبيض رفيعة ماشية مع الانحناء",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, LIV + BED, 7900, clr=C(0.5, 0.0, 0.4, 0.4), seats=1, seat_h=0.34)
N("CHL-WAV-FUT-170", "chaise_longue", "chaise_wave", "Long wave chaise longue, black", "شيزلونج موجة طويل، أسود",
  "Chaise longue 170 cm: the wave chaise in black gloss with a grey boucle pad", "شيزلونج 170 سم: نفس الشيزلونج الموجة أسود لامع بمخدة بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [CHRM, BLK]}, LIV + BED, 8400, {"L": 1.70, "W": 0.66}, clr=C(0.5, 0.0, 0.4, 0.4), seats=1, seat_h=0.34)
N("CTB-LNS-FUT-110", "coffee_table", "coffee_lens_glass", "Lens glass coffee table on hoops", "ترابيزة قهوة زجاج عدسة على حلقات",
  "Coffee table: a lens-shaped 12 mm clear glass top on three polished chrome hoop legs", "ترابيزة قهوة: سطح زجاج شفاف 12 مم على شكل عدسة على 3 رجول حلقات كروم مصقول",
  {"glass": [CLR], "metal": [CHRM, BLK, SST]}, LIV, 3600, clr=C(0.5))
N("CTB-LNS-FUT-130", "coffee_table", "coffee_lens_glass", "Large lens glass coffee table, black hoops", "ترابيزة قهوة عدسة كبيرة، حلقات سودا",
  "Coffee table 130 cm: the lens glass table on black hoops", "ترابيزة قهوة 130 سم: نفس ترابيزة العدسة على حلقات سودا",
  {"glass": [CLR], "metal": [BLK, CHRM]}, LIV + ["majlis"], 4100, {"W": 1.30, "D": 0.80}, clr=C(0.5))
N("CTB-MLD-FUT-120", "coffee_table", "coffee_monolith_led", "Floating monolith coffee table with LED", "ترابيزة قهوة بلوك طاير بإضاءة LED",
  "Coffee table: a soft-cornered gloss-white block that floats on a recessed base lit by a hidden LED line", "ترابيزة قهوة: بلوك أبيض لامع بأركان ناعمة طاير على قاعدة داخلة منورة بخط LED مخفي",
  {"shell": SH(), "base": [BLK, CHRM], "light": [GOP]}, LIV, 4200, clr=C(0.5))
N("CTB-MLD-FUT-090", "coffee_table", "coffee_monolith_led", "Square floating monolith table, black", "ترابيزة بلوك طاير مربعة، أسود",
  "Coffee table 90 x 90 cm: the floating monolith in black gloss", "ترابيزة قهوة 90 × 90 سم: نفس البلوك الطاير أسود لامع",
  {"shell": SH(GBK), "base": [BLK, CHRM], "light": [GOP]}, LIV + ["majlis"], 3900, {"W": 0.90, "D": 0.90}, clr=C(0.5))
N("CNW-WAV-FUT-120", "wall_console", "console_wave_wall", "Wave wall console, gloss white", "كونسول حيطة موجة، أبيض لامع",
  "Wall console: a moulded gloss C-curve, top shelf flowing down the wall and back out as a lower shelf, fixed to the wall only",
  "كونسول حيطة: منحنى C مشكل لامع، الرف اللي فوق بينزل على الحيطة ويرجع يطلع رف تحت، متثبت في الحيطة بس",
  {"shell": SH()}, ENT + LIV, 2600, clr=C(0.4))
N("CNW-WAV-FUT-090", "wall_console", "console_wave_wall", "Small wave wall console, black", "كونسول حيطة موجة صغير، أسود",
  "Wall console 90 cm: the wave console in black gloss", "كونسول حيطة 90 سم: نفس الكونسول الموجة أسود لامع",
  {"shell": SH(GBK)}, ENT + BED + BTH, 2200, {"W": 0.90, "D": 0.28}, clr=C(0.4))
N("BKC-RCL-FUT-120", "bookcase", "bookcase_rounded_cells", "Rounded cell bookcase, gloss white", "مكتبة خانات مدورة، أبيض لامع",
  "Bookcase: one thick gloss panel pierced by a grid of soft-cornered cells, with a back panel", "مكتبة: لوح سميك لامع مخرم بشبكة خانات بأركان ناعمة، بضهر",
  {"shell": SH(), "back": SH(GBK)}, LIV + OFF, 5200, clr=C(0.6))
N("BKC-RCL-FUT-080", "bookcase", "bookcase_rounded_cells", "Narrow rounded cell bookcase, black", "مكتبة خانات مدورة ضيقة، أسود",
  "Bookcase 80 cm: two columns of rounded cells in black gloss with a white back", "مكتبة 80 سم: عمودين خانات مدورة أسود لامع بضهر أبيض",
  {"shell": SH(GBK), "back": SH()}, LIV + OFF + KIDS, 3900, {"W": 0.80, "cols": 2}, clr=C(0.6))
# ---------------------------------------------------------------- bedroom
N("BED-RND-FUT-240", "bed", "bed_round_platform", "Round platform bed with LED glow", "سرير مدور على منصة بإضاءة LED",
  "Round bed: a gloss disc platform on a recessed plinth with an LED glow, a curved low upholstered headboard on the back half and a round 210 cm mattress",
  "سرير مدور: منصة قرص لامعة على قاعدة داخلة بإضاءة LED، ضهر منجد منحني واطي على النص اللي ورا ومرتبة مدورة 210 سم",
  {"shell": SH(), "base": [BLK, CHRM], "light": [GOP], "fabric": UP(), **BDF}, BED, 18500, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-RND-FUT-220", "bed", "bed_round_platform", "Round platform bed, black and grey boucle", "سرير مدور على منصة، أسود وبوكليه رمادي",
  "Round bed 220 cm: the round platform in black gloss with a grey boucle headboard and a 200 cm mattress", "سرير مدور 220 سم: نفس المنصة المدورة أسود لامع بضهر بوكليه رمادي ومرتبة 200 سم",
  {"shell": SH(GBK), "base": [BLK, CHRM], "light": [GOP], "fabric": UP(BCLG), **BDF}, BED, 16900, {"Dm": 2.20, "mat": 2.00}, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-POD-FUT-090", "bed", "kids_bed_pod", "Children's capsule pod bed", "سرير أطفال كبسولة",
  "Children's bed: a gloss pod with a high rounded side and a soft hood over the head end with a reading LED line, low to the floor, for a 90 x 200 cm mattress",
  "سرير أطفال: بود لامع بجنب عالي مدور وغطا ناعم فوق ناحية الراس فيه خط LED للقراية، واطي على الأرض، لمرتبة 90 × 200 سم",
  {"shell": SH(), "light": [GOP], **KBF}, KIDS, 6900, clr=C(0.6, 0.0, 0.6, 0.0))
N("BED-POD-FUT-120", "bed", "kids_bed_pod", "Wide capsule pod bed, grey gloss", "سرير كبسولة عريض، رمادي لامع",
  "Children's bed 120: the capsule pod in slate solid surface for a 120 x 200 cm mattress", "سرير أطفال 120: نفس الكبسولة حجر صناعي رمادي إردوازي لمرتبة 120 × 200 سم",
  {"shell": [SLDT, GWH, GBK], "light": [GOP], **KBF}, KIDS + BED, 7900, {"mw": 1.20}, clr=C(0.6, 0.0, 0.6, 0.0))
N("WRD-LED-FUT-180", "wardrobe", "wardrobe_led_reveal", "LED reveal wardrobe, three doors, gloss white", "دولاب 3 ضلف بخطوط LED، أبيض لامع",
  "Wardrobe: tall gloss-white push-open doors separated by vertical LED reveal lines, a recessed plinth and a flush top",
  "دولاب: ضلف عالية أبيض لامع بتتفتح بالضغط بينها خطوط LED رأسية، قاعدة داخلة وسقف مستوي",
  {"body": SH(), "door": SH(), "light": [GOP], "base": [BLK, CHRM]}, BED, 11800, clr=C(0.9))
N("WRD-LED-FUT-240", "wardrobe", "wardrobe_led_reveal", "Four-door LED reveal wardrobe, black", "دولاب 4 ضلف بخطوط LED، أسود",
  "Wardrobe 240 cm: four black gloss doors with LED reveals", "دولاب 240 سم: 4 ضلف أسود لامع بخطوط LED",
  {"body": SH(GBK), "door": SH(GBK), "light": [GOP], "base": [BLK, CHRM]}, BED, 14900, {"W": 2.40, "n": 4}, clr=C(0.9))
# ---------------------------------------------------------------- office
N("OCH-SHL-FUT-062", "office_chair", "office_chair_shell", "Shell task chair, gloss white and chrome", "كرسي مكتب قشرة، أبيض لامع وكروم",
  "Task chair: a one-piece moulded gloss shell with a soft white leather seat pad on a chrome gas column and five-star chrome base with castors",
  "كرسي مكتب: قشرة واحدة مشكلة لامعة بمخدة قعدة جلد أبيض على عمود غاز كروم وقاعدة نجمة 5 كروم بعجل",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, OFF, 2400, clr=C(0.6), seats=1, seat_h=0.46)
N("OCH-SHL-FUT-063", "office_chair", "office_chair_shell", "Shell task chair, black", "كرسي مكتب قشرة، أسود",
  "Task chair: the shell task chair in black gloss with a black leather pad", "كرسي مكتب: نفس الكرسي القشرة أسود لامع بمخدة جلد أسود",
  {"shell": SH(GBK), "fabric": UP(LBK), "metal": [CHRM, BLK]}, OFF + KIDS, 2400, clr=C(0.6), seats=1, seat_h=0.46)
N("DKW-FLD-FUT-140", "wall_desk", "desk_wall_floating_led", "Floating wall desk with LED line", "مكتب حيطة طاير بخط LED",
  "Wall desk: a thick soft-cornered gloss slab cantilevered from the wall with a slim drawer and an LED line glowing under its front edge",
  "مكتب حيطة: لوح سميك لامع بأركان ناعمة طالع من الحيطة بدرج رفيع وخط LED بينور تحت الحرف القدامي",
  {"shell": SH(), "light": [GOP]}, OFF + BED + KIDS, 3100, clr=C(0.9))
N("DKW-FLD-FUT-110", "wall_desk", "desk_wall_floating_led", "Compact floating wall desk, black", "مكتب حيطة طاير صغير، أسود",
  "Wall desk 110 cm: the floating desk in black gloss", "مكتب حيطة 110 سم: نفس المكتب الطاير أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, OFF + BED, 2700, {"W": 1.10, "D": 0.50}, clr=C(0.9))
# ---------------------------------------------------------------- dining
N("DCH-CNS-FUT-050", "dining_chair", "dining_chair_cantilever_shell", "Cantilever shell chair, white", "كرسي قشرة كابولي، أبيض",
  "Dining chair: a moulded gloss shell on a cantilevered chrome tube frame that runs back along the floor and up under the seat",
  "كرسي سفرة: قشرة مشكلة لامعة على فريم ماسورة كروم كابولي ماشي لورا على الأرض وطالع تحت القعدة",
  {"shell": SH(), "metal": [CHRM, BLK]}, DIN + OFF, 1550, clr=C(0.6), seats=1, seat_h=0.46)
N("DCH-CNS-FUT-051", "dining_chair", "dining_chair_cantilever_shell", "Cantilever shell chair, black", "كرسي قشرة كابولي، أسود",
  "Dining chair: the cantilever shell chair in black gloss on chrome", "كرسي سفرة: نفس الكرسي الكابولي أسود لامع على كروم",
  {"shell": SH(GBK), "metal": [CHRM, BLK]}, DIN + OFF, 1550, clr=C(0.6), seats=1, seat_h=0.46)
# ---------------------------------------------------------------- lighting
N("CLG-HLO-FUT-080", "ceiling_light", "ceiling_halo_ring", "Halo ring ceiling light", "إضاءة سقف حلقة هالة",
  "Ceiling light: a wide LED halo ring held a few centimetres below the ceiling on three slim rods", "إضاءة سقف: حلقة LED هالة واسعة نازلة كام سم تحت السقف على 3 أسياخ رفيعة",
  {"glass": [GOP], "metal": [CHRM, BLK, GWH]}, LIV + BED + DIN, 2600, clr=C(0.0))
N("CLG-HLO-FUT-120", "ceiling_light", "ceiling_halo_ring", "Large halo ring ceiling light, black", "إضاءة سقف حلقة هالة كبيرة، أسود",
  "Ceiling light 120 cm: the halo ring in black", "إضاءة سقف 120 سم: نفس حلقة الهالة أسود",
  {"glass": [GOP], "metal": [BLK, CHRM]}, LIV + ["majlis"], 3600, {"Dm": 1.20}, clr=C(0.0))
N("PND-DSF-FUT-060", "pendant", "pendant_disc_float", "Floating disc LED pendant", "نجفة قرص طاير LED",
  "Pendant: a thin gloss disc with an opal LED face beneath, hung level on three fine cables", "نجفة: قرص لامع رفيع بوش LED أوبال من تحت، متعلق مستوي بـ3 كابلات رفيعة",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, DIN + LIV + OFF, 2100, clr=C(0.0))
N("PND-DSF-FUT-090", "pendant", "pendant_disc_float", "Large floating disc pendant, black", "نجفة قرص طاير كبيرة، أسود",
  "Pendant 90 cm: the floating disc in black gloss", "نجفة 90 سم: نفس القرص الطاير أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, DIN + LIV, 2900, {"Dm": 0.90}, clr=C(0.0))
N("FLP-BLD-FUT-160", "floor_lamp", "floor_lamp_blade", "LED blade floor lamp, gloss white", "أباجورة أرضية شفرة LED، أبيض لامع",
  "Floor lamp: a slim vertical gloss blade on a round chrome base, its front edge an opal LED line", "أباجورة أرضية: شفرة رأسية رفيعة لامعة على قاعدة كروم مدورة، حرفها القدامي خط LED أوبال",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + OFF, 1900, clr=C(0.3))
N("FLP-BLD-FUT-180", "floor_lamp", "floor_lamp_blade", "Tall LED blade floor lamp, black", "أباجورة أرضية شفرة LED عالية، أسود",
  "Floor lamp 180 cm: the blade lamp in black gloss", "أباجورة أرضية 180 سم: نفس أباجورة الشفرة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, LIV + ENT, 2100, {"H": 1.80}, clr=C(0.3))
N("TLP-HLA-FUT-042", "table_lamp", "table_lamp_halo_arc", "Halo arc LED table lamp", "أباجورة قوس هالة LED",
  "Table lamp: an opal LED ring standing on edge, broken at the bottom where it rises from a polished round base", "أباجورة: حلقة LED أوبال واقفة على حرفها، مقطوعة من تحت عند طلوعها من قاعدة مدورة مصقولة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + OFF, 980, clr=C(0.1))
N("TLP-HLA-FUT-030", "table_lamp", "table_lamp_halo_arc", "Small halo arc table lamp, black", "أباجورة قوس هالة صغيرة، أسود",
  "Table lamp 30 cm: the halo arc lamp on a black base", "أباجورة 30 سم: نفس أباجورة القوس على قاعدة سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS + OFF, 790, {"H": 0.30}, clr=C(0.1))
N("MIR-RLR-FUT-080", "mirror", "mirror_round_led_rim", "Round LED rim mirror", "مراية مدورة بحرف LED",
  "Wall mirror: a round mirror with an opal LED rim set in a slim chrome bezel", "مراية حيطة: مراية مدورة بحرف LED أوبال في إطار كروم رفيع",
  {"glass": [MIR], "light": [GOP], "metal": [CHRM, BLK]}, BTH + ENT + BED, 1900, clr=C(0.3))
N("MIR-RLR-FUT-060", "mirror", "mirror_round_led_rim", "Small round LED rim mirror, black", "مراية مدورة صغيرة بحرف LED، أسود",
  "Wall mirror 60 cm: the LED rim mirror with a black bezel", "مراية حيطة 60 سم: نفس المراية بحرف LED وإطار أسود",
  {"glass": [MIR], "light": [GOP], "metal": [BLK, CHRM]}, BTH + ENT, 1500, {"Dm": 0.60}, clr=C(0.3))
# ---------------------------------------------------------------- decor
N("ART-LBX-FUT-090", "wall_art", "art_lightbox_orbit", "Orbit lightbox wall art", "لوحة صندوق ضوء مدار",
  "Wall art: a gloss panel with an off-centre recessed circle lit from within and a thin chrome orbit line in relief", "لوحة حيطة: لوح لامع فيه دايرة غاطسة بتنور من جوا مش في النص وخط مدار كروم رفيع بارز",
  {"panel": SH(), "light": [GOP], "metal": [CHRM, BLK]}, LIV + ENT + OFF, 1800, clr=C(0.2))
N("ART-LBX-FUT-120", "wall_art", "art_lightbox_orbit", "Large orbit lightbox art, black", "لوحة صندوق ضوء مدار كبيرة، أسود",
  "Wall art 120 x 90 cm: the orbit lightbox in black gloss", "لوحة حيطة 120 × 90 سم: نفس اللوحة أسود لامع",
  {"panel": SH(GBK), "light": [GOP], "metal": [CHRM, BLK]}, LIV + ["majlis"], 2400, {"W": 1.20, "H": 0.90}, clr=C(0.2))
N("PLT-POD-FUT-075", "planter", "planter_pod_tripod", "Pod planter on chrome tripod", "قصرية بود على حامل 3 رجول كروم",
  "Planter: a gloss egg-shaped pod on a chrome tripod, open at the top", "قصرية زرع: بود لامع على شكل بيضة على حامل كروم 3 رجول، مفتوح من فوق",
  {"pot": SH(), "metal": [CHRM, BLK]}, LIV + ENT + OFF, 980, clr=C(0.1))
N("RUG-ORB-FUT-200", "rug", "rug_orbit_lines", "Orbit lines rug, grey and white", "سجادة خطوط مدار، رمادي وأبيض",
  "Rug: a plain low-pile field crossed by three thin elliptical orbit lines in a second tone", "سجادة: أرضية سادة وبر قصير عليها 3 خطوط مدار بيضاوية رفيعة بلون تاني",
  {"fabric": [FOG, STN, CHF], "accent": [WHT, CHF, FOG]}, LIV + BED + OFF, 2900, clr=C(0.0))
# ---------------------------------------------------------------- bathroom
N("BSN-BBL-FUT-042", "basin", "basin_bubble_vessel", "Bubble vessel basin, gloss white", "حوض فقاعة فوق الرخامة، أبيض لامع",
  "Countertop basin: a gloss ceramic bubble-form vessel cut by a flat rim", "حوض فوق الرخامة: إناء سيراميك لامع على شكل فقاعة مقطوع بحافة مستوية",
  {"ceramic": [CER, GBK]}, BTH, 1450, clr=C(0.5))

N("BSN-BBL-FUT-036", "basin", "basin_bubble_vessel", "Small bubble vessel basin, black gloss", "حوض فقاعة صغير، أسود لامع",
  "Countertop basin 36 cm: the bubble vessel in black gloss ceramic", "حوض فوق الرخامة 36 سم: نفس حوض الفقاعة سيراميك أسود لامع",
  {"ceramic": [GBK, CER]}, BTH, 1350, {"Dm": 0.36, "H": 0.13}, clr=C(0.5))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "50-futuristic-b", "items": items}, open(os.path.join(HERE, "batch_50_futuristic_b.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
