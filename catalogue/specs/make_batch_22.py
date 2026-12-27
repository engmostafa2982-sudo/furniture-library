"""Writes batch_22_style_sofas.json: style sofas 1-40 of 101 (site families modern 13, classic 16,
arabic 11). Run: python3 -I catalogue/specs/make_batch_22.py
Every sofa is an original procedural design (tools/procedural/sofa_kit.sofa); no designer or brand
forms are reproduced. Each is named after its site style (site_style field) and offered in at least
10 upholstery colourways (slots.upholstery). Prices are estimates for the Saudi market."""
import json, os
from sofa_styles import F, V, L, B, make_items, existing_sofa_codes, HERE

WAL, TEA, OAK, SMK, WOK, MAH = "MAT-WOD-WAL-066", "MAT-WOD-TEA-068", "MAT-WOD-OAK-068", "MAT-WOD-SMK-068", "MAT-WOD-WOK-068", "MAT-WOD-MAH-066"
BRS, BBZ, CHRM, BLKM, SST, NKL, GLF, SLV = "MAT-MET-BRS-007", "MAT-MET-BBZ-001", "MAT-MET-CHR-001", "MAT-MET-BLK-046", "MAT-MET-SST-001", "MAT-MET-NKL-001", "MAT-MET-GLF-001", "MAT-MET-SLV-001"
PWH, PGW, PGB, PBK, PNV, PGR, PDE, PBL, PYE, PTE, PQT, PHJ = ("MAT-PNT-WHT-001", "MAT-PNT-GWH-001", "MAT-PNT-GBK-001", "MAT-PNT-BLK-001", "MAT-PNT-NVY-001",
    "MAT-PNT-GRG-001", "MAT-PNT-DEG-001", "MAT-PNT-BLS-001", "MAT-PNT-YEL-001", "MAT-PNT-TEA-001", "MAT-PNT-QAT-001", "MAT-PNT-HJG-001")
CON, SND, TRV, MRB, CANE = "MAT-CON-GRY-001", "MAT-STN-SND-001", "MAT-STN-TRV-009", "MAT-STN-MRB-014", "MAT-CAN-WEB-001"
DMS, BRC, TRT, SDU, OTV, TER, SAD, KLM = "MAT-FAB-DMS-001", "MAT-FAB-BRC-001", "MAT-FAB-TRT-001", "MAT-FAB-SDU-001", "MAT-FAB-OTV-001", "MAT-FAB-TER-085", "MAT-TEX-SAD-001", "MAT-TEX-KLM-001"
MOD, WRM, SCN, CLS, ARB, BOH = ["modern"], ["warm_contemporary"], ["scandinavian"], ["modern_classic"], ["modern_arabic"], ["bohemian"]
LV, LM = ["living"], ["living", "majlis"]

R = []
def S(style, abbr, styles, tier, price, colours, kit, rooms=LV, **kw):
    R.append(dict(style=style, abbr=abbr, styles=styles, tier=tier, price=price, colours=colours, kit=kit, rooms=rooms, **kw))

# ============================================================ MODERN family (13)
S("modern", "MDN", MOD, "mid", 6900,
  [F("STN"), F("CHR"), F("FOG"), F("OAT"), F("SGE"), F("IND"), F("PTL"), F("BLK"), F("COC"), F("OLV")],
  dict(W=2.40, D=0.95, H=0.78, seat_h=0.44, arm="track", arm_w=0.14, arm_h=0.60, back="loose", base="legs", leg="metal", leg_h=0.14, soft=0.02),
  metal=[BLKM, CHRM, BBZ])
S("contemporary", "CTM", WRM + MOD, "mid", 7600,
  [F("OAT"), F("STN"), F("GRG"), F("SND"), F("LIN"), F("FOG"), F("SGE"), F("BLS"), F("MOS"), F("COC")],
  dict(W=2.30, D=0.96, H=0.80, seat_h=0.44, arm="slope", arm_w=0.20, arm_h=0.62, back="loose", base="plinth", plinth_h=0.07, plinth_inset=0.06, soft=0.05, seat_n=2),
  wood=[OAK, SMK, WAL])
