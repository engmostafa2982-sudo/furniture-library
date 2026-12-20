import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
W, D, H = 5.4, 5.0, 3.0
yb, xl, xr = D / 2, -W / 2, W / 2
fw, fd, fh = dims("FPL-MRB-CLS-160")
bw, bd, bh = dims("BKC-ARC-CLS-100")
sw, sd, sh = dims("SOF-3-CLS-240")
xs = xr - sd / 2 - 0.06
cx = 0.75
I = [("RUG-GKY-STR-350", 0.45, 0.0, 0, 0),
     ("FPL-MRB-CLS-160", 0.0, yb - fd / 2, 0, 0),
     ("MIR-OVL-CLS-110", 0.0, yb - dims("MIR-OVL-CLS-110")[1] / 2, fh + 0.06, 0),
     ("CDL-HUR-CLS-042", 0.52, yb - 0.16, fh, 0),
     ("SCU-ORB-CRV-020", -0.55, yb - 0.14, fh, 0),
     ("WSC-GLB-CLS-034", -0.72, yb - dims("WSC-GLB-CLS-034")[1] / 2, 1.55, 0),
     ("WSC-GLB-CLS-034", 0.72, yb - dims("WSC-GLB-CLS-034")[1] / 2, 1.55, 0),
     ("PLR-FLT-CLS-280", -1.08, yb - dims("PLR-FLT-CLS-280")[1] / 2, 0, 0),
     ("PLR-FLT-CLS-280", 1.08, yb - dims("PLR-FLT-CLS-280")[1] / 2, 0, 0),
     ("BKC-ARC-CLS-100", -1.85, yb - bd / 2 - 0.005, 0, 0),
     ("BKC-ARC-CLS-100", 1.85, yb - bd / 2 - 0.005, 0, 0),
     ("SOF-3-CLS-240", xs, 0.0, 0, -90),
     ("CUS-FLG-STR-055", xs - 0.12, 0.0, 0.47, -90),
     ("ART-ARK-CLS-070", xr - 0.021, -0.5, 1.30, -90),
     ("ART-ARK-CLS-070", xr - 0.021, 0.5, 1.30, -90),
     ("WSC-PIC-CLS-060", xr - dims("WSC-PIC-CLS-060")[1] / 2, -0.5, 2.36, -90),
     ("WSC-PIC-CLS-060", xr - dims("WSC-PIC-CLS-060")[1] / 2, 0.5, 2.36, -90),
     ("STB-TRP-CRV-050", xs, 1.55, 0, 0),
     ("TLP-URN-CLS-072", xs, 1.55, dims("STB-TRP-CRV-050")[2], 0),
     ("STB-PED-CRV-045", xs, -1.55, 0, 0),
     ("TLP-CDS-CLS-064", xs, -1.55, dims("STB-PED-CRV-045")[2], 0),
     ("CTB-MRB-STR-120", cx, 0.0, 0, 90),
     ("BKS-STK-STR-034", cx + 0.1, -0.25, dims("CTB-MRB-STR-120")[2], 80),
     ("DEC-TRY-STR-050", cx - 0.05, 0.25, dims("CTB-MRB-STR-120")[2], 90),
     ("ARM-ROL-CLS-092", -0.85, 0.85, 0, 105),
     ("ARM-BRL-CRV-076", -0.85, -0.8, 0, 75),
     ("STB-NST-STR-056", -1.25, 0.05, 0, 90),
     ("FLP-TRY-CLS-160", -1.55, 1.45, 0, 0),
     ("PND-RNG-CLS-080", cx - 0.2, 0.0, H - dims("PND-RNG-CLS-080")[2], 0),
     ("CUR-SLT-STR-150", xl + 0.12, -1.55, 0, 90),
     ("CUR-SLT-STR-150", xl + 0.12, 0.95, 0, 90)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it,
           "camera": {"loc": [-2.25, -2.25, 1.5], "target": [0.9, 1.1, 0.85], "lens": 16}},
          open('reports/batch_15/room_living_classic.json', 'w'), indent=1)
print(len(it))
