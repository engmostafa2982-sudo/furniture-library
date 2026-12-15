"""Test design: warm contemporary living room 5.0 x 4.5 x 2.9 m, built only from library items.
Coordinates: room centre (0,0), back wall +Y, window on the left wall (-X, centred y=-0.3).
rot 0 = item front faces -Y; 180 faces +Y; 90 faces +X (back to -X wall); -90 faces -X."""
import json, glob, os, copy
os.chdir('/home/user/asset-library')
OUT = 'designs/living_test_01'
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
W, D, H = 5.0, 4.5, 2.9
R = 0.012                                   # rug thickness: things standing on the rug sit on it
items = [
 ("RUG-WOL-STR-200", 0.3, 0.2, 0, 90),
 ("SOF-3-STR-230", 0.3, -1.27, 0, 180),
 ("CUS-PR2-STR-094", 0.3, -1.42, 0.44, 180),
 ("CTB-REC-STR-120", 0.3, 0.25, R, 0),
 ("BWL-CER-CRV-032", 0.05, 0.25, R + 0.39, 0),
 ("CDL-GLS-CRV-032", 0.62, 0.18, R + 0.39, 0),
 ("ARM-LNG-CRV-101", -1.50, 0.45, 0, 70),
 ("ARM-LNG-CRV-101", 2.00, 0.45, 0, -110),
 ("STB-REC-STR-055", -1.20, -1.30, 0, 0),
 ("TLP-SPH-CRV-038", -1.20, -1.30, 0.55, 0),
 ("FLP-TRP-STR-050", -2.10, 1.10, 0, 0),
 ("TVU-LOW-STR-244", 0.3, D / 2 - 0.27, 0, 0),
 ("VAS-CER-STR-011", -0.55, D / 2 - 0.27, 0.68, 0),
 ("BKS-SET-STR-055", 0.95, D / 2 - 0.25, 0.68, 0),
 ("PLT-TBL-CRV-018", 1.30, D / 2 - 0.27, 0.68, 0),
 ("ART-CNV-STR-087", 0.3, D / 2 - 0.025, 1.10, 0),
 ("PLT-FLR-CRV-063", -2.05, 1.85, 0, 0),
 ("BKC-OPN-STR-090", W / 2 - 0.18, 1.55, 0, -90),
 ("PND-CLU-CRV-055", 0.3, 0.25, H - 1.15, 0),
 ("CUR-WAV-STR-140", -W / 2 + 0.09, -1.55, 0, 90),
 ("CUR-WAV-STR-140", -W / 2 + 0.09, 0.95, 0, 90),
]
it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in items]
base = {"room": {"w": W, "d": D, "h": H}, "items": it}
cams = {"view_a": {"loc": [2.30, -2.10, 1.60], "target": [-0.9, 1.1, 0.80], "lens": 18},
        "view_b": {"loc": [1.95, 2.05, 1.60], "target": [-0.9, -1.0, 0.70], "lens": 18}}
for k, cam in cams.items():
    L = copy.deepcopy(base); L["camera"] = cam
    json.dump(L, open(f'{OUT}/{k}.json', 'w'), indent=1)
print(len(it), 'items')
