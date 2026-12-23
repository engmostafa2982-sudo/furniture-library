import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
def dep(c): return dims(c)[1]
W, D, H = 5.0, 4.4, 2.9
yb, xl, xr = D / 2, -W / 2, W / 2
sw, sd, sh = dims("SOF-QLX-MOD-260")
ys = yb - sd / 2 - 0.08
I = [("SOF-QLX-MOD-260", 0.25, ys, 0, 0),
     ("RUG-MNC-MOD-200", 0.25, 0.30, 0, 90),
     ("CTB-PLN-MOD-130", 0.25, ys - sd / 2 - 0.45 - dep("CTB-PLN-MOD-130") / 2, 0, 0),
     ("ART-MNA-MOD-090", 0.25, yb - dep("ART-MNA-MOD-090") / 2, 1.20, 0),
     ("STB-CON-MOD-040", 0.25 + sw / 2 + 0.28, ys - 0.05, 0, 0),
     ("FLP-CON-MOD-155", 0.25 - sw / 2 - 0.35, yb - 0.40, 0, 160),
     ("ARM-POD-MOD-086", -1.30, -0.35, 0, 65),
     ("CNS-GLS-MOD-140", xr - dep("CNS-GLS-MOD-140") / 2 - 0.01, -0.35, 0, -90),
     ("DEC-DLH-MOD-028", xr - 0.20, -0.85, dims("CNS-GLS-MOD-140")[2], -90),
     ("DEC-MBK-MOD-013", xr - 0.20, 0.10, dims("CNS-GLS-MOD-140")[2], -90),
     ("ART-MNP-MOD-050", xr - dep("ART-MNP-MOD-050") / 2, -0.35, 1.30, -90),
     ("DEC-CFS-MOD-050", 0.40, ys - sd / 2 - 0.45 - dep("CTB-PLN-MOD-130") / 2, dims("CTB-PLN-MOD-130")[2], 0),
     ("PND-RNG-MOD-080", 0.25, ys - sd / 2 - 0.45 - dep("CTB-PLN-MOD-130") / 2, H - dims("PND-RNG-MOD-080")[2], 0)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it, "floor_mat": "MAT-CON-GRY-001",
           "wall_mats": {"back": "MAT-PNT-WHT-001", "right": "MAT-PNT-WHT-001", "left": "MAT-PNT-WHT-001", "front": "MAT-PNT-WHT-001"},
           "camera": {"loc": [-0.55, -2.05, 1.45], "target": [0.75, 0.9, 0.75], "lens": 16}},
          open('reports/batch_19/room_living_modern.json', 'w'), indent=1)
print(len(it))
