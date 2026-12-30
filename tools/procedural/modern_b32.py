"""Batch 32: modern beds, dining tables, sideboards, TV units, wardrobes, floor lamps, consoles,
desks, nightstands and an office chair. Procedural builders, owned geometry, all designs original.
Each returns {slot: [objects]} in metres, Z up, front -Y (beds: headboard at +Y), origin at the
footprint centre on the floor."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from modern_family import _taper_leg
from modern_b26 import _cut
from bedroom import _bedding


def _bar(name, a, b, r):
    return pc.tube(name, [a, b], [r, r], 16)


def _rbox(name, w, d, z0, z1, r, cx=0.0, cy=0.0, bevel=0.002):
    return _ext(name, _soft(sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2), r), z0, z1, bevel)


def _groove_front(name, w, h, x, y, z, t=0.02, gw=0.016, top=True):
    """Flush front with a routed finger groove along its top (or bottom) edge."""
    f = pc.box(name, (w, t, h), (x, y, z), 0.0015)
    _cut(f, pc.box(name + "g", (w - 0.06, 0.03, gw), (x, y - t / 2, z + (h / 2 - gw / 2 - 0.006) * (1 if top else -1)), 0.0))
    return f


# ================================================================== BEDS
def bed_panel_low(mw=1.80, ml=2.00, head_h=0.90, frame_h=0.32, mat_h=0.24):
    """Low platform bed: a solid wood frame with a wide flat rail that runs round as a ledge, a low
    rectangular upholstered headboard panel set inside a wood surround, on a recessed plinth."""
    P = {"wood": [], "fabric": [], "legs": [], "bedding": [], "cushion": []}
    W, L = mw + 0.16, ml + 0.20
    yh = L / 2
    P["legs"].append(pc.box("plinth", (W - 0.30, L - 0.40, 0.08), (0, 0, 0.04), 0.002))
    P["wood"].append(pc.box("frame", (W, L, frame_h - 0.08), (0, 0, 0.08 + (frame_h - 0.08) / 2), 0.004))
    P["wood"].append(pc.box("hsur", (W, 0.06, head_h), (0, yh - 0.03, head_h / 2), 0.003))
    P["fabric"].append(pc.box("hpanel", (W - 0.12, 0.05, head_h - frame_h - 0.10), (0, yh - 0.06 - 0.02, frame_h + (head_h - frame_h - 0.10) / 2 + 0.02), 0.02, 4))
    _bedding(P, mw, ml, frame_h - 0.06, mat_h, yh - 0.11, seed=11, r=0.09, drop=0.18)
    return P


def bed_halo(mw=1.80, ml=2.00, head_h=1.20, mat_h=0.25):
    """Upholstered bed whose headboard is a tall rounded-top panel with a thin metal frame line
    traced around it, the base a tailored box on slim recessed metal feet."""
    P = {"fabric": [], "metal": [], "bedding": [], "cushion": []}
    W, L = mw + 0.10, ml + 0.14
    yh = L / 2
    base_h = 0.30
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"ft{sx}{sy}", (0.04, 0.04, 0.08), (sx * (W / 2 - 0.12), sy * (L / 2 - 0.20), 0.04), 0.001))
    b, ws = pc.soft_box("base", (W, L - 0.10, base_h), (0, -0.05, 0.08 + base_h / 2), 0.02, 8, 0.004, 0.004, True, 0.0035)
    P["fabric"] += [b] + ws
    hb = _soft(sbox(-W / 2, 0.0, W / 2, head_h), 0.18)
    h = pc.extrude("head", hb, 0.10, "XZ", yh - 0.05, bevel=0.012); P["fabric"].append(h)
    ring = hb.buffer(0.012).difference(hb.buffer(0.002))
    r = pc.extrude("line", ring.intersection(sbox(-W, 0.08, W, head_h + 0.1)), 0.012, "XZ", yh - 0.094); P["metal"].append(r)
    _bedding(P, mw, ml, 0.08 + base_h - 0.04, mat_h, yh - 0.11, seed=12, r=0.09, drop=0.22)
    return P


def bed_steel_frame(mw=1.80, ml=2.00, head_h=1.00, mat_h=0.24):
    """Bed: a slim black steel square-tube frame on four legs, headboard of a steel frame holding a
    single wide upholstered cushion panel, the mattress on a wood slat deck."""
    P = {"metal": [], "fabric": [], "wood": [], "bedding": [], "cushion": []}
    W, L = mw + 0.06, ml + 0.06
    yh = L / 2
    b = 0.04; rail_z = 0.30
    for sx in (-1, 1):
        for sy in (-1, 1):
            hz = head_h if sy > 0 else rail_z + b / 2
            P["metal"].append(pc.box(f"post{sx}{sy}", (b, b, hz), (sx * (W / 2 - b / 2), sy * (L / 2 - b / 2), hz / 2), 0.002))
    for sy in (-1, 1):
        P["metal"].append(pc.box(f"rx{sy}", (W - 2 * b, b, b), (0, sy * (L / 2 - b / 2), rail_z), 0.002))
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"ry{sx}", (b, L - 2 * b, b), (sx * (W / 2 - b / 2), 0, rail_z), 0.002))
    P["metal"].append(pc.box("htop", (W - 2 * b, b, b), (0, yh - b / 2, head_h - b / 2), 0.002))
    P["wood"].append(pc.box("deck", (W - 2 * b - 0.01, L - 2 * b - 0.01, 0.02), (0, 0, rail_z + b / 2 - 0.01), 0.002))
    c, _ = pc.soft_box("cush", (W - 2 * b - 0.02, 0.09, head_h - rail_z - b - 0.06), (0, 0, 0), 0.03, 8, 0.012, 0.006, welts=False)
    c.location = (0, yh - b / 2, rail_z + b / 2 + (head_h - rail_z - b - 0.06) / 2 + 0.03); pc.apply_tf(c); P["fabric"].append(c)
    _bedding(P, mw, ml, rail_z + b / 2 + 0.01, mat_h, yh - 0.09, seed=13, r=0.09, drop=0.20)
    return P


# ================================================================== DINING TABLES
def table_cross_base(W=1.10, H=0.75, round_top=True):
    """Round (or square) dining table on a cross base of two interlocking flat slabs."""
    P = {"top": [], "base": []}
    t = 0.04
    if round_top: P["top"].append(pc.cyl("top", W / 2, t, (0, 0, H - t), 128, 0.004))
    else: P["top"].append(_rbox("top", W, W, H - t, H, 0.03, bevel=0.003))
    s = W * 0.62
    P["base"].append(pc.box("slabA", (s, 0.06, H - t), (0, 0, (H - t) / 2), 0.003))
    P["base"].append(pc.box("slabB1", (0.06, s / 2 - 0.03, H - t), (0, -(s / 4 + 0.015), (H - t) / 2), 0.003))
    P["base"].append(pc.box("slabB2", (0.06, s / 2 - 0.03, H - t), (0, (s / 4 + 0.015), (H - t) / 2), 0.003))
    return P


def table_frame_steel(W=2.00, D=0.95, H=0.75):
    """Dining table: a thin top on a slim black steel frame of four square legs and a recessed
    apron rail, the legs set right at the corners."""
    P = {"top": [], "metal": []}
    t = 0.03; b = 0.04
    P["top"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"l{sx}{sy}", (b, b, H - t), (sx * (W / 2 - b / 2 - 0.01), sy * (D / 2 - b / 2 - 0.01), (H - t) / 2), 0.002))
    for sy in (-1, 1):
        P["metal"].append(pc.box(f"ax{sy}", (W - 2 * b - 0.02, 0.02, 0.06), (0, sy * (D / 2 - 0.04), H - t - 0.03), 0.001))
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"ay{sx}", (0.02, D - 2 * b - 0.02, 0.06), (sx * (W / 2 - 0.04), 0, H - t - 0.03), 0.001))
    return P


def table_oval_pedestal(W=2.20, D=1.05, H=0.75):
    """Dining table: a racetrack (stadium) top over two elliptical tapered pedestals joined by a
    low plinth beam hidden near the floor."""
    P = {"top": [], "base": []}
    t = 0.035
    r = D / 2
    top = sbox(-W / 2 + r, -r, W / 2 - r, r).union(Point(-W / 2 + r, 0).buffer(r, quad_segs=48)).union(Point(W / 2 - r, 0).buffer(r, quad_segs=48))
    P["top"].append(_ext("top", top, H - t, H, 0.004))
    for sx in (-1, 1):
        x = sx * (W / 2 - r - 0.05)
        prof = [(0.0, 0.0), (0.20, 0.0), (0.20, 0.02), (0.13, 0.30), (0.11, H - t - 0.02), (0.15, H - t), (0.0, H - t)]
        p = pc.lathe(f"ped{sx}", prof, 96, smooth_angle=40)
        for v in p.data.vertices: v.co.y *= 0.62
        _move([p], (x, 0, 0)); P["base"].append(p)
    return P


def table_trestle_v(W=2.20, D=0.95, H=0.75):
    """Dining table: a thick top on two V-shaped steel trestles (two flat bars each, meeting at
    the floor) set in from the ends, tied by a slim rail under the top."""
    P = {"top": [], "metal": []}
    t = 0.05
    P["top"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.004))
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.30)
        for sy in (-1, 1):
            b = pc.box(f"v{sx}{sy}", (0.05, 0.016, math.hypot(D / 2 - 0.12, H - t)), (0, 0, 0), 0.001)
            _rot([b], "x", sy * math.degrees(math.atan2(D / 2 - 0.12, H - t)))
            _move([b], (x, sy * (D / 2 - 0.12) / 2, (H - t) / 2)); P["metal"].append(b)
        P["metal"].append(pc.box(f"cap{sx}", (0.05, D - 0.20, 0.016), (x, 0, H - t - 0.008), 0.001))
    P["metal"].append(pc.box("rail", (W - 0.60, 0.04, 0.02), (0, 0, H - t - 0.012), 0.001))
    return P


# ================================================================== STORAGE
def sideboard_flush_long(W=2.20, D=0.45, H=0.70, doors=4, lh=0.18):
    """Long low sideboard: four flush doors with routed top-edge grooves, on a slim black steel base
    frame with square legs."""
    P = {"body": [], "door": [], "legs": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(pc.box(f"l{sx}{sy}", (0.025, 0.025, lh), (sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), lh / 2), 0.001))
    P["legs"].append(pc.box("fr", (W - 0.10, D - 0.10, 0.025), (0, 0, lh - 0.0125), 0.001))
    P["body"].append(pc.box("case", (W, D - 0.02, H - lh), (0, 0.01, lh + (H - lh) / 2), 0.002))
    dw = (W - 0.016) / doors
    for k in range(doors):
        P["door"].append(_groove_front(f"d{k}", dw - 0.004, H - lh - 0.016, -W / 2 + 0.008 + dw * (k + 0.5), -D / 2 + 0.01, lh + (H - lh) / 2))
    return P


def sideboard_tambour(W=1.80, D=0.46, H=0.76):
    """Sideboard: a case on a plinth with two sliding tambour fronts of half-round reeds that meet at
    the centre, and a top that overhangs slightly."""
    P = {"body": [], "door": [], "legs": []}
    pl = 0.08
    P["legs"].append(pc.box("plinth", (W - 0.10, D - 0.08, pl), (0, 0.01, pl / 2), 0.0015))
    P["body"].append(pc.box("case", (W - 0.02, D - 0.02, H - pl - 0.03), (0, 0.01, pl + (H - pl - 0.03) / 2), 0.002))
    P["body"].append(pc.box("top", (W, D, 0.03), (0, 0, H - 0.015), 0.002))
    n = int((W - 0.06) / 0.026)
    for k in range(n):
        x = -W / 2 + 0.03 + 0.013 + k * (W - 0.06 - 0.026) / (n - 1)
        r = pc.cyl(f"reed{k}", 0.012, H - pl - 0.07, (x, -D / 2 + 0.012, pl + 0.02), 16, 0.0)
        P["door"].append(r)
    return P


def sideboard_open_box(W=1.80, D=0.45, H=0.72):
    """Sideboard: a solid box with one open bay off-centre lined in a contrast colour and three
    flush doors with routed grooves, on four slim tapered legs."""
    P = {"body": [], "door": [], "accent": [], "legs": []}
    lh = 0.20
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_taper_leg(f"leg{sx}{sy}", (sx * (W / 2 - 0.10), sy * (D / 2 - 0.08), lh + 0.005), (sx * (W / 2 - 0.08), sy * (D / 2 - 0.06), 0.0), 0.02, 0.012))
    case = pc.box("case", (W, D, H - lh), (0, 0, lh + (H - lh) / 2), 0.003)
    bw = W * 0.28; bx = -W / 2 + 0.02 + bw / 2 + W * 0.18
    _cut(case, pc.box("bay", (bw, D, H - lh - 0.04), (bx, -0.03, lh + (H - lh) / 2), 0.0))
    P["body"].append(case)
    P["accent"].append(pc.box("lining", (bw - 0.002, 0.006, H - lh - 0.042), (bx, D / 2 - 0.03 - 0.003, lh + (H - lh) / 2), 0.0))
    xs = [(-W / 2 + 0.01, bx - bw / 2), (bx + bw / 2, W / 2 - 0.01)]
    a, b = xs[0]; P["door"].append(_groove_front("d0", b - a - 0.006, H - lh - 0.02, (a + b) / 2, -D / 2 - 0.0, lh + (H - lh) / 2))
    a, b = xs[1]; w2 = (b - a) / 2
    for k in range(2):
        P["door"].append(_groove_front(f"d{k + 1}", w2 - 0.006, H - lh - 0.02, a + w2 * (k + 0.5), -D / 2, lh + (H - lh) / 2))
    return P


def tv_low_float(W=2.40, D=0.40, H=0.36):
    """Wall-hung TV unit: a long low box with two drop-down flaps and an open centre slot, the
    flaps with recessed bottom-edge pulls; floats off the floor (shown 20 cm up)."""
    P = {"body": [], "door": []}
    z0 = 0.20
    case = pc.box("case", (W, D, H), (0, 0, z0 + H / 2), 0.003)
    sw = W * 0.30
    _cut(case, pc.box("slot", (sw, D, H - 0.06), (0, -0.04, z0 + H / 2), 0.0)); P["body"].append(case)
    fw = (W - sw) / 2 - 0.02
    for sx in (-1, 1):
        P["door"].append(_groove_front(f"f{sx}", fw - 0.006, H - 0.02, sx * (sw / 2 + 0.01 + fw / 2), -D / 2 - 0.009, z0 + H / 2, top=False))
    return P


def tv_plinth_stone(W=2.20, D=0.45, H=0.48):
    """TV unit: a lacquered case of three drawers and one open bay on a recessed plinth, under a
    thick stone top that runs the full length."""
    P = {"body": [], "drawer": [], "top": []}
    pl = 0.06; t = 0.04
    P["body"].append(pc.box("plinth", (W - 0.08, D - 0.08, pl), (0, 0.01, pl / 2), 0.0015))
    case = pc.box("case", (W, D - 0.01, H - pl - t), (0, 0.005, pl + (H - pl - t) / 2), 0.002)
    bw = W * 0.30
    _cut(case, pc.box("bay", (bw, D, H - pl - t - 0.04), (W / 2 - 0.02 - bw / 2, -0.03, pl + (H - pl - t) / 2), 0.0))
    P["body"].append(case)
    dw = (W - bw - 0.04) / 3
    for k in range(3):
        P["drawer"].append(_groove_front(f"dr{k}", dw - 0.006, H - pl - t - 0.02, -W / 2 + 0.01 + dw * (k + 0.5), -D / 2, pl + (H - pl - t) / 2))
    P["top"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.003))
    return P


def tv_wall_frame(W=2.00, D=0.42, H=0.55):
    """TV unit: an open black steel frame with a wood shelf at mid-height and a long closed box of
    two flap doors sitting on the bottom rail, the top a thin wood slab."""
    P = {"metal": [], "wood": [], "door": []}
    b = 0.025
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"p{sx}{sy}", (b, b, H - 0.025), (sx * (W / 2 - b / 2), sy * (D / 2 - b / 2), (H - 0.025) / 2), 0.001))
    for z in (0.08, H - 0.025 - b / 2):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"rx{z:.2f}{sy}", (W - 2 * b, b, b), (0, sy * (D / 2 - b / 2), z), 0.001))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"ry{z:.2f}{sx}", (b, D - 2 * b, b), (sx * (W / 2 - b / 2), 0, z), 0.001))
    P["wood"].append(pc.box("top", (W, D, 0.025), (0, 0, H - 0.0125), 0.002))
    bh = 0.20
    P["wood"].append(pc.box("box", (W - 2 * b - 0.004, D - 2 * b - 0.004, bh), (0, 0, 0.08 + b / 2 + bh / 2), 0.002))
    for sx in (-1, 1):
        P["door"].append(_groove_front(f"fl{sx}", (W - 2 * b) / 2 - 0.008, bh - 0.01, sx * ((W - 2 * b) / 4), -D / 2 + b + 0.0, 0.08 + b / 2 + bh / 2))
    return P


def wardrobe_frame_door(W=1.60, D=0.60, H=2.40, doors=2):
    """Wardrobe: tall doors each made as a slim frame around a recessed centre panel (a shaker door
    drawn very thin), full-height vertical bar pulls, on a recessed plinth."""
    P = {"body": [], "door": [], "handle": []}
    pl = 0.07
    P["body"].append(pc.box("plinth", (W - 0.06, D - 0.06, pl), (0, 0.01, pl / 2), 0.0015))
    P["body"].append(pc.box("case", (W, D - 0.022, H - pl), (0, 0.011, pl + (H - pl) / 2), 0.002))
    dw = (W - 0.004 * (doors + 1)) / doors
    dh = H - pl - 0.008
    for k in range(doors):
        x = -W / 2 + 0.004 + dw / 2 + k * (dw + 0.004)
        d = pc.box(f"door{k}", (dw, 0.022, dh), (x, -D / 2 + 0.011, pl + 0.004 + dh / 2), 0.0015)
        _cut(d, pc.box(f"rec{k}", (dw - 0.10, 0.012, dh - 0.10), (x, -D / 2 - 0.0005, pl + 0.004 + dh / 2), 0.0))
        P["door"].append(d)
        hx = x + (dw / 2 - 0.08) * (1 if k % 2 == 0 else -1)
        P["handle"].append(pc.box(f"h{k}", (0.012, 0.03, 0.90), (hx, -D / 2 - 0.015, pl + dh / 2 + 0.05), 0.003))
    return P


def wardrobe_open_combo(W=2.00, D=0.58, H=2.30):
    """Wardrobe system: a closed two-door section beside an open section with a hanging rail, a shelf
    and three drawers below, all under a continuous top and on a plinth."""
    P = {"body": [], "door": [], "drawer": [], "metal": []}
    pl = 0.07; t = 0.022
    cw = W * 0.55; ow = W - cw
    P["body"].append(pc.box("plinth", (W - 0.06, D - 0.06, pl), (0, 0.01, pl / 2), 0.0015))
    case = pc.box("case", (W, D, H - pl), (0, 0, pl + (H - pl) / 2), 0.002)
    ox = W / 2 - ow / 2
    _cut(case, pc.box("open", (ow - 2 * t, D, H - pl - 2 * t), (ox, -t, pl + (H - pl) / 2), 0.0))
    P["body"].append(case)
    dw = (cw - 0.012) / 2
    for k in range(2):
        P["door"].append(pc.box(f"d{k}", (dw, t, H - pl - 0.008), (-W / 2 + 0.004 + dw / 2 + k * (dw + 0.004), -D / 2 - t / 2, pl + (H - pl) / 2), 0.0015))
    P["metal"].append(pc.box("pullL", (0.012, 0.025, 0.6), (-W / 2 + cw / 2 - 0.05, -D / 2 - t - 0.0125, pl + (H - pl) / 2), 0.002))
    P["metal"].append(pc.box("pullR", (0.012, 0.025, 0.6), (-W / 2 + cw / 2 + 0.05, -D / 2 - t - 0.0125, pl + (H - pl) / 2), 0.002))
    P["body"].append(pc.box("shelf", (ow - 2 * t, D - t - 0.01, t), (ox, -0.005 + t / 2, H - 0.32), 0.001))
    P["metal"].append(_bar("rail", (ox - ow / 2 + t, 0.0, H - 0.38), (ox + ow / 2 - t, 0.0, H - 0.38), 0.012))
    dh = 0.18
    for k in range(3):
        z = pl + t + 0.004 + k * (dh + 0.004)
        P["drawer"].append(_groove_front(f"dr{k}", ow - 2 * t - 0.006, dh, ox, -D / 2 + t, z + dh / 2))
    P["body"].append(pc.box("dbox", (ow - 2 * t - 0.004, D - t - 0.02, 3 * dh + 0.01), (ox, 0.0, pl + t + (3 * dh + 0.01) / 2), 0.001))
    return P


def console_cantilever(W=1.30, D=0.36, H=0.80):
    """Console: a thin top and a matching floor plate joined by one off-centre solid upright,
    the top cantilevering both ways from it; a single drawer box hangs under the top."""
    P = {"body": [], "drawer": []}
    t = 0.035
    P["body"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.003))
    P["body"].append(pc.box("plate", (W * 0.55, D, 0.03), (-W * 0.12, 0, 0.015), 0.003))
    P["body"].append(pc.box("up", (0.06, D - 0.02, H - t - 0.03), (-W * 0.12, 0, 0.03 + (H - t - 0.03) / 2), 0.003))
    P["drawer"].append(_groove_front("dr", W * 0.30, 0.10, W * 0.18, -D / 2 + 0.03, H - t - 0.05, top=False))
    P["body"].append(pc.box("dbox", (W * 0.30, D - 0.06, 0.10), (W * 0.18, 0.0, H - t - 0.05), 0.002))
    return P


def console_frame_shelf(W=1.40, D=0.38, H=0.82):
    """Console: a slim black steel rectangular frame with a glass top laid in flush and a thick
    wood shelf near the floor."""
    P = {"metal": [], "glass": [], "wood": []}
    b = 0.02
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"p{sx}{sy}", (b, b, H), (sx * (W / 2 - b / 2), sy * (D / 2 - b / 2), H / 2), 0.001))
    for sy in (-1, 1):
        P["metal"].append(pc.box(f"tx{sy}", (W - 2 * b, b, b), (0, sy * (D / 2 - b / 2), H - b / 2), 0.001))
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"ty{sx}", (b, D - 2 * b, b), (sx * (W / 2 - b / 2), 0, H - b / 2), 0.001))
    P["glass"].append(pc.box("glass", (W - 2 * b - 0.002, D - 2 * b - 0.002, 0.01), (0, 0, H - 0.006), 0.0))
    P["wood"].append(pc.box("shelf", (W - 2 * b - 0.002, D - 2 * b - 0.002, 0.04), (0, 0, 0.16), 0.002))
    return P


def desk_floating_drawer(W=1.40, D=0.65, H=0.75):
    """Desk: a thin top on two solid slab ends, with a shallow drawer box hung under one side and a
    recessed modesty panel at the back."""
    P = {"top": [], "body": [], "drawer": []}
    t = 0.03
    P["top"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.003))
    for sx in (-1, 1):
        P["body"].append(pc.box(f"end{sx}", (0.03, D, H - t), (sx * (W / 2 - 0.015), 0, (H - t) / 2), 0.003))
    P["body"].append(pc.box("modesty", (W - 0.06, 0.018, 0.30), (0, D / 2 - 0.06, H - t - 0.15), 0.002))
    P["body"].append(pc.box("dbox", (0.45, D - 0.12, 0.10), (W / 2 - 0.03 - 0.225, -0.03, H - t - 0.05), 0.002))
    P["drawer"].append(_groove_front("dr", 0.45, 0.10, W / 2 - 0.03 - 0.225, -D / 2 + 0.03, H - t - 0.05, top=False))
    return P


def desk_hairline(W=1.20, D=0.60, H=0.75):
    """Desk: a thin top on a frame of fine round steel rods (legs and a low H-stretcher), with a
    low wood upstand along the back edge."""
    P = {"top": [], "metal": [], "wood": []}
    t = 0.025
    P["top"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.002))
    xs, ys = W / 2 - 0.05, D / 2 - 0.05
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_bar(f"l{sx}{sy}", (sx * xs, sy * ys, 0.0), (sx * xs, sy * ys, H - t), 0.011))
        P["metal"].append(_bar(f"sy{sx}", (sx * xs, -ys, 0.12), (sx * xs, ys, 0.12), 0.007))
    P["metal"].append(_bar("sx", (-xs, 0, 0.12), (xs, 0, 0.12), 0.007))
    P["wood"].append(pc.box("upstand", (W - 0.02, 0.02, 0.028), (0, D / 2 - 0.02, H + 0.014), 0.002))
    return P


def nightstand_cube_drawer(W=0.45, D=0.40, H=0.50):
    """Bedside: a cube with one deep drawer above an open niche, a recessed bottom-edge pull, on a
    slim recessed plinth."""
    P = {"body": [], "drawer": []}
    pl = 0.04
    P["body"].append(pc.box("pl", (W - 0.06, D - 0.06, pl), (0, 0.01, pl / 2), 0.0015))
    c = pc.box("case", (W, D, H - pl), (0, 0, pl + (H - pl) / 2), 0.003)
    _cut(c, pc.box("niche", (W - 0.04, D, 0.18), (0, -0.03, pl + 0.02 + 0.09), 0.0)); P["body"].append(c)
    P["drawer"].append(_groove_front("dr", W - 0.012, H - pl - 0.20 - 0.02 - 0.006, 0, -D / 2 - 0.0, pl + 0.20 + 0.02 + (H - pl - 0.22) / 2 - 0.003, top=False))
    return P


def nightstand_pedestal(Dm=0.44, H=0.52):
    """Bedside: a round top and round drawer drum on a single slim column and round foot."""
    P = {"body": [], "drawer": [], "metal": []}
    R = Dm / 2
    P["body"].append(pc.cyl("top", R, 0.025, (0, 0, H - 0.025), 96, 0.003))
    P["drawer"].append(pc.cyl("drum", R - 0.02, 0.14, (0, 0, H - 0.025 - 0.142), 96, 0.002))
    P["metal"].append(pc.cyl("col", 0.025, H - 0.17 - 0.02, (0, 0, 0.012), 32, 0.001))
    P["metal"].append(pc.cyl("foot", 0.17, 0.012, (0, 0, 0), 64, 0.002))
    return P


def floor_lamp_arc_thin(H=1.90, reach=1.40):
    """Arc floor lamp: a thin steel rod rising from a heavy square stone block and bending over in
    a long arc to a small dome shade."""
    P = {"metal": [], "stone": [], "shade": [], "bulb": []}
    P["stone"].append(pc.box("block", (0.28, 0.28, 0.20), (0, 0, 0.10), 0.004))
    pts = []
    for k in range(40):
        a = math.radians(90 - 90 * k / 39 * 1.05)
        pts.append((reach * 0.5 - reach * 0.5 * math.cos(math.radians(90) - a) * 0 + (reach - reach * math.cos(a)) * 0.0, 0, 0))
    pts = [(0.0, 0.0, 0.20)] + [((reach) * (1 - math.cos(t)) , 0.0, 0.20 + (H - 0.30) * math.sin(t)) for t in np.linspace(0.05, math.radians(95), 40)]
    P["metal"].append(pc.tube("rod", pts, [0.011] * len(pts), 16))
    ex, ez = pts[-1][0], pts[-1][2]
    sh = pc.lathe("shade", [(0.012, 0.13), (0.03, 0.128), (0.11, 0.07), (0.16, 0.0), (0.157, -0.002), (0.105, 0.065), (0.028, 0.122), (0.012, 0.125)], 96)
    _move([sh], (ex, 0, ez - 0.14)); P["shade"].append(sh)
    P["bulb"].append(pc.sphere("bulb", 0.035, (ex, 0, ez - 0.12), 24))
    return P


def floor_lamp_column_led(H=1.60, Dm=0.12):
    """Floor lamp: a slim upright column of opal diffuser in a metal sleeve open at the front,
    standing on a thin round base plate."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    P["metal"].append(pc.cyl("base", 0.17, 0.015, (0, 0, 0), 96, 0.002))
    col = pc.cyl("sleeve", R, H - 0.015, (0, 0, 0.015), 64, 0.001)
    _cut(col, pc.box("slot", (Dm * 0.6, Dm, H - 0.14), (0, -R, 0.015 + (H - 0.015) / 2), 0.0))
    P["metal"].append(col)
    P["glass"].append(pc.cyl("diff", R - 0.006, H - 0.14, (0, 0, 0.015 + 0.0625), 48, 0.0))
    return P


