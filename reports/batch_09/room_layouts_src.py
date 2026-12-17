import json, glob, os
os.chdir('/home/user/asset-library')
def p(c): return glob.glob(f'library/*/*/{c}/{c}.blend')[0]
W, D, H, BT = 7.0, 4.0, 3.0, 0.15
yw = D / 2 + BT / 2                     # door sets sit centred in the back wall
# code, x, leaf W, leaf H, lining t, arched
doors = [("DOR-MSH-CRV-160", -2.45, 1.6, 2.6, 0.03, True),
         ("DOR-2PN-CLS-090", -0.75, 0.9, 2.2, 0.03, False),
         ("DOR-STL-STR-160", 0.80, 1.6, 2.4, 0.04, False),
         ("DOR-FLT-STR-090", 2.55, 0.9, 2.4, 0.03, False)]
cuts = [{"x": x, "w": round(w + 2 * (0.003 + lt), 4), "h": round(h + 0.011 + lt + (0.003 + lt if a else 0), 4), "arch": a}
        for c, x, w, h, lt, a in doors]
items = [{"code": c, "blend": p(c), "x": x, "y": yw, "z": 0, "rot": 0} for c, x, *_ in doors]
json.dump({"room": {"w": W, "d": D, "h": H}, "back_t": BT, "back_cuts": cuts, "items": items,
           "camera": {"loc": [0.0, -1.85, 1.45], "target": [0.0, 2.0, 1.3], "lens": 17}},
          open('reports/batch_09/room_doors.json', 'w'), indent=1)
print(cuts)
