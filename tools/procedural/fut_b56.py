"""Batch 56: futuristic, eighth set. Children's pods, office, majlis corners, stepped forms, rugs.
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts
from fut_b51 import _disc_xz
from fut_b52 import _ground
from fut_b55 import _blob


# ================================================================== CHILDREN
def kids_bunk_capsule(mw=0.90, ml=1.90, H=1.70):
    """Children's bunk bed: two stacked gloss capsule berths with rounded openings on the long side,
    a ladder of rounded gloss rungs at the foot and soft LED lines in each berth."""
    P = {"shell": [], "fabric": [], "light": [], "metal": []}
    W = mw + 0.08; L = ml + 0.08; zb = 0.06
    b = pc.box("body", (W, L, H - zb), (0, 0, zb + (H - zb) / 2), 0.06)
    zm = zb + (H - zb) / 2
    for z0, z1 in ((zb + 0.04, zm - 0.03), (zm + 0.03, H - 0.04)):
        _cut(b, pc.box(f"cav{z0:.2f}", (W - 0.06, L - 0.06, z1 - z0), (0, 0, (z0 + z1) / 2), 0.0))
        op = _rrect(L - 0.40, z1 - z0 - 0.10, 0.12, 0, (z0 + z1) / 2 + 0.03)
        _cut(b, pc.extrude(f"op{z0:.2f}", affinity.rotate(op, 0, origin=(0, 0)), W, "YZ", -W / 2, 0.0))
    P["shell"].append(b)
    for z0 in (zb + 0.04, zm + 0.03):
        P["fabric"].append(pc.box(f"mat{z0:.2f}", (mw, ml, 0.14), (0, 0, z0 + 0.07), 0.03))
        P["light"].append(pc.box(f"led{z0:.2f}", (0.006, ml - 0.20, 0.010), (W / 2 - 0.034, 0, z0 + 0.50 if z0 < zm else H - 0.08), 0.0))
    for k in range(5):
        z = 0.30 + k * (H - 0.50) / 4
        P["metal"].append(pc.tube(f"r{k}", [(-0.18, -L / 2 - 0.05, z), (0.18, -L / 2 - 0.05, z)], [0.016] * 2, 12))
    for s in (-1, 1):
        x = s * 0.20; y0 = -L / 2 + 0.002; y1 = -L / 2 - 0.05; z0 = 0.016; z1 = H - 0.10; rb = 0.03
        pts = [(x, y0, z0), (x, y1 + rb, z0)]
        pts += [(x, y1 + rb - rb * math.sin(a), z0 + rb - rb * math.cos(a)) for a in np.linspace(math.pi / 8, 3 * math.pi / 8, 3)]
        pts += [(x, y1, z0 + rb), (x, y1, z1 - rb)]
        pts += [(x, y1 + rb - rb * math.cos(a), z1 - rb + rb * math.sin(a)) for a in np.linspace(math.pi / 8, 3 * math.pi / 8, 3)]
        pts += [(x, y1 + rb, z1), (x, y0, z1)]
        P["metal"].append(pc.tube(f"rail{s}", pts, [0.016] * len(pts), 12))
    return P


def kids_chair_ear(W=0.42, D=0.42, H=0.60, seat_h=0.32):
    """Children's chair: a soft gloss shell seat with two soft pointed cat-ear back lobes and an
    upholstered seat pad, on a recessed round base."""
    P = {"shell": [], "fabric": [], "base": []}
    zs = seat_h - 0.04
    P["shell"].append(_ext("seat", _rrect(W, D - 0.04, 0.14, 0, -0.02), 0.10, zs, 0.02))
    ears = [Polygon([(s * W * 0.40, H - 0.14), (s * W * 0.06, H - 0.14), (s * W * 0.30, H)]).buffer(0.025, quad_segs=16) for s in (-1, 1)]
    back = unary_union(ears + [_rrect(W - 0.02, H - zs - 0.10, 0.10, 0, zs + (H - zs - 0.10) / 2)])
    b = pc.extrude("back", _soft(back, 0.01), 0.05, "XZ", D / 2 - 0.05, 0.012); P["shell"].append(b)
    P["fabric"].append(_ext("pad", _rrect(W - 0.06, D - 0.12, 0.10, 0, -0.04), zs - 0.001, seat_h, 0.02))
    P["base"].append(pc.cyl("base", 0.12, 0.102, (0, -0.02, 0), 48, 0.006))
    return P


def kids_toy_storage_cubes(W=1.00, D=0.36, H=0.70, cols=3, rows=2):
    """Children's toy storage: a soft-cornered gloss carcass of rounded square cubbies with soft
    fabric bins in alternating tones, on a recessed plinth."""
    P = {"shell": [], "fabric": [], "accent": [], "base": []}
    zb = 0.05
    b = pc.box("body", (W, D, H - zb), (0, 0, zb + (H - zb) / 2), 0.03)
    cw = (W - 0.03) / cols; ch = (H - zb - 0.03) / rows
    for i in range(cols):
        for j in range(rows):
            x = -(W - 0.03) / 2 + cw * (i + 0.5); z = zb + 0.015 + ch * (j + 0.5)
            _cut(b, pc.extrude(f"c{i}{j}", _rrect(cw - 0.03, ch - 0.03, 0.05, x, z), D, "XZ", -0.02, 0.0))
            key = "fabric" if (i + j) % 2 == 0 else "accent"
            P[key].append(_ext(f"bin{i}{j}", _rrect(cw - 0.05, D - 0.06, 0.04, x, -0.015), z - (ch - 0.03) / 2 + 0.001, z + (ch - 0.03) / 2 - 0.06, 0.012))
    P["shell"].append(b)
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.08, zb), (0, 0, zb / 2), 0.002))
    return P


def kids_rug_orbit_track(W=1.80, D=1.20):
    """Children's rug: a rounded rectangle with an oval track ring and three small dots on it in
    second tones."""
    o = _rrect(W, D, 0.30)
    e = _oval(W * 0.72, D * 0.60)
    tr = e.buffer(0.05).difference(e.buffer(-0.05))
    dots = unary_union([Point(W * 0.36 * math.cos(a), D * 0.30 * math.sin(a)).buffer(0.042, quad_segs=24) for a in (0.6, 2.4, 4.3)])
    return _quad(_rug(o, [("accent", tr.difference(dots), True), ("accent2", dots, True)]), W, D)


# ================================================================== OFFICE
def office_chair_halo(W=0.64, D=0.64, H=1.12, seat_h=0.46):
    """Office chair: a moulded gloss shell back with an open halo ring at its top, upholstered seat
    and back pad, on a polished five-spoke base with soft castors."""
    P = {"shell": [], "fabric": [], "metal": []}
    zs = seat_h - 0.06
    P["fabric"].append(_ext("seat", _rrect(W - 0.10, D - 0.12, 0.14, 0, -0.04), zs, seat_h, 0.03))
    P["shell"].append(_ext("pan", _rrect(W - 0.12, D - 0.14, 0.13, 0, -0.04), zs - 0.03, zs + 0.001, 0.008))
    bk = _rrect(W - 0.12, H - seat_h - 0.04, 0.16, 0, seat_h + 0.02 + (H - seat_h - 0.04) / 2)
    hole = _oval(W * 0.38, 0.12, 0, H - 0.12)
    o = pc.extrude("back", _soft(bk.difference(hole), 0.01), 0.04, "XZ", 0.0, 0.01)
    _rot([o], "x", -10, about=(0, 0, seat_h)); _move([o], (0, D / 2 - 0.10, 0)); P["shell"].append(o)
    pad = _rrect(W - 0.20, H - seat_h - 0.28, 0.10, 0, seat_h + 0.04 + (H - seat_h - 0.28) / 2)
    p = pc.extrude("pad", pad, 0.03, "XZ", -0.03, 0.01); _rot([p], "x", -10, about=(0, 0, seat_h)); _move([p], (0, D / 2 - 0.10, 0)); P["fabric"].append(p)
    P["metal"].append(pc.tube("spine", [(0, D / 2 - 0.12, zs - 0.03), (0, D / 2 - 0.10, seat_h + 0.06)], [0.016] * 2, 12))
    P["metal"].append(pc.cyl("col", 0.028, zs - 0.03 - 0.06, (0, 0, 0.06), 32, 0.0))
    for k in range(5):
        a = 2 * math.pi * k / 5 - math.pi / 2
        x, y = 0.30 * math.cos(a), 0.30 * math.sin(a)
        P["metal"].append(pc.tube(f"sp{k}", [(0, 0, 0.08), (x, y, 0.06)], [0.018, 0.012], 12))
        P["metal"].append(pc.sphere(f"cs{k}", 0.028, (x, y, 0.028), 16))
    return P


def desk_bridge_glass(W=1.60, D=0.75, H=0.75):
    """Desk: a clear glass top bridging two soft gloss pedestal blocks, one holding drawers, the
    other an open niche with an LED line."""
    P = {"glass": [], "shell": [], "light": []}
    t = 0.012
    P["glass"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.002))
    pw = 0.40
    for s in (-1, 1):
        b = pc.box(f"ped{s}", (pw, D - 0.04, H - t - 0.002), (s * (W / 2 - pw / 2), 0, (H - t - 0.002) / 2), 0.03)
        if s > 0:
            _cut(b, pc.box("niche", (pw - 0.05, D, 0.22), (W / 2 - pw / 2, -0.04, H - 0.18), 0.0))
            P["light"].append(pc.box("led", (pw - 0.10, 0.012, 0.004), (W / 2 - pw / 2, -0.02, H - 0.073), 0.0))
        else:
            for k in range(3):
                z = 0.08 + k * 0.21
                _cut(b, pc.box(f"gr{k}", (pw - 0.06, 0.02, 0.006), (-(W / 2 - pw / 2), -(D - 0.04) / 2, z + 0.19), 0.0))
        P["shell"].append(b)
    return P


def filing_pod_rolling(W=0.42, D=0.55, H=0.58):
    """Office drawer pod: a soft-cornered gloss pedestal with three push-open drawers separated by fine
    grooves, on hidden soft castors."""
    P = {"shell": [], "metal": []}
    b = pc.box("body", (W, D, H - 0.04), (0, 0, 0.04 + (H - 0.04) / 2), 0.04)
    for z in (0.04 + (H - 0.04) * 0.28, 0.04 + (H - 0.04) * 0.62):
        _cut(b, pc.box(f"g{z:.2f}", (W + 0.02, 0.006, 0.006), (0, -D / 2, z), 0.0))
    P["shell"].append(b)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.sphere(f"c{sx}{sy}", 0.02, (sx * (W / 2 - 0.06), sy * (D / 2 - 0.08), 0.02), 16))
    return P


def shelf_wall_orbit(Dm=0.90, D=0.20):
    """Wall shelf: an open gloss ring with two inner arc shelves at different heights; underside at
    z = 0."""
    P = {"shell": []}
    R = Dm / 2
    ring = Point(0, R).buffer(R, quad_segs=64).difference(Point(0, R).buffer(R - 0.03, quad_segs=64))
    P["shell"].append(pc.extrude("ring", ring, D, "XZ", 0.0, 0.006))
    for k, (z, w) in enumerate(((R * 0.65, 0.78), (R * 1.30, 0.66))):
        hw = math.sqrt(max((R - 0.03) ** 2 - (z - R) ** 2, 0)) * w
        P["shell"].append(pc.box(f"s{k}", (2 * hw, D - 0.01, 0.025), (0, 0.005, z), 0.004))
    return P


# ================================================================== MAJLIS
def majlis_corner_capsule(A=2.40, B=2.40, D=0.80, H=0.68, seat_h=0.36):
    """Majlis corner unit: an L of low white upholstered seating with a continuous gloss capsule back
    shell wrapping the corner, on a recessed LED-lit plinth."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zb = 0.07; bk = 0.12
    x0, y1 = -A / 2, B / 2
    L = sbox(x0, y1 - D, A / 2, y1).union(sbox(x0, -B / 2, x0 + D, y1))
    L = _soft(L, 0.10)
    I = sbox(x0 + bk, -9, 9, y1 - bk)
    P["shell"].append(_ext("shell", _soft(L.difference(I), 0.015), zb, H, 0.012))
    seat = L.intersection(I).buffer(-0.004)
    P["fabric"].append(_ext("seat", _soft(seat, 0.04), zb, seat_h, 0.035))
    back = seat.difference(sbox(x0 + bk + 0.15, -9, 9, y1 - bk - 0.15)).intersection(sbox(x0, -B / 2 + 0.30, A / 2 - 0.30, y1))
    P["fabric"].append(_ext("back", _soft(back, 0.03), seat_h - 0.002, H - 0.03, 0.03))
    P["base"].append(_ext("plinth", L.buffer(-0.14), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", L.buffer(-0.15).difference(L.buffer(-0.19)), 0.0, 0.004, 0.0))
    return P


def majlis_armrest_pod(W=0.28, D=0.60, H=0.40):
    """Majlis armrest: a firm upholstered pebble bolster for floor seating with a gloss capsule tray
    set into its top."""
    P = {"fabric": [], "shell": []}
    pl = _rrect(W, D, 0.12)
    P["fabric"].append(_ext("pod", pl, 0.0, H - 0.02, 0.05))
    P["shell"].append(_ext("tray", affinity.rotate(_pill(D * 0.55, W * 0.55), 90, origin=(0, 0)), H - 0.04, H, 0.008))
    return P


def dallah_stand_ring(Dm=0.30, H=0.22):
    """Coffee service stand for the majlis: a polished ring tray on three soft gloss feet holding a
    round gloss tray with a raised rim (for a dallah and cups)."""
    P = {"metal": [], "shell": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("tray", [(0, H - 0.02), (r - 0.01, H - 0.02), (r, H - 0.012), (r, H), (r - 0.006, H), (r - 0.008, H - 0.012), (0, H - 0.012)], 96))
    P["metal"].append(_ring("ring", r * 0.85, 0.008, H - 0.028, 96, 10))
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        x, y = r * 0.85 * math.cos(a), r * 0.85 * math.sin(a)
        P["metal"].append(pc.tube(f"l{k}", [(x, y, H - 0.028), (x * 0.9, y * 0.9, 0.012)], [0.008, 0.010], 10))
        P["shell"].append(pc.sphere(f"f{k}", 0.013, (x * 0.9, y * 0.9, 0.013), 14))
    return P


# ================================================================== LIVING / DINING
def coffee_stepped_rings(Dm=1.00, H=0.38):
    """Coffee table: three concentric gloss ring tiers stepping down from the centre outward, the
    centre highest, each tier with a soft rounded edge."""
    P = {"shell": [], "base": []}
    r = Dm / 2
    for k, (ro, ri, h) in enumerate(((r, r * 0.68, H - 0.10), (r * 0.68, r * 0.36, H - 0.05), (r * 0.36, 0.0, H))):
        sh = Point(0, 0).buffer(ro, quad_segs=64)
        if ri > 0:
            sh = sh.difference(Point(0, 0).buffer(ri + 0.002, quad_segs=64))
        P["shell"].append(_ext(f"t{k}", sh, 0.04 + 0.0005 * k, h, 0.01))
    P["base"].append(pc.cyl("plinth", r * 0.84, 0.042, (0, 0, 0), 96, 0.003))
    return P


def sideboard_stepped_top(W=2.00, D=0.45, H=0.80):
    """Sideboard: a gloss carcass whose top steps down in three levels from one end to the other,
    with push-open doors and a recessed LED plinth."""
    P = {"shell": [], "door": [], "base": [], "light": []}
    zb = 0.08; n = 3; dw = W / n
    for k in range(n):
        h = H - 0.08 * k; x = -W / 2 + dw * (k + 0.5)
        P["shell"].append(pc.box(f"b{k}", (dw - 0.002, D - 0.02, h - zb), (x, 0.01, zb + (h - zb) / 2), 0.01))
        P["door"].append(pc.box(f"d{k}", (dw - 0.012, 0.018, h - zb - 0.03), (x, -D / 2 + 0.008, zb + 0.015 + (h - zb - 0.03) / 2), 0.003))
    P["base"].append(pc.box("plinth", (W - 0.14, D - 0.12, zb), (0, 0.02, zb / 2), 0.002))
    P["light"].append(_ext("led", _rrect(W - 0.16, D - 0.14, 0.02, 0, 0.02).difference(_rrect(W - 0.20, D - 0.18, 0.02, 0, 0.02)), 0.0, 0.004, 0.0))
    return P


def dining_bench_capsule_back(W=1.60, D=0.50, H=0.82, seat_h=0.46):
    """Dining banquette bench: a gloss capsule seat box with a white upholstered seat and a low
    rounded upholstered back on a polished rail, on a recessed plinth."""
    P = {"shell": [], "fabric": [], "metal": [], "base": []}
    zb = 0.08
    P["shell"].append(_ext("box", _pill(W, D - 0.06, 0, -0.03), zb, seat_h - 0.06, 0.012))
    P["fabric"].append(_ext("seat", _pill(W - 0.02, D - 0.08, 0, -0.03), seat_h - 0.062, seat_h, 0.025))
    b, _ = pc.soft_box("back", (W - 0.20, 0.10, 0.26), (0, D / 2 - 0.05, H - 0.13), 0.04, 8, 0.012, 0.0, False); P["fabric"].append(b)
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"st{s}", [(s * (W / 2 - 0.25), D / 2 - 0.05, seat_h - 0.07), (s * (W / 2 - 0.25), D / 2 - 0.05, H - 0.20)], [0.012] * 2, 12))
    P["base"].append(_ext("plinth", _pill(W - 0.16, D - 0.20, 0, -0.03), 0.0, zb + 0.002, 0.003))
    return P


