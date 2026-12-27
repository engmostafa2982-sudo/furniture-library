"""Writes batch_24_style_sofas.json: style sofas 81-101 of 101 (bold 11, world 10).
Run: python3 -I catalogue/specs/make_batch_24.py
Original procedural designs (tools/procedural/sofa_kit.sofa), each named after its site style and
offered in at least 10 upholstery colourways. Prices are estimates for the Saudi market. Styles the
library does not map to one of its six (retro_50s, memphis, pop_art, chinoiserie, korean_hanok...)
carry the closest library style so the six-style filter still finds them."""
import json, os
from sofa_styles import F, V, L, B, make_items, existing_sofa_codes, HERE

WAL, TEA, OAK, SMK, WOK, MAH, PIN = "MAT-WOD-WAL-066", "MAT-WOD-TEA-068", "MAT-WOD-OAK-068", "MAT-WOD-SMK-068", "MAT-WOD-WOK-068", "MAT-WOD-MAH-066", "MAT-WOD-OAK-049"
BRS, BBZ, CHRM, BLKM = "MAT-MET-BRS-007", "MAT-MET-BBZ-001", "MAT-MET-CHR-001", "MAT-MET-BLK-046"
PWH, PBK, PGB, PBL, PSK, PYE, PRD, PBU, PTE, PNV = ("MAT-PNT-WHT-001", "MAT-PNT-BLK-001", "MAT-PNT-GBK-001", "MAT-PNT-BLS-001", "MAT-PNT-SKY-001",
    "MAT-PNT-YEL-001", "MAT-PNT-RED-001", "MAT-PNT-BLU-001", "MAT-PNT-TEA-001", "MAT-PNT-NVY-001")
PLS, CANE, RTN, BMB, CTR = "MAT-PLS-LIM-001", "MAT-CAN-WEB-001", "MAT-RTN-NAT-011", "MAT-BMB-SPL-013", "MAT-CER-TER-006"
TER, KLM, MUD, TCK, OTV, BRC, DMS, TRT = "MAT-FAB-TER-085", "MAT-TEX-KLM-001", "MAT-FAB-MUD-001", "MAT-FAB-TCK-001", "MAT-FAB-OTV-001", "MAT-FAB-BRC-001", "MAT-FAB-DMS-001", "MAT-FAB-TRT-001"
MOD, WRM, SCN, CLS, ARB, BOH = ["modern"], ["warm_contemporary"], ["scandinavian"], ["modern_classic"], ["modern_arabic"], ["bohemian"]
LV, LM = ["living"], ["living", "majlis"]

R = []
def S(style, abbr, styles, tier, price, colours, kit, rooms=LV, **kw):
    R.append(dict(style=style, abbr=abbr, styles=styles, tier=tier, price=price, colours=colours, kit=kit, rooms=rooms, **kw))

# ============================================================ BOLD family (remaining 11)
S("retro_50s", "R50", MOD + SCN, "mid", 6200,
  [F("MNT"), F("BLS"), F("SKY"), F("YEL"), F("RED"), F("TRQ"), F("CRL"), F("PNK"), L("RED"), L("WHT")],
  dict(W=1.90, D=0.84, H=0.80, seat_h=0.44, arm="round", arm_w=0.14, arm_h=0.58, back="buttoned", tuft_n=6, back_t=0.16, base="legs", leg="hairpin", leg_h=0.16, welt_accent=True, seat="bench", soft=0.04),
  metal=[CHRM, BLKM], accent=[L("WHT"), F("RED"), F("YEL"), F("TRQ")])
S("retro_70s", "R70", BOH + MOD, "mid", 6900,
  [F("MUS"), F("RST"), F("OCH"), F("COC"), F("OLV"), V("CGN"), V("MUS"), V("RST"), V("CPR"), L("CAR")],
  dict(W=2.40, D=1.00, H=0.72, seat_h=0.40, seat_t=0.17, arm="round", arm_w=0.26, arm_h=0.56, back="channel", tuft_n=6, base="floor", soft=0.08, seat_n=3),
  )
