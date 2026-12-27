"""Writes batch_23_style_sofas.json: style sofas 41-80 of 101 (arabic 5, natural 12, country 10,
coastal 10, bold 3). Run: python3 -I catalogue/specs/make_batch_23.py
Original procedural designs (tools/procedural/sofa_kit.sofa), each named after its site style and
offered in at least 10 upholstery colourways. Prices are estimates for the Saudi market.
Floor-seating styles (zen, ryokan) keep a 38-40 cm seat so they stay in the sofa seat range."""
import json, os
from sofa_styles import F, V, L, B, make_items, existing_sofa_codes, HERE

WAL, TEA, OAK, SMK, WOK, MAH, PIN = "MAT-WOD-WAL-066", "MAT-WOD-TEA-068", "MAT-WOD-OAK-068", "MAT-WOD-SMK-068", "MAT-WOD-WOK-068", "MAT-WOD-MAH-066", "MAT-WOD-OAK-049"
BRS, BBZ, CHRM, BLKM, SLV = "MAT-MET-BRS-007", "MAT-MET-BBZ-001", "MAT-MET-CHR-001", "MAT-MET-BLK-046", "MAT-MET-SLV-001"
PWH, PGR, PSG, PNV, PSK, PTE = "MAT-PNT-WHT-001", "MAT-PNT-GRG-001", "MAT-PNT-SGE-001", "MAT-PNT-NVY-001", "MAT-PNT-SKY-001", "MAT-PNT-TEA-001"
TRV, PLS, CANE, RTN, BMB = "MAT-STN-TRV-009", "MAT-PLS-LIM-001", "MAT-CAN-WEB-001", "MAT-RTN-NAT-011", "MAT-BMB-SPL-013"
TER, KLM, MUD, TCK, OTV, BRC, DMS = "MAT-FAB-TER-085", "MAT-TEX-KLM-001", "MAT-FAB-MUD-001", "MAT-FAB-TCK-001", "MAT-FAB-OTV-001", "MAT-FAB-BRC-001", "MAT-FAB-DMS-001"
MOD, WRM, SCN, CLS, ARB, BOH = ["modern"], ["warm_contemporary"], ["scandinavian"], ["modern_classic"], ["modern_arabic"], ["bohemian"]
LV, LM = ["living"], ["living", "majlis"]

R = []
def S(style, abbr, styles, tier, price, colours, kit, rooms=LV, **kw):
    R.append(dict(style=style, abbr=abbr, styles=styles, tier=tier, price=price, colours=colours, kit=kit, rooms=rooms, **kw))

# ============================================================ ARABIC family (remaining 5)
S("moroccan", "MRK", BOH + ARB, "mid", 6900,
  [TER, F("RST"), F("OCH"), F("CRL"), V("TEA"), V("PLM"), F("CBT"), F("MUS"), V("EMR"), F("PNK")],
  dict(W=2.40, D=0.88, H=0.76, seat_h=0.42, arm="none", back="low", back_t=0.18, seat="bench", base="skirt", kick=False, pillows=5, pillow_s=0.42, bolsters=True, tassels=False),
  accent=[KLM, OTV, F("MUS"), V("TEA")], rooms=LM)
S("cairene", "CRN", ARB + CLS, "premium", 11400,
  [V("EMR"), V("BRG"), V("NVY"), V("OGD"), V("CGN"), BRC, V("TAU"), V("CHP"), V("SAP"), V("BTL")],
  dict(W=2.20, D=0.88, H=0.96, seat_h=0.46, arm="wood", arm_w=0.07, arm_h=0.66, back="spindle", base="frame", leg="turned", leg_h=0.14, pillows=2, seat_n=2),
  wood=[WAL, TEA, MAH], accent=[BRC, OTV, V("OGD"), V("EMR")], rooms=LM,
  base_note=("turned spindles in the manner of mashrabiya work", "عواميد مخروطة على طريقة شغل المشربية"))
