"""Writes batch_25_modern_gaps.json: 40 modern pieces for the room slots the modern site style
was short of (see catalogue/SITE_STYLE_GAPS.md and room_kits.json): living cushions, throws,
wall lights and mirrors; majlis cushions, incense burner and coffee service; entrance shoe
storage, coat rail, wall joinery, umbrella stand and catch-all; dining serving trolley;
bathroom shattaf, bath spout, hooks, hamper, counter set and lighting; kids' nightstand,
rugs and cushions; desk accessories. Run: python3 -I catalogue/specs/make_batch_25.py
Most builders are new (tools/procedural/modern_b25.py); a few reuse earlier builders at a new
size and finish (floor cushion, masnad, rugs, niche). All prices are estimates (price_est)."""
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
         clr=None, vgrain=None, mod="modern_b25", fam="MOD"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr or C(), "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})


# ================================================================== LIVING
proc("CUS-TRI-MOD-050", "throw_cushion", "textiles", "Sofa cushion trio: piped boucle square, linen square and leather-look lumbar",
     "طقم 3 مخدات كنبة: مربعة بوكليه بحواف، مربعة كتان، ومخدة ضهر طويلة", "cushion_trio", {},
     {"cushion": [BCL, OAT, STN, VGR], "fabric": [CHF, STN, OAT, LIN, FOG], "accent": [LTN, CHF, BLKF, LCAR, MUS]},
     {"cushion": BCL, "fabric": CHF, "accent": LTN}, MOD + WRM, ["living", "majlis"], "mid", 540,
     "Three feather-and-fibre cushions with zipped removable covers: a 50 cm boucle square with self piping, a 45 cm charcoal linen-look knife-edge square and a 60 x 30 cm lumbar in tan, styled on a sofa corner, {dims}.",
     "3 مخدات حشو ريش وفايبر بكفرات بسوستة تتشال: مربعة 50 سم بوكليه بحواف من نفس القماش، ومربعة 45 سم كتان فحمي، ومخدة ضهر 60 × 30 سم لون جملي، متنسقين على ركن كنبة، {dims}.")
proc("CUS-VEL-MOD-050", "throw_cushion", "textiles", "Pair of piped velvet box cushions, 50 cm",
     "جوز مخدات قطيفة بحواف وجنب، 50 سم", "cushion_pair_piped", {},
     {"fabric": [VGR, VSLT, VTAU, VIVR, VBK, VCGN], "accent": [VBK, VGR, VTAU, VIVR, VCGN]},
     {"fabric": VSLT, "accent": VGR}, MOD, ["living", "master_bedroom"], "mid", 460,
     "Two 50 x 50 cm box-edge cushions in slate velvet-look microfibre with contrast grey piping on both seams, fibre-wrapped foam insert, {dims}.",
     "مخدتين 50 × 50 سم بجنب، قطيفة مايكروفايبر رمادي أزرق، بحواف رمادي مختلفة على الخياطتين، حشو فوم ملفوف فايبر، {dims}.")
proc("THR-WAF-MOD-050", "throw", "textiles", "Cotton waffle throw, folded, 130 x 170 cm",
     "ثروه قطن وافل متطبق، 130 × 170 سم", "throw_plain", {},
     {"fabric": [WAF, CHF, STN, OAT, FOG]}, {"fabric": STN}, MOD + SCN, ["living", "master_bedroom"], "budget", 290,
     "Stone-grey cotton waffle-weave throw, 130 x 170 cm, with a plain stitched hem and no fringe, shown folded in eight, {dims}.",
     "ثروه قطن نسجة وافل رمادي حجري، 130 × 170 سم، بحاشية مخيطة سادة من غير شراشيب، متطبق 8 طيات، {dims}.")
proc("WSC-CYL-MOD-016", "wall_sconce", "lighting", "Up-down cylinder wall light, black, 16 cm",
     "أبليك أسطواني إضاءة لفوق ولتحت، أسود، 16 سم", "sconce_cylinder", {},
     {"metal": [MBK, BLK, BRS, SST, PWH], "glass": [GOP]}, {"metal": MBK, "glass": GOP}, MOD, ["living", "majlis", "dining", "entrance"], "mid", 380,
     "Aluminium cylinder wall light throwing light up and down the wall through two recessed opal lenses, 2 x 6 W LED 2700 K, on a round back plate. Fix at about 1.8 m, {dims}.",
     "أبليك أسطوانة ألومنيوم بيرمي النور لفوق ولتحت على الحيطة من عدستين أوبال غاطسين، 2 × 6 وات ليد 2700 كلفن، على قاعدة مدورة. يتركب على ارتفاع 1.8 م تقريباً، {dims}.")