S("memphis", "MPH", MOD + BOH, "mid", 7400,
  [F("PNK"), F("YEL"), F("TRQ"), F("CBT"), F("CRL"), F("MNT"), F("LAV"), F("RED"), F("BLK"), F("SKY")],
  dict(W=2.10, D=0.90, H=0.78, seat_h=0.44, arm="block", arm_w=0.24, arm_h=0.66, back="tight", back_t=0.20, seat="bench", base="legs", leg="ball", leg_h=0.12, pillows=2, soft=0.01),
  wood=[PYE, PBU, PRD, PBK], accent=[F("YEL"), F("TRQ"), F("BLK"), F("PNK")])
S("pop_art", "POP", MOD, "mid", 6800,
  [F("RED"), F("YEL"), F("CBT"), F("PNK"), F("BLK"), L("RED"), L("WHT"), F("TRQ"), F("CRL"), L("BLK")],
  dict(W=2.00, D=0.92, H=0.74, seat_h=0.42, arm="round", arm_w=0.30, arm_h=0.60, back="tight", back_t=0.24, seat="bench", base="plinth", plinth_h=0.06, plinth_inset=0.10, soft=0.12),
  wood=[PWH, PBK, PRD])
S("dark_academia", "DKA", CLS + MOD, "premium", 12200,
  [L("CHC"), L("OXB"), L("SDL"), V("BTL"), V("BRG"), V("CGN"), TRT, V("OLV"), L("TAN"), V("NVY")],
  dict(W=2.10, D=0.92, H=0.80, seat_h=0.46, arm="shelter", arm_w=0.16, arm_h=0.80, back="tufted", tuft_n=9, base="legs", leg="bun", leg_h=0.09, nailheads=True, seat_n=2),
  wood=[WAL, MAH], metal=[BRS, BBZ])
S("gothic", "GTH", CLS + MOD, "premium", 13400,
  [V("BRG"), V("PLM"), V("BTL"), V("SAP"), V("BLK"), L("OXB"), L("BLK"), DMS, V("RST"), V("GRY")],
  dict(W=2.20, D=0.92, H=1.06, seat_h=0.46, arm="track", arm_w=0.12, arm_h=0.66, back="arch", arch="pointed", camel=0.27, back_t=0.17, base="legs", leg="turned", leg_h=0.14, nailheads=True, seat_n=2, carve="gothic"),
  wood=["MAT-PNT-GBK-001", SMK, MAH], metal=[BBZ, BLKM])
S("moody_modern", "MDY", MOD, "premium", 9800,
  [F("CHR"), V("TEA"), V("BTL"), V("BLK"), V("SAP"), V("PLM"), F("PTL"), F("BLK"), L("BLK"), L("CHC")],
  dict(W=2.50, D=1.00, H=0.76, seat_h=0.43, arm="track", arm_w=0.22, arm_h=0.58, back="loose", base="legs", leg="metal", leg_h=0.06, seat_n=3, soft=0.03),
  metal=[BLKM, BBZ])
S("industrial", "IND", MOD + BOH, "mid", 7800,
  [L("TAN"), L("CHC"), L("SDL"), L("BLK"), F("CHR"), F("OLV"), F("RST"), F("COC"), F("IND"), F("STN")],
  dict(W=2.20, D=0.92, H=0.80, seat_h=0.45, arm="block", arm_w=0.16, arm_h=0.62, back="tight", back_t=0.17, base="legs", leg="sled", leg_h=0.10, nailheads=True, seat_n=2, soft=0.03),
  metal=[BLKM, BBZ])
S("eclectic", "ECL", BOH + CLS, "mid", 8200,
  [V("MUS"), V("TEA"), V("PLM"), V("EMR"), F("RST"), V("CPR"), V("BLS"), F("OCH"), V("SAP"), MUD],
  dict(W=2.20, D=0.92, H=0.86, seat_h=0.45, arm="flare", arm_w=0.14, arm_h=0.64, back="camel", camel=0.07, back_t=0.16, base="legs", leg="splay", leg_h=0.14, pillows=4, pillow_s=0.42, seat_n=2),
  wood=[WAL, TEA], accent=[KLM, MUD, V("MUS"), BRC])
