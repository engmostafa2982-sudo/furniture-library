"""Batch 35: modern seating, storage, desks, lighting and bathroom accessories. Procedural
builders, owned geometry, original designs. Metres, Z up, front -Y (backs at +Y)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _bar(name, a, b, r):
    return pc.tube(name, [a, b], [r, r], 16)


def _cushion(name, w, d, t, c, r=0.02, welt=True):
    o, ws = pc.soft_box(name, (w, d, t), c, r, 8, 0.008, 0.004 if welt else 0.0, welt, 0.003)
    return [o] + ws


def _sq(name, s, z0, z1, x, y):
    return pc.box(name, (s, s, z1 - z0), (x, y, (z0 + z1) / 2), 0.001)


# ================================================================== DINING / LOUNGE SEATING
def chair_rod_pad(W=0.46, D=0.52, H=0.80, sh=0.46):
    """Dining chair: a bent 12 mm black steel rod frame (front legs, seat rails, back legs rising
    into the back frame) carrying an upholstered seat pad and a separate padded back panel."""
    P = {"metal": [], "fabric": []}
    r = 0.006
    for s in (-1, 1):
        x = s * (W / 2 - 0.02)
        P["metal"].append(pc.tube(f"side{s}", [(x, -D / 2 + 0.02, 0.0), (x, -D / 2 + 0.02, sh - 0.06), (x, D / 2 - 0.05, sh - 0.06), (x, D / 2 - 0.03, 0.0)], [r] * 4, 12))
        P["metal"].append(pc.tube(f"back{s}", [(x, D / 2 - 0.05, sh - 0.06), (x, D / 2 - 0.02, H - 0.02)], [r] * 2, 12))
    for y, z in ((-D / 2 + 0.02, sh - 0.06), (D / 2 - 0.05, sh - 0.06)):
        P["metal"].append(_bar(f"x{y:.2f}", (-W / 2 + 0.02, y, z), (W / 2 - 0.02, y, z), r))
    P["metal"].append(_bar("top", (-W / 2 + 0.02, D / 2 - 0.02, H - 0.02), (W / 2 - 0.02, D / 2 - 0.02, H - 0.02), r))
    P["fabric"] += _cushion("seat", W - 0.02, D - 0.06, 0.06, (0, -0.02, sh - 0.03), 0.02)
    back = _cushion("back", W - 0.06, 0.035, 0.22, (0, D / 2 - 0.035, H - 0.14), 0.012, welt=False)
    _rot(back, "x", -6, about=(0, D / 2 - 0.035, H - 0.14)); P["fabric"] += back
    return P


def chair_upholstered_slim(W=0.48, D=0.56, H=0.86, sh=0.47):
    """Dining chair: fully upholstered seat and straight back with a rounded top, on four slim
    tapered black steel legs."""
    P = {"fabric": [], "metal": []}
    P["fabric"] += _cushion("seat", W, D - 0.04, 0.09, (0, -0.02, sh - 0.045), 0.025)
    back = _ext("back", _soft(sbox(-W / 2, 0, W / 2, H - sh + 0.06), 0.06), 0, 0.05, 0.01)
    _rot([back], "x", 90); _rot([back], "x", -5, about=(0, 0, 0)); _move([back], (0, D / 2 - 0.02, sh - 0.06))
    P["fabric"].append(back)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.tube(f"l{sx}{sy}", [(sx * (W / 2 - 0.04), sy * (D / 2 - 0.06), sh - 0.09), (sx * (W / 2 - 0.03), sy * (D / 2 - 0.04), 0.004)], [0.011, 0.006], 12))
    return P


def chair_board_back(W=0.46, D=0.50, H=0.78, sh=0.45):
    """Dining chair: a solid wood seat and a single curved board back held on a black steel
    four-leg frame with a back post at each side."""
    P = {"wood": [], "metal": []}
    P["wood"].append(_ext("seat", _soft(sbox(-W / 2, -D / 2, W / 2, D / 2 - 0.04), 0.04), sh - 0.025, sh, 0.004))
    arc = Point(0, -0.55).buffer(0.55 + 0.02 + D / 2, quad_segs=48).difference(Point(0, -0.55).buffer(0.55 + D / 2, quad_segs=48)).intersection(sbox(-W / 2 + 0.01, 0, W / 2 - 0.01, 2))
    b = _ext("board", arc, H - 0.16, H, 0.004); _move([b], (0, -0.02, 0)); P["wood"].append(b)
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.03)
        P["metal"].append(_sq(f"fl{sx}", 0.018, 0, sh - 0.025, x, -D / 2 + 0.04))
        P["metal"].append(_sq(f"bl{sx}", 0.018, 0, H - 0.04, x, D / 2 - 0.035))
        P["metal"].append(pc.box(f"sr{sx}", (0.018, D - 0.08, 0.018), (x, 0.0, sh - 0.034), 0.001))
    P["metal"].append(pc.box("fr", (W - 0.06, 0.018, 0.018), (0, -D / 2 + 0.04, sh - 0.034), 0.001))
    return P


def chair_tub_dining(W=0.56, D=0.56, H=0.78, sh=0.47):
    """Dining armchair: a rounded upholstered tub that wraps from the back into low arms, a
    loose seat cushion, on four slim walnut legs."""
    P = {"fabric": [], "wood": []}
    R = W / 2
    ring = Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - 0.07, quad_segs=48)).difference(sbox(-1, -1, 1, -0.06))
    shell = _ext("shell", ring, sh - 0.06, H, 0.004); P["fabric"].append(shell)
    P["fabric"].append(pc.cyl("base", R - 0.002, 0.059, (0, 0, sh - 0.12), 64, 0.015))
    P["fabric"] += _cushion("seat", W - 0.12, D - 0.14, 0.06, (0, -0.02, sh - 0.03), 0.02)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        P["wood"].append(pc.tube(f"l{k}", [((R - 0.08) * math.cos(a), (R - 0.08) * math.sin(a), sh - 0.12), ((R - 0.05) * math.cos(a), (R - 0.05) * math.sin(a), 0.003)], [0.016, 0.01], 12))
    return P


def lounge_cube(W=0.80, D=0.82, H=0.70, sh=0.42):
    """Lounge chair: a crisp upholstered cube with a lower front, back and arms the same height,
    a loose seat cushion, on a recessed black plinth."""
    P = {"fabric": [], "base": []}
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.08, 0.06), (0, 0, 0.03), 0.002))
    P["fabric"] += _cushion("body", W, D, sh - 0.12 - 0.06, (0, 0, 0.06 + (sh - 0.18) / 2), 0.02)
    P["fabric"] += _cushion("back", W, 0.16, H - 0.06, (0, D / 2 - 0.08, 0.06 + (H - 0.06) / 2), 0.02)
    for s in (-1, 1):
        P["fabric"] += _cushion(f"arm{s}", 0.14, D - 0.16, H - 0.06 - 0.06, (s * (W / 2 - 0.07), -0.08, 0.06 + (H - 0.12) / 2), 0.02)
    P["fabric"] += _cushion("seat", W - 0.28, D - 0.18, 0.12, (0, -0.09, sh - 0.06), 0.03)
    return P


def lounge_low_frame(W=0.78, D=0.84, H=0.68, sh=0.38):
    """Low lounge chair: a square-section walnut frame with a reclined back, slung leather strap
    supports, loose seat and back cushions."""
    P = {"wood": [], "fabric": [], "leather": []}
    t = 0.035
    for s in (-1, 1):
        x = s * (W / 2 - t / 2)
        P["wood"].append(_sq(f"fl{s}", t, 0, 0.55, x, -D / 2 + t / 2))
        P["wood"].append(_sq(f"bl{s}", t, 0, 0.30, x, D / 2 - t / 2))
        P["wood"].append(pc.box(f"arm{s}", (t, D, t), (x, 0, 0.55 - t / 2), 0.002))
        P["wood"].append(pc.box(f"rail{s}", (t, D - 2 * t, t), (x, 0, 0.20), 0.002))
        bp = pc.tube(f"bp{s}", [(x, D / 2 - t / 2, 0.28), (x, D / 2 + 0.05, H - 0.01)], [t / 2, t / 2], 4); P["wood"].append(bp)
    for y in (-D / 2 + t / 2, D / 2 - t / 2):
        P["wood"].append(pc.box(f"x{y:.2f}", (W - 2 * t, t, t), (0, y, 0.20), 0.002))
    for k in range(4):
        P["leather"].append(pc.box(f"st{k}", (W - 2 * t, 0.05, 0.004), (0, -D / 2 + 0.14 + k * 0.17, 0.215), 0.001))
    P["fabric"] += _cushion("seat", W - 2 * t - 0.01, D - 0.12, 0.13, (0, -0.04, 0.215 + 0.065), 0.035)
    back = _cushion("back", W - 2 * t - 0.03, 0.12, 0.42, (0, D / 2 - 0.06, sh + 0.20), 0.035)
    _rot(back, "x", -14, about=(0, D / 2 - 0.06, sh)); P["fabric"] += back
    return P


def daybed_steel(W=1.95, D=0.85, H=0.62, sh=0.42):
    """Daybed: a slim black steel frame with a tall back rail, a thick tailored mattress and
    two bolsters."""
    P = {"metal": [], "fabric": [], "accent": []}
    r = 0.012
    z = sh - 0.16
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_sq(f"l{sx}{sy}", 0.025, 0, z, sx * (W / 2 - 0.02), sy * (D / 2 - 0.02)))
    P["metal"].append(pc.box("frame", (W, D, 0.03), (0, 0, z + 0.015), 0.002))
    _cut(P["metal"][-1], pc.box("hole", (W - 0.05, D - 0.05, 0.1), (0, 0, z), 0.0))
    P["metal"].append(pc.box("deck", (W - 0.05, D - 0.05, 0.012), (0, 0, z + 0.006), 0.0))
    for sx in (-1, 0, 1):
        P["metal"].append(_sq(f"bp{sx}", 0.025, z + 0.03, H, sx * (W / 2 - 0.02), D / 2 - 0.02))
    P["metal"].append(pc.box("brail", (W, 0.025, 0.025), (0, D / 2 - 0.02, H - 0.0125), 0.001))
    P["fabric"] += _cushion("mattress", W - 0.06, D - 0.08, 0.16, (0, -0.01, z + 0.03 + 0.08), 0.03)
    for s in (-1, 1):
        b = pc.lathe(f"bol{s}", [(0, -0.30), (0.09, -0.30), (0.10, -0.28), (0.10, 0.28), (0.09, 0.30), (0, 0.30)], 48, smooth_angle=60)
        _move([b], (s * (W / 2 - 0.15), 0.0, z + 0.19 + 0.10)); _rot([b], "z", 0); P["accent"].append(b)
        _rot([b], "x", 90, about=(s * (W / 2 - 0.15), 0.0, z + 0.29))
    return P


# ================================================================== STORAGE / DESKS
def bookcase_cube_grid(W=1.20, D=0.35, H=1.20, n=3, m=3):
    """Bookcase: an open grid of equal square cubbies, some backed with a coloured panel, on a
    shallow recessed plinth."""
    P = {"wood": [], "panel": []}
    t = 0.022
    z0 = 0.05
    P["wood"].append(pc.box("plinth", (W - 0.06, D - 0.04, z0), (0, 0.01, z0 / 2), 0.0))
    b = pc.box("box", (W, D, H - z0), (0, 0, z0 + (H - z0) / 2), 0.002)
    cw = (W - (n + 1) * t) / n; ch = (H - z0 - (m + 1) * t) / m
    for i in range(n):
        for j in range(m):
            x = -W / 2 + t + cw / 2 + i * (cw + t); zz = z0 + t + ch / 2 + j * (ch + t)
            _cut(b, pc.box(f"c{i}{j}", (cw, D, ch), (x, -0.012, zz), 0.0))
            if (i + j) % 3 == 0:
                P["panel"].append(pc.box(f"p{i}{j}", (cw, 0.006, ch), (x, D / 2 - 0.0156, zz), 0.0))
    P["wood"].insert(0, b)
    return P


def sideboard_drawer_grid(W=1.60, D=0.45, H=0.75, n=4, m=3):
    """Sideboard: a full front of equal drawers in a grid with routed finger-pull grooves, on a
    slim black steel frame base."""
    P = {"wood": [], "metal": []}
    lb = 0.15
    b = pc.box("case", (W, D, H - lb), (0, 0, lb + (H - lb) / 2), 0.003); P["wood"].append(b)
    dw = (W - 0.04) / n; dh = (H - lb - 0.04) / m
    for i in range(n):
        for j in range(m):
            x = -W / 2 + 0.02 + dw / 2 + i * dw; z = lb + 0.02 + dh / 2 + j * dh
            _cut(b, pc.box(f"g{i}{j}", (dw - 0.004, 0.006, 0.004), (x, -D / 2, z + dh / 2 - 0.002), 0.0))
    for i in range(n - 1):
        _cut(b, pc.box(f"v{i}", (0.003, 0.006, H - lb - 0.04), (-W / 2 + 0.02 + (i + 1) * dw, -D / 2, lb + (H - lb) / 2), 0.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_sq(f"l{sx}{sy}", 0.02, 0, lb, sx * (W / 2 - 0.06), sy * (D / 2 - 0.05)))
        P["metal"].append(pc.box(f"r{sx}", (0.02, D - 0.09, 0.02), (sx * (W / 2 - 0.06), 0, lb - 0.01), 0.001))
    return P


def tv_unit_drawers_long(W=2.20, D=0.42, H=0.45):
    """Low TV unit: a long box with two drawers, a centre open bay, and a thin contrasting top
    slab overhanging slightly, on a recessed plinth."""
    P = {"wood": [], "top": [], "base": []}
    z0 = 0.06
    P["base"].append(pc.box("plinth", (W - 0.10, D - 0.08, z0), (0, 0.02, z0 / 2), 0.0))
    b = pc.box("case", (W, D, H - z0 - 0.025), (0, 0, z0 + (H - z0 - 0.025) / 2), 0.002); P["wood"].append(b)
    _cut(b, pc.box("bay", (W * 0.30, D, H - z0 - 0.025 - 0.05), (0, -0.02, z0 + (H - z0 - 0.025) / 2), 0.0))
    for s in (-1, 1):
        _cut(b, pc.box(f"g{s}", (0.004, 0.006, H), (s * W * 0.33, -D / 2, z0 + 0.2), 0.0))
        _cut(b, pc.box(f"h{s}", (W * 0.18, 0.006, 0.012), (s * W * 0.25, -D / 2, H - 0.025 - 0.03), 0.0))
    P["top"].append(pc.box("top", (W + 0.02, D + 0.01, 0.025), (0, 0, H - 0.0125), 0.002))
    return P


def console_waterfall(W=1.20, D=0.35, H=0.78, t=0.03):
    """Console: one thick slab folding down at both ends (waterfall), with a lower shelf
    spanning between the ends."""
    P = {"wood": [], "shelf": []}
    sec = LineString([(-W / 2 + t / 2, 0.0), (-W / 2 + t / 2, H - t / 2), (W / 2 - t / 2, H - t / 2), (W / 2 - t / 2, 0.0)]).buffer(t / 2, cap_style=2, join_style=2).intersection(sbox(-W, 0, W, H))
    P["wood"].append(pc.extrude("slab", sec, D, "XZ", 0.0, bevel=0.002))
    P["shelf"].append(pc.box("shelf", (W - 2 * t - 0.001, D - 0.04, 0.02), (0, 0.0, 0.20), 0.002))
    return P


def desk_l_steel(W=1.50, D=1.40, H=0.75, d=0.65):
    """Corner (L-shaped) desk: two thin tops meeting at a right angle on a black steel frame of
    square tube with a cable tray under the long side."""
    P = {"top": [], "metal": []}
    outline = sbox(-W / 2, -D / 2, W / 2, -D / 2 + d).union(sbox(W / 2 - d, -D / 2, W / 2, D / 2))
    P["top"].append(_ext("top", outline, H - 0.025, H, 0.002))
    pts = [(-W / 2 + 0.03, -D / 2 + 0.03), (-W / 2 + 0.03, -D / 2 + d - 0.03), (W / 2 - 0.03, -D / 2 + 0.03), (W / 2 - 0.03, D / 2 - 0.03), (W / 2 - d + 0.03, D / 2 - 0.03), (W / 2 - d + 0.03, -D / 2 + d - 0.03)]
    for k, (x, y) in enumerate(pts):
        P["metal"].append(_sq(f"l{k}", 0.03, 0, H - 0.025, x, y))
    P["metal"].append(pc.box("tray", (W - d - 0.1, 0.12, 0.08), (-d / 2 + 0.0, -D / 2 + d - 0.12, H - 0.11), 0.002))
    return P


def desk_wall_ledge(W=1.00, D=0.42, H=0.76):
    """Ledge desk: a thin top with a shallow hanging drawer and a low back upstand, fixed to the
    wall at the back and carried at the front by two slim black steel legs."""
    P = {"wood": [], "metal": []}
    P["wood"].append(pc.box("ledge", (W, D, 0.03), (0, 0, H - 0.015), 0.002))
    P["wood"].append(pc.box("drawer", (W * 0.5, D - 0.04, 0.08), (0, 0.0, H - 0.031 - 0.04), 0.002))
    P["wood"].append(pc.box("up", (W, 0.018, 0.028), (0, D / 2 - 0.009, H + 0.0145), 0.002))
    P["metal"].append(pc.box("pull", (0.12, 0.012, 0.008), (0, -D / 2 + 0.014, H - 0.07), 0.001))
    for s in (-1, 1):
        P["metal"].append(_sq(f"leg{s}", 0.02, 0, H - 0.0305, s * (W / 2 - 0.03), -D / 2 + 0.03))
    return P


def shoe_bench_slatted(W=1.00, D=0.36, H=0.48):
    """Entrance bench: a slatted wood top over an open shoe shelf, on black steel end frames."""
    P = {"wood": [], "metal": []}
    n = 7; g = 0.008; sw = (D - (n - 1) * g) / n
    for k in range(n):
        P["wood"].append(pc.box(f"s{k}", (W, sw, 0.025), (0, -D / 2 + sw / 2 + k * (sw + g), H - 0.0125), 0.002))
    P["wood"].append(pc.box("shelf", (W - 0.04, D - 0.04, 0.02), (0, 0, 0.14), 0.002))
    for s in (-1, 1):
        x = s * (W / 2 - 0.03)
        frame = sbox(-D / 2 + 0.01, 0, D / 2 - 0.01, H - 0.025).difference(sbox(-D / 2 + 0.03, 0.02, D / 2 - 0.03, H - 0.045))
        P["metal"].append(pc.extrude(f"end{s}", frame, 0.02, "YZ", x))
    return P


def coat_rail_wall(W=0.90, H=1.80):
    """Wall coat rail: a long flat wood board with five round black pegs and a slim shelf on top,
    fixed at H (the shelf top)."""
    P = {"wood": [], "metal": []}
    P["wood"].append(pc.box("board", (W, 0.02, 0.14), (0, 0.0, H - 0.09), 0.002))
    P["wood"].append(pc.box("shelf", (W, 0.20, 0.02), (0, -0.09, H - 0.01), 0.002))
    for k in range(5):
        x = -W / 2 + 0.09 + k * (W - 0.18) / 4
        p = pc.cyl(f"peg{k}", 0.012, 0.07, (0, 0, 0), 24, 0.002); _rot([p], "x", 90); _move([p], (x, -0.01, H - 0.11)); P["metal"].append(p)
    # a wall-fixed piece: thin mounting batten down to the floor-reference so it stands at H
    return P


def room_divider_panels(W=1.50, H=1.80, n=3):
    """Room divider: three hinged panels of black steel frame filled with fluted (reeded) glass,
    standing in a shallow zig-zag."""
    P = {"metal": [], "glass": []}
    pw = W / n
    for k in range(n):
        a = 15 if k % 2 else -15
        x = -W / 2 + pw / 2 + k * pw
        fr = pc.extrude(f"f{k}", sbox(-pw / 2, 0.02, pw / 2, H).difference(sbox(-pw / 2 + 0.025, 0.045, pw / 2 - 0.025, H - 0.025)), 0.025, "XZ", 0.0)
        gl = pc.extrude(f"g{k}", sbox(-pw / 2 + 0.024, 0.044, pw / 2 - 0.024, H - 0.024), 0.006, "XZ", 0.0)
        feet = [pc.box(f"ft{k}{s}", (0.03, 0.20, 0.02), (s * (pw / 2 - 0.03), 0, 0.01), 0.001) for s in (-1, 1)]
        objs = [fr, gl] + feet
        _rot(objs, "z", a); _move(objs, (x, 0, 0))
        P["metal"] += [fr] + feet; P["glass"].append(gl)
    return P


# ================================================================== LIGHTING
def floor_lamp_tall_drum(H=1.60, Dm=0.42):
    """Floor lamp: a tall straight drum shade of fabric on a thin black stem rising from a heavy
    round stone base."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    P["base"].append(pc.cyl("base", 0.15, 0.03, (0, 0, 0), 64, 0.004))
    P["metal"].append(pc.cyl("stem", 0.009, H - 0.38, (0, 0, 0.03), 24, 0.0))
    R = Dm / 2
    P["shade"].append(pc.lathe("shade", [(R, H - 0.38), (R, H), (R - 0.002, H), (R - 0.002, H - 0.38)], 96))
    P["bulb"].append(pc.sphere("bulb", 0.035, (0, 0, H - 0.22), 24))
    return P


