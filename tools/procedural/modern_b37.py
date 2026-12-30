"""Batch 37: modern dining and coffee tables, storage, entrance and bathroom pieces, lighting and
accessories. Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
import proc_common as pc
from warm_living import _ext, _soft, _ribs
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _bar(name, a, b, r):
    return pc.tube(name, [a, b], [r, r], 16)


def _sq(name, s, z0, z1, x, y):
    return pc.box(name, (s, s, z1 - z0), (x, y, (z0 + z1) / 2), 0.001)


# ================================================================== TABLES
def table_fluted_drum(Dm=1.30, H=0.75, base_d=0.55):
    """Round dining table: a thick top on a single fluted drum base with a recessed foot."""
    P = {"top": [], "base": []}
    R = Dm / 2; br = base_d / 2
    P["top"].append(pc.cyl("top", R, 0.04, (0, 0, H - 0.04), 128, 0.004))
    prof = [(0.0, 0.03)] + [(br, 0.03 + k * (H - 0.10) / 40) for k in range(41)] + [(0.0, H - 0.07)]
    d = pc.lathe("drum", prof, 192, smooth_angle=60); _ribs(d, 36, 0.035, 0.05, H - 0.09, 0.02); P["base"].append(d)
    P["base"].append(pc.cyl("foot", br - 0.04, 0.03, (0, 0, 0), 96, 0.002))
    P["base"].append(pc.cyl("cap", br - 0.04, 0.0302, (0, 0, H - 0.0701), 96, 0.0))
    return P


def table_slab_legs(W=2.00, D=0.95, H=0.75, t=0.06):
    """Dining table: a top resting on two thick solid slab legs set in from the ends, joined under
    the top by a slim recessed rail."""
    P = {"top": [], "base": []}
    P["top"].append(pc.box("top", (W, D, 0.04), (0, 0, H - 0.02), 0.003))
    for s in (-1, 1):
        P["base"].append(pc.box(f"slab{s}", (t, D * 0.72, H - 0.04), (s * (W / 2 - 0.30), 0, (H - 0.04) / 2), 0.003))
    P["base"].append(pc.box("rail", (W - 0.60 - t - 0.002, 0.05, 0.06), (0, 0, H - 0.04 - 0.031), 0.002))
    return P


def coffee_drum_stone(Dm=0.90, H=0.36):
    """Round coffee table: a solid low stone drum with a recessed shadow-gap foot and a slightly
    domed top edge."""
    P = {"stone": [], "base": []}
    R = Dm / 2
    P["stone"].append(pc.lathe("drum", [(0, 0.04), (R, 0.04), (R, H - 0.012), (R - 0.012, H), (0, H)], 128, smooth_angle=40))
    P["base"].append(pc.cyl("foot", R - 0.05, 0.0402, (0, 0, -0.0001), 96, 0.0))
    return P


def side_glass_cube(S=0.42, H=0.45, t=0.012):
    """Side table: a cube of thick clear glass panels bonded at the edges (open at the back), with a
    stone tray resting inside on the lower panel."""
    P = {"glass": [], "stone": []}
    P["glass"].append(pc.box("top", (S, S, t), (0, 0, H - t / 2), 0.001))
    P["glass"].append(pc.box("bot", (S, S, t), (0, 0, t / 2), 0.001))
    for sx in (-1, 1):
        P["glass"].append(pc.box(f"side{sx}", (t, S, H - 2 * t - 0.001), (sx * (S / 2 - t / 2), 0, H / 2), 0.001))
    P["stone"].append(pc.box("tray", (S * 0.6, S * 0.6, 0.03), (0, 0, t + 0.0151), 0.003))
    return P


# ================================================================== STORAGE / ENTRANCE / BATH
def lateral_file_cabinet(W=0.90, D=0.45, H=0.72, n=2):
    """Lateral filing cabinet: a low steel case with two wide drawers for hanging files, recessed
    pulls and a lockable top drawer; serves as a desk-side credenza."""
    P = {"body": [], "metal": []}
    b = pc.box("case", (W, D, H), (0, 0, H / 2), 0.003); P["body"].append(b)
    dh = (H - 0.06) / n
    for k in range(n):
        z = 0.03 + dh / 2 + k * dh
        _cut(b, pc.box(f"gap{k}", (W - 0.02, 0.006, 0.004), (0, -D / 2, z + dh / 2), 0.0))
        P["metal"].append(pc.box(f"pull{k}", (W * 0.4, 0.016, 0.016), (0, -D / 2 - 0.008, z + dh / 2 - 0.04), 0.002))
    P["metal"].append(pc.cyl("lock", 0.008, 0.006, (0, 0, 0), 24, 0.0)); _rot([P["metal"][-1]], "x", 90); _move([P["metal"][-1]], (W / 2 - 0.06, -D / 2 - 0.003, H - 0.06))
    return P


def shoe_cabinet_flip(W=0.80, D=0.24, H=1.10, n=3):
    """Slim shoe cabinet: three tilt-out flaps with a shadow-gap pull along the top of each, on a
    recessed plinth; 24 cm deep for a narrow hall."""
    P = {"body": [], "base": []}
    z0 = 0.06
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.04, z0), (0, 0.01, z0 / 2), 0.0))
    b = pc.box("case", (W, D, H - z0), (0, 0, z0 + (H - z0) / 2), 0.002); P["body"].append(b)
    fh = (H - z0) / n
    for k in range(n):
        z = z0 + (k + 1) * fh
        _cut(b, pc.box(f"g{k}", (W + 0.01, 0.01, 0.012), (0, -D / 2, z - 0.006 - (0.0 if k < n - 1 else 0.02)), 0.0))
    return P


def hall_stand(W=1.00, D=0.38, H=1.80):
    """Hall stand: a slim black steel frame combining a bench seat with a shelf under it and a row of
    coat hooks on a top rail, all in one piece."""
    P = {"metal": [], "wood": []}
    b = 0.02
    for sx in (-1, 1):
        x = sx * (W / 2 - b / 2)
        P["metal"].append(_sq(f"bf{sx}", b, 0, 0.45, x, -D / 2 + b / 2))
        P["metal"].append(_sq(f"bb{sx}", b, 0, H, x, D / 2 - b / 2))
        P["metal"].append(pc.box(f"sr{sx}", (b, D - 2 * b - 0.001, b), (x, 0, 0.43), 0.001))
    P["metal"].append(pc.box("top", (W - 2 * b - 0.001, b, b), (0, D / 2 - b / 2, H - b / 2), 0.001))
    P["wood"].append(pc.box("seat", (W - 2 * b - 0.002, D - 2 * b - 0.002, 0.03), (0, 0, 0.455), 0.002))
    P["wood"].append(pc.box("shelf", (W - 2 * b - 0.002, D - 2 * b - 0.002, 0.02), (0, 0, 0.12), 0.002))
    P["wood"].append(pc.box("back", (W - 2 * b - 0.002, 0.015, 0.30), (0, D / 2 - b / 2, H - 0.20), 0.002))
    for k in range(5):
        x = -W / 2 + 0.12 + k * (W - 0.24) / 4
        P["metal"].append(pc.tube(f"hk{k}", [(x, D / 2 - b - 0.008, H - 0.12), (x, D / 2 - b - 0.06, H - 0.14), (x, D / 2 - b - 0.07, H - 0.10)], [0.005] * 3, 10))
    return P


def towel_radiator(W=0.50, H=1.20, n=10):
    """Towel radiator: a wall-mounted ladder of flat horizontal bars between two round side tubes,
    electric; stands 10 cm off the floor in use (z = 0 at the lowest point)."""
    P = {"metal": []}
    for sx in (-1, 1):
        P["metal"].append(pc.cyl(f"side{sx}", 0.0125, H, (sx * W / 2, 0, 0), 24, 0.002))
    for k in range(n):
        z = 0.05 + k * (H - 0.10) / (n - 1)
        P["metal"].append(pc.box(f"bar{k}", (W - 0.026, 0.012, 0.03), (0, 0, z), 0.003))
    for sx in (-1, 1):
        for z in (0.15, H - 0.15):
            P["metal"].append(pc.cyl(f"br{sx}{z:.2f}", 0.008, 0.06, (0, 0, 0), 16, 0.0)); _rot([P["metal"][-1]], "x", -90); _move([P["metal"][-1]], (sx * W / 2, 0.0125, z))
    return P


def bath_open_wall_cabinet(W=0.60, D=0.18, H=0.70):
    """Bathroom wall cabinet: a box with one mirrored door on the left half and open shelves on
    the right; z = 0 at its underside."""
    P = {"body": [], "glass": []}
    b = pc.box("case", (W, D, H), (0, 0, H / 2), 0.002)
    _cut(b, pc.box("open", (W / 2 - 0.03, D, H - 0.04), (W / 4 - 0.0, -0.02, H / 2), 0.0)); P["body"].append(b)
    P["body"].append(pc.box("shelf", (W / 2 - 0.031, D - 0.04, 0.015), (W / 4, -0.0, H / 2), 0.001))
    P["glass"].append(pc.box("door", (W / 2 - 0.004, 0.006, H - 0.004), (-W / 4, -D / 2 - 0.003, H / 2), 0.001))
    return P


def wall_cube_shelves(W=0.90, H=0.60, s=0.28, D=0.20):
    """Wall shelves: three open square boxes hung in an offset diagonal arrangement."""
    P = {"wood": []}
    pos = ((-W / 2 + s / 2, s / 2), (0.0, H / 2), (W / 2 - s / 2, H - s / 2))
    for k, (x, z) in enumerate(pos):
        bx = pc.box(f"b{k}", (s, D, s), (x, 0, z), 0.002)
        _cut(bx, pc.box(f"i{k}", (s - 0.036, D, s - 0.036), (x, -0.018, z), 0.0)); P["wood"].append(bx)
    return P


# ================================================================== LIGHTING / ACCESSORIES
def ceiling_globe_cluster(W=0.60, n=3, drop=0.18):
    """Ceiling light: a slim round canopy plate with three short rods each ending in an opal glass
    globe at a different height; z = 0 at the lowest globe."""
    P = {"metal": [], "glass": []}
    Hc = drop + 0.20
    P["metal"].append(pc.cyl("plate", W / 2 * 0.45, 0.02, (0, 0, Hc - 0.02), 64, 0.003))
    for k in range(n):
        a = math.radians(90 + 120 * k); r = W / 2 * 0.55
        x, y = r * math.cos(a), r * math.sin(a)
        R = 0.09 - 0.012 * k; zc = R + k * 0.05
        P["metal"].append(pc.tube(f"rod{k}", [(x * 0.5, y * 0.5, Hc - 0.02), (x, y, zc + R)], [0.004, 0.004], 10))
        P["glass"].append(pc.sphere(f"g{k}", R, (x, y, zc), 48))
    return P


def pendant_cone_concrete(Dm=0.30, H=0.34, drop=0.90):
    """Pendant: a tall narrow cone shade of cast concrete with a white inside, on a fabric cord."""
    P = {"shade": [], "inner": [], "base": [], "bulb": []}
    R = Dm / 2
    P["shade"].append(pc.lathe("cone", [(0.03, H), (R, 0.0), (R - 0.008, 0.0), (0.024, H - 0.012), (0.024, H)], 96))
    P["inner"].append(pc.lathe("inner", [(R - 0.0081, 0.0005), (0.0241, H - 0.0121), (0.022, H - 0.014), (R - 0.0101, 0.0005)], 96))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, H * 0.35), 24))
    P["base"].append(_cable("cord", 0, 0, H, H + drop - 0.025, 0.003))
    P["base"].append(_canopy("canopy", H + drop, 0.05, 0.025))
    return P


def wall_half_moon(W=0.30, H=0.15, D=0.10):
    """Wall light: a half-moon shade of spun metal against a flat plate, washing light up and down
    the wall; z = 0 at its underside."""
    P = {"metal": [], "glass": []}
    shp = Point(0, 0).buffer(W / 2, quad_segs=48).intersection(sbox(-W, 0, W, W))
    sh = pc.extrude("shade", shp, D, "XZ", -D / 2); _move([sh], (0, 0, 0)); _cut(sh, pc.extrude("in", shp.buffer(-0.004), D, "XZ", -D / 2 - 0.004))
    P["metal"].append(sh)
    P["metal"].append(pc.box("plate", (W, 0.008, 0.004), (0, -0.004, 0.002), 0.0))
    P["glass"].append(pc.box("diff", (W - 0.01, D - 0.01, 0.003), (0, -D / 2, 0.006), 0.0))
    return P


def table_lamp_tube(H=0.45):
    """Table lamp: a vertical opal glass tube held in a slim metal cradle on a small round base;
    LED inside, light all round."""
    P = {"glass": [], "metal": []}
    P["metal"].append(pc.cyl("base", 0.07, 0.02, (0, 0, 0), 64, 0.003))
    P["glass"].append(pc.cyl("tube", 0.035, H - 0.06, (0, 0, 0.04), 48, 0.006))
    for s in (-1, 1):
        P["metal"].append(pc.box(f"rail{s}", (0.006, 0.006, H - 0.02), (s * 0.039, 0, 0.02 + (H - 0.02) / 2), 0.0))
    P["metal"].append(pc.cyl("cap", 0.039, 0.012, (0, 0, H - 0.012), 48, 0.002))
    return P


def planter_low_bowl(Dm=0.60, H=0.30):
    """Indoor planter: a wide low bowl of fibrestone on a recessed foot ring (shown empty)."""
    P = {"pot": []}
    R = Dm / 2
    P["pot"].append(pc.lathe("bowl", [(0, 0.04), (R * 0.45, 0.04), (R * 0.45, 0.0), (R * 0.55, 0.0), (R * 0.85, 0.06), (R, H - 0.02), (R - 0.004, H), (R - 0.02, H), (R - 0.022, H - 0.02), (R * 0.82, 0.08), (R * 0.5, 0.05), (0, 0.05)], 128, smooth_angle=35))
    return P
