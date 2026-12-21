import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
W, D, H = 4.2, 3.2, 2.9
yb, xl, xr = D / 2, -W / 2, W / 2
vw, vd, vh = dims("VAN-FLU-WAL-120")
top = 0.80                                   # vanity top height (vessel rim about 0.94)
xv = -0.40
def dep(c): return dims(c)[1]
tw, td, th = dims("STY-SND-WRM-140")
xs = xr - tw / 2 - 0.002
DLT = H - dims("DLT-REC-WRM-009")[2]
I = [("VAN-FLU-WAL-120", xv, yb - vd / 2 - 0.003, top - vh, 0),
     ("BSN-VSL-OVL-050", xv - 0.30, yb - vd / 2 - 0.035, top, 0),
     ("BSN-VSL-OVL-050", xv + 0.30, yb - vd / 2 - 0.035, top, 0),
     ("MXB-TAL-WRM-028", xv - 0.30, yb - 0.05, top, 0),
     ("MXB-TAL-WRM-028", xv + 0.30, yb - 0.05, top, 0),
     ("MIR-PIL-BBZ-050", xv - 0.30, yb - dep("MIR-PIL-BBZ-050") / 2, 1.14, 0),
     ("MIR-PIL-BBZ-050", xv + 0.30, yb - dep("MIR-PIL-BBZ-050") / 2, 1.14, 0),
     ("WSC-GLB-BBZ-014", xv - 0.72, yb - dep("WSC-GLB-BBZ-014") / 2, 1.50, 0),
     ("WSC-GLB-BBZ-014", xv + 0.72, yb - dep("WSC-GLB-BBZ-014") / 2, 1.50, 0),
     ("LDR-TEA-WRM-170", -1.62, yb - dep("LDR-TEA-WRM-170") / 2, 0, 0),
     ("STY-SND-WRM-140", xs, yb - td / 2 - 0.002, 0, 0),
     ("SHS-FLT-WRM-120", xr - 0.6, yb - 0.45, 0, -90),
     ("SHW-CNC-WRM-300", xr - 0.45, yb - dep("SHW-CNC-WRM-300") / 2, 0.965, 0),
     ("SHW-HND-WRM-016", xr - 1.05, yb - dep("SHW-HND-WRM-016") / 2, 0.80, 0),
     ("WCW-SFT-WRM-052", xr - dep("WCW-SFT-WRM-052") / 2, -0.40, 0.05, -90),
     ("FLP-RND-WRM-022", xr - dep("FLP-RND-WRM-022") / 2, -0.40, 1.0, -90),
     ("SHL-WAL-BBZ-060", xr - dep("SHL-WAL-BBZ-060") / 2, -0.40, 1.32, -90),
     ("SPR-HND-WRM-030", xr - dep("SPR-HND-WRM-030") / 2, -0.80, 0.40, -90),
     ("TRH-ARM-WRM-016", xr - dep("TRH-ARM-WRM-016") / 2, 0.02, 0.68, -90),
     ("HOK-BBZ-WRM-015", xr - dep("HOK-BBZ-WRM-015") / 2, 0.45, 1.65, -90),
     ("BSK-SEA-WRM-040", xr - 0.30, -1.25, 0, 0),
     ("TUB-FST-SFT-165", xl + 0.58, -0.30, 0, 90),
     ("CDY-TEA-WRM-075", xl + 0.58, -0.25, dims("TUB-FST-SFT-165")[2], 90),
     ("MXF-FST-WRM-095", xl + 1.12, -1.02, 0, -90),
     ("STL-DRM-TEA-034", xl + 0.50, 0.85, 0, 0),
     ("TWL-STK-WRM-036", xl + 0.50, 0.85, dims("STL-DRM-TEA-034")[2], 20),
     ("BMT-TRO-WRM-090", xv, 0.45, 0, 0),
     ("BMT-TEA-WRM-080", xs - 0.1, yb - 0.9 - 0.35, 0, 0),
     ("PND-OPL-WRM-020", xl + 1.30, -0.05, H - dims("PND-OPL-WRM-020")[2], 0),
     ("DLT-REC-WRM-009", xv, 0.55, DLT, 0),
     ("DLT-REC-WRM-009", xs, 1.05, DLT, 0),
     ("DLT-REC-WRM-009", 1.25, -0.55, DLT, 0)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it, "floor_mat": "MAT-TIL-TRV-001",
           "wall_mats": {"back": "MAT-TIL-TRV-001", "right": "MAT-TIL-SND-001", "left": "MAT-PLS-LIM-001", "front": "MAT-PLS-LIM-001"}, "no_skirting": True,
           "camera": {"loc": [-0.62, -1.55, 1.55], "target": [0.45, 0.95, 0.95], "lens": 15}},
          open('reports/batch_17/room_bath_warm.json', 'w'), indent=1)
print(len(it))
