"""make_batch_54.py -> batch_54_futuristic_f.json: 40 futuristic pieces (living, dining, bedroom,
children, bathroom, lighting, decor): lens forms, split slabs, ribbed gloss and ring screens. 24 new
builders in tools/procedural/fut_b54.py and 16 second sizes or finishes of them."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, mod="fut_b54"):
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
SEC.update({"room_divider": "furniture", "dresser": "furniture", "play_table": "furniture", "niche": "architectural",
            "clock": "decor", "vanity": "sanitary", "kids_bed": "furniture", "wall_art": "decor"})
MAJ = ["majlis"]
# ---------------------------------------------------------------- living
N("SOF-LNB-FUT-240", "sofa", "sofa_lens_back", "Lens back sofa, white", "كنبة ضهر عدسة، أبيض",
  "Sofa: a deep white leather seat block with a lens-shaped back that is thickest at its centre and tapers to the arms, low rounded wedge arms, on a recessed LED-lit plinth",
  "كنبة: قعدة عميقة جلد أبيض بضهر على شكل عدسة أتخن في النص وبيرفع ناحية المساند، مساند واطية مدورة، على قاعدة داخلة منورة LED",
  {"fabric": UP(), "base": [BLK, CHRM], "light": [GOP]}, LIV + MAJ, 12900, clr=C(0.9), seats=3, seat_h=0.41)
N("SOF-LNB-FUT-300", "sofa", "sofa_lens_back", "Long lens back sofa, grey boucle", "كنبة ضهر عدسة طويلة، بوكليه رمادي",
  "Sofa 300 cm: the lens back sofa in grey boucle", "كنبة 300 سم: نفس الكنبة بوكليه رمادي",
  {"fabric": UP(BCLG), "base": [BLK, CHRM], "light": [GOP]}, LIV + MAJ, 15400, {"W": 3.00}, clr=C(0.9), seats=4, seat_h=0.41)
N("ARM-SPS-FUT-078", "armchair", "armchair_split_shell", "Split shell swivel-look armchair", "فوتيه قشرة مشقوقة",
  "Armchair: two mirrored gloss half-shells with a vertical gap between them down the back, a white leather seat and back pad, on a polished disc foot",
  "فوتيه: نصين قشرة لامعين متعاكسين بينهم فتحة رأسية في الضهر، بقعدة ومخدة ضهر جلد أبيض، على رجل قرص مصقولة",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, LIV + BED + OFF, 5200, clr=C(0.6), seats=1, seat_h=0.40)
N("ARM-SPS-FUT-084", "armchair", "armchair_split_shell", "Wide split shell armchair, black", "فوتيه قشرة مشقوقة عريض، أسود",
  "Armchair 84 cm: the split shell chair in black gloss with grey boucle", "فوتيه 84 سم: نفس الفوتيه أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [CHRM, BLK]}, LIV + OFF, 5600, {"W": 0.84}, clr=C(0.6), seats=1, seat_h=0.40)
N("CTB-SPL-FUT-120", "coffee_table", "coffee_split_slab", "Split slab coffee table, two heights", "ترابيزة قهوة لوح مشقوق، ارتفاعين",
  "Coffee table: a thick gloss slab split diagonally into two pieces of different height, each on its own recessed plinth",
  "ترابيزة قهوة: لوح لامع سميك متقسم بالوراب لقطعتين بارتفاعين مختلفين، كل واحدة على قاعدتها الداخلة",
  {"shell": SH(), "base": [BLK, CHRM]}, LIV + MAJ, 3900, clr=C(0.6))
N("CTB-SPL-FUT-140", "coffee_table", "coffee_split_slab", "Large split slab coffee table, black", "ترابيزة قهوة لوح مشقوق كبيرة، أسود",
  "Coffee table 140 cm: the split slab table in black gloss", "ترابيزة قهوة 140 سم: نفس الترابيزة أسود لامع",
  {"shell": SH(GBK), "base": [BLK, CHRM]}, LIV + MAJ, 4500, {"W": 1.40, "D": 0.75}, clr=C(0.6))
N("STB-LNG-FUT-045", "side_table", "side_lens_glass", "Lens top glass side table", "ترابيزة جنب سطح عدسة وزجاج",
  "Side table: a gloss biconvex lens top on a clear glass cylinder base with a polished foot", "ترابيزة جنب: سطح عدسة محدب من الناحيتين لامع على أسطوانة زجاج شفاف برجل مصقولة",
  {"shell": SH(), "glass": [CLR], "metal": [CHRM, BLK]}, LIV + BED, 1500, clr=C(0.2))
N("TVU-RBD-FUT-200", "tv_unit", "tv_unit_ribbed", "Ribbed gloss media unit with LED plinth", "وحدة تلفزيون لامعة مضلعة بقاعدة LED",
  "Media unit: a low soft-cornered gloss cabinet with vertically ribbed push-open doors and a recessed LED-lit plinth",
  "وحدة تلفزيون: دولاب واطي لامع بأركان ناعمة بضلف مضلعة رأسي بتتفتح بالضغط وقاعدة داخلة منورة LED",
  {"shell": SH(), "door": SH(), "base": [BLK, CHRM], "light": [GOP]}, LIV + BED, 5900, clr=C(0.7))
N("TVU-RBD-FUT-240", "tv_unit", "tv_unit_ribbed", "Long ribbed media unit, black", "وحدة تلفزيون مضلعة طويلة، أسود",
  "Media unit 240 cm: the ribbed media unit in black gloss", "وحدة تلفزيون 240 سم: نفس الوحدة المضلعة أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "base": [BLK, CHRM], "light": [GOP]}, LIV + MAJ, 6800, {"W": 2.40}, clr=C(0.7))
N("SCR-RNG-FUT-120", "room_divider", "room_divider_rings", "Interlocking rings room divider", "بارتشن حلقات متشابكة",
  "Room divider: a slim polished frame filled with a grid of thin gloss rings that touch their neighbours, on two flat feet",
  "بارتشن: فريم رفيع مصقول مليان شبكة حلقات لامعة رفيعة لامسة بعض، على رجلين مسطحين",
  {"metal": [CHRM, BLK], "shell": SH()}, LIV + MAJ + ENT + OFF, 4800, clr=C(0.4))
N("SCR-RNG-FUT-160", "room_divider", "room_divider_rings", "Wide rings room divider, black", "بارتشن حلقات عريض، أسود",
  "Room divider 160 cm: the rings divider with five columns in black gloss", "بارتشن 160 سم: نفس البارتشن بـ5 أعمدة حلقات أسود لامع",
  {"metal": [BLK, CHRM], "shell": SH(GBK)}, LIV + MAJ + DIN, 6100, {"W": 1.60, "n": 5}, clr=C(0.4))
N("ART-LNM-FUT-090", "wall_art", "art_lens_mirror", "Convex chrome lens wall art", "لوحة حيطة عدسة كروم محدبة",
  "Wall art: a convex polished mirror-chrome lens disc set in a matte black ring", "لوحة حيطة: قرص عدسة كروم مراية محدب مصقول في حلقة سودا مطفية",
  {"metal": [CHRM, SST], "frame": [BLK, GBK, GWH]}, LIV + ENT + DIN, 2200, clr=C(0.2))
N("ART-LNM-FUT-060", "wall_art", "art_lens_mirror", "Small chrome lens wall art, white ring", "لوحة عدسة كروم صغيرة، حلقة بيضا",
  "Wall art 60 cm: the convex lens in a white gloss ring", "لوحة حيطة 60 سم: نفس العدسة في حلقة بيضا لامعة",
  {"metal": [CHRM, SST], "frame": [GWH, BLK]}, ENT + BED + OFF, 1500, {"Dm": 0.60}, clr=C(0.2))
# ---------------------------------------------------------------- dining
N("DTB-LNS-FUT-140", "dining_table", "dining_lens_top", "Round lens edge dining table on glass drum", "ترابيزة سفرة مدورة بحرف عدسة على درام زجاج",
  "Round dining table: a gloss-white top with a lens-thin bevelled edge on a wide clear glass drum base with a polished foot plate",
  "ترابيزة سفرة مدورة: سطح أبيض لامع بحرف رفيع زي العدسة على قاعدة درام زجاج شفاف عريضة بقرص رجل مصقول",
  {"top": SH(), "glass": [CLR], "metal": [CHRM, BLK]}, DIN, 8900, clr=C(0.8), seats=6)
N("DTB-LNS-FUT-120", "dining_table", "dining_lens_top", "Round lens dining table 120, black", "ترابيزة سفرة عدسة 120، أسود",
  "Round dining table 120 cm: the lens edge table in black gloss", "ترابيزة سفرة مدورة 120 سم: نفس الترابيزة أسود لامع",
  {"top": SH(GBK), "glass": [CLR], "metal": [CHRM, BLK]}, DIN + MAJ, 7600, {"Dm": 1.20}, clr=C(0.8), seats=4)
N("DCH-RBS-FUT-050", "dining_chair", "dining_chair_ribbed_shell", "Ribbed shell dining chair on sled", "كرسي سفرة قشرة مضلعة على زحافة",
  "Dining chair: a gloss tub shell with vertical ribs on its outer back, a white leather seat pad and a polished sled base",
  "كرسي سفرة: قشرة حوض لامعة بضلوع رأسية على ضهرها من بره، بمخدة قعدة جلد أبيض وقاعدة زحافة مصقولة",
  {"shell": SH(), "fabric": UP(), "metal": [CHRM, BLK]}, DIN + OFF, 1650, clr=C(0.3), seats=1, seat_h=0.46)
N("DCH-RBS-FUT-051", "dining_chair", "dining_chair_ribbed_shell", "Ribbed shell dining chair, black", "كرسي سفرة قشرة مضلعة، أسود",
  "Dining chair: the ribbed shell chair in black gloss with grey boucle", "كرسي سفرة: نفس الكرسي أسود لامع ببوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "metal": [BLK, CHRM]}, DIN, 1650, clr=C(0.3), seats=1, seat_h=0.46)
N("BEN-LNS-FUT-160", "bench", "bench_lens_dining", "Lens section dining bench", "بنش سفرة مقطع عدسة",
  "Dining bench: a lens-section gloss seat, thickest along its centre line, on two polished rounded hoop legs", "بنش سفرة: قعدة لامعة مقطعها عدسة، أتخن في النص، على رجلين حلقة مدورة مصقولة",
  {"shell": SH(), "metal": [CHRM, BLK]}, DIN + ENT, 2600, clr=C(0.4), seats=3, seat_h=0.46)
# ---------------------------------------------------------------- bedroom
N("BED-SPH-FUT-180", "bed", "bed_split_headboard", "Split leaf headboard bed with LED gap, king", "سرير بضهر ورقتين وفتحة LED، كينج",
  "Bed: a white leather base with a headboard split into two rounded vertical gloss leaves glowing through an LED gap between them, with floating gloss bedside tables",
  "سرير: قاعدة جلد أبيض بضهر متقسم لورقتين لامعين مدورين رأسي بينهم فتحة منورة LED، بكومودينوهات لامعة طايرة",
  {"shell": SH(), "fabric": UP(), "light": [GOP], "base": [BLK, CHRM], **BDF}, BED, 15400, clr=C(0.6, 0.0, 0.6, 0.6))
N("BED-SPH-FUT-160", "bed", "bed_split_headboard", "Split leaf headboard bed, queen, black", "سرير ضهر ورقتين كوين، أسود",
  "Bed 160: the split leaf bed in black gloss with a grey boucle base", "سرير 160: نفس السرير أسود لامع بقاعدة بوكليه رمادي",
  {"shell": SH(GBK), "fabric": UP(BCLG), "light": [GOP], "base": [BLK, CHRM], **BDF}, BED, 13900, {"mw": 1.60}, clr=C(0.6, 0.0, 0.6, 0.6))
N("WRD-RBG-FUT-160", "wardrobe", "wardrobe_ribbed_gloss", "Ribbed gloss wardrobe with LED reveal", "دولاب لامع مضلع بفاصل LED",
  "Wardrobe: tall gloss-white doors with soft vertical ribs across their faces, push-open, with a slim LED reveal between door pairs and a recessed plinth",
  "دولاب: ضلف عالية بيضا لامعة عليها ضلوع رأسية ناعمة، بتتفتح بالضغط، بفاصل LED رفيع بين كل جوز ضلف وقاعدة داخلة",
  {"shell": SH(), "door": SH(), "light": [GOP], "base": [BLK, CHRM]}, BED, 12800, clr=C(0.9))
N("WRD-RBG-FUT-240", "wardrobe", "wardrobe_ribbed_gloss", "Wide ribbed wardrobe, six doors", "دولاب مضلع عريض، 6 ضلف",
  "Wardrobe 240 cm: the ribbed gloss wardrobe with six doors and two LED reveals", "دولاب 240 سم: نفس الدولاب المضلع بـ6 ضلف وفاصلين LED",
  {"shell": SH(), "door": SH(), "light": [GOP], "base": [BLK, CHRM]}, BED, 17600, {"W": 2.40, "n": 3}, clr=C(0.9))
N("DRS-LNS-FUT-100", "dresser", "chest_lens_drawers", "Lens recess chest of drawers", "شيفونيرة أدراج بمسكة عدسة",
  "Chest of drawers: a soft-cornered gloss chest with four drawer fronts, each with a lens-shaped finger recess at its top edge, on a recessed plinth",
  "شيفونيرة: دولاب أدراج لامع بأركان ناعمة بـ4 أدراج، كل درج فيه مسكة محفورة على شكل عدسة في حرفه اللي فوق، على قاعدة داخلة",
  {"shell": SH(), "door": SH(), "base": [BLK, CHRM]}, BED + KIDS, 4900, clr=C(0.6))
N("DRS-LNS-FUT-140", "dresser", "chest_lens_drawers", "Wide lens recess dresser, black", "تسريحة أدراج عدسة عريضة، أسود",
  "Dresser 140 cm: the lens recess chest, three drawers high, in black gloss", "شيفونيرة 140 سم: نفس الدولاب بـ3 أدراج أسود لامع",
  {"shell": SH(GBK), "door": SH(GBK), "base": [BLK, CHRM]}, BED + LIV, 5600, {"W": 1.40, "H": 0.76, "n": 3}, clr=C(0.6))
N("BEN-LBE-FUT-140", "bench", "bench_bed_end_lens", "Lens plan bed-end bench", "بنش آخر السرير على شكل عدسة",
  "Bed-end bench: a long lens-plan white leather seat on a gloss lens-plan base, recessed so it floats", "بنش آخر السرير: قعدة جلد أبيض طويلة شكلها عدسة على قاعدة لامعة نفس الشكل داخلة عشان يبان طاير",
  {"fabric": UP(), "shell": SH(GBK)}, BED + ENT, 2700, clr=C(0.4), seats=2, seat_h=0.45)
# ---------------------------------------------------------------- children
N("BED-RKT-FUT-090", "kids_bed", "kids_bed_rocket_capsule", "Capsule pod bed with portholes, single", "سرير أطفال كبسولة بشبابيك مدورة، سنجل",
  "Children's bed 90 x 190: a gloss capsule surround with rounded ends rising higher at the head as a hooded shell, round porthole cut-outs along both sides, on a recessed plinth",
  "سرير أطفال 90 × 190: سور كبسولة لامع بأطراف مدورة بيعلى عند الراس زي غطا، بفتحات شبابيك مدورة على الجنبين، على قاعدة داخلة",
  {"shell": SH(), "base": [BLK, CHRM], "fabric": [WHT, FOG]}, KIDS, 6400, clr=C(0.6))
N("BED-RKT-FUT-120", "kids_bed", "kids_bed_rocket_capsule", "Capsule pod bed, three-quarter, slate", "سرير أطفال كبسولة 120، إردوازي",
  "Children's bed 120 x 200: the capsule pod bed in slate grey", "سرير أطفال 120 × 200: نفس السرير الكبسولة رمادي إردوازي",
  {"shell": [SLDT, GWH], "base": [BLK, CHRM], "fabric": [WHT, FOG]}, KIDS, 7200, {"mw": 1.20, "ml": 2.00}, clr=C(0.6))
N("PTB-RPD-FUT-070", "play_table", "kids_table_round_pods", "Children's round gloss play table", "ترابيزة لعب أطفال مدورة لامعة",
  "Children's play table: a round gloss top with a raised soft rim on a fat rounded gloss drum", "ترابيزة لعب أطفال: سطح مدور لامع بحافة مرفوعة ناعمة على درام لامع مدور تخين",
  {"shell": SH(), "base": SH(GBK)}, KIDS, 1300, clr=C(0.3))
# ---------------------------------------------------------------- lighting
N("PND-LND-FUT-050", "pendant", "pendant_lens_disc", "Lens disc pendant", "نجفة قرص عدسة",
  "Pendant: a lens-shaped gloss disc, thick at its centre and knife-thin at its rim, with an opal LED underside, hung on one cable",
  "نجفة: قرص لامع على شكل عدسة، تخين في النص ورفيع زي السكينة عند الحرف، تحته LED أوبال، متعلق بكابل واحد",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, DIN + LIV + OFF, 1800, clr=C(0.0))
N("PND-LND-FUT-080", "pendant", "pendant_lens_disc", "Large lens disc pendant, black", "نجفة قرص عدسة كبيرة، أسود",
  "Pendant 80 cm: the lens disc pendant in black gloss", "نجفة 80 سم: نفس النجفة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [BLK, CHRM]}, DIN + MAJ, 2600, {"Dm": 0.80}, clr=C(0.0))
N("WSC-SPD-FUT-028", "wall_light", "wall_light_split_disc", "Split disc LED wall light", "أبليك قرص مشقوق LED",
  "Wall light: two gloss half-discs offset from each other with an opal LED line glowing in the split", "أبليك: نصين قرص لامعين مزاحين عن بعض بخط LED أوبال منور في الشق",
  {"shell": SH(), "glass": [GOP]}, BED + ENT + LIV, 690, clr=C(0.1))
N("FLP-RBL-FUT-160", "floor_lamp", "floor_lamp_ribbon_led", "Twisting ribbon LED floor lamp", "لمبة أرضية شريط ملفوف LED",
  "Floor lamp: a flat gloss ribbon that rises from a round base in a slow twist with an opal LED strip along one edge", "لمبة أرضية: شريط لامع مسطح طالع من قاعدة مدورة بلفة هادية بشريط LED أوبال على حرف واحد",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + BED, 2300, clr=C(0.1))
N("TLP-LNH-FUT-042", "table_lamp", "table_lamp_lens_halo", "Lens halo table lamp", "أباجورة هالة وعدسة",
  "Table lamp: a vertical opal LED ring standing on a lens-shaped polished base, a small gloss lens disc floating at its centre", "أباجورة: حلقة LED أوبال واقفة على قاعدة مصقولة شكلها عدسة، وقرص عدسة لامع صغير طاير في نصها",
  {"glass": [GOP], "metal": [CHRM, BLK], "shell": SH()}, BED + LIV + OFF, 880, clr=C(0.1))
# ---------------------------------------------------------------- bathroom
N("VAN-RBW-FUT-120", "vanity", "vanity_ribbed_wall", "Ribbed wall-hung vanity with integrated basin", "وحدة حوض معلقة مضلعة بحوض مدمج",
  "Wall-hung vanity: a soft-cornered gloss cabinet with a vertically ribbed drawer front and an integrated gloss ceramic top with one soft oval bowl; fix at about 40 cm above the floor",
  "وحدة حوض معلقة: دولاب لامع بأركان ناعمة بوش درج مضلع رأسي وسطح سيراميك لامع مدمج فيه حوض بيضاوي ناعم؛ يتركب على ارتفاع حوالي 40 سم",
  {"shell": SH(), "door": SH(), "ceramic": [CER, GBK]}, BTH, 6400, clr=C(0.7))
N("VAN-RBW-FUT-080", "vanity", "vanity_ribbed_wall", "Compact ribbed vanity, black", "وحدة حوض مضلعة صغيرة، أسود",
  "Wall-hung vanity 80 cm: the ribbed vanity in black gloss with a white basin top", "وحدة حوض معلقة 80 سم: نفس الوحدة أسود لامع بسطح حوض أبيض",
  {"shell": SH(GBK), "door": SH(GBK), "ceramic": [CER, GBK]}, BTH, 5100, {"W": 0.80}, clr=C(0.7))
N("NIC-SHL-FUT-060", "niche", "shower_niche_shelf_led", "LED shower niche insert with glass shelf", "نيش دش بإضاءة LED ورف زجاج",
  "Shower niche insert: a soft-cornered gloss niche box with one glass shelf and an LED line along its top, set into the wall", "نيش للدش: صندوق نيش لامع بأركان ناعمة برف زجاج واحد وخط LED فوق، بيتركب جوه الحيطة",
  {"shell": [CER, GBK, SLDW], "glass": [CLR], "light": [GOP]}, BTH, 1400, clr=C(0.1))
# ---------------------------------------------------------------- decor
N("SCU-SPR-FUT-036", "sculpture", "sculpture_split_ring", "Split ring sculpture", "تمثال حلقة مشقوقة",
  "Sculpture: a thick gloss ring sliced through and its two halves offset, standing on a slim polished plinth", "تمثال: حلقة لامعة تخينة مقطوعة نصين ومزاحين عن بعض، واقفة على قاعدة رفيعة مصقولة",
  {"shell": SH(), "metal": [CHRM, BLK]}, LIV + ENT + OFF, 950, clr=C(0.0))
N("CLK-LNS-FUT-040", "clock", "clock_lens_led", "Lens LED wall clock", "ساعة حيطة عدسة LED",
  "Wall clock: a gloss lens disc with an opal LED ring for the hour track and two slim polished hands", "ساعة حيطة: قرص عدسة لامع بحلقة LED أوبال مكان الساعات وعقربين رفيعين مصقولين",
  {"shell": SH(), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + OFF + KIDS + DIN, 650, clr=C(0.0))

N("STB-LNG-FUT-038", "side_table", "side_lens_glass", "Small lens top side table, black", "ترابيزة جنب عدسة صغيرة، أسود",
  "Side table 38 cm: the lens top glass side table with a black gloss lens", "ترابيزة جنب 38 سم: نفس الترابيزة بعدسة سودا لامعة",
  {"shell": SH(GBK), "glass": [CLR], "metal": [CHRM, BLK]}, LIV + BED + ENT, 1300, {"Dm": 0.38, "H": 0.52}, clr=C(0.2))
N("CLK-LNS-FUT-060", "clock", "clock_lens_led", "Large lens LED wall clock, black", "ساعة حيطة عدسة كبيرة، أسود",
  "Wall clock 60 cm: the lens clock in black gloss", "ساعة حيطة 60 سم: نفس الساعة أسود لامع",
  {"shell": SH(GBK), "glass": [GOP], "metal": [CHRM, BLK]}, LIV + MAJ + ENT, 850, {"Dm": 0.60}, clr=C(0.0))

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "54-futuristic-f", "items": items}, open(os.path.join(HERE, "batch_54_futuristic_f.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
