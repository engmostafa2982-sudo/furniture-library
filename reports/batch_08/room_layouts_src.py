import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def out(name, room, I, cam):
    it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
    json.dump({"room": room, "items": it, "camera": cam}, open(f'reports/batch_08/{name}.json', 'w'), indent=1)
    print(name, len(it))
W, D, H = 5.4, 4.8, 2.9
yb, xr, xl = D / 2, W / 2, -W / 2
yBed = yb - 0.035 - 2.32 / 2
out("room_bedroom_modern", {"w": W, "d": D, "h": H}, [
 *[("WPN-SLT-STR-060", x, yb - 0.016, 0, 0) for x in (-1.2, -0.6, 0.0, 0.6, 1.2)],
 ("RUG-MOD-STR-340", 0.0, 0.75, 0, 90),
 ("BED-FLT-STR-180", 0.0, yBed, 0, 0),
 ("PND-GLB-CRV-025", -1.22, yb - 0.30, H - 0.90, 0),
 ("PND-GLB-CRV-025", 1.22, yb - 0.30, H - 0.90, 0),
 ("BEN-WLT-STR-140", 0.0, -0.40, 0, 0),
 ("CLG-OPL-CRV-045", 0.0, 0.3, H - 0.155, 0),
 ("WRD-FLT-STR-240", xl + 0.37, -1.05, 0, 90),
 ("MIR-FLR-STR-060", xl + 0.16, 0.75, 0, 90),
 ("DRS-GRV-STR-160", xr - 0.26, -0.95, 0, -90),
 ("ART-TON-STR-060", xr - 0.025, -0.95, 1.15, -90),
 ("TLP-CYL-CRV-016", xr - 0.30, -1.50, 0.80, -90),
 ("VAS-MOD-CRV-055", xr - 0.28, -0.45, 0.80, -90),
 ("CUR-BKO-STR-140", xr - 0.11, 1.45, 0, -90),
 ("ARM-BRL-CRV-088", 1.95, 1.05, 0, -50),
 ("STB-TRV-CRV-040", 2.25, 0.25, 0, 0),
], {"loc": [0.25, -2.25, 1.55], "target": [0.0, 1.3, 0.9], "lens": 16})