S("damascene", "DMC", ARB + CLS, "luxury", 15200,
  [BRC, V("BRG"), V("EMR"), V("OGD"), V("NVY"), V("CHP"), V("IVR"), V("PLM"), V("SAP"), V("CGN")],
  dict(W=2.30, D=0.92, H=0.94, seat_h=0.46, arm="scroll", arm_w=0.18, arm_h=0.66, back="camel", camel=0.08, back_t=0.16, base="frame", leg="bracket", leg_h=0.12, nailheads=True, bolsters=True, seat_n=2),
  wood=[WAL, MAH], metal=[BRS, SLV], accent=[BRC, V("OGD"), V("BRG"), V("EMR")], rooms=LM)
S("ottoman", "OTM", ARB + CLS, "premium", 12800,
  [V("BRG"), "MAT-FAB-OTV-002", V("EMR"), V("NVY"), V("OGD"), V("RST"), V("PLM"), V("CGN"), V("SAP"), V("BTL")],
  dict(W=2.60, D=0.94, H=0.74, seat_h=0.42, seat_t=0.16, arm="bolster", arm_w=0.22, arm_h=0.58, back="low", back_t=0.18, seat="bench", base="skirt", fringe=True, tassels=True, tassel_l=0.16, pillows=4, pillow_s=0.44),
  accent=["MAT-FAB-OTV-002", V("OGD"), V("BRG"), V("EMR")], rooms=LM)
S("persian", "PRS", ARB + BOH, "premium", 11800,
  [V("BRG"), V("NVY"), V("TEA"), F("TRQ"), V("SAP"), V("OGD"), V("RST"), V("EMR"), F("RED"), V("CHP")],
  dict(W=2.20, D=0.90, H=0.90, seat_h=0.45, arm="roll", arm_w=0.16, arm_h=0.62, back="buttoned", tuft_n=7, back_t=0.17, base="legs", leg="turned", leg_h=0.14, pillows=3, seat_n=2),
  wood=[WAL, MAH], accent=[KLM, OTV, V("OGD"), F("TRQ")], rooms=LM)

# ============================================================ NATURAL family (12)
S("scandinavian", "SCN", SCN, "mid", 5900,
  [F("FOG"), F("LIN"), F("OAT"), F("STN"), F("SGE"), F("SKY"), F("BLS"), F("CHR"), F("MOS"), F("DNM")],
  dict(W=2.10, D=0.88, H=0.80, seat_h=0.44, arm="track", arm_w=0.12, arm_h=0.60, back="loose", base="legs", leg="taper", leg_h=0.16, leg_r=0.022, soft=0.03, seat_n=2),
  wood=[WOK, OAK, PWH])
S("hygge", "HYG", SCN + WRM, "mid", 7200,
  [B(), B("OAT"), B("TDY"), B("GRY"), F("CML"), F("OAT"), F("FOG"), F("SGE"), F("COC"), F("BLS")],
  dict(W=2.30, D=1.02, H=0.82, seat_h=0.44, seat_t=0.17, arm="round", arm_w=0.24, arm_h=0.62, back="loose", base="legs", leg="bun", leg_h=0.07, pillows=3, soft=0.07, seat_n=2),
  wood=[OAK, WOK], accent=[F("CML"), F("FOG"), B("TDY"), F("RST")])
S("lagom", "LGM", SCN, "mid", 5600,
  [F("SGE"), F("FOG"), F("LIN"), F("GRG"), F("STN"), F("MOS"), F("MNT"), F("DNM"), F("SND"), F("OAT")],
  dict(W=2.00, D=0.86, H=0.78, seat_h=0.44, arm="slope", arm_w=0.10, arm_h=0.58, back="tight", back_t=0.15, base="legs", leg="square", leg_h=0.14, seat_n=2, soft=0.025),
  wood=[WOK, OAK])
