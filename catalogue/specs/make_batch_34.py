"""Writes batch_34_modern_textiles.json: 40 modern textiles. 31 come from new builders in
tools/procedural/modern_b34.py (carved high-low pile rugs, cushions, throws, blinds, table linen);
6 are second sizes of those; 3 are modern-fabric curtains on the existing arabic.curtain builder
(shared geometry). Run: python3 -I catalogue/specs/make_batch_34.py. All prices are estimates."""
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

SEC.update({k: "textiles" for k in ("rug", "throw_cushion", "throw", "curtain", "blind", "table_runner", "placemat", "floor_cushion", "bed_runner")})
F = lambda c: "MAT-FAB-" + c
IVR, GRG, STN_, FOG_, CHR, BLKF, TER, OCH, OLV, IND, NVY, SND, CML, RST, SGE, OAT, LIN = (F("WHT-066"), F("GRG-066"), F("STN-066"), F("FOG-066"),
    F("CHR-066"), F("BLK-066"), F("TER-085"), F("OCH-066"), F("OLV-066"), F("IND-066"), F("NVY-084"), F("SND-066"), F("CML-066"), F("RST-066"),
    F("SGE-066"), F("OAT-066"), F("LIN-066"))
VSL, VBKF, VGRY, VCGN, VIVR = F("SLT-084"), F("BLK-084"), F("GRY-084"), F("CGN-084"), F("IVR-084")
BCLI, BCLG, BCLC, BCLO = F("BCL-001"), "MAT-BCL-GRY-001", "MAT-BCL-CHR-001", "MAT-BCL-OAT-001"
FELG, FELC, WAF, GAU, IVS = "MAT-FEL-GRY-001", "MAT-FEL-CHR-001", F("WAF-001"), F("GAU-001"), F("IVS-001")
ALU = SST   # brushed metal (no anodised-aluminium material in the library yet)

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, mod="modern_b34"):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", mod=mod, fam="MOD")

def RUG(code, fn, en, ar, se, sa, slots, rooms, price, params=None):
    N(code, "rug", fn, en, ar, "Hand-tufted wool rug with carved high-low pile (pattern 3 mm lower), cotton backing; " + se,
      "سجادة صوف معمولة باليد (تافتنج) بوبر عالي وواطي محفور (النقشة أوطى 3 مم)، ضهر قطن؛ " + sa, slots, rooms, price, params)

# ---------------------------------------------------------------- rugs
RUG("RUG-BRD-MDR-200", "rug_border_inset", "Inset-border rug, ivory and charcoal", "سجادة بحرف داخلي، أوف وايت وفحمي",
    "200 x 300 cm, an ivory field framed by a narrow charcoal band set in from the edge", "200 × 300 سم، أرضية أوف وايت ومحاطة بشريط فحمي رفيع داخل عن الحرف",
    {"fabric": [IVR, GRG, CHR], "accent": [CHR, BLKF, CML]}, LIV + BED, 3200)
RUG("RUG-BLK-MDR-200", "rug_offset_blocks", "Offset colour-block rug, greige, rust and charcoal", "سجادة بلوكات ألوان مزاحة، جريج وصدئي وفحمي",
    "200 x 300 cm, three overlapping colour blocks offset across a greige field", "200 × 300 سم، 3 بلوكات ألوان متداخلة مزاحة على أرضية جريج",
    {"fabric": [GRG, IVR, STN_], "accent": [RST, TER, OCH], "accent2": [CHR, NVY, OLV], "accent3": [SND, CML, IVR]}, LIV + OFF, 3600)
RUG("RUG-ARC-MDR-200", "rug_arcs", "Corner-arcs rug, sand and terracotta", "سجادة أقواس من الركن، رملي وطوبي",
    "200 x 300 cm, concentric quarter arcs sweeping out from one corner in carved terracotta lines on sand", "200 × 300 سم، أقواس ربع دايرة متداخلة طالعة من ركن بخطوط طوبي محفورة على أرضية رملي",
    {"fabric": [SND, IVR, GRG], "accent": [TER, CHR, OLV]}, LIV + BED, 3400)