proc("WSC-GLB-MOD-022", "wall_sconce", "lighting", "Wall light with opal globe on a slim arm",
     "أبليك كرة أوبال على دراع رفيع", "sconce_globe_arm", {},
     {"metal": [BLK, BRS, SST], "glass": [GOP]}, {"metal": BRS, "glass": GOP}, MOD + WRM, ["living", "majlis", "master_bedroom", "dining"], "mid", 560,
     "Satin-brass wall light: round back plate, a slim 22 cm arm turning down to a cup holding a 15 cm opal globe, E14 LED 4 W, {dims}.",
     "أبليك نحاس ساتان: قاعدة مدورة ودراع رفيع 22 سم بينزل لكاس شايل كرة أوبال 15 سم، لمبة ليد E14 بقوة 4 وات، {dims}.")
proc("TRK-SPT-MOD-200", "track_light", "lighting", "Surface track with four adjustable spots, black, 2 m",
     "تراك سقف ظاهر بأربع سبوتات متحركة، أسود، 2 م", "track_light", {"L": 2.0, "n": 4},
     {"metal": [MBK, BLK, PWH, SST]}, {"metal": MBK}, MOD, ["living", "dining", "home_office", "entrance"], "mid", 1250,
     "Single-circuit surface track in black aluminium with four aimable cylinder spots, 4 x 10 W LED, 36 degree beam, CRI 90, {dims}.",
     "تراك ألومنيوم أسود ظاهر دايرة واحدة، بأربع سبوتات أسطوانية بتتوجه، 4 × 10 وات ليد، زاوية 36 درجة، CRI 90، {dims}.")
proc("MIR-RCT-MOD-120", "mirror", "decor", "Rounded-corner wall mirror, slim black frame, 80 x 120 cm",
     "مراية حيطة بزوايا مدورة، برواز أسود رفيع، 80 × 120 سم", "mirror_rounded", {"W": 0.80, "H": 1.20},
     {"frame": [MBK, BLK, BRS, SST, SMK], "glass": [MIR]}, {"frame": MBK, "glass": MIR}, MOD, ["living", "entrance", "master_bedroom"], "mid", 980,
     "5 mm silver mirror with 12 cm corner radii in a 12 mm powder-coated steel frame, hung portrait or landscape on a French cleat, {dims}.",
     "مراية فضي 5 مم بزوايا مدورة نص قطرها 12 سم في برواز صاج مدهون 12 مم، تتعلق طولي أو عرضي على علاقة فرنساوي، {dims}.")
proc("MIR-RND-MOD-100", "mirror", "decor", "Round mirror in a solid smoked-oak frame, 100 cm",
     "مراية مدورة في برواز بلوط مدخن مصمت، 100 سم", "mirror_round_wood", {"Dm": 1.00},
     {"frame": [SMK, OAK, WAL, PBK], "glass": [MIR]}, {"frame": SMK, "glass": MIR}, MOD + WRM, ["living", "dining", "entrance"], "premium", 1650,
     "Large round mirror, 5 mm silver glass in a 60 mm solid smoked-oak frame with a softly rounded face, {dims}.",
     "مراية مدورة كبيرة، زجاج فضي 5 مم في برواز بلوط مدخن مصمت عرضه 60 مم ووشه مدور بنعومة، {dims}.", vgrain=["frame"])

# ================================================================== MAJLIS
proc("CUS-FLR-MOD-070", "floor_cushion", "textiles", "Square floor cushion, boucle, 70 cm",
     "مخدة أرضية مربعة، بوكليه، 70 سم", "floor_cushion", {"S": 0.70, "T": 0.18},
     {"fabric": [BCL, CHF, STN, OAT, LGR]}, {"fabric": BCL}, MOD + WRM, ["majlis", "living"], "mid", 560,
     "Square box floor cushion, 70 x 70 cm, high-density foam wrapped in fibre, ivory boucle cover with a zip, {dims}.",
     "مخدة أرضية مربعة بجنب، 70 × 70 سم، فوم عالي الكثافة ملفوف فايبر، كفر بوكليه أوف وايت بسوستة، {dims}.", mod="arabic", fam="MOD")