def floor_lamp_bowl_uplight(H=1.75, Dm=0.40):
    """Uplighter floor lamp: a shallow metal bowl facing up on a slim stem with a flat disc base;
    indirect light bounced off the ceiling."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    P["metal"].append(pc.cyl("base", 0.15, 0.02, (0, 0, 0), 64, 0.003))
    P["metal"].append(pc.cyl("stem", 0.01, H - 0.10, (0, 0, 0.02), 24, 0.0))
    P["metal"].append(pc.lathe("bowl", [(0.02, H - 0.10), (R * 0.6, H - 0.085), (R, H), (R - 0.003, H), (R * 0.6 - 0.003, H - 0.082), (0.02, H - 0.097)], 96))
    P["glass"].append(pc.cyl("diff", R * 0.45, 0.004, (0, 0, H - 0.07), 64, 0.0))
    return P


def ceiling_disc_flush(Dm=0.50, H=0.08):
    """Flush ceiling light: a slim round disc with an opal diffuser and a thin metal edge ring;
    z = 0 at the diffuser, ceiling at the top."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    P["metal"].append(pc.lathe("body", [(0, H), (R, H), (R, 0.012), (R - 0.006, 0.0), (R - 0.008, 0.0), (R - 0.008, 0.012), (0, 0.012)], 128))
    P["glass"].append(pc.cyl("diff", R - 0.008, 0.012, (0, 0, 0.0), 96, 0.0))
    return P