S("monochrome", "MNC", MOD, "mid", 8200,
  [L("BLK"), L("WHT"), L("GRY"), F("CHR"), F("BLK"), F("FOG"), V("GRY"), V("BLK"), B("CHR"), B("GRY")],
  dict(W=2.20, D=0.92, H=0.74, seat_h=0.43, arm="block", arm_w=0.20, arm_h=0.60, back="tight", back_t=0.20, seat="bench", base="legs", leg="metal", leg_h=0.08, soft=0.02),
  metal=[CHRM, BLKM])
S("futuristic", "FUT", MOD, "premium", 11800,
  [B(), B("GRY"), L("WHT"), L("GRY"), V("IVR"), V("GRY"), V("SAP"), V("TEA"), V("BLK"), V("LIL")],
  dict(W=2.60, D=1.00, H=0.74, seat_h=0.42, arm="round", arm_w=0.26, arm_h=0.56, back="tight", back_t=0.24, seat="bench", base="plinth", plinth_h=0.06, plinth_inset=0.12, soft=0.08),
  wood=[PGW, PWH, CHRM], base_note=("gloss lacquer, set back so the sofa appears to float", "لاكيه لامع وداخل لجوه علشان الكنبة تبان طايرة"))
S("minimalist", "MIN", MOD + WRM, "mid", 5200,
  [F("STN"), F("FOG"), F("LIN"), F("OAT"), F("GRG"), F("CHR"), F("SND"), F("BLK"), F("SGE"), F("MNT")],
  dict(W=2.10, D=0.88, H=0.76, seat_h=0.44, arm="pad", arm_w=0.06, arm_h=0.58, back="tight", back_t=0.12, seat="bench", base="legs", leg="metal", leg_h=0.18, soft=0.015),
  metal=[BLKM, SST])
S("warm_minimalism", "WMN", WRM, "mid", 7200,
  [F("OAT"), F("LIN"), F("SND"), F("CML"), F("GRG"), B("OAT"), B(), F("STN"), F("COC"), F("SGE")],
  dict(W=2.30, D=0.96, H=0.78, seat_h=0.44, arm="track", arm_w=0.18, arm_h=0.60, back="loose", base="plinth", plinth_h=0.08, plinth_inset=0.02, soft=0.05, seat_n=2),
  wood=[OAK, WOK, WAL])
S("organic_modern", "ORG", WRM + MOD, "premium", 9800,
  [B(), B("OAT"), B("TDY"), B("SGE"), B("BLS"), B("GRY"), B("CHR"), F("OAT"), F("LIN"), F("SND")],
  dict(W=2.50, D=1.00, H=0.74, seat_h=0.42, seat_t=0.16, arm="round", arm_w=0.28, arm_h=0.60, back="tight", back_t=0.24, seat="bench", base="floor", soft=0.10))
S("modern_luxury", "MLX", MOD + CLS, "luxury", 14500,
  [L("BLK"), L("CHC"), V("BLK"), V("SAP"), V("BTL"), V("TAU"), V("CGN"), V("GRY"), L("NVY"), L("CAR")],
  dict(W=2.60, D=0.98, H=0.80, seat_h=0.44, arm="block", arm_w=0.24, arm_h=0.64, back="channel", tuft_n=10, base="legs", leg="metal", leg_h=0.10, soft=0.03, seat_n=3),
  metal=[BBZ, BRS, BLKM])
S("quiet_luxury", "QTL", WRM + CLS, "premium", 13800,
  [V("IVR"), V("TAU"), V("CHP"), F("OAT"), F("SND"), F("GRG"), B("OAT"), L("CRM"), L("CAR"), F("COC")],
  dict(W=2.40, D=0.96, H=0.74, seat_h=0.44, arm="shelter", arm_w=0.16, arm_h=0.74, back="tight", back_t=0.18, base="legs", leg="block", leg_h=0.06, soft=0.03, seat_n=2),
  wood=[WAL, SMK, OAK])