def floor_lamp_globe_stand(H=1.55, Dg=0.38):
    """Floor lamp: a large opal glass globe held at the top of a slim black rod on a round marble
    base."""
    P = {"metal": [], "glass": [], "stone": []}
    P["stone"].append(pc.cyl("base", 0.16, 0.035, (0, 0, 0), 96, 0.004))
    P["metal"].append(pc.cyl("rod", 0.011, H - Dg - 0.035 + 0.02, (0, 0, 0.035), 24, 0.0))
    P["metal"].append(pc.cyl("cup", 0.05, 0.03, (0, 0, H - Dg - 0.01), 48, 0.002))
    P["glass"].append(pc.sphere("globe", Dg / 2, (0, 0, H - Dg / 2), 48))
    return P


def floor_lamp_reading_pivot(H=1.40):
    """Reading floor lamp: a black steel stem on a round base with a horizontal arm on a pivot
    and a small cylindrical shade angled down."""
    P = {"metal": [], "base": [], "shade": []}
    P["base"].append(pc.cyl("base", 0.14, 0.025, (0, 0, 0), 96, 0.003))
    P["metal"].append(pc.cyl("stem", 0.01, H - 0.025, (0, 0, 0.025), 24, 0.0))
    P["metal"].append(pc.sphere("knuckle", 0.02, (0, 0, H), 24))
    arm = _bar("arm", (0, 0, H), (0.0, -0.42, H + 0.08), 0.009); P["metal"].append(arm)
    sh = pc.lathe("shade", [(0.0, 0.0), (0.05, 0.0), (0.05, 0.002), (0.047, 0.002), (0.047, 0.15), (0.05, 0.15), (0.05, 0.16), (0.0, 0.16)], 64)
    for o in [sh]: pc.apply_tf(o)
    sh.data.update()
    _rot([sh], "x", 160); _move([sh], (0.0, -0.44, H + 0.12)); P["shade"].append(sh)
    return P


