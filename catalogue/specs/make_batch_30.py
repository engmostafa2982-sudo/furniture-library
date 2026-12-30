"""Writes batch_30_modern_new.json: 40 modern pieces from 32 new builders (tools/procedural/modern_b30.py)
for the types the modern style was thinnest in; eight are second sizes or finishes of those builders.
Run: python3 -I catalogue/specs/make_batch_30.py. All prices are estimates (price_est)."""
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

def N(code, typ, fn, en, ar, spec_en, spec_ar, slots, rooms, price, params=None, clr=None, seats=None, seat_h=None, vg=None):
    proc(code, typ, SEC[typ], en, ar, fn, params or {}, slots, {k: v[0] for k, v in slots.items()}, MOD, rooms, TIER(price), price,
         spec_en + ", {dims}.", spec_ar + "، {dims}.", clr=clr, vgrain=vg, mod="modern_b30", fam="MOD", seats=seats, seat_h=seat_h)

# ---------------------------------------------------------------- seating
N("DCH-CNT-MDR-050", "dining_chair", "chair_cantilever", "Cantilever dining chair, chrome tube, grey upholstery", "كرسي سفرة كانتيليفر، مواسير كروم وتنجيد رمادي",
  "Cantilever dining chair: one continuous chromed steel tube per side forming skid, front, seat support and back post, with an upholstered seat pad and back pad in grey woven fabric",
  "كرسي سفرة كانتيليفر: ماسورة كروم واحدة متصلة في كل جنب بتعمل الأرضية والقدام والقعدة والضهر، بخدادية قعدة وضهر منجدين قماش رمادي", {"metal": [CHRM, MBK], "fabric": [CHF, FOG, LBK]}, DIN + OFF, 1450, clr=C(0.6, 0.3), seats=1, seat_h=0.46)
N("DCH-CNL-MDR-050", "dining_chair", "chair_cantilever", "Cantilever dining chair, black frame, black leather", "كرسي سفرة كانتيليفر، فريم أسود وجلد أسود",
  "Cantilever dining chair in matt black steel tube with seat and back pads in black leather",
  "كرسي سفرة كانتيليفر مواسير حديد أسود مطفي بخدادية قعدة وضهر جلد أسود", {"metal": [MBK, CHRM], "fabric": [LBK, LGR, LTN]}, DIN + OFF, 1750, clr=C(0.6, 0.3), seats=1, seat_h=0.46)
N("DCH-PLY-MDR-050", "dining_chair", "chair_ply_shell", "Moulded plywood shell chair, black legs", "كرسي قشرة أبلكاش مشكل، رجول سودا",
  "Dining chair: one-piece moulded walnut-veneer plywood seat and back on four slim black steel legs with a welded under-frame",
  "كرسي سفرة: قعدة وضهر قطعة واحدة أبلكاش مشكل بقشرة جوز، على 4 رجول حديد أسود رفيعة بشاسيه ملحوم", {"wood": [WAL, SMK, PBK, PWH], "metal": [MBK, CHRM]}, DIN + OFF, 1150, clr=C(0.6, 0.3), seats=1, seat_h=0.45)
N("DCH-PLW-MDR-050", "dining_chair", "chair_ply_shell", "Moulded shell chair, white lacquer, chrome legs", "كرسي قشرة مشكلة، لاكيه أبيض ورجول كروم",
  "Dining chair: one-piece moulded plywood seat and back in white satin lacquer on four slim chromed steel legs",
  "كرسي سفرة: قعدة وضهر قطعة واحدة أبلكاش مشكل لاكيه أبيض ساتان، على 4 رجول كروم رفيعة", {"wood": [PWH, PBK, GRG], "metal": [CHRM, MBK]}, DIN + OFF, 1150, clr=C(0.6, 0.3), seats=1, seat_h=0.45)
N("STL-TRI-MDR-036", "stool", "stool_tri_steel", "Three-leg steel stool, leather pad", "إسكملة حديد 3 رجول، قعدة جلد",
  "Low stool: three splayed black steel rod legs with a ring stretcher under a round black leather seat pad",
  "إسكملة واطية: 3 رجول سيخ حديد أسود مفتوحة بحلقة ربط، تحت قعدة مدورة جلد أسود", {"metal": [MBK, CHRM, BRS], "leather": [LBK, LTN, LGR]}, LIV + BED + OFF, 650, seats=1, seat_h=0.46)
