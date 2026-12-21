"""Writes batch_16_bath_modern.json (bathroom, modern, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_16.py
All 40 are procedural designs (owned), from tools/procedural/bath_modern.py.
Bathrooms were outside the original brief; added at the client's request (batch 16).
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
MOD = ["modern"]
BATH = ["bathroom"]
FIT = [CHRM, MBK, SST, BRS]                    # fittings finishes
SAN = [CER, SWH]
WOODS = [OAK, WAL, SMK, WOK]
LAQ = [PWH, GRG, CHR, PBK]
TOPS = [WMB, BMB, CRM, TRV, TGR]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, vgrain=None, mod="bath_modern", thumb=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    extra = {"thumb": thumb} if thumb else {}
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d), **extra})


# ================================================================== SANITARYWARE
proc("WCW-RML-MOD-054", "wc_wall_hung", "sanitary", "MOD", "Rimless wall-hung WC with slim soft-close seat, 54 cm",
     "مرحاض معلّق بدون حافة داخلية مع مقعد رفيع بإغلاق هادئ، 54 سم", "wc_wall_hung", {},
     {"ceramic": SAN, "seat": [CER, PBK], "metal": FIT}, {"ceramic": CER, "seat": CER, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 1450, C(0.6, 0.0, 0.2, 0.2),
     "Wall-hung WC pan, {dims}: vitreous china, gloss white, rimless bowl with direct flush, 540 mm projection; slim duroplast seat and lid with soft-close quick-release hinges. Hangs on a concealed cistern frame (not included; see the flush plate). Mount with the rim at 400 mm above the finished floor (adjustable 380 to 430).",
     "حوض مرحاض معلّق، {dims}: بورسلين صحي (فيتروس تشاينا) أبيض لامع، بدون حافة داخلية مع دفق مباشر، بروز 540 مم؛ مقعد وغطاء رفيعان من الديوروبلاست بمفصلات إغلاق هادئ وفك سريع. يُعلَّق على إطار سيفون مخفي (غير مشمول؛ انظر لوحة الدفق). يُركَّب بحيث تكون الحافة على ارتفاع 400 مم من الأرضية النهائية (قابل للضبط من 380 إلى 430).")
proc("WCF-BTW-MOD-058", "wc_floor", "sanitary", "MOD", "Rimless back-to-wall floor WC with soft-close seat, 58 cm",
     "مرحاض أرضي ملاصق للجدار بدون حافة داخلية مع مقعد بإغلاق هادئ، 58 سم", "wc_floor_btw", {},
     {"ceramic": SAN, "seat": [CER, PBK], "metal": FIT}, {"ceramic": CER, "seat": CER, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian", "modern_classic"], BATH, "mid", 1650, C(0.6, 0.0, 0.2, 0.2),
     "Back-to-wall WC pan, {dims}: vitreous china, gloss white, rimless bowl, pedestal fully closed to the wall (no visible trap), 400 mm rim height; slim soft-close duroplast seat and lid. For a concealed cistern (in-wall or behind a furniture panel); horizontal outlet, floor-fixed with concealed brackets.",
     "حوض مرحاض أرضي ملاصق للجدار، {dims}: بورسلين صحي أبيض لامع، بدون حافة داخلية، قاعدة مغلقة بالكامل حتى الجدار (السيفون غير ظاهر)، ارتفاع الحافة 400 مم؛ مقعد وغطاء رفيعان من الديوروبلاست بإغلاق هادئ. يعمل مع سيفون مخفي (داخل الجدار أو خلف لوح أثاث)؛ مخرج أفقي، ويُثبَّت في الأرض بكوابيل مخفية.")
proc("FLP-DUL-MOD-025", "flush_plate", "sanitary", "MOD", "Dual-flush plate for concealed cistern, matte black",
     "لوحة دفق مزدوج للسيفون المخفي، أسود مطفي", "flush_plate", {},
     {"metal": FIT + [PWH], "button": FIT + [PWH]}, {"metal": MBK, "button": MBK}, MOD + ["warm_contemporary", "scandinavian"], BATH, "economy", 450, C(),
     "Dual-flush actuator plate, {dims}: two large rectangular buttons (full and part flush, 6/3 L), metal finish in matte black (also chrome, brushed steel, white); fits standard 112 mm concealed cistern frames. Mount centred over the WC at about 1,000 to 1,100 mm above the floor.",
     "لوحة دفق مزدوج، {dims}: زرّان مستطيلان كبيران (دفق كامل ونصف دفق، 6/3 لتر)، بتشطيب معدني أسود مطفي (متوفرة أيضًا كروم وستانلس مصنفر وأبيض)؛ تناسب إطارات السيفون المخفي القياسية 112 مم. تُركَّب في منتصف المرحاض على ارتفاع 1,000 إلى 1,100 مم تقريبًا من الأرض.")
proc("SPR-HND-MOD-030", "shattaf", "sanitary", "MOD", "Hand bidet sprayer (shattaf) with stop valve, chrome",
     "شطاف يدوي مع محبس، كروم", "shattaf", {},
     {"metal": FIT}, {"metal": CHRM}, MOD + ["warm_contemporary", "scandinavian", "modern_classic", "modern_arabic"], BATH, "economy", 320, C(),
     "Bidet sprayer set (shattaf), {dims}: brass angle stop valve with lever and wall flange, 1.2 m stainless double-lock hose, wall holder, ergonomic brass spray head with trigger; chrome (also matte black, brushed steel). Fix beside the WC at about 450 to 550 mm above the floor, on the cold (or blended) supply.",
     "طقم شطاف، {dims}: محبس زاوية من النحاس بذراع وغطاء جداري، وخرطوم ستانلس مزدوج القفل بطول 1.2 م، وحامل جداري، ورأس رش نحاسي مريح بزناد؛ كروم (متوفر أيضًا أسود مطفي وستانلس مصنفر). يُركَّب بجانب المرحاض على ارتفاع 450 إلى 550 مم تقريبًا من الأرض، على خط الماء البارد (أو المخلوط).")
proc("BSN-VSL-RND-042", "basin", "sanitary", "MOD", "Round countertop (vessel) basin, 42 cm",
     "مغسلة سطحية دائرية، 42 سم", "basin_vessel_round", {},
     {"ceramic": SAN + [SLT], "metal": FIT}, {"ceramic": CER, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian", "bohemian"], BATH, "mid", 650, C(0.6),
     "Countertop basin, {dims}: fine fireclay ceramic, gloss white, 6 mm thin rim, no overflow; supplied with a click-clack waste cap. Sits on a vanity top drilled for a 40 mm waste; pair with a tall or wall-mounted mixer.",
     "مغسلة سطحية، {dims}: سيراميك فاين فاير كلاي أبيض لامع، بحافة رفيعة 6 مم، بدون فتحة فائض؛ مع غطاء صرف كليك كلاك. توضع على سطح وحدة مثقوب لصرف 40 مم؛ تُستخدم مع خلاط مرتفع أو خلاط جداري.")
proc("BSN-VSL-REC-055", "basin", "sanitary", "MOD", "Rectangular countertop (vessel) basin, 55 cm",
     "مغسلة سطحية مستطيلة، 55 سم", "basin_vessel_rect", {},
     {"ceramic": SAN + [SLT], "metal": FIT}, {"ceramic": CER, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 750, C(0.6),
     "Countertop basin, {dims}: fine fireclay ceramic, gloss white, thin walls with soft inner corners and a flat bottom, no overflow; click-clack waste cap included. For a vanity top drilled for a 40 mm waste.",
     "مغسلة سطحية، {dims}: سيراميك فاين فاير كلاي أبيض لامع، بجدران رفيعة وزوايا داخلية ناعمة وقاع مستوٍ، بدون فتحة فائض؛ مع غطاء صرف كليك كلاك. لسطح وحدة مثقوب لصرف 40 مم.")
proc("BSN-WHG-MOD-060", "basin", "sanitary", "MOD", "Wall-hung basin with tap deck, 60 cm",
     "مغسلة معلّقة بسطح للخلاط، 60 سم", "basin_wall_hung", {},
     {"ceramic": SAN, "metal": FIT}, {"ceramic": CER, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian", "modern_classic"], BATH, "mid", 900, C(0.6),
     "Wall-hung basin, {dims}: vitreous china, gloss white, slim 10 mm edges, one tap hole on the back deck, concealed overflow; fixed with concealed wall bolts. Mount with the rim at 850 mm above the floor. Also fits as the top of the 80 cm white vanity.",
     "مغسلة معلّقة، {dims}: بورسلين صحي أبيض لامع، بحواف رفيعة 10 مم، وفتحة خلاط واحدة على السطح الخلفي، وفائض مخفي؛ تُثبَّت بمسامير جدارية مخفية. تُركَّب بحيث تكون الحافة على ارتفاع 850 مم من الأرض. تصلح أيضًا كسطح لوحدة 80 سم البيضاء.")
proc("BSN-MON-MOD-040", "basin", "sanitary", "MOD", "Freestanding monolith basin, stone resin",
     "مغسلة قائمة أسطوانية، حجر صناعي", "basin_monolith", {},
     {"ceramic": [SWH, SLT, CER], "metal": FIT}, {"ceramic": SWH, "metal": CHRM}, MOD + ["warm_contemporary"], BATH, "premium", 3900, C(0.6, 0.0, 0.2, 0.2),
     "Freestanding basin, {dims}: cast mineral composite (stone resin), matte white, gently tapered column with the bowl in its top, floor-connected waste hidden in the column; click-clack cap. Pair with a wall-mounted mixer. Needs floor waste and a wall supply positioned before tiling.",
     "مغسلة قائمة، {dims}: حجر صناعي (مركب معدني مصبوب) أبيض مطفي، عمود يضيق تدريجيًا والحوض في أعلاه، وصرف أرضي مخفي داخل العمود؛ مع غطاء كليك كلاك. تُستخدم مع خلاط جداري. تحتاج إلى تجهيز صرف أرضي وتغذية جدارية قبل التبليط.")
proc("TUB-FST-OVL-170", "bath", "sanitary", "MOD", "Freestanding oval bath, stone resin, 170 cm",
     "بانيو قائم بيضاوي، حجر صناعي، 170 سم", "bath_freestanding", {},
     {"ceramic": [SWH, CER, SLT], "metal": FIT}, {"ceramic": SWH, "metal": CHRM}, MOD + ["warm_contemporary", "modern_classic"], BATH, "luxury", 9500, C(0.7, 0.0, 0.3, 0.3),
     "Freestanding bath, {dims}: double-ended oval, cast mineral composite (stone resin), matte white, 20 mm rim, about 220 L to the overflow, slotted overflow and centre click-clack waste with a flexible trap. Pair with the floor-standing bath filler. Check the floor load (about 450 kg filled with a bather).",
     "بانيو قائم، {dims}: بيضاوي بظهرين متماثلين، من الحجر الصناعي (مركب معدني مصبوب) أبيض مطفي، حافة 20 مم، سعة 220 لترًا تقريبًا حتى الفائض، وفائض مشقوق وصرف كليك كلاك في الوسط مع سيفون مرن. يُستخدم مع خلاط البانيو الأرضي. يجب التحقق من تحمل الأرضية (حوالي 450 كجم وهو ممتلئ مع المستخدم).")
proc("TUB-BLT-REC-170", "bath", "sanitary", "MOD", "Built-in bath with tiled front panel, 170 x 75",
     "بانيو مدمج بلوح أمامي مبلّط، 170 × 75", "bath_built_in", {},
     {"ceramic": SAN, "tile": [TGR, TWH, WMB], "metal": FIT}, {"ceramic": CER, "tile": TGR, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian", "modern_classic"], BATH, "mid", 3900, C(0.7),
     "Built-in bath for an alcove, {dims}: 5 mm reinforced sanitary acrylic on an adjustable leg set, gloss white, slim deck, end waste and overflow; front apron built on site in moisture-resistant board and tiled to match the floor (shown in 60 x 120 grey porcelain). Price includes the bath, leg set and waste; the tiling is priced as tiling.",
     "بانيو مدمج لتجويف، {dims}: أكريليك صحي مقوّى 5 مم على طقم أرجل قابلة للضبط، أبيض لامع، بحافة رفيعة، وصرف وفائض عند الطرف؛ اللوح الأمامي يُنفَّذ في الموقع من ألواح مقاومة للرطوبة ويُبلَّط مثل الأرضية (معروض ببورسلين رمادي 60 × 120). السعر يشمل البانيو وطقم الأرجل والصرف؛ التبليط يُسعَّر كأعمال بلاط.")
proc("STY-SLT-MOD-120", "shower_tray", "sanitary", "MOD", "Low-profile shower tray with linear drain, slate texture, 120 x 90",
     "قاعدة دش منخفضة بتصريف خطي، ملمس أردواز، 120 × 90", "shower_tray", {},
     {"body": [SLT, SWH], "metal": FIT}, {"body": SLT, "metal": SST}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 1750, C(0.6),
     "Shower tray, {dims}: 30 mm low-profile stone resin with a slate-texture anti-slip surface, anthracite, falls to a linear drain along the back with a brushed stainless grate; can be cut to size on site. Lay flush with the floor tiles or on top.",
     "قاعدة دش، {dims}: حجر صناعي منخفض بسماكة 30 مم بسطح مانع للانزلاق بملمس الأردواز، لون أنثراسايت، بميل نحو تصريف خطي على طول الجهة الخلفية مع شبكة ستانلس مصنفر؛ قابلة للقص في الموقع. تُركَّب مستوية مع بلاط الأرضية أو فوقه.")
proc("SHS-WLK-MOD-120", "shower_screen", "sanitary", "MOD", "Walk-in shower screen, 8 mm glass, matte black fittings, 120 cm",
     "حاجز دش مفتوح (ووك إن)، زجاج 8 مم، إكسسوارات سوداء مطفية، 120 سم", "shower_walk_in", {},
     {"glass": [GLS, BRZ], "metal": FIT}, {"glass": GLS, "metal": MBK}, MOD + ["warm_contemporary", "scandinavian"], BATH, "premium", 2600, C(),
     "Walk-in shower screen, {dims}: 8 mm toughened safety glass (EN 12150) with an easy-clean coating, 1,200 x 2,000 mm panel in a wall U-channel, 900 mm stabiliser bar to the side wall, matte black profile and bar (also chrome, brushed steel, brass). Leaves a 900 mm open entry; set on a level floor or tray.",
     "حاجز دش مفتوح، {dims}: زجاج أمان مقسّى 8 مم (EN 12150) بطبقة سهلة التنظيف، لوح 1,200 × 2,000 مم في قناة جدارية على شكل U، وذراع تثبيت 900 مم إلى الجدار الجانبي، وقناة وذراع بالأسود المطفي (متوفر أيضًا كروم وستانلس مصنفر ونحاسي). يترك مدخلًا مفتوحًا بعرض 900 مم؛ يُركَّب على أرضية مستوية أو على قاعدة الدش.")
proc("SHE-HNG-MOD-090", "shower_enclosure", "sanitary", "MOD", "Corner shower enclosure with hinged door, 90 x 90",
     "كابينة دش ركنية بباب مفصلي، 90 × 90", "shower_corner", {},
     {"glass": [GLS, BRZ], "metal": FIT}, {"glass": GLS, "metal": CHRM}, MOD + ["warm_contemporary", "scandinavian", "modern_classic"], BATH, "premium", 4200, C(0.6),
     "Corner shower enclosure, {dims}: 8 mm toughened safety glass with easy-clean coating, 600 mm outward-opening hinged door with a fixed panel and a fixed 900 mm side panel, solid brass hinges and clamps, 400 mm bar handle; chrome (also matte black). For a 900 x 900 tray or a level tiled floor; walls on the back and right.",
     "كابينة دش ركنية، {dims}: زجاج أمان مقسّى 8 مم بطبقة سهلة التنظيف، باب مفصلي 600 مم يفتح للخارج مع لوح ثابت، ولوح جانبي ثابت 900 مم، ومفصلات ومشابك من النحاس المصمت، ومقبض طولي 400 مم؛ كروم (متوفر أيضًا أسود مطفي). لقاعدة 900 × 900 أو أرضية مبلطة مستوية؛ الجداران من الخلف واليمين.")

# ================================================================== MIXERS / SHOWERS
proc("MXB-TAL-MOD-030", "basin_mixer", "sanitary", "MOD", "Tall single-lever basin mixer for vessel basins, chrome",
     "خلاط مغسلة مرتفع بذراع واحدة للمغاسل السطحية، كروم", "mixer_basin_tall", {},
     {"metal": FIT}, {"metal": CHRM}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 1150, C(),
     "Tall basin mixer, {dims}: solid brass body, 35 mm ceramic cartridge, curved spout with 160 mm reach and an aerator limited to 5 L/min, flexible tails; chrome (also matte black, brushed steel, brushed brass). Deck-mounted beside or behind a vessel basin.",
     "خلاط مغسلة مرتفع، {dims}: جسم من النحاس المصمت، خرطوشة سيراميك 35 مم، صنبور منحنٍ بمدى 160 مم ومهوٍّ محدد بتدفق 5 لتر/دقيقة، ووصلات مرنة؛ كروم (متوفر أيضًا أسود مطفي وستانلس مصنفر ونحاسي مصنفر). يُركَّب على السطح بجانب أو خلف المغسلة السطحية.")
proc("MXB-SHT-MOD-016", "basin_mixer", "sanitary", "MOD", "Compact single-lever basin mixer, matte black",
     "خلاط مغسلة قصير بذراع واحدة، أسود مطفي", "mixer_basin_short", {},
     {"metal": FIT}, {"metal": MBK}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 850, C(),
     "Basin mixer, {dims}: solid brass body, 35 mm ceramic cartridge, straight spout with 120 mm reach, flow limited to 5 L/min, click-clack-ready (no pull rod); matte black (also chrome, brushed steel, brushed brass). For basins with a tap hole or a drilled vanity top.",
     "خلاط مغسلة، {dims}: جسم من النحاس المصمت، خرطوشة سيراميك 35 مم، صنبور مستقيم بمدى 120 مم، وتدفق محدد بـ 5 لتر/دقيقة، يناسب صرف الكليك كلاك (بدون ذراع سحب)؛ أسود مطفي (متوفر أيضًا كروم وستانلس مصنفر ونحاسي مصنفر). للمغاسل ذات فتحة الخلاط أو لسطح وحدة مثقوب.")
proc("MXW-WAL-MOD-020", "basin_mixer", "sanitary", "MOD", "Wall-mounted basin mixer, spout 200 mm, matte black",
     "خلاط مغسلة جداري، صنبور 200 مم، أسود مطفي", "mixer_wall_spout", {},
     {"metal": FIT}, {"metal": MBK}, MOD + ["warm_contemporary", "scandinavian", "modern_classic"], BATH, "premium", 1550, C(),
     "Wall-mounted basin mixer, {dims}: separate 200 mm flat spout and lever on round plates, concealed brass body (included, set in the wall before tiling); matte black (also chrome, brushed steel, brushed brass). Set the spout 150 to 200 mm above the basin rim.",
     "خلاط مغسلة جداري، {dims}: صنبور مسطح 200 مم وذراع منفصلان على غطاءين دائريين، وجسم نحاسي مخفي (مشمول، يُركَّب في الجدار قبل التبليط)؛ أسود مطفي (متوفر أيضًا كروم وستانلس مصنفر ونحاسي مصنفر). يُركَّب الصنبور أعلى حافة المغسلة بمسافة 150 إلى 200 مم.")
proc("SHW-THM-MOD-300", "shower_system", "sanitary", "MOD", "Thermostatic shower column, 300 mm head and hand shower, chrome",
     "عمود دش بخلاط ثرموستاتي، رأس 300 مم ودش يدوي، كروم", "shower_thermo", {},
     {"metal": FIT, "head": FIT}, {"metal": CHRM, "head": CHRM}, MOD + ["warm_contemporary", "scandinavian", "modern_classic"], BATH, "premium", 2900, C(0.6),
     "Exposed thermostatic shower system, {dims}: bar thermostat with 38 C safety stop and a diverter knob, riser with a swivel arm, 300 mm round overhead shower, single-spray hand shower on a height slider with a 1.5 m hose; chrome (also matte black). Fix the thermostat at about 1,000 to 1,100 mm above the floor on 150 mm centres.",
     "نظام دش ظاهر بخلاط ثرموستاتي، {dims}: خلاط ثرموستاتي أفقي بقفل أمان عند 38 درجة ومقبض تحويل، وعمود رأسي بذراع دوّارة، ورأس دش علوي دائري 300 مم، ودش يدوي على منزلق قابل للضبط مع خرطوم 1.5 م؛ كروم (متوفر أيضًا أسود مطفي). يُركَّب الخلاط على ارتفاع 1,000 إلى 1,100 مم تقريبًا من الأرض وبين مركزي الوصلتين 150 مم.")
proc("SHW-RAN-MOD-400", "shower_head", "sanitary", "MOD", "Ceiling rain shower 400 x 400, brushed stainless",
     "دش مطري سقفي 400 × 400، ستانلس مصنفر", "shower_rain_ceiling", {},
     {"metal": FIT, "head": FIT}, {"metal": SST, "head": SST}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 1600, C(),
     "Ceiling rain shower, {dims}: 400 x 400 mm, 8 mm-thin stainless steel head with anti-limescale silicone nozzles, 150 mm ceiling arm with flange; brushed stainless (also chrome, matte black). Needs a concealed thermostatic valve (priced separately) and a ceiling supply.",
     "دش مطري سقفي، {dims}: رأس 400 × 400 مم من الستانلس ستيل بسماكة 8 مم مع فتحات سيليكون مانعة للتكلس، وذراع سقفي 150 مم مع غطاء؛ ستانلس مصنفر (متوفر أيضًا كروم وأسود مطفي). يحتاج إلى خلاط ثرموستاتي مخفي (يُسعَّر منفصلًا) وتغذية من السقف.")
proc("MXF-FST-MOD-090", "bath_filler", "sanitary", "MOD", "Floor-standing bath filler with hand shower, chrome",
     "خلاط بانيو أرضي مع دش يدوي، كروم", "bath_filler", {},
     {"metal": FIT}, {"metal": CHRM}, MOD + ["warm_contemporary", "modern_classic"], BATH, "premium", 3400, C(),
     "Floor-standing bath mixer, {dims}: brass column on a floor flange with a concealed floor kit (included), swan spout with 180 mm reach, single-lever cartridge with diverter, hand shower in a cradle with a 1.25 m hose; chrome (also matte black, brushed steel). Place beside the freestanding bath, spout over the rim.",
     "خلاط بانيو أرضي، {dims}: عمود نحاسي على قاعدة أرضية مع طقم تأسيس أرضي مخفي (مشمول)، وصنبور على شكل عنق البجعة بمدى 180 مم، وخرطوشة بذراع واحدة مع محوّل، ودش يدوي في حامل مع خرطوم 1.25 م؛ كروم (متوفر أيضًا أسود مطفي وستانلس مصنفر). يوضع بجانب البانيو القائم والصنبور فوق الحافة.")
proc("DRN-LIN-MOD-080", "floor_drain", "sanitary", "MOD", "Linear shower drain, slotted grate, 80 cm",
     "تصريف دش خطي بشبكة مشقوقة، 80 سم", "drain_linear", {},
     {"metal": FIT}, {"metal": SST}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 650, C(),
     "Linear shower drain, {dims} (grate): AISI 304 brushed stainless, slotted grate on a channel body with an odour trap (about 0.6 L/s), adjustable feet and a waterproofing flange. For walk-in showers with the floor laid to one fall.",
     "تصريف دش خطي، {dims} (الشبكة): ستانلس ستيل 304 مصنفر، شبكة مشقوقة على قناة مع مانع روائح (حوالي 0.6 لتر/ثانية)، وأرجل قابلة للضبط وحافة للعزل المائي. لأماكن الدش المفتوحة مع أرضية بميل في اتجاه واحد.")

# ================================================================== FURNITURE
proc("VAN-WHG-OAK-140", "vanity", "furniture", "MOD", "Wall-hung double vanity, oak, stone top, 140 cm",
     "وحدة مغسلة مزدوجة معلّقة، بلوط، سطح حجري، 140 سم", "vanity_double_oak", {},
     {"wood": WOODS + LAQ, "top": TOPS}, {"wood": OAK, "top": WMB}, MOD + ["warm_contemporary", "scandinavian"], BATH, "premium", 7800, C(0.7),
     "Wall-hung double vanity, {dims}: moisture-resistant board carcass in oak veneer with a matt lacquer, four push-to-open drawers on soft-close runners (utility cut-outs at the back), 12 mm stone top drilled for two vessel basins (basins and mixers priced separately). Mount with the top at about 850 mm.",
     "وحدة مغسلة مزدوجة معلّقة، {dims}: هيكل من ألواح مقاومة للرطوبة بقشرة البلوط وورنيش مطفي، وأربعة أدراج تُفتح بالضغط على مجارٍ بإغلاق هادئ (مع فتحات للتمديدات في الخلف)، وسطح حجري 12 مم مثقوب لمغسلتين سطحيتين (المغاسل والخلاطات تُسعَّر منفصلة). يُركَّب بحيث يكون السطح على ارتفاع 850 مم تقريبًا.",
     vgrain=None)
proc("VAN-WHG-WHT-080", "vanity", "furniture", "MOD", "Wall-hung vanity with ceramic basin top, matte white, 80 cm",
     "وحدة مغسلة معلّقة بسطح مغسلة سيراميك، أبيض مطفي، 80 سم", "vanity_single_white", {},
     {"body": LAQ + WOODS, "ceramic": SAN, "metal": FIT}, {"body": PWH, "ceramic": CER, "metal": CHRM}, MOD + ["scandinavian", "warm_contemporary"], BATH, "mid", 3200, C(0.6),
     "Wall-hung vanity, {dims}: moisture-resistant board carcass in matt white lacquer, two push-to-open soft-close drawers (the top one U-shaped round the trap), integrated vitreous-china basin top with one tap hole and a click-clack waste. Mount with the rim at about 850 mm.",
     "وحدة مغسلة معلّقة، {dims}: هيكل من ألواح مقاومة للرطوبة بورنيش أبيض مطفي، ودرجان يُفتحان بالضغط بإغلاق هادئ (العلوي على شكل U حول السيفون)، وسطح مغسلة مدمج من البورسلين الصحي بفتحة خلاط واحدة وصرف كليك كلاك. يُركَّب بحيث تكون الحافة على ارتفاع 850 مم تقريبًا.")
proc("VAN-LEG-WAL-100", "vanity", "furniture", "MOD", "Floor-standing vanity on black steel frame, walnut, marble top, 100 cm",
     "وحدة مغسلة أرضية على إطار حديد أسود، جوز، سطح رخام، 100 سم", "vanity_legs_walnut", {},
     {"wood": WOODS + LAQ, "frame": [BLK, MBK, BRS, SST], "top": TOPS, "metal": FIT}, {"wood": WAL, "frame": MBK, "top": BMB, "metal": MBK}, MOD + ["warm_contemporary"], BATH, "premium", 6200, C(0.7),
     "Floor-standing vanity, {dims}: 20 mm square steel frame in matte black powder coat with a lower towel shelf, two walnut-veneer drawers on soft-close runners with slim bar pulls, 20 mm honed marble top drilled for one vessel basin (shown in black marble). Adjustable feet; fix to the wall with two brackets.",
     "وحدة مغسلة أرضية، {dims}: إطار من الحديد المربع 20 مم مطلي بالبودرة أسود مطفي مع رف سفلي للمناشف، ودرجان بقشرة الجوز على مجارٍ بإغلاق هادئ ومقابض رفيعة، وسطح رخام مطفي 20 مم مثقوب لمغسلة سطحية واحدة (معروض بالرخام الأسود). أرجل قابلة للضبط؛ تُثبَّت بالجدار بكوابيل.")
proc("COL-TAL-OAK-040", "bath_column", "furniture", "MOD", "Wall-hung tall bathroom column, oak, 160 cm",
     "دولاب حمام طولي معلّق، بلوط، 160 سم", "column_tall", {},
     {"wood": WOODS + LAQ}, {"wood": OAK}, MOD + ["warm_contemporary", "scandinavian"], BATH, "mid", 2100, C(0.5),
     "Tall wall-hung column, {dims}: moisture-resistant board in oak veneer with a matt lacquer, one push-to-open door (left or right hand), four adjustable glass shelves inside (not modelled); hang 250 to 300 mm off the floor to match the vanity.",
     "دولاب طولي معلّق، {dims}: ألواح مقاومة للرطوبة بقشرة البلوط وورنيش مطفي، وباب واحد يُفتح بالضغط (يمين أو يسار)، وأربعة أرفف زجاجية قابلة للضبط في الداخل (غير ممثلة في النموذج)؛ يُعلَّق على ارتفاع 250 إلى 300 مم من الأرض ليتماشى مع وحدة المغسلة.")
proc("MRC-LED-MOD-080", "mirror_cabinet", "furniture", "MOD", "Mirror cabinet with LED under-light, 80 cm",
     "دولاب مرآة بإضاءة LED سفلية، 80 سم", "mirror_cabinet", {},
     {"body": LAQ + WOODS, "glass": [MIR], "bulb": [BLB]}, {"body": PWH, "glass": MIR, "bulb": BLB}, MOD + ["scandinavian", "warm_contemporary"], BATH, "mid", 2400, C(0.5),
     "Mirror cabinet, {dims}: two double-sided mirrored doors on soft-close hinges, glass shelves and a USB/shaver socket inside, IP44 LED strip (4000 K) lighting the basin from below; matt white carcass. Hang with the top at about 1,900 to 2,000 mm.",
     "دولاب مرآة، {dims}: بابان بمرايا على الوجهين بمفصلات إغلاق هادئ، وأرفف زجاجية ومقبس USB وماكينة حلاقة في الداخل، وشريط LED بحماية IP44 (4000 كلفن) يضيء المغسلة من الأسفل؛ هيكل أبيض مطفي. يُعلَّق بحيث يكون أعلاه على ارتفاع 1,900 إلى 2,000 مم تقريبًا.")
proc("MIR-LED-RND-070", "mirror", "decor", "MOD", "Round backlit LED mirror with demister, 70 cm",
     "مرآة دائرية بإضاءة LED خلفية ومزيل ضباب، 70 سم", "mirror_round_led", {},
     {"glass": [MIR], "back": [PBK, PWH, MBK], "bulb": [BLB]}, {"glass": MIR, "back": PBK, "bulb": BLB}, MOD + ["warm_contemporary", "scandinavian", "bohemian"], BATH + ["entrance", "master_bedroom"], "mid", 1250, C(),
     "Backlit mirror, {dims}: 5 mm copper-free silver mirror, IP44 LED halo behind (3000 K / 4000 K switchable, touch sensor), heated demister pad; floats 35 mm off the wall on a hidden bracket. Centre about 1,600 mm above the floor over the basin.",
     "مرآة بإضاءة خلفية، {dims}: مرآة فضية 5 مم خالية من النحاس، وهالة LED خلفية بحماية IP44 (3000/4000 كلفن قابلة للتبديل، بحساس لمس)، ووسادة تدفئة لإزالة الضباب؛ تبرز 35 مم عن الجدار على حامل مخفي. يكون مركزها على ارتفاع 1,600 مم تقريبًا فوق المغسلة.")
proc("MIR-FRM-REC-060", "mirror", "decor", "MOD", "Rectangular mirror, slim matte-black frame, 60 x 90",
     "مرآة مستطيلة بإطار رفيع أسود مطفي، 60 × 90", "mirror_framed", {},
     {"glass": [MIR], "frame": [MBK, BLK, BRS, CHRM, SST]}, {"glass": MIR, "frame": MBK}, MOD + ["scandinavian", "warm_contemporary"], BATH + ["entrance", "master_bedroom", "children_bedroom"], "economy", 650, C(),
     "Framed mirror, {dims}: 5 mm copper-free silver mirror in a 12 mm aluminium frame, matte black powder coat (also brass, chrome, brushed steel); hangs portrait or landscape on two hidden keyhole brackets.",
     "مرآة بإطار، {dims}: مرآة فضية 5 مم خالية من النحاس في إطار ألومنيوم 12 مم مطلي بالبودرة أسود مطفي (متوفر أيضًا نحاسي وكروم وستانلس مصنفر)؛ تُعلَّق عموديًا أو أفقيًا على حاملين مخفيين.")
proc("SHL-TWL-MOD-060", "wall_shelf", "furniture", "MOD", "Oak wall shelf with towel rail, black steel brackets, 60 cm",
     "رف جداري من البلوط مع علاقة مناشف، كوابيل حديد أسود، 60 سم", "shelf_towel", {},
     {"wood": WOODS, "metal": [MBK, BLK, BRS, CHRM, SST]}, {"wood": OAK, "metal": MBK}, MOD + ["scandinavian", "warm_contemporary", "bohemian"], BATH, "economy", 450, C(),
     "Wall shelf, {dims}: 22 mm solid oak board, oiled for humid rooms, on two folded steel brackets with a 16 mm towel rail under the board; matte black powder coat. Fix to masonry with four plugs and screws.",
     "رف جداري، {dims}: لوح بلوط مصمت 22 مم مزيّت للغرف الرطبة، على كابولين من الحديد المثني مع علاقة مناشف 16 مم أسفل اللوح؛ مطلي بالبودرة أسود مطفي. يُثبَّت في الجدار بأربعة مسامير وفيشر.")
proc("STL-BTH-OAK-045", "stool", "furniture", "MOD", "Slatted oak bath stool",
     "كرسي حمام صغير بشرائح من البلوط", "stool_bath", {},
     {"wood": WOODS}, {"wood": OAK}, MOD + ["scandinavian", "warm_contemporary", "bohemian"], BATH + ["children_bedroom"], "economy", 520, C(),
     "Bath stool, {dims}: solid oak slats and legs, mortise-and-tenon joints, finished with hard-wax oil for wet areas; seat at 450 mm. Use in the shower area or as a bedside step.",
     "كرسي حمام صغير، {dims}: شرائح وأرجل من البلوط المصمت، بوصلات نقر ولسان، ومشطب بزيت الشمع الصلب للأماكن الرطبة؛ ارتفاع المقعد 450 مم. يُستخدم في منطقة الدش أو كدرجة بجانب السرير.")
proc("HMP-OAK-MOD-040", "hamper", "furniture", "MOD", "Laundry hamper, oak frame with linen bag",
     "سلة غسيل بإطار بلوط وكيس كتان", "hamper", {},
     {"wood": WOODS, "fabric": [LIN, OAT, TRG]}, {"wood": OAK, "fabric": LIN}, MOD + ["scandinavian", "warm_contemporary", "bohemian"], BATH + ["master_bedroom", "children_bedroom"], "economy", 480, C(),
     "Laundry hamper, {dims}: solid oak frame with oiled finish, removable washed-linen bag (about 60 L) on a top rail, so the bag lifts out to carry.",
     "سلة غسيل، {dims}: إطار من البلوط المصمت بتشطيب زيتي، وكيس من الكتان المغسول قابل للفك (حوالي 60 لترًا) معلّق على إطار علوي، يُرفع الكيس لحمله.")

# ================================================================== LIGHTING
proc("WSC-BAR-MOD-060", "sconce", "lighting", "MOD", "IP44 LED bar light for above a mirror, chrome, 60 cm",
     "إضاءة LED طولية فوق المرآة بحماية IP44، كروم، 60 سم", "light_bar", {},
     {"metal": FIT, "bulb": [BLB]}, {"metal": CHRM, "bulb": BLB}, MOD + ["scandinavian", "warm_contemporary"], BATH, "economy", 380, C(),
     "Mirror light, {dims}: aluminium body, chrome (also matte black, brushed steel), opal diffuser, 9 W LED (about 900 lm, 4000 K, CRI 90), IP44 for zone 2. Fix centred above the mirror at about 1,950 to 2,000 mm.",
     "إضاءة فوق المرآة، {dims}: جسم من الألومنيوم بتشطيب كروم (متوفر أيضًا أسود مطفي وستانلس مصنفر)، وناشر ضوء أوبال، وLED بقدرة 9 واط (حوالي 900 لومن، 4000 كلفن، CRI 90)، بحماية IP44 للمنطقة 2. تُركَّب في منتصف المرآة من الأعلى على ارتفاع 1,950 إلى 2,000 مم تقريبًا.")
proc("DLT-REC-MOD-009", "downlight", "lighting", "MOD", "Recessed IP65 LED downlight, 90 mm",
     "سبوت LED غاطس بحماية IP65، 90 مم", "downlight", {},
     {"metal": [PWH, MBK, CHRM, SST], "bulb": [BLB]}, {"metal": PWH, "bulb": BLB}, MOD + ["scandinavian", "warm_contemporary", "modern_classic"], BATH + ["entrance", "living", "children_bedroom", "master_bedroom", "home_office"], "economy", 140, C(),
     "Recessed downlight, {dims} (trim): die-cast aluminium, white trim (also black, chrome), frosted lens, 7 W LED (about 600 lm, 3000 K, CRI 90, 60 degree beam), IP65 for the shower zone, fire-rated; needs a 70 mm cut-out and 70 mm of ceiling void. (Thumbnail shown face-up.)",
     "سبوت غاطس، {dims} (الإطار): ألومنيوم مصبوب، إطار أبيض (متوفر أيضًا أسود وكروم)، وعدسة مصنفرة، وLED بقدرة 7 واط (حوالي 600 لومن، 3000 كلفن، CRI 90، زاوية 60 درجة)، بحماية IP65 لمنطقة الدش، ومقاوم للحريق؛ يحتاج فتحة 70 مم وفراغ سقف 70 مم. (الصورة المصغرة معروضة والوجه لأعلى.)", thumb={"flip": True})
proc("PND-OPL-MOD-015", "pendant", "lighting", "MOD", "Small opal-glass globe pendant, IP44, 15 cm",
     "إضاءة معلّقة صغيرة بكرة زجاج أوبال، IP44، 15 سم", "pendant_opal", {},
     {"metal": FIT, "glass": [OPL], "bulb": [BLB]}, {"metal": CHRM, "glass": OPL, "bulb": BLB}, MOD + ["scandinavian", "warm_contemporary", "modern_classic"], BATH + ["master_bedroom", "dining", "entrance"], "economy", 550, C(),
     "Pendant, {dims}: 150 mm mouth-blown opal glass globe, chrome cap and canopy (also matte black, brass), 600 mm drop on a white fabric cable (cut to length), G9 LED 3 W warm white, IP44. Hang in pairs either side of the mirror, outside zones 0 and 1.",
     "إضاءة معلّقة، {dims}: كرة من زجاج الأوبال المنفوخ يدويًا بقطر 150 مم، مع غطاء علوي وقاعدة سقفية كروم (متوفر أيضًا أسود مطفي ونحاسي)، وتدلٍّ 600 مم بكابل قماشي أبيض (يُقص حسب الطول)، ولمبة G9 LED بقدرة 3 واط أبيض دافئ، بحماية IP44. تُعلَّق كزوج على جانبي المرآة خارج المنطقتين 0 و1.")

# ================================================================== ACCESSORIES / TEXTILES
proc("TWR-LAD-MOD-120", "towel_radiator", "decor", "MOD", "Electric heated towel ladder, matte black, 50 x 120",
     "مدفأة مناشف كهربائية على شكل سلم، أسود مطفي، 50 × 120", "towel_ladder", {},
     {"metal": [MBK, CHRM, SST, PWH]}, {"metal": MBK}, MOD + ["scandinavian", "warm_contemporary"], BATH, "mid", 1500, C(),
     "Heated towel rail, {dims}: steel ladder with 25 mm uprights and nine 17 mm bars, matte black (also chrome, brushed steel, white), dry electric element (about 100 W) with a timer, IP44; hard-wired through a fused spur outside zones 0 and 1.",
     "مدفأة مناشف، {dims}: سلم من الحديد بقائمين 25 مم وتسعة أذرع 17 مم، أسود مطفي (متوفر أيضًا كروم وستانلس مصنفر وأبيض)، وعنصر تسخين كهربائي جاف (حوالي 100 واط) مع مؤقت، بحماية IP44؛ يُوصَّل كهربائيًا بشكل ثابت عبر نقطة بفيوز خارج المنطقتين 0 و1.")
proc("TWB-BAR-MOD-060", "towel_bar", "decor", "MOD", "Towel bar, chrome, 60 cm",
     "علاقة مناشف طولية، كروم، 60 سم", "towel_bar", {},
     {"metal": FIT}, {"metal": CHRM}, MOD + ["scandinavian", "warm_contemporary", "modern_classic"], BATH, "economy", 260, C(),
     "Towel bar, {dims}: solid brass, chrome plated (also matte black, brushed steel, brushed brass), concealed fixings. Fix at about 1,100 to 1,200 mm above the floor.",
     "علاقة مناشف، {dims}: نحاس مصمت مطلي بالكروم (متوفر أيضًا أسود مطفي وستانلس مصنفر ونحاسي مصنفر)، بتثبيت مخفي. تُركَّب على ارتفاع 1,100 إلى 1,200 مم تقريبًا من الأرض.")
proc("TRH-ARM-MOD-016", "roll_holder", "decor", "MOD", "Toilet roll holder, matte black",
     "حامل ورق تواليت، أسود مطفي", "roll_holder", {},
     {"metal": FIT, "paper": [PAP]}, {"metal": MBK, "paper": PAP}, MOD + ["scandinavian", "warm_contemporary"], BATH, "economy", 190, C(),
     "Toilet roll holder, {dims}: solid brass L-arm on a square plate, matte black (also chrome, brushed steel, brushed brass), concealed fixing. Fix about 700 mm above the floor, within reach of the WC.",
     "حامل ورق تواليت، {dims}: ذراع على شكل L من النحاس المصمت على قاعدة مربعة، أسود مطفي (متوفر أيضًا كروم وستانلس مصنفر ونحاسي مصنفر)، بتثبيت مخفي. يُركَّب على ارتفاع 700 مم تقريبًا من الأرض في متناول اليد من المرحاض.")
proc("ACC-VAN-MOD-026", "vanity_set", "decor", "MOD", "Vanity set on marble tray: soap dispenser and tumbler",
     "طقم إكسسوارات مغسلة على صينية رخام: موزع صابون وكوب", "vanity_set", {},
     {"ceramic": [SWH, CER, SLT], "metal": FIT, "stone": TOPS}, {"ceramic": SWH, "metal": CHRM, "stone": WMB}, MOD + ["scandinavian", "warm_contemporary", "modern_classic"], BATH, "economy", 340, C(),
     "Vanity set, {dims}: matte stone-resin soap dispenser (about 300 ml) with a chrome pump and a matching tumbler on a honed marble tray.",
     "طقم إكسسوارات، {dims}: موزع صابون من الحجر الصناعي المطفي (حوالي 300 مل) بمضخة كروم وكوب مطابق على صينية من الرخام المطفي.")
proc("TWL-STK-MOD-036", "towels", "textiles", "MOD", "Folded cotton towels, set of two bath and two hand towels",
     "مناشف قطن مطوية، طقم منشفتين للاستحمام ومنشفتين لليد", "towels_stack", {},
     {"fabric": [TRY, TRG]}, {"fabric": TRY}, MOD + ["scandinavian", "warm_contemporary", "modern_classic", "bohemian"], BATH, "economy", 290, C(),
     "Towel set, {dims} (folded stack): 600 g/m2 combed-cotton terry, two bath towels 70 x 140 cm and two hand towels 50 x 90 cm, white (also stone grey). Shown folded on a shelf or stool.",
     "طقم مناشف، {dims} (مطوية فوق بعضها): قطن ممشط بوبر حلقي 600 جم/م²، منشفتان للاستحمام 70 × 140 سم ومنشفتان لليد 50 × 90 سم، أبيض (متوفر أيضًا رمادي حجري). معروضة مطوية على رف أو كرسي.")
proc("BMT-TRY-MOD-080", "bath_mat", "textiles", "MOD", "Cotton terry bath mat, stone grey, 50 x 80",
     "دواسة حمام قطن بوبر حلقي، رمادي حجري، 50 × 80", "bath_mat", {},
     {"fabric": [TRG, TRY]}, {"fabric": TRG}, MOD + ["scandinavian", "warm_contemporary", "modern_classic", "bohemian"], BATH, "economy", 160, C(),
     "Bath mat, {dims}: heavy 1,000 g/m2 cotton terry with a non-slip backing, stone grey (also white); machine washable.",
     "دواسة حمام، {dims}: قطن ثقيل بوبر حلقي 1,000 جم/م² مع ظهر مانع للانزلاق، رمادي حجري (متوفر أيضًا أبيض)؛ قابلة للغسل في الغسالة.")

# ================================================================== ARCHITECTURAL
proc("NIC-REC-MOD-060", "niche", "architectural", "MOD", "Recessed tiled shower niche with steel trims, 60 x 30",
     "تجويف دش غاطس مبلّط بحواف ستانلس، 60 × 30", "niche", {},
     {"tile": [TGR, TWH, WMB, BMB], "metal": FIT}, {"tile": TGR, "metal": SST}, MOD + ["scandinavian", "warm_contemporary", "modern_classic"], BATH, "mid", 1100, C(),
     "Shower niche, {dims}: prefabricated waterproof foam-board niche box, set into the stud or block wall, tiled inside to match the walls (shown in 60 x 120 grey porcelain) and edged with brushed stainless trims. Supply and install, including waterproofing and tiling of the niche.",
     "تجويف دش، {dims}: صندوق تجويف جاهز من ألواح فوم مقاومة للماء، يُركَّب داخل الجدار الخفيف أو البلوك، ويُبلَّط من الداخل مثل الجدران (معروض ببورسلين رمادي 60 × 120) بحواف من الستانلس المصنفر. شامل التوريد والتركيب، ويشمل العزل المائي وتبليط التجويف.")

assert len(items) == 40, len(items)
codes = [i["code"] for i in items]; assert len(set(codes)) == 40
json.dump({"batch": "16-bathroom-modern", "items": items}, open(os.path.join(HERE, "batch_16_bath_modern.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