proc("CUS-MSN-MOD-060", "floor_cushion", "textiles", "Masnad armrest wedges, charcoal, pair",
     "جوز مساند ركنة، فحمي", "masnad", {},
     {"fabric": [CHF, STN, LBK, OAT, VGR]}, {"fabric": CHF}, MOD, ["majlis", "living"], "mid", 820,
     "Pair of firm majlis armrests (masnad) in plain charcoal wool-look fabric, for floor seating, {dims}.",
     "جوز مساند مجلس جامدين بقماش صوف فحمي سادة، للقعدة الأرضية، {dims}.", mod="arabic_family")
proc("DEC-BLK-MOD-018", "incense_burner", "decor", "Block incense burner, cast concrete with brass bowl and lid",
     "مبخرة مكعب، خرسانة مصبوبة بطاسة وغطا نحاس", "mabkhara_block", {},
     {"body": [CON, SLDS, SLDW, SMK], "metal": [BRS, MBK, SST]}, {"body": CON, "metal": BRS}, MOD, ["majlis", "living", "entrance"], "mid", 420,
     "Cast-concrete block on a recessed foot with a spun-brass charcoal bowl set into the top and a domed brass lid, felt pads underneath, {dims}.",
     "مكعب خرسانة مصبوبة على رجل داخلة لجوه، طاسة فحم نحاس مسحوب غاطسة في الوش، وغطا نحاس مقبب، وتحتها لباد، {dims}.")
proc("TRY-SRV-MOD-045", "tray", "decor", "Serving tray, smoked oak with black loop handles, 45 cm",
     "صينية تقديم، بلوط مدخن بمقابض حلقة سودا، 45 سم", "tray_serving", {},
     {"wood": [SMK, OAK, WAL], "metal": [MBK, BRS, SST]}, {"wood": SMK, "metal": MBK}, MOD, ["majlis", "living", "dining"], "mid", 360,
     "Solid smoked-oak serving tray, 45 x 30 cm, with a low rim and steel loop handles, food-safe oil finish, {dims}.",
     "صينية تقديم بلوط مدخن مصمت، 45 × 30 سم، بحافة واطية ومقابض حلقة صاج، تشطيب زيت آمن للأكل، {dims}.")
proc("CFS-THS-MOD-034", "coffee_pot", "decor", "Arabic coffee service: matte black flask with four finjan cups on a round tray",
     "طقم قهوة عربي: ترمس أسود مطفي و4 فناجين على صينية مدورة", "thermos_set", {},
     {"metal": [MBK, SST, BRS], "ceramic": [CER, SLDS, SLDN], "tray": [SMK, OAK, MBK]}, {"metal": MBK, "ceramic": CER, "tray": SMK},
     MOD, ["majlis", "living"], "mid", 480,
     "Double-wall stainless vacuum flask (1 L) in matte black with a push-button lid, four white porcelain finjan cups and a 34 cm smoked-oak tray, {dims}.",
     "ترمس ستانلس دبل جدار (1 لتر) أسود مطفي بغطا زرار، و4 فناجين بورسلين أبيض، وصينية بلوط مدخن 34 سم، {dims}.")

# ================================================================== BEDROOM
proc("CUS-BED-MOD-065", "throw_cushion", "textiles", "Bed cushion trio: two 65 cm shams and a lumbar",
     "طقم مخدات سرير: اتنين 65 سم ومخدة طويلة", "cushion_trio", {"S": 0.65, "s2": 0.60, "lw": 0.70, "lh": 0.35},
     {"cushion": [STN, FOG, OAT, VGR], "fabric": [OAT, LIN, STN, FOG], "accent": [CHF, VSLT, VTAU, BLKF]},
     {"cushion": FOG, "fabric": OAT, "accent": CHF}, MOD, ["master_bedroom"], "mid", 620,
     "Bed styling set: a piped 65 cm square in fog grey, a 60 cm oat knife-edge square and a 70 x 35 cm charcoal lumbar, removable covers, {dims}.",
     "طقم تنسيق سرير: مربعة 65 سم بحواف رمادي فاتح، ومربعة 60 سم شوفاني، ومخدة 70 × 35 سم فحمي، كفرات بتتشال، {dims}.")