N("STL-ARC-MDR-042", "stool", "stool_block_arch", "Arched block stool, black oak", "إسكملة بلوك بقوس، بلوط أسود",
  "Stool / side table: a solid block cut through by a deep round-headed arch, black-stained oak",
  "إسكملة أو ترابيزة جنب: بلوك مصمت مخرم بقوس عميق، بلوط مصبوغ أسود", {"wood": [PBK, SMK, WAL, CON]}, LIV + BED + ENT, 980, seats=1, seat_h=0.45)
N("POF-BLK-MDR-110", "ottoman", "ottoman_block", "Tailored ottoman on a recessed plinth, grey", "أوتومان منجد على قاعدة داخلة، رمادي",
  "Ottoman: a tailored upholstered block with welted edges in grey woven fabric, floating on a recessed black plinth",
  "أوتومان: بلوك منجد بكرانيش قماش رمادي، طاير على قاعدة سودا داخلة لجوه", {"fabric": [CHF, FOG, BCL, LBK], "base": [PBK, SMK]}, LIV + BED, 2400, clr=C(0.4))
# ---------------------------------------------------------------- lighting
N("WSC-HLO-MDR-030", "wall_light", "wall_light_halo", "Halo disc wall light, matt black", "أبليك ديسك بهالة نور، أسود مطفي",
  "Wall light: a flat 30 cm metal disc stood off the wall on a hidden drum, washing a halo of LED light (2700 K) on the wall behind",
  "أبليك: ديسك معدن 30 سم بعيد عن الحيطة على أسطوانة مخفية، بيعمل هالة نور LED (2700 كلفن) على الحيطة اللي وراه", {"metal": [MBK, PWH, BRS], "glass": [GOP]}, LIV + BED + ENT, 690)
N("WSC-HLB-MDR-022", "wall_light", "wall_light_halo", "Small halo wall light, brushed brass", "أبليك هالة صغير، نحاس مطفي",
  "Wall light: a 22 cm brushed-brass disc on a hidden drum, LED halo (2700 K)",
  "أبليك: ديسك نحاس مطفي 22 سم على أسطوانة مخفية، هالة نور LED (2700 كلفن)", {"metal": [BRS, MBK, CHRM], "glass": [GOP]}, BED + ENT + BTH, 520, params={"Dm": 0.22, "depth": 0.05})
N("WSC-TUB-MDR-060", "wall_light", "wall_light_tube", "Linear opal tube wall light, chrome", "أبليك أنبوبة أوبال طولية، كروم",
  "Wall light: a horizontal 60 cm opal tube held in chrome end caps on short arms from a slim backplate, LED",
  "أبليك: أنبوبة أوبال أفقية 60 سم ماسكاها نهايات كروم على دراعات قصيرة من قاعدة رفيعة، LED", {"metal": [CHRM, MBK, BRS], "glass": [GOP]}, BTH + BED + LIV, 780)
N("CLG-RNG-MDR-060", "ceiling_light", "ceiling_ring_flush", "Slim ring ceiling light, white", "نجفة سقف حلقة رفيعة، أبيض",
  "Ceiling light: a slim 60 cm aluminium ring with an opal LED diffuser, held off the ceiling on three fine rods",
  "نجفة سقف: حلقة ألومنيوم رفيعة 60 سم بناشر LED أوبال، بعيدة عن السقف على 3 أسياخ رفيعة", {"metal": [PWH, MBK, BRS], "glass": [GOP]}, LIV + BED + OFF, 1150)
N("CLG-RNG-MDR-090", "ceiling_light", "ceiling_ring_flush", "Large ring ceiling light, black", "نجفة سقف حلقة كبيرة، أسود",
  "Ceiling light: a 90 cm matt black aluminium ring with an opal LED diffuser on three rods",
  "نجفة سقف: حلقة ألومنيوم أسود مطفي 90 سم بناشر LED أوبال على 3 أسياخ", {"metal": [MBK, PWH], "glass": [GOP]}, LIV + DIN + DIN, 1650, params={"Dm": 0.90})