S("hotel_luxe", "HTL", MOD + CLS, "luxury", 15800,
  [V("CHP"), V("TAU"), V("EMR"), V("NVY"), V("BTL"), V("SAP"), V("OGD"), V("MUS"), V("GRY"), V("IVR")],
  dict(W=2.80, D=0.98, H=0.82, seat_h=0.45, arm="pad", arm_w=0.10, arm_h=0.62, back="buttoned", tuft_n=6, back_t=0.20, base="plinth", plinth_h=0.10, plinth_inset=0.05, pillows=4, soft=0.025, seat_n=3),
  wood=[WAL, SMK, BRS], accent=[V("TAU"), V("OGD"), V("CHP"), BRC], rooms=LM)
S("mid_century", "MCN", SCN + MOD, "mid", 6400,
  [F("MUS"), F("OLV"), F("RST"), F("OCH"), F("TEA"), F("PTL"), F("CML"), F("SGE"), F("CHR"), L("TAN")],
  dict(W=2.10, D=0.86, H=0.80, seat_h=0.44, arm="pad", arm_w=0.07, arm_h=0.58, back="buttoned", tuft_n=6, back_t=0.16, seat="bench", base="legs", leg="splay", leg_h=0.18, leg_r=0.020, soft=0.02),
  wood=[TEA, WAL])
S("bauhaus", "BHS", MOD + SCN, "mid", 7400,
  [L("BLK"), L("TAN"), L("WHT"), L("RED"), L("NVY"), L("GRY"), L("CRM"), F("RED"), F("CBT"), F("YEL")],
  dict(W=1.90, D=0.84, H=0.74, seat_h=0.43, arm="block", arm_w=0.12, arm_h=0.58, back="tight", back_t=0.16, base="legs", leg="sled", leg_h=0.12, soft=0.015, seat_n=2),
  metal=[CHRM, BLKM])
S("brutalist", "BRT", MOD, "premium", 8800,
  [F("CHR"), F("STN"), F("FOG"), F("GRG"), F("BLK"), F("SND"), F("MOS"), F("OCH"), F("RST"), F("COC")],
  dict(W=2.40, D=0.98, H=0.70, seat_h=0.42, arm="block", arm_w=0.30, arm_h=0.50, back="tight", back_t=0.22, seat="bench", base="plinth", plinth_h=0.16, plinth_inset=0.0, soft=0.015),
  wood=["MAT-CON-BRD-001", CON, SMK], base_note=("board-formed concrete", "خرسانة بأثر ألواح الشدة"))

# ============================================================ CLASSIC family (16)
S("classic", "CLA", CLS, "premium", 9800,
  [V("CHP"), V("TAU"), V("BRG"), V("NVY"), V("EMR"), V("IVR"), V("SLT"), V("CGN"), V("OGD"), V("MUS")],
  dict(W=2.30, D=0.94, H=0.86, seat_h=0.46, arm="scroll", arm_w=0.19, arm_h=0.66, back="loose", base="legs", leg="turned", leg_h=0.13, seat_n=3),
  wood=[WAL, MAH])
S("neoclassic", "NEO", CLS, "premium", 9200,
  [V("IVR"), V("PWB"), V("NVY"), V("SLT"), V("GRY"), V("TAU"), V("BLS"), V("SAP"), F("LIN"), F("STN")],
  dict(W=2.20, D=0.90, H=0.84, seat_h=0.46, arm="track", arm_w=0.12, arm_h=0.66, back="buttoned", tuft_n=5, back_t=0.16, base="legs", leg="taper", leg_h=0.16, leg_r=0.024, welt_accent=True, pillows=2, seat_n=2, soft=0.02),
  wood=[PWH, PNV, WAL, GLF], accent=[V("NVY"), V("IVR"), V("BRG"), V("OGD")])
S("transitional", "TRN", CLS + WRM, "mid", 7800,
  [F("GRG"), F("STN"), F("OAT"), F("LIN"), F("FOG"), V("SLT"), V("TAU"), F("DNM"), F("SGE"), F("IND")],
  dict(W=2.30, D=0.95, H=0.84, seat_h=0.45, arm="roll", arm_w=0.17, arm_h=0.62, back="loose", base="legs", leg="square", leg_h=0.13, seat_n=3),
  wood=[PGR, WAL, OAK])