# ================================================================== LIGHTING
def pendant_stepped_discs(Dm=0.55, drop=0.9):
    """Pendant: three gloss discs of falling size stacked with fine glowing LED gaps between them,
    hung on one cable."""
    P = {"shell": [], "glass": [], "metal": []}
    r = Dm / 2; z = 0.0
    for k, f in enumerate((1.0, 0.74, 0.48)):
        P["shell"].append(pc.cyl(f"d{k}", r * f, 0.03, (0, 0, z), 96, 0.008))
        z += 0.03
        if k < 2:
            P["glass"].append(pc.cyl(f"g{k}", r * f * 0.70, 0.012, (0, 0, z), 64, 0.0)); z += 0.012
    top = z + drop
    P["metal"].append(_cable("c", 0, 0, z, top - 0.02, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return P


def ceiling_ring_cluster(Dm=0.90):
    """Flush ceiling light: three overlapping opal LED rings of different sizes in a slim polished
    frame plate; z = 0 at its underside."""
    P = {"glass": [], "metal": []}
    R = Dm / 2
    for k, (r, x, y) in enumerate(((R * 0.55, -R * 0.20, R * 0.10), (R * 0.42, R * 0.32, -R * 0.12), (R * 0.30, R * 0.05, R * 0.42))):
        o = _ring(f"r{k}", r, 0.012, 0.012 + 0.0001 * k, 128, 12); _move([o], (x, y, 0)); P["glass"].append(o)
        P["metal"].append(pc.cyl(f"st{k}", 0.008, 0.06, (x + r, y, 0.02), 12, 0.0))
    P["metal"].append(pc.cyl("plate", R * 0.30, 0.012, (0, 0, 0.068), 64, 0.003))
    return _ground(P)


def floor_lamp_stepped_column(H=1.50):
    """Floor lamp: a column of stacked gloss cylinders of falling diameter with glowing opal LED rings
    between them, on a polished disc base."""
    P = {"shell": [], "glass": [], "metal": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (0.17, 0), (0.173, 0.008), (0.168, 0.022), (0, 0.022)], 64))
    n = 5; z = 0.022; seg = (H - 0.022 - 0.012 * (n - 1)) / n
    for k in range(n):
        r = 0.06 - 0.006 * k
        P["shell"].append(pc.cyl(f"c{k}", r, seg, (0, 0, z), 48, 0.006)); z += seg
        if k < n - 1:
            P["glass"].append(pc.cyl(f"g{k}", r - 0.006, 0.012, (0, 0, z), 48, 0.0)); z += 0.012
    return P