proc("THR-WOL-MOD-060", "throw", "textiles", "Wool bed throw, charcoal, 140 x 220 cm (folded)",
     "ثروه سرير صوف فحمي، 140 × 220 سم (متطبق)", "throw_plain", {"W": 0.60, "D": 0.40, "n": 5, "t": 0.022},
     {"fabric": [CHF, STN, OAT, FOG, FELC]}, {"fabric": CHF}, MOD, ["master_bedroom", "living"], "mid", 640,
     "Soft lambswool-blend throw for the foot of the bed, 140 x 220 cm, charcoal, plain stitched hem, shown folded, {dims}.",
     "ثروه خليط صوف ناعم لآخر السرير، 140 × 220 سم، فحمي، بحاشية مخيطة سادة، متطبق، {dims}.")

# ================================================================== KIDS
proc("NST-RND-MOD-040", "nightstand", "furniture", "Child's bedside with open niche and drawer, rounded corners",
     "كومودينو أطفال بفتحة مفتوحة ودرج، زوايا مدورة", "nightstand_kid_round", {},
     {"body": [PWH, PSG, PSK, GRG], "drawer": [OAK, PWH, PSG], "base": [OAK, PWH]}, {"body": PWH, "drawer": OAK, "base": OAK},
     MOD + SCN, KIDS, "mid", 690,
     "Child's bedside in white lacquered MDF with 50 mm rounded corners, an open niche for a lamp and books over an oak-veneer drawer with a finger hole (no handles to bump into), on a recessed oak plinth, {dims}.",
     "كومودينو أطفال MDF دهان أبيض بزوايا مدورة 50 مم، فيه فتحة مفتوحة للأباجورة والكتب فوق درج قشرة بلوط بفتحة صباع (من غير مقابض يتخبطوا فيها)، على قاعدة بلوط داخلة لجوه، {dims}.", clr=C(0.4))
proc("RUG-RND-MOD-160", "rug", "textiles", "Round herringbone wool rug, grey, 160 cm",
     "سجادة مدورة صوف هيرينج بون، رمادي، 160 سم", "rug_round", {"Dm": 1.60},
     {"fabric": [RHRB, RWG2, RSCN]}, {"fabric": RHRB}, MOD + SCN, KIDS + ["living", "master_bedroom"], "mid", 1350,
     "Round flat-weave wool rug, 160 cm diameter, grey and ivory herringbone, non-slip underlay recommended, {dims}.",
     "سجادة مدورة نسجة مسطحة صوف، قطرها 160 سم، هيرينج بون رمادي وأوف وايت، يفضل معاها فرشة مانعة للتزحلق، {dims}.", mod="bedroom")
proc("RUG-STP-MOD-140", "rug", "textiles", "Striped flat-weave kids' rug, 140 x 200 cm",
     "سجادة أطفال مخططة نسجة مسطحة، 140 × 200 سم", "rug_plain", {"W": 1.40, "L": 2.00, "t": 0.008},
     {"fabric": [RNSR, RSCN, RMOD]}, {"fabric": RNSR}, MOD + SCN, KIDS, "budget", 780,
     "Washable cotton-wool flat-weave rug, 140 x 200 cm, ivory with charcoal stripes, {dims}.",
     "سجادة نسجة مسطحة قطن وصوف بتتغسل، 140 × 200 سم، أوف وايت بخطوط فحمي، {dims}.", mod="bedroom")
proc("CUS-KID-MOD-040", "throw_cushion", "textiles", "Kids' cushion trio: mustard, sage and sky",
     "طقم 3 مخدات أطفال: مستردة، سيج، وسماوي", "cushion_trio", {"S": 0.40, "s2": 0.35, "lw": 0.45, "lh": 0.25},
     {"cushion": [MUS, SGE, SKY, STN], "fabric": [SGE, SKY, MUS, FOG], "accent": [SKY, MUS, SGE, STN]},
     {"cushion": MUS, "fabric": SGE, "accent": SKY}, MOD + SCN, KIDS, "budget", 260,
     "Three washable cotton-linen cushions for a child's bed or reading corner: a piped 40 cm square, a 35 cm square and a 45 x 25 cm lumbar, {dims}.",
     "3 مخدات قطن وكتان بتتغسل لسرير أطفال أو ركن قراية: مربعة 40 سم بحواف، ومربعة 35 سم، ومخدة 45 × 25 سم، {dims}.")

