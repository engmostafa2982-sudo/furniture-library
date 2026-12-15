import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
def out(name, room, I, cam):
    it = [{"code": c, "blend": p(c), "x": round(x, 3), "y": round(y, 3), "z": z, "rot": r} for c, x, y, z, r in I]
    json.dump({"room": room, "items": it, "camera": cam}, open(f'reports/batch_05/{name}.json', 'w'), indent=1)
    print(name, len(it))
W, D, H = 4.4, 4.0, 2.8
bx = -W / 2 + 0.64                     # single bed against the back wall, left corner
out("room_children_scandi", {"w": W, "d": D, "h": H}, [
 ("RUG-RBW-STR-200", -0.25, -0.45, 0, 90),
 ("BED-SGL-STR-090", bx, D / 2 - 1.06, 0, 0),
 ("CUS-CLD-CRV-048", bx - 0.12, D / 2 - 0.30, 0.47, 0),
 ("CUS-STR-CRV-044", bx + 0.20, D / 2 - 0.38, 0.47, 8),
 ("CNP-WAL-CRV-150", bx, D / 2 - 0.22, 0, 0),
 ("NST-KID-CRV-040", bx + 0.92, D / 2 - 0.20, 0, 0),
 ("TLP-NGT-CRV-012", bx + 0.92, D / 2 - 0.20, 0.46, 0),
 ("SHF-CLD-CRV-062", bx + 1.45, D / 2 - 0.06, 1.30, 0),
 ("DEC-RNB-CRV-034", bx + 1.45, D / 2 - 0.07, 1.316, 0),
 ("DEC-GRW-STR-150", bx + 1.95, D / 2 - 0.01, 0.30, 0),
 ("WRD-ARC-CRV-100", W / 2 - 0.62, D / 2 - 0.28, 0, 0),
 ("DSK-KID-STR-100", W / 2 - 0.28, 0.25, 0, -90),
 ("KCH-WOD-CRV-036", W / 2 - 0.80, 0.25, 0, 90),
 ("TLP-MSH-CRV-024", W / 2 - 0.20, 0.58, 0.64, 0),
 ("ART-SUN-STR-040", W / 2 - 0.013, -0.25, 1.05, -90),
 ("ART-RBW-STR-040", W / 2 - 0.013, 0.25, 1.05, -90),
 ("ART-MNT-STR-040", W / 2 - 0.013, 0.75, 1.05, -90),
 ("BKC-LDG-STR-080", W / 2 - 0.15, -1.05, 0, -90),
 ("PTB-RND-CRV-060", -0.35, -0.55, 0.012, 0),
 ("DEC-BLK-STR-035", -0.35, -0.55, 0.472, 15),
 ("STL-KID-CRV-028", -0.35, -0.05, 0.012, 0),
 ("STL-KID-CRV-028", 0.12, -0.75, 0.012, 0),
 ("POF-RND-CRV-050", 1.20, -0.35, 0, 0),
 ("DEC-DUK-CRV-030", 0.45, -0.95, 0.012, 215),
 ("PND-LAN-CRV-050", 0.30, 0.55, H - 1.10, 0),
 ("CUR-SGE-STR-140", -W / 2 + 0.09, -0.80, 0, 90),
], {"loc": [-2.0, -1.9, 1.45], "target": [0.45, 0.95, 0.85], "lens": 19})
