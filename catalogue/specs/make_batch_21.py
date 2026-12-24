"""Writes batch_21_arabic_family.json (the Arabic and regional family: Saudi heritage, Gulf, Islamic and
Levant / Persian / Ottoman; 40 items). Run: python3 -I catalogue/specs/make_batch_21.py
All 40 are procedural designs (owned): tools/procedural/arabic_family.py (new) plus arabic.majlis (two
majlis units), classic_bed.cushions_classic (two cushion trios) and bedroom.rug_plain (rug body).
Regional types (mandoos, kursi, sedari, divan, rawashin, barjeel, arish, masnad, aineh-kari) are
generic forms; patterns are original. Every piece carries `modern_arabic`; a second style is added
only where the piece honours it (Moroccan zellige-and-iron pieces and the sedari are bohemian FIRST, as the site maps Moroccan to bohemian; Persian and Andalusian pieces add bohemian; Gulf and Damascene luxury:
modern_classic; sandstone and palm: warm_contemporary; Islamic-modern: modern).
`{dims}` in a spec text is filled from the built item's meta.json (W x D x H in mm)."""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
WAL, TEA, SMK, OAK, MOPW = "MAT-WOD-WAL-066", "MAT-WOD-TEA-068", "MAT-WOD-SMK-068", "MAT-WOD-OAK-068", "MAT-INL-MOP-001"
BRS, BBZ, SLV, PBK = "MAT-MET-BRS-007", "MAT-MET-BBZ-001", "MAT-MET-SLV-001", "MAT-PNT-BLK-001"
PLS, TDL, QAT, HJG, PTE, PNV, PTR = "MAT-PLS-LIM-001", "MAT-PLS-TDL-001", "MAT-PNT-QAT-001", "MAT-PNT-HJG-001", "MAT-PNT-TEA-001", "MAT-PNT-NVY-001", "MAT-PNT-TER-001"
TRV, CRM, WMB, BMB, SND = "MAT-STN-TRV-009", "MAT-STN-MRB-014", "MAT-STN-WHT-021", "MAT-STN-BLK-016", "MAT-STN-SND-001"
ZLG, IZN, TSN, TRQ, CTR = "MAT-TIL-ZLG-001", "MAT-TIL-IZN-001", "MAT-TIL-SND-001", "MAT-CER-TRQ-001", "MAT-CER-TER-006"
LIN, OAT, CML, TER, RST = "MAT-FAB-LIN-066", "MAT-FAB-OAT-066", "MAT-FAB-CML-066", "MAT-FAB-TER-085", "MAT-FAB-RST-066"
EMR, NVY, TAU, CHP, IVV, BRG = "MAT-FAB-EMR-084", "MAT-FAB-NVY-084", "MAT-FAB-TAU-084", "MAT-FAB-CHP-084", "MAT-FAB-IVR-084", "MAT-FAB-BRG-084"
OTV, SDU, BRC = "MAT-FAB-OTV-001", "MAT-FAB-SDU-001", "MAT-FAB-BRC-001"
SAD, KLM, PRS = "MAT-TEX-SAD-001", "MAT-TEX-KLM-001", "MAT-TEX-PRS-001"
LTN, PLM = "MAT-LEA-TAN-029", "MAT-PLM-WVN-001"
GOP, MIR, BLB = "MAT-GLS-OPL-001", "MAT-GLS-MIR-001", "MAT-LGT-BLB-001"
ARB = ["modern_arabic"]; BOH = ["bohemian"]; CLS = ["modern_classic"]; WRM = ["warm_contemporary"]; MOD = ["modern"]
items = []
def C(f=0.0, b=0.0, l=0.0, r=0.0): return {"front": f, "back": b, "left": l, "right": r}


def dims(code):
    m = glob.glob(os.path.join(ROOT, "library", "*", "*", code, "meta.json"))
    if not m: return "(size to follow)"
    d = json.load(open(m[0]))["dims_m"]
    return " x ".join(f"{round(v * 1000 / 5) * 5:.0f}" for v in d) + " mm"


def proc(code, typ, section, fam, en, ar, fn, params, slots, defaults, styles, rooms, tier, price, clr,
         spec_en, spec_ar, vgrain=None, mod="arabic_family"):
    src = {"kind": "procedural", "builder": f"{mod}.{fn}", "params": params}
    if vgrain: src["vertical_grain"] = vgrain
    d = dims(code)
    items.append({"code": code, "type": typ, "section": section, "form_family": fam, "name_en": en, "name_ar": ar,
                  "source": src, "slots": slots, "default_materials": defaults, "styles": styles, "rooms": rooms,
                  "seats": None, "seat_height": None, "clearance": clr, "price_tier": tier, "price_sar": price,
                  "price_est": True, "spec_en": spec_en.replace("{dims}", d), "spec_ar": spec_ar.replace("{dims}", d)})


def seated(seats, sh):
    items[-1]["seats"] = seats; items[-1]["seat_height"] = sh


