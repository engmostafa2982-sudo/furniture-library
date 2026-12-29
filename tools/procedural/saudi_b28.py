"""Batch 28: Saudi and Gulf heritage pieces (Najdi, Asiri, AlUla, Bedouin Sadu, Emirati).
Procedural builders, owned geometry, original designs following generic regional types
(triangle merlons and stacked-triangle piercings, Al-Qatt painted bands, sandstone masses, palm
weaving, wind-tower louvres, the camel-saddle stool). Each returns {slot: [objects]} in metres,
Z up, front -Y; wall pieces have the wall at +Y; pendants have z = 0 at the bottom, ceiling on top."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from arabic_family import _b, _merlons, _ring_pull, _frame_door
from classic_living import _rot, _move
from warm_living import _ext, _soft
from modern_b26 import _cut
from dining_office import _cable, _canopy


def _tri_row(n, w, h, z, gap=0.0):
    """Row of n upward triangles of width w, height h, base at z, centred on x = 0."""
    p = w + gap; x0 = -(n - 1) * p / 2
    return unary_union([Polygon([(x0 + i * p - w / 2, z), (x0 + i * p + w / 2, z), (x0 + i * p, z + h)]) for i in range(n)])


def _cutXZ(target, geom, y_front, depth):
    """Cut an elevation shape into target from its front face (y_front) to depth."""
    c = pc.extrude("cx", geom, depth + 0.002, "XZ", 0.0); _move([c], (0, y_front + depth / 2 - 0.001, 0)); _cut(target, c)


def _woven_dome(name, R, H, segs=96):
    """Thin dome shell (outer and inner wall) for a woven palm shade, open at the bottom."""
    prof = []
    for a in np.linspace(0, math.pi / 2, 20):
        prof.append((R * math.cos(a), H * math.sin(a)))
    prof = [p for p in prof if p[0] > 0.03] + [(0.03, H), (0.026, H)]
    inner = [(r - 0.004, z - 0.003) for r, z in reversed(prof[:-1])]
    return pc.lathe(name, prof + inner + [(R - 0.004, 0.0), (R, 0.0)], segs, smooth_angle=40)


# ================================================================== NAJDI
def coffee_najdi(W=1.20, D=0.70, H=0.38, tt=0.045):
    """Coffee table: walnut top on a lime-plaster box base whose long faces are pierced by a row of
    stacked triangles (Najdi wall vents), recessed plinth."""
    P = {"wood": [], "plaster": []}
    bw, bd = W - 0.16, D - 0.14; bh = H - tt - 0.0005
    base = _b("base", bw, bd, bh - 0.05, 0, 0, 0.05, 0.006)
    tris = _tri_row(5, 0.09, 0.10, 0.12)
    tris = tris.union(_tri_row(5, 0.09, 0.10, 0.12, 0.0).buffer(0))
    _cutXZ(base, tris, -bd / 2, 0.05);
    c = pc.extrude("cb", tris, 0.052, "XZ", 0.0); _move([c], (0, bd / 2 - 0.025, 0)); _cut(base, c)
    P["plaster"].append(base)
    P["plaster"].append(_b("plinth", bw - 0.06, bd - 0.06, 0.0505, 0, 0, 0, 0.002))
    P["wood"].append(_b("top", W, D, tt, 0, 0, H - tt, 0.005))
    return P


def side_najdi(S=0.42, H=0.52):
    """Side table: a lime-plaster cube with a deep niche through the front whose head is a stepped
    pair of triangles; walnut top."""
    P = {"wood": [], "plaster": []}
    tt = 0.03
    body = _b("body", S, S, H - tt - 0.0005, 0, 0, 0, 0.006)
    op = sbox(-0.12, 0.08, 0.12, 0.26).union(Polygon([(-0.12, 0.26), (0.12, 0.26), (0, 0.36)]))
    _cutXZ(body, op, -S / 2, S * 0.72)
    P["plaster"].append(body)
    P["wood"].append(_b("top", S + 0.02, S + 0.02, tt, 0, 0, H - tt, 0.004))
    return P


def sideboard_najdi(W=1.80, D=0.46, H=0.80):
    """Sideboard in walnut: four doors, each carved with a column of three triangles, under a
    plaster band of small triangle merlons along the top front edge, on a recessed plinth."""
    P = {"wood": [], "carve": [], "plaster": []}
    pl = 0.08; tt = 0.03; hc = H - pl - tt
    P["wood"].append(_b("plinth", W - 0.06, D - 0.06, pl, 0, 0.01, 0))
    P["wood"].append(_b("carcass", W, D, hc, 0, 0, pl, 0.003))
    P["wood"].append(_b("top", W + 0.02, D + 0.015, tt, 0, 0.004, pl + hc, 0.004))
    n = 4; dw = (W - 0.02) / n - 0.004; yf = -D / 2 - 0.018
    for i in range(n):
        x = -W / 2 + 0.01 + (i + 0.5) * (dw + 0.004)
        door = _b(f"door{i}", dw, 0.018, hc - 0.02, x, yf + 0.009, pl + 0.01, 0.002)
        tris = unary_union([Polygon([(x - 0.07, z), (x + 0.07, z), (x, z + 0.09)]) for z in (pl + 0.10, pl + 0.25, pl + 0.40)])
        _cutXZ(door, tris, yf, 0.006)
        P["wood"].append(door)
        P["carve"].append(pc.extrude(f"inl{i}", tris.buffer(-0.0015), 0.004, "XZ", 0.0))
        _move([P["carve"][-1]], (0, yf + 0.0035, 0))
    P["plaster"].append(_merlons("merlons", W - 0.02, 0.035, 22, 0.012, yf + 0.006, pl + hc - 0.045))
    return P


def mirror_najdi(W=0.80, H=1.10):
    """Wall mirror: lime-plaster frame with a crest of triangle merlons and a column of small
    pierced triangles down each side (wall at +Y)."""
    P = {"plaster": [], "glass": []}
    f = 0.10; T = 0.04
    g = sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + f, f, W / 2 - f, H - f))
    for s in (-1, 1):
        g = g.difference(unary_union([Polygon([(s * (W / 2 - f / 2) - 0.022, z), (s * (W / 2 - f / 2) + 0.022, z), (s * (W / 2 - f / 2), z + 0.04)])
                                      for z in np.linspace(0.2, H - 0.3, 5)]))
    o = pc.extrude("frame", g, T, "XZ", 0.0, bevel=0.004); _move([o], (0, -T / 2, 0)); P["plaster"].append(o)
    P["plaster"].append(_merlons("crest", W, 0.12, 6, 0.03, -T / 2 + 0.002, H - 0.001))
    P["glass"].append(_b("glass", W - 2 * f + 0.02, 0.005, H - 2 * f + 0.02, 0, -0.003, f - 0.01, 0.0))
    return P


def tv_najdi(W=2.20, D=0.45, H=0.50):
    """Low TV unit: lime-plaster built-look body with an open centre bay, two walnut side doors
    each pierced by a triangle vent, and triangle merlons along the back upstand."""
    P = {"plaster": [], "wood": []}
    body = _b("body", W, D, H, 0, 0, 0, 0.006)
    bay = 0.90
    _cut(body, _b("bay", bay, D, H - 0.12, 0, -0.04, 0.06, 0.0))
    dw = (W - bay) / 2 - 0.06
    for s in (-1, 1):
        x = s * (bay / 2 + 0.03 + dw / 2)
        _cut(body, _b(f"rec{s}", dw, 0.04, H - 0.12, x, -D / 2 - 0.01, 0.06, 0.0))
        d = _b(f"door{s}", dw - 0.006, 0.02, H - 0.126, x, -D / 2 + 0.012, 0.063, 0.002)
        _cutXZ(d, Polygon([(x - 0.06, 0.16), (x + 0.06, 0.16), (x, 0.30)]), -D / 2 + 0.002, 0.024)
        P["wood"].append(d)
    P["plaster"].append(body)
    P["plaster"].append(_merlons("merlons", W, 0.06, 18, 0.03, D / 2 - 0.016, H - 0.001))
    return P


def wall_panel_najdi(W=1.20, H=2.40, T=0.03):
    """Wall panel in lime plaster on board: a plain field with three relief bands of triangles (one
    row point-up over one point-down), a skirting and a crest of merlons (wall at +Y)."""
    P = {"plaster": [], "relief": []}
    P["plaster"].append(_b("board", W, T, H - 0.12, 0, -T / 2, 0, 0.003))
    n = 10; w = W / n * 0.9
    for k, z in enumerate((0.25, 1.05, 1.85)):
        up = _tri_row(n, w, 0.06, z, W / n - w)
        dn = affinity.scale(_tri_row(n, w, 0.06, 0, W / n - w), 1, -1, origin=(0, 0)); dn = affinity.translate(dn, W / (2 * n), z + 0.13)
        g = up.union(dn).intersection(sbox(-W / 2 + 0.01, 0, W / 2 - 0.01, H))
        o = pc.extrude(f"band{k}", g, 0.008, "XZ", 0.0, bevel=0.001); _move([o], (0, -T - 0.0035, 0)); P["relief"].append(o)
    P["plaster"].append(_merlons("crest", W, 0.12, 8, 0.025, -T / 2, H - 0.1205))
    return P


def bookcase_najdi(W=1.00, D=0.36, H=2.00):
    """Bookcase in lime plaster: three columns of niches, each niche head a triangle, walnut shelf
    boards, recessed plinth."""
    P = {"plaster": [], "wood": []}
    body = _b("body", W, D, H - 0.06, 0, 0, 0.06, 0.005)
    cw = (W - 0.08) / 3 - 0.02
    zs = [0.12, 0.62, 1.12]
    for i in range(3):
        x = -W / 2 + 0.04 + (i + 0.5) * (cw + 0.02) + 0.0
        for z in zs:
            op = sbox(x - cw / 2, z, x + cw / 2, z + 0.36).union(Polygon([(x - cw / 2, z + 0.36), (x + cw / 2, z + 0.36), (x, z + 0.46)]))
            _cutXZ(body, op, -D / 2, D - 0.03)
            P["wood"].append(_b(f"sh{i}{z}", cw - 0.002, D - 0.034, 0.02, x, -0.017 + 0.0, z + 0.001, 0.001))
    P["plaster"].append(body)
    P["plaster"].append(_b("plinth", W - 0.06, D - 0.04, 0.0605, 0, 0.0, 0, 0.002))
    P["plaster"].append(_merlons("crest", W, 0.08, 7, 0.03, -D / 2 + 0.02, H - 0.001))
    return P


def lantern_najdi(S=0.20, H=0.46):
    """Table lantern: square lime-plaster body pierced on four faces by stacked triangles, an opal
    glass core inside, stepped cap."""
    P = {"plaster": [], "glass": [], "bulb": []}
    body = _b("body", S, S, H - 0.05, 0, 0, 0, 0.004)
    _cut(body, _b("hollow", S - 0.03, S - 0.03, H - 0.09, 0, 0, 0.02, 0.0))
    tris = unary_union([Polygon([(-0.035, z), (0.035, z), (0, z + 0.06)]) for z in (0.08, 0.17, 0.26)])
    for k in range(4):
        c = pc.extrude("c", tris, 0.03, "XZ", 0.0); _move([c], (0, -S / 2 + 0.005, 0)); _rot([c], "z", 90 * k); _cut(body, c)
    P["plaster"].append(body)
    P["plaster"].append(_b("cap", S + 0.02, S + 0.02, 0.025, 0, 0, H - 0.05, 0.003))
    P["plaster"].append(_b("cap2", S - 0.04, S - 0.04, 0.0255, 0, 0, H - 0.0255, 0.003))
    P["glass"].append(pc.cyl("core", S / 2 - 0.03, H - 0.11, (0, 0, 0.025), 32, 0.003))
    P["bulb"].append(pc.sphere("bulb", 0.025, (0, 0, H * 0.45), 16))
    return P


def bench_najdi(W=1.40, D=0.40, H=0.46):
    """Bench in walnut: thick seat on two plaster-finished end slabs each pierced with three
    stacked triangles, a walnut stretcher between them."""
    P = {"wood": [], "plaster": []}
    st = 0.05
    for s in (-1, 1):
        g = sbox(-D / 2, 0, D / 2, H - st - 0.0005).difference(
            unary_union([Polygon([(-0.05, z), (0.05, z), (0, z + 0.08)]) for z in (0.06, 0.17, 0.28)]))
        P["plaster"].append(pc.extrude(f"end{s}", g, 0.07, "YZ", s * (W / 2 - 0.12), bevel=0.005))
    P["wood"].append(_b("stretch", W - 0.31, 0.05, 0.05, 0, 0, 0.08, 0.003))
    P["wood"].append(_b("seat", W, D, st, 0, 0, H - st, 0.005))
    return P


# ================================================================== ASIRI (Al-Qatt)
def coffee_qatt(Dm=0.90, H=0.40, tt=0.04):
    """Round coffee table: whitewashed plaster drum ringed by a painted Al-Qatt band, timber top."""
    P = {"wood": [], "plaster": [], "panel": []}
    R = Dm / 2
    P["plaster"].append(pc.cyl("drum", R * 0.78, H - tt - 0.0005, (0, 0, 0), 96, 0.004))
    P["panel"].append(pc.lathe("band", [(R * 0.78 + 0.0015, 0.08), (R * 0.78 + 0.0015, 0.26), (R * 0.78 - 0.001, 0.26), (R * 0.78 - 0.001, 0.08)], 96))
    P["wood"].append(pc.cyl("top", R, tt, (0, 0, H - tt), 96, 0.005))
    return P


def side_qatt(S=0.40, H=0.50):
    """Side table: plaster cube, each face carrying a painted Al-Qatt panel inside a white margin;
    timber top."""
    P = {"wood": [], "plaster": [], "panel": []}
    tt = 0.03
    P["plaster"].append(_b("cube", S, S, H - tt - 0.0005, 0, 0, 0, 0.005))
    for k in range(4):
        o = _b(f"pan{k}", S - 0.08, 0.003, H - tt - 0.12, 0, -S / 2 - 0.001, 0.06, 0.0)
        _rot([o], "z", 90 * k); P["panel"].append(o)
    P["wood"].append(_b("top", S + 0.02, S + 0.02, tt, 0, 0, H - tt, 0.004))
    return P


def console_qatt(W=1.30, D=0.38, H=0.80):
    """Console: whitewashed timber frame on square legs, a deep painted Al-Qatt apron along the front
    and sides, timber top with triangle merlons on a low back rail."""
    P = {"wood": [], "panel": [], "plaster": []}
    tt = 0.035; ah = 0.16; zt = H - tt
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["plaster"].append(_b(f"leg{sx}{sy}", 0.05, 0.05, zt - 0.0005, sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), 0, 0.002))
    P["plaster"].append(_b("apron", W - 0.04, D - 0.04, ah, 0, 0, zt - ah - 0.0005, 0.002))
    P["panel"].append(_b("qf", W - 0.14, 0.003, ah - 0.03, 0, -(D - 0.04) / 2 - 0.0015, zt - ah + 0.015, 0.0))
    for s in (-1, 1):
        o = _b(f"qs{s}", D - 0.14, 0.003, ah - 0.03, 0, -0.0015, zt - ah + 0.015, 0.0); _rot([o], "z", 90 * s)
        _move([o], (s * ((W - 0.04) / 2 + 0.0015), 0, 0)); P["panel"].append(o)
    P["wood"].append(_b("top", W, D, tt, 0, 0, zt, 0.004))
    P["plaster"].append(_merlons("crest", W, 0.07, 10, 0.03, D / 2 - 0.02, H - 0.001))
    return P


def mirror_qatt(W=0.70, H=0.95):
    """Wall mirror: wide plaster frame painted all round with Al-Qatt bands, a white inner fillet and
    triangle crest (wall at +Y)."""
    P = {"panel": [], "plaster": [], "glass": []}
    f = 0.12; T = 0.03
    g = sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + f, f, W / 2 - f, H - f))
    o = pc.extrude("frame", g, T, "XZ", 0.0, bevel=0.003); _move([o], (0, -T / 2, 0)); P["panel"].append(o)
    gi = sbox(-W / 2 + f, f, W / 2 - f, H - f).difference(sbox(-W / 2 + f + 0.015, f + 0.015, W / 2 - f - 0.015, H - f - 0.015))
    o = pc.extrude("fillet", gi, T + 0.006, "XZ", 0.0, bevel=0.002); _move([o], (0, -T / 2 - 0.003, 0)); P["plaster"].append(o)
    P["plaster"].append(_merlons("crest", W, 0.08, 7, 0.02, -T / 2, H - 0.001))
    P["glass"].append(_b("glass", W - 2 * f - 0.028, 0.005, H - 2 * f - 0.028, 0, -0.004, f + 0.014, 0.0))
    return P


def headboard_qatt(W=1.90, H=1.30, T=0.05):
    """Wall-mounted headboard: whitewashed plaster panel with a wide painted Al-Qatt band across
    the middle and a triangle-merlon crest; built-in ledge each side (wall at +Y)."""
    P = {"plaster": [], "panel": []}
    P["plaster"].append(_b("board", W, T, H - 0.12, 0, -T / 2, 0, 0.006))
    P["panel"].append(_b("band", W - 0.10, 0.003, 0.30, 0, -T - 0.0015, 0.62, 0.0))
    P["plaster"].append(_merlons("crest", W, 0.12, 11, 0.04, -T / 2, H - 0.1205))
    return P


def nightstand_qatt(W=0.48, D=0.38, H=0.55):
    """Bedside: whitewashed plaster box on a plinth with one drawer whose front is painted with
    Al-Qatt bands, black iron ring pull, open shelf below."""
    P = {"plaster": [], "panel": [], "metal": []}
    pl = 0.06
    body = _b("body", W, D, H - pl, 0, 0, pl, 0.005)
    _cut(body, _b("open", W - 0.05, D, 0.18, 0, -0.025, pl + 0.025, 0.0))
    _cut(body, _b("drw", W - 0.05, 0.03, 0.17, 0, -D / 2 - 0.01, H - 0.025 - 0.17, 0.0))
    P["plaster"].append(body)
    P["plaster"].append(_b("plinth", W - 0.06, D - 0.06, pl + 0.0005, 0, 0, 0, 0.002))
    P["panel"].append(_b("front", W - 0.056, 0.02, 0.164, 0, -D / 2 + 0.012, H - 0.025 - 0.167, 0.002))
    P["metal"] += _ring_pull("pull", 0, -D / 2 + 0.002 - 0.0, H - 0.025 - 0.07, R=0.016)
    return P


def bench_qatt(W=1.60, D=0.45, H=0.45):
    """Built-look bench: plaster plinth whose front carries a painted Al-Qatt band, with a loose
    welted seat cushion."""
    P = {"plaster": [], "panel": [], "cushion": []}
    ph = H - 0.10
    P["plaster"].append(_b("plinth", W, D, ph, 0, 0, 0, 0.006))
    P["panel"].append(_b("band", W - 0.08, 0.003, ph - 0.10, 0, -D / 2 - 0.0015, 0.05, 0.0))
    c, ws = pc.soft_box("seat", (W - 0.02, D - 0.02, 0.10), (0, 0, ph + 0.05 + 0.0005), 0.025, 8, 0.01, 0.004, welts=True, welt_r=0.0035)
    P["cushion"] += [c] + ws
    return P


def vases_qatt():
    """Three earthenware pots, whitewashed, each painted with an Al-Qatt band round the belly."""
    P = {"clay": [], "panel": []}
    for k, (R, Hh, x, y) in enumerate(((0.11, 0.34, -0.14, 0.03), (0.085, 0.24, 0.10, -0.05), (0.07, 0.17, 0.20, 0.10))):
        t = 0.007
        prof = [(0, 0), (R * 0.6, 0), (R, Hh * 0.35), (R * 0.9, Hh * 0.7), (R * 0.5, Hh * 0.9), (R * 0.55, Hh), (R * 0.55 - t, Hh), (R * 0.45 - t, Hh * 0.9), (0, Hh * 0.88)]
        v = pc.lathe(f"pot{k}", prof, 96, smooth_angle=60); _move([v], (x, y, 0)); P["clay"].append(v)
        b = pc.lathe(f"band{k}", [(R * 0.985 + 0.0015, Hh * 0.27), (R + 0.0015, Hh * 0.35), (R * 0.985 + 0.0015, Hh * 0.45),
                                  (R * 0.985 - 0.002, Hh * 0.45), (R - 0.002, Hh * 0.35), (R * 0.985 - 0.002, Hh * 0.27)], 96)
        _move([b], (x, y, 0)); P["panel"].append(b)
    return P


# ================================================================== ALULA
def lamp_palm(H=0.56, shade_d=0.44, shade_h=0.24, base="stone"):
    """Table lamp: a squat stone (or timber) urn base and a wide dome shade of plaited palm leaf."""
    P = {base: [], "fibre": [], "metal": [], "bulb": []}
    P[base].append(pc.lathe("urn", [(0, 0), (0.07, 0), (0.11, 0.08), (0.10, 0.16), (0.05, 0.21), (0.03, 0.22), (0, 0.22)], 96))
    zt = H - shade_h
    P["metal"].append(pc.cyl("rod", 0.007, zt + shade_h * 0.6 - 0.2195, (0, 0, 0.2195), 20, 0.0))
    sh = _woven_dome("shade", shade_d / 2, shade_h); _move([sh], (0, 0, zt)); P["fibre"].append(sh)
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zt + 0.06), 20))
    return P


def pendant_palm(Dm=0.60, H=0.32, drop=0.80):
    """Pendant: wide dome of plaited palm leaf (khoos) with a timber crown ring, on a cord."""
    P = {"fibre": [], "wood": [], "base": [], "bulb": []}
    P["fibre"].append(_woven_dome("dome", Dm / 2, H))
    P["wood"].append(pc.lathe("rim", [(Dm / 2 - 0.006, -0.003), (Dm / 2 + 0.006, -0.003), (Dm / 2 + 0.006, 0.012), (Dm / 2 - 0.006, 0.012)], 96))
    P["wood"].append(pc.cyl("crown", 0.045, 0.025, (0, 0, H - 0.004), 48, 0.003))
    P["bulb"].append(pc.sphere("bulb", 0.04, (0, 0, H - 0.10), 20))
    P["base"].append(_cable("cord", 0, 0, H + 0.021, H + drop - 0.03, 0.003))
    P["base"].append(_canopy("canopy", H + drop, 0.06, 0.03))
    return P


def jar_stand(H=0.78):
    """Water jar (zir type) in unglazed terracotta, standing in a low four-legged timber stand."""
    P = {"clay": [], "wood": []}
    zj = 0.16; Hh = H - zj
    prof = [(0, 0), (0.06, 0), (0.17, Hh * 0.30), (0.19, Hh * 0.55), (0.13, Hh * 0.86), (0.08, Hh * 0.93), (0.09, Hh), (0.075, Hh), (0.065, Hh * 0.93), (0, Hh * 0.9)]
    j = pc.lathe("jar", prof, 96, smooth_angle=60); _move([j], (0, 0, zj)); P["clay"].append(j)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"leg{sx}{sy}", 0.035, 0.035, zj + 0.10, sx * 0.13, sy * 0.13, 0, 0.002))
    for z in (0.05, zj + 0.045):
        P["wood"].append(_b(f"rx{z}", 0.225, 0.025, 0.025, 0, -0.13, z, 0.002)); P["wood"].append(_b(f"rx2{z}", 0.225, 0.025, 0.025, 0, 0.13, z, 0.002))
        P["wood"].append(_b(f"ry{z}", 0.025, 0.225, 0.025, -0.13, 0, z, 0.002)); P["wood"].append(_b(f"ry2{z}", 0.025, 0.225, 0.025, 0.13, 0, z, 0.002))
    return P


def sculpture_rock(H=0.42, seed=4):
    """Table sculpture: three eroded sandstone slabs stacked off-centre, after the region's
    wind-cut rock forms."""
    P = {"stone": []}
    rng = np.random.default_rng(seed); z = 0.0
    for k, (w, d, h) in enumerate(((0.30, 0.20, 0.13), (0.24, 0.17, 0.15), (0.17, 0.13, 0.13))):
        pts = [(w / 2 * math.cos(a) * (1 + rng.uniform(-0.12, 0.12)), d / 2 * math.sin(a) * (1 + rng.uniform(-0.12, 0.12))) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
        g = _soft(Polygon(pts).buffer(0), 0.02)
        g = affinity.translate(g, rng.uniform(-0.03, 0.03), rng.uniform(-0.02, 0.02))
        o = _ext(f"slab{k}", g, z, z + h, bevel=0.012); P["stone"].append(o); z += h + 0.0004
    return P


# ================================================================== BEDOUIN SADU
def floor_chair(W=0.60, D=0.66, H=0.55):
    """Floor chair (jalsa): a low walnut frame holding a thick Sadu-woven seat pad and a padded back
    set at a lounging rake, for majlis floor seating."""
    P = {"wood": [], "fabric": []}
    P["wood"].append(_b("base", W, D, 0.05, 0, 0, 0, 0.004))
    for s in (-1, 1):
        g = Polygon([(-D / 2, 0.05), (D / 2, 0.05), (D / 2, H - 0.02), (D / 2 - 0.08, H - 0.02), (-D / 2 + 0.06, 0.18), (-D / 2, 0.18)])
        P["wood"].append(pc.extrude(f"side{s}", g, 0.03, "YZ", s * (W / 2 - 0.015), bevel=0.004))
    c, ws = pc.soft_box("seat", (W - 0.06, D - 0.10, 0.12), (0, -0.04, 0.05 + 0.06 + 0.0005), 0.03, 8, 0.012, 0.005, welts=True, welt_r=0.0035)
    P["fabric"] += [c] + ws
    bh = H - 0.15
    b, bw = pc.soft_box("back", (W - 0.06, 0.10, bh), (0, 0, 0), 0.03, 8, 0.012, 0.005, welts=True, welt_r=0.0035)
    for o in [b] + bw:
        o.rotation_euler = (math.radians(-28), 0, 0); o.location = (0, D / 2 - 0.13, 0.17 + bh / 2 * 0.88); pc.apply_tf(o)
    P["fabric"] += [b] + bw
    return P


def tabla(Dm=0.70, H=0.30):
    """Low round coffee table (tabla) for floor seating: a turned timber top with a raised rim, on
    a ring of six short turned legs."""
    P = {"wood": [], "metal": []}
    R = Dm / 2; tt = 0.03
    P["wood"].append(pc.lathe("top", [(0, H - tt), (R, H - tt), (R, H + 0.012), (R - 0.018, H + 0.012), (R - 0.022, H), (0, H)], 96))
    P["metal"].append(pc.lathe("rimband", [(R + 0.0015, H - tt + 0.004), (R + 0.0015, H - tt + 0.016), (R - 0.001, H - tt + 0.016), (R - 0.001, H - tt + 0.004)], 96))
    for k in range(6):
        a = math.radians(60 * k)
        leg = pc.lathe(f"leg{k}", [(0, 0), (0.018, 0), (0.024, 0.06), (0.016, 0.14), (0.022, H - tt - 0.0005), (0, H - tt - 0.0005)], 24)
        _move([leg], ((R - 0.07) * math.cos(a), (R - 0.07) * math.sin(a), 0)); P["wood"].append(leg)
    return P


def stool_shdad(W=0.56, D=0.44, H=0.48):
    """Stool after the camel saddle (shdad): two crossed timber pommels front and back rising above
    a slung leather seat, side bars pegged through."""
    P = {"wood": [], "leather": []}
    for sy in (-1, 1):
        y = sy * (D / 2 - 0.03)
        for sx in (-1, 1):
            pts = [(sx * (W / 2 - 0.02), y, 0.0), (sx * 0.06, y, H * 0.62), (-sx * 0.05, y, H + 0.07)]
            P["wood"].append(pc.tube(f"post{sy}{sx}", pts, [0.020, 0.018, 0.015], 16))
        P["wood"].append(pc.sphere(f"knob{sy}", 0.03, (0, y, H + 0.085), 20))
    for sx in (-1, 1):
        P["wood"].append(_b(f"bar{sx}", 0.035, D - 0.02, 0.04, sx * 0.13, 0, H - 0.10, 0.004))
    seat = pc.box("seat", (0.30, D - 0.10, 0.012), (0, 0, H - 0.055), 0.003, 6)
    co = np.array([v.co[:] for v in seat.data.vertices]); co[:, 2] -= 0.03 * (1 - (co[:, 0] / 0.15) ** 2)
    seat.data.vertices.foreach_set("co", co.ravel()); seat.data.update(); P["leather"].append(seat)
    return P


# ================================================================== EMIRATI
def side_barjeel(S=0.38, H=0.55):
    """Side table after the wind tower: a plaster square shaft whose upper part is opened on four
    sides by tall louvred vents of timber slats, under a stepped cap that serves as the top."""
    P = {"plaster": [], "wood": []}
    zc = H - 0.04
    body = _b("shaft", S, S, zc - 0.0005, 0, 0, 0, 0.004)
    _cut(body, _b("hollow", S - 0.05, S - 0.05, zc - 0.20, 0, 0, 0.20, 0.0))
    for k in range(4):
        c = _b("vent", S - 0.12, 0.06, zc - 0.28, 0, -S / 2, 0.22, 0.0); _rot([c], "z", 90 * k); _cut(body, c)
        for i, u in enumerate(np.linspace(-(S - 0.12) / 2 + 0.02, (S - 0.12) / 2 - 0.02, 6)):
            o = _b(f"sl{k}{i}", 0.008, 0.02, zc - 0.28, u, -S / 2 + 0.02, 0.22, 0.001); _rot([o], "z", 90 * k); P["wood"].append(o)
    P["plaster"].append(body)
    P["plaster"].append(_b("cap", S + 0.03, S + 0.03, 0.04, 0, 0, zc, 0.004))
    return P


def mirror_arish(W=0.70, H=1.00):
    """Wall mirror framed in arish: a teak frame filled with close-set palm ribs bound by woven bands,
    the mirror set in the middle (wall at +Y)."""
    P = {"wood": [], "fibre": [], "glass": []}
    f = 0.04; T = 0.03; b = 0.13
    g = sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + f, f, W / 2 - f, H - f))
    gi = sbox(-W / 2 + f + b, f + b, W / 2 - f - b, H - f - b)
    g = g.union(gi.buffer(0.02).difference(gi))
    o = pc.extrude("frame", g, T, "XZ", 0.0, bevel=0.003); _move([o], (0, -T / 2, 0)); P["wood"].append(o)
    n = int((W - 2 * f) / 0.02)
    for i in range(n):
        x = -W / 2 + f + 0.01 + i * 0.02
        if -W / 2 + f + b - 0.02 < x < W / 2 - f - b + 0.02:
            for z0, z1 in ((f, f + b - 0.02), (H - f - b + 0.02, H - f)):
                P["fibre"].append(pc.cyl(f"r{i}{z0:.2f}", 0.008, z1 - z0, (x, -T / 2, z0), 10, 0.0))
        else:
            P["fibre"].append(pc.cyl(f"r{i}", 0.008, H - 2 * f, (x, -T / 2, f), 10, 0.0))
    for z in (f + b / 2, H - f - b / 2):
        P["fibre"].append(_b(f"band{z:.2f}", W - 2 * f, 0.004, 0.03, 0, -T / 2 - 0.0125, z - 0.015, 0.001))
    P["glass"].append(_b("glass", W - 2 * f - 2 * b + 0.01, 0.005, H - 2 * f - 2 * b + 0.01, 0, -T / 2 + 0.002, f + b - 0.005, 0.0))
    return P


def cabinet_barjeel(W=0.90, D=0.42, H=1.80):
    """Tall cabinet: lime-plaster carcass with two teak doors below and, above them, a louvred
    'wind-tower' head of teak slats on three sides behind which sit open shelves."""
    P = {"plaster": [], "wood": []}
    zh = 1.20
    body = _b("carcass", W, D, H - 0.04, 0, 0, 0, 0.004)
    _cut(body, _b("head", W - 0.08, D - 0.04, H - 0.12 - zh, 0, -0.04, zh + 0.04, 0.0))
    P["plaster"].append(body)
    for i, u in enumerate(np.linspace(-(W - 0.08) / 2 + 0.02, (W - 0.08) / 2 - 0.02, 12)):
        P["wood"].append(_b(f"lv{i}", 0.012, 0.02, H - 0.12 - zh, u, -D / 2 + 0.012, zh + 0.04, 0.001))
    P["wood"].append(_b("hshelf", W - 0.082, D - 0.07, 0.02, 0, 0.005, zh + 0.30, 0.001))
    dw = (W - 0.05) / 2
    for s in (-1, 1):
        P["wood"].append(_frame_door(f"door{s}", dw, zh - 0.10, 0.06, 0.022, s * (dw / 2 + 0.004), -D / 2 - 0.011, 0.07))
        P["wood"].append(_b(f"pan{s}", dw - 0.118, 0.012, zh - 0.218, s * (dw / 2 + 0.004), -D / 2 - 0.004, 0.129, 0.001))
    P["plaster"].append(_b("cap", W + 0.03, D + 0.03, 0.04, 0, 0, H - 0.04, 0.004))
    for k in (0, 1, 3):
        m = _merlons(f"par{k}", W if k % 2 == 0 else D, 0.06, 6 if k % 2 == 0 else 3, 0.02, -(D if k % 2 == 0 else W) / 2 - 0.005, H - 0.0005, kind="step")
        _rot([m], "z", 90 * k); P["plaster"].append(m)
    return P


def pendant_barjeel(S=0.26, H=0.44, drop=0.70):
    """Pendant after the wind tower: square timber lantern with louvres on four faces around an opal
    glass core, stepped parapet top."""
    P = {"wood": [], "glass": [], "base": [], "bulb": []}
    P["wood"].append(_b("bottom", S, S, 0.025, 0, 0, 0, 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"post{sx}{sy}", 0.03, 0.03, H - 0.08, sx * (S / 2 - 0.015), sy * (S / 2 - 0.015), 0.0255, 0.002))
    for k in range(4):
        for i, u in enumerate(np.linspace(-S / 2 + 0.045, S / 2 - 0.045, 6)):
            o = _b(f"sl{k}{i}", 0.008, 0.02, H - 0.08, u, -S / 2 + 0.012, 0.0255, 0.001); _rot([o], "z", 90 * k); P["wood"].append(o)
    P["glass"].append(_b("core", S - 0.09, S - 0.09, H - 0.08, 0, 0, 0.0255, 0.003))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, H * 0.45), 16))
    P["wood"].append(_b("top", S + 0.02, S + 0.02, 0.03, 0, 0, H - 0.0545, 0.003))
    P["wood"].append(_b("top2", S - 0.06, S - 0.06, 0.025, 0, 0, H - 0.025, 0.003))
    P["base"].append(_cable("cord", 0, 0, H, H + drop - 0.03, 0.003))
    P["base"].append(_canopy("canopy", H + drop, 0.06, 0.03))
    return P


def coffee_arish(W=1.20, D=0.70, H=0.38):
    """Coffee table: teak frame with a field of close-set palm ribs under a clear glass top, on four
    square legs."""
    P = {"wood": [], "fibre": [], "glass": []}
    gt = 0.01; zf = H - gt - 0.06
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"leg{sx}{sy}", 0.05, 0.05, zf - 0.0005, sx * (W / 2 - 0.025), sy * (D / 2 - 0.025), 0, 0.002))
    g = sbox(-W / 2, -D / 2, W / 2, D / 2).difference(sbox(-W / 2 + 0.06, -D / 2 + 0.06, W / 2 - 0.06, D / 2 - 0.06))
    P["wood"].append(_ext("frame", g, zf, H - gt - 0.0005, bevel=0.003))
    n = int((W - 0.12) / 0.02)
    for i in range(n):
        x = -W / 2 + 0.06 + 0.01 + i * 0.02
        r = pc.cyl(f"rib{i}", 0.008, D - 0.12 - 0.002, (0, 0, 0), 10, 0.0); _rot([r], "x", 90); _move([r], (x, (D - 0.12) / 2 - 0.001, H - gt - 0.03))
        P["fibre"].append(r)
    for y in (-D / 4, D / 4):
        P["fibre"].append(_b(f"band{y:.2f}", W - 0.122, 0.03, 0.004, 0, y, H - gt - 0.039, 0.001))
    P["glass"].append(_b("glass", W, D, gt, 0, 0, H - gt, 0.002))
    return P