# ================================================================== DINING
proc("TRL-RND-MOD-070", "serving_trolley", "furniture", "Serving trolley, black tube frame with smoked-oak shelves",
     "ترولي تقديم، هيكل مواسير سودا ورفوف بلوط مدخن", "trolley_round", {},
     {"metal": [MBK, BLK, BRS, SST, PWH], "wood": [SMK, OAK, WAL]}, {"metal": MBK, "wood": SMK},
     MOD, ["dining", "majlis", "living"], "premium", 1650,
     "Two-tier serving trolley: bent 22 mm steel tube with radiused corners and a push handle, two solid smoked-oak shelves with low rims, two castors and two glides, {dims}.",
     "ترولي تقديم دورين: ماسورة صاج 22 مم متنية بزوايا مدورة ومقبض للزق، ورفين بلوط مدخن مصمت بحافة واطية، وعجلتين ورجلين ثابتين، {dims}.", clr=C(0.5))
proc("WSC-DSC-MOD-030", "wall_sconce", "lighting", "Disc wall light, opal halo, 30 cm",
     "أبليك قرص بهالة أوبال، 30 سم", "sconce_plate", {},
     {"metal": [MBK, BLK, BRS, PWH, SST], "glass": [GOP]}, {"metal": MBK, "glass": GOP}, MOD, ["dining", "living", "entrance", "majlis"], "mid", 520,
     "Opal disc held 6 cm off the wall on a slim drum, so the light washes the wall in a halo round it; thin black ring on the face, LED 12 W 2700 K, {dims}.",
     "قرص أوبال بعيد عن الحيطة 6 سم على درام رفيع، فالنور بيعمل هالة حواليه على الحيطة؛ حلقة سودا رفيعة على الوش، ليد 12 وات 2700 كلفن، {dims}.")
proc("BWL-LOW-MOD-040", "bowl", "decor", "Wide low centrepiece bowl, cast concrete, 40 cm",
     "زبدية سنتر واسعة وواطية، خرسانة مصبوبة، 40 سم", "bowl_low", {},
     {"body": [CON, SLDS, SLDW, SLDN]}, {"body": CON}, MOD, ["dining", "entrance", "living"], "mid", 340,
     "Low centrepiece bowl in sealed cast concrete with a thick rounded rim on a short foot ring, for fruit, keys or dates, {dims}.",
     "زبدية سنتر واطية من خرسانة مصبوبة متعالجة، بحافة تخينة مدورة على رجل حلقة قصيرة، للفاكهة أو المفاتيح أو التمر، {dims}.")
proc("CDL-CON-MOD-024", "candle_holder", "decor", "Three cast candle holders with pillar candles",
     "3 شمعدانات مصبوبة بشمع عمود", "candles_concrete", {},
     {"body": [CON, SLDS, SLDW, PBK], "candle": [WAX]}, {"body": CON, "candle": WAX}, MOD, ["dining", "living", "majlis"], "budget", 240,
     "Three cast-concrete cylinders of different heights, each holding an unscented ivory pillar candle, {dims}.",
     "3 أسطوانات خرسانة مصبوبة بارتفاعات مختلفة، كل واحدة شايلة شمعة عمود أوف وايت من غير ريحة، {dims}.")

# ================================================================== ENTRANCE
proc("BEN-SLT-MOD-120", "shoe_cabinet", "furniture", "Slatted shoe bench with seat pad, smoked oak, 120 cm",
     "بنش جزم شرايح بمخدة قعدة، بلوط مدخن، 120 سم", "shoe_bench_slat", {},
     {"wood": [SMK, OAK, WAL], "fabric": [CHF, LBK, BCL, STN]}, {"wood": SMK, "fabric": CHF}, MOD + WRM, ["entrance"], "premium", 1950,
     "Entrance bench in solid smoked oak: slatted seat and slatted shoe shelf between closed ends (holds 8 to 10 pairs), with a loose charcoal pad on one half, {dims}.",
     "بنش مدخل بلوط مدخن مصمت: قعدة شرايح ورف جزم شرايح بين جنبين مقفولين (بياخد 8 لـ10 جوز)، ومخدة فحمي سايبة على نصه، {dims}.", clr=C(0.6))