RUG("RUG-PIN-MDR-200", "rug_pinstripe", "Pinstripe rug, charcoal with ivory lines", "سجادة خطوط رفيعة، فحمي بخطوط أوف وايت",
    "200 x 300 cm, fine unevenly spaced ivory stripes running the length of a charcoal field", "200 × 300 سم، خطوط أوف وايت رفيعة بمسافات مختلفة على طول أرضية فحمي",
    {"fabric": [CHR, NVY, GRG], "accent": [IVR, SND]}, LIV + OFF + BED, 3300)
RUG("RUG-CRC-MDR-200", "rug_circles", "Overlapping circles rug, ivory, ochre and olive", "سجادة دواير متداخلة، أوف وايت وأوكر وزيتي",
    "200 x 300 cm, two large overlapping circles in ochre and olive with the overlap in a third tone, on ivory", "200 × 300 سم، دايرتين كبار متداخلين أوكر وزيتي ومكان التداخل لون تالت، على أوف وايت",
    {"fabric": [IVR, GRG], "accent": [OCH, TER, SND], "accent2": [OLV, SGE, NVY], "accent3": [CHR, CML]}, LIV + OFF, 3700)
RUG("RUG-GRD-MDR-200", "rug_grid", "Fine grid rug, grey on grey", "سجادة شبكة رفيعة، رمادي على رمادي",
    "200 x 300 cm, a fine carved charcoal grid inside a wide plain border on a stone-grey field", "200 × 300 سم، شبكة فحمي رفيعة محفورة جوا حرف سادة عريض على أرضية رمادي حجري",
    {"fabric": [STN_, FOG_, IVR], "accent": [CHR, IVR]}, LIV + OFF + DIN, 3300)
RUG("RUG-WAV-MDR-200", "rug_waves", "Soft wave rug, ivory and greige", "سجادة موجات ناعمة، أوف وايت وجريج",
    "200 x 300 cm, soft wavy greige bands carved across an ivory field", "200 × 300 سم، موجات جريج ناعمة محفورة بالعرض على أرضية أوف وايت",
    {"fabric": [IVR, SND], "accent": [GRG, STN_, SGE]}, BED + LIV, 3300)
RUG("RUG-RRG-MDR-200", "rug_round_rings", "Round ring rug, oat and charcoal", "سجادة مدورة بحلقات، شوفاني وفحمي",
    "200 cm round, off-centre concentric charcoal rings carved into an oat field", "مدورة 200 سم، حلقات فحمي متداخلة مش في النص محفورة في أرضية شوفاني",
    {"fabric": [OAT, IVR, GRG], "accent": [CHR, TER]}, LIV + DIN + BED, 2900)
RUG("RUG-ORG-MDR-200", "rug_organic", "Organic pebble rug, ivory and stone", "سجادة شكل حصاية، أوف وايت وحجري",
    "200 x 280 cm, an irregular pebble-shaped rug with a smaller inner pebble carved in stone grey", "200 × 280 سم، سجادة شكلها حصاية غير منتظمة وجواها حصاية أصغر محفورة رمادي حجري",
    {"fabric": [IVR, SND, OAT], "accent": [STN_, GRG, CML]}, LIV + BED, 3500)
RUG("RUG-DGN-MDR-200", "rug_diagonal", "Diagonal split rug, charcoal and greige", "سجادة مقسومة بالوتر، فحمي وجريج",
    "200 x 300 cm, split on the diagonal into charcoal and greige with a thin ivory line along the split", "200 × 300 سم، مقسومة بالوتر فحمي وجريج بخط أوف وايت رفيع على القسمة",
    {"fabric": [GRG, IVR], "accent": [CHR, NVY, TER], "accent2": [IVR, OCH]}, LIV + OFF, 3300)
RUG("RUG-RNE-MDR-080", "rug_runner_ends", "Hallway runner with end bars, charcoal", "سجادة ممر بخطوط عرضية في الأطراف، فحمي",
    "80 x 300 cm runner, a charcoal field with groups of carved ivory bars across both ends", "سجادة ممر 80 × 300 سم، أرضية فحمي ومجموعات خطوط أوف وايت محفورة بالعرض في الطرفين",
    {"fabric": [CHR, GRG, IVR], "accent": [IVR, CHR, TER]}, ENT, 1500)
