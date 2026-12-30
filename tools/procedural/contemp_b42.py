"""Batch 42: contemporary, fifth set (bathroom, dining, office, entrance, majlis, kids).
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _rrect(w, d, r, cx=0.0, cy=0.0):
    return sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2).buffer(-r, quad_segs=12).buffer(r, quad_segs=12)


def _oval(w, d, cx=0.0, cy=0.0):
    return affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=64), w / 2, d / 2), cx, cy)


def _arch(w, h, z0=0.0):
    """Round-topped arch outline (u, v) of width w and total height h from v = z0."""
    r = w / 2
    zc = z0 + h - r
    return sbox(-r, z0, r, zc).union(Point(0, zc).buffer(r, quad_segs=32).intersection(sbox(-r, zc, r, zc + r)))


# ================================================================== BATHROOM
def vanity_wall_rounded(W=1.00, D=0.48, H=0.85, body_h=0.40):
    """Wall-hung bathroom vanity: a rounded-corner two-drawer box with a shadow-gap pull, a stone
    top and an oval vessel basin with a wall-mounted spout; z = 0 at the floor (top at 85 cm)."""
    P = {"body": [], "top": [], "basin": [], "metal": []}
    zt = H - 0.16                                                   # counter top level
    b = _ext("box", _rrect(W, D - 0.02, 0.05, 0, -0.01), zt - 0.02 - body_h, zt - 0.02, 0.003)
    _cut(b, pc.box("gap", (W + 0.1, 0.03, 0.012), (0, -D / 2 + 0.005, zt - 0.02 - body_h / 2), 0.0))
    P["body"].append(b)
    P["top"].append(_ext("top", _rrect(W, D, 0.05), zt - 0.02, zt, 0.002))
    bw, bd = 0.48, 0.34
    o = pc.lathe("basin", [(0, 0), (0.15, 0), (0.24, 0.05), (0.24, 0.13), (0.23, 0.13), (0.225, 0.055), (0.145, 0.012), (0, 0.012)], 96, smooth_angle=60)
    co = np.array([v.co[:] for v in o.data.vertices]); co[:, 1] *= bd / bw
    co[:, 2] += zt; o.data.vertices.foreach_set("co", co.ravel()); o.data.update(); P["basin"].append(o)
    P["metal"].append(pc.tube("spout", [(0, D / 2, H - 0.02), (0, D / 2 - 0.16, H - 0.02)], [0.011, 0.011], 24))
    P["metal"].append(pc.cyl("rose", 0.03, 0.008, (0, 0, 0), 32, 0.002)); _rot([P["metal"][-1]], "x", 90); _move([P["metal"][-1]], (0, D / 2 + 0.008, H - 0.02))
    return P


def bathtub_oval_freestanding(W=1.70, D=0.80, H=0.58):
    """Freestanding bathtub: a soft oval tub with a thin rolled rim and a gently tapered outside,
    one-piece solid-surface shell."""
    P = {"shell": []}
    prof = [(0, 0), (0.92, 0), (0.98, 0.20), (1.0, H - 0.02), (0.995, H), (0.955, H), (0.955, H - 0.02), (0.93, 0.25), (0.86, 0.06), (0, 0.06)]
    o = pc.lathe("tub", prof, 128, smooth_angle=60)
    co = np.array([v.co[:] for v in o.data.vertices]); co[:, 0] *= W / 2; co[:, 1] *= D / 2
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update(); P["shell"].append(o)
    return P


def towel_ladder_lean(W=0.45, H=1.60):
    """Towel ladder: two slim rounded-section oak rails leaning against the wall with five round
    rungs."""
    P = {"wood": []}
    tilt = 0.12
    for s in (-1, 1):
        P["wood"].append(pc.tube(f"rail{s}", [(s * W / 2, -tilt, 0), (s * W / 2, 0.0, H)], [0.016, 0.016], 20))
    for k in range(5):
        z = 0.30 + k * (H - 0.45) / 4; y = -tilt * (1 - z / H)
        r = pc.cyl(f"rung{k}", 0.010, W - 0.026, (0, 0, 0), 20, 0.0); _rot([r], "y", 90); _move([r], (-(W - 0.026) / 2, y, z)); P["wood"].append(r)
    return P


def bath_stool_round(Dm=0.34, H=0.45):
    """Bath stool: a round slatted teak-look seat on three slim round legs tied by a ring."""
    P = {"wood": []}
    R = Dm / 2
    for k in range(5):
        x = -R + R / 5 + k * 2 * R / 5
        half = math.sqrt(max(R * R - x * x, 0.0001))
        P["wood"].append(pc.box(f"sl{k}", (2 * R / 5 - 0.006, 2 * half - 0.004, 0.022), (x, 0, H - 0.011), 0.003))
    P["wood"].append(pc.extrude("apron", Point(0, 0).buffer(R * 0.75, quad_segs=32).difference(Point(0, 0).buffer(R * 0.75 - 0.018, quad_segs=32)), 0.04, "XY", H - 0.022 - 0.02, 0.002))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["wood"].append(pc.tube(f"l{k}", [(R * 0.92 * math.cos(a), R * 0.92 * math.sin(a), 0), (R * 0.66 * math.cos(a), R * 0.66 * math.sin(a), H - 0.062)], [0.014, 0.014], 16))
    return P


# ================================================================== DINING / OFFICE
def dining_chair_arched_back(W=0.50, D=0.56, H=0.84, seat_h=0.46):
    """Dining chair: a fully upholstered seat and a separate arched upholstered back panel, both
    on a slim oak frame of four round legs and two back posts."""
    P = {"fabric": [], "wood": []}
    zs = seat_h - 0.08
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.016, zs, (sx * (W / 2 - 0.04), sy * (D / 2 - 0.05), 0), 24, 0.002))
    c, ws = pc.soft_box("seat", (W, D - 0.04, 0.08), (0, -0.02, zs + 0.04), 0.025, 6, 0.010, 0.003, False)
    P["fabric"].append(c)
    back = _arch(W - 0.04, H - seat_h - 0.03, seat_h + 0.03)
    P["fabric"].append(pc.extrude("back", back, 0.06, "XZ", D / 2 - 0.03, 0.02))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"post{sx}", (0.03, 0.025, seat_h + 0.08 - zs), (sx * (W / 2 - 0.08), D / 2 - 0.005 + 0.0125, zs + (seat_h + 0.08 - zs) / 2), 0.004))
    return P


def credenza_fluted_rounded(W=1.80, D=0.45, H=0.72, plinth=0.08):
    """Credenza: a long low case with rounded vertical ends and four doors cut with vertical
    flutes, on a recessed dark plinth."""
    P = {"body": [], "door": [], "base": []}
    P["base"].append(_ext("plinth", _rrect(W - 0.08, D - 0.06, 0.05, 0, 0.01), 0, plinth, 0.0))
    P["body"].append(_ext("case", _pill(W, D), plinth, H, 0.004))
    n = 4; dw = (W - D) / n
    for k in range(n):
        x = -W / 2 + D / 2 + dw / 2 + k * dw
        d = pc.box(f"door{k}", (dw - 0.004, 0.02, H - plinth - 0.04), (x, -D / 2 - 0.0099, plinth + (H - plinth) / 2), 0.002)
        nf = 7
        for j in range(nf):
            fx = x - dw / 2 + dw / (nf + 1) * (j + 1)
            _cut(d, pc.box(f"f{k}{j}", (0.008, 0.012, H - plinth - 0.10), (fx, -D / 2 - 0.02, plinth + (H - plinth) / 2), 0.0))
        P["door"].append(d)
    return P


def desk_rounded_cable(W=1.40, D=0.65, H=0.75):
    """Writing desk: a rounded-rectangle top with a slim drawer box at one side and two
    rounded panel legs; a cable grommet at the back right."""
    P = {"top": [], "body": [], "metal": []}
    t = _ext("top", _rrect(W, D, 0.08), H - 0.03, H, 0.004)
    _cut(t, pc.cyl("gr", 0.03, 0.1, (W / 2 - 0.15, D / 2 - 0.10, H - 0.05), 32, 0.0)); P["top"].append(t)
    P["metal"].append(pc.extrude("grom", Point(W / 2 - 0.15, D / 2 - 0.10).buffer(0.032, quad_segs=24).difference(Point(W / 2 - 0.15, D / 2 - 0.10).buffer(0.024, quad_segs=24)), 0.004, "XY", H + 0.002, 0.0))
    for s in (-1, 1):
        P["body"].append(_ext(f"leg{s}", _pill(D - 0.10, 0.04, s * (W / 2 - 0.10), 0) if False else _rrect(0.04, D - 0.10, 0.018, s * (W / 2 - 0.10), 0), 0, H - 0.031, 0.002))
    P["body"].append(pc.box("drawer", (0.50, D - 0.14, 0.10), (W / 2 - 0.10 - 0.02 - 0.25, 0, H - 0.031 - 0.05), 0.004))
    return P


# ================================================================== ENTRANCE / MAJLIS
def entrance_bench_cubbies(W=1.20, D=0.40, H=0.47):
    """Entrance bench: a rounded-corner box base with three open shoe cubbies under a loose
    upholstered seat pad."""
    P = {"body": [], "fabric": []}
    b = _ext("base", _rrect(W, D, 0.04), 0, H - 0.06, 0.003)
    n = 3; cw = (W - 0.02 * (n + 1)) / n
    for k in range(n):
        x = -W / 2 + 0.02 + cw / 2 + k * (cw + 0.02)
        _cut(b, pc.box(f"c{k}", (cw, D, H - 0.06 - 0.06), (x, -0.02, 0.03 + (H - 0.12) / 2), 0.0))
    P["body"].append(b)
    c, ws = pc.soft_box("pad", (W - 0.01, D - 0.01, 0.06), (0, 0, H - 0.03 + 0.0005), 0.02, 6, 0.008, 0.003, True, 0.003)
    P["fabric"] += [c] + ws
    return P


def wall_rail_round_pegs(W=0.90, n=5):
    """Entrance wall rail: a slim rounded oak shelf over a back rail carrying round-headed pegs;
    fixed at 1.65 m."""
    P = {"wood": []}
    z = 1.65
    P["wood"].append(pc.box("rail", (W, 0.02, 0.09), (0, -0.01, z), 0.004))
    P["wood"].append(_ext("shelf", _rrect(W, 0.16, 0.02, 0, -0.08), z + 0.045, z + 0.065, 0.003))
    for k in range(n):
        x = -W / 2 + W / (n + 1) * (k + 1)
        p = pc.cyl(f"peg{k}", 0.010, 0.06, (0, 0, 0), 24, 0.0); _rot([p], "x", 90); _move([p], (x, -0.02, z - 0.01)); P["wood"].append(p)
        P["wood"].append(pc.sphere(f"knob{k}", 0.018, (x, -0.085, z - 0.01), 24))
    return P


def majlis_floor_seat(W=1.80, D=0.75, seat_h=0.18):
    """Majlis floor seat: a thick rounded-edge floor mattress with a deep rounded back cushion
    standing against the wall, in contemporary plain fabric."""
    P = {"fabric": [], "cushion": []}
    c, ws = pc.soft_box("seat", (W, D, seat_h), (0, 0, seat_h / 2 + 0.017), 0.05, 8, 0.016, 0.006, True, 0.004)
    P["fabric"] += [c] + ws
    b, wb = pc.soft_box("back", (W - 0.02, 0.20, 0.48), (0, D / 2 - 0.10, seat_h + 0.034 + 0.24 + 0.02), 0.06, 8, 0.02, 0.006, False)
    P["cushion"].append(b)
    return P


def tea_table_round_low(Dm=0.70, H=0.32):
    """Majlis tea table: a low round tray top with a raised rim on a slim recessed round drum."""
    P = {"top": [], "base": []}
    R = Dm / 2
    P["base"].append(pc.cyl("drum", R * 0.45, H - 0.03, (0, 0, 0), 96, 0.004))
    P["top"].append(pc.lathe("tray", [(0, H - 0.03), (R, H - 0.03), (R, H + 0.012), (R - 0.012, H + 0.012), (R - 0.012, H - 0.012), (0, H - 0.012)], 128, smooth_angle=50))
    return P


# ================================================================== CHILDREN
def kids_desk_rounded(W=0.90, D=0.50, H=0.60):
    """Child's desk: a rounded-corner top on four round splayed legs with a shallow open
    shelf under the top."""
    P = {"top": [], "wood": []}
    P["top"].append(_ext("top", _rrect(W, D, 0.06), H - 0.025, H, 0.004))
    P["wood"].append(_ext("shelf", _rrect(W - 0.16, D - 0.14, 0.03, 0, 0.02), H - 0.12, H - 0.105, 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.tube(f"l{sx}{sy}", [(sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), 0), (sx * (W / 2 - 0.08), sy * (D / 2 - 0.07), H - 0.026)], [0.018, 0.018], 20))
        P["wood"].append(pc.box(f"bar{sx}", (0.02, D - 0.14 - 0.002, 0.014), (sx * (W / 2 - 0.08 - 0.012), 0.02, H - 0.1125), 0.0))
    return P


def kids_chair_rounded(W=0.36, D=0.36, H=0.58, seat_h=0.32):
    """Child's chair: a rounded-corner solid seat and a rounded solid back panel on four round
    legs."""
    P = {"wood": [], "seat": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.015, seat_h - 0.02, (sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), 0), 24, 0.002))
    P["seat"].append(_ext("seat", _rrect(W, D, 0.05), seat_h - 0.02, seat_h, 0.004))
    for sx in (-1, 1):
        P["wood"].append(pc.cyl(f"p{sx}", 0.012, H - seat_h - 0.06, (sx * (W / 2 - 0.05), D / 2 - 0.035, seat_h), 20, 0.0))
    P["seat"].append(pc.extrude("back", _rrect(W - 0.02, 0.14, 0.05, 0, H - 0.07), 0.018, "XZ", D / 2 - 0.035, 0.004))
    return P


def kids_wardrobe_arched(W=0.90, D=0.52, H=1.60):
    """Child's wardrobe: a low two-door wardrobe whose silhouette ends in a single round arch,
    with round wooden knobs, on a recessed plinth."""
    P = {"body": [], "knob": [], "base": []}
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.06, 0.06), (0, 0.01, 0.03), 0.0))
    shp = _arch(W, H - 0.06, 0.06)
    b = pc.extrude("case", shp, D, "XZ", 0.0, 0.004)
    _cut(b, pc.box("split", (0.005, 0.03, H), (0, -D / 2, H / 2 + 0.06), 0.0)); P["body"].append(b)
    for s in (-1, 1):
        P["knob"].append(pc.sphere(f"k{s}", 0.02, (s * 0.06, -D / 2 - 0.018, 0.95), 24))
    return P


def toy_bench_bins(W=1.00, D=0.38, H=0.42):
    """Toy storage bench: a rounded-corner bench with three open-front bins under a solid seat."""
    P = {"body": [], "bin": []}
    P["body"].append(_ext("seat", _rrect(W, D, 0.05), H - 0.03, H, 0.004))
    for s in (-1, 1):
        P["body"].append(pc.box(f"side{s}", (0.022, D - 0.02, H - 0.031), (s * (W / 2 - 0.021), 0, (H - 0.031) / 2), 0.003))
    n = 3; bw = (W - 0.044 - 0.01 * (n + 1)) / n
    for k in range(n):
        x = -W / 2 + 0.022 + 0.01 + bw / 2 + k * (bw + 0.01)
        bx = pc.box(f"bin{k}", (bw, D - 0.04, H - 0.10), (x, 0, 0.02 + (H - 0.10) / 2), 0.0)
        _cut(bx, pc.box(f"h{k}", (bw - 0.024, D - 0.064, H), (x, 0, 0.02 + 0.012 + H / 2), 0.0))
        _cut(bx, pc.box(f"fr{k}", (bw - 0.024, 0.05, H - 0.22), (x, -D / 2 + 0.02, 0.02 + (H - 0.10) - (H - 0.22) / 2 + 0.03), 0.0))
        P["bin"].append(bx)
    return P


# ================================================================== LIGHTING / DECOR
def sconce_pill_glass(H=0.36):
    """Wall light: a vertical opal glass pill on a slim round brass back plate."""
    P = {"glass": [], "metal": []}
    p = pc.cyl("plate", 0.045, 0.012, (0, 0, 0), 48, 0.003); _rot([p], "x", 90); _move([p], (0, 0.012, 0.18)); P["metal"].append(p)
    P["metal"].append(pc.tube("arm", [(0, 0.0, 0.18), (0, -0.05, 0.18)], [0.008, 0.008], 16))
    P["glass"].append(pc.lathe("pill", [(0, -H / 2), (0.03, -H / 2 + 0.005), (0.045, -H / 2 + 0.035), (0.045, H / 2 - 0.035), (0.03, H / 2 - 0.005), (0, H / 2)], 64, smooth_angle=60))
    _move([P["glass"][-1]], (0, -0.10, 0.18))
    return P


def pendant_dome_oak(Dm=0.50, drop=0.9):
    """Pendant: a shallow oak-veneer dome shade with an opal diffuser underneath, on a cable."""
    P = {"wood": [], "glass": [], "metal": []}
    R = Dm / 2; h = R * 0.55
    P["wood"].append(pc.lathe("dome", [(R, 0.0), (R * 0.95, h * 0.45), (R * 0.70, h * 0.85), (0.03, h), (0.03, h - 0.008), (R * 0.69, h * 0.85 - 0.008), (R * 0.94, h * 0.45 - 0.006), (R - 0.008, 0.0)], 128, smooth_angle=60))
    P["glass"].append(pc.cyl("diff", R * 0.80, 0.006, (0, 0, h * 0.30), 96, 0.0))
    P["metal"].append(_cable("cable", 0, 0, h, h + drop, 0.002))
    P["metal"].append(_canopy("canopy", h + drop, 0.06, 0.025))
    return P


def vases_pebble_set(n=3):
    """Vase set: three flattened pebble-shaped stoneware vases of falling size with small necks."""
    P = {"ceramic": []}
    specs = [(0.13, 0.20, -0.10, 0.0), (0.10, 0.15, 0.08, -0.03), (0.07, 0.11, 0.21, 0.04)][:n]
    for k, (r, h, x, y) in enumerate(specs):
        prof = [(0, 0), (r * 0.55, 0), (r * 0.95, h * 0.25), (r, h * 0.45), (r * 0.80, h * 0.78), (r * 0.30, h * 0.92), (r * 0.22, h), (r * 0.18, h), (r * 0.18, h * 0.93), (0, h * 0.93)]
        o = pc.lathe(f"v{k}", prof, 96, smooth_angle=60)
        co = np.array([v.co[:] for v in o.data.vertices]); co[:, 1] *= 0.72; co[:, 0] += x; co[:, 1] += y
        o.data.vertices.foreach_set("co", co.ravel()); o.data.update(); P["ceramic"].append(o)
    return P
