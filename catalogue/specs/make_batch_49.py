"""Writes batch_49_futuristic_a.json: 40 futuristic pieces (living, dining, bedroom, office, bathroom,
lighting, decor): moulded gloss shells, chrome, opal LED lines and floating bases. 22 new builders in
tools/procedural/fut_b49.py and 18 second sizes or finishes of them. Run: python3 -I catalogue/specs/make_batch_49.py.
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b49"):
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
# ---------------------------------------------------------------- living
N("SOF-SHL-FUT-240", "sofa", "sofa_shell_curve", "Floating shell sofa, gloss white", "كنبة قشرة عائمة، أبيض لامع",
  "Sofa: one continuous moulded gloss-white shell with rounded corners forms the back and arms, on a deeply recessed chrome plinth so it seems to float, loose white leather seat and back cushions",
  "كنبة: قشرة واحدة مشكلة أبيض لامع بأركان مدورة عاملة الضهر والمساند، على قاعدة كروم داخلة لجوه كتير فتبان طايرة، وخداديات قعدة وضهر جلد أبيض",
  {"shell": SH(), "fabric": UP(), "base": [CHRM, SST, BLK]}, LIV, 14500, clr=C(0.8), seats=3, seat_h=0.42)
N("SOF-SHL-FUT-300", "sofa", "sofa_shell_curve", "Large floating shell sofa, grey boucle", "كنبة قشرة عائمة كبيرة، بوكليه رمادي",
  "Sofa 300 cm: the floating shell sofa with three back cushions in grey boucle", "كنبة 300 سم: نفس الكنبة القشرة العائمة بـ3 خداديات ضهر بوكليه رمادي",
  {"shell": SH(), "fabric": UP(BCLG), "base": [CHRM, SST]}, LIV + ["majlis"], 17800, {"W": 3.00}, clr=C(0.8), seats=4, seat_h=0.42)
N("SOF-SHL-FUT-200", "sofa", "sofa_shell_curve", "Compact floating shell sofa, black gloss", "كنبة قشرة عائمة صغيرة، أسود لامع",
  "Sofa 200 cm: the shell sofa in black piano gloss with charcoal boucle cushions", "كنبة 200 سم: نفس الكنبة القشرة بلاكيه أسود بيانو وخداديات بوكليه فحمي",
  {"shell": SH(GBK), "fabric": [BCLC, LBK, BCLG], "base": [CHRM, BLK]}, LIV + OFF, 12900, {"W": 2.00}, clr=C(0.8), seats=2, seat_h=0.42)
N("ARM-RBN-FUT-078", "armchair", "armchair_ribbon_lounge", "Ribbon loop lounge chair, gloss white", "فوتيه شريط ملفوف، أبيض لامع",
  "Lounge chair: a single moulded gloss ribbon loop forms runner, rear support, back and seat in one line, with white leather seat and back pads",
  "فوتيه: شريط واحد مشكل لامع ملفوف عامل القاعدة والسند الخلفي والضهر والقعدة في خط واحد، بمخدات قعدة وضهر جلد أبيض",
  {"shell": SH(), "fabric": UP()}, LIV + BED, 5400, clr=C(0.6), seats=1, seat_h=0.38)
N("ARM-RBN-FUT-084", "armchair", "armchair_ribbon_lounge", "Wide ribbon loop lounge chair, black", "فوتيه شريط ملفوف عريض، أسود",
  "Lounge chair 84 cm: the ribbon loop chair in black gloss with grey boucle pads", "فوتيه 84 سم: نفس الفوتيه الشريط أسود لامع بمخدات بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG)}, LIV + OFF, 5900, {"W": 0.84}, clr=C(0.6), seats=1, seat_h=0.38)
N("CTB-FLD-FUT-100", "coffee_table", "coffee_float_disc", "Floating disc coffee table with LED glow", "ترابيزة قهوة قرص طاير بإضاءة LED",
  "Coffee table: a thick gloss-white disc top with a softly rounded edge on a small chrome cone, a concealed LED ring glowing on the floor beneath",
  "ترابيزة قهوة: سطح قرص سميك أبيض لامع بحرف مدور ناعم على مخروط كروم صغير، وحلقة LED مخفية بتنور على الأرض تحتها",
  {"shell": SH(), "base": [CHRM, SST, BLK], "light": [GOP]}, LIV, 3900, clr=C(0.5))
N("CTB-FLD-FUT-080", "coffee_table", "coffee_float_disc", "Small floating disc coffee table, black", "ترابيزة قهوة قرص طاير صغيرة، أسود",
  "Coffee table 80 cm: the floating disc in black piano gloss", "ترابيزة قهوة 80 سم: نفس القرص الطاير أسود بيانو",
  {"shell": SH(GBK), "base": [CHRM, BLK], "light": [GOP]}, LIV + BED, 3200, {"Dm": 0.80}, clr=C(0.5))
N("STB-CPS-FUT-042", "side_table", "side_capsule_slot", "Capsule side table with slot", "ترابيزة جنب كبسولة بفتحة",
  "Side table: a gloss capsule drum with a deep horizontal slot near the top, giving a floating top and a small open shelf",
  "ترابيزة جنب: درام كبسولة لامع بفتحة أفقية عميقة قرب فوق، فيبان السطح طاير ورف صغير مفتوح",
  {"shell": SH()}, LIV + BED, 1350, clr=C(0.2))
N("STB-CPS-FUT-036", "side_table", "side_capsule_slot", "Small capsule side table, black", "ترابيزة جنب كبسولة صغيرة، أسود",
  "Side table 36 cm: the slotted capsule in black gloss", "ترابيزة جنب 36 سم: نفس الكبسولة بالفتحة أسود لامع",
  {"shell": SH(GBK)}, LIV + BED + OFF, 1150, {"Dm": 0.36, "H": 0.46}, clr=C(0.2))
N("POF-CPS-FUT-090", "pouf", "pouf_capsule", "Capsule bench pouf, white leather", "بوف كبسولة طويل، جلد أبيض",
  "Bench pouf: a soft capsule-shaped upholstered seat on a recessed chrome plinth", "بوف بنش: قعدة منجدة طرية على شكل كبسولة على قاعدة كروم داخلة",
  {"fabric": UP(), "base": [CHRM, BLK]}, LIV + BED + ENT, 2100, clr=C(0.4))
N("POF-CPS-FUT-120", "pouf", "pouf_capsule", "Long capsule bench pouf, grey boucle", "بوف كبسولة طويل جدًا، بوكليه رمادي",
  "Bench pouf 120 cm: the capsule pouf in grey boucle", "بوف بنش 120 سم: نفس البوف الكبسولة بوكليه رمادي",
  {"fabric": UP(BCLG), "base": [CHRM, BLK]}, LIV + BED, 2600, {"W": 1.20, "D": 0.48}, clr=C(0.4))
N("SCU-GYR-FUT-042", "sculpture", "sculpture_gyro", "Gyroscope rings sculpture, chrome", "مجسم حلقات جيروسكوب، كروم",
  "Table sculpture: three nested polished rings at different angles on a slim stem and gloss base", "مجسم ترابيزة: 3 حلقات مصقولة متداخلة بزوايا مختلفة على ساق رفيعة وقاعدة لامعة",
  {"metal": [CHRM, SST, BLK], "base": SH(GBK)}, LIV + OFF + ENT, 950, clr=C(0.1))
N("VAS-DRP-FUT-034", "vase", "vases_drop_trio", "Drop vases, set of three, gloss white", "طقم 3 فازات شكل نقطة، أبيض لامع",
  "Vases: three gloss ceramic vases with a falling-drop silhouette in three heights", "فازات: 3 فازات سيراميك لامع بشكل نقطة نازلة بـ3 ارتفاعات",
  {"ceramic": [CER, GBK]}, LIV + ENT + BED + DIN, 690, clr=C(0.1))
# ---------------------------------------------------------------- dining
N("DTB-FIN-FUT-200", "dining_table", "dining_fin_base", "Fin-base oval dining table, gloss white", "ترابيزة سفرة بيضاوي على زعانف، أبيض لامع",
  "Dining table: a soft-edged oval gloss-white top on two sculpted fin legs that pinch at the waist", "ترابيزة سفرة: سطح بيضاوي أبيض لامع بحرف ناعم على رجلين زعنفة منحوتين بيضيقوا في النص",
  {"top": SH(), "base": SH()}, DIN, 9800, clr=C(0.8, 0.8, 0.6, 0.6), seats=6)
N("DTB-FIN-FUT-240", "dining_table", "dining_fin_base", "Large fin-base dining table, white and black", "ترابيزة سفرة كبيرة على زعانف، أبيض وأسود",
  "Dining table 240 cm: the fin-base table with a white gloss top on black gloss fins", "ترابيزة سفرة 240 سم: نفس الترابيزة بسطح أبيض لامع على زعانف أسود لامع",
  {"top": SH(), "base": SH(GBK)}, DIN + ["majlis"], 11900, {"W": 2.40, "D": 1.10}, clr=C(0.8, 0.8, 0.6, 0.6), seats=8)
N("DTB-FIN-FUT-160", "dining_table", "dining_fin_base", "Compact fin-base dining table, white marble", "ترابيزة سفرة صغيرة على زعانف، رخام أبيض",
  "Dining table 160 cm: the fin-base table with a white marble top on gloss-white fins", "ترابيزة سفرة 160 سم: نفس الترابيزة بسطح رخام أبيض على زعانف أبيض لامع",
  {"top": [SWHT, GWH, SBLK], "base": SH()}, DIN, 8600, {"W": 1.60, "D": 0.90}, clr=C(0.8, 0.8, 0.6, 0.6), seats=4)
N("DCH-SHS-FUT-050", "dining_chair", "dining_chair_shell_sled", "Shell chair on chrome sled, white", "كرسي قشرة على قاعدة زحافة كروم، أبيض",
  "Dining chair: a one-piece moulded gloss shell, seat curving up into the back, on a chrome sled frame of two rounded loops",
  "كرسي سفرة: قشرة واحدة مشكلة لامعة القعدة بتطلع في الضهر، على فريم زحافة كروم من لفتين مدورين",
  {"shell": SH(), "metal": [CHRM, SST, BLK]}, DIN + OFF, 1450, clr=C(0.6), seats=1, seat_h=0.46)
N("STL-SCR-FUT-075", "stool", "bar_stool_saucer", "Saucer bar stool, gloss white and chrome", "كرسي بار صحن، أبيض لامع وكروم",
  "Bar stool: a dished gloss saucer seat on a chrome column and weighted disc base, with a chrome foot ring",
  "كرسي بار: قعدة صحن لامع مقعرة على عمود كروم وقاعدة قرص تقيلة، بحلقة رجل كروم",
  {"shell": SH(), "metal": [CHRM, SST]}, DIN + LIV, 1250, clr=C(0.4), seats=1, seat_h=0.75)
N("STL-SCR-FUT-065", "stool", "bar_stool_saucer", "Counter saucer stool, black", "كرسي كاونتر صحن، أسود",
  "Counter stool 65 cm: the saucer stool with a black gloss seat", "كرسي كاونتر 65 سم: نفس كرسي الصحن بقعدة أسود لامع",
  {"shell": SH(GBK), "metal": [CHRM, BLK]}, DIN + LIV, 1200, {"H": 0.65}, clr=C(0.4), seats=1, seat_h=0.65)
# ---------------------------------------------------------------- bedroom
N("BED-FLS-FUT-180", "bed", "bed_floating_shell", "Floating shell bed with LED glow, king", "سرير قشرة طاير بإضاءة LED، كينج",
  "Bed: a rounded gloss-white surround on a deeply recessed plinth with a floor LED glow, a tall soft-cornered gloss headboard with a white leather inset panel",
  "سرير: إطار مدور أبيض لامع على قاعدة داخلة كتير بإضاءة LED على الأرض، وضهر عالي لامع بأركان ناعمة فيه لوح منجد جلد أبيض",
  {"shell": SH(), "fabric": UP(), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 13900, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-FLS-FUT-160", "bed", "bed_floating_shell", "Floating shell bed, queen, grey boucle panel", "سرير قشرة طاير كوين، لوح بوكليه رمادي",
  "Bed 160: the floating shell bed with a grey boucle headboard panel", "سرير 160: نفس السرير القشرة الطاير بلوح ضهر بوكليه رمادي",
  {"shell": SH(), "fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP], **BDF}, BED, 12500, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("NSW-CPS-FUT-050", "wall_nightstand", "nightstand_wall_capsule", "Wall capsule bedside with LED glow", "كومودينو حيطة كبسولة بإضاءة LED",
  "Bedside: a wall-hung gloss capsule with a push-open drawer and an LED glow under it", "كومودينو: كبسولة لامعة متعلقة على الحيطة بدرج بالضغط وإضاءة LED تحتها",
  {"shell": SH(), "light": [GOP]}, BED, 1650, clr=C(0.5))
N("NSW-CPS-FUT-040", "wall_nightstand", "nightstand_wall_capsule", "Small wall capsule bedside, black", "كومودينو حيطة كبسولة صغير، أسود",
  "Bedside 40 cm: the wall capsule in black gloss", "كومودينو 40 سم: نفس الكبسولة أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, BED + ["children_bedroom"], 1400, {"W": 0.40, "D": 0.30}, clr=C(0.5))
N("MIR-CPH-FUT-060", "mirror", "mirror_capsule_halo", "Capsule halo mirror", "مراية كبسولة بهالة ضوء",
  "Wall mirror: a capsule-shaped mirror floating 3 cm off the wall on an opal back plate that throws a soft halo",
  "مراية حيطة: مراية على شكل كبسولة بعيدة عن الحيطة 3 سم على لوح أوبال من ورا بيعمل هالة نور ناعمة",
  {"glass": [MIR], "light": [GOP], "metal": [CHRM, BLK]}, BED + BTH + ENT, 1900, clr=C(0.3))
N("MIR-CPH-FUT-080", "mirror", "mirror_capsule_halo", "Tall capsule halo mirror", "مراية كبسولة عالية بهالة ضوء",
  "Wall mirror 80 x 180 cm: the capsule halo mirror in full length", "مراية حيطة 80 × 180 سم: نفس المراية الكبسولة بالطول الكامل",
  {"glass": [MIR], "light": [GOP], "metal": [CHRM, BLK]}, BED + ENT, 3400, {"W": 0.80, "H": 1.80}, clr=C(0.5))
# ---------------------------------------------------------------- storage
N("SBD-CPG-FUT-180", "sideboard", "sideboard_capsule_grooves", "Grooved capsule sideboard, gloss white", "بوفيه كبسولة بحزوز، أبيض لامع",
  "Sideboard: a long gloss capsule body with three fine horizontal grooves across the push-open doors, on a recessed chrome plinth",
  "بوفيه: جسم كبسولة طويل لامع بـ3 حزوز أفقية رفيعة على الأبواب اللي بتتفتح بالضغط، على قاعدة كروم داخلة",
  {"shell": SH(), "base": [CHRM, BLK]}, DIN + LIV, 7200, clr=C(0.6))
N("SBD-CPG-FUT-220", "sideboard", "sideboard_capsule_grooves", "Long grooved capsule sideboard, black", "بوفيه كبسولة طويل بحزوز، أسود",
  "Sideboard 220 cm: the grooved capsule in black piano gloss", "بوفيه 220 سم: نفس الكبسولة بالحزوز أسود بيانو",
  {"shell": SH(GBK), "base": [CHRM, BLK]}, DIN + LIV + ["majlis"], 8600, {"W": 2.20}, clr=C(0.6))
N("TVU-FLL-FUT-220", "tv_unit", "media_floating_led", "Floating media unit with LED glow", "وحدة تلفزيون طايرة بإضاءة LED",
  "Media unit: a wall-hung soft-cornered gloss box with three push-open flaps and an LED glow along its underside",
  "وحدة تلفزيون: صندوق لامع بأركان ناعمة متعلق على الحيطة بـ3 ضلف بالضغط وإضاءة LED على طول تحته",
  {"shell": SH(), "light": [GOP]}, LIV + BED, 5600, clr=C(0.5))
N("TVU-FLL-FUT-180", "tv_unit", "media_floating_led", "Compact floating media unit, black", "وحدة تلفزيون طايرة صغيرة، أسود",
  "Media unit 180 cm: the floating LED media unit in black gloss", "وحدة تلفزيون 180 سم: نفس الوحدة الطايرة أسود لامع",
  {"shell": SH(GBK), "light": [GOP]}, LIV + BED + OFF, 4700, {"W": 1.80}, clr=C(0.5))
# ---------------------------------------------------------------- office
N("DSK-CKP-FUT-160", "desk", "desk_cockpit", "Cockpit desk with concave front", "مكتب كوكبيت بواجهة مقعرة",
  "Desk: a gloss-white top with a concave front that wraps the sitter, on a full-depth gloss side panel and a chrome column at the other end",
  "مكتب: سطح أبيض لامع بواجهة مقعرة بتلف حوالين القاعد، على جنب لوح لامع بعمق المكتب كله وعمود كروم في الناحية التانية",
  {"shell": SH(), "metal": [CHRM, BLK]}, OFF, 4900, clr=C(0.9))
N("DSK-CKP-FUT-140", "desk", "desk_cockpit", "Compact cockpit desk, black", "مكتب كوكبيت صغير، أسود",
  "Desk 140 cm: the cockpit desk in black gloss with chrome", "مكتب 140 سم: نفس المكتب أسود لامع مع كروم",
  {"shell": SH(GBK), "metal": [CHRM, BLK]}, OFF + BED, 4300, {"W": 1.40, "D": 0.70}, clr=C(0.9))
# ---------------------------------------------------------------- lighting
N("PND-ORB-FUT-060", "pendant", "pendant_orbit_rings", "Orbit rings LED pendant", "نجفة حلقات مدار LED",
  "Pendant: two opal LED rings at opposing tilts, one inside the other, hung on three thin cables from a slim canopy",
  "نجفة: حلقتين LED أوبال مايلين عكس بعض واحدة جوا التانية، متعلقين بـ3 كابلات رفيعة من قاعدة سقف رفيعة",
  {"glass": [GOP], "metal": [CHRM, BLK]}, LIV + DIN + ENT, 2900, clr=C(0.0))
N("PND-ORB-FUT-090", "pendant", "pendant_orbit_rings", "Large orbit rings LED pendant, black", "نجفة حلقات مدار LED كبيرة، أسود",
  "Pendant 90 cm: the orbit rings pendant with black cables and canopy", "نجفة 90 سم: نفس النجفة بكابلات وقاعدة سودا",
  {"glass": [GOP], "metal": [BLK, CHRM]}, LIV + DIN + ["majlis"], 3900, {"Dm": 0.90}, clr=C(0.0))
N("FLP-LPL-FUT-170", "floor_lamp", "floor_lamp_led_loop", "LED loop floor lamp, chrome", "أباجورة أرضية لفة LED، كروم",
  "Floor lamp: a tall capsule-shaped loop of polished tube lined with an opal LED strip on its inner face, on a heavy round base",
  "أباجورة أرضية: لفة طويلة على شكل كبسولة من ماسورة مصقولة مبطنة بشريط LED أوبال من جوا، على قاعدة مدورة تقيلة",
  {"metal": [CHRM, BLK, SST], "glass": [GOP]}, LIV + BED + OFF, 2400, clr=C(0.3))
N("FLP-LPL-FUT-140", "floor_lamp", "floor_lamp_led_loop", "LED loop floor lamp, black", "أباجورة أرضية لفة LED، أسود",
  "Floor lamp 140 cm: the LED loop lamp in black", "أباجورة أرضية 140 سم: نفس أباجورة اللفة أسود",
  {"metal": [BLK, CHRM], "glass": [GOP]}, LIV + BED + ["children_bedroom"], 2100, {"H": 1.40, "W": 0.34}, clr=C(0.3))
N("TLP-ORB-FUT-032", "table_lamp", "table_lamp_orb_cradle", "Orb cradle table lamp", "أباجورة كورة في حامل حلقة",
  "Table lamp: an opal glass orb resting in a polished ring held on three slim legs over a round base", "أباجورة: كورة زجاج أوبال قاعدة في حلقة مصقولة على 3 رجول رفيعة فوق قاعدة مدورة",
  {"glass": [GOP], "metal": [CHRM, BLK, SST]}, LIV + BED + OFF, 890, clr=C(0.1))
N("WSC-ECL-FUT-030", "wall_light", "wall_light_eclipse", "Eclipse halo wall light", "أبليك هالة كسوف",
  "Wall light: a solid disc held 4 cm off the wall in front of an opal plate, so light escapes as a ring around it like an eclipse",
  "أبليك: قرص مصمت بعيد عن الحيطة 4 سم قدام لوح أوبال، فالنور بيطلع حلقة حواليه زي الكسوف",
  {"metal": [GWH, BLK, CHRM], "light": [GOP]}, LIV + BED + ENT + BTH, 980, clr=C(0.1))
N("WSC-ECL-FUT-045", "wall_light", "wall_light_eclipse", "Large eclipse wall light, black", "أبليك كسوف كبير، أسود",
  "Wall light 45 cm: the eclipse wall light with a black disc", "أبليك 45 سم: نفس أبليك الكسوف بقرص أسود",
  {"metal": [BLK, GWH, CHRM], "light": [GOP]}, LIV + ENT + DIN, 1350, {"Dm": 0.45}, clr=C(0.1))
# ---------------------------------------------------------------- bathroom
N("VAN-FPL-FUT-100", "vanity", "vanity_floating_pill", "Floating capsule vanity with integrated basin", "وحدة حوض كبسولة طايرة بحوض مدمج",
  "Bathroom vanity: a wall-hung capsule cabinet in white solid surface with an integrated oval basin carved into its top, a push-open drawer line and a slim chrome wall spout",
  "وحدة حوض: دولاب كبسولة متعلق على الحيطة من حجر صناعي أبيض بحوض بيضاوي محفور في سطحه، خط درج بالضغط وحنفية حيطة كروم رفيعة",
  {"body": [SLDW, SLDT, GWH], "metal": [CHRM, BLK]}, BTH, 6400, clr=C(0.7))
N("TUB-SHO-FUT-170", "bath", "bathtub_shell_oval", "Oval shell freestanding bathtub", "بانيو قشرة بيضاوي مستقل",
  "Freestanding bathtub: a seamless oval gloss shell that narrows toward a recessed foot, with a thin rounded rim",
  "بانيو مستقل: قشرة بيضاوي لامعة من غير فواصل بتضيق ناحية قاعدة داخلة، بحافة رفيعة مدورة",
  {"ceramic": [CER, GBK, SLDW]}, BTH, 11800, clr=C(0.8))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "49-futuristic-a", "items": items}, open(os.path.join(HERE, "batch_49_futuristic_a.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