RUG("RUG-TRZ-MDR-200", "rug_terrazzo", "Terrazzo-chip rug, ivory with grey and terracotta", "سجادة شكل التيرازو، أوف وايت برمادي وطوبي",
    "200 x 300 cm, scattered irregular chips in grey and terracotta on ivory", "200 × 300 سم، قطع صغيرة غير منتظمة متناثرة رمادي وطوبي على أوف وايت",
    {"fabric": [IVR, SND], "accent": [STN_, CHR], "accent2": [TER, OCH, SGE]}, LIV + DIN + OFF, 3800)
RUG("RUG-BRD-MDR-160", "rug_border_inset", "Inset-border rug, greige and ivory, 160 x 230", "سجادة بحرف داخلي، جريج وأوف وايت، 160 × 230",
    "160 x 230 cm, a greige field framed by a narrow ivory band set in from the edge", "160 × 230 سم، أرضية جريج ومحاطة بشريط أوف وايت رفيع داخل عن الحرف",
    {"fabric": [GRG, CHR], "accent": [IVR, SND]}, BED + OFF, 2100, {"W": 1.6, "L": 2.3, "gap": 0.08, "b": 0.09})
RUG("RUG-PIN-MDR-160", "rug_pinstripe", "Pinstripe rug, navy, 160 x 230", "سجادة خطوط رفيعة، كحلي، 160 × 230",
    "160 x 230 cm, fine sand stripes running the length of a navy field", "160 × 230 سم، خطوط رملي رفيعة على طول أرضية كحلي",
    {"fabric": [NVY, CHR], "accent": [SND, IVR]}, BED + OFF, 2200, {"W": 1.6, "L": 2.3, "n": 7})
RUG("RUG-RRG-MDR-240", "rug_round_rings", "Large round ring rug, greige, 240 cm", "سجادة مدورة كبيرة بحلقات، جريج، 240 سم",
    "240 cm round, off-centre concentric ivory rings carved into a greige field", "مدورة 240 سم، حلقات أوف وايت متداخلة مش في النص محفورة في أرضية جريج",
    {"fabric": [GRG, OAT], "accent": [IVR, CHR]}, DIN + LIV, 4100, {"Dm": 2.4})
RUG("RUG-ORG-MDR-160", "rug_organic", "Organic pebble rug, sage, 160 x 230", "سجادة شكل حصاية، مريمي، 160 × 230",
    "160 x 230 cm, an irregular pebble-shaped sage rug with a smaller inner pebble carved in ivory", "160 × 230 سم، سجادة حصاية غير منتظمة لون مريمي وجواها حصاية أصغر محفورة أوف وايت",
    {"fabric": [SGE, OAT], "accent": [IVR, OLV]}, BED, 2300, {"W": 1.6, "L": 2.3, "seed": 11})
RUG("RUG-RNE-MDR-070", "rug_runner_ends", "Narrow hallway runner, greige, 70 x 240", "سجادة ممر ضيقة، جريج، 70 × 240",
    "70 x 240 cm runner, a greige field with carved charcoal bars across both ends", "سجادة ممر 70 × 240 سم، أرضية جريج وخطوط فحمي محفورة بالعرض في الطرفين",
    {"fabric": [GRG, IVR], "accent": [CHR, TER]}, ENT, 1100, {"W": 0.7, "L": 2.4, "n": 2})
RUG("RUG-WAV-MDR-160", "rug_waves", "Soft wave rug, sand, 160 x 230", "سجادة موجات ناعمة، رملي، 160 × 230",
    "160 x 230 cm, soft wavy ivory bands carved across a sand field", "160 × 230 سم، موجات أوف وايت ناعمة محفورة بالعرض على أرضية رملي",
    {"fabric": [SND, OAT], "accent": [IVR, GRG]}, BED, 2200, {"W": 1.6, "L": 2.3, "n": 3})
N("CUS-LMB-MDR-080", "throw_cushion", "cushion_lumbar_stripe", "Long lumbar cushion, charcoal with ivory band", "خدادية لومبار طويلة، فحمي بشريط أوف وايت",
  "Long lumbar cushion 80 x 30 cm in charcoal wool-look fabric with a woven ivory band down its centre", "خدادية لومبار طويلة 80 × 30 سم قماش شكل الصوف فحمي بشريط أوف وايت منسوج في النص",
  {"fabric": [CHR, GRG], "accent": [IVR, TER]}, BED + LIV, 280, {"W": 0.80, "H": 0.30, "T": 0.12})