items[-1]["seats"] = 2; items[-1]["seat_height"] = 0.50
proc("HKR-RAL-MOD-080", "coat_hook", "furniture", "Wall coat rail with shelf, black steel and smoked oak, 80 cm",
     "علاقة هدوم حيطة برف، صاج أسود وبلوط مدخن، 80 سم", "coat_rail", {},
     {"metal": [MBK, BLK, BRS, SST], "wood": [SMK, OAK, WAL]}, {"metal": MBK, "wood": SMK}, MOD, ["entrance", "master_bedroom", "children_bedroom"], "mid", 590,
     "Solid smoked-oak hat shelf on two flat steel brackets over a steel bar with five round-ended hooks, fixed with concealed screws, {dims}.",
     "رف برانيط بلوط مدخن مصمت على حاملين صاج مسطح، فوق بار صاج بخمس شماعات بأطراف مدورة، بيتركب بمسامير مخفية، {dims}.")
proc("WPN-VGR-MOD-120", "wall_panel", "architectural", "V-groove painted wall panel, 120 x 240 cm",
     "بانوه حيطة مدهون بحزوز V، 120 × 240 سم", "wall_panel_vgroove", {},
     {"panel": [GRG, PWH, PCH, PSG]}, {"panel": GRG}, MOD, ["entrance", "living", "master_bedroom"], "mid", 1450,
     "18 mm moisture-resistant MDF panel with vertical V-grooves every 100 mm, painted greige satin, over a shadow-gap skirting; panels butt side by side, price per 120 cm panel installed, {dims}.",
     "بانوه MDF ضد الرطوبة 18 مم بحزوز V طولية كل 100 مم، دهان ساتان رمادي بيج، فوق وزرة بفاصل غاطس؛ البانوهات بتتركب جنب بعض، السعر للبانوه 120 سم متركب، {dims}.")
proc("UMB-SQR-MOD-025", "umbrella_stand", "furniture", "Square umbrella stand, black steel, 52 cm",
     "حامل شماسي مربع، صاج أسود، 52 سم", "umbrella_stand_square", {},
     {"metal": [MBK, BLK, PWH, BRS, SST]}, {"metal": MBK}, MOD, ["entrance"], "budget", 390,
     "Folded powder-coated steel sleeve with a cross divider at the top and a lift-out drip tray, {dims}.",
     "جراب صاج مدهون مطبق، بفاصل صليبي فوق وصينية تنقيط بتطلع، {dims}.")
proc("TRY-LEA-MOD-030", "tray", "decor", "Leather catch-all tray, black, 30 cm",
     "صينية جلد للمفاتيح والحاجات الصغيرة، أسود، 30 سم", "tray_leather", {},
     {"leather": [LBK, LTN, LGR, LCAR], "metal": [BRS, MBK, SST]}, {"leather": LBK, "metal": BRS}, MOD, ["entrance", "master_bedroom", "home_office"], "budget", 210,
     "Full-grain leather valet tray, 30 x 20 cm, its corners folded up and closed with brass press studs, for keys and wallets by the door, {dims}.",
     "صينية جلد طبيعي 30 × 20 سم، زواياها متطبقة لفوق ومقفولة بكباسين نحاس، للمفاتيح والمحافظ جنب الباب، {dims}.")
proc("WSC-SQR-MOD-016", "wall_sconce", "lighting", "Up-down square wall light, black, 16 cm",
     "أبليك مربع إضاءة لفوق ولتحت، أسود، 16 سم", "sconce_cylinder", {"square": True},
     {"metal": [MBK, BLK, PWH, SST], "glass": [GOP]}, {"metal": MBK, "glass": GOP}, MOD, ["entrance", "living", "dining"], "mid", 380,
     "Square-section aluminium wall light throwing light up and down the wall through two opal lenses, 2 x 6 W LED, IP44 so it can also go by an outside door under cover, {dims}.",
     "أبليك ألومنيوم مقطعه مربع بيرمي النور لفوق ولتحت من عدستين أوبال، 2 × 6 وات ليد، IP44 فينفع كمان جنب باب برا تحت سقف، {dims}.")

