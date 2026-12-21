import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
W, D, H = 4.0, 3.0, 2.9
yb, xl, xr = D / 2, -W / 2, W / 2
vw, vd, vh = dims("VAN-WHG-OAK-140")
top = 0.85                                   # vanity top height
xv = -0.35
mw, md, mh = dims("MIR-LED-RND-070")
tw, td, th = dims("STY-SLT-MOD-120")
xs = xr - tw / 2 - 0.002
I = [("VAN-WHG-OAK-140", xv, yb - vd / 2 - 0.003, top - vh, 0),
     ("BSN-VSL-RND-042", xv - 0.35, yb - vd / 2 - 0.06, top, 0),
     ("BSN-VSL-RND-042", xv + 0.35, yb - vd / 2 - 0.06, top, 0),
     ("MXB-TAL-MOD-030", xv - 0.35, yb - 0.055, top, 0),
     ("MXB-TAL-MOD-030", xv + 0.35, yb - 0.055, top, 0),
     ("ACC-VAN-MOD-026", xv, yb - vd / 2 - 0.02, top, 0),
     ("MIR-LED-RND-070", xv - 0.35, yb - md / 2, 1.22, 0),
     ("MIR-LED-RND-070", xv + 0.35, yb - md / 2, 1.22, 0),
     ("TWR-LAD-MOD-120", -1.55, yb - dims("TWR-LAD-MOD-120")[1] / 2, 0.20, 0),
     ("STY-SLT-MOD-120", xs, yb - td / 2 - 0.002, 0, 0),
     ("SHS-WLK-MOD-120", xr - 0.6, yb - 0.45, 0, -90),
     ("SHW-THM-MOD-300", xs, yb - dims("SHW-THM-MOD-300")[1] / 2, 0.95, 0),
     ("WCW-RML-MOD-054", xr - dims("WCW-RML-MOD-054")[1] / 2, -0.45, 0.05, -90),
     ("FLP-DUL-MOD-025", xr - dims("FLP-DUL-MOD-025")[1] / 2, -0.45, 1.0, -90),
     ("SPR-HND-MOD-030", xr - dims("SPR-HND-MOD-030")[1] / 2, -0.85, 0.40, -90),
     ("TRH-ARM-MOD-016", xr - dims("TRH-ARM-MOD-016")[1] / 2, -0.05, 0.68, -90),
     ("TUB-FST-OVL-170", xl + 0.55, -0.25, 0, 90),
     ("MXF-FST-MOD-090", xl + 1.12, -0.95, 0, -90),
     ("STL-BTH-OAK-045", xl + 0.38, 1.05, 0, 90),
     ("TWL-STK-MOD-036", xl + 0.38, 1.05, dims("STL-BTH-OAK-045")[2], 90),
     ("BMT-TRY-MOD-080", xv, 0.55, 0, 0),
     ("HMP-OAK-MOD-040", xr - 0.28, -1.2, 0, -90),
     ("DLT-REC-MOD-009", xv, 0.6, H - dims("DLT-REC-MOD-009")[2], 0),
     ("DLT-REC-MOD-009", xs, 0.95, H - dims("DLT-REC-MOD-009")[2], 0),
     ("DLT-REC-MOD-009", -1.3, -0.3, H - dims("DLT-REC-MOD-009")[2], 0),
     ("DLT-REC-MOD-009", 1.2, -0.6, H - dims("DLT-REC-MOD-009")[2], 0)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it, "floor_mat": "MAT-TIL-GRY-001",
           "wall_mats": {"back": "MAT-TIL-GRY-001", "right": "MAT-TIL-WHT-001"}, "no_skirting": True,
           "camera": {"loc": [-0.55, -1.42, 1.55], "target": [0.45, 0.9, 0.95], "lens": 15}},
          open('reports/batch_16/room_bath_modern.json', 'w'), indent=1)
print(len(it))
