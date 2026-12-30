"""make_batch_55.py -> batch_55_futuristic_g.json: 40 futuristic pieces (living, majlis, dining,
bedroom, entrance, bathroom, lighting, decor): organic plans, fins, perforated gloss and arches. 25 new
builders in tools/procedural/fut_b55.py and 15 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b55"):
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
SEC.update({"umbrella_stand": "decor", "dressing_table": "furniture", "hall_unit": "furniture", "wall_panel": "architectural",
            "majlis_seating": "furniture", "wc_floor": "sanitary"})
MAJ = ["majlis"]
KR = lambda a, b: {"fabric": [a, FOG, WHT], "accent": [b, CHF, FOG], "accent2": [CHF, b, WHT]}
# ---------------------------------------------------------------- living
N("SOF-BLB-FUT-280", "sofa", "sofa_blob_modular", "Organic island sofa with pebble back", "كنبة جزيرة عضوية بضهر حصاية",
  "Modular sofa: a soft organic-plan white leather seat island with a separate pebble back cushion and pebble arm bolster, on a recessed plinth with LED glow",
  "كنبة موديولار: جزيرة قعدة جلد أبيض بشكل عضوي ناعم بمخدة ضهر حصاية منفصلة ومسند حصاية، على قاعدة داخلة منورة LED",
  {"fabric": UP(), "base": [BLK, CHRM], "light": [GOP]}, LIV, 14800, clr=C(1.0), seats=4, seat_h=0.40)
N("SOF-BLB-FUT-220", "sofa", "sofa_blob_modular", "Compact organic island sofa, grey", "كنبة جزيرة عضوية صغيرة، رمادي",
  "Sofa 220 cm: the organic island sofa in grey boucle", "كنبة 220 سم: نفس الكنبة العضوية بوكليه رمادي",
  {"fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP]}, LIV + BED, 11900, {"W": 2.20, "D": 0.98, "seed": 4}, clr=C(1.0), seats=3, seat_h=0.40)
N("ARM-FIN-FUT-074", "armchair", "chair_fin_lounge", "Parallel fin lounge chair", "فوتيه زعانف متوازية",
  "Lounge chair: seat and back formed by nine parallel gloss fins of one curved side profile spaced by fine gaps, with a white leather seat pad",
  "فوتيه: قعدة وضهر معمولين من 9 زعانف لامعة متوازية بنفس البروفيل المنحني بينهم فواصل رفيعة، بمخدة قعدة جلد أبيض",
  {"shell": SH(), "fabric": UP()}, LIV + BED + OFF, 5900, clr=C(0.6), seats=1, seat_h=0.38)
N("ARM-FIN-FUT-086", "armchair", "chair_fin_lounge", "Wide fin lounge chair, black", "فوتيه زعانف عريض، أسود",
  "Lounge chair 86 cm: the fin chair with eleven black gloss fins and a grey boucle pad", "فوتيه 86 سم: نفس الفوتيه بـ11 زعنفة أسود لامع ومخدة بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG)}, LIV + OFF, 6400, {"W": 0.86, "n": 11}, clr=C(0.6), seats=1, seat_h=0.38)
N("CTB-BLG-FUT-120", "coffee_table", "coffee_blob_glass", "Organic glass coffee table on LED pedestal", "ترابيزة قهوة زجاج عضوية على قاعدة LED",
  "Coffee table: an organic-plan clear glass top floating on a smaller organic gloss pedestal with an LED glow ring at its top edge",
  "ترابيزة قهوة: سطح زجاج شفاف بشكل عضوي طاير فوق قاعدة لامعة عضوية أصغر بحلقة LED منورة عند حرفها اللي فوق",
  {"glass": [CLR], "shell": SH(), "light": [GOP]}, LIV + MAJ, 4400, clr=C(0.5))
N("CTB-BLG-FUT-090", "coffee_table", "coffee_blob_glass", "Small organic glass coffee table, black", "ترابيزة قهوة زجاج عضوية صغيرة، أسود",
  "Coffee table 90 cm: the organic glass table on a black gloss pedestal", "ترابيزة قهوة 90 سم: نفس الترابيزة على قاعدة سودا لامعة",
  {"glass": [CLR], "shell": SH(GBK), "light": [GOP]}, LIV + BED, 3600, {"W": 0.90, "D": 0.62, "seed": 6}, clr=C(0.5))
N("STB-PFD-FUT-044", "side_table", "side_perforated_drum", "Perforated glow drum side table", "ترابيزة جنب درام مخرم منور",
  "Side table: a gloss drum perforated with a field of small round holes that let an inner LED glow through, with a solid gloss top",
  "ترابيزة جنب: درام لامع مخرم بفتحات صغيرة مدورة بيطلع منها نور LED من جوه، بسطح لامع مصمت",
  {"shell": SH(), "light": [GOP]}, LIV + BED + MAJ, 1700, clr=C(0.2))
N("STB-PFD-FUT-036", "side_table", "side_perforated_drum", "Small perforated glow drum, black", "ترابيزة درام مخرم صغيرة، أسود",
  "Side table 36 cm: the perforated drum in black gloss", "ترابيزة جنب 36 سم: نفس الدرام المخرم أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, BED + LIV, 1450, {"Dm": 0.36, "H": 0.50}, clr=C(0.2))
N("CNS-ARG-FUT-130", "console", "console_arch_glass", "Twin arch glass console", "كونسول قوسين وزجاج",
  "Console: two gloss arches of rounded section bridged by a clear glass top", "كونسول: قوسين لامعين بمقطع مدور متوصلين بسطح زجاج شفاف",
  {"shell": SH(), "glass": [CLR]}, ENT + LIV, 3400, clr=C(0.3))
N("BKC-ARN-FUT-100", "bookcase", "bookcase_arch_niches", "Arched niche gloss bookcase", "مكتبة نيشات مقوسة لامعة",
  "Bookcase: a soft-cornered gloss cabinet with four rows of arched niches cut into its face, each lit by a soft LED line at the top of the arch",
  "مكتبة: دولاب لامع بأركان ناعمة بـ4 صفوف نيشات مقوسة محفورة في وشه، كل نيش منور بخط LED ناعم فوق القوس",
  {"shell": SH(), "light": [GOP]}, LIV + OFF + MAJ, 5400, clr=C(0.6))
N("BKC-ARN-FUT-150", "bookcase", "bookcase_arch_niches", "Wide arched niche bookcase, black", "مكتبة نيشات مقوسة عريضة، أسود",
  "Bookcase 150 cm: the arched niche bookcase, three niches wide, in black gloss", "مكتبة 150 سم: نفس المكتبة بـ3 نيشات في الصف أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, LIV + OFF, 7200, {"W": 1.50}, clr=C(0.6))
N("WPN-TVA-FUT-260", "wall_panel", "tv_wall_arch_panel", "Arched TV wall panel with LED and shelf", "بانوه تلفزيون بقوس وإضاءة LED ورف",
  "TV wall panel 260 x 240 cm: a full gloss wall panel with a tall arched recess for the screen, LED glowing round the arch, and a floating gloss shelf below",
  "بانوه حيطة للتلفزيون 260 × 240 سم: بانوه لامع كامل بتجويف قوس عالي للشاشة، إضاءة LED حوالين القوس، ورف لامع طاير تحت",
  {"shell": SH(), "light": [GOP]}, LIV + MAJ + BED, 11800, clr=C(0.9))
# ---------------------------------------------------------------- majlis
N("MJL-WAV-FUT-240", "majlis_seating", "majlis_floor_wave", "Futuristic majlis floor seating with wave back", "جلسة مجلس أرضية فيوتشرستك بضهر موجة",
  "Majlis floor seating run: a low white leather floor mattress with a continuous gloss wave backrest rising and falling along its length, LED-lit at its base, seat 26 cm",
  "جلسة مجلس أرضية: مرتبة أرضية واطية جلد أبيض بضهر موجة لامع متصل بيطلع وينزل على طوله، منور LED من تحت، القعدة 26 سم",
  {"fabric": UP(), "shell": SH(), "light": [GOP]}, MAJ, 9600, {"seat_h": 0.26}, clr=C(0.9), seats=3, seat_h=0.26)
N("MJL-WAV-FUT-360", "majlis_seating", "majlis_floor_wave", "Long majlis wave seating, black and grey", "جلسة مجلس موجة طويلة، أسود ورمادي",
  "Majlis floor seating 360 cm: the wave back run in black gloss with grey boucle", "جلسة مجلس أرضية 360 سم: نفس الجلسة بضهر أسود لامع وبوكليه رمادي",
  {"fabric": UP(BCLG), "shell": SH(GBK), "light": [GOP]}, MAJ, 13800, {"W": 3.60, "seat_h": 0.26}, clr=C(0.9), seats=5, seat_h=0.26)
N("CTB-TRR-FUT-070", "coffee_table", "majlis_tray_table_ring", "Majlis tray table on ring stand", "ترابيزة صينية مجلس على حامل حلقة",
  "Majlis tray table: a removable polished tray with a raised rim resting in a gloss ring stand on three soft feet", "ترابيزة صينية مجلس: صينية مصقولة بتتشال بحافة مرفوعة قاعدة في حامل حلقة لامع على 3 رجول ناعمة",
  {"metal": [CHRM, SST, BLK], "shell": SH()}, MAJ + LIV, 1600, clr=C(0.3))
N("CTB-TRR-FUT-055", "coffee_table", "majlis_tray_table_ring", "Small majlis tray table, black stand", "ترابيزة صينية مجلس صغيرة، حامل أسود",
  "Majlis tray table 55 cm: the tray table on a black gloss stand", "ترابيزة صينية 55 سم: نفس الترابيزة على حامل أسود لامع",
  {"metal": [CHRM, SST], "shell": SH(GBK)}, MAJ, 1250, {"Dm": 0.55, "H": 0.32}, clr=C(0.3))
# ---------------------------------------------------------------- dining
N("DTB-BLB-FUT-200", "dining_table", "dining_blob_top", "Organic top twin pedestal dining table", "ترابيزة سفرة سطح عضوي على رجلين",
  "Dining table: an organic-plan gloss-white top with a soft rolled edge on two sculpted gloss pedestals that flare to the floor",
  "ترابيزة سفرة: سطح أبيض لامع بشكل عضوي بحرف ملفوف ناعم على رجلين منحوتين لامعين بيوسعوا عند الأرض",
  {"top": SH(), "base": SH()}, DIN, 10400, clr=C(0.9), seats=6)
N("DTB-BLB-FUT-240", "dining_table", "dining_blob_top", "Long organic dining table, black", "ترابيزة سفرة عضوية طويلة، أسود",
  "Dining table 240 cm: the organic top table in black gloss", "ترابيزة سفرة 240 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "base": SH(GBK)}, DIN, 12600, {"W": 2.40, "D": 1.10, "seed": 8}, clr=C(0.9), seats=8)
N("DCH-PRF-FUT-048", "dining_chair", "dining_chair_perforated", "Perforated back gloss dining chair", "كرسي سفرة ضهر مخرم لامع",
  "Dining chair: a gloss shell seat and back, the back perforated with a graded field of round holes, a white leather pad, on four slim polished legs",
  "كرسي سفرة: قعدة وضهر لامعين، الضهر مخرم بفتحات مدورة متدرجة، بمخدة جلد أبيض، على 4 رجول رفيعة مصقولة",
  {"shell": SH(), "metal": [CHRM, BLK], "fabric": UP()}, DIN + OFF, 1400, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-PRF-FUT-049", "dining_chair", "dining_chair_perforated", "Perforated back dining chair, black", "كرسي سفرة ضهر مخرم، أسود",
  "Dining chair: the perforated back chair in black gloss with grey boucle", "كرسي سفرة: نفس الكرسي أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "metal": [BLK, CHRM], "fabric": UP(BCLG)}, DIN, 1400, clr=C(0.3), seats=1, seat_h=0.46)
# ---------------------------------------------------------------- bedroom
N("BED-BLB-FUT-180", "bed", "bed_blob_platform", "Organic ledge platform bed, king", "سرير منصة عضوية بحافة، كينج",
  "Bed: a wide organic-plan gloss platform that extends round the mattress as a floating ledge, with a pebble-shaped white leather headboard and LED glow underneath",
  "سرير: منصة لامعة عريضة بشكل عضوي بتلف حوالين المرتبة زي حافة طايرة، بضهر جلد أبيض على شكل حصاية وإضاءة LED تحت",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 16900, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-BLB-FUT-160", "bed", "bed_blob_platform", "Organic ledge bed, queen, black", "سرير منصة عضوية كوين، أسود",
  "Bed 160: the organic ledge bed in black gloss with a grey boucle headboard", "سرير 160: نفس السرير أسود لامع بضهر بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 15300, {"mw": 1.60, "seed": 12}, clr=C(0.6, 0.0, 0.6, 0.6))
N("DTM-ARC-FUT-110", "dressing_table", "dressing_table_arch", "Arched LED mirror dressing table", "تسريحة بمراية قوس LED",
  "Dressing table: a floating gloss desk with one drawer depth, an arched mirror above framed by an LED halo, on slim polished legs",
  "تسريحة: مكتب لامع طاير بعمق درج، فوقه مراية قوس حواليها هالة LED، على رجول رفيعة مصقولة",
  {"shell": SH(), "glass": [MIR], "light": [GOP], "metal": [CHRM, BLK]}, BED, 4800, clr=C(0.4))
N("NST-PFC-FUT-045", "nightstand", "nightstand_perforated_cube", "Perforated glow bedside cube", "كومودينو مكعب مخرم منور",
  "Bedside table: a soft-cornered gloss cube with a perforated front door glowing from an inner LED, on a recessed plinth",
  "كومودينو: مكعب لامع بأركان ناعمة بضلفة قدام مخرمة منورة من LED جوه، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "light": [GOP], "base": [BLK, CHRM]}, BED + KIDS, 1800, clr=C(0.2))
N("NST-PFC-FUT-050", "nightstand", "nightstand_perforated_cube", "Perforated glow bedside cube, black", "كومودينو مخرم منور، أسود",
  "Bedside table 50 cm: the perforated glow cube in black gloss", "كومودينو 50 سم: نفس المكعب المخرم أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "light": [GOP], "base": [BLK, CHRM]}, BED, 1950, {"W": 0.50, "D": 0.42, "H": 0.50}, clr=C(0.2))
# ---------------------------------------------------------------- entrance
N("HAL-FNM-FUT-120", "hall_unit", "entrance_console_fin_mirror", "Entrance unit: floating console, pill mirror and fin hooks", "وحدة مدخل: كونسول طاير ومراية كبسولة وشماعات زعانف",
  "Entrance unit: a floating gloss console drawer on the wall with a tall pill mirror rising behind it and three gloss fins as key and coat hooks; fix the console at about 80 cm",
  "وحدة مدخل: درج كونسول لامع طاير على الحيطة بمراية كبسولة عالية طالعة وراه و3 زعانف لامعة كشماعات للمفاتيح والهدوم؛ الكونسول يتركب على حوالي 80 سم",
  {"shell": SH(), "glass": [MIR]}, ENT, 4200, clr=C(0.3))
N("UMB-PRF-FUT-026", "umbrella_stand", "umbrella_stand_perforated", "Perforated gloss umbrella stand", "حامل شماسي لامع مخرم",
  "Umbrella stand: a gloss cylinder perforated near its top with a band of round holes, with a removable polished drip tray",
  "حامل شماسي: أسطوانة لامعة مخرمة قرب فوق بصف فتحات مدورة، بصينية تنقيط مصقولة بتتشال",
  {"shell": SH(), "metal": [CHRM, BLK]}, ENT, 690, clr=C(0.1))
# ---------------------------------------------------------------- lighting
N("PND-FNR-FUT-070", "pendant", "pendant_fin_ring", "Radial fin ring LED pendant", "نجفة حلقة زعانف LED",
  "Pendant: a ring of 24 thin radial gloss fins around an opal LED ring, hung on three cables", "نجفة: حلقة من 24 زعنفة لامعة رفيعة طالعة من حلقة LED أوبال، متعلقة بـ3 كابلات",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, DIN + LIV + MAJ, 3900, clr=C(0.0))
N("PND-FNR-FUT-100", "pendant", "pendant_fin_ring", "Large radial fin ring pendant, black", "نجفة حلقة زعانف كبيرة، أسود",
  "Pendant 100 cm: the fin ring with 32 black gloss fins", "نجفة 100 سم: نفس النجفة بـ32 زعنفة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, DIN + MAJ + ENT, 5400, {"Dm": 1.00, "n": 32}, clr=C(0.0))
N("FLP-ARL-FUT-170", "floor_lamp", "floor_lamp_arch_led", "Gloss arch LED floor lamp", "لمبة أرضية قوس لامع LED",
  "Floor lamp: a tall gloss arch of rounded section with an opal LED strip along its inner face, standing on two small polished feet", "لمبة أرضية: قوس لامع عالي بمقطع مدور بشريط LED أوبال على وشه الداخلي، واقف على رجلين صغيرين مصقولين",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED + ENT, 2900, clr=C(0.1))
N("TLP-PFD-FUT-038", "table_lamp", "table_lamp_perforated_dome", "Perforated dome table lamp", "أباجورة قبة مخرمة",
  "Table lamp: a gloss dome perforated with graded round holes over an opal LED core, on a polished disc base", "أباجورة: قبة لامعة مخرمة بفتحات مدورة متدرجة فوق قلب LED أوبال، على قاعدة قرص مصقولة",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, BED + LIV + MAJ, 980, clr=C(0.1))
N("TLP-PFD-FUT-030", "table_lamp", "table_lamp_perforated_dome", "Small perforated dome lamp, black", "أباجورة قبة مخرمة صغيرة، أسود",
  "Table lamp 30 cm: the perforated dome in black gloss", "أباجورة 30 سم: نفس القبة المخرمة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, BED + KIDS, 820, {"H": 0.30}, clr=C(0.1))
# ---------------------------------------------------------------- bathroom
N("WCF-BLB-FUT-058", "wc_floor", "wc_floor_blob", "Seamless organic back-to-wall WC", "تواليت أرضي ملزوق في الحيطة عضوي",
  "Back-to-wall WC: a seamless gloss ceramic pan with soft organic sides that sweep into its base, with a slim soft-close seat; concealed cistern by others",
  "تواليت أرضي ملزوق في الحيطة: قاعدة سيراميك لامع من غير لحام بجوانب عضوية ناعمة بتنزل لحد الأرض، بمقعدة رفيعة بتقفل بهدوء؛ السيفون المخفي مش ضمن القطعة",
  {"ceramic": [CER, GBK], "seat": [CER, GWH, GBK]}, BTH, 3400, clr=C(0.1))
N("TUB-BLB-FUT-170", "bath", "bath_blob_freestanding", "Organic freestanding bathtub", "بانيو مستقل عضوي",
  "Freestanding bathtub: an organic-plan seamless gloss shell with a thin rim and a soft asymmetric profile, on a recessed plinth",
  "بانيو مستقل: قشرة لامعة من غير لحام بشكل عضوي بحافة رفيعة وبروفيل ناعم مش متماثل، على قاعدة داخلة",
  {"ceramic": [CER, GBK, SLDW], "base": [BLK, CHRM]}, BTH, 13400, clr=C(0.8))
N("TUB-BLB-FUT-180", "bath", "bath_blob_freestanding", "Large organic bathtub, black", "بانيو عضوي كبير، أسود",
  "Freestanding bathtub 180 cm: the organic tub in black gloss", "بانيو مستقل 180 سم: نفس البانيو أسود لامع",
  {"ceramic": [GBK, CER], "base": [BLK, CHRM]}, BTH, 14900, {"W": 1.80, "D": 0.88, "seed": 14}, clr=C(0.8))
# ---------------------------------------------------------------- decor
N("VAS-BLP-FUT-036", "vase", "vase_blob_pair", "Organic gloss vase pair", "جوز فازات عضوية لامعة",
  "Vases: a pair of soft organic gloss ceramic vessels of different heights, each with a small round mouth", "فازات: جوز أواني سيراميك لامع عضوية ناعمة بارتفاعين، كل واحدة ببق صغير مدور",
  {"ceramic": [CER, GBK]}, LIV + ENT + DIN + MAJ, 780, clr=C(0.1))
N("MIR-BLB-FUT-095", "mirror", "mirror_blob_led", "Organic LED back-lit mirror", "مراية عضوية بإضاءة خلفية LED",
  "Wall mirror: an organic-outline mirror with an LED glow behind its edge", "مراية حيطة: مراية بحدود عضوية بإضاءة LED من ورا حرفها",
  {"glass": [MIR], "light": [GOP], "shell": [GBK, GWH]}, BTH + ENT + BED, 1900, clr=C(0.1))
N("MIR-BLB-FUT-120", "mirror", "mirror_blob_led", "Tall organic LED mirror", "مراية عضوية LED طويلة",
  "Wall mirror 120 cm: the organic back-lit mirror, taller", "مراية حيطة 120 سم: نفس المراية العضوية أطول",
  {"glass": [MIR], "light": [GOP], "shell": [GBK, GWH]}, ENT + BED + BTH, 2400, {"W": 0.80, "H": 1.20, "seed": 20}, clr=C(0.1))
N("RUG-BLB-FUT-200", "rug", "rug_blob_contour", "Organic contour rug, white", "سجادة كنتور عضوية، أبيض",
  "Organic rug 200 x 140 cm: a soft blob-outline rug with two inset contour rings in second tones", "سجادة عضوية 200 × 140 سم: سجادة بحدود عضوية ناعمة بحلقتين كنتور جوه بألوان تانية",
  KR(WHT, FOG), LIV + BED + KIDS, 2300, clr=C(0.0))
N("RUG-BLB-FUT-280", "rug", "rug_blob_contour", "Large organic contour rug, charcoal", "سجادة كنتور عضوية كبيرة، فحمي",
  "Organic rug 280 x 200 cm: the contour rug on a charcoal field", "سجادة عضوية 280 × 200 سم: نفس السجادة على أرضية فحمي",
  KR(CHF, FOG), LIV + MAJ, 3900, {"W": 2.80, "D": 2.00, "seed": 24}, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "55-futuristic-g", "items": items}, open(os.path.join(HERE, "batch_55_futuristic_g.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
