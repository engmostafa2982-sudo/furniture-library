import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def out(name, room, I, cam):
    it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
    json.dump({"room": room, "items": it, "camera": cam}, open(f'reports/batch_06/{name}.json', 'w'), indent=1)
    print(name, len(it))
W, D, H = 3.6, 4.2, 3.2
yb = D / 2                              # back wall face
yc = yb - 0.052 - 0.20                  # console centre, in front of the boiserie
out("room_entrance_classic", {"w": W, "d": D, "h": H}, [
 ("WPN-BOI-CLS-120", -1.2, yb - 0.026, 0, 0),
 ("WPN-BOI-CLS-120", 0.0, yb - 0.026, 0, 0),
 ("WPN-BOI-CLS-120", 1.2, yb - 0.026, 0, 0),
 ("CRN-COV-CLS-240", -0.6, yb - 0.06, H - 0.142, 0),
 ("CRN-COV-CLS-240", 0.6, yb - 0.06, H - 0.142, 0),
 ("CNS-FLT-CLS-140", 0.0, yc, 0, 0),
 ("MIR-ARC-CLS-090", 0.0, yb - 0.052 - 0.015, 1.00, 0),
 ("TLP-JAR-CLS-042", -0.48, yc, 0.80, 0),
 ("BWL-BRS-CRV-030", 0.30, yc - 0.02, 0.80, 0),
 ("RUG-RUN-CLS-250", 0.0, -0.25, 0, 0),
 ("PND-CRY-CLS-078", 0.0, -0.10, H - 1.04 - 0.05, 0),
 ("BEN-TUF-CLS-120", -W / 2 + 0.231, -0.30, 0, 90),            # under the window (left wall, sill 0.6 m)
 ("PLN-MRB-CLS-032", -W / 2 + 0.30, 1.30, 0, 0),
 ("VAS-CER-CRV-026", -W / 2 + 0.30, 1.30, 1.00, 0),
 ("CST-TRN-CLS-045", -W / 2 + 0.30, -1.70, 0, 0),
 ("SBD-PNL-CLS-160", W / 2 - 0.21, 0.20, 0, -90),
 ("ART-FRM-CLS-066", W / 2 - 0.045, 0.20, 1.12, -90),
 ("WSC-SHD-CLS-018", W / 2 - 0.164, -0.62, 1.55, -90),
 ("WSC-SHD-CLS-018", W / 2 - 0.164, 1.02, 1.55, -90),
 ("CLK-GRF-CLS-063", W / 2 - 0.25, 1.62, 0, -90),
 ("UMB-BRS-CRV-025", W / 2 - 0.30, -1.80, 0, 0),
], {"loc": [1.05, -1.95, 1.55], "target": [-0.45, 1.3, 1.05], "lens": 18})