# ================================================================== BATHROOM
proc("SPR-PLT-MOD-030", "shattaf", "sanitary", "Shattaf on a square wall plate, matte black",
     "شطاف على قاعدة حيطة مربعة، أسود مطفي", "shattaf_plate", {},
     {"metal": [MBK, CHRM, SST, BSA]}, {"metal": MBK}, MOD, ["bathroom"], "mid", 520,
     "Hand bidet sprayer set: square wall plate carrying the stop valve, the hose outlet and the holder, 1.2 m smooth hose and a slim square spray head, {dims}.",
     "طقم شطاف: قاعدة حيطة مربعة شايلة محبس القفل ومخرج الخرطوم والحامل، وخرطوم ناعم 1.2 م، ورأس رش مربع رفيع، {dims}.")
proc("MXF-WAL-MOD-020", "bath_filler", "sanitary", "Wall-mounted bath spout with mixer plate, matte black",
     "حنفية بانيو حيطة بخلاط منفصل، أسود مطفي", "bath_spout_wall", {},
     {"metal": [MBK, CHRM, SST, BSA]}, {"metal": MBK}, MOD, ["bathroom"], "premium", 1850,
     "Concealed bath mixer: flat 20 cm wall spout set about 150 mm above the rim, with a separate round plate and single lever above it, {dims}.",
     "خلاط بانيو مدفون: حنفية حيطة مسطحة 20 سم على ارتفاع 150 مم تقريباً فوق حرف البانيو، وفوقها قاعدة مدورة منفصلة بذراع واحد، {dims}.")
proc("HOK-BAR-MOD-030", "robe_hooks", "sanitary", "Robe hook bar with three pins, matte black",
     "بار شماعات روب بتلات مسامير، أسود مطفي", "hooks_bar", {},
     {"metal": [MBK, CHRM, SST, BSA]}, {"metal": MBK}, MOD, ["bathroom", "entrance", "master_bedroom"], "budget", 240,
     "Stainless flat bar with three round pins ending in discs, for robes and towels, concealed fixings, {dims}.",
     "بار ستانلس مسطح بتلات مسامير مدورة آخرها أقراص، للروب والفوط، تثبيت مخفي، {dims}.")
proc("HMP-FEL-MOD-040", "hamper", "furniture", "Felt laundry hamper with lid, charcoal, 40 cm",
     "سبت غسيل لباد بغطا، فحمي، 40 سم", "hamper_felt", {},
     {"fabric": [FELC, FEL], "leather": [LTN, LBK, LCAR]}, {"fabric": FELC, "leather": LTN}, MOD + SCN, ["bathroom", "master_bedroom", "children_bedroom"], "mid", 420,
     "Laundry hamper in 6 mm pressed wool felt with a fitted lid and tan leather pull tabs, folds flat when empty, {dims}.",
     "سبت غسيل لباد صوف مضغوط 6 مم بغطا مظبوط ومقابض جلد جملي، بيتطبق لما يكون فاضي، {dims}.")
proc("ACC-CST-MOD-030", "vanity_set", "sanitary", "Bathroom counter set in cast stone resin: dispenser, tumbler and soap dish",
     "طقم رخامة حمام حجر صناعي: موزع صابون وكوباية وصابونة", "bath_set_cast", {},
     {"ceramic": [SLDS, SLDW, SLDN, CON], "metal": [MBK, CHRM, SST, BSA]}, {"ceramic": SLDS, "metal": MBK}, MOD, ["bathroom"], "budget", 290,
     "Three pieces in anthracite cast stone resin: soap dispenser with a matte black pump, tumbler and soap dish, {dims}.",
     "3 قطع حجر صناعي فحمي: موزع صابون بطلمبة سودا مطفي، وكوباية، وصابونة، {dims}.")
proc("WLT-BAR-MOD-060", "wall_light", "lighting", "Bathroom bar light over the mirror, opal and black, 60 cm",
     "إضاءة حمام بار فوق المراية، أوبال وأسود، 60 سم", "bar_light", {},
     {"metal": [MBK, CHRM, SST, BSA], "glass": [GOP]}, {"metal": MBK, "glass": GOP}, MOD, ["bathroom"], "mid", 640,
     "IP44 bar light for above a vanity mirror: 60 cm opal tube with metal end caps on two stand-off arms, LED 14 W 3000 K, CRI 90, {dims}.",
     "إضاءة بار IP44 فوق مراية الحوض: أنبوبة أوبال 60 سم بأطراف معدن على دراعين بعيد عن الحيطة، ليد 14 وات 3000 كلفن، CRI 90، {dims}.")