# ---------------------------------------------------------------- cushions / throws / floor cushions
N("CUS-FLG-MDR-050", "throw_cushion", "cushion_flange", "Flanged linen cushions, pair, greige", "خداديتين كتان بحرف مسطح، جريج",
  "Pair of 50 x 50 cm flanged cushions in washed linen-look fabric, 3 cm flat flange, feather-fibre inner",
  "زوج خداديات 50 × 50 سم قماش شكل الكتان المغسول بحرف مسطح 3 سم، حشو ريش وفايبر",
  {"fabric": [GRG, IVR, CHR, SND, OLV]}, LIV + BED, 340)
N("CUS-CBK-MDR-050", "throw_cushion", "cushion_colour_block", "Colour-block cushions, pair, ivory and charcoal", "خداديتين لونين، أوف وايت وفحمي",
  "Pair of 50 x 50 cm piped cushions split by a diagonal seam into two tones", "زوج خداديات 50 × 50 سم بكرنيش مقسومة بخياطة وتر للونين",
  {"fabric": [IVR, GRG, SND], "accent": [CHR, TER, OCH, NVY]}, LIV + BED, 360)
N("CUS-BOL-MDR-050", "throw_cushion", "cushion_bolster_pair", "Bolster cushions, pair, slate velvet", "خداديتين أسطوانة، قطيفة سليت",
  "Pair of 50 cm round bolster cushions in slate velvet with piped flat ends", "زوج خداديات أسطوانة 50 سم قطيفة سليت بأطراف مسطحة بكرنيش",
  {"fabric": [VSL, VBKF, VCGN, VIVR], "accent": [VSL, VBKF, VCGN, VIVR]}, LIV + BED, 380)
N("CUS-LMB-MDR-060", "throw_cushion", "cushion_lumbar_stripe", "Lumbar cushion with centre band, oat and black", "خدادية لومبار بشريط في النص، شوفاني وأسود",
  "Lumbar cushion 60 x 35 cm in oat linen-look fabric with a woven black band down its centre", "خدادية لومبار 60 × 35 سم قماش شكل الكتان شوفاني بشريط أسود منسوج في النص",
  {"fabric": [OAT, IVR, GRG], "accent": [BLKF, CHR, TER]}, LIV + BED, 240)
N("CUS-FLG-MDR-060", "throw_cushion", "cushion_flange", "Large flanged cushions, pair, charcoal", "خداديتين كبار بحرف مسطح، فحمي",
  "Pair of 60 x 60 cm flanged cushions in charcoal wool-look fabric, 3 cm flange", "زوج خداديات 60 × 60 سم قماش شكل الصوف فحمي بحرف مسطح 3 سم",
  {"fabric": [CHR, GRG, IVR]}, LIV + BED, 420, {"S": 0.60, "T": 0.15})
N("CUS-CBK-MDR-045", "throw_cushion", "cushion_colour_block", "Colour-block cushions, pair, sand and rust", "خداديتين لونين، رملي وصدئي",
  "Pair of 45 x 45 cm piped cushions split diagonally into sand and rust", "زوج خداديات 45 × 45 سم بكرنيش مقسومة بالوتر رملي وصدئي",
  {"fabric": [SND, IVR], "accent": [RST, TER, OLV]}, LIV + BED, 320, {"S": 0.45, "T": 0.13})
N("CUS-BOL-MDR-070", "throw_cushion", "cushion_bolster_pair", "Long bed bolsters, pair, ivory boucle", "خداديتين أسطوانة طويلة للسرير، بوكليه أوف وايت",
  "Pair of 70 cm round bolsters in ivory boucle with piped ends, for a bed or daybed", "زوج خداديات أسطوانة 70 سم بوكليه أوف وايت بأطراف بكرنيش، للسرير أو الديبد",
  {"fabric": [BCLI, BCLO, BCLG], "accent": [BCLI, BCLO, BCLG]}, BED, 460, {"L": 0.70, "Dm": 0.20})
