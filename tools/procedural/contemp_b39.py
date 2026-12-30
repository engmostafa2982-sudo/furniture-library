"""Batch 39: contemporary, second set (living, dining, entrance, bathroom, home office).
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill, _sector, _ribs
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _rrect(w, d, r, cx=0.0, cy=0.0):
    return sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2).buffer(-r, quad_segs=12).buffer(r, quad_segs=12)


def _oval(w, d, cx=0.0, cy=0.0):
    return affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=64), w / 2, d / 2), cx, cy)


def _squircle(w, d, n=4.0, k=96):
    t = np.linspace(0, 2 * math.pi, k, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    return Polygon(np.c_[w / 2 * np.sign(c) * np.abs(c) ** (2 / n), d / 2 * np.sign(s) * np.abs(s) ** (2 / n)])


# ================================================================== SEATING
def lounge_curved_oak(W=0.74, D=0.80, H=0.72, seat_h=0.38):
    """Lounge chair: two solid oak side frames each bent in one continuous curve from front foot
    up into an arm, a deep upholstered seat and a tilted back cushion slung between them."""
    P = {"wood": [], "fabric": []}
    t = 0.035
    for s in (-1, 1):
        x = s * (W / 2 - t / 2)
        path = [(-D / 2 + 0.02, 0.0), (-D / 2 + 0.03, 0.30), (-D / 2 + 0.08, 0.55), (-D / 2 + 0.20, 0.60), (0.10, 0.58), (D / 2 - 0.10, 0.50), (D / 2 - 0.06, 0.25), (D / 2 - 0.05, 0.0)]
        ln = LineString(path).buffer(0.028, cap_style=2, join_style=1, quad_segs=8)
        sh = ln.intersection(sbox(-D, 0.0, D, H)).buffer(-0.004).buffer(0.004)
        g = pc.extrude(f"side{s}", Polygon([(z, y) for y, z in sh.exterior.coords]) if False else sh, t, "YZ" if False else "XZ", 0.0, 0.003)
        _rot([g], "z", 90); _move([g], (x, 0, 0)); P["wood"].append(g)
    P["wood"].append(pc.box("rail_f", (W - 2 * t - 0.002, 0.04, 0.05), (0, -D / 2 + 0.10, seat_h - 0.16), 0.003))
    P["wood"].append(pc.box("rail_b", (W - 2 * t - 0.002, 0.04, 0.05), (0, D / 2 - 0.14, seat_h - 0.16), 0.003))
    c, ws = pc.soft_box("seat", (W - 2 * t - 0.01, D - 0.18, 0.15), (0, -0.03, seat_h - 0.075), 0.04, 7, 0.02, 0.008)
    P["fabric"] += [c] + ws
    b, wb = pc.soft_box("back", (W - 2 * t - 0.02, 0.16, 0.40), (0, 0, 0), 0.045, 7, 0.025, 0.01)
    for o in [b] + wb:
        o.rotation_euler = (math.radians(-16), 0, 0); o.location = (0, D / 2 - 0.16, seat_h + 0.17); pc.apply_tf(o)
    P["fabric"] += [b] + wb
    return P


def sofa_bench_curved_back(W=2.20, D=0.92, H=0.74, seat_h=0.42):
    """Sofa: a squircle-plan upholstered base and seat with a low back whose top edge sweeps down
    in one curve into the arms; on a recessed plinth."""
    P = {"fabric": [], "cushion": [], "base": []}
    pl = _squircle(W, D, 5.0)
    P["base"].append(_ext("plinth", pl.buffer(-0.07), 0, 0.07, 0.003))
    P["fabric"].append(_ext("deck", pl, 0.07, seat_h - 0.13, 0.03))
    back = pl.difference(pl.buffer(-0.20)).difference(sbox(-W, -D, W, -D / 2 + 0.25))
    b = _ext("back", _soft(back, 0.03), 0.07, H, 0.05)
    co = np.array([v.co[:] for v in b.data.vertices]); top = co[:, 2] > seat_h
    k = np.clip((co[:, 1] + D / 2 - 0.25) / (D - 0.25), 0, 1) ** 0.7
    co[top, 2] = seat_h + (co[top, 2] - seat_h) * (0.55 + 0.45 * k[top])
    b.data.vertices.foreach_set("co", co.ravel()); b.data.update(); P["fabric"].append(b)
    P["cushion"].append(_ext("seat", _soft(_rrect(W - 0.42, D - 0.21, 0.06, 0, -0.105).intersection(pl.buffer(-0.012)), 0.05), seat_h - 0.13 + 0.001, seat_h, 0.04))
    return P


def dining_bench_rounded(W=1.60, D=0.38, H=0.46):
    """Dining bench: a pill-shaped solid seat on two rounded panel legs set in from the ends."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _pill(W, D), H - 0.04, H, 0.006))
    for s in (-1, 1):
        P["base"].append(_ext(f"leg{s}", _rrect(0.05, D * 0.75, 0.02, s * (W / 2 - 0.22), 0), 0, H - 0.041, 0.003))
    return P