LIV = ["living", "majlis"]
# ================================================================== SAUDI HERITAGE (Asiri, Hijazi, AlUla, Bedouin, Najdi)
proc("MJL-QAT-ASR-240", "majlis_seating", "furniture", "ASR", "Asiri floor majlis unit, Al-Qatt painted plinth, 240 cm",
     "جلسة مجلس أرضي عسيري، قاعدة بنقش القط، 240 سم", "majlis", {"W": 2.40},
     {"base": [QAT, TEA, WAL], "fabric": [OAT, LIN, CML, TER], "cushion": [TER, RST, OAT, EMR]}, {"base": QAT, "fabric": OAT, "cushion": TER},
     ARB, LIV, "premium", 7400, C(0.6),
     "Floor majlis: recessed plinth hand-painted with Al-Qatt Al-Asiri bands (red, yellow, green, blue with black rules), welted oat seat mattress and three terracotta back cushions leaning on the wall, {dims}.",
     "جلسة مجلس أرضي: قاعدة مرسوم عليها يدوي خطوط القط العسيري (أحمر وأصفر وأخضر وأزرق بخطوط سودا)، ومرتبة قعدة بيج بالبايبينج، وتلات مساند تيراكوتا على الحيطة، {dims}.", mod="arabic")
seated(3, 0.30)
proc("CAB-QAT-ASR-100", "cabinet", "furniture", "ASR", "Asiri two-door cupboard, teak with Al-Qatt painted panels",
     "دولاب عسيري بضلفتين، ساج بحشوات منقوشة بالقط", "cabinet_qatt", {},
     {"body": [TEA, WAL, HJG], "panel": [QAT], "metal": [PBK, BRS]}, {"body": TEA, "panel": QAT, "metal": PBK},
     ARB, LIV + ["entrance", "dining"], "premium", 6200, C(0.6),
     "Oiled teak cupboard on a recessed plinth, framed doors with sunk panels hand-painted in Al-Qatt bands, black iron ring pulls, one adjustable shelf, {dims}.",
     "دولاب ساج مزيّت على قاعدة غاطسة، وضلف بإطار وحشوات غاطسة مرسومة يدوي بنقش القط، ومقابض حلقة حديد أسود، ورف واحد بيتظبط، {dims}.")
proc("ART-QAT-ASR-120", "wall_art", "decor", "ASR", "Asiri Al-Qatt wall panel with plaster merlons, 120 cm",
     "لوحة حائط بنقش القط العسيري بشرافات جبس، 120 سم", "panel_qatt", {},
     {"frame": [TEA, WAL, HJG], "panel": [QAT], "plaster": [PLS]}, {"frame": TEA, "panel": QAT, "plaster": PLS},
     ARB, LIV + ["entrance", "dining"], "mid", 2400, C(),
     "Teak-framed field hand-painted in Al-Qatt Al-Asiri bands under a lime-plaster cornice crowned with triangular merlons; wall-hung on a French cleat, {dims}.",
     "حقل بإطار ساج مرسوم يدوي بخطوط القط العسيري، وفوقه كرنيش جير بشرافات مثلثة؛ يتعلق على الحيطة بكلبس فرنساوي، {dims}.")
proc("WPN-RWS-HJZ-120", "wall_panel", "architectural", "HJZ", "Hijazi rawashin wall screen, green painted timber, 120 x 180",
     "واجهة روشان حجازي على الحيطة، خشب مدهون أخضر، 120 × 180", "rawashin_panel", {},
     {"wood": [HJG, PTE, TEA, WAL], "lattice": [TEA, WAL, HJG]}, {"wood": HJG, "lattice": TEA},
     ARB, LIV + ["entrance", "dining"], "luxury", 9800, C(),
     "Wall-fixed rawashin bay front: Hijazi-green painted posts, panelled apron on a sill, tall lattice of fine teak slats and rails, a band of angled louvres and a stepped cornice with merlons, {dims}.",
     "واجهة روشان بتتثبت في الحيطة: قوايم مدهونة أخضر حجازي، ومريلة بحشوات على عتبة، وشبكة طويلة من شرايح ساج رفيعة وعوارض، وصف شيش مايل، وكرنيش متدرج بشرافات، {dims}.")
proc("CAB-RWS-HJZ-090", "display_cabinet", "furniture", "HJZ", "Hijazi display cabinet with rawashin lattice doors, 90 cm",
     "دولاب عرض حجازي بضلف شبك روشان، 90 سم", "cabinet_rawashin", {},
     {"body": [HJG, PTE, TEA, WAL], "lattice": [TEA, WAL], "metal": [BRS, BBZ]}, {"body": HJG, "lattice": TEA, "metal": BRS},
     ARB, LIV + ["dining", "entrance", "home_office"], "premium", 8600, C(0.7),
     "Painted cabinet: panelled lower doors, upper doors filled with rawashin lattice (teak slats and rails) over two shelves, stepped cornice with merlons, brass knobs; wall-fixed, {dims}.",
     "دولاب مدهون: ضلف تحت بحشوات، وضلف فوق مليانة شبك روشان (شرايح ساج وعوارض) قدام رفين، وكرنيش متدرج بشرافات، ومقابض نحاس؛ بيتثبت في الحيطة، {dims}.")