proc("NIC-WID-MOD-090", "niche", "architectural", "Wide recessed shower niche with steel trims, 90 cm",
     "نيش دش غاطس عريض بحواف ستانلس، 90 سم", "niche", {"W": 0.90, "H": 0.30, "D": 0.10},
     {"tile": [TGRY, TWHT, SWHT, SBLK], "metal": [SST, MBK, CHRM, BSA]}, {"tile": SBLK, "metal": MBK}, MOD, ["bathroom"], "mid", 1450,
     "Long recessed shower niche, 90 x 30 cm, lined in black stone with matte black edge trims and a mid shelf, built into a stud or block wall, {dims}.",
     "نيش دش غاطس طويل، 90 × 30 سم، مكسي حجر أسود بحواف معدن أسود مطفي ورف في النص، بيتبني في حيطة بلوك أو هيكل، {dims}.", mod="bath_modern")

# ================================================================== OFFICE
proc("DSP-LEA-MOD-080", "desk_set", "decor", "Leather desk pad with oak pen tray, 80 cm",
     "مفرش مكتب جلد بصينية أقلام بلوط، 80 سم", "desk_pad", {},
     {"leather": [LBK, LTN, LGR, LCAR], "wood": [OAK, SMK, WAL]}, {"leather": LBK, "wood": SMK}, MOD, ["home_office"], "mid", 480,
     "Bonded-leather desk pad, 80 x 40 cm, with stitched edges and a non-slip back, and a solid smoked-oak pen tray with two wells, {dims}.",
     "مفرش مكتب جلد 80 × 40 سم بحواف مخيطة وضهر مانع للتزحلق، وصينية أقلام بلوط مدخن مصمت بحفرتين، {dims}.")
proc("MAG-STL-MOD-031", "magazine_files", "decor", "Pair of steel magazine files, black",
     "جوز حوافظ مجلات صاج، أسود", "magazine_files_steel", {},
     {"metal": [MBK, BLK, PWH, SST, BRS], "paper": [PAP]}, {"metal": MBK, "paper": PAP}, MOD, ["home_office", "living"], "budget", 230,
     "Two A4 magazine files in folded powder-coated steel with sloped fronts and finger holes, shown with a few periodicals, {dims}.",
     "حافظتين مجلات A4 صاج مدهون مطبق بوش مايل وفتحة صباع، معاهم كام مجلة، {dims}.")
proc("WSC-GLB-MOD-018", "wall_sconce", "lighting", "Small globe wall light on a short arm, black, for bedside or stairs",
     "أبليك كرة صغير على دراع قصير، أسود، للسرير أو السلم", "sconce_globe_arm", {"R": 0.06, "reach": 0.15},
     {"metal": [MBK, BLK, BRS, SST], "glass": [GOP]}, {"metal": MBK, "glass": GOP}, MOD, ["master_bedroom", "children_bedroom", "entrance"], "budget", 390,
     "Compact version of the globe wall light: 12 cm opal globe on a 15 cm black arm, LED 4 W 2700 K, with a switch on the back plate, {dims}.",
     "نسخة صغيرة من أبليك الكرة: كرة أوبال 12 سم على دراع أسود 15 سم، ليد 4 وات 2700 كلفن، بمفتاح على القاعدة، {dims}.")
proc("MIR-RCT-MOD-060", "mirror", "decor", "Rounded-corner bathroom mirror, matte black frame, 60 x 90 cm",
     "مراية حمام بزوايا مدورة، برواز أسود مطفي، 60 × 90 سم", "mirror_rounded", {"W": 0.60, "H": 0.90, "r": 0.10},
     {"frame": [MBK, BRS, SST, CHRM], "glass": [MIR]}, {"frame": MBK, "glass": MIR}, MOD, ["bathroom", "entrance"], "mid", 690,
     "Vanity mirror, 60 x 90 cm, copper-free silver glass with 10 cm corner radii in a matte black aluminium frame, moisture-sealed edge, {dims}.",
     "مراية حوض 60 × 90 سم، زجاج فضي من غير نحاس بزوايا مدورة 10 سم في برواز ألومنيوم أسود مطفي، حواف متعزلة ضد الرطوبة، {dims}.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "25-modern-gaps", "items": items}, open(os.path.join(HERE, "batch_25_modern_gaps.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
