"""Writes batch_18_bath_classic.json (bathroom, modern classic, 40 items).
Kept as a script so the spec stays readable; run: python3 -I catalogue/specs/make_batch_18.py
All 40 are procedural designs (owned), from tools/procedural/bath_classic.py (new), and
tools/procedural/bath_modern.py and bath_warm.py (re-sized / re-finished). Bathrooms were
added at the client's request (batches 16 to 18).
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
BSA, NKL, NVY, CHK, HRB, WAF, RTN = "MAT-MET-BSA-001", "MAT-MET-NKL-001", "MAT-PNT-NVY-001", "MAT-TIL-CHK-001", "MAT-TIL-HRB-001", "MAT-FAB-WAF-001", "MAT-RTN-NAT-011"
CLS = ["modern_classic"]
BATH = ["bathroom"]
FIT = [BSA, NKL, BRS, CHRM, BBZ, MBK]                    # fittings finishes (aged brass, polished nickel first)
SAN = [CER, SWH, SND]
WOODS = [OAK, WAL, SMK, WOK]
LAQ = [NVY, PWH, GRG, CHR, PBK]
TOPS = [WMB, BMB, CRM, TRV]
TILES = [CHK, HRB, WMB, TWH]
items = []


def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, vgrain=None, mod="bath_classic", thumb=None):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    extra = {"thumb": thumb} if thumb else {}
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d), **extra})


BM, BW = "bath_modern", "bath_warm"
ALL = ["bathroom"]
# ================================================================== SANITARYWARE
proc("WCC-CPL-CLS-065", "wc_close_coupled", "sanitary", "CLS", "Close-coupled WC with cistern, traditional form",
     "مرحاض أرضي متصل بالسيفون، تصميم كلاسيكي", "wc_close_coupled", {},
     {"ceramic": [CER, SWH], "seat": [CER, PWH, NVY], "metal": FIT}, {"ceramic": CER, "seat": CER, "metal": BSA}, CLS + ["modern_arabic"], BATH, "mid", 2600, C(0.6, 0.0, 0.2, 0.2),
     "Close-coupled floor-standing WC, {dims}: vitreous china, gloss white, traditional pedestal pan with a moulded foot and a rimless bowl, back-to-wall outlet (P-trap, 180 mm set-out); ceramic cistern with a stepped lid, 6/3 L dual flush operated by a lever in aged brass; slim soft-close seat and lid. Pan rim at 400 mm.",
     "مرحاض أرضي متصل بالسيفون، {dims}: بورسلين صحي أبيض لامع، قاعدة كلاسيكية بقدم مشغولة وحوض بدون حافة داخلية، مخرج خلفي للحائط (P، بُعد 180 مم)؛ سيفون خزفي بغطاء متدرج، دفق مزدوج 6/3 لتر بذراع نحاسي معتّق؛ مقعد وغطاء رفيعان بإغلاق هادئ. ارتفاع الحافة 400 مم.")
proc("SPR-HND-CLS-030", "shattaf", "sanitary", "CLS", "Hand bidet sprayer (shattaf) with stop valve, aged brass",
     "شطاف يدوي مع محبس، نحاسي معتّق", "shattaf", {},
     {"metal": FIT}, {"metal": BSA}, CLS + ["modern_arabic", "warm_contemporary"], BATH, "economy", 420, C(),
     "Bidet sprayer set (shattaf), {dims}: brass angle stop valve with wall flange, 1.2 m double-lock hose, wall holder and brass spray head with trigger, aged brass finish (also polished nickel, chrome). Fix beside the WC at about 450 to 550 mm above the floor.",
     "طقم شطاف، {dims}: محبس زاوية نحاسي بغطاء جداري، وخرطوم مزدوج القفل بطول 1.2 م، وحامل جداري، ورأس رش نحاسي بزناد، تشطيب نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). يُركَّب بجانب المرحاض على ارتفاع 450 إلى 550 مم تقريبًا.", mod=BM)
proc("BSN-PED-CLS-060", "basin", "sanitary", "CLS", "Traditional pedestal basin, three tap holes, 60 cm",
     "مغسلة بعمود كلاسيكية بثلاث فتحات خلاط، 60 سم", "basin_pedestal", {},
     {"ceramic": [CER, SWH], "metal": FIT}, {"ceramic": CER, "metal": BSA}, CLS, BATH, "mid", 1450, C(0.7),
     "Pedestal basin, {dims}: vitreous china, gloss white, wide basin with a rolled front rim and a raised tap deck drilled for a three-hole mixer, overflow; full pedestal hides the trap. Basin rim at 850 mm. Click-clack waste in aged brass.",
     "مغسلة بعمود، {dims}: بورسلين صحي أبيض لامع، حوض عريض بحافة أمامية ملفوفة وسطح خلفي مرتفع مثقوب لخلاط ثلاث فتحات، مع فتحة فائض؛ العمود الكامل يخفي السيفون. ارتفاع الحافة 850 مم. صرف كليك كلاك نحاسي معتّق.")
proc("BSN-UND-OVL-050", "basin", "sanitary", "CLS", "Oval undermount basin, 50 cm",
     "مغسلة بيضاوية أسفل السطح، 50 سم", "basin_undermount", {},
     {"ceramic": [CER, SWH], "metal": FIT}, {"ceramic": CER, "metal": BSA}, CLS + ["modern", "warm_contemporary", "modern_arabic"], BATH, "economy", 650, C(),
     "Undermount basin, {dims} (with flange): vitreous china, gloss white, oval bowl with overflow, glazed flange for fixing under a stone top with clips and silicone (cut-out templated to the bowl). Click-clack waste in aged brass.",
     "مغسلة أسفل السطح، {dims} (مع الحافة): بورسلين صحي أبيض لامع، حوض بيضاوي بفتحة فائض، وحافة مزججة للتثبيت أسفل سطح حجري بمشابك وسيليكون (الفتحة تُقص حسب قالب الحوض). صرف كليك كلاك نحاسي معتّق.")
proc("WST-BRS-CLS-090", "washstand", "sanitary", "CLS", "Marble washstand on brass legs with towel rail, 90 cm",
     "مغسلة رخام على أرجل نحاسية مع حامل مناشف، 90 سم", "washstand_brass", {},
     {"top": TOPS, "metal": FIT, "ceramic": [CER], "glass": [GLS]}, {"top": WMB, "metal": BSA, "ceramic": CER, "glass": GLS}, CLS + ["modern_arabic"], BATH, "premium", 6800, C(0.7),
     "Washstand, {dims}: 30 mm honed white marble top with a 100 mm upstand and an undermount china basin; solid brass frame with turned legs, aged brass finish (also polished nickel), front towel rail and a 8 mm toughened glass lower shelf. Top drilled for a wall or three-hole deck mixer. Rim at 850 mm.",
     "مغسلة قائمة، {dims}: سطح رخام أبيض مصقول مطفي 30 مم بظهر 100 مم وحوض بورسلين أسفل السطح؛ هيكل نحاس مصمت بأرجل مخروطة، تشطيب نحاسي معتّق (متوفر أيضًا نيكل لامع)، مع حامل مناشف أمامي ورف سفلي زجاج مقسّى 8 مم. السطح مثقوب لخلاط جداري أو خلاط سطحي بثلاث فتحات. ارتفاع الحافة 850 مم.")
proc("TUB-RLT-CLS-170", "bath", "sanitary", "CLS", "Roll-top slipper bath on feet, 170 x 76",
     "بانيو كلاسيكي بحافة ملفوفة وظهر مرتفع على أرجل، 170 × 76", "bath_roll_top", {},
     {"ceramic": [CER, SWH], "body": LAQ + [CER], "metal": FIT}, {"ceramic": CER, "body": NVY, "metal": BSA}, CLS, BATH, "luxury", 16500, C(0.8, 0.0, 0.3, 0.3),
     "Freestanding roll-top slipper bath, {dims}: cast iron, gloss white vitreous enamel inside and over the rolled rim, outside primed and painted in deep navy satin (any paint colour to order), one raised back end, about 200 L to the overflow; four turned feet in aged brass (also polished nickel), centre waste with overflow. Needs a floor waste under the bath; pair with a standpipe or deck mixer.",
     "بانيو قائم كلاسيكي بحافة ملفوفة وظهر مرتفع، {dims}: حديد زهر، مينا زجاجية بيضاء لامعة من الداخل وعلى الحافة الملفوفة، والخارج مدهون بأساس وطلاء ساتان كحلي غامق (أي لون دهان حسب الطلب)، وطرف خلفي مرتفع، سعة نحو 200 لتر حتى الفائض؛ أربع أرجل مخروطة نحاسية معتّقة (متوفرة أيضًا نيكل لامع)، صرف وفائض في المنتصف. يحتاج صرفًا أرضيًا أسفله؛ يُستخدم مع خلاط قائم أو خلاط على الحافة.")
proc("TUB-BLT-MRB-170", "bath", "sanitary", "CLS", "Built-in bath with marble front panel, 170 x 75",
     "بانيو مدمج بلوح أمامي رخام، 170 × 75", "bath_built_in", {},
     {"ceramic": [CER, SWH], "tile": [WMB, CRM, CHK, BMB], "metal": FIT}, {"ceramic": CER, "tile": WMB, "metal": BSA}, CLS + ["modern", "modern_arabic"], BATH, "premium", 5600, C(0.7),
     "Built-in bath for an alcove, {dims}: 5 mm reinforced sanitary acrylic on an adjustable leg set, gloss white, end waste and overflow; front apron built on site and clad in 20 mm honed white marble. Price includes the bath, leg set, waste and the marble apron; wall tiling priced separately.",
     "بانيو مدمج لتجويف، {dims}: أكريليك صحي مقوّى 5 مم على طقم أرجل قابلة للضبط، أبيض لامع، صرف وفائض طرفي؛ اللوح الأمامي يُبنى في الموقع ويُكسى برخام أبيض مصقول مطفي 20 مم. السعر شامل البانيو وطقم الأرجل والصرف واللوح الرخامي؛ تبليط الجدران يُسعَّر منفصلًا.", mod=BM)
proc("SHS-GRD-CLS-120", "shower_screen", "sanitary", "CLS", "Walk-in shower screen, grid frame, 120 cm",
     "حاجز دش مفتوح بإطار شبكي، 120 سم", "shower_grid_screen", {},
     {"glass": [GLS, BRZ, FLT], "metal": FIT}, {"glass": GLS, "metal": BSA}, CLS + ["modern", "warm_contemporary"], BATH, "premium", 5200, C(0.6),
     "Walk-in shower screen, {dims}: 8 mm toughened clear glass with easy-clean coating, framed both faces in slim brass profiles divided into a 2 x 3 grid in the steel-window style (aged brass, also polished nickel, matte black); wall channel and stabiliser bar. For a level tiled floor with a linear drain.",
     "حاجز دش مفتوح، {dims}: زجاج مقسّى شفاف 8 مم بطبقة سهلة التنظيف، بإطار رفيع من النحاس على الوجهين مقسّم إلى شبكة 2 × 3 على طراز النوافذ الحديدية (نحاسي معتّق، ومتوفر نيكل لامع وأسود مطفي)؛ مع قناة جدارية وذراع تثبيت. لأرضية مبلّطة مستوية مع تصريف خطي.")
proc("SHE-HNG-CLS-090", "shower_enclosure", "sanitary", "CLS", "Corner shower enclosure with hinged door, aged brass, 90 x 90",
     "كابينة دش ركنية بباب مفصلي، نحاسي معتّق، 90 × 90", "shower_corner", {},
     {"glass": [GLS, BRZ, FLT], "metal": FIT}, {"glass": GLS, "metal": BSA}, CLS + ["warm_contemporary"], BATH, "premium", 4600, C(0.6),
     "Corner shower enclosure, {dims}: 8 mm toughened safety glass with easy-clean coating, 600 mm hinged door with a fixed panel and a fixed 900 mm side panel, solid brass hinges, clamps and 400 mm bar handle in aged brass (also polished nickel, chrome). For a 900 x 900 tray or a level tiled floor.",
     "كابينة دش ركنية، {dims}: زجاج أمان مقسّى 8 مم بطبقة سهلة التنظيف، باب مفصلي 600 مم مع لوح ثابت ولوح جانبي ثابت 900 مم، مفصلات ومشابك ومقبض 400 مم من النحاس المصمت بتشطيب نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). لقاعدة 900 × 900 أو أرضية مبلّطة مستوية.", mod=BM)
proc("STY-WHT-CLS-120", "shower_tray", "sanitary", "CLS", "Low-profile shower tray, white stone resin, 120 x 90",
     "قاعدة دش منخفضة، ريزن حجري أبيض، 120 × 90", "shower_tray", {},
     {"body": [SWH, SND, SLT], "metal": FIT}, {"body": SWH, "metal": BSA}, CLS + ["modern", "scandinavian"], BATH, "mid", 1750, C(0.6),
     "Shower tray, {dims}: 30 mm low-profile cast stone resin, matte white with a fine anti-slip texture, linear grate across the back in aged brass. Cut-to-size on site; set flush with the floor on a levelled screed.",
     "قاعدة دش، {dims}: ريزن حجري مصبوب منخفض 30 مم، أبيض مطفي بملمس ناعم مانع للانزلاق، مع شبكة تصريف خطية في الخلف بتشطيب نحاسي معتّق. يمكن قصّها بالمقاس في الموقع؛ تُركَّب مستوية مع الأرضية على طبقة تسوية.", mod=BM)
proc("MXB-3HL-CLS-020", "mixer_basin", "sanitary", "CLS", "Three-hole basin mixer, lever handles, swan spout, aged brass",
     "خلاط مغسلة بثلاث فتحات، مقابض ذراع، فوهة منحنية، نحاسي معتّق", "mixer_three_hole", {},
     {"metal": FIT}, {"metal": BSA}, CLS, BATH, "premium", 2300, C(),
     "Three-hole deck basin mixer, {dims}: solid brass, swan-neck spout between two quarter-turn ceramic-disc lever valves on turned shrouds, 200 mm centres, pop-up waste; aged brass (also polished nickel, chrome). For a basin or top drilled with three holes.",
     "خلاط مغسلة بثلاث فتحات، {dims}: نحاس مصمت، فوهة على شكل رقبة البجعة بين محبسين بذراعين يعملان بأقراص سيراميك ربع لفة على قواعد مخروطة، بمسافة 200 مم بين المحابس، مع صرف بالضغط؛ نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). لمغسلة أو سطح مثقوب بثلاث فتحات.")
proc("MXB-BRG-CLS-020", "mixer_basin", "sanitary", "CLS", "Bridge basin mixer, cross handles, polished nickel",
     "خلاط مغسلة بجسر، مقابض صليبية، نيكل لامع", "mixer_bridge", {},
     {"metal": FIT}, {"metal": NKL}, CLS, BATH, "premium", 2600, C(),
     "Two-hole bridge basin mixer, {dims}: solid brass, two cross-handle ceramic-disc valves joined by a bridge, swan-neck spout rising from the centre, 200 mm centres; polished nickel (also aged brass, chrome). For a basin or top drilled with two holes.",
     "خلاط مغسلة بجسر بفتحتين، {dims}: نحاس مصمت، محبسان بمقابض صليبية يعملان بأقراص سيراميك يربطهما جسر، وفوهة على شكل رقبة البجعة تخرج من المنتصف، بمسافة 200 مم؛ نيكل لامع (متوفر أيضًا نحاسي معتّق وكروم). لمغسلة أو سطح مثقوب بفتحتين.")
proc("MXT-TEL-CLS-030", "mixer_bath", "sanitary", "CLS", "Deck bath-shower mixer with telephone hand shower, aged brass",
     "خلاط بانيو على الحافة مع دش يدوي على شكل سماعة هاتف، نحاسي معتّق", "mixer_bath_telephone", {},
     {"metal": FIT}, {"metal": BSA}, CLS, BATH, "premium", 3400, C(),
     "Deck-mounted bath-shower mixer, {dims}: solid brass, two pillar valves with cross handles, low spout and diverter, telephone-style hand shower resting in a cradle (1.5 m hose drops through the deck); aged brass (also polished nickel, chrome). For a bath rim or deck drilled with two holes at 180 mm.",
     "خلاط بانيو على الحافة، {dims}: نحاس مصمت، محبسان قائمان بمقابض صليبية، فوهة منخفضة مع محوّل، ودش يدوي على شكل سماعة هاتف على حامل (خرطوم 1.5 م ينزل عبر الحافة)؛ نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). لحافة بانيو أو سطح مثقوب بفتحتين على بُعد 180 مم.")
proc("MXF-STP-CLS-090", "bath_filler", "sanitary", "CLS", "Floor-standing bath mixer on standpipes, telephone hand shower, aged brass",
     "خلاط بانيو أرضي على أنبوبين قائمين مع دش يدوي سماعة هاتف، نحاسي معتّق", "filler_standpipe", {},
     {"metal": FIT}, {"metal": BSA}, CLS, BATH, "luxury", 6900, C(),
     "Freestanding bath-shower mixer, {dims}: twin solid-brass standpipes with floor flanges and a stay, two cross-handle valves, swan spout, diverter and a telephone-style hand shower on a cradle with hose; aged brass (also polished nickel, chrome). Needs two supplies brought up through the floor beside the bath.",
     "خلاط بانيو قائم، {dims}: أنبوبان قائمان من النحاس المصمت بقواعد أرضية ورابط، محبسان بمقابض صليبية، فوهة منحنية، محوّل، ودش يدوي على شكل سماعة هاتف على حامل مع خرطوم؛ نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). يحتاج تغذيتين من الأرضية بجانب البانيو.")
proc("SHW-EXP-CLS-300", "shower_system", "sanitary", "CLS", "Exposed thermostatic shower, rigid riser, 300 mm rose and telephone hand shower, aged brass",
     "دش ثرموستاتي ظاهر بأنبوب ثابت ورأس 300 مم ودش يدوي سماعة هاتف، نحاسي معتّق", "shower_classic_exposed", {},
     {"metal": FIT, "head": FIT}, {"metal": BSA, "head": BSA}, CLS, BATH, "premium", 5400, C(0.6),
     "Exposed shower set, {dims}: thermostatic bar valve with two cross handles (temperature, flow and diverter) on wall unions, rigid riser with a wall stay, gooseneck arm and 300 mm rose with a domed back, telephone-style hand shower on a hook with hose; solid brass, aged brass finish (also polished nickel). Valve at about 1,050 mm, rose at about 2,100 mm.",
     "طقم دش ظاهر، {dims}: خلاط ثرموستاتي أفقي بمقبضين صليبيين (الحرارة والتدفق والمحوّل) على وصلات جدارية، أنبوب صاعد ثابت مع مثبت جداري، ذراع منحني ورأس 300 مم بظهر مقبّب، ودش يدوي على شكل سماعة هاتف على خطاف مع خرطوم؛ نحاس مصمت بتشطيب نحاسي معتّق (متوفر أيضًا نيكل لامع). الخلاط على ارتفاع 1,050 مم تقريبًا والرأس على 2,100 مم.")
proc("SHW-CNC-CLS-300", "shower_system", "sanitary", "CLS", "Concealed thermostatic shower set, wall arm and 300 mm head, polished nickel",
     "طقم دش ثرموستاتي مخفي مع ذراع جداري ورأس 300 مم، نيكل لامع", "shower_wall_arm", {},
     {"metal": FIT, "head": FIT}, {"metal": NKL, "head": NKL}, CLS + ["modern", "warm_contemporary"], BATH, "premium", 4100, C(0.6),
     "Concealed shower set, {dims}: round trim plate with thermostat and flow knobs over a concealed thermostatic body (included, set before tiling), 400 mm wall arm and 300 mm round rain head; polished nickel (also aged brass, chrome). Plate at about 1,050 mm, head at about 2,100 mm.",
     "طقم دش مخفي، {dims}: لوحة دائرية بمقبضي الحرارة والتدفق فوق جسم ثرموستاتي مخفي (مشمول، يُركَّب قبل التبليط)، ذراع جداري 400 مم ورأس دش مطري دائري 300 مم؛ نيكل لامع (متوفر أيضًا نحاسي معتّق وكروم). اللوحة على 1,050 مم تقريبًا والرأس على 2,100 مم.", mod=BW)
proc("DRN-LIN-CLS-080", "floor_drain", "sanitary", "CLS", "Linear shower drain, aged brass grate, 80 cm",
     "تصريف دش خطي بشبكة نحاسية معتّقة، 80 سم", "drain_linear", {},
     {"metal": FIT}, {"metal": BSA}, CLS + ["warm_contemporary"], BATH, "mid", 780, C(),
     "Linear shower drain, {dims} (grate): stainless channel body with odour trap (about 0.6 L/s) and a slotted grate in aged brass PVD; adjustable feet and waterproofing flange. For walk-in showers with the floor laid to one fall.",
     "تصريف دش خطي، {dims} (الشبكة): جسم قناة ستانلس مع مانع روائح (نحو 0.6 لتر/ث) وشبكة مشقوقة بتشطيب نحاسي معتّق PVD؛ أرجل قابلة للضبط وحافة للعزل المائي. للدش المفتوح بأرضية بميل واحد.", mod=BM)
# ================================================================== FURNITURE
proc("VAN-SHK-NVY-150", "vanity", "furniture", "CLS", "Classic double vanity, navy lacquer, marble top, 150 cm",
     "وحدة مغسلة مزدوجة كلاسيكية، ورنيش كحلي، سطح رخام، 150 سم", "vanity_shaker", {},
     {"body": LAQ, "door": LAQ, "legs": LAQ, "top": TOPS, "ceramic": [CER], "metal": FIT}, {"body": NVY, "door": NVY, "legs": NVY, "top": WMB, "ceramic": CER, "metal": BSA}, CLS, BATH, "luxury", 11800, C(0.8),
     "Freestanding double vanity, {dims} (with upstand): moisture-resistant MDF case on turned legs, deep navy satin lacquer, four raised-panel doors and a centre bank of three drawers, aged brass knobs; 30 mm honed white marble top with an 80 mm upstand and two undermount china basins, drilled for three-hole mixers. Top at 850 mm.",
     "وحدة مغسلة مزدوجة قائمة، {dims} (مع الظهر): هيكل MDF مقاوم للرطوبة على أرجل مخروطة، ورنيش ساتان كحلي غامق، أربعة أبواب بحشوات بارزة ودرج مركزي بثلاثة أدراج، ومقابض نحاسية معتّقة؛ سطح رخام أبيض مصقول مطفي 30 مم بظهر 80 مم وحوضان بورسلين أسفل السطح، مثقوب لخلاطات ثلاث فتحات. ارتفاع السطح 850 مم.")
proc("VAN-SHK-WHT-090", "vanity", "furniture", "CLS", "Classic single vanity, white lacquer, marble top, 90 cm",
     "وحدة مغسلة مفردة كلاسيكية، ورنيش أبيض، سطح رخام، 90 سم", "vanity_shaker", {"W": 0.90, "basins": 1},
     {"body": LAQ, "door": LAQ, "legs": LAQ, "top": TOPS, "ceramic": [CER], "metal": FIT}, {"body": PWH, "door": PWH, "legs": PWH, "top": CRM, "ceramic": CER, "metal": NKL}, CLS + ["modern_arabic"], BATH, "premium", 6400, C(0.7),
     "Freestanding single vanity, {dims} (with upstand): moisture-resistant MDF case on turned legs, white satin lacquer (also navy, greige), pair of raised-panel doors with polished nickel knobs; 30 mm honed crema marble top with an 80 mm upstand and an undermount china basin, drilled for a three-hole mixer. Top at 850 mm.",
     "وحدة مغسلة مفردة قائمة، {dims} (مع الظهر): هيكل MDF مقاوم للرطوبة على أرجل مخروطة، ورنيش ساتان أبيض (متوفر أيضًا كحلي وبيج رمادي)، زوج أبواب بحشوات بارزة ومقابض نيكل لامع؛ سطح رخام كريما مصقول مطفي 30 مم بظهر 80 مم وحوض بورسلين أسفل السطح، مثقوب لخلاط ثلاث فتحات. ارتفاع السطح 850 مم.")
proc("CAB-LIN-CLS-055", "cabinet", "furniture", "CLS", "Tall linen cabinet with glazed upper door, 55 cm",
     "دولاب مناشف طويل بباب علوي زجاجي، 55 سم", "cabinet_linen", {},
     {"body": LAQ, "door": LAQ, "glass": [GLS, FLT], "metal": FIT}, {"body": NVY, "door": NVY, "glass": GLS, "metal": BSA}, CLS, BATH + ["master_bedroom", "entrance"], "premium", 4900, C(0.6),
     "Linen cabinet, {dims}: moisture-resistant MDF, deep navy satin lacquer, upper door with glazing bars and clear toughened glass over two glass shelves, raised-panel lower door with an adjustable shelf, cornice and turned feet; aged brass knobs. Fix to the wall with the anti-tip bracket supplied.",
     "دولاب مناشف، {dims}: MDF مقاوم للرطوبة بورنيش ساتان كحلي غامق، باب علوي بقضبان زجاج وزجاج مقسّى شفاف فوق رفّين زجاجيين، وباب سفلي بحشوة بارزة مع رف قابل للضبط، وكورنيش وأرجل مخروطة؛ مقابض نحاسية معتّقة. يُثبَّت في الجدار بقطعة منع الانقلاب المرفقة.")
proc("STL-VAN-CLS-046", "stool", "furniture", "CLS", "Upholstered vanity stool on turned legs",
     "مقعد تسريحة منجّد على أرجل مخروطة", "stool_vanity", {},
     {"fabric": [WAF, LIN, OAT], "legs": LAQ + [WAL, OAK]}, {"fabric": LIN, "legs": NVY}, CLS, BATH + ["master_bedroom"], "mid", 1250, C(0.5),
     "Vanity stool, {dims}: beech frame with four turned legs and an H-stretcher, lacquered deep navy; seat padded in high-density foam and covered in water-repellent performance linen with self piping. Seat at 480 mm.",
     "مقعد تسريحة، {dims}: هيكل خشب زان بأربع أرجل مخروطة ورابط على شكل H، بورنيش كحلي غامق؛ مقعد محشو بإسفنج عالي الكثافة ومكسو بكتان عملي طارد للماء مع حواف مدرّزة. ارتفاع المقعد 480 مم.")
proc("SHL-GLS-CLS-060", "shelf", "furniture", "CLS", "Glass shelf with brass gallery rail, 60 cm",
     "رف زجاجي مع حاجز نحاسي، 60 سم", "shelf_glass_gallery", {},
     {"glass": [GLS, FLT], "metal": FIT}, {"glass": GLS, "metal": BSA}, CLS, BATH, "economy", 520, C(),
     "Wall shelf, {dims}: 8 mm toughened clear glass on two cast brass brackets with a front gallery rail, aged brass (also polished nickel, chrome). Above a basin at about 1,200 mm or over the WC.",
     "رف جداري، {dims}: زجاج مقسّى شفاف 8 مم على حاملين من النحاس المصبوب مع حاجز أمامي، نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). فوق المغسلة على ارتفاع 1,200 مم تقريبًا أو فوق المرحاض.")
proc("BSK-RTN-CLS-040", "laundry_basket", "furniture", "CLS", "Woven rattan laundry basket with lid",
     "سلة غسيل من الراتان المنسوج بغطاء", "basket_lidded", {},
     {"weave": [RTN, SEA]}, {"weave": RTN}, CLS + ["bohemian", "warm_contemporary"], BATH + ["master_bedroom"], "economy", 460, C(),
     "Laundry basket, {dims}: hand-woven natural rattan on a cane frame, slight taper, rolled rim and fitted lid with a knob; removable cotton liner (not modelled). Natural fibre: colour varies.",
     "سلة غسيل، {dims}: راتان طبيعي منسوج يدويًا على هيكل من الخيزران، بشكل مستدق قليلًا، وحافة ملفوفة وغطاء محكم بمقبض؛ بطانة قطنية قابلة للإزالة (غير ممثلة في النموذج). ألياف طبيعية: يختلف اللون.", mod=BW)
# ================================================================== DECOR
proc("MIR-MLD-CLS-070", "mirror", "decor", "CLS", "Rectangular mirror in a moulded frame, 70 x 100",
     "مرآة مستطيلة بإطار مشغول، 70 × 100", "mirror_moulded", {},
     {"glass": [MIR], "frame": LAQ + [BRS, NKL]}, {"glass": MIR, "frame": NVY}, CLS, BATH + ["entrance", "master_bedroom"], "mid", 1350, C(),
     "Wall mirror, {dims}: 5 mm silvered copper-free mirror with a bevelled edge, in a 60 mm moulded MDF frame with an inner bead, deep navy satin lacquer (also white, greige, brass leaf). Hang centred over a basin, bottom at about 1,050 mm.",
     "مرآة جدارية، {dims}: مرآة فضية 5 مم خالية من النحاس بحافة مشطوفة، في إطار MDF مشغول 60 مم مع حبّة داخلية، ورنيش ساتان كحلي غامق (متوفر أيضًا أبيض وبيج رمادي وورق ذهبي). تُعلَّق في منتصف المغسلة، والحافة السفلية على 1,050 مم تقريبًا.")
proc("MIR-OVL-BRS-060", "mirror", "decor", "CLS", "Oval mirror in a slim brass frame, 60 x 85",
     "مرآة بيضاوية بإطار نحاسي رفيع، 60 × 85", "mirror_oval_brass", {},
     {"glass": [MIR], "frame": FIT}, {"glass": MIR, "frame": BSA}, CLS + ["modern_arabic", "warm_contemporary"], BATH + ["entrance"], "mid", 1650, C(),
     "Wall mirror, {dims}: 5 mm silvered copper-free mirror in a slim moulded solid-brass frame with an inner bead, aged brass (also polished nickel); concealed hanging plate. Hang centred over a basin, bottom at about 1,050 mm.",
     "مرآة جدارية، {dims}: مرآة فضية 5 مم خالية من النحاس في إطار رفيع مشغول من النحاس المصمت مع حبّة داخلية، نحاسي معتّق (متوفر أيضًا نيكل لامع)؛ لوحة تعليق مخفية. تُعلَّق في منتصف المغسلة والحافة السفلية على 1,050 مم تقريبًا.")
proc("RAD-COL-CLS-060", "towel_radiator", "decor", "CLS", "Column radiator with towel rail, 60 cm",
     "رادياتير أعمدة مع حامل مناشف، 60 سم", "radiator_column", {},
     {"metal": FIT + [PWH]}, {"metal": NKL}, CLS, BATH, "premium", 3900, C(0.3),
     "Electric towel warmer, {dims}: traditional three-column steel radiator with a top towel rail and floor feet, polished nickel finish (also aged brass, white), dry-element electric (about 400 W) with a thermostat and timer; the valves shown are dummy covers. Wired by a qualified electrician through a fused spur outside zone 1.",
     "مدفأة مناشف كهربائية، {dims}: رادياتير فولاذي كلاسيكي بثلاثة أعمدة مع حامل مناشف علوي وأرجل أرضية، تشطيب نيكل لامع (متوفر أيضًا نحاسي معتّق وأبيض)، بعنصر تسخين جاف (نحو 400 واط) مع ثرموستات ومؤقت؛ المحابس الظاهرة أغطية شكلية. يوصَّل بواسطة كهربائي مؤهل عبر نقطة بمصهر خارج المنطقة 1.")
proc("TWG-RNG-CLS-020", "towel_ring", "decor", "CLS", "Towel ring, aged brass",
     "حلقة مناشف، نحاسي معتّق", "towel_ring", {},
     {"metal": FIT}, {"metal": BSA}, CLS + ["modern_arabic"], BATH, "economy", 290, C(),
     "Towel ring, {dims}: solid brass ring on a round rose with a ball knuckle, aged brass (also polished nickel, chrome); concealed screw fixing. Beside the basin at about 1,100 mm to the rose.",
     "حلقة مناشف، {dims}: حلقة نحاس مصمت على قاعدة دائرية بمفصل كروي، نحاسي معتّق (متوفرة أيضًا نيكل لامع وكروم)؛ تثبيت بمسامير مخفية. بجانب المغسلة على ارتفاع 1,100 مم تقريبًا للقاعدة.")
proc("TWB-DBL-CLS-060", "towel_bar", "decor", "CLS", "Double towel bar, polished nickel, 60 cm",
     "حامل مناشف مزدوج، نيكل لامع، 60 سم", "towel_bar_double", {},
     {"metal": FIT}, {"metal": NKL}, CLS, BATH, "economy", 480, C(),
     "Double towel bar, {dims}: two solid brass bars on cast posts and round roses, ball ends, polished nickel (also aged brass, chrome). At about 1,100 to 1,200 mm.",
     "حامل مناشف مزدوج، {dims}: قضيبان من النحاس المصمت على حوامل مصبوبة وقواعد دائرية بنهايات كروية، نيكل لامع (متوفر أيضًا نحاسي معتّق وكروم). على ارتفاع 1,100 إلى 1,200 مم تقريبًا.")
proc("HOK-BRS-CLS-015", "robe_hooks", "decor", "CLS", "Pair of robe hooks, aged brass",
     "زوج علّاقات أرواب، نحاسي معتّق", "robe_hooks", {},
     {"metal": FIT}, {"metal": BSA}, CLS + ["warm_contemporary"], BATH + ["entrance", "master_bedroom"], "economy", 240, C(),
     "Robe hooks, pair, {dims} (at 150 mm centres): solid brass, round rose, upturned arm with ball end, aged brass (also polished nickel); concealed screw fixing. At about 1,700 mm.",
     "علّاقات أرواب، زوج، {dims} (بمسافة 150 مم): نحاس مصمت بقاعدة دائرية وذراع مرفوعة بنهاية كروية، نحاسي معتّق (متوفرة أيضًا نيكل لامع)؛ تثبيت بمسامير مخفية. على ارتفاع 1,700 مم تقريبًا.", mod=BW)
proc("TRH-CVR-CLS-018", "roll_holder", "decor", "CLS", "Toilet roll holder with cover plate, aged brass",
     "حامل مناديل بغطاء، نحاسي معتّق", "roll_holder_cover", {},
     {"metal": FIT, "paper": [PAP]}, {"metal": BSA, "paper": PAP}, CLS + ["modern_arabic"], BATH, "economy", 330, C(),
     "Toilet roll holder, {dims}: solid brass with a hinged half-round cover plate, aged brass (also polished nickel, chrome); concealed fixing. Beside the WC at about 700 mm, within reach of the seat.",
     "حامل مناديل الحمام، {dims}: نحاس مصمت بغطاء نصف دائري مفصلي، نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم)؛ تثبيت مخفي. بجانب المرحاض على ارتفاع 700 مم تقريبًا في متناول الجالس.")
proc("TMB-WAL-CLS-010", "tumbler_holder", "decor", "CLS", "Wall tumbler holder with glass, aged brass",
     "حامل كوب جداري مع كوب زجاج، نحاسي معتّق", "tumbler_wall", {},
     {"metal": FIT, "glass": [GLS, FLT]}, {"metal": BSA, "glass": GLS}, CLS, BATH, "economy", 260, C(),
     "Tumbler holder, {dims}: solid brass rose, arm and ring holding a clear glass tumbler, aged brass (also polished nickel, chrome). Beside the basin at about 1,150 mm.",
     "حامل كوب، {dims}: قاعدة وذراع وحلقة من النحاس المصمت تحمل كوبًا زجاجيًا شفافًا، نحاسي معتّق (متوفر أيضًا نيكل لامع وكروم). بجانب المغسلة على ارتفاع 1,150 مم تقريبًا.")
proc("ACC-MRB-CLS-030", "vanity_set", "decor", "CLS", "Marble vanity tray with apothecary jars and soap dispenser",
     "صينية رخام للمغسلة مع برطمانات زجاجية وموزع صابون", "tray_apothecary", {},
     {"stone": TOPS, "glass": [GLS], "metal": FIT}, {"stone": WMB, "glass": GLS, "metal": BSA}, CLS + ["modern_arabic"], BATH + ["master_bedroom"], "economy", 540, C(),
     "Vanity set, {dims}: honed white marble tray, two clear glass apothecary jars with brass lids and a glass soap dispenser with a brass pump (aged brass, also polished nickel).",
     "طقم مغسلة، {dims}: صينية رخام أبيض مصقول مطفي، وبرطمانان زجاجيان شفافان بأغطية نحاسية، وموزع صابون زجاجي بمضخة نحاسية (نحاسي معتّق، ومتوفر نيكل لامع).")
# ================================================================== LIGHTING
proc("WSC-BEL-CLS-016", "wall_light", "lighting", "CLS", "Swan-arm wall light with glass bell shade, IP44",
     "إضاءة جدارية بذراع منحنية وغطاء زجاجي جرسي، IP44", "sconce_bell", {},
     {"metal": FIT, "glass": [GLS, OPL, FLT], "bulb": [BLB]}, {"metal": BSA, "glass": OPL, "bulb": BLB}, CLS + ["modern_arabic"], BATH + ["entrance", "master_bedroom"], "mid", 780, C(),
     "Wall light, {dims}: solid brass back plate, swan arm and gallery, aged brass (also polished nickel), with an open opal glass bell shade; IP44 for zone 2, E14 LED lamp 4 W 2700 K. One each side of a mirror at about 1,650 mm.",
     "إضاءة جدارية، {dims}: قاعدة وذراع منحنية وحامل من النحاس المصمت، نحاسي معتّق (متوفر أيضًا نيكل لامع)، مع غطاء جرسي مفتوح من الزجاج الأوبال؛ حماية IP44 للمنطقة 2، لمبة LED E14 قدرة 4 واط 2700 كلفن. واحدة على كل جانب من المرآة على ارتفاع 1,650 مم تقريبًا.")
proc("CLG-DOM-CLS-030", "ceiling_light", "lighting", "CLS", "Flush ceiling light, opal glass dome, IP44, 30 cm",
     "إضاءة سقفية ملاصقة بقبة زجاج أوبال، IP44، 30 سم", "ceiling_flush_dome", {},
     {"metal": FIT, "glass": [OPL], "bulb": [BLB]}, {"metal": BSA, "glass": OPL, "bulb": BLB}, CLS + ["modern_arabic", "warm_contemporary"], BATH + ["entrance", "children_bedroom"], "mid", 920, C(),
     "Flush ceiling light, {dims}: brass ceiling plate and rim with a finial, aged brass (also polished nickel), holding a hand-blown opal glass dome; IP44, E27 LED lamp 9 W 2700 K. Centre of the bathroom ceiling.",
     "إضاءة سقفية ملاصقة، {dims}: قاعدة وحلقة نحاسية مع زخرفة سفلية، نحاسي معتّق (متوفرة أيضًا نيكل لامع)، تحمل قبة زجاج أوبال منفوخة يدويًا؛ حماية IP44، لمبة LED E27 قدرة 9 واط 2700 كلفن. في منتصف سقف الحمام.")
proc("DLT-REC-CLS-009", "downlight", "lighting", "CLS", "Recessed IP65 LED downlight, aged brass trim, 90 mm",
     "إضاءة سقفية غاطسة LED بحماية IP65، إطار نحاسي معتّق، 90 مم", "downlight", {},
     {"metal": FIT + [PWH], "bulb": [BLB]}, {"metal": BSA, "bulb": BLB}, CLS + ["warm_contemporary"], BATH + ["entrance", "living", "master_bedroom", "dining"], "economy", 170, C(),
     "Recessed downlight, {dims}: die-cast aluminium with an aged brass trim (also nickel, white), frosted lens, IP65 (shower-rated), 7 W LED, 2700 K, CRI 90, 68 mm cut-out; needs about 70 mm ceiling void. (Thumbnail shown face-up.)",
     "إضاءة سقفية غاطسة، {dims}: ألومنيوم مصبوب بإطار نحاسي معتّق (متوفر أيضًا نيكل وأبيض)، عدسة مصنفرة، حماية IP65 (مناسبة لمنطقة الدش)، LED قدرة 7 واط، 2700 كلفن، CRI 90، فتحة 68 مم؛ تحتاج فراغًا سقفيًا نحو 70 مم. (الصورة المصغرة معروضة ووجهها لأعلى.)", mod=BM, thumb={"flip": True})
# ================================================================== TEXTILES
proc("TWL-WAF-CLS-036", "towels", "textiles", "CLS", "Folded cotton waffle towels, white, set of two bath and two hand towels",
     "مناشف قطن بنسجة الوافل مطوية، أبيض، طقم منشفتين للاستحمام ومنشفتين لليد", "towels_stack", {},
     {"fabric": [WAF, TRY, TRO]}, {"fabric": WAF}, CLS + ["scandinavian", "modern"], BATH, "economy", 340, C(),
     "Towel set, {dims} (folded stack): 100 % cotton waffle weave (about 350 g/m2), two bath towels 70 x 140 cm and two hand towels 50 x 90 cm, white; light, quick-drying.",
     "طقم مناشف، {dims} (مكدسة مطوية): قطن 100 % بنسجة الوافل (نحو 350 جم/م2)، منشفتان للاستحمام 70 × 140 سم ومنشفتان لليد 50 × 90 سم، أبيض؛ خفيفة وسريعة الجفاف.", mod=BM)
proc("BMT-TRY-CLS-080", "bath_mat", "textiles", "CLS", "Cotton terry bath mat, white, 50 x 80",
     "دواسة حمام قطن بوبر حلقي، أبيض، 50 × 80", "bath_mat", {},
     {"fabric": [TRY, WAF, TRG, TRO]}, {"fabric": TRY}, CLS + ["modern", "scandinavian"], BATH, "economy", 170, C(),
     "Bath mat, {dims}: heavy 1,000 g/m2 cotton terry with a non-slip backing, white (also stone grey, oat); machine washable.",
     "دواسة حمام، {dims}: قطن بوبر حلقي ثقيل 1,000 جم/م2 بظهر مانع للانزلاق، أبيض (متوفرة أيضًا رمادي حجري وشوفاني)؛ قابلة للغسل في الغسالة.", mod=BM)
# ================================================================== ARCHITECTURAL
proc("WNS-PNL-CLS-120", "wainscot", "architectural", "CLS", "Panelled dado with chair rail, paint grade, 120 cm module",
     "تجليد جداري سفلي بحشوات وكورنيش علوي، للدهان، وحدة 120 سم", "wainscot_panel", {},
     {"body": LAQ}, {"body": NVY}, CLS + ["modern_arabic"], BATH + ["entrance", "dining", "living"], "mid", 1100, C(),
     "Wall panelling (dado), {dims} per module: moisture-resistant MDF board with applied bolection mouldings (two panels per module), skirting and a two-step chair rail, primed and finished on site in satin lacquer (shown deep navy). Price per 1.2 m module supplied and installed; outside the shower area only.",
     "تجليد جداري سفلي، {dims} لكل وحدة: لوح MDF مقاوم للرطوبة مع براويز مشغولة مثبتة (حشوتان لكل وحدة)، ونعلة سفلية، وكورنيش علوي بدرجتين، مع أساس وتشطيب في الموقع بورنيش ساتان (معروض بالكحلي الغامق). السعر لكل وحدة 1.2 م توريدًا وتركيبًا؛ خارج منطقة الدش فقط.")
proc("NIC-ARC-MRB-040", "niche", "architectural", "CLS", "Arched shower niche, marble herringbone mosaic, marble sill, 40 x 60",
     "تجويف دش مقوّس بموزاييك رخام سنبلة وعتبة رخام، 40 × 60", "niche_arch", {},
     {"tile": TILES, "stone": TOPS}, {"tile": HRB, "stone": WMB}, CLS + ["modern_arabic"], BATH, "mid", 1450, C(),
     "Shower niche, {dims}: prefabricated waterproof foam-board arched niche set into the wall, lined with polished white marble herringbone mosaic (25 x 100 mm) and finished with a projecting honed white marble sill. Supply and install, including waterproofing and tiling.",
     "تجويف دش، {dims}: صندوق تجويف مقوّس جاهز من ألواح فوم مقاومة للماء يُركَّب داخل الجدار، مبطّن بموزاييك رخام أبيض لامع بنقشة السنبلة (25 × 100 مم)، مع عتبة بارزة من الرخام الأبيض المصقول المطفي. شامل التوريد والتركيب، ويشمل العزل المائي والتبليط.", mod=BW)
proc("THS-MRB-CLS-090", "threshold", "architectural", "CLS", "Marble door threshold, 90 cm",
     "عتبة باب رخام، 90 سم", "threshold_marble", {},
     {"stone": TOPS}, {"stone": BMB}, CLS + ["modern", "modern_arabic", "warm_contemporary"], BATH + ["entrance"], "economy", 260, C(),
     "Door threshold (saddle), {dims}: 20 mm honed black marble with eased long edges, set between the bathroom floor and the corridor floor to stop water and hide the change of finish. Supply and install.",
     "عتبة باب، {dims}: رخام أسود مصقول مطفي 20 مم بحواف طولية مدوّرة قليلًا، تُركَّب بين أرضية الحمام وأرضية الممر لمنع تسرب الماء وإخفاء تغيّر التشطيب. شامل التوريد والتركيب.")

assert len(items) == 40, len(items)
codes = [i["code"] for i in items]; assert len(set(codes)) == 40
json.dump({"batch": "18-bathroom-modern-classic", "items": items}, open(os.path.join(HERE, "batch_18_bath_classic.json"), "w"), indent=1, ensure_ascii=False)
print(len(items), "items")
