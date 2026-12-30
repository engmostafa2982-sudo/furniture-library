"""Writes batch_29_modern_refinish.json: 40 modern pieces that put a modern finish (black, white and
grey lacquer, smoked oak, walnut, black steel, chrome, marble, concrete) on designs the library already has
in Scandinavian, warm contemporary, entrance and bedroom styles. Geometry is shared with those pieces; the
finish, name, code and price are new. Run: python3 -I catalogue/specs/make_batch_29.py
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

so, sd, wl, bw, en_, bd, do = "scandi_office", "scandi_dining", "warm_living", "bath_warm", "entrance", "bedroom", "dining_office"
# ---------------------------------------------------------------- home office
R("BKC-SLT-MDR-100", "bookcase", "bookcase_slatted", so, "Modern slatted bookcase, black lacquer and smoked oak", "مكتبة مودرن بشرايح، لاكيه أسود وبلوط مدخن",
  "black satin-lacquered carcass and slats, smoked-oak lower doors", "جسم وشرايح لاكيه أسود ساتان، وأبواب تحت بلوط مدخن",
  {"wood": [PBK, PWH, GRG], "door": [SMK, PBK, WAL], "handle": [SMK, BLK]}, OFF + LIV, 2900, C(0.6))
R("CAB-TLL-MDR-080", "cabinet", "cabinet_tall", so, "Modern tall cabinet, greige lacquer, walnut doors", "دولاب عالي مودرن، لاكيه جريج وأبواب جوز",
  "greige satin-lacquered body, walnut doors, black steel legs", "جسم لاكيه جريج ساتان، أبواب جوز، رجول حديد أسود",
  {"body": [GRG, PWH, PCH], "door": [WAL, SMK, PBK], "legs": [BLK, WAL]}, OFF + LIV + BED, 2800, C(0.6), vg=["door"])
R("CRD-SLT-MDR-160", "credenza", "credenza_slatted", so, "Modern slatted credenza, charcoal and walnut", "كريدنزا مودرن بشرايح، فحمي وجوز",
  "charcoal lacquered body, slatted walnut doors, black steel legs", "جسم لاكيه فحمي، أبواب شرايح جوز، رجول حديد أسود",
  {"body": [PCH, PBK, PWH], "door": [WAL, SMK], "legs": [BLK, WAL]}, OFF + LIV + DIN, 4100, C(0.6), vg=["door"])
R("DSK-LSH-MDR-160", "desk", "desk_l_shape", so, "Modern L-shaped desk, white and black steel", "مكتب مودرن على شكل L، أبيض وحديد أسود",
  "white matt laminate top, white drawer return, black steel legs", "سطح لامينيت أبيض مطفي، وحدة أدراج بيضا، رجول حديد أسود",
  {"top": [PWH, SMK, WAL], "body": [PWH, PCH], "legs": [BLK, SST]}, OFF, 3500, C(0.8))
R("DKW-FLD-MDR-080", "wall_desk", "desk_wall_fold", so, "Modern fold-down wall desk, black and walnut", "مكتب حيطة مودرن بيتطبق، أسود وجوز",
  "black lacquered box, walnut writing flap, black steel stays", "صندوق لاكيه أسود، غطا كتابة جوز، دعامات حديد أسود",
  {"body": [PBK, PWH], "panel": [WAL, SMK], "metal": [BLK, BRS]}, OFF + BED, 1550, C(0.7))
R("TLP-PIV-MDR-048", "table_lamp", "lamp_desk_pivot", so, "Modern pivot desk lamp, black steel and marble", "أباجورة مكتب مودرن بمفصل، حديد أسود ورخام",
  "black marble base, matt black arm and shade, E27", "قاعدة رخام أسود، دراع وأباجورة أسود مطفي، E27",
  {"base": [SBLK, SWHT, CON], "metal": [MBK, CHRM], "shade": [MBK, PWH], "bulb": [BLB]}, OFF + BED, 590)
R("PED-MBL-MDR-042", "pedestal", "pedestal_mobile", so, "Modern mobile drawer pedestal, charcoal", "وحدة أدراج مودرن بعجل، فحمي",
  "charcoal lacquer body and drawer fronts, smoked-oak top, black castors", "جسم ووشوش أدراج لاكيه فحمي، سطح بلوط مدخن، عجل أسود",
  {"body": [PCH, PWH, PBK], "drawer": [PCH, PWH, PBK], "top": [SMK, WAL, PCH], "metal": [BLK]}, OFF, 1050)
R("SHF-RAL-MDR-080", "shelving", "shelving_rail", so, "Modern rail shelving, black steel and walnut", "أرفف مودرن على قوايم، حديد أسود وجوز",
  "black steel uprights, walnut shelves", "قوايم حديد أسود، أرفف جوز",
  {"metal": [BLK, SST], "wood": [WAL, SMK, PWH]}, OFF + LIV, 1450, C(0.6))
R("SCD-LAC-MDR-090", "secretary", "secretary_desk", so, "Modern secretary desk, white lacquer and walnut", "مكتب سكرتير مودرن، لاكيه أبيض وجوز",
  "white lacquered body, walnut top and drawer fronts, walnut legs", "جسم لاكيه أبيض، سطح ووشوش أدراج جوز، رجول جوز",
  {"top": [WAL, SMK], "body": [PWH, PBK, GRG], "drawer": [WAL, SMK], "legs": [WAL, SMK]}, OFF + BED, 3100, C(0.7))
R("WSC-ARM-MDR-055", "wall_lamp", "wall_swing_light", so, "Modern swing-arm wall lamp, matt black", "أبليك مودرن بدراع متحرك، أسود مطفي",
  "matt black arm and shade, walnut grip, E27", "دراع وأباجورة أسود مطفي، مسكة جوز، E27",
  {"metal": [MBK, PWH], "wood": [WAL, SMK], "shade": [MBK, PWH], "bulb": [BLB]}, OFF + BED + LIV, 480)
R("CLK-WAL-MDR-030", "clock", "clock_oak", so, "Modern wall clock, walnut with black hands", "ساعة حيطة مودرن، جوز بعقارب سودا",
  "walnut face, matt black hands and centre", "وش جوز، عقارب ونص أسود مطفي",
  {"wood": [WAL, SMK, PBK], "metal": [MBK, BRS]}, OFF + LIV + DIN, 260)
R("STB-TRY-MDR-042", "side_table", "side_table_tray", so, "Modern tray side table, black stained", "ترابيزة جنب مودرن بصينية، صبغة سودا",
  "black-stained ash tray top and legs", "سطح صينية ورجول خشب دردار مصبوغ أسود",
  {"top": [PBK, SMK, WAL], "legs": [PBK, SMK, WAL]}, LIV + BED + OFF, 690)
# ---------------------------------------------------------------- dining
R("CAB-HIB-MDR-100", "cabinet", "cabinet_highboard", sd, "Modern glazed highboard, smoked oak and bronze glass", "هاي بورد مودرن بزجاج، بلوط مدخن وزجاج برونزي",
  "smoked-oak carcass, bronze-tinted glass doors, black steel legs", "جسم بلوط مدخن، أبواب زجاج برونزي، رجول حديد أسود",
  {"body": [SMK, PBK, WAL], "door": [SMK, PBK, WAL], "glass": [BRZ, CLR], "legs": [BLK, SMK]}, DIN + LIV, 4600, C(0.7))
R("DTB-EXT-MDR-180", "dining_table", "table_extend", sd, "Modern extending dining table, black ash", "ترابيزة سفرة مودرن بتطول، دردار أسود",
  "black-stained ash top, apron and legs; central extension leaf", "سطح ومريلة ورجول دردار مصبوغ أسود، وجزء تطويل في النص",
  {"top": [PBK, SMK, WAL], "body": [PBK, SMK, WAL], "legs": [PBK, SMK, WAL]}, DIN, 6200, C(0.9, 0.9, 0.6, 0.6))
R("DTB-OVL-MDR-200", "dining_table", "table_oval", sd, "Modern oval dining table, white marble top on walnut", "ترابيزة سفرة مودرن بيضاوية، رخام أبيض على جوز",
  "white marble-effect sintered-stone top, walnut legs", "سطح حجر ملبد شكل الرخام الأبيض، رجول جوز",
  {"top": [SWHT, SBLK, WAL], "legs": [WAL, PBK, SMK]}, DIN, 8900, C(0.9, 0.9, 0.6, 0.6))
R("BEN-BCK-MDR-140", "bench", "bench_back", sd, "Modern dining bench with back, black ash, grey seat", "بنش سفرة مودرن بضهر، دردار أسود وقعدة رمادي",
  "black-stained ash frame, grey woven seat pad", "فريم دردار مصبوغ أسود، خدادية قعدة رمادي",
  {"wood": [PBK, SMK, WAL], "legs": [PBK, SMK, WAL], "fabric": [CHF, FOG, LBK]}, DIN + ENT, 3100, C(0.5), seats=2, seat_h=0.45)
R("SBD-LAC-MDR-180", "sideboard", "sideboard_scandi", sd, "Modern sideboard, white lacquer and walnut", "بوفيه مودرن، لاكيه أبيض وجوز",
  "walnut carcass, white lacquered doors, walnut drawers, black steel legs", "جسم جوز، أبواب لاكيه أبيض، أدراج جوز، رجول حديد أسود",
  {"body": [WAL, SMK, PBK], "door": [PWH, GRG, PBK], "drawer": [WAL, SMK], "legs": [BLK, WAL]}, DIN + LIV, 5600, C(0.6))
R("PND-CNE-MDR-045", "pendant", "pendant_cone_white", sd, "Modern cone pendant, matt black", "نجفة مخروط مودرن، أسود مطفي",
  "matt black spun-steel cone, walnut neck, E27", "مخروط حديد مشكل أسود مطفي، رقبة جوز، E27",
  {"metal": [MBK, PWH, PCH], "wood": [WAL, SMK], "trim": [MBK, BRS], "bulb": [BLB]}, DIN + OFF, 690)
R("PND-TRI-MDR-090", "pendant", "pendant_trio", sd, "Modern three-light pendant bar, opal and black", "نجفة بار مودرن 3 لمبات، أوبال وأسود",
  "three opal glass globes on a black bar with walnut details", "3 كور زجاج أوبال على بار أسود بتفاصيل جوز",
  {"glass": [GOP], "wood": [WAL, SMK], "metal": [MBK, BRS], "trim": [MBK, BRS], "bulb": [BLB]}, DIN, 1550)
R("WSC-OPL-MDR-020", "wall_light", "sconce_oak_opal", sd, "Modern opal wall light, walnut and black", "أبليك مودرن أوبال، جوز وأسود",
  "walnut backplate, opal globe, matt black fittings", "قاعدة جوز، كورة أوبال، تجهيزات أسود مطفي",
  {"wood": [WAL, SMK, PBK], "glass": [GOP], "metal": [MBK, BRS], "bulb": [BLB]}, DIN + BED + ENT, 560)
R("TRL-SRV-MDR-075", "trolley", "trolley_serving_oak", sd, "Modern serving trolley, black steel and smoked oak", "ترولي تقديم مودرن، حديد أسود وبلوط مدخن",
  "smoked-oak trays, black steel frame and castors", "صواني بلوط مدخن، فريم وعجل حديد أسود",
  {"wood": [SMK, WAL, PBK], "legs": [SMK, WAL, PBK], "metal": [BLK, SST], "trim": [BLK, SST]}, DIN + LIV, 1450)
R("CNS-DRW-MDR-120", "console", "console_scandi", sd, "Modern drawer console, smoked oak", "كونسول مودرن بأدراج، بلوط مدخن",
  "smoked-oak top, frame, drawers and legs", "سطح وفريم وأدراج ورجول بلوط مدخن",
  {"top": [SMK, WAL, PBK], "body": [SMK, WAL, PBK], "drawer": [SMK, WAL, PBK], "legs": [SMK, WAL, PBK]}, ENT + LIV, 2400, C(0.5))
# ---------------------------------------------------------------- living
R("STB-RIB-MDR-042", "side_table", "side_ribbed", wl, "Modern ribbed side table, matt white ceramic", "ترابيزة جنب مودرن مضلعة، سيراميك أبيض مطفي",
  "matt white glazed ceramic drum with vertical ribs", "أسطوانة سيراميك أبيض مطفي مزجج بأضلاع طولية",
  {"ceramic": [CER, CON, PBK]}, LIV + BED, 1300)
R("SBD-SLT-MDR-190", "sideboard", "sideboard_slat", wl, "Modern slatted sideboard, black ash and leather pulls", "بوفيه مودرن بشرايح، دردار أسود ومسكات جلد",
  "black-stained ash body and slatted doors, black leather pulls", "جسم وأبواب شرايح دردار مصبوغ أسود، مسكات جلد أسود",
  {"body": [PBK, SMK, WAL], "door": [PBK, SMK, WAL], "handle": [LBK, LTN], "legs": [PBK, SMK]}, LIV + DIN, 6100, C(0.6), vg=["door"])
R("ARM-SLG-MDR-068", "armchair", "chair_sling", wl, "Modern sling chair, black ash and black leather", "كرسي سلينج مودرن، دردار أسود وجلد أسود",
  "black-stained ash frame, black saddle-leather sling", "فريم دردار مصبوغ أسود، قعدة جلد أسود متعلقة",
  {"wood": [PBK, SMK, WAL], "leather": [LBK, LTN, LGR]}, LIV + OFF, 4100, C(0.5), seats=1, seat_h=0.36)
R("CTB-PBL-MDR-120", "coffee_table", "coffee_pebble", wl, "Modern pebble coffee table, black ash", "ترابيزة قهوة مودرن شكل زلطة، دردار أسود",
  "black-stained ash top and base", "سطح وقاعدة دردار مصبوغ أسود",
  {"top": [PBK, SMK, WAL], "base": [PBK, SMK, WAL]}, LIV, 3700, C(0.45))
R("PND-DRM-MDR-060", "pendant", "pendant_drum", wl, "Modern drum pendant, grey linen and black", "نجفة درام مودرن، كتان رمادي وأسود",
  "grey linen drum shade, opal diffuser, matt black fittings", "أباجورة درام كتان رمادي، ناشر أوبال، تجهيزات أسود مطفي",
  {"shade": [CHF, FOG, LIN], "glass": [GOP], "metal": [MBK, CHRM]}, DIN + LIV + BED, 1400)
# ---------------------------------------------------------------- bath / entrance / bedroom
R("MIR-PIL-MDR-050", "mirror", "mirror_pill", bw, "Modern pill mirror, matt black frame", "مراية مودرن شكل كبسولة، فريم أسود مطفي",
  "slim matt black steel frame, 5 mm silvered glass", "فريم حديد رفيع أسود مطفي، زجاج مراية 5 مم",
  {"glass": [MIR], "frame": [MBK, CHRM, SST]}, BTH + ENT + BED, 1100)
R("STL-DRM-MDR-034", "stool", "stool_drum", bw, "Modern drum stool, black stained", "إسكملة درام مودرن، صبغة سودا",
  "solid wood drum stool, black stained and sealed for humidity", "إسكملة خشب مصمت، صبغة سودا ومعزولة للرطوبة",
  {"wood": [PBK, SMK, WAL]}, BTH + BED, 850, seats=1, seat_h=0.45)
R("BEN-SHO-MDR-100", "bench", "bench_shoe", en_, "Modern shoe bench, black ash and grey seat", "بنش جزم مودرن، دردار أسود وقعدة رمادي",
  "black-stained ash frame and shoe shelf, grey seat cushion", "فريم ورف جزم دردار مصبوغ أسود، خدادية قعدة رمادي",
  {"wood": [PBK, SMK, WAL], "cushion": [CHF, FOG, LBK]}, ENT, 1250, C(0.5), seats=2, seat_h=0.45)
R("CNW-FLT-MDR-100", "wall_console", "console_floating", en_, "Modern floating console, white lacquer", "كونسول معلق مودرن، لاكيه أبيض",
  "white lacquered body and drawer front, black steel pull", "جسم ووش درج لاكيه أبيض، مسكة حديد أسود",
  {"body": [PWH, PBK, WAL], "front": [PWH, PBK, WAL], "handle": [MBK, CHRM]}, ENT + LIV + BED, 1350)
R("SHC-TLT-MDR-080", "shoe_cabinet", "shoe_cabinet_tilt", en_, "Modern tilt-out shoe cabinet, greige", "جزامة مودرن بأدراج قلابة، جريج",
  "greige lacquered body and tilt-out fronts, black steel pulls", "جسم ووشوش قلابة لاكيه جريج، مسكات حديد أسود",
  {"body": [GRG, PWH, PBK], "drawer": [GRG, PWH, PBK], "handle": [MBK, CHRM]}, ENT, 1350)
R("CST-TRN-MDR-045", "coat_stand", "coat_stand", en_, "Modern coat stand, black ash and steel", "شماعة واقفة مودرن، دردار أسود وحديد",
  "black-stained ash pole, matt black steel hooks", "عمود دردار مصبوغ أسود، علاقات حديد أسود مطفي",
  {"wood": [PBK, WAL, SMK], "metal": [MBK, CHRM]}, ENT + BED, 690, vg=["wood"])
R("MIR-FLR-MDR-080", "mirror", "mirror_leaner", en_, "Modern leaning floor mirror, black frame", "مراية أرضية مودرن مسنودة، فريم أسود",
  "matt black frame, full-length silvered glass; fix to the wall", "فريم أسود مطفي، زجاج مراية بالطول؛ لازم تتثبت في الحيطة",
  {"frame": [PBK, PWH, WAL], "mirror": [MIR]}, ENT + BED, 1750)
R("WRD-3DR-MDR-150", "wardrobe", "wardrobe_hinged", bd, "Modern three-door wardrobe, white lacquer and black pulls", "دولاب هدوم مودرن 3 ضلف، لاكيه أبيض ومسكات سودا",
  "white satin-lacquered carcass and doors, matt black bar pulls", "جسم وضلف لاكيه أبيض ساتان، مسكات بار أسود مطفي",
  {"body": [PWH, GRG, PCH], "door": [PWH, GRG, PCH, WAL], "handle": [MBK, CHRM]}, BED, 7200, C(0.9), vg=["door"])
R("VNT-2DR-MDR-110", "dressing_table", "dressing_table", bd, "Modern dressing table, walnut and black steel", "تسريحة مودرن، جوز وحديد أسود",
  "walnut body and drawers, black steel pulls and legs", "جسم وأدراج جوز، مسكات ورجول حديد أسود",
  {"body": [WAL, PWH, SMK], "drawer": [WAL, PWH, SMK], "handle": [MBK, BRS], "legs": [BLK, WAL]}, BED, 2700, C(0.7), vg=["legs"])
R("TLP-SPH-MDR-038", "table_lamp", "table_lamp_sphere", bd, "Modern sphere table lamp, black marble and chrome", "أباجورة مودرن كورة، رخام أسود وكروم",
  "black marble sphere base, chrome stem, white linen shade, E27", "قاعدة كورة رخام أسود، ساق كروم، أباجورة كتان أبيض، E27",
  {"base": [SBLK, SWHT, CON], "metal": [CHRM, MBK], "shade": ["MAT-FAB-WHT-066", CHF], "bulb": [BLB]}, BED + LIV, 890)
R("MIR-RND-MDR-080", "mirror", "mirror_round", bd, "Modern round mirror, slim chrome frame", "مراية مدورة مودرن، فريم كروم رفيع",
  "slim polished-chrome frame, 5 mm silvered glass", "فريم كروم لامع رفيع، زجاج مراية 5 مم",
  {"metal": [CHRM, MBK, SST], "glass": [MIR]}, BED + BTH + ENT, 950)
R("PND-CLU-MDR-055", "pendant", "pendant_cluster", do, "Modern globe cluster pendant, chrome and opal", "نجفة عنقود كور مودرن، كروم وأوبال",
  "opal glass globes on polished chrome stems and canopy", "كور زجاج أوبال على سيقان وقاعدة كروم لامع",
  {"metal": [CHRM, MBK], "glass": [GOP], "base": [CHRM, MBK]}, DIN + LIV, 2300)
R("PND-DOM-MDR-045", "pendant", "pendant_dome", do, "Modern dome pendant, matt white", "نجفة قبة مودرن، أبيض مطفي",
  "matt white spun-steel dome, white canopy, E27", "قبة حديد مشكل أبيض مطفي، قاعدة سقف بيضا، E27",
  {"metal": [PWH, MBK, PCH], "base": [PWH, MBK], "bulb": [BLB]}, DIN + OFF, 850)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "29-modern-refinish", "items": items}, open(os.path.join(HERE, "batch_29_modern_refinish.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