proc("BEN-RWS-HJZ-160", "bench", "furniture", "HJZ", "Hijazi window bench with rawashin lattice back, 160 cm",
     "دكة شباك حجازية بضهر شبك روشان، 160 سم", "bench_rawashin", {},
     {"wood": [HJG, PTE, TEA], "lattice": [TEA, WAL], "fabric": [OAT, LIN, EMR], "cushion": [EMR, TER, OAT, NVY]},
     {"wood": HJG, "lattice": TEA, "fabric": OAT, "cushion": EMR},
     ARB, LIV + ["entrance"], "premium", 7200, C(0.6),
     "Panelled painted base with a loose oat seat cushion, a back of rawashin lattice between posts under a rail with merlons, two emerald back cushions, {dims}.",
     "قاعدة مدهونة بحشوات وخدادية قعدة بيج، وضهر شبك روشان بين قايمين تحت عارضة بشرافات، وخدادتين ضهر زمردي، {dims}.")
seated(2, 0.43)
proc("CTB-SND-ULA-120", "coffee_table", "furniture", "ULA", "AlUla sandstone coffee table, crow-step base, 120 cm",
     "ترابيزة قهوة حجر رملي من وحي العلا، قاعدة متدرجة، 120 سم", "coffee_sandstone", {},
     {"stone": [SND, TRV]}, {"stone": SND},
     ARB + WRM, LIV, "premium", 6900, C(0.45),
     "Honed red sandstone slab on a solid base whose ends step outward in the crow-step profile of AlUla's rock-cut facades; sealed, felt pads, about 210 kg, {dims}.",
     "لوح حجر رملي أحمر مطفي على قاعدة صلبة طرفها متدرج زي الواجهات المنحوتة في العلا؛ معزول، وتحته لباد، حوالي 210 كجم، {dims}.")
proc("STB-SND-ULA-040", "side_table", "furniture", "ULA", "AlUla sandstone side block, stepped cap",
     "ترابيزة جنب بلوك حجر رملي من وحي العلا، تاج متدرج", "side_sandstone", {},
     {"stone": [SND, TRV]}, {"stone": SND},
     ARB + WRM, LIV + ["master_bedroom"], "mid", 2600, C(0.3),
     "Sandstone pillar with a stepped cap and plinth and three incised grooves; doubles as a plant stand, about 70 kg, {dims}.",
     "عمود حجر رملي بتاج وقاعدة متدرجين وتلات حزوز محفورة؛ ينفع قاعدة زرع كمان، حوالي 70 كجم، {dims}.")
proc("BSK-KHS-ULA-060", "basket", "decor", "ULA", "Set of three khoos palm-leaf baskets with lids",
     "طقم تلات سلال خوص سعف بأغطية", "baskets_khoos", {},
     {"basket": [PLM], "leather": [LTN]}, {"basket": PLM, "leather": LTN},
     ARB + WRM + BOH, LIV + ["master_bedroom", "entrance"], "entry", 650, C(),
     "Three hand-plaited date-palm (khoos) baskets with conical lids, natural straw with magenta and green bands, tan leather rim binding and knobs, {dims} as grouped.",
     "تلات سلال خوص سعف نخيل مضفورة يدوي بأغطية مخروطية، لون القش الطبيعي بشرايط فوشيا وأخضر، وحواف ومقابض جلد تان، {dims} زي ما هي متجمعة.")
proc("MJL-SDU-BDW-300", "majlis_seating", "furniture", "BDW", "Bedouin floor seating in Sadu weave, 300 cm",
     "جلسة أرضية بدوية بنسيج السدو، 300 سم", "majlis", {"W": 3.00, "plinth_h": 0.06, "n_back": 4},
     {"base": [SMK, WAL, TEA], "fabric": [SDU, RST, CML], "cushion": [SDU, RST, CML]}, {"base": SMK, "fabric": RST, "cushion": SDU},
     ARB + BOH, LIV, "premium", 8200, C(0.6),
     "Low floor seating: shallow smoked-oak plinth, rust wool seat mattress and four Sadu-weave back cushions in red, black and white bands, {dims}.",
     "جلسة أرضية واطية: قاعدة بلوط مدخن قليلة، ومرتبة قعدة صوف صدئي، وأربع مساند ضهر بنسيج السدو بخطوط أحمر وأسود وأبيض، {dims}.", mod="arabic")
seated(4, 0.26)
proc("CUS-MSN-BDW-060", "floor_cushion", "textiles", "BDW", "Pair of masnad armrest wedges, Sadu weave",
     "جوز مساند مسند (مركا) مثلثة، نسيج سدو", "masnad", {},
     {"fabric": [SDU, RST, CML, LTN]}, {"fabric": SDU},
     ARB + BOH, LIV, "mid", 980, C(),
     "Two firm wedge armrests (masnad) for floor seating, foam and fibre core, removable Sadu-weave covers with zip, {dims} as a pair.",
     "مسندين مثلثين ناشفين للجلسة الأرضية، حشو إسفنج وفايبر، وكسوة سدو بتتشال بسوستة، {dims} للجوز.")
