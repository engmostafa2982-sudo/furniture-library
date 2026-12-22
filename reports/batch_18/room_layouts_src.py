import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
def dep(c): return dims(c)[1]
W, D, H = 4.2, 3.2, 2.9
yb, xl, xr = D / 2, -W / 2, W / 2
WN = dep("WNS-PNL-CLS-120")                   # dado depth on the right wall
vw, vd, vh = dims("VAN-SHK-NVY-150")
xv = -0.50; yv = yb - vd / 2 - 0.003
top = 0.85
tw, td, th = dims("STY-WHT-CLS-120")
xs = xr - tw / 2 - 0.002
bw, bd, bh = dims("TUB-RLT-CLS-170")
xb, yb_ = xl + bd / 2 + 0.12, -0.05
DLT = H - dims("DLT-REC-CLS-009")[2]
xr2 = xr - WN                                  # face of the dado
I = [("VAN-SHK-NVY-150", xv, yv, 0, 0),
     ("MXB-3HL-CLS-020", xv - 0.405, yb - 0.083, top, 0),
     ("MXB-3HL-CLS-020", xv + 0.405, yb - 0.083, top, 0),
     ("MIR-OVL-BRS-060", xv - 0.405, yb - dep("MIR-OVL-BRS-060") / 2, 1.08, 0),
     ("MIR-OVL-BRS-060", xv + 0.405, yb - dep("MIR-OVL-BRS-060") / 2, 1.08, 0),
     ("WSC-BEL-CLS-016", xv - 0.80, yb - dep("WSC-BEL-CLS-016") / 2, 1.45, 0),
     ("WSC-BEL-CLS-016", xv, yb - dep("WSC-BEL-CLS-016") / 2, 1.45, 0),
     ("WSC-BEL-CLS-016", xv + 0.80, yb - dep("WSC-BEL-CLS-016") / 2, 1.45, 0),
     ("ACC-MRB-CLS-030", xv, yb - 0.20, top, 0),
     ("STY-WHT-CLS-120", xs, yb - td / 2 - 0.002, 0, 0),
     ("SHS-GRD-CLS-120", xr - 0.6, yb - 0.45, 0, -90),
     ("SHW-EXP-CLS-300", xr - 0.42, yb - dep("SHW-EXP-CLS-300") / 2, 0.965, 0),
     ("NIC-ARC-MRB-040", xr - 0.95 + 0.25, yb - dep("NIC-ARC-MRB-040") / 2 + 0.07, 1.10, 0),
     ("WNS-PNL-CLS-120", xr - WN / 2, -1.0, 0, -90),
     ("WNS-PNL-CLS-120", xr - WN / 2, 0.2, 0, -90),
     ("WCC-CPL-CLS-065", xr2 - dep("WCC-CPL-CLS-065") / 2, -0.15, 0, -90),
     ("SHL-GLS-CLS-060", xr2 - dep("SHL-GLS-CLS-060") / 2, -0.15, 1.38, -90),
     ("SPR-HND-CLS-030", xr2 - dep("SPR-HND-CLS-030") / 2, -0.55, 0.42, -90),
     ("TRH-CVR-CLS-018", xr2 - dep("TRH-CVR-CLS-018") / 2, 0.28, 0.66, -90),
     ("RAD-COL-CLS-060", xr2 - dep("RAD-COL-CLS-060") / 2 - 0.03, -1.12, 0, -90),
     ("HOK-BRS-CLS-015", xr - dep("HOK-BRS-CLS-015") / 2, 0.62, 1.65, -90),
     ("TUB-RLT-CLS-170", xb, yb_, 0, 90),
     ("MXF-STP-CLS-090", xb + bd / 2 + 0.16, yb_ - 0.15, 0, -90),
     ("TWB-DBL-CLS-060", xl + dep("TWB-DBL-CLS-060") / 2, -1.25, 1.15, 90),
     ("STL-VAN-CLS-046", xl + 1.15, 0.78, 0, 15),
     ("TWL-WAF-CLS-036", xl + 1.15, 0.78, dims("STL-VAN-CLS-046")[2], 25),
     ("BMT-TRY-CLS-080", xv, 0.55, 0, 0),
     ("BMT-TRY-CLS-080", xb + bd / 2 + 0.32, yb_ + 0.35, 0, 90),
     ("CLG-DOM-CLS-030", -0.2, -0.25, H - dims("CLG-DOM-CLS-030")[2], 0),
     ("DLT-REC-CLS-009", xs, 1.10, DLT, 0),
     ("DLT-REC-CLS-009", xb, 0.55, DLT, 0)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it, "floor_mat": "MAT-TIL-CHK-001",
           "wall_mats": {"back": "MAT-STN-WHT-021", "right": "MAT-PNT-WHT-001", "left": "MAT-PLS-LIM-001", "front": "MAT-PLS-LIM-001"}, "no_skirting": True,
           "camera": {"loc": [-0.30, -1.52, 1.55], "target": [0.25, 0.95, 0.95], "lens": 14}},
          open('reports/batch_18/room_bath_classic.json', 'w'), indent=1)
print(len(it))
