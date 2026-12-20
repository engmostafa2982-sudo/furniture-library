import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def dims(c): return json.load(open(os.path.join(os.path.dirname(p(c)), 'meta.json')))['dims_m']
W, D, H = 4.8, 4.4, 2.9
yb, xl, xr = D / 2, -W / 2, W / 2
tw, td, th = dims("DTB-EXT-STR-180")
ty = 0.2
sw, sd, sh = dims("SBD-OAK-STR-180")
xs, ys = -0.35, yb - sd / 2 - 0.02
vw, vd, vh = dims("CAB-VIT-STR-080")
I = [("RUG-NSR-STR-340", 0.0, ty, 0, 90),
     ("DTB-EXT-STR-180", 0.0, ty, 0, 0),
     ("DCH-CRD-CRV-052", -0.45, ty + td / 2 + 0.13, 0, 0),
     ("DCH-CRD-CRV-052", 0.45, ty + td / 2 + 0.13, 0, 0),
     ("BEN-PLK-STR-160", 0.0, ty - td / 2 - 0.2, 0, 0),
     ("DCH-CAR-CRV-058", -tw / 2 - 0.2, ty, 0, 90),
     ("DCH-LDR-CRV-046", tw / 2 + 0.2, ty, 0, -90),
     ("TRN-TCK-STR-200", 0.0, ty, th, 0),
     ("DEC-TBW-CRV-028", -0.45, ty + 0.28, th, 180),
     ("DEC-TBW-CRV-028", 0.45, ty + 0.28, th, 180),
     ("DEC-TBW-CRV-028", -0.35, ty - 0.28, th, 0),
     ("CDL-OAK-CRV-030", 0.12, ty + 0.02, th + 0.006, 0),
     ("BWL-OAK-CRV-032", -0.3, ty, th + 0.006, 0),
     ("DEC-CRF-CRV-025", 0.5, ty - 0.12, th, 0),
     ("PND-LNR-STR-120", 0.0, ty, H - dims("PND-LNR-STR-120")[2], 0),
     ("SBD-OAK-STR-180", xs, ys, 0, 0),
     ("VAS-BUD-CRV-020", xs - 0.55, ys, sh, 0),
     ("TLP-CDL-CRV-028", xs + 0.62, ys + 0.02, sh, 0),
     ("DEC-BRD-STR-050", xs + 0.1, ys + 0.1, sh, 0),
     ("ART-NRD-STR-050", xs, yb - 0.013, 1.25, 0),
     ("WSC-OPL-CRV-020", xs - 1.15, yb - dims("WSC-OPL-CRV-020")[1] / 2, 1.6, 0),
     ("WNS-BDB-STR-120", xr - 0.023, 1.6, 0, -90),
     ("WNS-BDB-STR-120", xr - 0.023, 0.4, 0, -90),
     ("WNS-BDB-STR-120", xr - 0.023, -0.8, 0, -90),
     ("WNS-BDB-STR-120", xr - 0.025, -1.8, 0, -90),
     ("CAB-VIT-STR-080", xr - vd / 2 - 0.05, 1.45, 0, -90),
     ("SHF-PLR-STR-100", xr - 0.11, 0.1, 1.3, -90),
     ("TRL-SRV-STR-075", xr - 0.35, -1.2, 0, -90),
     ("CUR-NAT-STR-140", xl + 0.12, -1.55, 0, 90),
     ("CUR-NAT-STR-140", xl + 0.12, 0.95, 0, 90)]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": round(z, 4), "rot": r} for c, x, y, z, r in I]
json.dump({"room": {"w": W, "d": D, "h": H}, "items": it,
           "camera": {"loc": [-1.75, -1.95, 1.5], "target": [0.75, 1.05, 0.85], "lens": 16}},
          open('reports/batch_14/room_dining_scandi.json', 'w'), indent=1)
print(len(it))