S("nordic_cabin", "NCB", SCN + WRM, "mid", 7400,
  [F("CML"), F("RST"), F("MOS"), F("CHR"), F("OCH"), L("TAN"), L("SDL"), F("COC"), F("OLV"), F("RED")],
  dict(W=2.20, D=0.92, H=0.84, seat_h=0.44, arm="wood", arm_w=0.08, arm_h=0.62, back="slat", base="frame", leg="block", leg_h=0.10, pillows=2, seat_n=2),
  wood=[PIN, OAK, SMK], accent=[F("RED"), F("CML"), F("CHR"), KLM])
S("japandi", "JPD", WRM + SCN, "mid", 7900,
  [F("OAT"), F("CHR"), F("STN"), F("SND"), F("GRG"), F("MOS"), F("COC"), F("BLK"), F("SGE"), F("OLV")],
  dict(W=2.20, D=0.90, H=0.72, seat_h=0.40, arm="pad", arm_w=0.06, arm_h=0.52, back="loose", base="frame", leg="block", leg_h=0.08, seat_n=2, soft=0.02),
  wood=[OAK, SMK, WAL])
S("zen", "ZEN", WRM + SCN, "mid", 6200,
  [F("STN"), F("OAT"), F("LIN"), F("SND"), F("GRG"), F("FOG"), F("MOS"), F("CHR"), F("SGE"), F("COC")],
  dict(W=2.20, D=0.94, H=0.64, seat_h=0.38, seat_t=0.15, arm="none", back="low", back_t=0.16, seat="bench", base="plinth", plinth_h=0.10, plinth_inset=0.08, soft=0.025),
  wood=[OAK, WOK], base_note=("a pale-oak platform set back from the edge", "منصة بلوط فاتح داخلة عن الحرف"))
S("wabi_sabi", "WBS", WRM, "mid", 7600,
  [F("LIN"), F("OAT"), F("SND"), F("CML"), F("COC"), F("GRG"), F("MOS"), F("OLV"), F("RST"), F("OCH")],
  dict(W=2.30, D=0.98, H=0.74, seat_h=0.42, seat_t=0.16, arm="round", arm_w=0.18, arm_h=0.56, back="loose", base="plinth", plinth_h=0.08, plinth_inset=0.04, soft=0.08, seat_n=2, seed=11),
  wood=[OAK, SMK, PLS], base_note=("weathered oak", "بلوط بمظهر قديم"))
S("ryokan", "RYK", WRM + SCN, "mid", 6800,
  [F("LIN"), F("OAT"), F("STN"), F("SND"), F("IND"), F("CHR"), F("SGE"), F("MOS"), F("DNM"), F("GRG")],
  dict(W=2.40, D=0.92, H=0.68, seat_h=0.38, seat_t=0.14, arm="wood", arm_w=0.06, arm_h=0.50, back="slat", base="frame", leg="block", leg_h=0.06, seat_n=3),
  wood=[OAK, WOK, SMK])
S("biophilic", "BIO", WRM + BOH, "mid", 7400,
  [F("SGE"), F("MOS"), F("OLV"), V("BTL"), F("MNT"), F("LIN"), F("OAT"), V("OLV"), F("TEA"), F("SND")],
  dict(W=2.30, D=0.94, H=0.80, seat_h=0.44, arm="cane", arm_w=0.08, arm_h=0.62, back="loose", base="frame", leg="taper", leg_h=0.12, pillows=3, seat_n=3),
  wood=[OAK, TEA], cane=[CANE, RTN], accent=[F("MOS"), F("LIN"), F("OCH"), F("SGE")])
S("eco", "ECO", WRM + BOH, "entry", 4400,
  [F("LIN"), F("OAT"), F("SND"), F("GRG"), F("SGE"), F("MOS"), F("CML"), F("OLV"), F("DNM"), F("COC")],
  dict(W=2.00, D=0.88, H=0.80, seat_h=0.44, arm="wood", arm_w=0.07, arm_h=0.60, back="slat", base="frame", leg="square", leg_h=0.12, seat_n=2),
  wood=[PIN, OAK, BMB])