proc("CUS-SDU-BDW-050", "throw_cushion", "textiles", "BDW", "Sadu cushion trio: two squares and a bolster",
     "طقم خداديات سدو: اتنين مربع ومسند أسطواني", "cushions_classic", {},
     {"cushion": [SDU, RST], "fabric": [RST, SDU, CML]}, {"cushion": SDU, "fabric": RST},
     ARB + BOH, LIV + ["master_bedroom"], "entry", 520, C(),
     "Two 50 x 50 cm piped Sadu-weave squares and a gathered rust wool bolster, feather-pad inners, {dims} as placed.",
     "خداديتين 50 × 50 سم سدو بالبايبينج، ومسند أسطواني صوف صدئي مكشكش، حشو ريش، {dims} زي ما هي متحطة.", mod="classic_bed")
proc("CNS-NJD-NJD-140", "console", "furniture", "NJD", "Najdi plaster console, pierced triangles, walnut top, 140 cm",
     "كونسول نجدي جبس، مثلثات مفرغة، سطح جوز، 140 سم", "console_najdi", {},
     {"body": [PLS, TDL], "top": [WAL, TEA, TRV]}, {"body": PLS, "top": WAL},
     ARB + WRM, ["entrance", "living", "majlis", "dining"], "mid", 3900, C(0.45),
     "Lime-plaster ends on a timber core pierced with stacked Najdi triangles, low plaster shelf, walnut top and a back upstand crowned with triangular merlons, {dims}.",
     "جناب جير على قلب خشب مفرغة بمثلثات نجدية فوق بعض، ورف جبس واطي، وسطح جوز، وضهر قايم فوقه شرافات مثلثة، {dims}.")
# ================================================================== GULF (Omani, Emirati, Gulf modern)
proc("CHT-MND-OMN-090", "blanket_chest", "furniture", "OMN", "Mandoos chest, teak with brass studs, 90 cm",
     "صندوق مندوس، ساج بمسامير نحاس، 90 سم", "mandoos", {},
     {"wood": [TEA, WAL], "metal": [BRS, SLV]}, {"wood": TEA, "metal": BRS},
     ARB + CLS, LIV + ["master_bedroom", "entrance"], "premium", 5400, C(0.5),
     "Gulf mandoos chest: solid teak on block feet, moulded lid, three raised front panels outlined in rows of brass studs, brass corner plates, lock plate and side handles; lid stay, {dims}.",
     "صندوق مندوس خليجي: ساج طبيعي على رجول بلوك، وغطا بكرانيش، وتلات حشوات بارزة قدام محددة بصفوف مسامير نحاس، وزوايا ونقطة قفل ومقابض جناب نحاس؛ ومسّاك للغطا، {dims}.")
proc("DEC-MBK-OMN-016", "incense_burner", "decor", "OMN", "Omani incense burner, teak with silver bowl",
     "مبخرة عمانية، ساج بطاسة فضة", "mabkhara_omani", {},
     {"wood": [TEA, WAL], "metal": [SLV, BRS]}, {"wood": TEA, "metal": SLV},
     ARB + CLS, LIV + ["entrance"], "mid", 850, C(),
     "Square teak incense burner on block feet with a stepped waist, silver-clad bowl, silver band and corner studs; heat-proof liner, {dims}.",
     "مبخرة ساج مربعة على رجول بلوك بوسط متدرج، وطاسة مكسوة فضة، وحزام وزوايا فضة؛ وبطانة بتستحمل الحرارة، {dims}.")
proc("FLP-BRJ-EMR-030", "floor_lamp", "lighting", "EMR", "Barjeel wind-tower floor lamp, plaster and oak",
     "أباجورة أرضية على شكل برجيل، جبس وبلوط", "floor_lamp_barjeel", {},
     {"body": [PLS, TDL], "wood": [OAK, TEA, WAL], "glass": [GOP], "bulb": [BLB]}, {"body": PLS, "wood": OAK, "glass": GOP, "bulb": BLB},
     ARB + WRM, LIV + ["entrance", "master_bedroom"], "mid", 2900, C(),
     "Square plaster tower on an oak base; the head has oak louvres on four faces round an opal glass core, capped with a stepped parapet; E27 LED 9 W 2700 K, foot dimmer, {dims}.",
     "برج جبس مربع على قاعدة بلوط؛ الراس فيه شيش بلوط على الأربع وشوش حوالين قلب زجاج أوبال، وفوقه حاجز متدرج؛ لمبة LED E27 9 وات 2700 كلفن، ودايمر رجل، {dims}.")
proc("WPN-ARS-EMR-090", "wall_panel", "architectural", "EMR", "Arish palm-rib wall panel in a teak frame, 90 x 120",
     "لوحة حائط عريش من جريد النخل بإطار ساج، 90 × 120", "arish_panel", {},
     {"frame": [TEA, WAL], "fibre": [PLM]}, {"frame": TEA, "fibre": PLM},
     ARB + WRM + BOH, LIV + ["entrance", "dining"], "mid", 1900, C(),
     "Teak frame filled with close-set date-palm ribs bound by three plaited palm-leaf bands front and back, sealed; wall-hung, {dims}.",
     "إطار ساج مليان جريد نخل جنب بعض ومربوط بتلات شرايط خوص مضفور قدام وورا، معزول؛ يتعلق على الحيطة، {dims}.")
