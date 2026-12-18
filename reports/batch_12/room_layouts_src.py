import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
W, D, H = 5.0, 5.0, 3.0
yb, xl, xr = D / 2, -W / 2, W / 2
bw, bl, _ = dims("BED-TUF-CLS-180"); nw, nd, nh = dims("NST-MRB-CLS-055")
yb_bed = yb - bl / 2
xn = bw / 2 + 0.04 + nw / 2
cw, cd, ch = dims("CRN-LED-CLS-240")
I = [("RUG-TRD-STR-340", 0.0, 0.75, 0, 90),
     ("BED-TUF-CLS-180", 0.0, yb_bed, 0, 0),
     ("NST-MRB-CLS-055", -xn, yb - nd / 2 - 0.02, 0, 0),
     ("NST-MRB-CLS-055", xn, yb - nd / 2 - 0.02, 0, 0),
     ("TLP-BAL-CLS-064", -xn, yb - nd / 2 - 0.04, nh, 0),
     ("TLP-BAL-CLS-064", xn, yb - nd / 2 - 0.04, nh, 0),
     ("ART-BOT-CLS-056", -xn, yb - 0.021, 1.32, 0),
     ("ART-BOT-CLS-056", xn, yb - 0.021, 1.32, 0),
     ("PND-ARM-CLS-072", 0.0, 0.35, H - dims("PND-ARM-CLS-072")[2], 0),
     ("CEM-ROS-CRV-060", 0.0, 0.35, H - dims("CEM-ROS-CRV-060")[2], 0),
     ("CRN-LED-CLS-240", -cw / 2, yb - cd / 2, H - ch, 0),
     ("CRN-LED-CLS-240", cw / 2, yb - cd / 2, H - ch, 0),
     ("BEN-TUF-CLS-140", 0.0, yb_bed - bl / 2 - 0.34, 0, 0),
     ("THR-QLT-STR-056", 0.42, yb_bed - bl / 2 - 0.34, dims("BEN-TUF-CLS-140")[2] - 0.004, 8),
     ("CHL-ROL-CLS-170", xr - dims("CHL-ROL-CLS-170")[1] / 2 - 0.06, -0.55, 0, -90),
     ("FLP-SWG-CLS-145", xr - 0.30, 0.62, 0, 90),
     ("ARM-WNG-CLS-080", -1.68, -1.25, 0, 62),
     ("POF-TUF-STR-080", -1.25, -1.95, 0, 10),
     ("CUR-VLV-STR-140", xl + 0.12, -1.55, 0, 90),
     ("CUR-VLV-STR-140", xl + 0.12, 0.95, 0, 90),
     ("CUR-IVS-STR-140", xl + 0.06, -0.62, 0, 90)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it,
           "camera": {"loc": [0.25, -2.35, 1.50], "target": [0.0, 1.0, 0.85], "lens": 15.5}},
          open('reports/batch_12/room_bedroom_classic.json', 'w'), indent=1)
print(len(it))