S("loft", "LFT", MOD + BOH, "premium", 9400,
  [F("CHR"), F("STN"), F("IND"), F("OLV"), F("RST"), L("TAN"), L("CHC"), L("BLK"), F("FOG"), F("COC")],
  dict(W=2.80, D=1.02, H=0.78, seat_h=0.43, arm="track", arm_w=0.18, arm_h=0.60, back="loose", base="legs", leg="hairpin", leg_h=0.14, pillows=3, seat_n=3, soft=0.03),
  metal=[BLKM, BBZ], accent=[F("RST"), L("TAN"), F("OLV"), KLM])
S("urban_modern", "URB", MOD, "mid", 7200,
  [F("STN"), F("CHR"), F("FOG"), F("PTL"), F("IND"), F("OLV"), L("BLK"), L("CHC"), F("BLK"), F("GRG")],
  dict(W=2.30, D=0.94, H=0.76, seat_h=0.44, arm="pad", arm_w=0.09, arm_h=0.58, back="channel", tuft_n=6, base="legs", leg="metal", leg_h=0.14, seat_n=3, soft=0.02),
  metal=[BLKM, CHRM])

# ============================================================ WORLD family (10)
S("chinoiserie", "CHN", CLS + BOH, "premium", 11800,
  [V("SAP"), V("NVY"), V("IVR"), V("EMR"), V("BLS"), V("TEA"), V("OGD"), F("CBT"), V("PWB"), V("BRG")],
  dict(W=2.10, D=0.88, H=0.86, seat_h=0.45, arm="wood", arm_w=0.07, arm_h=0.62, back="slat", base="frame", leg="square", leg_h=0.14, pillows=2, seat_n=2, welt_accent=True),
  wood=[PGB, PRD, WAL], accent=[V("IVR"), V("SAP"), V("OGD"), V("EMR")],
  base_note=("black or red lacquered fretwork frame", "شاسيه لاكيه أسود أو أحمر"))
S("korean_hanok", "HNK", SCN + WRM, "mid", 6600,
  [F("LIN"), F("OAT"), F("STN"), F("SND"), F("SGE"), F("IND"), F("FOG"), F("MOS"), F("BLS"), F("GRG")],
  dict(W=2.20, D=0.90, H=0.66, seat_h=0.38, seat_t=0.14, arm="wood", arm_w=0.06, arm_h=0.48, back="slat", base="frame", leg="block", leg_h=0.06, seat_n=2),
  wood=[OAK, WOK, SMK])
S("thai_contemporary", "THA", BOH + WRM, "premium", 9400,
  [V("OGD"), V("PLM"), V("EMR"), V("SAP"), V("TEA"), V("CPR"), F("OCH"), F("LIN"), V("RST"), V("BTL")],
  dict(W=2.40, D=0.94, H=0.78, seat_h=0.42, arm="wood", arm_w=0.10, arm_h=0.56, back="loose", base="frame", leg="block", leg_h=0.12, pillows=4, bolsters=True, seat_n=3),
  wood=[TEA, WAL], accent=[V("OGD"), V("PLM"), V("EMR"), BRC])
S("indian_mughal", "MGH", BOH + ARB, "premium", 11200,
  [V("EMR"), V("SAP"), V("PLM"), V("OGD"), V("RST"), V("BRG"), V("TEA"), V("PNK"), V("CPR"), BRC],
  dict(W=2.40, D=0.92, H=0.92, seat_h=0.44, arm="track", arm_w=0.14, arm_h=0.62, back="arch", arch="cusped", camel=0.21, back_t=0.16, base="legs", leg="spindle", leg_h=0.13, leg_r=0.026, bolsters=True, pillows=3, seat="bench", carve="mughal"),
  wood=["MAT-MET-GLF-001", WAL, TEA], accent=[BRC, V("OGD"), V("PNK"), V("EMR")], rooms=LM)
