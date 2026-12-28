"""Writes batch_26_modern_thin.json: 20 modern pieces, four for each room-kit slot that still had
only one modern piece after batch 25: children's nightstand, dining serving trolley, entrance
joinery, bathroom roll holder and robe hooks. Run: python3 -I catalogue/specs/make_batch_26.py
Twelve builders are new (tools/procedural/modern_b26.py); eight reuse earlier builders at a new
size and finish. All prices are estimates (price_est)."""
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
MOD = ["modern"]; WRM = ["warm_contemporary"]; SCN = ["scandinavian"]
KIDS = ["children_bedroom"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, spec_en, spec_ar,
         clr=None, vgrain=None, mod="modern_b26", fam="MOD"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr or C(), "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})



PLS, CLR, BRZ, GBK = "MAT-PLS-LIM-001", "MAT-GLS-CLR-001", "MAT-GLS-BRZ-001", "MAT-PNT-GBK-001"
SAN = ["bathroom"]; ENT = ["entrance"]; DIN = ["dining"]

# ================================================================== KIDS' NIGHTSTANDS
proc("NST-OPN-MOD-038", "nightstand", "furniture", "Child's open bedside with two cubbies, rounded, on oak legs",
     "كومودينو أطفال مفتوح بخانتين، زوايا مدورة، على رجول بلوط", "nightstand_kid_open", {},
     {"body": [PWH, PSG, PSK, GRG], "legs": [OAK, WOK, PWH]}, {"body": PWH, "legs": OAK}, MOD + SCN, KIDS, "budget", 490,
     "Child's open bedside in white lacquered MDF with 40 mm rounded corners and two open cubbies, one over the other, for a lamp, books and a cup (no drawers, so nothing to trap fingers), on four 32 mm solid-oak legs, {dims}.",
     "كومودينو أطفال مفتوح MDF دهان أبيض بزوايا مدورة 40 مم وخانتين مفتوحتين فوق بعض للأباجورة والكتب والكوباية (من غير أدراج، فمفيش حاجة تقفل على صوابعهم)، على 4 رجول بلوط مصمت 32 مم، {dims}.", clr=C(0.4))
proc("NST-DRM-MOD-038", "nightstand", "furniture", "Child's drum bedside with rounded opening and oak lid",
     "كومودينو أطفال أسطواني بفتحة مدورة وغطا بلوط", "nightstand_kid_drum", {},
     {"body": [PSG, PWH, PSK, GRG], "top": [OAK, WOK]}, {"body": PSG, "top": OAK}, MOD + SCN, KIDS, "mid", 620,
     "Child's drum bedside, 38 cm across, in sage satin lacquer with a tall rounded opening and an inner shelf, under a solid oak lid with a 1 cm overhang and softened edge. No corners at all, {dims}.",
     "كومودينو أطفال أسطواني قطره 38 سم، دهان ساتان أخضر سيج، بفتحة طويلة مدورة ورف جوه، وغطا بلوط مصمت طالع 1 سم بحرف ناعم. مفيهوش ولا زاوية، {dims}.", clr=C(0.4))
proc("NSW-FLT-MOD-040", "wall_nightstand", "furniture", "Child's floating bedside shelf with drawer, white and oak",
     "كومودينو أطفال معلق بدرج، أبيض وبلوط", "nightstand_floating", {"W": 0.40, "D": 0.30, "H": 0.16},
     {"body": [PWH, OAK, PSG], "drawer": [OAK, PWH, PSG]}, {"body": PWH, "drawer": OAK}, MOD + SCN, KIDS, "budget", 420,
     "Wall-hung bedside for a child's room: white lacquered box with one oak-veneer drawer on soft-close runners, hung on a concealed steel cleat into masonry at 45 to 50 cm, so the floor stays clear, {dims}.",
     "كومودينو معلق لأوضة الأطفال: صندوق دهان أبيض بدرج قشرة بلوط على مجاري بتقفل بهدوء، متعلق على حامل صلب مخفي في الحيطة على ارتفاع 45 لـ50 سم، فالأرض تفضل فاضية، {dims}.", mod="modern_bed", clr=C(0.4))
proc("NST-KID-MOD-040", "nightstand", "furniture", "Child's bedside with drawer, white and greige, oak legs",
     "كومودينو أطفال بدرج، أبيض وبيج رمادي، رجول بلوط", "nightstand_kid", {},
     {"body": [PWH, GRG, PSK], "drawer": [GRG, PWH, PSG], "handle": [OAK, PWH], "legs": [OAK, WOK]},
     {"body": PWH, "drawer": GRG, "handle": OAK, "legs": OAK}, MOD + SCN, KIDS, "budget", 520,
     "Child's bedside with rounded corners, white lacquered body and a greige drawer front with a turned oak pull, on splayed oak legs, {dims}.",
     "كومودينو أطفال بزوايا مدورة، جسم دهان أبيض ووش درج بيج رمادي بمقبض بلوط مخروط، على رجول بلوط مايلة، {dims}.", mod="kids", clr=C(0.4))

# ================================================================== SERVING TROLLEYS
proc("TRL-GLS-MOD-080", "serving_trolley", "furniture", "Serving trolley, black square frame, smoked glass shelves",
     "ترولي تقديم، فريم أسود مربع، أرفف زجاج فاميه", "trolley_glass", {},
     {"metal": [MBK, SST, BRS], "glass": [BRZ, CLR]}, {"metal": MBK, "glass": BRZ}, MOD, DIN + ["living", "majlis"], "mid", 1450,
     "Serving trolley in 20 mm square steel, matte black powder coat, with two 8 mm tempered smoked-glass shelves set into the frame, a side push bar, two braked castors and two glides. Takes about 15 kg per shelf, {dims}.",
     "ترولي تقديم حديد مربع 20 مم دهان بودرة أسود مطفي، برفين زجاج سيكوريت فاميه 8 مم داخلين في الفريم، ومسكة جنب، وعجلتين بفرامل ورجلين ثابتين. الرف بيشيل حوالي 15 كجم، {dims}.", clr=C(0.6))
proc("TRL-TIR-MOD-046", "trolley", "furniture", "Three-tier steel trolley, matte black",
     "ترولي حديد 3 أدوار، أسود مطفي", "trolley_tiers", {},
     {"metal": [MBK, PWH, PSG, SST], "trim": [MBK, BLK]}, {"metal": MBK, "trim": BLK}, MOD, DIN + ["home_office", "bathroom", "children_bedroom"], "budget", 390,
     "Three-tier utility trolley: pressed-steel trays with 6 cm rims on round posts, a top handle loop and four castors, matte black powder coat. For tea things, napkins and spare cups, {dims}.",
     "ترولي خدمة 3 أدوار: صواني صاج بحواف 6 سم على قوايم مدورة، بمسكة فوق و4 عجل، دهان بودرة أسود مطفي. للشاي والمناديل والفناجين الزيادة، {dims}.", clr=C(0.5))
proc("TRL-SRV-MOD-072", "serving_trolley", "furniture", "Tea trolley, matte black frame, smoked-oak trays",
     "ترولي شاي، فريم أسود مطفي، صواني بلوط مدخن", "serving_trolley", {},
     {"top": [SMK, OAK, WAL], "metal": [MBK, BRS, SST]}, {"top": SMK, "metal": MBK}, MOD + WRM, DIN + ["majlis", "living"], "mid", 1250,
     "Tea and serving trolley with a matte black steel frame and two smoked-oak trays with raised edges, on two castors, {dims}.",
     "ترولي شاي وتقديم بفريم حديد أسود مطفي وصينيتين بلوط مدخن بحواف مرفوعة، على عجلتين، {dims}.", mod="dining_office", clr=C(0.6))
proc("TRL-OFF-MOD-042", "trolley", "furniture", "Compact three-shelf trolley, black and smoked oak",
     "ترولي صغير 3 أرفف، أسود وبلوط مدخن", "trolley_office", {},
     {"wood": [SMK, OAK], "metal": [MBK, PWH], "trim": [PBK, MBK]}, {"wood": SMK, "metal": MBK, "trim": PBK}, MOD, DIN + ["living", "home_office"], "mid", 690,
     "Compact side trolley with three smoked-oak shelves on a matte black frame, on castors, for a coffee corner or beside the dining table, {dims}.",
     "ترولي جانبي صغير بـ3 أرفف بلوط مدخن على فريم أسود مطفي، على عجل، لركن القهوة أو جنب السفرة، {dims}.", mod="scandi_office", clr=C(0.5))

# ================================================================== ENTRANCE JOINERY
proc("WPN-FLU-MOD-120", "wall_panel", "architectural", "Reeded painted wall panel, 120 x 240 cm",
     "بانوه حيطة مضلع دهان، 120 × 240 سم", "wall_panel_fluted", {},
     {"panel": [PWH, GRG, PCH, PSG]}, {"panel": GRG}, MOD + WRM, ENT + ["living", "master_bedroom"], "mid", 1650,
     "Paint-grade MDF wall panel with 3 cm half-round reeds over a flat 10 cm base band, 22 mm overall. Panels butt-joint into a continuous wall; glued and pinned to battens, painted on site, {dims}.",
     "بانوه حيطة MDF للدهان، بتضليع نص دايرة 3 سم فوق شريط سادة 10 سم تحت، سمك كلي 22 مم. البانوهات بتتركب جنب بعض فتعمل حيطة متصلة؛ بتتلزق وتتدبس على مرابيع وتتدهن في الموقع، {dims}.")
proc("SKR-SHD-MOD-240", "skirting", "architectural", "Flush aluminium shadow-gap skirting, 80 mm, 2.4 m",
     "وزرة ألومنيوم غاطسة بفاصل ظل، 80 مم، 2.4 م", "skirting_shadow", {},
     {"metal": [MBK, SST, PWH], "trim": [PBK]}, {"metal": MBK, "trim": PBK}, MOD, ENT + ["living", "master_bedroom", "home_office"], "mid", 260,
     "Flush skirting profile in anodised aluminium, 80 mm high, set in line with the plaster with a 10 mm shadow reveal above. Fixed before plastering; 2.4 m lengths with internal and external corner pieces, {dims}.",
     "بروفيل وزرة ألومنيوم مؤكسد غاطس، ارتفاع 80 مم، على مستوى البياض وفوقه فاصل ظل 10 مم. بيتركب قبل البياض؛ أطوال 2.4 م مع قطع زوايا داخلية وخارجية، {dims}.")
proc("WPN-SLT-MOD-060", "wall_panel", "architectural", "Oak slat acoustic panel on black felt, 60 x 260 cm",
     "بانوه شرايح بلوط عازل للصوت على لباد أسود، 60 × 260 سم", "wall_slat", {},
     {"panel": [PCH, PBK], "wood": [OAK, SMK, WAL]}, {"panel": PBK, "wood": OAK}, MOD + SCN, ENT + ["living", "home_office"], "mid", 560,
     "Acoustic slat panel: natural oak-veneer slats on 9 mm black recycled-PET felt, screwed to the wall or ceiling. Several panels run side by side for a full wall, {dims}.",
     "بانوه شرايح عازل للصوت: شرايح قشرة بلوط طبيعي على لباد PET معاد تدويره أسود 9 مم، بيتربط بمسامير في الحيطة أو السقف. كذا بانوه جنب بعض بيعملوا حيطة كاملة، {dims}.", mod="modern_bed", vgrain=["wood"])
proc("NIC-ENT-MOD-060", "niche", "architectural", "Entrance display niche, plaster with black trim, 60 x 90 cm",
     "نيش عرض للمدخل، محارة بحلية سودا، 60 × 90 سم", "niche", {"W": 0.60, "H": 0.90, "D": 0.15},
     {"tile": [PLS, SLDW], "metal": [MBK, SST, BRS]}, {"tile": PLS, "metal": MBK}, MOD + WRM, ENT + ["living"], "mid", 1300,
     "Recessed display niche for an entrance wall, 60 x 90 x 15 cm, lined in smooth lime plaster with a slim matte black aluminium edge trim. Plan a warm LED strip in the head; needs a 150 mm deep stud or block wall, {dims}.",
     "نيش عرض غاطس لحيطة المدخل 60 × 90 × 15 سم، مبطن بمحارة جير ناعمة بحلية ألومنيوم سودا مطفية رفيعة. يتعمل له شريط ليد دافي فوق؛ محتاج حيطة عمقها 150 مم، {dims}.", mod="bath_modern")

# ================================================================== ROLL HOLDERS
proc("TRH-SHF-MOD-018", "roll_holder", "sanitary", "Roll holder with phone shelf, brushed steel",
     "حامل مناديل برف للموبايل، ستانلس مطفي", "roll_holder_shelf", {},
     {"metal": [SST, MBK, BRS], "paper": [PAP]}, {"metal": SST, "paper": PAP}, MOD, SAN, "budget", 260,
     "Toilet roll holder in brushed stainless steel (grade 304) with a flat shelf over it for a phone or wipes, on a concealed bracket, {dims}.",
     "حامل مناديل تواليت ستانلس 304 مطفي، فوقه رف سادة للموبايل أو المناديل المبلولة، على حامل مخفي، {dims}.")
proc("TRH-STD-MOD-070", "roll_holder", "sanitary", "Freestanding roll stand with spare-roll pole, matte black",
     "ستاند مناديل أرضي بعمود للرولات الزيادة، أسود مطفي", "roll_stand", {},
     {"metal": [MBK, SST, BRS], "paper": [PAP]}, {"metal": MBK, "paper": PAP}, MOD, SAN, "budget", 290,
     "Freestanding toilet roll stand: weighted round steel base, a pole that stores two spare rolls and an open arm for the roll in use, matte black powder coat. No drilling into tiles, {dims}.",
     "ستاند مناديل أرضي: قاعدة حديد مدورة تقيلة، وعمود بيشيل رولين زيادة، ودراع مفتوح للرول المستعمل، دهان بودرة أسود مطفي. من غير تخريم في السيراميك، {dims}.", clr=C(0.2))
proc("TRH-DBL-MOD-017", "roll_holder", "sanitary", "Double roll holder, matte black",
     "حامل مناديل دبل، أسود مطفي", "roll_holder_double", {},
     {"metal": [MBK, SST, BRS], "paper": [PAP]}, {"metal": MBK, "paper": PAP}, MOD, SAN, "budget", 280,
     "Double toilet roll holder: one tall slim wall plate with two open arms one above the other, the lower for the roll in use and the upper for a spare, in matte black stainless steel, {dims}.",
     "حامل مناديل دبل: قاعدة حيطة رفيعة طويلة بدراعين مفتوحين فوق بعض، التحتاني للرول المستعمل واللي فوقه للزيادة، ستانلس أسود مطفي، {dims}.")
proc("TRH-CVR-MOD-018", "roll_holder", "sanitary", "Roll holder with cover flap, brushed steel",
     "حامل مناديل بغطا، ستانلس مطفي", "roll_holder_cover", {},
     {"metal": [SST, MBK], "paper": [PAP]}, {"metal": SST, "paper": PAP}, MOD, SAN, "budget", 240,
     "Covered toilet roll holder in brushed stainless steel; the cover flap keeps the roll dry beside a shattaf, {dims}.",
     "حامل مناديل بغطا ستانلس مطفي؛ الغطا بيحمي الرول من الميه جنب الشطاف، {dims}.", mod="bath_classic")

# ================================================================== ROBE HOOKS
proc("HOK-KNB-MOD-012", "robe_hooks", "sanitary", "Pair of solid-oak peg hooks",
     "جوز علاقات خشب بلوط مصمت", "hooks_knob_pair", {},
     {"wood": [OAK, SMK, WAL]}, {"wood": OAK}, MOD + SCN, SAN + ENT + KIDS, "budget", 160,
     "Pair of turned solid-oak peg hooks with a mushroom head, oiled, fixed with a hidden dowel screw, {dims}.",
     "جوز علاقات بلوط مصمت مخروط براس شبه عيش الغراب، مدهون زيت، بيتركب بمسمار مخفي، {dims}.")
proc("HOK-DSC-MOD-015", "robe_hooks", "sanitary", "Pair of disc robe hooks, matte black",
     "جوز علاقات بقرص، أسود مطفي", "hooks_disc_pair", {},
     {"metal": [MBK, SST, BRS]}, {"metal": MBK}, MOD, SAN + ENT, "budget", 190,
     "Pair of robe hooks with a round rose, short pin and flat 4 cm front disc, matte black stainless steel, {dims}.",
     "جوز علاقات بقاعدة مدورة ومسمار قصير وقرص سادة 4 سم قدام، ستانلس أسود مطفي، {dims}.")
proc("HOK-BAR-MOD-050", "robe_hooks", "sanitary", "Five-pin hook bar, brushed steel",
     "شماعة بـ5 مسامير، ستانلس مطفي", "hooks_bar", {"W": 0.50, "n": 5},
     {"metal": [SST, MBK]}, {"metal": SST}, MOD, SAN + ENT, "budget", 290,
     "Hook bar, 50 cm, brushed stainless steel with five round pins ending in a disc, on two concealed fixings, {dims}.",
     "شماعة 50 سم ستانلس مطفي بـ5 مسامير مدورة آخرها قرص، على مثبتين مخفيين، {dims}.", mod="modern_b25")
proc("HOK-DBL-MOD-010", "robe_hooks", "sanitary", "Double robe hook, matte black",
     "علاقة روب دبل، أسود مطفي", "hook_double", {},
     {"metal": [MBK, SST, BRS]}, {"metal": MBK}, MOD, SAN + ENT, "budget", 130,
     "Double robe hook: square rose and one bent rod forming a short upper hook and a longer lower hook, matte black stainless steel, {dims}.",
     "علاقة روب دبل: قاعدة مربعة وسيخ واحد متني بيعمل علاقة فوق قصيرة وعلاقة تحت أطول، ستانلس أسود مطفي، {dims}.")

assert len(items) == 20, len(items)
assert len({i["code"] for i in items}) == 20
json.dump({"batch": "26-modern-thin", "items": items}, open(os.path.join(HERE, "batch_26_modern_thin.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