def office_chair_task(W=0.62, H=0.98, seat_h=0.47):
    """Task chair: an upholstered seat and a tall mesh-look back panel in a slim frame, on a gas
    column and five-star base with castors; fixed loop arms."""
    P = {"fabric": [], "metal": [], "base": []}
    for k in range(5):
        a = math.radians(90 + 72 * k)
        x, y = 0.30 * math.cos(a), 0.30 * math.sin(a)
        P["base"].append(_bar(f"spoke{k}", (0, 0, 0.09), (x, y, 0.07), 0.016))
        P["base"].append(pc.sphere(f"castor{k}", 0.028, (x, y, 0.028), 16))
    P["base"].append(pc.cyl("hub", 0.04, 0.05, (0, 0, 0.06), 32, 0.002))
    P["metal"].append(pc.cyl("gas", 0.022, seat_h - 0.18, (0, 0, 0.11), 32, 0.001))
    c, ws = pc.soft_box("seat", (0.50, 0.48, 0.07), (0, -0.02, seat_h - 0.035), 0.02, 6, 0.01, 0.004, True, 0.003)
    P["fabric"] += [c] + ws
    P["metal"].append(pc.box("pan", (0.40, 0.36, 0.03), (0, -0.01, seat_h - 0.085), 0.003))
    bk, _ = pc.soft_box("back", (0.46, 0.05, H - seat_h - 0.06), (0, 0, 0), 0.015, 6, 0.006, 0.003, welts=False)
    bk.rotation_euler = (math.radians(-10), 0, 0); bk.location = (0, 0.22, seat_h + 0.03 + (H - seat_h - 0.06) / 2); pc.apply_tf(bk); P["fabric"].append(bk)
    P["metal"].append(_bar("spine", (0, 0.12, seat_h - 0.08), (0, 0.27, seat_h + 0.20), 0.016))
    for sx in (-1, 1):
        x = sx * 0.28
        P["metal"].append(pc.tube(f"arm{sx}", [(x, 0.12, seat_h - 0.07), (x, 0.10, seat_h + 0.20), (x, -0.14, seat_h + 0.20), (x, -0.16, seat_h - 0.07)], [0.011] * 4, 12))
    return P