S("desert_modern", "DSM", WRM + ARB, "premium", 9200,
  [F("CML"), F("SND"), TER, F("RST"), F("OCH"), F("COC"), F("OAT"), L("SDL"), L("CAR"), B("TDY")],
  dict(W=2.50, D=0.98, H=0.72, seat_h=0.42, arm="slope", arm_w=0.26, arm_h=0.54, back="tight", back_t=0.22, seat="cushions", base="plinth", plinth_h=0.08, plinth_inset=0.03, soft=0.06, seat_n=2),
  wood=[TRV, OAK, PLS], rooms=LM, base_note=("honed travertine", "ترافرتين مطفي"))
S("boho", "BHO", BOH, "mid", 6600,
  [F("RST"), F("MUS"), F("OCH"), TER, F("OLV"), F("CML"), F("CRL"), V("PLM"), F("TEA"), MUD],
  dict(W=2.20, D=0.94, H=0.78, seat_h=0.43, arm="round", arm_w=0.18, arm_h=0.58, back="loose", base="legs", leg="spindle", leg_h=0.12, pillows=4, pillow_s=0.44, tassels=True, seat_n=2, soft=0.05),
  wood=[TEA, WAL], accent=[KLM, MUD, F("MUS"), F("RST")])

# ============================================================ COUNTRY family (10)
S("modern_farmhouse", "MFH", SCN + WRM, "mid", 6900,
  [F("LIN"), F("OAT"), F("STN"), F("FOG"), F("CHR"), F("DNM"), F("SGE"), TCK, F("GRG"), L("TAN")],
  dict(W=2.30, D=0.96, H=0.86, seat_h=0.45, arm="roll", arm_w=0.18, arm_h=0.64, back="loose", base="skirt", kick=True, pillows=2, seat_n=3),
  accent=[TCK, F("CHR"), F("LIN"), F("DNM")])
S("modern_rustic", "MRS", WRM + SCN, "mid", 7600,
  [L("TAN"), L("SDL"), L("CHC"), L("CAR"), F("CML"), F("CHR"), F("OAT"), F("COC"), F("OLV"), F("RST")],
  dict(W=2.30, D=0.96, H=0.82, seat_h=0.45, arm="track", arm_w=0.20, arm_h=0.62, back="loose", base="frame", leg="block", leg_h=0.12, seat_n=3, soft=0.03),
  wood=[PIN, SMK, OAK])
S("rustic", "RST", WRM + SCN, "mid", 6400,
  [L("SDL"), L("TAN"), L("CHC"), F("CML"), F("RST"), F("OLV"), F("COC"), F("MOS"), F("CHR"), F("OCH")],
  dict(W=2.20, D=0.94, H=0.88, seat_h=0.45, arm="wood", arm_w=0.10, arm_h=0.64, back="slat", base="frame", leg="block", leg_h=0.12, seat_n=2),
  wood=[PIN, SMK])
S("french_country", "FCT", CLS, "premium", 9400,
  [F("LIN"), TCK, F("LAV"), F("SKY"), F("SGE"), F("BLS"), F("OAT"), F("MNT"), F("DNM"), F("YEL")],
  dict(W=2.10, D=0.88, H=0.92, seat_h=0.46, arm="wood", arm_w=0.06, arm_h=0.62, back="camel", camel=0.09, back_t=0.14, base="legs", leg="cabriole", leg_h=0.16, leg_r=0.020, seat_n=2),
  wood=[PGR, PWH, OAK])
S("english_country", "ECT", CLS, "premium", 9800,
  [TCK, F("LIN"), F("SGE"), F("BLS"), F("DNM"), F("ROS"), F("OAT"), F("MOS"), F("YEL"), V("BTL")],
  dict(W=2.30, D=0.98, H=0.90, seat_h=0.46, seat_t=0.16, arm="roll", arm_w=0.20, arm_h=0.66, back="loose", base="legs", leg="turned", leg_h=0.12, pillows=3, seat_n=2, soft=0.05),
  wood=[MAH, WAL, OAK], accent=[TCK, F("ROS"), F("SGE"), F("YEL")])