proc("CTB-MRB-GLF-140", "coffee_table", "furniture", "GLF", "Gulf coffee table, cream marble with brass edge, walnut plinth, 140 cm",
     "ترابيزة قهوة خليجي، رخام كريمي بحافة نحاس، قاعدة جوز، 140 سم", "coffee_gulf", {},
     {"top": [CRM, WMB, TRV], "metal": [BRS, BBZ], "base": [WAL, SMK]}, {"top": CRM, "metal": BRS, "base": WAL},
     ARB + CLS, LIV, "premium", 7800, C(0.45),
     "Cream marble slab edged in satin brass on a recessed walnut plinth with a brass inlay band, {dims}.",
     "لوح رخام كريمي بحافة نحاس ساتان على قاعدة جوز غاطسة بحزام نحاس مطعّم، {dims}.")
proc("ARM-MJL-GLF-092", "armchair", "furniture", "GLF", "Gulf majlis armchair on a walnut plinth, taupe velvet",
     "كرسي مجلس خليجي على قاعدة جوز، مخمل توبي", "armchair_gulf", {},
     {"base": [WAL, SMK], "metal": [BRS, BBZ], "fabric": [TAU, CHP, IVV, EMR], "cushion": [TAU, CHP, IVV, EMR]},
     {"base": WAL, "metal": BRS, "fabric": TAU, "cushion": TAU},
     ARB + CLS, LIV, "premium", 5600, C(0.6),
     "Low wide armchair for a Gulf majlis: walnut plinth with a brass band, deep box seat, upright back cushion and track arms in taupe velvet, {dims}.",
     "كرسي واطي عريض لمجلس خليجي: قاعدة جوز بحزام نحاس، وقعدة بوكس عميقة، وخدادية ضهر قايمة، ومساند مستقيمة بمخمل توبي، {dims}.")
seated(1, 0.44)
# ================================================================== ISLAMIC (Moroccan, Andalusian, Cairene, Islamic modern)
proc("CTB-ZLG-MRC-080", "coffee_table", "furniture", "MRC", "Moroccan octagonal coffee table, zellige top, wrought iron, 80 cm",
     "ترابيزة قهوة مغربي مثمنة، سطح زليج، حديد مشغول، 80 سم", "coffee_zellige", {},
     {"tile": [ZLG, TSN], "metal": [PBK, BRS]}, {"tile": ZLG, "metal": PBK},
     BOH + ARB, LIV, "mid", 3600, C(0.45),
     "Octagonal top of hand-cut zellige (emerald and cobalt stars) set in a wrought-iron rim on four legs with scrolled feet and brackets and a ring stretcher, {dims}.",
     "سطح مثمن زليج مقطوع يدوي (نجوم زمردي وكوبالت) في إطار حديد مشغول على أربع رجول برجل ملفوفة ودعامات وحلقة ربط، {dims}.")
proc("STB-ZLG-MRC-046", "side_table", "furniture", "MRC", "Moroccan round side table, zellige top, wrought iron",
     "ترابيزة جنب مغربي مدورة، سطح زليج، حديد مشغول", "side_zellige", {},
     {"tile": [ZLG, TSN], "metal": [PBK, BRS]}, {"tile": ZLG, "metal": PBK},
     BOH + ARB, LIV + ["master_bedroom"], "mid", 1700, C(0.3),
     "Round zellige top in an iron rim on a three-leg wrought-iron base with scrolls and a ring stretcher, {dims}.",
     "سطح زليج مدور في إطار حديد على قاعدة حديد مشغول بتلات رجول وزخارف ملفوفة وحلقة ربط، {dims}.")
proc("SOF-SDR-MRC-220", "sofa", "furniture", "MRC", "Moroccan sedari banquette with arched apron and bolsters, 220 cm",
     "سداري مغربي بمريلة أقواس ومساند أسطوانية، 220 سم", "sedari", {},
     {"base": [TEA, WAL, PTE], "fabric": [TER, RST, EMR, OAT], "cushion": [KLM, TER, EMR, RST]}, {"base": TEA, "fabric": TER, "cushion": EMR},
     BOH + ARB, LIV, "premium", 8400, C(0.8),
     "Long low banquette: teak base with an apron cut in six pointed arches, firm terracotta mattress, three emerald back cushions and round bolsters at the ends, {dims}.",
     "كنبة طويلة واطية: قاعدة ساج بمريلة مقصوصة ست أقواس مدببة، ومرتبة تيراكوتا ناشفة، وتلات مساند زمردي، ومساند أسطوانية في الطرفين، {dims}.")
seated(3, 0.41)
proc("VAS-TDL-MRC-046", "vase", "decor", "MRC", "Three tadelakt vessels, warm blush",
     "تلات أواني تدلاكت، وردي ترابي", "vases_tadelakt", {},
     {"body": [TDL, PLS]}, {"body": TDL},
     ARB + BOH + WRM, LIV + ["master_bedroom", "entrance", "bathroom"], "entry", 780, C(),
     "Tall bottle, round jar and low bowl in burnished tadelakt over a clay body, sealed with black soap and wax, decorative only, {dims} as grouped.",
     "زجاجة طويلة، وبرطمان مدور، وطبق واطي بتدلاكت ملمّع على جسم طين، معزول بالصابون البلدي والشمع، للزينة بس، {dims} زي ما هي متجمعة.")