def wall_box_updown(W=0.10, D=0.10, H=0.18):
    """Wall light: a square metal box casting light up and down through open ends, on a small
    wall plate; H is the box height, set at 1.8 m in use."""
    P = {"metal": [], "glass": []}
    b = pc.box("box", (W, D, H), (0, -D / 2 - 0.01, H / 2), 0.002)
    _cut(b, pc.box("in", (W - 0.006, D - 0.006, H + 0.02), (0, -D / 2 - 0.01, H / 2), 0.0)); P["metal"].append(b)
    P["metal"].append(pc.box("plate", (0.08, 0.01, 0.12), (0, -0.005, H / 2), 0.001))
    for z in (0.012, H - 0.012):
        P["glass"].append(pc.box(f"d{z:.2f}", (W - 0.008, D - 0.008, 0.003), (0, -D / 2 - 0.01, z), 0.0))
    return P


# ================================================================== BATHROOM
def towel_ladder(W=0.50, H=1.60, n=5):
    """Leaning towel ladder: two flat black steel side rails with round rungs, leaning against
    the wall at 10 degrees."""
    P = {"metal": []}
    objs = []
    for s in (-1, 1):
        objs.append(pc.box(f"rail{s}", (0.012, 0.03, H), (s * W / 2, 0, H / 2), 0.001))
    for k in range(n):
        z = 0.30 + k * (H - 0.45) / (n - 1)
        objs.append(_bar(f"r{k}", (-W / 2, 0, z), (W / 2, 0, z), 0.008))
    _rot(objs, "x", -10); P["metal"] += objs
    return P