S("tuscan", "TSC", CLS + BOH, "premium", 9600,
  [TER, F("RST"), F("OCH"), F("OLV"), F("CML"), V("CGN"), V("RST"), F("SND"), L("SDL"), L("CHC")],
  dict(W=2.30, D=0.96, H=0.88, seat_h=0.46, arm="scroll", arm_w=0.20, arm_h=0.64, back="loose", base="legs", leg="bun", leg_h=0.08, nailheads=True, seat_n=3),
  wood=[WAL, SMK], metal=[BLKM, BBZ])
S("alpine_chalet", "ALP", SCN + WRM, "premium", 9200,
  [F("RED"), F("CHR"), F("CML"), F("OAT"), B("TDY"), B("OAT"), L("SDL"), F("MOS"), F("RST"), F("COC")],
  dict(W=2.30, D=1.00, H=0.86, seat_h=0.45, seat_t=0.17, arm="block", arm_w=0.22, arm_h=0.64, back="loose", base="frame", leg="block", leg_h=0.10, pillows=2, seat_n=2, soft=0.05),
  wood=[PIN, SMK], accent=[F("RED"), B("TDY"), F("CHR"), F("CML")])
S("cottage", "CTG", SCN + BOH, "mid", 6600,
  [F("SGE"), F("BLS"), F("LIN"), TCK, F("SKY"), F("MNT"), F("YEL"), F("ROS"), F("LAV"), F("OAT")],
  dict(W=2.00, D=0.90, H=0.88, seat_h=0.45, arm="roll", arm_w=0.16, arm_h=0.62, back="loose", base="skirt", kick=True, seat_n=2, soft=0.04),
  )
S("shabby_chic", "SHB", SCN + BOH, "mid", 7200,
  [F("BLS"), F("LIN"), F("ROS"), F("SKY"), F("MNT"), F("LAV"), F("OAT"), V("BLS"), V("PNK"), F("FOG")],
  dict(W=2.10, D=0.90, H=0.92, seat_h=0.46, arm="scroll", arm_w=0.16, arm_h=0.62, back="camel", camel=0.08, back_t=0.15, base="skirt", kick=False, pillows=3, seat_n=2),
  accent=[F("ROS"), F("LIN"), F("MNT"), TCK])
S("cottagecore", "CCR", BOH + SCN, "mid", 6400,
  [F("SGE"), F("MOS"), F("YEL"), F("ROS"), F("LAV"), F("LIN"), F("OCH"), F("BLS"), TCK, F("MNT")],
  dict(W=1.90, D=0.86, H=0.86, seat_h=0.45, arm="wood", arm_w=0.06, arm_h=0.60, back="spindle", base="frame", leg="spindle", leg_h=0.14, pillows=2, seat_n=2),
  wood=[PSG, PWH, OAK], accent=[TCK, F("ROS"), F("YEL"), F("SGE")])

# ============================================================ COASTAL family (10)
S("coastal", "CST", SCN + BOH, "mid", 6900,
  [F("LIN"), F("SKY"), F("FOG"), F("DNM"), F("SND"), F("TRQ"), F("STN"), F("MNT"), F("OAT"), F("CBT")],
  dict(W=2.30, D=0.98, H=0.80, seat_h=0.44, arm="track", arm_w=0.16, arm_h=0.60, back="loose", base="legs", leg="taper", leg_h=0.10, pillows=3, seat_n=3, soft=0.04),
  wood=[PWH, WOK, OAK], accent=[F("SKY"), F("DNM"), F("SND"), F("TRQ")])
S("coastal_grandmother", "CGM", CLS + SCN, "premium", 8900,
  [F("LIN"), F("OAT"), F("SKY"), F("DNM"), F("FOG"), F("SGE"), F("STN"), F("BLS"), V("PWB"), V("IVR")],
  dict(W=2.30, D=0.98, H=0.88, seat_h=0.45, arm="roll", arm_w=0.18, arm_h=0.64, back="loose", base="skirt", kick=True, pillows=3, seat_n=2, soft=0.04),
  accent=[F("SKY"), F("LIN"), TCK, F("DNM")])