proc("MIR-HRS-AND-072", "mirror", "decor", "AND", "Andalusian horseshoe-arch mirror with zellige alfiz",
     "مراية أندلسية بقوس حدوة وإطار زليج", "mirror_horseshoe", {},
     {"tile": [ZLG, IZN], "metal": [BRS, BBZ], "mirror": [MIR], "frame": [WAL, TEA]}, {"tile": ZLG, "metal": BRS, "mirror": MIR, "frame": WAL},
     ARB + BOH, ["entrance", "living", "bathroom"], "premium", 3400, C(),
     "Horseshoe-arch mirror with a brass rim inside a squared alfiz of hand-cut zellige, walnut outer edge; wall-hung on a cleat, {dims}.",
     "مراية بقوس حدوة حصان بحافة نحاس جوه إطار مربع (ألفيز) زليج مقطوع يدوي، وحافة خارجية جوز؛ تتعلق بكلبس، {dims}.")
proc("CNS-HRS-AND-120", "console", "furniture", "AND", "Andalusian console, horseshoe-arch aprons, zellige-inset top, 120 cm",
     "كونسول أندلسي، مريلة بأقواس حدوة، سطح مطعّم زليج، 120 سم", "console_horseshoe", {},
     {"wood": [WAL, TEA], "tile": [ZLG, IZN, TSN]}, {"wood": WAL, "tile": ZLG},
     ARB + BOH, ["entrance", "living", "dining"], "premium", 4800, C(0.45),
     "Walnut console whose front apron is pierced with five horseshoe arches and each side with one, square legs, top framed in walnut round an inset zellige panel, {dims}.",
     "كونسول جوز مريلته الأمامية مفرّغة خمس أقواس حدوة وكل جنب قوس واحد، ورجول مربعة، وسطح بإطار جوز حوالين حشوة زليج، {dims}.")
proc("CAB-MSH-CRN-100", "display_cabinet", "furniture", "CRN", "Cairene cabinet with turned mashrabiya doors, walnut, 100 cm",
     "دولاب قاهري بضلف مشربية خرط، جوز، 100 سم", "cabinet_turned_mashrabiya", {},
     {"wood": [WAL, TEA], "lattice": [WAL, TEA], "metal": [BRS, BBZ]}, {"wood": WAL, "lattice": WAL, "metal": BRS},
     ARB + CLS, LIV + ["dining", "entrance", "home_office"], "luxury", 11800, C(0.7),
     "Walnut cabinet: panelled lower doors, upper doors filled with true turned mashrabiya (rods with turned beads at every node and between), two shelves, moulded cornice, brass knobs; wall-fixed, {dims}.",
     "دولاب جوز: ضلف تحت بحشوات، وضلف فوق مليانة مشربية خرط حقيقي (عيدان بخرزات مخروطة عند كل تقاطع وبينهم)، ورفين، وكرنيش، ومقابض نحاس؛ بيتثبت في الحيطة، {dims}.")
proc("STB-KRS-CRN-050", "side_table", "furniture", "CRN", "Kursi hexagonal side table, mother-of-pearl inlay",
     "كرسي (ترابيزة) سداسي، تطعيم صدف", "kursi_cairene", {},
     {"body": [MOPW, WAL], "top": [MOPW, WAL]}, {"body": MOPW, "top": MOPW},
     ARB + CLS, LIV + ["entrance"], "premium", 4200, C(0.3),
     "Hexagonal kursi table: six sides cut with pointed arches leaving corner legs, low shelf, moulded top; walnut inlaid with mother-of-pearl stars and bone fillets, {dims}.",
     "ترابيزة كرسي سداسية: ست جناب مقصوصة أقواس مدببة والزوايا بقت رجول، ورف واطي، وسطح بكرانيش؛ جوز مطعّم بنجوم صدف وخطوط عضم، {dims}.")
proc("PND-STR-ISL-032", "pendant", "lighting", "ISL", "Eight-point star pendant, pierced brass and opal glass",
     "نجفة نجمة تمانية، نحاس مخرّم وزجاج أوبال", "pendant_star", {},
     {"metal": [BRS, BBZ, PBK], "glass": [GOP], "bulb": [BLB]}, {"metal": BRS, "glass": GOP, "bulb": BLB},
     ARB + MOD, LIV + ["entrance", "dining"], "mid", 2300, C(),
     "Eight-point star lantern in pierced brass (star lattice front and back, solid band round the edge) over an opal glass core, on a rod with canopy and finial; E27 LED 9 W 2700 K, {dims}.",
     "فانوس نجمة تمانية نحاس مخرّم (شبك نجوم قدام وورا، وحزام مقفول حوالين الحرف) على قلب زجاج أوبال، على عمود بقاعدة سقف وزخرفة تحت؛ لمبة LED E27 9 وات 2700 كلفن، {dims}.")
proc("CTB-STR-ISL-100", "coffee_table", "furniture", "ISL", "Eight-point star coffee table, walnut with brass inlay, 100 cm",
     "ترابيزة قهوة نجمة تمانية، جوز بتطعيم نحاس، 100 سم", "coffee_star", {},
     {"wood": [WAL, SMK, TEA], "metal": [BRS, BBZ]}, {"wood": WAL, "metal": BRS},
     ARB + MOD, LIV, "premium", 5200, C(0.45),
     "Eight-point star top in solid walnut with an inlaid brass star line, on an octagonal walnut plinth with a brass band, {dims}.",
     "سطح نجمة تمانية جوز طبيعي بخط نجمة نحاس مطعّم، على قاعدة جوز مثمنة بحزام نحاس، {dims}.")