N("THR-STP-MDR-050", "throw", "throw_stripe_folded", "Folded throw with end stripe, greige and black", "بطانية مطوية بشريط في الطرف، جريج وأسود",
  "Cotton-wool throw 130 x 170 cm with a contrast stripe woven near each end, shown folded in eight", "بطانية قطن وصوف 130 × 170 سم بشريط لون مختلف منسوج قرب كل طرف، معروضة مطوية 8 طيات",
  {"fabric": [GRG, IVR, CHR, OAT], "accent": [BLKF, TER, IVR]}, LIV + BED, 420)
N("THR-STP-MDR-060", "throw", "throw_stripe_folded", "Large folded throw with stripe, charcoal and ivory", "بطانية كبيرة مطوية بشريط، فحمي وأوف وايت",
  "Wool-blend throw 150 x 200 cm with an ivory stripe near each end, shown folded", "بطانية صوف مخلوط 150 × 200 سم بشريط أوف وايت قرب كل طرف، معروضة مطوية",
  {"fabric": [CHR, NVY, GRG], "accent": [IVR, SND]}, LIV + BED, 560, {"W": 0.60, "D": 0.40, "t": 0.024})
N("BRN-QLT-MDR-200", "bed_runner", "throw_bed_runner", "Quilted bed runner, charcoal", "رانر سرير مضرّب، فحمي",
  "Quilted bed runner 55 cm deep for a 180 cm bed, channel-stitched, ends hanging 25 cm over the sides (shown without the bed)",
  "رانر سرير مضرّب عمق 55 سم لسرير 180 سم، خياطة قنوات، الأطراف نازلة 25 سم من الجناب (معروض من غير السرير)",
  {"fabric": [CHR, GRG, IVR, VSL], "accent": [CHR, GRG, IVR, VSL]}, BED, 650)
N("BRN-QLT-MDR-220", "bed_runner", "throw_bed_runner", "Quilted bed runner, king, greige", "رانر سرير مضرّب، كينج، جريج",
  "Quilted bed runner 55 cm deep for a 200 cm king bed, channel-stitched, ends hanging 25 cm (shown without the bed)",
  "رانر سرير مضرّب عمق 55 سم لسرير كينج 200 سم، خياطة قنوات، الأطراف نازلة 25 سم (معروض من غير السرير)",
  {"fabric": [GRG, CHR, IVR], "accent": [GRG, CHR, IVR]}, BED, 720, {"W": 2.20})
N("CUS-FTF-MDR-070", "floor_cushion", "floor_cushion_square", "Tufted floor cushion, charcoal felt", "خدادية أرضية مكبسة، لباد فحمي",
  "Square floor cushion 70 x 70 cm, box sides, eight button tufts and a side carry handle, in charcoal wool felt",
  "خدادية أرضية مربعة 70 × 70 سم بجناب صندوق و8 زراير وإيد شيل جانبية، لباد صوف فحمي",
  {"fabric": [FELC, FELG, GRG], "accent": [FELC, FELG, CHR]}, LIV + BED, 520)
N("CUS-FTF-MDR-060", "floor_cushion", "floor_cushion_square", "Tufted floor cushion, grey felt, 60 cm", "خدادية أرضية مكبسة، لباد رمادي، 60 سم",
  "Square floor cushion 60 x 60 cm with button tufts and a carry handle, grey wool felt", "خدادية أرضية مربعة 60 × 60 سم بزراير وإيد شيل، لباد صوف رمادي",
  {"fabric": [FELG, FELC, OAT], "accent": [FELG, FELC]}, LIV + BED, 440, {"S": 0.60, "T": 0.12})
# ---------------------------------------------------------------- window / table
N("BLD-ROL-MDR-120", "blind", "blind_roller", "Roller blind in a metal cassette, light-filtering", "ستارة رول في كاسيت معدن، بتفلتر الضوء",
  "Roller blind 120 cm wide, 160 cm drop, light-filtering linen-look fabric in a slim brushed-metal cassette with bottom bar and bead chain; made to measure",
  "ستارة رول عرض 120 سم ونزول 160 سم، قماش شكل الكتان بيفلتر الضوء في كاسيت معدن مطفي رفيع بعارضة تحت وسلسلة؛ بتتعمل على المقاس",
  {"fabric": [IVR, GRG, STN_, CHR], "metal": [ALU, MBK, PWH]}, LIV + BED + OFF, 520)
