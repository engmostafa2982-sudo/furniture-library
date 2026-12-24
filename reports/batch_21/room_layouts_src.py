import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
def dep(c): return dims(c)[1]
W, D, H = 6.0, 5.0, 3.2
yb, xl, xr = D / 2, -W / 2, W / 2
dw, dd, dh = dims("SOF-DVN-OTM-280")
yd = yb - dd / 2 - 0.05
yc = yd - dd / 2 - 0.55 - dims("CTB-STR-ISL-100")[1] / 2
I = [("SOF-DVN-OTM-280", 0.0, yd, 0, 0),
     ("RUG-PRS-PRS-250", 0.0, 0.30, 0, 90),
     ("CTB-STR-ISL-100", 0.0, yc, 0, 0),
     ("ART-IZN-OTM-110", 0.0, yb - dep("ART-IZN-OTM-110") / 2, 1.10, 0),
     ("STB-KRS-CRN-050", -(dw / 2 + 0.36), yb - 0.36, 0, 0),
     ("DEC-MBK-OMN-016", -(dw / 2 + 0.36), yb - 0.36, dims("STB-KRS-CRN-050")[2], 0),
     ("ARM-MJL-GLF-092", -1.85, yc - 0.05, 0, 90),
     ("ARM-MJL-GLF-092", 1.85, yc - 0.05, 0, -90),
     ("CHT-MND-OMN-090", xl + dep("CHT-MND-OMN-090") / 2 + 0.03, -1.10, 0, 90),
     ("VAS-TRQ-PRS-046", xl + 0.28, -1.10, dims("CHT-MND-OMN-090")[2], 90),
     ("CAB-MSH-CRN-100", xr - dep("CAB-MSH-CRN-100") / 2 - 0.01, 0.10, 0, -90),
     ("MIR-MSC-PRS-064", xr - dep("MIR-MSC-PRS-064") / 2, -1.45, 1.25, -90),
     ("PND-STR-ISL-032", 0.0, yc, H - dims("PND-STR-ISL-032")[2] - 0.35, 0)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it, "floor_mat": "MAT-STN-TRV-009",
           "wall_mats": {"back": "MAT-PLS-LIM-001", "right": "MAT-PLS-LIM-001", "left": "MAT-PLS-LIM-001", "front": "MAT-PLS-LIM-001"},
           "camera": {"loc": [0.6, -2.35, 1.50], "target": [-0.35, 1.0, 0.85], "lens": 16}},
          open('reports/batch_21/room_majlis_arabic.json', 'w'), indent=1)
print(len(it))
