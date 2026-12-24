import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
def dep(c): return dims(c)[1]
W, D, H = 5.6, 5.0, 3.2
yb, xl, xr = D / 2, -W / 2, W / 2
sw, sd, sh = dims("SOF-CNP-ROY-210")
ys = yb - sd / 2 - 0.08
yc = ys - sd / 2 - 0.50 - dep("BEN-CAB-ROY-110") / 2
I = [("SOF-CNP-ROY-210", 0.0, ys, 0, 0),
     ("RUG-AUB-ROY-250", 0.0, 0.35, 0, 90),
     ("BEN-CAB-ROY-110", 0.0, yc, 0, 0),
     ("MIR-CRS-ROY-110", 0.0, yb - dep("MIR-CRS-ROY-110") / 2, 1.28, 0),
     ("STB-GRD-ROY-060", -(sw / 2 + 0.40), ys + 0.05, 0, 0),
     ("PED-COL-ROY-110", sw / 2 + 0.45, yb - 0.30, 0, 0),
     ("ARM-FTL-ROY-068", -1.85, yc + 0.15, 0, 100),
     ("ARM-ARC-ROY-068", 1.85, yc + 0.15, 0, -100),
     ("CNS-GLT-ROY-130", xr - dep("CNS-GLT-ROY-130") / 2 - 0.01, -1.15, 0, -90),
     ("CDL-CND-ROY-055", xr - 0.23, -1.15, dims("CNS-GLT-ROY-130")[2], -90),
     ("PND-CHD-ROY-090", 0.0, yc + 0.2, H - dims("PND-CHD-ROY-090")[2], 0)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it, "floor_mat": "MAT-STN-WHT-021",
           "wall_mats": {"back": "MAT-PNT-DEG-001", "right": "MAT-PNT-DEG-001", "left": "MAT-PNT-DEG-001", "front": "MAT-PNT-DEG-001"},
           "camera": {"loc": [-0.7, -2.35, 1.55], "target": [0.55, 1.0, 0.85], "lens": 16}},
          open('reports/batch_20/room_living_royal.json', 'w'), indent=1)
print(len(it))