S("french_parisian", "FRP", CLS, "premium", 10400,
  [V("IVR"), V("PWB"), V("BLS"), V("LIL"), V("GRY"), F("SGE"), F("LIN"), F("MNT"), F("ROS"), V("TAU")],
  dict(W=2.00, D=0.86, H=0.92, seat_h=0.46, arm="slope", arm_w=0.12, arm_h=0.64, back="camel", camel=0.09, back_t=0.15, seat="bench", base="legs", leg="cabriole", leg_h=0.16, welt_accent=True, soft=0.03),
  wood=[PWH, PGR, GLF], accent=[V("IVR"), V("GRY"), V("OGD"), V("PWB")])
S("baroque", "BRQ", CLS, "luxury", 18500,
  [V("BRG"), DMS, V("EMR"), V("NVY"), V("OGD"), V("PLM"), V("CHP"), V("SAP"), V("BTL"), V("CGN")],
  dict(W=2.40, D=0.95, H=1.00, seat_h=0.47, arm="scroll", arm_w=0.19, arm_h=0.68, back="camel", camel=0.16, back_t=0.17, base="legs", leg="cabriole", leg_h=0.15, leg_r=0.026, fringe=True, nailheads=True, bolsters=True, seat_n=3, carve="baroque"),
  wood=[GLF, MAH, WAL], metal=[BRS, GLF], accent=[DMS, V("OGD"), V("BRG"), BRC])
S("rococo", "RCC", CLS, "premium", 13800,
  [V("PWB"), V("BLS"), V("LIL"), V("PNK"), F("MNT"), V("IVR"), F("SKY"), F("ROS"), V("CHP"), V("OGD")],
  dict(W=2.10, D=0.88, H=0.94, seat_h=0.46, arm="pad", arm_w=0.08, arm_h=0.64, back="camel", camel=0.12, back_t=0.15, seat="tufted", base="legs", leg="cabriole", leg_h=0.17, leg_r=0.020, carve="rococo"),
  wood=[GLF, PDE, PWH])
S("empire", "EMP", CLS, "premium", 14200,
  [V("BRG"), V("EMR"), V("NVY"), V("OGD"), V("CGN"), V("SAP"), V("BTL"), V("PLM"), V("CHP"), V("RST")],
  dict(W=2.20, D=0.90, H=0.86, seat_h=0.46, arm="scroll", arm_w=0.18, arm_h=0.66, back="tight", back_t=0.17, base="frame", leg="bun", leg_h=0.12, bolsters=True, nailheads=True, seat_n=2),
  wood=[MAH, WAL], metal=[GLF, BRS], accent=[V("OGD"), V("BRG"), V("EMR"), V("NVY")])
S("italian_classic", "ITC", CLS, "luxury", 16800,
  [V("IVR"), V("CHP"), V("TAU"), BRC, V("GRY"), V("SAP"), V("EMR"), V("BRG"), V("OGD"), V("BLS")],
  dict(W=2.50, D=0.96, H=0.90, seat_h=0.46, arm="scroll", arm_w=0.20, arm_h=0.68, back="tufted", tuft_n=10, base="legs", leg="turned", leg_h=0.14, leg_r=0.026, pillows=3, seat_n=3),
  wood=[GLF, MAH, WAL], accent=[BRC, V("OGD"), V("CHP"), V("IVR")], rooms=LM)
S("victorian", "VCT", CLS, "luxury", 15400,
  [L("OXB"), L("CHC"), L("TAN"), L("SDL"), L("NVY"), V("BTL"), V("BRG"), V("EMR"), TRT, V("PLM")],
  dict(W=2.20, D=0.92, H=0.80, seat_h=0.46, arm="roll", arm_w=0.18, arm_h=0.70, back="tufted", tuft_n=10, base="legs", leg="castor", leg_h=0.14, seat_n=2),
  wood=[MAH, WAL], metal=[BRS])
