import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def out(name, room, I, cam):
    it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
    json.dump({"room": room, "items": it, "camera": cam}, open(f'reports/batch_07/{name}.json', 'w'), indent=1)
    print(name, len(it))
W, D, H = 5.0, 4.5, 2.9
yb, xr, xl = D / 2, W / 2, -W / 2
ys = yb - 0.49 - 0.04                       # sofa centre
out("room_living_boho", {"w": W, "d": D, "h": H}, [
 ("RUG-KLM-STR-300", 0.3, 0.55, 0, 90),
 ("SOF-LOW-STR-220", 0.3, ys, 0, 0),
 ("CUS-TSL-STR-048", -0.45, ys + 0.12, 0.40, 0),
 ("ART-BSK-CRV-080", 0.3, yb - 0.026, 1.05, 0),
 ("CTB-PNT-STR-123", 0.3, 0.45, 0, 0),
 ("BWL-MNG-CRV-040", 0.62, 0.40, 0.419, 0),
 ("VAS-TER-CRV-045", -0.02, 0.50, 0.419, 0),
 ("PND-SEA-CRV-070", 0.3, 0.45, H - 0.974, 0),
 ("POF-BRD-CRV-050", 1.15, -0.55, 0, 0),
 ("POF-MUD-STR-045", -0.55, -0.45, 0, 15),
 ("STB-RTN-CRV-042", 1.75, yb - 0.30, 0, 0),
 ("TLP-TER-CRV-040", 1.75, yb - 0.30, 0.496, 0),
 ("RUG-JUT-CRV-120", -1.75, 1.30, 0, 0),
 ("HCH-EGG-CRV-092", -1.75, 1.30, 0.012, 20),
 ("LNT-MRC-CRV-030", -1.05, 1.90, 0, 0),
 ("CUR-LIN-STR-140", xl + 0.12, -1.75, 0, 90),
 ("CUR-LIN-STR-140", xl + 0.12, 1.15 - 0.0, 0, 90),
 ("ARM-CAN-STR-064", xr - 0.50, -0.20, 0, -70),
 ("MIR-SUN-CRV-090", xr - 0.02, -0.25, 1.15, -90),
 ("FLP-TRI-STR-050", xr - 0.35, -1.05, 0, 0),
 ("BKC-LDR-STR-062", xr - 0.21, 1.45, 0, -90),
 ("LNT-WOD-CRV-022", xr - 0.13, 1.45, 0.709, -90),
 ("THR-FRG-STR-050", -0.55, -0.45, 0.42, 15),
 ("DEC-LDR-STR-046", xr - 0.13, 0.55, 0, -90),
], {"loc": [1.6, -2.05, 1.5], "target": [-0.7, 1.4, 0.95], "lens": 18})
