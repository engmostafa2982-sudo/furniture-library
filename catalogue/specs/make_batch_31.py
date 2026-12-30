"""Writes batch_31_modern_refinish2.json: 40 more modern pieces made by putting a modern finish on designs
the library already has in Scandinavian, warm contemporary, bathroom, bedroom and neoplastic styles.
Geometry is shared with those pieces; the finish, name, code and price are new.
Run: python3 -I catalogue/specs/make_batch_31.py. All prices are estimates (price_est)."""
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

def R(code, typ, fn, mod, en, ar, finish_en, finish_ar, slots, rooms, price, clr=None, seats=None, seat_h=None, vg=None):
    """slots: {slot: [default, alt...]}; the first option is the default."""
    proc(code, typ, SEC[typ], en, ar, fn, {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         f"{en}: {finish_en}. Same construction as the library's existing design of this type, here in a modern finish, {{dims}}.",
         f"{ar}: {finish_ar}. نفس تصنيع التصميم الموجود في المكتبة من النوع ده، بس بتشطيب مودرن، {{dims}}.",
         clr=clr, vgrain=vg, mod=mod, fam="MOD", seats=seats, seat_h=seat_h)

SEC.update({"floor_lamp": "lighting", "pegboard": "furniture", "bookends": "decor", "footstool": "furniture", "chair": "furniture",
            "bowl": "decor", "shelf": "furniture", "vanity_set": "decor", "basin": "sanitary", "bath": "sanitary", "basin_counter": "sanitary",
            "flush_plate": "sanitary", "hand_shower": "sanitary", "basin_mixer": "sanitary", "robe_hooks": "decor", "sconce": "lighting",
            "shower_door": "sanitary", "wc_wall_hung": "sanitary", "candles": "decor", "wall_sconce": "lighting", "vase": "decor"})
SLDW, SLDS, WHT, WAX, PAP, CRD = "MAT-SLD-WHT-001", "MAT-SLD-SLT-001", "MAT-FAB-WHT-066", "MAT-WAX-IVR-001", "MAT-PAP-RIC-001", "MAT-CRD-PAP-001"
so, sd, wl, bw, bd, cf, m27 = "scandi_office", "scandi_dining", "warm_living", "bath_warm", "bedroom", "classic_family", "modern_b27"
# ---------------------------------------------------------------- office
R("DSK-DRW-MDR-140", "desk", "desk_scandi", so, "Modern writing desk, black ash", "مكتب كتابة مودرن، دردار أسود",
  "black-stained ash top, apron, drawers and legs", "سطح ومريلة وأدراج ورجول دردار مصبوغ أسود",
  {"top": [PBK, WAL, PWH], "body": [PBK, WAL, PWH], "drawer": [PBK, WAL, PWH], "legs": [PBK, WAL]}, OFF + BED, 2800, C(0.8))
R("DSK-TRS-MDR-150", "desk", "desk_trestle", so, "Modern trestle desk, white top on black trestles", "مكتب ترسل مودرن، سطح أبيض على حوامل سودا",
  "white matt laminate top, black-stained trestles, black steel stretcher", "سطح لامينيت أبيض مطفي، حوامل مصبوغة أسود، عارضة حديد أسود",
  {"top": [PWH, WAL, SMK], "legs": [PBK, WAL], "metal": [MBK, CHRM]}, OFF + DIN, 3300, C(0.8))
R("FLP-TRP-MDR-150", "floor_lamp", "floor_lamp_tripod", so, "Modern tripod floor lamp, black and grey", "أباجورة أرضية مودرن 3 رجول، أسود ورمادي",
  "black-stained tripod legs, matt black fittings, grey linen shade, E27", "رجول مصبوغة أسود، تجهيزات أسود مطفي، أباجورة كتان رمادي، E27",
  {"legs": [PBK, WAL], "metal": [MBK, CHRM], "shade": [CHF, WHT], "bulb": [BLB]}, LIV + OFF + BED, 950)
R("PND-PLT-MDR-050", "pendant", "pendant_plates", so, "Modern layered-plate pendant, matt black", "نجفة أطباق متراصة مودرن، أسود مطفي",
  "matt black spun-steel plates, E27", "أطباق حديد مشكل أسود مطفي، E27",
  {"metal": [MBK, PWH, PCH], "trim": [MBK, BRS], "bulb": [BLB]}, DIN + LIV + OFF, 1350)
R("PND-RIB-MDR-040", "pendant", "pendant_oak_ribbon", so, "Modern ribbon pendant, walnut and black", "نجفة شرايح مودرن، جوز وأسود",
  "walnut veneer ribbons, matt black fittings, E27", "شرايح قشرة جوز، تجهيزات أسود مطفي، E27",
  {"wood": [WAL, SMK, PBK], "metal": [MBK, PWH], "trim": [MBK, BRS], "bulb": [BLB]}, DIN + LIV + BED, 1050)
R("ARM-RDG-MDR-074", "armchair", "lounge_reading", so, "Modern reading lounge chair, black ash and charcoal", "كرسي قراية مودرن، دردار أسود وفحمي",
  "black-stained ash frame, charcoal wool upholstery", "فريم دردار مصبوغ أسود، تنجيد صوف فحمي",
  {"legs": [PBK, WAL, SMK], "frame": [PBK, WAL, SMK], "fabric": [CHF, BCL, LBK, VGR]}, LIV + OFF + BED, 3900, C(0.6), seats=1, seat_h=0.40)
R("SHF-PEG-MDR-090", "pegboard", "pegboard_wall", so, "Modern pegboard, black with walnut pegs", "لوح بيج بورد مودرن، أسود بأوتاد جوز",
  "black lacquered board, walnut pegs and shelf", "لوح لاكيه أسود، أوتاد ورف جوز",
  {"panel": [PBK, PWH, GRG], "wood": [WAL, SMK]}, OFF + ENT, 450)
R("DEC-BKE-MDR-042", "bookends", "bookends_books", so, "Modern bookends with books, black and grey", "حاملات كتب مودرن بكتب، أسود ورمادي",
  "black-stained wood and black steel bookends, grey and white cloth-bound books", "حاملات خشب مصبوغ أسود وحديد أسود، كتب بتجليد قماش رمادي وأبيض",
  {"wood": [PBK, WAL], "metal": [MBK, BRS], "book": [CHF, VGR], "cover": [WHT, FOG], "paper": [PAP]}, OFF + LIV, 250)
R("POF-FTS-MDR-055", "footstool", "footstool_oak", so, "Modern footstool, walnut and grey boucle", "مسند رجل مودرن، جوز وبوكليه رمادي",
  "walnut frame and legs, grey boucle top", "فريم ورجول جوز، سطح بوكليه رمادي",
  {"legs": [WAL, PBK, SMK], "frame": [WAL, PBK, SMK], "fabric": [BCL, CHF, LBK]}, LIV + OFF, 1150)
# ---------------------------------------------------------------- dining
R("DCH-CRD-MDR-052", "chair", "chair_cord", sd, "Modern cord-seat chair, black ash", "كرسي مودرن بقعدة حبال، دردار أسود",
  "black-stained ash frame, natural paper-cord woven seat", "فريم دردار مصبوغ أسود، قعدة مجدولة حبال ورق طبيعي",
  {"wood": [PBK, WAL, SMK], "legs": [PBK, WAL, SMK], "seat": [CRD]}, DIN + OFF, 1550, C(0.6, 0.3), seats=1, seat_h=0.45)
R("BWL-TRN-MDR-032", "bowl", "bowl_turned", sd, "Modern turned bowl, black ash", "طبق مخروط مودرن، دردار أسود",
  "turned from solid ash, black stained and oiled", "مخروط من دردار مصمت، مصبوغ أسود ومدهون زيت",
  {"wood": [PBK, WAL, SMK]}, DIN + LIV, 340)
R("SHF-PLR-MDR-100", "shelf", "plate_rack", sd, "Modern plate rack shelf, black and white ceramics", "رف أطباق مودرن، أسود وسيراميك أبيض",
  "black lacquered shelf and ends, white ceramic plates", "رف وجوانب لاكيه أسود، أطباق سيراميك أبيض",
  {"wood": [PBK, WAL, PWH], "side": [PBK, WAL, PWH], "ceramic": [CER]}, DIN, 990, vg=["side"])
R("MIR-WAL-MDR-060", "mirror", "mirror_round_oak", sd, "Modern round mirror, wide walnut frame", "مراية مدورة مودرن، فريم جوز عريض",
  "wide walnut frame, 5 mm silvered glass", "فريم جوز عريض، زجاج مراية 5 مم",
  {"wood": [WAL, PBK, SMK], "glass": [MIR]}, DIN + ENT + BED, 720)
R("BEN-PLK-MDR-160", "bench", "bench_plank", sd, "Modern plank bench, black ash", "بنش لوح مودرن، دردار أسود",
  "black-stained solid ash seat and legs", "قعدة ورجول دردار مصمت مصبوغ أسود",
  {"wood": [PBK, WAL, SMK], "legs": [PBK, WAL, SMK]}, DIN + ENT, 1700, C(0.5), seats=3, seat_h=0.45)
# ---------------------------------------------------------------- bathroom
R("ACC-MRB-MDR-028", "vanity_set", "accessory_stone", bw, "Modern vanity set, black marble and chrome", "طقم حمام مودرن، رخام أسود وكروم",
  "black marble soap dish, tumbler and dispenser, chrome pump", "صبانة وكوباية وموزع رخام أسود، طلمبة كروم",
  {"stone": [SBLK, SWHT, CON], "metal": [CHRM, MBK]}, BTH, 450)
R("BSN-BLK-MDR-045", "basin", "basin_stone_block", bw, "Modern block basin, white marble", "حوض بلوك مودرن، رخام أبيض",
  "solid white marble block with a carved bowl, chrome waste", "بلوك رخام أبيض مصمت بحوض محفور، صفاية كروم",
  {"stone": [SWHT, SBLK, CON], "metal": [CHRM, MBK]}, BTH, 2700)
R("BSN-VSL-MDR-050", "basin", "basin_vessel_oval", bw, "Modern oval vessel basin, matt white", "حوض فوق الرخامة مودرن بيضاوي، أبيض مطفي",
  "matt white solid surface, matt black waste", "سوليد سيرفس أبيض مطفي، صفاية أسود مطفي",
  {"ceramic": [SLDW, SLDS], "metal": [MBK, CHRM]}, BTH, 990)
R("TUB-SFT-MDR-165", "bath", "bath_soft_rect", bw, "Modern freestanding bath, matt white", "بانيو قايم مودرن، أبيض مطفي",
  "matt white solid surface shell, matt black waste and overflow", "جسم سوليد سيرفس أبيض مطفي، صفاية وفائض أسود مطفي",
  {"ceramic": [SLDW, SLDS], "metal": [MBK, CHRM]}, BTH, 11900)
R("CTR-TRF-MDR-120", "basin_counter", "counter_trough", bw, "Modern trough basin counter, grey concrete", "رخامة حوض مجرى مودرن، خرسانة رمادي",
  "grey sealed concrete-look solid surface, matt black waste", "سوليد سيرفس شكل الخرسانة رمادي معزول، صفاية أسود مطفي",
  {"stone": [CON, SWHT, SBLK], "metal": [MBK, CHRM]}, BTH, 8900)
R("FLP-RND-MDR-022", "flush_plate", "flush_plate_round", bw, "Modern round-button flush plate, matt black", "زرار سيفون مودرن مدور، أسود مطفي",
  "matt black plate and dual buttons", "لوح وزرارين أسود مطفي",
  {"metal": [MBK, CHRM, SST], "button": [MBK, CHRM, SST]}, BTH, 480)
R("SHW-HND-MDR-016", "hand_shower", "hand_shower_set", bw, "Modern hand shower set, matt black", "طقم دش يد مودرن، أسود مطفي",
  "matt black handset, hose and wall outlet", "دش وخرطوم ومخرج حيطة أسود مطفي",
  {"metal": [MBK, CHRM, SST]}, BTH, 890)
R("MXW-CRS-MDR-020", "basin_mixer", "mixer_wall_cross", bw, "Modern wall basin mixer, brushed stainless", "خلاط حوض حيطة مودرن، ستانلس مطفي",
  "brushed stainless spout and handles, concealed body", "بزبوز ومقابض ستانلس مطفي، جسم مدفون",
  {"metal": [SST, MBK, CHRM]}, BTH, 1850)
R("HOK-BLK-MDR-015", "robe_hooks", "robe_hooks", bw, "Modern robe hooks, matt black", "علاقات روب مودرن، أسود مطفي",
  "matt black", "أسود مطفي", {"metal": [MBK, CHRM, SST]}, BTH + ENT + BED, 220)
R("WSC-GLB-MDR-014", "sconce", "sconce_globe", bw, "Modern globe sconce, chrome and opal", "أبليك كورة مودرن، كروم وأوبال",
  "polished chrome arm and backplate, opal globe, IP44", "دراع وقاعدة كروم لامع، كورة أوبال، IP44",
  {"metal": [CHRM, MBK], "glass": [GOP], "bulb": [BLB]}, BTH + ENT + BED, 650)
R("SHD-PIV-MDR-090", "shower_door", "shower_pivot_door", bw, "Modern pivot shower door, matt black frame", "باب شاور مودرن بمحور، فريم أسود مطفي",
  "8 mm clear toughened glass, matt black profile and hinges", "زجاج سيكوريت شفاف 8 مم، بروفايل ومفصلات أسود مطفي",
  {"glass": [CLR, BRZ], "metal": [MBK, CHRM]}, BTH, 4700)
R("WCW-SFT-MDR-052", "wc_wall_hung", "wc_wall_soft", bw, "Modern wall-hung WC, white and black", "تواليت معلق مودرن، أبيض وأسود",
  "white vitreous china, soft-close seat, matt black hinges", "صيني أبيض، غطا بيقفل بهدوء، مفصلات أسود مطفي",
  {"ceramic": [CER], "seat": [CER, PBK], "metal": [MBK, CHRM]}, BTH, 1950)
R("CDL-MRB-MDR-023", "candles", "candle_trio", bw, "Modern candle trio, black marble", "3 شمع مودرن، رخام أسود",
  "black marble holders, ivory pillar candles", "حوامل رخام أسود، شمع عمود عاجي",
  {"stone": [SBLK, SWHT, CON], "wax": [WAX]}, BTH + LIV + DIN + BED, 280)
# ---------------------------------------------------------------- living / bedroom
R("TLP-RIB-MDR-058", "table_lamp", "table_lamp_ceramic", wl, "Modern ribbed ceramic lamp, matt black", "أباجورة سيراميك مضلعة مودرن، أسود مطفي",
  "matt black ribbed ceramic base, chrome fittings, white linen shade, E27", "قاعدة سيراميك مضلعة أسود مطفي، تجهيزات كروم، أباجورة كتان أبيض، E27",
  {"ceramic": [PBK, CER, CON], "metal": [CHRM, MBK], "shade": [WHT, CHF], "bulb": [BLB]}, LIV + BED, 1000)
R("PND-BWL-MDR-045", "pendant", "pendant_bowl", wl, "Modern opal bowl pendant, chrome", "نجفة طبق أوبال مودرن، كروم",
  "opal glass bowl, polished chrome fittings, E27", "طبق زجاج أوبال، تجهيزات كروم لامع، E27",
  {"glass": [GOP], "metal": [CHRM, MBK], "bulb": [BLB]}, LIV + DIN + ENT, 1700)
R("WSC-PNL-MDR-030", "wall_sconce", "sconce_plaster", wl, "Modern up-down panel sconce, concrete grey", "أبليك لوح مودرن فوق وتحت، رمادي خرسانة",
  "concrete-grey panel, matt black fittings", "لوح رمادي خرسانة، تجهيزات أسود مطفي",
  {"panel": [CON, PWH, PBK], "metal": [MBK, CHRM], "bulb": [BLB]}, LIV + ENT + BED, 720)
R("ARM-BOX-MDR-074", "armchair", "chair_oak_box", wl, "Modern box-frame lounge chair, black ash", "كرسي لاونج مودرن بفريم صندوقي، دردار أسود",
  "black-stained ash frame, charcoal cushions", "فريم دردار مصبوغ أسود، خداديات فحمي",
  {"wood": [PBK, WAL, SMK], "cushion": [CHF, BCL, LBK, VGR]}, LIV + OFF + BED, 3800, C(0.6), seats=1, seat_h=0.42)
R("STB-MUS-MDR-045", "side_table", "side_mushroom", wl, "Modern mushroom side table, black ash", "ترابيزة جنب مودرن شكل مشروم، دردار أسود",
  "black-stained solid ash", "دردار مصمت مصبوغ أسود", {"wood": [PBK, WAL, SMK]}, LIV + BED, 1150)
R("STL-SPL-MDR-045", "stool", "stool_spool", wl, "Modern spool stool, walnut", "إسكملة بكرة مودرن، جوز",
  "solid walnut", "جوز مصمت", {"wood": [WAL, PBK, SMK]}, LIV + BED + ENT, 790, seats=1, seat_h=0.45)
R("VAS-RIB-MDR-042", "vase", "vases_ribbed", wl, "Modern ribbed vases, matt black", "فازات مضلعة مودرن، أسود مطفي",
  "matt black glazed ceramic", "سيراميك مزجج أسود مطفي", {"ceramic": [PBK, CER, CON]}, LIV + DIN + ENT + BED, 480)
R("CTB-PBL-MDR-121", "coffee_table", "coffee_pebble", wl, "Modern pebble coffee table, walnut", "ترابيزة قهوة مودرن شكل زلطة، جوز",
  "solid walnut top and base", "سطح وقاعدة جوز مصمت", {"top": [WAL, SMK], "base": [WAL, SMK, PBK]}, LIV, 3900, C(0.45))
R("FLP-TRP-MDR-160", "floor_lamp", "floor_lamp_tripod", bd, "Modern tall tripod floor lamp, walnut and chrome", "أباجورة أرضية عالية مودرن 3 رجول، جوز وكروم",
  "walnut legs, chrome fittings, white linen drum shade, E27", "رجول جوز، تجهيزات كروم، أباجورة درام كتان أبيض، E27",
  {"legs": [WAL, PBK], "metal": [CHRM, MBK], "shade": [WHT, CHF], "bulb": [BLB]}, BED + LIV, 1250)
R("BKC-GRD-MDR-133", "bookcase", "bookcase_destijl", cf, "Modern grid bookcase, black and white", "مكتبة شبكة مودرن، أسود وأبيض",
  "black frame with white, grey and charcoal panels (in place of primary colours)", "فريم أسود بألواح أبيض ورمادي وفحمي (بدل الألوان الأساسية)",
  {"frame": [PBK, PWH], "red": [PCH, PBK], "yellow": [GRG, PWH], "blue": [PWH, GRG], "white": [PWH]}, LIV + OFF, 4900, C(0.6))
R("STB-PLN-MDR-045", "side_table", "side_planes", cf, "Modern planes side table, black, white and grey", "ترابيزة جنب ألواح مودرن، أسود وأبيض ورمادي",
  "intersecting lacquered planes in black, white and greige", "ألواح متقاطعة لاكيه أسود وأبيض وجريج",
  {"frame": [PBK, PWH], "red": [PWH, PCH], "yellow": [GRG, PWH], "blue": [PCH, PBK]}, LIV + OFF, 1600)
R("TLP-STN-MDR-058", "table_lamp", "lamp_travertine", m27, "Modern stone table lamp, black marble and chrome", "أباجورة حجر مودرن، رخام أسود وكروم",
  "black marble base, chrome stem, white shade, E27", "قاعدة رخام أسود، ساق كروم، أباجورة بيضا، E27",
  {"stone": [SBLK, SWHT, CON], "metal": [CHRM, MBK], "shade": [WHT, CHF], "bulb": [BLB]}, LIV + BED, 1250)

SEC["umbrella_stand"] = "decor"
R("UMB-STL-MDR-025", "umbrella_stand", "umbrella_stand", "entrance", "Modern umbrella stand, brushed stainless", "حامل شماسي مودرن، ستانلس مطفي",
  "brushed stainless steel", "ستانلس ستيل مطفي", {"metal": [SST, MBK, CHRM]}, ENT, 420)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "31-modern-refinish-2", "items": items}, open(os.path.join(HERE, "batch_31_modern_refinish2.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
