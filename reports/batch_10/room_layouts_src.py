import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
W, D, H = 6.0, 5.0, 3.0
yb, xl, xr = D / 2, -W / 2, W / 2
I = [("RUG-WRM-STR-300", 0.0, 0.25, 0, 90),
     ("SOF-CRV-CRV-300", 0.0, 0.95, 0, 0),
     ("CTB-PBL-CRV-120", 0.0, -0.15, 0, 0),
     ("CDL-TRY-STR-040", 0.25, -0.15, 0.34, 8),
     ("ARM-SLG-STR-068", -2.05, 0.15, 0, 95),
     ("ARM-SHL-CRV-092", 1.95, 0.05, 0, -100),
     ("STB-MUS-CRV-045", -1.75, 1.05, 0, 0),
     ("FLP-PPR-CRV-150", -2.45, 1.85, 0, 0),
     ("SBD-SLT-STR-190", 0.0, yb - 0.24, 0, 0),
     ("ART-ARC-STR-090", 0.0, yb - 0.023, 1.15, 0),
     ("TLP-RIB-CRV-058", -0.62, yb - 0.26, 0.76, 0),
     ("VAS-RIB-CRV-042", 0.55, yb - 0.25, 0.76, 0),
     ("BKC-GRD-STR-160", xr - 0.176, 1.35, 0, -90),
     ("SCU-PBL-CRV-040", xr - 0.18, 1.35, 1.111, -90),
     ("CUR-CML-STR-140", xl + 0.12, -1.45, 0, 90),
     ("CUR-CML-STR-140", xl + 0.12, 0.85, 0, 90)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it,
           "camera": {"loc": [0.35, -2.35, 1.45], "target": [0.0, 1.0, 0.75], "lens": 17}},
          open('reports/batch_10/room_living_warm.json', 'w'), indent=1)
print(len(it))