N("CLG-SQR-MDR-045", "ceiling_light", "ceiling_square_flush", "Square flush ceiling light, white", "نجفة سقف مربعة لازقة، أبيض",
  "Ceiling light: a shallow square tray with softened corners and a flush opal LED diffuser, stepped off the ceiling on a smaller neck",
  "نجفة سقف: صينية مربعة قليلة العمق بأركان مدورة وناشر LED أوبال لازق، بعيدة عن السقف برقبة أصغر", {"metal": [PWH, MBK, PCH], "glass": [GOP]}, OFF + ENT + BED, 750)
N("PND-RNG-MDR-080", "chandelier", "chandelier_rings", "Two-ring LED chandelier, brushed brass", "نجفة حلقتين LED، نحاس مطفي",
  "Chandelier: two concentric slim LED rings (80 and 55 cm) hung at different heights on fine wires from a round canopy; drop cut on site",
  "نجفة: حلقتين LED رفيعين متداخلين (80 و55 سم) متعلقين على ارتفاعات مختلفة بأسلاك رفيعة من قاعدة سقف مدورة؛ الطول بيتظبط في الموقع", {"metal": [BRS, MBK, CHRM], "glass": [GOP], "base": [BRS, MBK, CHRM]}, DIN + LIV, 3400)
N("LNT-CUB-MDR-026", "lantern", "lantern_cube", "Cube lantern, black steel and glass", "فانوس مكعب، حديد أسود وزجاج",
  "Lantern: a black steel square-section frame with clear glass panes and a flat loop handle, with a pillar candle",
  "فانوس: فريم حديد أسود مربع بألواح زجاج شفاف ومسكة حلقة مسطحة، وجواه شمعة عمود", {"metal": [MBK, BRS, SST], "glass": [CLR], "wax": [WAX]}, LIV + ENT + DIN, 420)
# ---------------------------------------------------------------- decor
N("BWL-LOW-MDR-046", "bowl", "bowl_wide_low", "Wide low stone bowl, black marble", "طبق حجر واسع واطي، رخام أسود",
  "Centrepiece bowl turned from solid black marble, wide and shallow with a flat foot ring and squared rim",
  "طبق سنتر مخروط من رخام أسود مصمت، واسع وقليل العمق بقاعدة مسطحة وحرف مربع", {"stone": [SBLK, SWHT, TRV, CON]}, LIV + DIN + ENT, 890)
N("BWL-FTD-MDR-032", "bowl", "bowl_footed_steel", "Footed steel bowl, polished stainless", "طبق بقاعدة، ستانلس لامع",
  "Footed bowl: a spun polished-stainless hemisphere on a slim stem and round foot",
  "طبق بقاعدة: نص كورة ستانلس لامع مشكل على ساق رفيعة وقاعدة مدورة", {"metal": [SST, MBK, BRS]}, DIN + LIV, 380)
N("SCU-RNG-MDR-040", "sculpture", "sculpture_ring_block", "Ring on block sculpture, black steel and white marble", "مجسم حلقة على بلوك، حديد أسود ورخام أبيض",
  "Table sculpture: a heavy flat black steel ring stood upright in a slot in a white marble block",
  "مجسم ديكور: حلقة حديد أسود تقيلة مسطحة واقفة في شق في بلوك رخام أبيض", {"metal": [MBK, BRS, SST], "stone": [SWHT, SBLK, TRV]}, LIV + OFF + ENT, 650)
N("SCU-ARC-MDR-040", "sculpture", "sculpture_arcs", "Interlocking arcs sculpture, brass", "مجسم قوسين متداخلين، نحاس",
  "Table sculpture: two flat brushed-brass arcs of different radii, one inside the other, on a thin black base",
  "مجسم ديكور: قوسين نحاس مطفي مسطحين بقطرين مختلفين، واحد جوه التاني، على قاعدة سودا رفيعة", {"metal": [BRS, MBK, SST], "base": [MBK, SBLK]}, LIV + OFF, 590)
N("CDL-COL-MDR-031", "candle_holder", "candle_columns", "Three column candle holders, black steel", "3 شمعدانات عمود، حديد أسود",
  "Three solid black steel cylinders of graduated height, each holding a pillar candle",
  "3 أسطوانات حديد أسود مصمت بارتفاعات متدرجة، كل واحدة شايلة شمعة عمود", {"metal": [MBK, BRS, SST], "wax": [WAX]}, LIV + DIN + DIN, 360)