# ================================================================== LEVANT / PERSIAN / OTTOMAN
proc("CHT-MOP-DMC-100", "blanket_chest", "furniture", "DMC", "Damascene chest, mother-of-pearl inlay, 100 cm",
     "صندوق شامي، تطعيم صدف، 100 سم", "chest_mop", {},
     {"body": [MOPW], "wood": [WAL, SMK], "metal": [BRS, SLV]}, {"body": MOPW, "wood": WAL, "metal": BRS},
     ARB + CLS, LIV + ["master_bedroom", "entrance", "home_office"], "luxury", 9800, C(0.5),
     "Chest with body and lid in Damascene mother-of-pearl and bone inlay on dark walnut, walnut mouldings and block feet, brass escutcheon and ring handles; lid stay, {dims}.",
     "صندوق جسمه وغطاه تطعيم صدف وعضم شامي على جوز غامق، وكرانيش ورجول جوز، ونقطة قفل ومقابض حلقة نحاس؛ ومسّاك للغطا، {dims}.")
proc("ARM-MOP-DMC-062", "armchair", "furniture", "DMC", "Damascene armchair, mother-of-pearl inlay, crimson velvet seat",
     "كرسي شامي بمساند، تطعيم صدف، قعدة قطيفة قرمزي", "armchair_mop", {},
     {"frame": [MOPW, WAL], "fabric": [OTV, BRG, EMR, IVV]}, {"frame": MOPW, "fabric": OTV},
     ARB + CLS, LIV + ["entrance", "master_bedroom"], "luxury", 6900, C(0.5),
     "Square-section frame inlaid with mother-of-pearl, flat arms on turned supports, arched crest pierced with a star, fretted splat and a crimson-and-gold velvet seat pad, {dims}.",
     "إطار مقطعه مربع مطعّم صدف، ومساند مسطحة على دعامات مخروطة، وتاج مقوس مفرّغ بنجمة، وضهر مخرّم، وقعدة قطيفة قرمزي ودهبي، {dims}.")
seated(1, 0.47)
proc("MIR-MOP-DMC-080", "mirror", "decor", "DMC", "Damascene mirror, mother-of-pearl frame, pointed arch, 80 cm",
     "مراية شامي، إطار تطعيم صدف، قوس مدبب، 80 سم", "mirror_mop", {},
     {"frame": [MOPW], "wood": [WAL, SMK], "mirror": [MIR]}, {"frame": MOPW, "wood": WAL, "mirror": MIR},
     ARB + CLS, ["entrance", "living", "master_bedroom"], "premium", 4600, C(),
     "Wide inlaid frame round a pointed-arch mirror, walnut mouldings and a stepped crest; wall-hung on a cleat, {dims}.",
     "إطار عريض مطعّم حوالين مراية بقوس مدبب، وكرانيش جوز، وتاج متدرج؛ تتعلق بكلبس، {dims}.")
proc("CNS-ABL-DMC-130", "console", "furniture", "DMC", "Ablaq console, black and white marble courses, 130 cm",
     "كونسول أبلق، صفوف رخام أسود وأبيض، 130 سم", "console_ablaq", {},
     {"stone": [WMB, CRM, TRV], "accent": [BMB]}, {"stone": WMB, "accent": BMB},
     ARB + CLS + MOD, ["entrance", "living", "dining"], "luxury", 8900, C(0.45),
     "Two end piers of alternating white and black marble courses (ablaq), white marble top inlaid with a black border, black marble lower shelf; about 160 kg, {dims}.",
     "عمودين في الطرفين صفوف رخام أبيض وأسود بالتبادل (أبلق)، وسطح رخام أبيض بحافة سودا مطعّمة، ورف تحت رخام أسود؛ حوالي 160 كجم، {dims}.")
proc("SOF-DVN-OTM-280", "sofa", "furniture", "OTM", "Ottoman divan, crimson-and-gold velvet, 280 cm",
     "ديوان عثماني، قطيفة قرمزي ودهبي، 280 سم", "divan", {},
     {"wood": [WAL, SMK], "fabric": [BRG, OTV, EMR, NVY], "cushion": [OTV, BRG, EMR, BRC]}, {"wood": WAL, "fabric": BRG, "cushion": OTV},
     ARB + CLS, LIV, "luxury", 12800, C(0.8),
     "Long low divan: walnut platform on turned feet, burgundy velvet mattress, four upright back cushions and two bolsters in crimson-and-gold voided velvet, {dims}.",
     "ديوان طويل واطي: منصة جوز على رجول مخروطة، ومرتبة مخمل عنابي، وأربع مساند ضهر قايمة ومسندين أسطوانيين قطيفة قرمزي ودهبي، {dims}.")