def bath_stool_slatted(W=0.42, D=0.30, H=0.45):
    """Bath stool: a slatted teak top on four splayed square legs, for the shower or bath side."""
    P = {"wood": []}
    n = 5; g = 0.01; sw = (D - (n - 1) * g) / n
    for k in range(n):
        P["wood"].append(pc.box(f"s{k}", (W, sw, 0.022), (0, -D / 2 + sw / 2 + k * (sw + g), H - 0.011), 0.002))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"x{sx}", (0.025, D - 0.04, 0.03), (sx * (W / 2 - 0.05), 0, H - 0.037), 0.002))
        for sy in (-1, 1):
            P["wood"].append(pc.tube(f"l{sx}{sy}", [(sx * (W / 2 - 0.05), sy * (D / 2 - 0.04), H - 0.03), (sx * (W / 2 - 0.02), sy * (D / 2 - 0.02), 0.0)], [0.013, 0.013], 4))
    return P


def mirror_cabinet_led(W=0.70, H=0.75, D=0.13):
    """Bathroom mirror cabinet: a flush box with two mirrored doors, a frosted LED strip along the
    top and bottom edges, wall-mounted; stands on z = 0 at its underside."""
    P = {"case": [], "glass": [], "light": []}
    P["case"].append(pc.box("case", (W, D, H), (0, 0, H / 2), 0.002))
    for s in (-1, 1):
        P["glass"].append(pc.box(f"door{s}", (W / 2 - 0.003, 0.006, H - 0.03), (s * W / 4, -D / 2 - 0.003, H / 2), 0.001))
    for z in (0.006, H - 0.006):
        P["light"].append(pc.box(f"led{z:.2f}", (W - 0.02, 0.006, 0.008), (0, -D / 2 - 0.003, z), 0.0))
    return P