S("georgian", "GEO", CLS, "premium", 12600,
  [L("OXB"), L("CHC"), L("CAR"), L("SDL"), V("BRG"), V("NVY"), V("BTL"), V("CGN"), V("TAU"), V("OGD")],
  dict(W=2.20, D=0.90, H=0.86, seat_h=0.46, arm="track", arm_w=0.14, arm_h=0.68, back="tight", back_t=0.16, base="legs", leg="square", leg_h=0.16, leg_r=0.024, nailheads=True, seat_n=2, soft=0.04),
  wood=[MAH, WAL], metal=[BRS, BBZ])
S("regency", "RGY", CLS, "premium", 11600,
  [V("BRG"), V("NVY"), V("EMR"), V("OGD"), V("IVR"), V("SAP"), V("CHP"), V("MUS"), V("PWB"), V("BTL")],
  dict(W=2.00, D=0.86, H=0.82, seat_h=0.46, arm="flare", arm_w=0.12, arm_h=0.64, back="low", back_t=0.15, seat="bench", base="legs", leg="sabre", leg_h=0.18, leg_r=0.024, bolsters=True, welt_accent=True),
  wood=[MAH, WAL], accent=[V("OGD"), V("NVY"), V("BRG"), V("IVR")])
S("colonial", "CLN", CLS + BOH, "premium", 9400,
  [F("LIN"), F("OAT"), F("CML"), F("SND"), F("SGE"), F("OLV"), L("TAN"), L("SDL"), F("MOS"), F("COC")],
  dict(W=2.10, D=0.90, H=0.84, seat_h=0.45, arm="cane", arm_w=0.08, arm_h=0.64, back="cane", base="frame", leg="square", leg_h=0.12, pillows=2, seat_n=2),
  wood=[TEA, MAH, WAL], cane=[CANE], accent=[F("RST"), F("OLV"), F("CML"), KLM])
S("art_deco", "DCO", CLS + MOD, "luxury", 15800,
  [V("EMR"), V("BTL"), V("SAP"), V("OGD"), V("CHP"), V("BLK"), V("PLM"), V("TEA"), V("MUS"), V("PNK")],
  dict(W=2.30, D=0.96, H=0.80, seat_h=0.44, arm="round", arm_w=0.24, arm_h=0.62, back="channel", tuft_n=8, base="plinth", plinth_h=0.08, plinth_inset=0.02, soft=0.04, seat_n=2),
  wood=[PGB, WAL, BRS], base_note=("piano-black lacquer or brass", "لاكيه أسود بيانو أو نحاس"))
S("art_nouveau", "NVU", CLS, "premium", 11200,
  [F("SGE"), V("OLV"), F("MOS"), V("PLM"), V("OGD"), V("TEA"), V("CPR"), V("LIL"), V("RST"), V("CGN")],
  dict(W=2.10, D=0.88, H=0.90, seat_h=0.46, arm="wood", arm_w=0.06, arm_h=0.64, back="camel", camel=0.10, back_t=0.14, base="legs", leg="sabre", leg_h=0.14, seat_n=2, carve="nouveau"),
  wood=[WAL, MAH])
S("postmodern", "PMO", MOD + CLS, "mid", 7600,
  [F("BLS"), F("MNT"), F("LAV"), F("YEL"), F("CRL"), F("TRQ"), F("PNK"), F("SKY"), F("OCH"), F("CBT")],
  dict(W=2.20, D=0.94, H=0.82, seat_h=0.44, arm="block", arm_w=0.28, arm_h=0.62, back="tight", back_t=0.20, base="legs", leg="ball", leg_h=0.10, pillows=2, seat_n=2, soft=0.05),
  wood=[PBL, PYE, PTE, PWH], accent=[F("CRL"), F("YEL"), F("TRQ"), F("LAV")])
