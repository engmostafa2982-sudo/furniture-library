import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
W, D, H = 4.6, 4.2, 2.9
yb, xl, xr = D / 2, -W / 2, W / 2
dw, dd, dh = dims("DSK-OAK-STR-140")
xd = 0.05; yd = yb - dd / 2 - 0.05
bw, bd, bh = dims("BKC-SLT-STR-100")
cw, cd, ch = dims("CRD-SLT-STR-160")
pw, pd, ph = dims("SHF-PEG-STR-090")
I = [("RUG-SCN-STR-300", 0.15, 0.35, 0, 90),
     ("DSK-OAK-STR-140", xd, yd, 0, 0),
     ("OCH-OAK-CRV-062", xd + 0.05, yd - 0.62, 0, 165),
     ("PED-MBL-STR-042", xd + dw / 2 - 0.30, yd + 0.04, 0, 0),
     ("PAD-DSK-STR-080", xd + 0.05, yd - 0.08, dh, 0),
     ("TLP-PIV-STR-048", xd - dw / 2 + 0.14, yd + 0.14, dh, 200),
     ("DEC-ORG-STR-030", xd + dw / 2 - 0.30, yd + 0.05, dh, 0),
     ("SHF-PEG-STR-090", xd, yb - pd / 2, 1.12, 0),
     ("BKC-SLT-STR-100", 1.45, yb - bd / 2 - 0.02, 0, 0),
     ("DEC-BKE-STR-042", 1.45, yb - bd / 2 - 0.02, 0.48 + 0.33 + 0.011, 0),
     ("BSK-FEL-STR-032", 0.88, yb - 0.30, 0, 0),
     ("ARM-RDG-STR-074", -1.62, 1.30, 0, 140),
     ("POF-FTS-STR-055", -1.05, 0.62, 0, 140),
     ("FLP-TRP-STR-150", -2.0, 1.85, 0, 0),
     ("STB-TRY-CRV-042", -0.95, 1.72, 0, 0),
     ("TLP-MSH-CRV-032", -0.95, 1.72, 0.5073, 0),
     ("WPN-FEL-STR-060", xr - 0.014, 1.45, 0, -90),
     ("WPN-FEL-STR-060", xr - 0.014, 0.85, 0, -90),
     ("CRD-SLT-STR-160", xr - cd / 2 - 0.02, -0.75, 0, -90),
     ("DEC-MAG-STR-030", xr - cd / 2 - 0.02, -1.25, ch, -90),
     ("ART-CUT-STR-050", xr - 0.013, -0.75, 1.25, -90),
     ("CLK-OAK-CRV-030", xr - 0.02, -0.05, 1.55, -90),
     ("PND-RIB-CRV-040", xd, yd - 0.05, H - dims("PND-RIB-CRV-040")[2], 0),
     ("TRK-SPT-STR-150", 1.2, 0.9, H - dims("TRK-SPT-STR-150")[2], 0),
     ("CUR-FOG-STR-140", xl + 0.12, -1.55, 0, 90),
     ("CUR-FOG-STR-140", xl + 0.12, 0.95, 0, 90)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I if c != "CUS-SCN-STR-050"]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it,
           "camera": {"loc": [0.75, -1.95, 1.45], "target": [-0.35, 1.5, 0.95], "lens": 15.5}},
          open('reports/batch_13/room_office_scandi.json', 'w'), indent=1)
print(len(it))