def chair_soft_shell(W=0.54, D=0.56, H=0.80, seat_h=0.47):
    """Dining chair: one moulded upholstered shell (seat, rounded back and short arms in one
    soft form) on four slim tapered oak legs."""
    P = {"fabric": [], "wood": []}
    zs = seat_h - 0.07
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.07), sy * (D / 2 - 0.08)
            P["wood"].append(pc.tube(f"leg{sx}{sy}", [(x * 1.12, y * 1.1, 0), (x, y, zs + 0.01)], [0.012, 0.017], 16))
    seat = _squircle(W, D - 0.02, 3.2)
    P["fabric"].append(_ext("seat", seat, zs, seat_h, 0.03))
    R = W / 2 - 0.01
    arc = [(R * math.cos(a), 0.02 + (D / 2 - 0.04) * math.sin(a)) for a in np.linspace(math.radians(-10), math.radians(190), 40)]
    b = _ext("back", LineString(arc).buffer(0.04, cap_style=1, quad_segs=8), seat_h - 0.005, H, 0.03)
    co = np.array([v.co[:] for v in b.data.vertices]); top = co[:, 2] > seat_h + 0.05
    k = np.clip((co[:, 1] + 0.02) / (D / 2), 0, 1)
    co[top, 2] = seat_h + (co[top, 2] - seat_h) * (0.45 + 0.55 * k[top])
    b.data.vertices.foreach_set("co", co.ravel()); b.data.update(); P["fabric"].append(b)
    return P


