import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
W, D, H = 5.0, 5.0, 3.0
yb, xl, xr = D / 2, -W / 2, W / 2
I = [("RUG-VNT-STR-300", 0.0, 0.55, 0, 90),
     ("BED-RTN-CRV-160", 0.0, yb - 1.1225, 0, 0),
     ("NST-RTN-CRV-045", -1.30, yb - 0.26, 0, 0),
     ("NST-CAN-STR-050", 1.32, yb - 0.22, 0, 0),
     ("TLP-GRD-CRV-038", 1.32, yb - 0.24, 0.583, 0),
     ("CDL-TER-CRV-030", -1.28, yb - 0.28, 0.55, 0),
     ("PND-BSK-CRV-040", -1.30, yb - 0.30, H - 1.313, 0),
     ("ART-FAN-CRV-062", 0.0, yb - 0.016, 1.50, 0),
     ("BEN-RTN-STR-120", 0.0, -0.40, 0, 0),
     ("THR-TER-STR-050", 0.30, -0.40, 0.468, 6),
     ("ARM-FAN-CRV-096", 1.62, -0.15, 0, -110),
     ("POF-LEA-CRV-055", 1.05, -0.95, 0, 0),
     ("ARM-ROC-STR-062", -1.55, -0.45, 0, 115),
     ("BSK-LND-CRV-044", -2.15, 1.95, 0, 0),
     ("MIR-RTN-CRV-070", xr - 0.215, 1.30, 0, -90),
     ("CUR-GAU-STR-140", xl + 0.12, -1.45, 0, 90),
     ("CUR-GAU-STR-140", xl + 0.12, 0.85, 0, 90)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it,
           "camera": {"loc": [0.25, -2.35, 1.50], "target": [0.0, 1.0, 0.78], "lens": 15.5}},
          open('reports/batch_11/room_bedroom_boho.json', 'w'), indent=1)
print(len(it))