N("BLD-ROL-MDR-160", "blind", "blind_roller", "Blackout roller blind, charcoal, 160 cm", "ستارة رول بلاك أوت، فحمي، 160 سم",
  "Blackout roller blind 160 cm wide, 180 cm drop, charcoal coated fabric in a matt black metal cassette; made to measure",
  "ستارة رول بلاك أوت عرض 160 سم ونزول 180 سم، قماش مطلي فحمي في كاسيت معدن أسود مطفي؛ بتتعمل على المقاس",
  {"fabric": [CHR, GRG, IVR], "metal": [MBK, ALU]}, BED + OFF, 780, {"W": 1.60, "H": 1.80})
N("BLD-RMN-MDR-120", "blind", "blind_roman", "Flat roman blind, greige linen", "ستارة روماني مسطحة، كتان جريج",
  "Flat roman blind 120 cm wide, 160 cm drop, greige linen-look fabric with lining, on a slim headrail; made to measure",
  "ستارة روماني مسطحة عرض 120 سم ونزول 160 سم، قماش شكل الكتان جريج ببطانة، على مجرى رفيع؛ بتتعمل على المقاس",
  {"fabric": [GRG, IVR, OAT, CHR], "metal": [PWH, ALU]}, LIV + BED + DIN, 780)
N("TRN-FLT-MDR-180", "table_runner", "table_runner_flat", "Flat woven table runner, charcoal", "رانر ترابيزة منسوج مسطح، فحمي",
  "Table runner 40 x 180 cm, flat-woven cotton-linen with a stitched hem band", "رانر ترابيزة 40 × 180 سم، قطن وكتان منسوج مسطح بشريط حرف مخيط",
  {"fabric": [CHR, GRG, IVR, OLV], "accent": [CHR, GRG, IVR]}, DIN, 190)
N("PLM-SET-MDR-045", "placemat", "placemat_set", "Placemats, set of four, greige", "مفارش سفرة، طقم 4، جريج",
  "Set of four 45 x 33 cm woven cotton-linen placemats with rounded corners", "طقم 4 مفارش سفرة 45 × 33 سم قطن وكتان منسوج بأركان مدورة",
  {"fabric": [GRG, CHR, IVR, OAT]}, DIN, 160)
# ---------------------------------------------------------------- curtains (existing builder, modern fabrics)
N("CUR-SHR-MDR-140", "curtain", "curtain", "Sheer voile curtain panel, ivory (wave fold)", "ستارة شيفون فوال، أوف وايت (طية موجة)",
  "Ripple-fold sheer voile curtain panel 140 cm finished width, 270 cm drop, light-filtering, on wave-fold header tape", "ستارة فوال شفافة طية موجة عرض نهائي 140 سم ونزول 270 سم، بتفلتر الضوء، على شريط طية موجة",
  {"fabric": [IVS, GAU]}, LIV + BED + DIN, 480, {"W": 1.4, "H": 2.7, "seed": 17}, mod="arabic")
N("CUR-BKG-MDR-140", "curtain", "curtain", "Blackout curtain panel, graphite (wave fold)", "ستارة بلاك أوت، جرافيت (طية موجة)",
  "Ripple-fold blackout curtain panel 140 cm finished width, 270 cm drop, triple-weave charcoal fabric", "ستارة بلاك أوت طية موجة عرض نهائي 140 سم ونزول 270 سم، قماش فحمي نسيج تلاتي",
  {"fabric": [CHR, VSL, GRG]}, BED + LIV, 820, {"W": 1.4, "H": 2.7, "seed": 23}, mod="arabic")
N("CUR-LNG-MDR-140", "curtain", "curtain", "Linen-look curtain panel, greige (wave fold)", "ستارة شكل الكتان، جريج (طية موجة)",
  "Ripple-fold linen-look curtain panel 140 cm finished width, 270 cm drop, semi-opaque, lined", "ستارة شكل الكتان طية موجة عرض نهائي 140 سم ونزول 270 سم، نص معتمة، ببطانة",
  {"fabric": [GRG, OAT, STN_]}, LIV + DIN + OFF, 690, {"W": 1.4, "H": 2.7, "seed": 29}, mod="arabic")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "34-modern-textiles", "items": items}, open(os.path.join(HERE, "batch_34_modern_textiles.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
