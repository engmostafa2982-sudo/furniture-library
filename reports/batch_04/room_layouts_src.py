import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def out(name, room, I, cam):
    it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
    json.dump({"room": room, "items": it, "camera": cam}, open(f'reports/batch_04/{name}.json', 'w'), indent=1)
    print(name, len(it))
W, D, H = 5.0, 4.6, 2.9
ty = 0.1
out("room_dining_modern", {"w": W, "d": D, "h": H}, [
 ("RUG-HRB-STR-350", 0, ty, 0, 90),
 ("DTB-REC-STR-200", 0, ty, 0.008, 0),
 ("TRN-LIN-STR-180", 0, ty, 0.758, 0),
 ("CDL-GLS-CRV-032", -0.35, ty, 0.762, 0),
 ("BWL-CER-CRV-032", 0.30, ty, 0.762, 0),
 ("DCH-UPH-STR-048", -0.55, ty + 0.72, 0.008, 0),
 ("DCH-UPH-STR-048", 0.0, ty + 0.72, 0.008, 0),
 ("DCH-UPH-STR-048", 0.55, ty + 0.72, 0.008, 0),
 ("BEN-DIN-STR-160", 0, ty - 0.68, 0.008, 0),
 ("DCH-TUB-CRV-058", 1.30, ty, 0.008, -90),
 ("DCH-TUB-CRV-058", -1.30, ty, 0.008, 90),
 ("PND-LIN-STR-150", 0, ty, H - 1.059, 0),
 ("SBD-FLT-CRV-180", 0, D / 2 - 0.25, 0, 0),
 ("DEC-TEA-CRV-092", 0, D / 2 - 0.25, 0.80, 0),
 ("CAB-DSP-STR-100", -W / 2 + 0.23, 1.15, 0, 90),
 ("DEC-CLK-CRV-040", W / 2 - 0.025, 0.4, 1.55, -90),
 ("TRL-SRV-STR-072", W / 2 - 0.30, -1.35, 0, -90),
 ("BWL-BRS-CRV-037", W / 2 - 0.30, -1.30, 0.709, 0),
 ("CUR-CHR-STR-140", -W / 2 + 0.09, -1.10, 0, 90),
], {"loc": [-1.75, -2.05, 1.55], "target": [0.45, 0.75, 0.65], "lens": 20})
W, D, H = 4.2, 3.8, 2.8
out("room_office_modern", {"w": W, "d": D, "h": H}, [
 ("RUG-WOL-STR-240", 0, -0.05, 0, 90),
 ("DSK-EXE-STR-180", 0, 0.30, 0.01, 180),
 ("OCH-EXE-CRV-068", 0.15, 1.05, 0.01, 0),
 ("TLP-ARM-STR-089", 0.62, 0.55, 0.76, 200),
 ("DCH-TUB-CRV-058", -0.45, -0.60, 0.01, 180),
 ("DCH-TUB-CRV-058", 0.45, -0.60, 0.01, 180),
 ("CAB-DRW-STR-114", 1.25, D / 2 - 0.25, 0, 0),
 ("BKC-OPN-STR-090", -1.25, D / 2 - 0.18, 0, 0),
 ("CRD-SLD-STR-160", -W / 2 + 0.24, -0.25, 0, 90),
 ("SCU-HRS-CRV-042", -W / 2 + 0.24, 0.20, 0.65, 90),
 ("DEC-CHS-STR-055", -W / 2 + 0.26, -0.60, 0.65, 0),
 ("CLG-LIN-STR-120", 0, 0.35, H - 0.05, 0),
 ("DEC-CLK-CRV-040", W / 2 - 0.025, 0.40, 1.65, -90),
 ("DEC-PIN-STR-090", W / 2 - 0.015, -0.70, 1.05, -90),
], {"loc": [-1.55, -1.70, 1.55], "target": [0.45, 0.85, 0.75], "lens": 20})