def wall_light_stepped_bar(W=0.60):
    """Wall light: a horizontal gloss bar stepped in three depths with opal LED lines glowing
    between the steps; underside at z = 0."""
    P = {"shell": [], "glass": []}
    for k in range(3):
        w = W * (1 - 0.18 * k)
        P["shell"].append(pc.box(f"b{k}", (w, 0.03, 0.06), (0, -0.015 - 0.032 * k, 0.03), 0.006))
        if k < 2:
            P["glass"].append(pc.box(f"g{k}", (w * 0.90, 0.004, 0.05), (0, -0.031 - 0.032 * k, 0.03), 0.0))
    return P


# ================================================================== BATH / DECOR
def towel_ladder_rings(W=0.50, H=1.70):
    """Towel ladder: two polished side rails with four gloss ring rungs that tilt against the wall."""
    P = {"metal": [], "shell": []}
    lean = 0.26
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"r{s}", [(s * W / 2, -lean, 0.012), (s * W / 2, 0.0, H - 0.012)], [0.012] * 2, 12))
    for k in range(4):
        u = 0.25 + 0.20 * k; z = 0.012 + (H - 0.024) * u; y = -lean * (1 - u)
        P["shell"].append(pc.tube(f"g{k}", [(-W / 2, y, z), (W / 2, y, z)], [0.016] * 2, 14))
    return _ground(P)