N("CLK-BAR-MDR-040", "clock", "clock_bar", "Minimal bar-index wall clock, white and black", "ساعة حيطة مينيمال بعلامات، أبيض وأسود",
  "Wall clock: a white face with twelve slim black bar indices, two flat black hands and a thin black bezel, silent movement",
  "ساعة حيطة: وش أبيض بـ12 علامة رفيعة سودا وعقربين مسطحين سود وإطار أسود رفيع، ماكينة صامتة", {"face": [PWH, PBK, WAL], "metal": [MBK, BRS]}, LIV + OFF + DIN, 290)
N("CLK-BAR-MDR-060", "clock", "clock_bar", "Large bar-index wall clock, black and brass", "ساعة حيطة كبيرة بعلامات، أسود ونحاس",
  "Wall clock, 60 cm: black face with brushed-brass indices, hands and bezel, silent movement",
  "ساعة حيطة 60 سم: وش أسود بعلامات وعقارب وإطار نحاس مطفي، ماكينة صامتة", {"face": [PBK, PWH], "metal": [BRS, MBK]}, LIV + DIN, 480, params={"Dm": 0.60})
N("TRY-RIM-MDR-050", "tray", "tray_rect_rim", "Rectangular tray, black steel and marble", "صينية مستطيلة، حديد أسود ورخام",
  "Serving tray with a folded matt black steel rim and rounded corners, inset white marble base",
  "صينية تقديم بحرف حديد أسود مطفي مطوي وأركان مدورة، وقاعدة رخام أبيض", {"metal": [MBK, BRS, SST], "base": [SWHT, SBLK, LBK]}, LIV + DIN, 420)
N("HKR-DOT-MDR-060", "coat_hook", "hooks_dots", "Five round wall knobs, matt black", "5 علاقات حيطة مدورة، أسود مطفي",
  "Wall hooks: five round solid knobs on short stems, each on its own round backplate, 60 cm run",
  "علاقات حيطة: 5 زراير مدورة مصمتة على سيقان قصيرة، كل واحدة على قاعدة مدورة، على طول 60 سم", {"metal": [MBK, BRS, CHRM]}, ENT + BED + BTH, 260)
N("PED-CUB-MDR-040", "pedestal", "plinth_cube", "Display plinth, white with black marble top", "قاعدة عرض، أبيض بسطح رخام أسود",
  "Display plinth: a square white lacquered column with a recessed shadow-gap toe and a black marble top slab",
  "قاعدة عرض: عمود مربع لاكيه أبيض بقاعدة داخلة وسطح رخام أسود", {"body": [PWH, PBK, CON], "top": [SBLK, SWHT, TRV]}, LIV + ENT, 1350)
# ---------------------------------------------------------------- storage
N("DRS-GRV-MDR-140", "dresser", "dresser_grooved", "Six-drawer dresser, routed finger grooves, white", "دريسر 6 أدراج بمسكات محفورة، أبيض",
  "Low chest of six drawers in white satin lacquer with a routed finger groove along each front (no handles), on a recessed black plinth",
  "دريسر واطي 6 أدراج لاكيه أبيض ساتان بمسكة محفورة على حرف كل درج (من غير مقابض)، على قاعدة سودا داخلة", {"body": [PWH, GRG, PCH], "drawer": [PWH, GRG, WAL], "legs": [PBK, SMK]}, BED, 4300, clr=C(0.8))
N("DRS-GRV-MDR-180", "dresser", "dresser_grooved", "Nine-drawer wide dresser, walnut", "دريسر عريض 9 أدراج، جوز",
  "Wide chest of nine drawers in walnut with routed finger grooves, on a recessed black plinth",
  "دريسر عريض 9 أدراج جوز بمسكات محفورة، على قاعدة سودا داخلة", {"body": [WAL, SMK, PWH], "drawer": [WAL, SMK, PWH], "legs": [PBK]}, BED, 5900, params={"W": 1.80, "n_col": 3}, clr=C(0.8))