S("de_stijl", "DST", MOD, "mid", 6800,
  [F("RED"), F("YEL"), F("CBT"), F("BLK"), L("WHT"), L("RED"), L("BLK"), F("FOG"), F("CHR"), F("IND")],
  dict(W=2.00, D=0.88, H=0.76, seat_h=0.44, arm="block", arm_w=0.16, arm_h=0.58, back="tight", back_t=0.16, seat="bench", base="legs", leg="block", leg_h=0.10, pillows=2, soft=0.008),
  wood=[PBK, PWH], accent=[F("YEL"), F("CBT"), F("BLK"), F("RED")])

# ============================================================ ARABIC family (11 of 16)
S("najdi_modern", "NJD", ARB + WRM, "premium", 8600,
  [F("OAT"), F("CML"), F("SND"), TER, F("RST"), F("COC"), F("LIN"), F("GRG"), F("OCH"), L("TAN")],
  dict(W=2.60, D=0.92, H=0.74, seat_h=0.40, seat_t=0.15, arm="bolster", arm_w=0.22, arm_h=0.62, back="tight", back_t=0.18, seat="bench", base="plinth", plinth_h=0.12, plinth_inset=0.02, pillows=3, soft=0.03),
  wood=[WAL, TEA], accent=[SAD, KLM, TER, F("RST")], rooms=LM)
S("hijazi_modern", "HJZ", ARB + WRM, "premium", 10800,
  [V("EMR"), V("BTL"), V("TEA"), V("NVY"), V("IVR"), F("OAT"), F("LIN"), V("SAP"), F("TRQ"), F("PTL")],
  dict(W=2.30, D=0.90, H=0.88, seat_h=0.45, arm="wood", arm_w=0.07, arm_h=0.64, back="spindle", base="frame", leg="square", leg_h=0.12, seat_n=3),
  wood=[TEA, WAL, PHJ], rooms=LM, base_note=("a turned-spindle back that echoes a rawshan screen", "ضهر بعواميد مخروطة على روح الروشان"))
S("asiri", "ASR", ARB + BOH, "premium", 8200,
  [TER, F("RST"), F("OCH"), F("YEL"), V("EMR"), F("RED"), F("OAT"), F("CBT"), F("MOS"), F("COC")],
  dict(W=2.40, D=0.92, H=0.82, seat_h=0.43, arm="block", arm_w=0.14, arm_h=0.58, back="loose", base="plinth", plinth_h=0.14, plinth_inset=0.0, pillows=3, seat_n=3, soft=0.03),
  wood=[PQT, TEA], accent=[TER, F("RST"), V("EMR"), SAD], rooms=LM, base_note=("hand-painted Al-Qatt Al-Asiri bands", "مرسوم يدوي بخطوط القط العسيري"))
S("alula", "ALU", ARB + WRM, "premium", 11200,
  [F("CML"), F("SND"), F("OCH"), F("RST"), F("COC"), TER, F("OAT"), B("TDY"), L("SDL"), L("CAR")],
  dict(W=2.50, D=0.96, H=0.76, seat_h=0.43, arm="slope", arm_w=0.22, arm_h=0.58, back="tight", back_t=0.20, seat="bench", base="plinth", plinth_h=0.14, plinth_inset=0.03, plinth_blocks=3, soft=0.05),
  wood=["MAT-STN-ALU-001", TRV, TEA], rooms=LM, base_note=("three dressed blocks of honed AlUla sandstone", "تلات بلوكات حجر رملي عُلا مصقول مطفي"))
S("bedouin_sadu", "SDU", ARB + BOH, "mid", 5600,
  [SDU, F("RED"), F("RST"), F("BLK"), F("CML"), F("OCH"), TER, F("COC"), F("OAT"), L("TAN")],
  dict(W=2.40, D=0.90, H=0.70, seat_h=0.38, seat_t=0.16, arm="bolster", arm_w=0.20, arm_h=0.56, back="low", back_t=0.18, seat="bench", base="floor", pillows=3, soft=0.03),
  accent=[SAD, SDU, KLM, F("RED")], rooms=LM)