def bath_stool_capsule(W=0.40, D=0.28, H=0.45):
    """Bathroom stool: a gloss capsule seat top on a single fluted gloss column with a soft round
    foot."""
    P = {"shell": []}
    P["shell"].append(_ext("top", _pill(W, D), H - 0.04, H, 0.012))
    col = Point(0, 0).buffer(0.06, quad_segs=32)
    for k in range(10):
        a = 2 * math.pi * k / 10
        col = col.difference(Point(0.064 * math.cos(a), 0.064 * math.sin(a)).buffer(0.012, quad_segs=12))
    P["shell"].append(_ext("col", col, 0.03, H - 0.039, 0.003))
    P["shell"].append(pc.cyl("foot", 0.14, 0.031, (0, 0, 0), 64, 0.008))
    return P


def sculpture_stepped_orb(Dm=0.30):
    """Sculpture: a gloss sphere cut into five horizontal slices that are each turned slightly,
    leaving a stepped spiral silhouette, on a slim plinth."""
    P = {"shell": [], "metal": []}
    R = Dm / 2; zc = R + 0.03; n = 5; dz = 2 * R / n
    for k in range(n):
        z0 = zc - R + k * dz; z1 = z0 + dz - 0.003
        prof = [(0, z0)] + [(math.sqrt(max(R * R - (z - zc) ** 2, 1e-6)), z) for z in np.linspace(z0, z1, 6)] + [(0, z1)]
        o = pc.lathe(f"s{k}", prof, 64); _move([o], (0.012 * math.cos(k * 1.2), 0.012 * math.sin(k * 1.2), 0)); P["shell"].append(o)
    P["metal"].append(pc.cyl("plinth", 0.07, 0.03 + 0.002, (0, 0, 0), 48, 0.004))
    return P


def rug_stepped_frames(W=2.40, D=1.70):
    """Rug: a rounded field with three nested rounded frames stepping toward one corner, in second
    tones."""
    o = _rrect(W, D, 0.20)
    regs = []
    for k, (f, key) in enumerate(((0.80, "accent"), (0.58, "accent2"), (0.36, "accent"))):
        w, d = W * f, D * f; x, y = (W - w) / 2 * 0.6, -(D - d) / 2 * 0.6
        fr = _rrect(w, d, 0.16 * f, x, y)
        regs.append((key, fr.difference(fr.buffer(-0.035)), True))
    return _quad(_rug(o, regs), W, D)