# ================================================================== TABLES
def dining_pill_two_pedestal(W=2.20, D=1.00, H=0.75):
    """Dining table: a pill-shaped (racetrack) top on two oval pedestals set in from the ends."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _pill(W, D), H - 0.035, H, 0.004))
    for s in (-1, 1):
        x = s * (W / 2 - 0.45)
        P["base"].append(_ext(f"ped{s}", _oval(0.30, 0.20, x, 0), 0.03, H - 0.036, 0.004))
        P["base"].append(_ext(f"foot{s}", _oval(0.46, 0.34, x, 0), 0.0, 0.03, 0.006))
    return P


def coffee_cloud(W=1.20, D=0.80, H=0.34, seed=4):
    """Coffee table: a soft cloud-outline top resting on a smaller solid rounded block base of
    the same outline, set back to cast a shadow line."""
    P = {"top": [], "base": []}
    rng = np.random.default_rng(seed)
    pts = [(W / 2 * (0.75 + 0.18 * rng.random()) * math.cos(a), D / 2 * (0.75 + 0.18 * rng.random()) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
    shp = Polygon(pts).buffer(min(W, D) * 0.16, quad_segs=24)
    sx, sy = W / (shp.bounds[2] - shp.bounds[0]), D / (shp.bounds[3] - shp.bounds[1])
    shp = affinity.scale(shp, sx, sy, origin=(0, 0)); shp = _soft(shp, 0.04)
    P["top"].append(_ext("top", shp, H - 0.04, H, 0.01))
    P["base"].append(_ext("base", shp.buffer(-0.10), 0, H - 0.041, 0.01))
    return P


def side_pill_stack(W=0.50, D=0.36, H=0.50):
    """Side table: two stacked pill-shaped solid blocks of different size, the upper offset."""
    P = {"body": []}
    P["body"].append(_ext("low", _pill(W, D), 0, H * 0.55, 0.01))
    P["body"].append(_ext("up", _pill(W * 0.80, D * 0.85, W * 0.06, 0.01), H * 0.55, H, 0.01))
    return P


def side_drum_tray(Dm=0.45, H=0.52):
    """Side table: a slim cylindrical upholstered drum with a removable round wooden tray top
    with a raised lip."""
    P = {"fabric": [], "wood": []}
    R = Dm / 2
    P["fabric"].append(pc.cyl("drum", R - 0.01, H - 0.03, (0, 0, 0), 96, 0.012))
    P["wood"].append(pc.lathe("tray", [(0, H - 0.03), (R, H - 0.03), (R, H), (R - 0.012, H), (R - 0.014, H - 0.018), (0, H - 0.018)], 96))
    return P


def desk_curved_return(W=1.50, D=0.70, H=0.75):
    """Desk: a top whose right end curves back into a short rounded return, on a solid curved
    panel at that end and a slim round leg at the other."""
    P = {"top": [], "base": []}
    shp = _rrect(W, D * 0.62, 0.05, 0, D * 0.19).union(Point(W / 2 - D / 2, 0).buffer(D / 2, quad_segs=32)).intersection(sbox(-W / 2, -D / 2, W / 2, D / 2))
    shp = _soft(shp, 0.03)
    P["top"].append(_ext("top", shp, H - 0.03, H, 0.004))
    arc = Point(W / 2 - D / 2, 0).buffer(D / 2 - 0.02, quad_segs=32).difference(Point(W / 2 - D / 2, 0).buffer(D / 2 - 0.05, quad_segs=32)).intersection(sbox(W / 2 - D / 2, -D, W, D))
    P["base"].append(_ext("panel", arc, 0, H - 0.031, 0.003))
    P["base"].append(pc.cyl("leg", 0.025, H - 0.031, (-W / 2 + 0.12, D * 0.19, 0), 32, 0.002))
    return P


# ================================================================== STORAGE / ENTRANCE / BATH
def wardrobe_rounded(W=1.60, D=0.60, H=2.20, n=3, plinth=0.07):
    """Wardrobe: a tall case with fully rounded vertical front corners, flush doors with vertical
    shadow gaps and a recessed finger pull, on a recessed plinth."""
    P = {"body": [], "base": []}
    pl = sbox(-W / 2, -D / 2, W / 2, D / 2).difference(sbox(-W, -D, -W / 2 + 0.12, -D / 2 + 0.12)).difference(sbox(W / 2 - 0.12, -D, W, -D / 2 + 0.12))
    pl = pl.union(Point(-W / 2 + 0.12, -D / 2 + 0.12).buffer(0.12, quad_segs=16)).union(Point(W / 2 - 0.12, -D / 2 + 0.12).buffer(0.12, quad_segs=16))
    P["base"].append(_ext("plinth", _rrect(W - 0.10, D - 0.08, 0.06, 0, 0.02), 0, plinth + 0.002, 0.002))
    b = _ext("body", pl, plinth, H, 0.004)
    for k in range(1, n):
        x = -W / 2 + 0.12 + k * (W - 0.24) / n
        _cut(b, pc.box(f"g{k}", (0.006, 0.03, H - plinth - 0.04), (x, -D / 2, plinth + (H - plinth) / 2), 0.0))
        _cut(b, pc.box(f"p{k}", (0.03, 0.03, 0.36), (x, -D / 2, 1.05), 0.0))
    P["body"].append(b)
    return P


def shoe_bench_rounded(W=1.00, D=0.36, H=0.48):
    """Entrance shoe bench: a rounded-end solid box with an open shoe shelf below and an
    upholstered pad on top."""
    P = {"wood": [], "fabric": []}
    pl = _pill(W, D)
    b = _ext("box", pl, 0, H - 0.05, 0.004)
    _cut(b, pc.box("open", (W - D - 0.02, D, H - 0.05 - 0.08), (0, -0.03, (H - 0.05) / 2), 0.0)); P["wood"].append(b)
    P["wood"].append(pc.box("shelf", (W - D - 0.021, D - 0.05, 0.018), (0, -0.0, (H - 0.05) / 2), 0.0))
    P["fabric"].append(_ext("pad", pl.buffer(-0.01), H - 0.05, H, 0.02))
    return P


def coat_stand_round(H=1.75, R=0.20):
    """Coat stand: a single round oak pole on a heavy round base, with five round-ended pegs
    radiating near the top."""
    P = {"wood": [], "base": []}
    P["base"].append(pc.cyl("base", R, 0.03, (0, 0, 0), 64, 0.008))
    P["wood"].append(pc.cyl("pole", 0.02, H - 0.03, (0, 0, 0.03), 32, 0.006))
    for k in range(5):
        a = 2 * math.pi * k / 5; z = H - 0.12 - (k % 2) * 0.12
        P["wood"].append(pc.tube(f"peg{k}", [(0.015 * math.cos(a), 0.015 * math.sin(a), z), (0.12 * math.cos(a), 0.12 * math.sin(a), z + 0.04)], [0.011, 0.011], 16))
    return P


def vanity_pill_front(W=1.00, D=0.48, H=0.50, top_t=0.03):
    """Wall-hung vanity: a box with rounded front corners and two drawers with a top shadow-gap
    pull, a stone top; z = 0 at the underside."""
    P = {"body": [], "top": []}
    pl = _rrect(W, D, 0.10)
    b = _ext("body", pl, 0, H - top_t, 0.004)
    _cut(b, pc.box("g", (W - 0.20, 0.03, 0.012), (0, -D / 2, (H - top_t) / 2), 0.0))
    _cut(b, pc.box("g2", (W - 0.20, 0.03, 0.012), (0, -D / 2, H - top_t - 0.006), 0.0)); P["body"].append(b)
    P["top"].append(_ext("top", pl.buffer(0.004), H - top_t, H, 0.003))
    return P


def mirror_soft_rect_led(W=0.70, H=0.90, r=0.16, t=0.03):
    """Bathroom mirror: a soft rounded rectangle on a recessed back box with an LED halo glow
    strip behind it."""
    P = {"glass": [], "body": [], "led": []}
    shp = _rrect(W, H, r, 0, H / 2)
    P["glass"].append(pc.extrude("glass", shp, 0.006, "XZ", -t / 2 + 0.003))
    P["body"].append(pc.extrude("box", shp.buffer(-0.04), t - 0.006 - 0.001, "XZ", (t - 0.006) / 2 - t / 2 + 0.006 + 0.0005))
    P["led"].append(pc.extrude("led", shp.buffer(-0.035).difference(shp.buffer(-0.04)), 0.004, "XZ", t / 2 - 0.006))
    return P


def stool_soft_cube(S=0.40, H=0.44):
    """Bath or bedroom stool: a squircle-plan solid block with a softly domed seat."""
    P = {"body": []}
    P["body"].append(_ext("b", _squircle(S, S, 4.5), 0, H, 0.03))
    return P


# ================================================================== LIGHTING / DECOR
def pendant_pleated_globe(Dm=0.45, drop=0.9):
    """Pendant: a round pleated paper or fabric globe on a slim brass cord fitting."""
    P = {"shade": [], "base": [], "metal": [], "bulb": []}
    R = Dm / 2
    prof = [(R * 0.18, 2 * R * 0.98)] + [(R * math.sin(math.radians(a)), R - R * math.cos(math.radians(a)) * -1 + 0) for a in ()]
    prof = [(max(0.03, R * math.sin(math.radians(a))), R + R * math.cos(math.radians(a))) for a in np.linspace(12, 168, 40)]
    sh = pc.lathe("globe", prof, 128, smooth_angle=60); _ribs(sh, 40, 0.035); P["shade"].append(sh)
    P["metal"].append(pc.cyl("fit", 0.035, 0.04, (0, 0, 2 * R - 0.02), 32, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, R), 24))
    P["base"].append(_cable("cord", 0, 0, 2 * R + 0.02, 2 * R + drop - 0.025, 0.003))
    P["base"].append(_canopy("canopy", 2 * R + drop, 0.05, 0.025))
    return P


def sconce_half_dome(R=0.12):
    """Wall light: a half-dome shade of plaster or metal against the wall, open at the bottom
    for a soft downward wash; z = 0 at its underside."""
    P = {"shade": [], "glass": []}
    prof = [((R) * math.cos(math.radians(a)), (R) * math.sin(math.radians(a))) for a in np.linspace(0, 90, 18)]
    inner = [((R - 0.006) * math.cos(math.radians(a)), (R - 0.006) * math.sin(math.radians(a))) for a in np.linspace(90, 0, 18)]
    sh = pc.lathe("dome", prof[:-1] + [(0.0, R)] + [(0.0, R - 0.006)] + inner[1:] + [prof[0]], 64, smooth_angle=50)
    _cut(sh, pc.box("cutback", (3 * R, 2 * R, 3 * R), (0, R, R), 0.0)); P["shade"].append(sh)
    P["glass"].append(pc.box("plate", (2 * R - 0.02, 0.006, 0.004), (0, -0.003, 0.012), 0.0))
    return P


def floor_lamp_dome_tripod(H=1.50):
    """Floor lamp: an oak tripod with gently splayed legs carrying a wide pleated fabric dome
    shade."""
    P = {"wood": [], "shade": [], "metal": []}
    top = H - 0.30
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        P["wood"].append(pc.tube(f"leg{k}", [(0.22 * math.cos(a), 0.22 * math.sin(a), 0), (0.03 * math.cos(a), 0.03 * math.sin(a), top)], [0.012, 0.014], 16))
    P["metal"].append(pc.cyl("hub", 0.035, 0.05, (0, 0, top - 0.02), 32, 0.003))
    sh = pc.lathe("shade", [(0.26, H - 0.30), (0.20, H - 0.10), (0.08, H), (0.075, H), (0.195, H - 0.105), (0.255, H - 0.30)], 128, smooth_angle=60)
    _ribs(sh, 56, 0.02); P["shade"].append(sh)
    return P


def mirror_arch_floor_soft(W=0.70, H=1.70, t=0.035, f=0.05):
    """Floor mirror: a tall arch-topped mirror in a thick rounded-section frame, leaning."""
    P = {"frame": [], "glass": []}
    shp = sbox(-W / 2, 0, W / 2, H - W / 2).union(Point(0, H - W / 2).buffer(W / 2, quad_segs=48))
    P["frame"].append(pc.extrude("frame", shp.difference(shp.buffer(-f)), t, "XZ", 0.0, 0.012))
    P["glass"].append(pc.extrude("glass", shp.buffer(-f + 0.002), 0.005, "XZ", -t / 2 + 0.008))
    return P


def bowl_wide_footed(Dm=0.42, H=0.14):
    """Decor bowl: a wide shallow bowl on a short solid foot, in ceramic or travertine."""
    P = {"bowl": []}
    R = Dm / 2
    P["bowl"].append(pc.lathe("b", [(0, 0), (R * 0.32, 0), (R * 0.32, 0.03), (R * 0.75, 0.07), (R, H - 0.006), (R - 0.008, H), (R - 0.014, H - 0.006), (R * 0.72, 0.08), (R * 0.3, 0.05), (0, 0.05)], 128, smooth_angle=40))
    return P


def cushions_round_soft(n=2):
    """Cushion pair: two round soft cushions with a piped edge, leaning against each other."""
    P = {"fabric": []}
    for k in range(n):
        o = pc.lathe(f"c{k}", [(0, 0.0), (0.18, 0.004), (0.215, 0.035), (0.22, 0.06), (0.215, 0.085), (0.18, 0.116), (0, 0.12)], 64, smooth_angle=60)
        _rot([o], "x", 78); _rot([o], "z", (-14 if k else 12)); _move([o], (-0.12 + k * 0.26, 0.04 - k * 0.05, 0.225)); P["fabric"].append(o)
    return P