N("DRS-TLL-MDR-080", "dresser", "dresser_tall_chest", "Tall five-drawer chest, charcoal", "شيفونيرة 5 أدراج، فحمي",
  "Tall chest of five drawers in charcoal lacquer, each front bevelled along one edge as a finger pull, on slim tapered walnut legs",
  "شيفونيرة 5 أدراج لاكيه فحمي، كل درج مشطوف من جنب كمسكة، على رجول جوز رفيعة مسلوبة", {"body": [PCH, PWH, WAL], "drawer": [PCH, PWH, WAL], "legs": [WAL, PBK]}, BED, 3900, clr=C(0.7))
N("CAB-VTR-MDR-090", "display_cabinet", "vitrine_steel", "Steel and glass vitrine, black", "فاترينة حديد وزجاج، أسود",
  "Display cabinet: slim black steel square-tube frame, clear glass sides, back, top and doors, two glass shelves and a walnut base drawer. Fix to the wall",
  "فاترينة: فريم مواسير حديد أسود رفيعة، جوانب وضهر وسقف وأبواب زجاج شفاف، رفين زجاج ودرج تحت جوز. لازم تتثبت في الحيطة", {"metal": [MBK, BRS], "glass": [CLR, BRZ], "wood": [WAL, SMK, PBK]}, LIV + DIN, 6400, clr=C(0.7))
N("CAB-REE-MDR-100", "cabinet", "cabinet_reeded", "Reeded two-door cabinet, black", "دولاب بابين مضلع، أسود",
  "Cabinet: two doors faced in close vertical reeds, black satin lacquer, inner shelves, on a slim black steel base frame",
  "دولاب: بابين عليهم أضلاع طولية قريبة، لاكيه أسود ساتان، أرفف جوه، على شاسيه حديد أسود رفيع", {"body": [PBK, PWH, WAL], "door": [PBK, PWH, WAL, SMK], "legs": [MBK, BRS]}, LIV + DIN + BED, 4600, clr=C(0.7))
N("CHT-FLS-MDR-120", "blanket_chest", "chest_flush", "Flush lacquered blanket chest, greige", "صندوق بطاطين لاكيه، جريج",
  "Blanket chest: a plain greige-lacquered box with a lift-up lid on soft-close stays, a crisp shadow gap and a recessed finger pull, on a recessed plinth",
  "صندوق بطاطين: صندوق لاكيه جريج بغطا بيترفع على مفصلات هادية، وفاصل ضل ومسكة محفورة، على قاعدة داخلة", {"body": [GRG, PWH, PBK, WAL], "lid": [GRG, PWH, PBK, WAL]}, BED, 2600, clr=C(0.6))
N("STB-TRX-MDR-060", "tray_table", "tray_table_x", "X-stand tray table, brass tray, black frame", "ترابيزة صينية على حامل X، صينية نحاس وفريم أسود",
  "Tray table: a round 60 cm brushed-brass tray with a raised rim, lifting off a folding X-stand of flat black steel bars",
  "ترابيزة صينية: صينية نحاس مطفي مدورة 60 سم بحرف مرفوع، بتتشال من على حامل X بيتطبق من شرايح حديد أسود", {"metal": [BRS, SST, MBK], "frame": [MBK, BRS]}, LIV + BED, 1350)
N("BKC-GRD-MDR-120", "bookcase", "bookcase_grid", "Steel grid bookcase, black and walnut", "مكتبة شبكة حديد، أسود وجوز",
  "Open bookcase: a black steel grid of square-tube uprights and rails with walnut shelves dropped into each bay and three bays backed by steel panels. Fix to the wall",
  "مكتبة مفتوحة: شبكة حديد أسود من قوايم وعوارض مربعة، وأرفف جوز في كل خانة، و3 خانات بضهر صاج. لازم تتثبت في الحيطة", {"metal": [MBK, BRS], "wood": [WAL, SMK, PWH]}, LIV + OFF, 4200, clr=C(0.6))
N("BKC-GRD-MDR-080", "bookcase", "bookcase_grid", "Narrow steel grid bookcase, black and smoked oak", "مكتبة شبكة حديد ضيقة، أسود وبلوط مدخن",
  "Narrow open bookcase, two bays wide: black steel grid with smoked-oak shelves. Fix to the wall",
  "مكتبة مفتوحة ضيقة بعمودين: شبكة حديد أسود بأرفف بلوط مدخن. لازم تتثبت في الحيطة", {"metal": [MBK, BRS], "wood": [SMK, WAL, PWH]}, OFF + BED, 2900, params={"W": 0.80, "cols": 2}, clr=C(0.6))