S("nautical", "NAU", SCN + CLS, "mid", 7400,
  [V("NVY"), F("IND"), F("LIN"), F("RED"), F("DNM"), F("FOG"), F("CBT"), F("STN"), L("NVY"), L("WHT")],
  dict(W=2.20, D=0.92, H=0.84, seat_h=0.45, arm="track", arm_w=0.15, arm_h=0.62, back="tight", back_t=0.17, base="legs", leg="turned", leg_h=0.12, pillows=2, welt_accent=True, seat_n=2),
  wood=[PWH, TEA, PNV], accent=[F("RED"), F("LIN"), V("NVY"), F("CBT")])
S("hamptons", "HMP", CLS + SCN, "premium", 10600,
  [F("LIN"), V("NVY"), F("FOG"), F("STN"), F("SKY"), F("DNM"), V("IVR"), F("OAT"), F("IND"), V("SLT")],
  dict(W=2.50, D=1.00, H=0.88, seat_h=0.45, seat_t=0.17, arm="shelter", arm_w=0.18, arm_h=0.80, back="loose", base="legs", leg="square", leg_h=0.10, pillows=4, seat_n=3, soft=0.04),
  wood=[PWH, WAL, PNV], accent=[V("NVY"), F("LIN"), F("SKY"), TCK])
S("mediterranean", "MDT", WRM + BOH, "mid", 7600,
  [F("LIN"), TER, F("OCH"), F("OLV"), F("CBT"), F("SND"), F("RST"), F("TRQ"), F("OAT"), F("CML")],
  dict(W=2.40, D=0.94, H=0.78, seat_h=0.43, arm="round", arm_w=0.22, arm_h=0.58, back="loose", base="plinth", plinth_h=0.12, plinth_inset=0.0, pillows=3, seat_n=3, soft=0.06),
  wood=[PLS, OAK, TRV], accent=[F("CBT"), F("OCH"), TER, F("OLV")], base_note=("lime-plaster base", "قاعدة بياض جيري"))
S("santorini", "STR", BOH + WRM, "mid", 6800,
  [F("LIN"), F("CBT"), F("SKY"), F("IND"), F("FOG"), F("TRQ"), F("DNM"), F("STN"), F("OAT"), F("PTL")],
  dict(W=2.60, D=0.92, H=0.74, seat_h=0.42, arm="block", arm_w=0.20, arm_h=0.52, back="low", back_t=0.20, seat="bench", base="plinth", plinth_h=0.14, plinth_inset=0.0, pillows=4, soft=0.05),
  wood=[PLS, PWH], accent=[F("CBT"), F("SKY"), F("LIN"), F("IND")], base_note=("built-in white plaster bench base", "قاعدة بنش مبنية بياض أبيض"))
S("riviera", "RVR", BOH + CLS, "premium", 8600,
  [F("LIN"), F("SKY"), F("CBT"), F("YEL"), F("DNM"), F("FOG"), F("TRQ"), F("CRL"), F("OAT"), F("STN")],
  dict(W=2.10, D=0.90, H=0.82, seat_h=0.44, arm="cane", arm_w=0.08, arm_h=0.62, back="cane", base="frame", leg="turned", leg_h=0.12, pillows=2, seat_n=2),
  wood=[PWH, OAK, TEA], cane=[RTN, CANE], accent=[F("CBT"), F("YEL"), F("LIN"), F("SKY")])
S("tropical", "TRP", BOH, "mid", 7200,
  [F("SGE"), F("MOS"), F("OLV"), V("BTL"), F("LIN"), F("OAT"), F("TRQ"), F("TEA"), F("YEL"), F("CRL")],
  dict(W=2.20, D=0.94, H=0.80, seat_h=0.43, arm="cane", arm_w=0.09, arm_h=0.60, back="loose", base="frame", leg="block", leg_h=0.10, pillows=3, seat_n=2),
  wood=[TEA, BMB], cane=[RTN, CANE], accent=[V("BTL"), F("YEL"), F("CRL"), F("TRQ")])