S("gulf_modern", "GLF", ARB + CLS, "luxury", 16500,
  [V("TAU"), V("CHP"), V("IVR"), V("GRY"), V("OGD"), V("SAP"), V("BTL"), V("CGN"), V("EMR"), V("BRG")],
  dict(W=3.00, D=1.00, H=0.82, seat_h=0.44, arm="track", arm_w=0.20, arm_h=0.62, back="buttoned", tuft_n=8, back_t=0.20, base="plinth", plinth_h=0.08, plinth_inset=0.03, pillows=4, seat_n=3, soft=0.03),
  wood=[MRB, WAL, BRS], accent=[V("OGD"), V("TAU"), BRC, V("CHP")], rooms=LM, base_note=("cream marble", "رخام كريمي"))
S("emirati", "EMI", ARB + WRM, "mid", 7800,
  [F("LIN"), F("OAT"), F("SND"), F("GRG"), F("SGE"), F("CML"), F("SKY"), F("TRQ"), F("MNT"), F("STN")],
  dict(W=2.30, D=0.92, H=0.80, seat_h=0.44, arm="pad", arm_w=0.10, arm_h=0.60, back="loose", base="frame", leg="block", leg_h=0.10, pillows=2, seat_n=2),
  wood=[OAK, WOK], accent=[F("TRQ"), F("SKY"), F("SND"), F("SGE")], rooms=LM)
S("arab_contemporary", "ARC", ARB + MOD, "premium", 9600,
  [V("TAU"), V("CHP"), F("OAT"), F("CML"), F("SND"), V("EMR"), V("NVY"), V("CGN"), L("CAR"), F("GRG")],
  dict(W=2.40, D=0.95, H=0.80, seat_h=0.44, arm="round", arm_w=0.18, arm_h=0.60, back="loose", base="legs", leg="block", leg_h=0.08, welt_accent=True, pillows=3, seat_n=3, soft=0.04),
  wood=[WAL, SMK], accent=[BRC, OTV, V("EMR"), V("OGD")], rooms=LM)
S("omani", "OMN", ARB, "premium", 10200,
  [F("RST"), TER, F("OCH"), V("EMR"), V("BTL"), V("NVY"), F("CML"), F("OAT"), L("TAN"), L("SDL")],
  dict(W=2.30, D=0.92, H=0.82, seat_h=0.44, arm="track", arm_w=0.16, arm_h=0.62, back="tight", back_t=0.17, base="frame", leg="bracket", leg_h=0.12, nailheads=True, seat_n=2, soft=0.03),
  wood=[TEA, WAL], metal=[BRS, SLV], rooms=LM)
S("islamic_modern", "ISM", ARB + MOD, "premium", 8400,
  [V("EMR"), V("NVY"), V("TEA"), V("SAP"), V("IVR"), F("OAT"), F("STN"), F("LIN"), F("GRG"), F("TRQ")],
  dict(W=2.40, D=0.94, H=0.74, seat_h=0.43, arm="block", arm_w=0.20, arm_h=0.58, back="low", back_t=0.18, seat="bench", base="plinth", plinth_h=0.10, plinth_inset=0.06, pillows=4, soft=0.02),
  wood=[WAL, SMK], accent=[V("IVR"), V("EMR"), V("OGD"), V("NVY")], rooms=LM)
S("andalusian", "AND", ARB + BOH, "premium", 9200,
  [TER, F("RST"), F("OCH"), V("EMR"), V("TEA"), F("CBT"), V("SAP"), F("OAT"), F("CML"), F("YEL")],
  dict(W=2.20, D=0.90, H=0.90, seat_h=0.45, arm="roll", arm_w=0.16, arm_h=0.62, back="camel", camel=0.10, back_t=0.16, base="legs", leg="spindle", leg_h=0.14, leg_r=0.026, seat_n=2),
  wood=[WAL, TEA], rooms=LM)

items = make_items(R, {"modern": "MOD", "classic": "CLS", "arabic": "ARB"}, existing_sofa_codes("batch_22_style_sofas.json"))
assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "22-style-sofas", "items": items}, open(os.path.join(HERE, "batch_22_style_sofas.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items)); print(" ".join(i["code"] for i in items))