S("hacienda", "HCD", BOH + CLS, "premium", 9200,
  [L("SDL"), L("CHC"), L("TAN"), TER, F("RST"), F("OCH"), F("CML"), F("OLV"), F("CBT"), F("RED")],
  dict(W=2.30, D=0.94, H=0.84, seat_h=0.45, arm="wood", arm_w=0.10, arm_h=0.64, back="tight", back_t=0.17, base="frame", leg="block", leg_h=0.12, nailheads=True, pillows=2, seat_n=2),
  wood=[WAL, SMK], metal=[BLKM, BBZ], accent=[KLM, F("RST"), F("CBT"), TER])
S("spanish_revival", "SPR", BOH + CLS, "premium", 9800,
  [V("RST"), V("BRG"), V("OGD"), TER, F("OCH"), V("EMR"), V("NVY"), L("SDL"), L("CHC"), V("CGN")],
  dict(W=2.30, D=0.92, H=0.90, seat_h=0.46, arm="roll", arm_w=0.17, arm_h=0.64, back="camel", camel=0.06, back_t=0.16, base="legs", leg="turned", leg_h=0.12, nailheads=True, seat_n=2),
  wood=[WAL, SMK], metal=[BLKM, BRS])
S("southwestern", "SWS", BOH + WRM, "mid", 7400,
  [TER, F("RST"), F("OCH"), F("CML"), F("TRQ"), F("SND"), F("COC"), L("TAN"), L("SDL"), F("RED")],
  dict(W=2.30, D=0.96, H=0.82, seat_h=0.44, arm="slope", arm_w=0.18, arm_h=0.60, back="loose", base="frame", leg="block", leg_h=0.10, pillows=3, seat_n=3, soft=0.04),
  wood=[PIN, WAL], accent=[KLM, F("TRQ"), TER, F("RST")])
S("african_tribal", "AFT", BOH, "mid", 7600,
  [MUD, F("BLK"), F("OAT"), F("RST"), F("OCH"), F("COC"), F("CML"), L("TAN"), L("CHC"), F("MUS")],
  dict(W=2.20, D=0.92, H=0.78, seat_h=0.43, arm="block", arm_w=0.20, arm_h=0.58, back="loose", base="legs", leg="block", leg_h=0.10, pillows=3, seat_n=2, soft=0.03),
  wood=[SMK, WAL], accent=[MUD, KLM, F("OCH"), F("BLK")])
S("safari", "SAF", BOH + CLS, "premium", 9600,
  [L("TAN"), L("SDL"), L("CHC"), L("CAR"), F("CML"), F("OLV"), F("SND"), F("MOS"), F("OAT"), F("COC")],
  dict(W=2.20, D=0.92, H=0.82, seat_h=0.44, arm="cane", arm_w=0.08, arm_h=0.62, back="loose", base="frame", leg="xframe", leg_h=0.18, pillows=2, seat_n=2),
  wood=[TEA, SMK, MAH], cane=[RTN, CANE], accent=[F("OLV"), F("CML"), MUD, L("TAN")])
S("afro_modern", "AFM", BOH + MOD, "premium", 9200,
  [F("OCH"), F("RST"), F("COC"), F("BLK"), F("OLV"), V("CGN"), V("MUS"), L("CAR"), L("CHC"), MUD],
  dict(W=2.40, D=0.96, H=0.76, seat_h=0.43, arm="slope", arm_w=0.20, arm_h=0.58, back="tight", back_t=0.20, seat="bench", base="plinth", plinth_h=0.10, plinth_inset=0.04, pillows=3, soft=0.03),
  wood=[SMK, WAL], accent=[MUD, KLM, F("OCH"), F("BLK")])

items = make_items(R, {"bold": "BLD", "world": "WLD"}, existing_sofa_codes("batch_24_style_sofas.json"))
assert len(items) == 21, len(items)
assert len({i["code"] for i in items}) == 21
json.dump({"batch": "24-style-sofas", "items": items}, open(os.path.join(HERE, "batch_24_style_sofas.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(items)); print(" ".join(i["code"] for i in items))