N("BKC-STG-MDR-160", "bookcase", "bookcase_stagger", "Staggered bookcase, white lacquer and oak", "مكتبة بفواصل متبادلة، لاكيه أبيض وبلوط",
  "Bookcase: thick white-lacquered shelves between slim smoked-oak dividers that step left and right from shelf to shelf like brickwork. Fix to the wall",
  "مكتبة: أرفف تخينة لاكيه أبيض بين فواصل بلوط مدخن رفيعة بتتبادل يمين وشمال من رف لرف زي رص الطوب. لازم تتثبت في الحيطة", {"wood": [PWH, PBK, WAL], "divider": [SMK, WAL, PBK]}, LIV + OFF, 4400, clr=C(0.6))
N("SHF-FLT-MDR-120", "wall_shelf", "shelves_floating", "Set of three floating shelves, walnut", "طقم 3 أرفف طايرة، جوز",
  "Three thick walnut floating shelves on hidden steel brackets, stepped in length (120, 98 and 77 cm)",
  "3 أرفف جوز تخينة طايرة على كوابيل حديد مخفية، بأطوال متدرجة (120 و98 و77 سم)", {"wood": [WAL, SMK, PWH, PBK]}, LIV + OFF + BED, 950)
N("SCR-SLT-MDR-150", "room_divider", "screen_slat_frame", "Three-panel slatted screen, black steel and walnut", "بارتيشن 3 ضلف بشرايح، حديد أسود وجوز",
  "Room divider: three hinged panels, each a black steel frame filled with vertical walnut slats spaced their own width apart",
  "بارتيشن: 3 ضلف بمفصلات، كل ضلفة فريم حديد أسود مليان شرايح جوز طولية بينها مسافة قد عرضها", {"metal": [MBK, BRS], "wood": [WAL, SMK, PWH]}, LIV + BED + OFF, 3600)
N("HBD-CHN-MDR-190", "headboard", "headboard_channel", "Channel-tufted wall headboard, grey and walnut", "ضهر سرير حيطة بقنوات، رمادي وجوز",
  "Wall-mounted headboard for a 160 to 180 cm bed: an upholstered panel of eight deep vertical channels in grey woven fabric in a slim walnut frame",
  "ضهر سرير بيتركب على الحيطة لسرير 160 لـ180 سم: لوح منجد من 8 قنوات طولية عميقة قماش رمادي في فريم جوز رفيع", {"fabric": [CHF, FOG, BCL, VGR], "wood": [WAL, SMK, PBK]}, BED, 3900)
N("VNT-SLD-MDR-100", "dressing_table", "dressing_floating", "Sled-leg dressing table, white and black steel", "تسريحة برجول زحافة، أبيض وحديد أسود",
  "Dressing table: a slim white-lacquered top with one shallow drawer (routed pull), on a bent black steel sled frame at each end",
  "تسريحة: سطح رفيع لاكيه أبيض بدرج واحد قليل العمق (مسكة محفورة)، على فريم حديد أسود متني على شكل زحافة في كل جنب", {"body": [PWH, PBK, WAL], "drawer": [PWH, PBK, WAL], "metal": [MBK, BRS, CHRM]}, BED, 2400, clr=C(0.7))
N("MIR-BKL-MDR-070", "mirror", "mirror_backlit", "Backlit frameless mirror, rounded rectangle", "مراية من غير فريم بإضاءة خلفية، مستطيلة بأركان مدورة",
  "Wall mirror: a frameless rounded-rectangle 5 mm silvered glass on a hidden box that throws an LED halo (2700 K) onto the wall",
  "مراية حيطة: زجاج مراية 5 مم من غير فريم مستطيل بأركان مدورة، على صندوق مخفي بيعمل هالة نور LED (2700 كلفن) على الحيطة", {"glass": [MIR], "metal": [PWH, MBK]}, BTH + BED + ENT, 1650)

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "30-modern-new", "items": items}, open(os.path.join(HERE, "batch_30_modern_new.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