S("balinese", "BAL", BOH, "premium", 8800,
  [F("LIN"), F("OAT"), F("SND"), F("CML"), F("OCH"), F("RST"), F("MOS"), F("COC"), F("OLV"), TER],
  dict(W=2.40, D=0.96, H=0.80, seat_h=0.42, arm="wood", arm_w=0.10, arm_h=0.58, back="slat", base="frame", leg="block", leg_h=0.12, pillows=3, seat_n=3),
  wood=[TEA, BMB], accent=[F("OCH"), F("RST"), KLM, F("MOS")])
S("maldivian_resort", "MLD", BOH + WRM, "premium", 9800,
  [F("LIN"), F("OAT"), F("SND"), F("TRQ"), F("SKY"), F("FOG"), F("MNT"), F("STN"), F("PTL"), B()],
  dict(W=2.60, D=1.02, H=0.76, seat_h=0.42, seat_t=0.17, arm="block", arm_w=0.22, arm_h=0.56, back="loose", base="frame", leg="block", leg_h=0.08, pillows=4, seat_n=3, soft=0.06),
  wood=[TEA, OAK], accent=[F("TRQ"), F("SKY"), F("SND"), F("LIN")])

# ============================================================ BOLD family (first 3)
S("glam", "GLM", CLS + MOD, "luxury", 15600,
  [V("CHP"), V("BLS"), V("EMR"), V("SAP"), V("PNK"), V("IVR"), V("GRY"), V("OGD"), V("PLM"), V("BLK")],
  dict(W=2.30, D=0.94, H=0.80, seat_h=0.44, arm="round", arm_w=0.20, arm_h=0.62, back="channel", tuft_n=9, base="legs", leg="metal", leg_h=0.12, pillows=2, seat_n=2, soft=0.04),
  metal=[BRS, CHRM], accent=[V("OGD"), V("IVR"), V("PNK"), V("BLK")])
S("hollywood_regency", "HWR", CLS, "luxury", 16200,
  [V("EMR"), V("BLK"), V("IVR"), V("SAP"), V("PNK"), V("OGD"), V("BTL"), L("WHT"), L("BLK"), V("CHP")],
  dict(W=2.20, D=0.92, H=0.84, seat_h=0.45, arm="scroll", arm_w=0.16, arm_h=0.66, back="tufted", tuft_n=9, base="legs", leg="metal", leg_h=0.14, welt_accent=True, seat="tufted"),
  metal=[BRS, CHRM], accent=[V("BLK"), V("IVR"), V("OGD"), V("EMR")])
S("maximalist", "MAX", CLS + BOH, "premium", 12400,
  [V("EMR"), V("PLM"), V("MUS"), V("SAP"), V("CPR"), V("PNK"), V("TEA"), V("BTL"), V("RST"), DMS],
  dict(W=2.40, D=0.96, H=0.92, seat_h=0.46, arm="scroll", arm_w=0.19, arm_h=0.66, back="camel", camel=0.12, back_t=0.16, base="legs", leg="turned", leg_h=0.13, fringe=True, pillows=5, pillow_s=0.42, bolsters=True, seat_n=3),
  wood=[WAL, MAH, "MAT-MET-GLF-001"], accent=[KLM, DMS, BRC, V("MUS")])

items = make_items(R, {"arabic": "ARB", "natural": "NAT", "country": "CTY", "coastal": "CST", "bold": "BLD"},
                   existing_sofa_codes("batch_23_style_sofas.json"))
assert len(items) == 40, len(items)
assert len({i["code"] for i in items}) == 40
json.dump({"batch": "23-style-sofas", "items": items}, open(os.path.join(HERE, "batch_23_style_sofas.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items)); print(" ".join(i["code"] for i in items))