seated(4, 0.37)
proc("ART-IZN-OTM-110", "wall_art", "decor", "OTM", "Iznik-style tile panel in a walnut frame, 4 x 3 tiles",
     "لوحة بلاط على طراز إزنيك بإطار جوز، 4 × 3 بلاطات", "iznik_panel", {},
     {"tile": [IZN], "frame": [WAL, SMK]}, {"tile": IZN, "frame": WAL},
     ARB + BOH, LIV + ["entrance", "dining", "bathroom"], "premium", 3800, C(),
     "Twelve 25 cm glazed fritware tiles in an original Iznik-style tulip and saz-leaf design, set on a backing board in a walnut moulding; wall-hung, {dims}.",
     "اتناشر بلاطة 25 سم خزف مزجج بتصميم أصلي على طراز إزنيك (توليب وورق ساز)، على لوح في إطار جوز؛ تتعلق على الحيطة، {dims}.")
proc("CUS-OTV-OTM-050", "throw_cushion", "textiles", "OTM", "Ottoman velvet cushion trio: two squares and a bolster",
     "طقم خداديات قطيفة عثماني: اتنين مربع ومسند أسطواني", "cushions_classic", {},
     {"cushion": [OTV, BRG], "fabric": [BRG, OTV, EMR]}, {"cushion": OTV, "fabric": BRG},
     ARB + CLS, LIV + ["master_bedroom"], "mid", 720, C(),
     "Two 50 x 50 cm piped squares in crimson-and-gold voided velvet and a gathered burgundy velvet bolster, feather-pad inners, {dims} as placed.",
     "خداديتين 50 × 50 سم قطيفة قرمزي ودهبي بالبايبينج، ومسند أسطواني مخمل عنابي مكشكش، حشو ريش، {dims} زي ما هي متحطة.", mod="classic_bed")
proc("RUG-PRS-PRS-250", "rug", "textiles", "PRS", "Persian-style medallion carpet, red and navy, 250 x 350",
     "سجادة على الطراز الفارسي بميدالية، أحمر وكحلي، 250 × 350", "rug_plain", {"W": 2.50, "L": 3.50, "t": 0.012},
     {"fabric": [PRS]}, {"fabric": PRS},
     ARB + BOH + CLS, LIV + ["master_bedroom", "dining"], "luxury", 9500, C(),
     "Hand-knotted wool carpet in the Persian manner: red field with a dense lattice of rosettes and leaves, 16-lobed navy medallion with pendants, quarter-medallion corners, navy border with cartouches; original design, {dims}.",
     "سجادة صوف معقودة يدوي على الطريقة الفارسية: أرضية حمرا بشبكة كثيفة من الورود والورق، وميدالية كحلي بـ16 فص ومعاليق، وأركان ربع ميدالية، وبرواز كحلي بخراطيش؛ تصميم أصلي، {dims}.", mod="bedroom")
proc("MIR-MSC-PRS-064", "mirror", "decor", "PRS", "Aineh-kari mirror-mosaic medallion, 64 cm",
     "ميدالية موزاييك مرايات (آينه كاري)، 64 سم", "mirror_mosaic", {},
     {"base": [PLS, WAL], "mirror": [MIR]}, {"base": PLS, "mirror": MIR},
     ARB + CLS, LIV + ["entrance"], "premium", 3200, C(),
     "Round plaster medallion faced with some 230 small mirror facets set at slightly varied angles in a central star and rings, inside a moulded rim; wall-hung, {dims}.",
     "ميدالية جبس مدورة مغطية بحوالي 230 قطعة مراية صغيرة متركبة بزوايا مختلفة شوية في نجمة في النص وحلقات، جوه حافة بكرانيش؛ تتعلق على الحيطة، {dims}.")
proc("VAS-TRQ-PRS-046", "vase", "decor", "PRS", "Three Persian turquoise-glazed vessels",
     "تلات أواني فارسي بطلاء فيروزي", "vases_turquoise", {},
     {"body": [TRQ]}, {"body": TRQ},
     ARB + BOH, LIV + ["entrance", "master_bedroom", "dining"], "entry", 690, C(),
     "Long-necked bottle, round jar and footed bowl in fritware under an alkaline turquoise glaze, {dims} as grouped.",
     "زجاجة برقبة طويلة، وبرطمان مدور، وطبق برجل من الخزف بطلاء فيروزي قلوي، {dims} زي ما هي متجمعة.")
proc("TLP-TRQ-PRS-038", "table_lamp", "lighting", "PRS", "Persian turquoise gourd table lamp, linen drum shade",
     "أباجورة ترابيزة فارسي قرعة فيروزي، أباجورة كتان أسطوانية", "lamp_turquoise", {},
     {"body": [TRQ], "metal": [BRS, BBZ], "shade": [LIN, OAT], "bulb": [BLB]}, {"body": TRQ, "metal": BRS, "shade": LIN, "bulb": BLB},
     ARB + BOH, LIV + ["master_bedroom"], "mid", 1250, C(),
     "Turquoise-glazed gourd body on a brass foot with brass neck, tapered linen drum shade; E27 LED 7 W 2700 K, inline switch, {dims}.",
     "جسم قرعة بطلاء فيروزي على رجل نحاس ورقبة نحاس، وأباجورة كتان أسطوانية مسلوبة؛ لمبة LED E27 7 وات 2700 كلفن، ومفتاح على السلك، {dims}.")

assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "21-arabic-family", "items": items},
          open(os.path.join(HERE, "batch_21_arabic_family.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items))
