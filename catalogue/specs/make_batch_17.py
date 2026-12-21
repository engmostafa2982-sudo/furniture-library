"""Writes batch_17_bath_warm.json (bathroom, warm contemporary, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_17.py
All 40 are procedural designs (owned), from tools/procedural/bath_warm.py (new) and
tools/procedural/bath_modern.py (re-sized / re-finished). Bathrooms were added at the
client's request (batches 16 and 17).
`{dims}` in a spec text is filled from the built item's meta.json (W x D x H in mm) when
it exists, so the text always quotes the modelled size."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
CER, SWH, SLT = "MAT-CER-WHT-001", "MAT-SLD-WHT-001", "MAT-SLD-SLT-001"
CHRM, MBK, SST, BRS, BLK = "MAT-MET-CHR-001", "MAT-MET-MBK-001", "MAT-MET-SST-001", "MAT-MET-BRS-007", "MAT-MET-BLK-046"
GLS, MIR, OPL, BLB, BRZ = "MAT-GLS-CLR-001", "MAT-GLS-MIR-001", "MAT-GLS-OPL-001", "MAT-LGT-BLB-001", "MAT-GLS-BRZ-001"
TGR, TWH = "MAT-TIL-GRY-001", "MAT-TIL-WHT-001"
OAK, WAL, SMK, WOK = "MAT-WOD-OAK-068", "MAT-WOD-WAL-066", "MAT-WOD-SMK-068", "MAT-WOD-WOK-068"
PWH, GRG, CHR, PBK = "MAT-PNT-WHT-001", "MAT-PNT-GRG-001", "MAT-PNT-CHR-001", "MAT-PNT-BLK-001"
WMB, BMB, CRM, TRV = "MAT-STN-WHT-021", "MAT-STN-BLK-016", "MAT-STN-MRB-014", "MAT-STN-TRV-009"
TRY, TRG, LIN, OAT = "MAT-FAB-TRY-001", "MAT-FAB-TRG-001", "MAT-FAB-LIN-066", "MAT-FAB-OAT-066"
PAP = "MAT-PAP-RIC-001"
BBZ, SND, TRO, TTR, TSN, FLT, TEA = "MAT-MET-BBZ-001", "MAT-SLD-SND-001", "MAT-FAB-TRO-001", "MAT-TIL-TRV-001", "MAT-TIL-SND-001", "MAT-GLS-FLT-001", "MAT-WOD-TEA-068"
SEA, WAX = "MAT-RTN-SEA-007", "MAT-WAX-IVR-001"
WRM = ["warm_contemporary"]
BATH = ["bathroom"]
FIT = [BBZ, BRS, MBK, CHRM, SST]                    # fittings finishes
SAN = [CER, SWH, SND]
WOODS = [OAK, WAL, SMK, WOK]
LAQ = [PWH, GRG, CHR, PBK]
TOPS = [TRV, CRM, WMB, BMB, TTR]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, vgrain=None, mod="bath_warm", thumb=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    extra = {"thumb": thumb} if thumb else {}
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d), **extra})


BM = "bath_modern"
# ================================================================== SANITARYWARE
proc("WCW-SFT-WRM-052", "wc_wall_hung", "sanitary", "WRM", "Rimless wall-hung WC, soft-square form, 52 cm",
     "مرحاض معلّق بدون حافة داخلية، شكل مربع بزوايا ناعمة، 52 سم", "wc_wall_soft", {},
     {"ceramic": SAN, "seat": [CER, SND], "metal": FIT}, {"ceramic": CER, "seat": CER, "metal": BBZ}, WRM + ["modern", "modern_classic"], BATH, "mid", 1900, C(0.6, 0.0, 0.2, 0.2),
     "Wall-hung WC pan, {dims}: vitreous china, gloss white (also matte white or matte sand glaze), soft-square form, rimless bowl with direct flush, 520 mm projection; slim duroplast seat and lid with soft-close quick-release hinges in brushed bronze. For a concealed cistern frame (not included). Rim at 400 mm above the finished floor.",
     "حوض مرحاض معلّق، {dims}: بورسلين صحي أبيض لامع (متوفر أيضًا أبيض مطفي ورملي مطفي)، شكل مربع بزوايا ناعمة، بدون حافة داخلية مع دفق مباشر، بروز 520 مم؛ مقعد وغطاء رفيعان من الديوروبلاست بمفصلات إغلاق هادئ وفك سريع بلون البرونز المصنفر. يعمل مع إطار سيفون مخفي (غير مشمول). ارتفاع الحافة 400 مم من الأرضية النهائية.")
proc("FLP-RND-WRM-022", "flush_plate", "sanitary", "WRM", "Dual-flush plate with round buttons, brushed bronze",
     "لوحة دفق مزدوج بأزرار دائرية، برونز مصنفر", "flush_plate_round", {},
     {"metal": FIT, "button": FIT}, {"metal": BBZ, "button": BBZ}, WRM + ["modern", "modern_classic"], BATH, "mid", 520, C(),
     "Dual-flush actuator plate, {dims}: metal plate with two round buttons (large full flush, small part flush, 6/3 L), brushed bronze PVD (also brass, matte black, chrome, brushed steel); for standard concealed cistern frames. Centred over the WC at about 1,000 to 1,100 mm above the floor.",
     "لوحة دفق مزدوج، {dims}: لوحة معدنية بزرّين دائريين (كبير للدفق الكامل وصغير لنصف الدفق، 6/3 لتر)، برونز مصنفر PVD (متوفرة أيضًا نحاسي وأسود مطفي وكروم وستانلس مصنفر)؛ تناسب إطارات السيفون المخفي القياسية. تُركَّب في منتصف المرحاض على ارتفاع 1,000 إلى 1,100 مم تقريبًا.")
proc("SPR-HND-WRM-030", "shattaf", "sanitary", "WRM", "Hand bidet sprayer (shattaf) with stop valve, brushed bronze",
     "شطاف يدوي مع محبس، برونز مصنفر", "shattaf", {},
     {"metal": FIT}, {"metal": BBZ}, WRM + ["modern", "modern_classic", "modern_arabic"], BATH, "economy", 380, C(),
     "Bidet sprayer set (shattaf), {dims}: brass angle stop valve with wall flange, 1.2 m double-lock hose, wall holder and brass spray head with trigger, brushed bronze PVD. Fix beside the WC at about 450 to 550 mm above the floor.",
     "طقم شطاف، {dims}: محبس زاوية نحاسي بغطاء جداري، وخرطوم مزدوج القفل بطول 1.2 م، وحامل جداري، ورأس رش نحاسي بزناد، برونز مصنفر PVD. يُركَّب بجانب المرحاض على ارتفاع 450 إلى 550 مم تقريبًا.", mod=BM)
proc("BSN-STN-TRV-045", "basin", "sanitary", "WRM", "Carved stone block countertop basin, travertine, 45 cm",
     "مغسلة سطحية منحوتة من كتلة حجر، ترافرتين، 45 سم", "basin_stone_block", {},
     {"stone": [TRV, CRM, WMB, BMB], "metal": FIT}, {"stone": TRV, "metal": BBZ}, WRM + ["modern_arabic", "bohemian"], BATH, "premium", 2400, C(0.6),
     "Countertop basin, {dims}: carved from one block of honed, filled travertine, square outside with a soft round bowl, no overflow; sealed for wet use, click-clack waste cap in brushed bronze. Natural stone: veining and tone vary piece to piece. For a vanity top drilled for a 40 mm waste; reseal yearly.",
     "مغسلة سطحية، {dims}: منحوتة من كتلة واحدة من الترافرتين المصقول المعبأ، مربعة من الخارج بحوض دائري ناعم من الداخل، بدون فتحة فائض؛ معالجة بمادة عازلة للاستخدام الرطب، مع غطاء صرف كليك كلاك برونزي مصنفر. حجر طبيعي: تختلف العروق والدرجة من قطعة لأخرى. لسطح وحدة مثقوب لصرف 40 مم؛ تُعاد معالجتها بالعازل سنويًا.")
proc("BSN-VSL-OVL-050", "basin", "sanitary", "WRM", "Oval countertop (vessel) basin, matte sand stone resin, 50 cm",
     "مغسلة سطحية بيضاوية، ريزن حجري رملي مطفي، 50 سم", "basin_vessel_oval", {},
     {"ceramic": [SND, SWH, CER], "metal": FIT}, {"ceramic": SND, "metal": BBZ}, WRM + ["modern", "scandinavian"], BATH, "mid", 950, C(0.6),
     "Countertop basin, {dims}: cast stone resin (mineral composite), matte warm sand, 8 mm walls, no overflow; click-clack waste cap in brushed bronze. Repairable by light sanding. For a vanity top drilled for a 40 mm waste.",
     "مغسلة سطحية، {dims}: ريزن حجري مصبوب (مركب معدني)، رملي دافئ مطفي، بسماكة جدار 8 مم، بدون فتحة فائض؛ مع غطاء صرف كليك كلاك برونزي مصنفر. يمكن إصلاح خدوشها بصنفرة خفيفة. لسطح وحدة مثقوب لصرف 40 مم.")
proc("TUB-FST-SFT-165", "bath", "sanitary", "WRM", "Freestanding soft-rectangular bath, matte sand stone resin, 165 cm",
     "بانيو قائم بذاته مستطيل بزوايا ناعمة، ريزن حجري رملي مطفي، 165 سم", "bath_soft_rect", {},
     {"ceramic": [SND, SWH], "metal": FIT}, {"ceramic": SND, "metal": BBZ}, WRM + ["modern"], BATH, "luxury", 11500, C(0.7, 0.0, 0.3, 0.3),
     "Freestanding bath, {dims}: cast stone resin, matte warm sand, soft-rectangular form with a 25 mm flat rim, about 230 L to the overflow; centre click-clack waste in brushed bronze, concealed overflow, levelling feet. Needs a floor-standing filler or wall spout and a floor waste set out at the bath centre.",
     "بانيو قائم بذاته، {dims}: ريزن حجري مصبوب، رملي دافئ مطفي، شكل مستطيل بزوايا ناعمة وحافة مسطحة 25 مم، سعة 230 لترًا تقريبًا حتى الفائض؛ صرف كليك كلاك في المنتصف برونزي مصنفر، وفائض مخفي، وأرجل ضبط. يحتاج خلاط أرضي أو مصب جداري وصرف أرضي في منتصف البانيو.")
proc("TUB-FST-OVL-150", "bath", "sanitary", "WRM", "Compact freestanding oval bath, matte sand stone resin, 150 cm",
     "بانيو قائم بذاته بيضاوي مدمج، ريزن حجري رملي مطفي، 150 سم", "bath_freestanding", {"L": 1.50, "Wd": 0.72, "H": 0.56},
     {"ceramic": [SND, SWH], "metal": FIT}, {"ceramic": SND, "metal": BBZ}, WRM + ["modern", "modern_classic"], BATH, "premium", 7900, C(0.7, 0.0, 0.3, 0.3),
     "Freestanding bath for smaller rooms, {dims}: cast stone resin, matte warm sand, double-ended oval with a 20 mm rim, about 180 L to the overflow; centre click-clack waste in brushed bronze. Needs a floor-standing filler or wall spout.",
     "بانيو قائم بذاته للمساحات الأصغر، {dims}: ريزن حجري مصبوب، رملي دافئ مطفي، بيضاوي بطرفين متماثلين وحافة 20 مم، سعة 180 لترًا تقريبًا حتى الفائض؛ صرف كليك كلاك في المنتصف برونزي مصنفر. يحتاج خلاط أرضي أو مصب جداري.", mod=BM)
proc("STY-SND-WRM-140", "shower_tray", "sanitary", "WRM", "Low-profile shower tray, warm sand stone resin, 140 x 90",
     "قاعدة دش منخفضة، ريزن حجري رملي دافئ، 140 × 90", "shower_tray", {"W": 1.40, "D": 0.90},
     {"body": [SND, SWH, SLT], "metal": FIT}, {"body": SND, "metal": BBZ}, WRM + ["modern"], BATH, "mid", 2100, C(0.6),
     "Shower tray, {dims}: cast stone resin, matte warm sand with a fine stone texture, 30 mm low profile, anti-slip class C; linear grate across the back in brushed bronze. Cut-to-size on site; set flush with the floor on a levelled screed.",
     "قاعدة دش، {dims}: ريزن حجري مصبوب، رملي دافئ مطفي بملمس حجري ناعم، ارتفاع منخفض 30 مم، مانعة للانزلاق فئة C؛ شبكة صرف طولية في الخلف برونزية مصنفرة. يمكن قصها بالمقاس في الموقع؛ تُركَّب مستوية مع الأرضية على طبقة تسوية.", mod=BM)
proc("SHS-FLT-WRM-120", "shower_screen", "sanitary", "WRM", "Walk-in shower screen, 8 mm fluted glass, brushed bronze, 120 cm",
     "حاجز دش مفتوح، زجاج مضلّع 8 مم، برونز مصنفر، 120 سم", "shower_walk_in", {},
     {"glass": [FLT, GLS, BRZ], "metal": FIT}, {"glass": FLT, "metal": BBZ}, WRM + ["modern", "modern_classic"], BATH, "premium", 3400, C(),
     "Walk-in screen, {dims}: 8 mm toughened reeded (fluted) glass with 10 mm flutes and easy-clean coating, wall U-channel, stabiliser bar to the side wall and floor sill, all in brushed bronze. Fluted glass blurs the view while letting light through.",
     "حاجز دش مفتوح، {dims}: زجاج مقسّى مضلّع 8 مم بأضلاع 10 مم مع طبقة سهلة التنظيف، وقناة جدارية، وذراع تثبيت إلى الجدار الجانبي، وعتبة أرضية، جميعها برونزية مصنفرة. الزجاج المضلّع يحجب الرؤية جزئيًا ويسمح بمرور الضوء.", mod=BM)
proc("SHD-PIV-WRM-090", "shower_door", "sanitary", "WRM", "Framed pivot shower door for an alcove, brushed bronze, 90 cm",
     "باب دش محوري بإطار لفتحة بين جدارين، برونز مصنفر، 90 سم", "shower_pivot_door", {},
     {"glass": [GLS, FLT, BRZ], "metal": FIT}, {"glass": GLS, "metal": BBZ}, WRM + ["modern_classic", "modern"], BATH, "premium", 4600, C(0.7),
     "Pivot shower door, {dims}: 6 to 8 mm clear toughened glass in a slim 22 mm metal frame with one transom bar, wall profiles both sides (adjustable 880 to 910 mm), top and bottom pivots set in from the hinge side so it opens both ways, vertical bar handle; brushed bronze. For an alcove at least 2.0 m high.",
     "باب دش محوري، {dims}: زجاج مقسّى شفاف 6 إلى 8 مم في إطار معدني رفيع 22 مم مع قاطع أفقي واحد، وقطاعات جدارية على الجانبين (قابلة للضبط من 880 إلى 910 مم)، ومحاور علوية وسفلية بعيدة عن جانب المفصل ليفتح في الاتجاهين، ومقبض رأسي؛ برونز مصنفر. لفتحة بين جدارين بارتفاع لا يقل عن 2.0 م.")
proc("MXB-TAL-WRM-028", "basin_mixer", "sanitary", "WRM", "Tall single-lever basin mixer for vessel basins, brushed bronze",
     "خلاط مغسلة مرتفع بذراع واحد للمغاسل السطحية، برونز مصنفر", "mixer_basin_tall", {"H": 0.28},
     {"metal": FIT}, {"metal": BBZ}, WRM + ["modern", "modern_classic"], BATH, "mid", 1450, C(),
     "Tall basin mixer, {dims}: solid brass, brushed bronze PVD, 35 mm ceramic cartridge, 5 L/min aerator, curved spout; one-hole deck mounting with flexible tails. Pairs with vessel basins about 140 to 150 mm tall.",
     "خلاط مغسلة مرتفع، {dims}: نحاس مصمت، برونز مصنفر PVD، خرطوشة سيراميك 35 مم، ومهوية 5 لتر/دقيقة، ومصب منحنٍ؛ تركيب على السطح بفتحة واحدة مع خراطيم مرنة. يناسب المغاسل السطحية بارتفاع 140 إلى 150 مم تقريبًا.", mod=BM)
proc("MXW-CRS-WRM-020", "basin_mixer", "sanitary", "WRM", "Wall-mounted three-hole basin mixer, cross handles, brushed bronze",
     "خلاط مغسلة جداري بثلاث فتحات ومقابض متقاطعة، برونز مصنفر", "mixer_wall_cross", {},
     {"metal": FIT}, {"metal": BBZ}, WRM + ["modern_classic", "modern_arabic"], BATH, "premium", 1900, C(),
     "Wall-mounted basin mixer, {dims}: centre spout (190 mm reach) between two quarter-turn cross-handle valves on round plates, 200 mm centres; solid brass, brushed bronze PVD. Concealed valve bodies set in the wall before tiling (included). Spout about 200 to 250 mm above the basin rim.",
     "خلاط مغسلة جداري، {dims}: مصب في المنتصف (بروز 190 مم) بين محبسين بمقابض متقاطعة ربع لفة على أغطية دائرية، والمسافة بين المحاور 200 مم؛ نحاس مصمت، برونز مصنفر PVD. أجسام المحابس المخفية تُركَّب في الجدار قبل التبليط (مشمولة). المصب على ارتفاع 200 إلى 250 مم تقريبًا فوق حافة المغسلة.")
proc("SHW-THM-WRM-250", "shower_system", "sanitary", "WRM", "Exposed thermostatic shower column, 250 mm head, brushed bronze",
     "عمود دش ثرموستاتي ظاهر، رأس 250 مم، برونز مصنفر", "shower_thermo", {"head": 0.125},
     {"metal": FIT, "head": FIT}, {"metal": BBZ, "head": BBZ}, WRM + ["modern", "modern_classic"], BATH, "premium", 3600, C(0.6),
     "Exposed thermostatic shower column, {dims}: bar thermostat with 38 C safety stop and diverter, riser, swivel arm, 250 mm round overhead shower, hand shower on a slider with 1.5 m hose; brushed bronze PVD. Fits standard 150 mm wall supplies; bar at about 1,000 mm.",
     "عمود دش ثرموستاتي ظاهر، {dims}: خلاط ثرموستاتي أفقي بمانع أمان عند 38 درجة ومحوِّل، وعمود رأسي، وذراع دوّار، ودش علوي دائري 250 مم، ودش يدوي على منزلق مع خرطوم 1.5 م؛ برونز مصنفر PVD. يناسب وصلات الجدار القياسية 150 مم؛ الخلاط على ارتفاع 1,000 مم تقريبًا.", mod=BM)
proc("SHW-CNC-WRM-300", "shower_system", "sanitary", "WRM", "Concealed thermostatic shower set, wall arm and 300 mm head, brushed bronze",
     "طقم دش ثرموستاتي مخفي مع ذراع جداري ورأس 300 مم، برونز مصنفر", "shower_wall_arm", {},
     {"metal": FIT, "head": FIT}, {"metal": BBZ, "head": BBZ}, WRM + ["modern", "modern_classic"], BATH, "premium", 3900, C(0.6),
     "Concealed shower set, {dims}: round trim plate with thermostat and flow knobs over a concealed thermostatic body (included, set before tiling), 400 mm wall arm and 300 mm round rain head; brushed bronze PVD. Plate at about 1,050 mm, head at about 2,100 mm.",
     "طقم دش مخفي، {dims}: غطاء دائري بمقبضي الحرارة والتدفق فوق جسم ثرموستاتي مخفي (مشمول، يُركَّب قبل التبليط)، وذراع جداري 400 مم، ورأس مطري دائري 300 مم؛ برونز مصنفر PVD. الغطاء على ارتفاع 1,050 مم تقريبًا والرأس على 2,100 مم تقريبًا.")
proc("MXF-FST-WRM-095", "bath_filler", "sanitary", "WRM", "Floor-standing bath filler with hand shower, brushed bronze",
     "خلاط بانيو أرضي مع دش يدوي، برونز مصنفر", "bath_filler", {"H": 0.95},
     {"metal": FIT}, {"metal": BBZ}, WRM + ["modern", "modern_classic"], BATH, "premium", 4200, C(),
     "Floor-standing bath filler, {dims}: single-lever column with swan spout and hand shower in a cradle; solid brass, brushed bronze PVD. Floor-mounting kit with concealed supplies is set in the screed before the floor finish.",
     "خلاط بانيو أرضي، {dims}: عمود بذراع واحد ومصب منحنٍ ودش يدوي في حامل؛ نحاس مصمت، برونز مصنفر PVD. طقم التثبيت الأرضي بوصلاته المخفية يُركَّب في طبقة التسوية قبل تشطيب الأرضية.", mod=BM)
proc("DRN-SQR-WRM-015", "floor_drain", "sanitary", "WRM", "Square tile-insert floor drain, brushed bronze frame, 15 cm",
     "صرف أرضي مربع بغطاء يُبلَّط، إطار برونز مصنفر، 15 سم", "drain_square", {},
     {"metal": FIT, "tile": [TTR, TGR, TSN, TRV]}, {"metal": BBZ, "tile": TTR}, WRM + ["modern", "modern_classic"], BATH, "economy", 480, C(),
     "Floor drain, {dims}: stainless body with a 150 x 150 mm tile-insert cover in a brushed bronze frame, so the floor tile continues over the drain and only a thin slot shows; 50 mm outlet, water seal, about 0.6 L/s. Fall the floor 1.5 to 2 % to the drain.",
     "صرف أرضي، {dims}: جسم ستانلس مع غطاء 150 × 150 مم يُبلَّط بنفس بلاط الأرضية داخل إطار برونزي مصنفر، فلا يظهر إلا شق رفيع؛ مخرج 50 مم مع حاجز مائي، تصريف 0.6 لتر/ثانية تقريبًا. تُعمل ميول الأرضية 1.5 إلى 2 % باتجاه الصرف.")
proc("SHW-HND-WRM-016", "hand_shower", "sanitary", "WRM", "Hand shower set with wall outlet holder, brushed bronze",
     "طقم دش يدوي مع حامل ومخرج جداري، برونز مصنفر", "hand_shower_set", {},
     {"metal": FIT}, {"metal": BBZ}, WRM + ["modern", "modern_classic"], BATH, "mid", 950, C(),
     "Hand shower set, {dims}: wall outlet elbow with an integrated holder, 1.5 m smooth hose and round hand shower with anti-limescale nozzles; brushed bronze PVD. Fed from a concealed mixer or thermostat; holder at about 1,100 to 1,200 mm.",
     "طقم دش يدوي، {dims}: مخرج جداري مع حامل مدمج، وخرطوم أملس 1.5 م، ودش يدوي دائري بفتحات مقاومة للتكلس؛ برونز مصنفر PVD. يُغذّى من خلاط أو ثرموستات مخفي؛ الحامل على ارتفاع 1,100 إلى 1,200 مم تقريبًا.")
proc("CTR-TRF-TRV-120", "basin_counter", "sanitary", "WRM", "Floating stone counter with carved trough basin, travertine, 120 cm",
     "سطح حجري معلّق بحوض مجرى منحوت، ترافرتين، 120 سم", "counter_trough", {},
     {"stone": [TRV, CRM, WMB, BMB], "metal": FIT}, {"stone": TRV, "metal": BBZ}, WRM + ["modern_arabic", "modern"], BATH, "luxury", 9800, C(0.7),
     "Basin counter, {dims}: honed, filled travertine slab 160 mm deep with a carved 900 mm trough basin and one centre waste (brushed bronze); hung on concealed steel brackets in a block wall. Pair with two wall-mounted mixers. Natural stone; reseal yearly. Top at about 850 mm.",
     "سطح مغسلة، {dims}: لوح ترافرتين مصقول معبأ بسماكة 160 مم مع حوض مجرى منحوت بطول 900 مم وصرف واحد في المنتصف (برونز مصنفر)؛ يُعلَّق على كوابيل حديد مخفية في جدار بلوك. يُستخدم مع خلاطين جداريين. حجر طبيعي؛ يُعالج بالعازل سنويًا. السطح على ارتفاع 850 مم تقريبًا.")

# ================================================================== FURNITURE
proc("VAN-FLU-WAL-120", "vanity", "furniture", "WRM", "Wall-hung vanity with fluted walnut fronts, travertine top, 120 cm",
     "وحدة مغسلة معلّقة بواجهات جوز مضلّعة وسطح ترافرتين، 120 سم", "vanity_fluted", {},
     {"wood": WOODS + LAQ, "top": TOPS}, {"wood": WAL, "top": TRV}, WRM + ["modern_classic", "modern"], BATH, "premium", 8900, C(0.7),
     "Wall-hung vanity, {dims}: moisture-resistant carcass, two full-width push-to-open drawers with fluted (half-round, 26 mm pitch) walnut fronts in a satin lacquer, 20 mm honed travertine top drilled for one or two vessel basins. Fix to studs or a block wall; top at about 800 mm for vessel basins.",
     "وحدة مغسلة معلّقة، {dims}: هيكل مقاوم للرطوبة، ودرجان بعرض الوحدة بفتح بالضغط وواجهات جوز مضلّعة (أضلاع نصف دائرية بخطوة 26 مم) بورنيش ساتان، وسطح ترافرتين مصقول 20 مم مثقوب لمغسلة سطحية أو اثنتين. تُثبَّت على قوائم أو جدار بلوك؛ السطح على ارتفاع 800 مم تقريبًا مع المغاسل السطحية.", vgrain=["wood"])
proc("VAN-OPN-OAK-090", "vanity", "furniture", "WRM", "Floating oak vanity with open slatted shelf, travertine top, 90 cm",
     "وحدة مغسلة معلّقة من البلوط برف مفتوح من الشرائح وسطح ترافرتين، 90 سم", "vanity_open_shelf", {},
     {"wood": WOODS, "top": TOPS}, {"wood": OAK, "top": TRV}, WRM + ["scandinavian", "modern"], BATH, "premium", 5600, C(0.7),
     "Floating vanity, {dims}: oak veneer on moisture-resistant board, one drawer with a routed finger pull under a 30 mm honed travertine top, open slatted shelf below for towels or baskets. For one vessel basin; fix to studs or a block wall.",
     "وحدة مغسلة معلّقة، {dims}: قشرة بلوط على ألواح مقاومة للرطوبة، ودرج واحد بمقبض محفور تحت سطح ترافرتين مصقول 30 مم، ورف مفتوح من الشرائح في الأسفل للمناشف أو السلال. لمغسلة سطحية واحدة؛ تُثبَّت على قوائم أو جدار بلوك.")
proc("COL-FLU-WAL-035", "bath_column", "furniture", "WRM", "Wall-hung tall column with fluted walnut door, 160 cm",
     "دولاب طولي معلّق بباب جوز مضلّع، 160 سم", "column_fluted", {},
     {"wood": WOODS + LAQ}, {"wood": WAL}, WRM + ["modern_classic"], BATH, "mid", 3300, C(0.5),
     "Tall column, {dims}: moisture-resistant carcass, one full-height push-to-open door with fluted walnut front, four glass shelves inside (not modelled). Wall-hung with the base about 250 to 300 mm above the floor.",
     "دولاب طولي، {dims}: هيكل مقاوم للرطوبة، وباب واحد بكامل الارتفاع بفتح بالضغط وواجهة جوز مضلّعة، وأربعة رفوف زجاجية من الداخل (غير مُنمذجة). يُعلَّق بحيث تكون قاعدته على ارتفاع 250 إلى 300 مم تقريبًا من الأرض.", vgrain=["wood"])
proc("SHL-WAL-BBZ-060", "wall_shelf", "furniture", "WRM", "Walnut wall shelf with towel rail, brushed bronze brackets, 60 cm",
     "رف جداري من الجوز مع شماعة مناشف وكوابيل برونز مصنفر، 60 سم", "shelf_towel", {},
     {"wood": WOODS, "metal": FIT}, {"wood": WAL, "metal": BBZ}, WRM + ["modern_classic", "modern"], BATH, "economy", 520, C(),
     "Wall shelf, {dims}: solid walnut board, oiled for wet rooms, on two brushed bronze steel brackets with a towel rail below. Shelf at about 1,100 to 1,300 mm.",
     "رف جداري، {dims}: لوح جوز صلب مزيّت للأماكن الرطبة، على كابولين من الحديد بلون البرونز المصنفر مع شماعة مناشف أسفله. الرف على ارتفاع 1,100 إلى 1,300 مم تقريبًا.", mod=BM)
proc("STL-DRM-TEA-034", "stool", "furniture", "WRM", "Solid teak drum stool",
     "كرسي أسطواني من خشب التيك الصلب", "stool_drum", {},
     {"wood": [TEA] + WOODS}, {"wood": TEA}, WRM + ["bohemian", "modern_arabic"], BATH + ["living", "master_bedroom"], "mid", 850, C(),
     "Drum stool / side table, {dims}: turned from solid teak with an hourglass waist and two carved grooves, oiled; teak's natural oils suit wet rooms. Natural wood: small checks and grain vary.",
     "كرسي أسطواني / طاولة جانبية، {dims}: مخروط من خشب التيك الصلب بخصر على شكل ساعة رملية وحزّين محفورين، مزيّت؛ زيوت التيك الطبيعية تناسب الأماكن الرطبة. خشب طبيعي: تختلف العروق والشقوق الصغيرة.")
proc("LDR-TEA-WRM-170", "towel_ladder", "furniture", "WRM", "Leaning towel ladder, solid teak, 170 cm",
     "سلّم مناشف مائل، خشب تيك صلب، 170 سم", "ladder_lean", {},
     {"wood": [TEA] + WOODS}, {"wood": TEA}, WRM + ["bohemian", "scandinavian"], BATH + ["master_bedroom"], "economy", 650, C(),
     "Leaning towel ladder, {dims}: solid teak, two flat rails and five round rungs, oiled; leans about 10 degrees against the wall with rubber feet. Fix the top to the wall with the supplied clip.",
     "سلّم مناشف مائل، {dims}: خشب تيك صلب، بقائمين مسطحين وخمس درجات دائرية، مزيّت؛ يميل 10 درجات تقريبًا على الجدار بأرجل مطاطية. يُثبَّت أعلاه في الجدار بالمشبك المرفق.")
proc("BSK-SEA-WRM-040", "laundry_basket", "furniture", "WRM", "Woven seagrass laundry basket with lid",
     "سلة غسيل منسوجة من عشب البحر بغطاء", "basket_lidded", {},
     {"weave": [SEA, "MAT-RTN-NAT-011"]}, {"weave": SEA}, WRM + ["bohemian", "scandinavian"], BATH + ["master_bedroom", "children_bedroom"], "economy", 420, C(),
     "Laundry basket, {dims}: hand-woven seagrass on a wire frame, slight taper, rolled rim and fitted lid with a knob; removable cotton liner (not modelled). Natural fibre: colour varies.",
     "سلة غسيل، {dims}: عشب بحر منسوج يدويًا على هيكل سلكي، بتدرج خفيف وحافة ملفوفة وغطاء مُحكم بمقبض؛ مع بطانة قطنية قابلة للإزالة (غير مُنمذجة). ألياف طبيعية: يختلف اللون.")
proc("CDY-TEA-WRM-075", "bath_caddy", "furniture", "WRM", "Teak bath caddy, 75 cm",
     "صينية بانيو من خشب التيك، 75 سم", "bath_caddy", {},
     {"wood": [TEA] + WOODS}, {"wood": TEA}, WRM + ["bohemian", "modern"], BATH, "economy", 380, C(),
     "Bath caddy, {dims}: solid teak slats on two battens that sit inside the bath rim, with a raised lip; spans baths 650 to 800 mm wide. Oiled.",
     "صينية بانيو، {dims}: شرائح تيك صلب على عارضتين ترتكزان داخل حافة البانيو، مع حافة مرتفعة؛ تناسب البانيوهات بعرض 650 إلى 800 مم. مزيّتة.")
proc("BMT-TEA-WRM-080", "bath_mat", "furniture", "WRM", "Teak duckboard bath mat, 80 x 50",
     "دواسة حمام من شرائح التيك، 80 × 50", "duckboard", {},
     {"wood": [TEA] + WOODS}, {"wood": TEA}, WRM + ["bohemian", "scandinavian", "modern"], BATH, "economy", 450, C(),
     "Duckboard bath mat, {dims}: seven solid teak slats on two battens, 10 mm drainage gaps, rubber feet; oiled.",
     "دواسة حمام من الشرائح، {dims}: سبع شرائح تيك صلب على عارضتين، بفواصل تصريف 10 مم، وأرجل مطاطية؛ مزيّتة.")

# ================================================================== DECOR
proc("MIR-ARC-BBZ-060", "mirror", "decor", "WRM", "Arched mirror, slim brushed bronze frame, 60 x 100",
     "مرآة مقوّسة بإطار رفيع من البرونز المصنفر، 60 × 100", "mirror_arch", {},
     {"glass": [MIR], "frame": FIT + [PBK]}, {"glass": MIR, "frame": BBZ}, WRM + ["modern_classic", "modern_arabic", "bohemian"], BATH + ["entrance", "master_bedroom"], "mid", 1350, C(),
     "Arched mirror, {dims}: 5 mm copper-free silver mirror with moisture-resistant edges, round-headed, in a 16 mm brushed bronze aluminium frame; hangs on a concealed French cleat.",
     "مرآة مقوّسة، {dims}: مرآة فضية 5 مم خالية من النحاس بحواف مقاومة للرطوبة، بقمة نصف دائرية، في إطار ألومنيوم 16 مم بلون البرونز المصنفر؛ تُعلَّق على شريحة تثبيت مخفية.")
proc("MIR-PIL-BBZ-050", "mirror", "decor", "WRM", "Capsule (pill) mirror, slim brushed bronze frame, 50 x 100",
     "مرآة كبسولية بإطار رفيع من البرونز المصنفر، 50 × 100", "mirror_pill", {},
     {"glass": [MIR], "frame": FIT + [PBK]}, {"glass": MIR, "frame": BBZ}, WRM + ["modern", "bohemian"], BATH + ["entrance", "master_bedroom", "children_bedroom"], "mid", 1150, C(),
     "Capsule mirror, {dims}: 5 mm copper-free silver mirror with fully rounded ends in a 16 mm brushed bronze aluminium frame; hangs on a concealed French cleat.",
     "مرآة كبسولية، {dims}: مرآة فضية 5 مم خالية من النحاس بأطراف دائرية بالكامل في إطار ألومنيوم 16 مم بلون البرونز المصنفر؛ تُعلَّق على شريحة تثبيت مخفية.")
proc("ACC-TRV-WRM-028", "vanity_set", "decor", "WRM", "Travertine bathroom set: soap dispenser, tumbler and soap dish",
     "طقم حمام من الترافرتين: موزع صابون وكوب وصحن صابون", "accessory_stone", {},
     {"stone": [TRV, CRM, WMB, BMB], "metal": FIT}, {"stone": TRV, "metal": BBZ}, WRM + ["modern_arabic", "modern_classic"], BATH, "economy", 420, C(),
     "Bathroom set, {dims} (as arranged): turned and carved honed travertine soap dispenser with a brushed bronze pump, tumbler and oval soap dish; sealed. Natural stone: tone varies.",
     "طقم حمام، {dims} (كما هو مرتب): موزع صابون مخروط من الترافرتين المصقول بمضخة برونزية مصنفرة، وكوب، وصحن صابون بيضاوي منحوت؛ معالج بالعازل. حجر طبيعي: تختلف الدرجة.")
proc("CDL-TRV-WRM-023", "candles", "decor", "WRM", "Set of three travertine pillar candle holders with candles",
     "طقم ثلاثة حوامل شموع من الترافرتين مع الشموع", "candle_trio", {},
     {"stone": [TRV, CRM, WMB], "wax": [WAX]}, {"stone": TRV, "wax": WAX}, WRM + ["modern_arabic", "bohemian", "modern_classic"], BATH + ["living", "dining", "master_bedroom"], "economy", 260, C(),
     "Candle holders, {dims} (as arranged): three turned honed travertine pillars 80, 110 and 140 mm tall with ivory unscented pillar candles 64 mm in diameter.",
     "حوامل شموع، {dims} (كما هي مرتبة): ثلاثة أعمدة مخروطة من الترافرتين المصقول بارتفاعات 80 و110 و140 مم مع شموع عمودية عاجية بدون رائحة بقطر 64 مم.")
proc("HOK-BBZ-WRM-015", "robe_hooks", "decor", "WRM", "Pair of robe hooks, brushed bronze",
     "زوج علّاقات أرواب، برونز مصنفر", "robe_hooks", {},
     {"metal": FIT}, {"metal": BBZ}, WRM + ["modern", "modern_classic"], BATH + ["entrance", "master_bedroom"], "economy", 220, C(),
     "Robe hooks, pair, {dims} (at 150 mm centres): solid brass, round rose, upturned arm with ball end, brushed bronze PVD; concealed screw fixing. At about 1,700 mm.",
     "علّاقات أرواب، زوج، {dims} (بمسافة 150 مم بين المحاور): نحاس مصمت، بقاعدة دائرية وذراع مرفوع ينتهي بكرة، برونز مصنفر PVD؛ تثبيت ببراغي مخفية. على ارتفاع 1,700 مم تقريبًا.")
proc("TRH-ARM-WRM-016", "roll_holder", "decor", "WRM", "Toilet roll holder, brushed bronze",
     "حامل ورق تواليت، برونز مصنفر", "roll_holder", {},
     {"metal": FIT, "paper": [PAP]}, {"metal": BBZ, "paper": PAP}, WRM + ["modern", "modern_classic"], BATH, "economy", 240, C(),
     "Toilet roll holder, {dims}: solid brass L-arm on a square rose, brushed bronze PVD; concealed fixing. Beside the WC at about 650 to 750 mm.",
     "حامل ورق تواليت، {dims}: ذراع على شكل L من النحاس المصمت على قاعدة مربعة، برونز مصنفر PVD؛ تثبيت مخفي. بجانب المرحاض على ارتفاع 650 إلى 750 مم تقريبًا.", mod=BM)

# ================================================================== LIGHTING
proc("WSC-GLB-BBZ-014", "sconce", "lighting", "WRM", "IP44 wall light with opal globe, brushed bronze",
     "إضاءة جدارية IP44 بكرة زجاج أوبال، برونز مصنفر", "sconce_globe", {},
     {"metal": FIT, "glass": [OPL], "bulb": [BLB]}, {"metal": BBZ, "glass": OPL, "bulb": BLB}, WRM + ["modern_classic", "modern"], BATH + ["entrance", "master_bedroom"], "mid", 690, C(),
     "Wall light, {dims}: round back plate and short arm in brushed bronze, 140 mm hand-blown opal glass globe in a gallery, IP44 for bathroom zone 2; G9 LED 3 W, 2700 K (included). Pairs either side of a mirror at about 1,600 to 1,700 mm.",
     "إضاءة جدارية، {dims}: قاعدة دائرية وذراع قصير برونزي مصنفر، وكرة زجاج أوبال منفوخ يدويًا 140 مم في حامل، بحماية IP44 للمنطقة 2 في الحمام؛ لمبة G9 LED بقدرة 3 واط و2700 كلفن (مشمولة). تُركَّب زوجًا على جانبي المرآة على ارتفاع 1,600 إلى 1,700 مم تقريبًا.")
proc("PND-OPL-WRM-020", "pendant", "lighting", "WRM", "Opal-glass globe pendant, IP44, brushed bronze, 20 cm",
     "إضاءة معلّقة بكرة زجاج أوبال، IP44، برونز مصنفر، 20 سم", "pendant_opal", {"R": 0.10},
     {"metal": FIT, "glass": [OPL], "bulb": [BLB]}, {"metal": BBZ, "glass": OPL, "bulb": BLB}, WRM + ["modern_classic", "modern"], BATH + ["master_bedroom", "dining", "entrance"], "mid", 750, C(),
     "Pendant, {dims}: 200 mm opal glass globe on a fabric cable with a brushed bronze canopy and cap, IP44; E27 LED 6 W, 2700 K (included). In a bathroom, keep out of zones 0 and 1; cable cut to length on site.",
     "إضاءة معلّقة، {dims}: كرة زجاج أوبال 200 مم على كابل مكسو بالقماش مع قاعدة سقفية وغطاء برونزي مصنفر، IP44؛ لمبة E27 LED بقدرة 6 واط و2700 كلفن (مشمولة). في الحمام تُبعد عن المنطقتين 0 و1؛ يُقص الكابل بالطول المطلوب في الموقع.", mod=BM)
proc("DLT-REC-WRM-009", "downlight", "lighting", "WRM", "Recessed IP65 LED downlight, brushed bronze trim, 90 mm",
     "إضاءة سقفية غاطسة LED بحماية IP65، إطار برونز مصنفر، 90 مم", "downlight", {},
     {"metal": [BBZ, PWH, MBK, CHRM, SST], "bulb": [BLB]}, {"metal": BBZ, "bulb": BLB}, WRM + ["modern", "modern_classic"], BATH + ["entrance", "living", "master_bedroom", "dining"], "economy", 170, C(),
     "Recessed downlight, {dims}: die-cast aluminium with a brushed bronze trim, frosted lens, IP65 (shower-rated), 7 W LED, 2700 K, CRI 90, 68 mm cut-out; needs about 70 mm ceiling void.",
     "إضاءة سقفية غاطسة، {dims}: ألومنيوم مصبوب بإطار برونزي مصنفر، وعدسة مصنفرة، بحماية IP65 (مناسبة للدش)، LED بقدرة 7 واط و2700 كلفن ومؤشر تجسيد لوني 90، فتحة قطع 68 مم؛ تحتاج فراغ سقف 70 مم تقريبًا.", mod=BM, thumb={"flip": True})

# ================================================================== TEXTILES
proc("TWL-STK-WRM-036", "towels", "textiles", "WRM", "Folded cotton towels, warm oat, set of two bath and two hand towels",
     "مناشف قطنية مطوية، شوفاني دافئ، طقم منشفتين للاستحمام ومنشفتين لليد", "towels_stack", {},
     {"fabric": [TRO, TRY, TRG]}, {"fabric": TRO}, WRM + ["bohemian", "scandinavian", "modern_classic"], BATH, "economy", 320, C(),
     "Towel set, {dims} (folded stack): 600 g/m2 combed-cotton terry, two bath towels 70 x 140 cm and two hand towels 50 x 90 cm, warm oat (also white, stone grey).",
     "طقم مناشف، {dims} (مطوية فوق بعضها): قطن ممشط بوبر حلقي 600 جم/م²، منشفتان للاستحمام 70 × 140 سم ومنشفتان لليد 50 × 90 سم، شوفاني دافئ (متوفر أيضًا أبيض ورمادي حجري).", mod=BM)
proc("BMT-TRO-WRM-090", "bath_mat", "textiles", "WRM", "Cotton terry bath mat, warm oat, 60 x 90",
     "دواسة حمام قطن بوبر حلقي، شوفاني دافئ، 60 × 90", "bath_mat", {"W": 0.90, "D": 0.60},
     {"fabric": [TRO, TRY, TRG]}, {"fabric": TRO}, WRM + ["bohemian", "scandinavian", "modern_classic"], BATH, "economy", 190, C(),
     "Bath mat, {dims}: heavy 1,000 g/m2 cotton terry with a non-slip backing, warm oat; machine washable.",
     "دواسة حمام، {dims}: قطن ثقيل بوبر حلقي 1,000 جم/م² مع ظهر مانع للانزلاق، شوفاني دافئ؛ قابلة للغسل في الغسالة.", mod=BM)

# ================================================================== ARCHITECTURAL
proc("NIC-ARC-WRM-040", "niche", "architectural", "WRM", "Arched shower niche, handmade-look tile, stone sill, 40 x 60",
     "تجويف دش مقوّس ببلاط بمظهر يدوي وعتبة حجرية، 40 × 60", "niche_arch", {},
     {"tile": [TSN, TTR, TGR, TWH], "stone": [TRV, CRM, WMB]}, {"tile": TSN, "stone": TRV}, WRM + ["modern_arabic", "bohemian", "modern_classic"], BATH, "mid", 1300, C(),
     "Shower niche, {dims}: prefabricated waterproof foam-board arched niche set into the wall, lined with 6.5 x 20 cm handmade-look glazed tile in warm sand and finished with a projecting honed travertine sill. Supply and install, including waterproofing and tiling.",
     "تجويف دش، {dims}: صندوق تجويف مقوّس جاهز من ألواح فوم مقاومة للماء يُركَّب داخل الجدار، مبطّن ببلاط مزجج بمظهر يدوي 6.5 × 20 سم بلون رملي دافئ، مع عتبة بارزة من الترافرتين المصقول. شامل التوريد والتركيب، ويشمل العزل المائي والتبليط.")
proc("BNC-TRV-WRM-120", "shower_bench", "architectural", "WRM", "Built-in shower bench, tiled, travertine top, 120 cm",
     "دكة دش مبنية مبلّطة بسطح ترافرتين، 120 سم", "bench_built", {},
     {"tile": [TTR, TSN, TGR], "stone": [TRV, CRM, WMB]}, {"tile": TTR, "stone": TRV}, WRM + ["modern", "modern_arabic"], BATH, "premium", 2400, C(0.6),
     "Shower bench, {dims}: block-work or waterproof foam-board body, tanked and tiled in travertine-look porcelain, with a 30 mm honed travertine top overhanging 20 mm at the front and falling slightly to the shower. Supply and install.",
     "دكة دش، {dims}: جسم من البلوك أو ألواح فوم مقاومة للماء، معزول ومبلّط ببورسلين بمظهر الترافرتين، بسطح ترافرتين مصقول 30 مم يبرز 20 مم من الأمام بميل خفيف نحو الدش. شامل التوريد والتركيب.")

assert len(items) == 40, len(items)
codes = [i["code"] for i in items]; assert len(set(codes)) == 40
json.dump({"batch": "17-bathroom-warm-contemporary", "items": items}, open(os.path.join(HERE, "batch_17_bath_warm.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
