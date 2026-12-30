"""Batch 34: modern textiles. Hand-tufted rugs whose patterns are carved high-low pile (each colour
region is its own pile block, the low pile 3 mm under the high), cushions, throws, blinds, a
bed runner and table linen. Procedural builders, owned geometry; all patterns original.
Rugs sit in the positive quadrant (1:1 box mapping); normalise recentres them."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from modern_b25 import _piped


def _rug(outline, regions, t=0.014, low=0.003):
    """outline: shapely polygon of the rug. regions: [(slot, polygon, carved)] painted in order (a later
    region is cut out of earlier ones). The ground is slot 'fabric'. carved regions sit `low` lower."""
    P = {}
    taken = Polygon()
    blocks = []
    for slot, poly, carved in reversed(regions):
        g = poly.intersection(outline).difference(taken)
        if not g.is_empty and g.area > 1e-5:
            blocks.append((slot, g, carved)); taken = taken.union(g)
    ground = outline.difference(taken)
    blocks.append(("fabric", ground, False))
    for k, (slot, g, carved) in enumerate(blocks):
        g = g.buffer(0) if slot == "fabric" else g.buffer(-0.001, join_style=2)
        if g.is_empty: continue
        P.setdefault(slot, []).append(_ext(f"{slot}{k}", g, 0.0, t - (low if carved else 0.0), 0.0015))
    return P


def _quad(P, W, L):
    for objs in P.values(): _move(objs, (W / 2, L / 2, 0))
    return P


# ================================================================== RUGS
def rug_border_inset(W=2.0, L=3.0, b=0.12, gap=0.10):
    """Rug: a plain field framed by a narrow band set in from the edge."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    band = sbox(-W / 2 + gap, -L / 2 + gap, W / 2 - gap, L / 2 - gap).difference(sbox(-W / 2 + gap + b, -L / 2 + gap + b, W / 2 - gap - b, L / 2 - gap - b))
    return _quad(_rug(o, [("accent", band, True)]), W, L)


def rug_offset_blocks(W=2.0, L=3.0):
    """Rug: three overlapping colour blocks offset across the field, an abstract composition."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    regs = [("accent", sbox(-W * 0.38, -L * 0.30, W * 0.12, L * 0.18), False),
            ("accent2", sbox(-W * 0.05, -L * 0.05, W * 0.38, L * 0.40), False),
            ("accent3", sbox(-W * 0.20, -L * 0.42, W * 0.05, -L * 0.18), True)]
    return _quad(_rug(o, regs), W, L)


def rug_arcs(W=2.0, L=3.0, n=5, band=0.09):
    """Rug: concentric quarter arcs sweeping out from one corner in thin carved lines."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    regs = []
    for k in range(n):
        r = 0.5 + k * (L * 0.85 - 0.5) / (n - 1)
        ring = Point(-W / 2, -L / 2).buffer(r + band / 2, quad_segs=64).difference(Point(-W / 2, -L / 2).buffer(r - band / 2, quad_segs=64))
        regs.append(("accent", ring, True))
    return _quad(_rug(o, regs), W, L)


def rug_pinstripe(W=2.0, L=3.0, n=9, w=0.025):
    """Rug: fine parallel carved stripes running the length, unevenly spaced."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    rng = np.random.default_rng(34)
    xs = np.sort(rng.uniform(-W * 0.42, W * 0.42, n))
    regs = [("accent", sbox(x - w / 2, -L / 2 + 0.08, x + w / 2, L / 2 - 0.08), True) for x in xs]
    return _quad(_rug(o, regs), W, L)


def rug_circles(W=2.0, L=3.0):
    """Rug: two large overlapping circles in two tones, the overlap a third tone."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    a = Point(-W * 0.10, -L * 0.12).buffer(W * 0.36, quad_segs=64); b = Point(W * 0.14, L * 0.14).buffer(W * 0.30, quad_segs=64)
    return _quad(_rug(o, [("accent", a, False), ("accent2", b, False), ("accent3", a.intersection(b), True)]), W, L)


def rug_grid(W=2.0, L=3.0, cell=0.33, w=0.02):
    """Rug: a fine carved grid of lines over a plain field, kept inside a wide plain border."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    m = 0.18; lines = []
    x0, x1, y0, y1 = -W / 2 + m, W / 2 - m, -L / 2 + m, L / 2 - m
    nx = int(round((x1 - x0) / cell)); ny = int(round((y1 - y0) / cell))
    for i in range(nx + 1):
        x = x0 + i * (x1 - x0) / nx; lines.append(sbox(x - w / 2, y0 - w / 2, x + w / 2, y1 + w / 2))
    for j in range(ny + 1):
        y = y0 + j * (y1 - y0) / ny; lines.append(sbox(x0 - w / 2, y - w / 2, x1 + w / 2, y + w / 2))
    return _quad(_rug(o, [("accent", unary_union(lines), True)]), W, L)


def rug_waves(W=2.0, L=3.0, n=4, amp=0.10, band=0.10):
    """Rug: soft wavy bands crossing the width, carved low."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    regs = []
    for k in range(n):
        y = -L / 2 + (k + 1) * L / (n + 1)
        xs = np.linspace(-W / 2 - 0.1, W / 2 + 0.1, 80)
        line = LineString([(x, y + amp * math.sin(2 * math.pi * x / (W * 0.8) + k)) for x in xs])
        regs.append(("accent", line.buffer(band / 2, cap_style=2), True))
    return _quad(_rug(o, regs), W, L)


def rug_round_rings(Dm=2.0, n=3, band=0.06):
    """Round rug: a plain field with concentric carved rings set off-centre."""
    R = Dm / 2
    o = Point(0, 0).buffer(R, quad_segs=64)
    regs = []
    for k in range(n):
        r = R * (0.30 + 0.20 * k)
        regs.append(("accent", Point(R * 0.12, R * 0.08).buffer(r + band / 2, quad_segs=64).difference(Point(R * 0.12, R * 0.08).buffer(r - band / 2, quad_segs=64)), True))
    return _quad(_rug(o, regs), Dm, Dm)


def rug_organic(W=2.0, L=2.8, seed=7):
    """Organic-outline rug: an irregular pebble-shaped rug with a smaller inner pebble in a
    second tone."""
    rng = np.random.default_rng(seed)
    n = 14
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        r = 1.0 + rng.uniform(-0.08, 0.08)
        pts.append((W / 2 * r * math.cos(a), L / 2 * r * math.sin(a)))
    o = Polygon(pts).buffer(0.25, quad_segs=24).buffer(-0.25, quad_segs=24)
    s = min(W / o.bounds[2] / 2 * (o.bounds[2] - o.bounds[0]) / W * 2, 1.0)
    o = affinity.scale(o, W / (o.bounds[2] - o.bounds[0]), L / (o.bounds[3] - o.bounds[1]))
    inner = affinity.translate(affinity.scale(o, 0.45, 0.40), W * 0.12, -L * 0.14)
    return _quad(_rug(o, [("accent", inner, True)]), W, L)


def rug_diagonal(W=2.0, L=3.0):
    """Rug: split on the diagonal into two tones, with a thin carved line along the split."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    half = Polygon([(-W, -L), (W, L), (W, -L)])
    line = LineString([(-W, -L), (W, L)]).buffer(0.02, cap_style=2)
    return _quad(_rug(o, [("accent", half, False), ("accent2", line, True)]), W, L)


def rug_runner_ends(W=0.80, L=3.0, n=3):
    """Hallway runner: a plain field with groups of carved bars across both ends."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    regs = []
    for s in (-1, 1):
        for k in range(n):
            y = s * (L / 2 - 0.15 - k * 0.07)
            regs.append(("accent", sbox(-W / 2 + 0.06, y - 0.018, W / 2 - 0.06, y + 0.018), True))
    return _quad(_rug(o, regs), W, L)


def rug_terrazzo(W=2.0, L=3.0, n=60, seed=3):
    """Rug: scattered irregular chips in two tones on a plain field, like terrazzo."""
    o = _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.01)
    rng = np.random.default_rng(seed)
    regs, placed = [], Polygon()
    for k in range(n):
        x, y = rng.uniform(-W / 2 + 0.1, W / 2 - 0.1), rng.uniform(-L / 2 + 0.1, L / 2 - 0.1)
        m = rng.integers(4, 7); r = rng.uniform(0.04, 0.10)
        chip = Polygon([(x + r * rng.uniform(0.6, 1.2) * math.cos(2 * math.pi * i / m + rng.uniform(0, 0.5)),
                         y + r * rng.uniform(0.6, 1.2) * math.sin(2 * math.pi * i / m + rng.uniform(0, 0.5))) for i in range(m)]).convex_hull
        if chip.buffer(0.02).intersects(placed): continue
        placed = placed.union(chip)
        regs.append(("accent" if k % 2 else "accent2", chip, False))
    return _quad(_rug(o, regs), W, L)


# ================================================================== CUSHIONS / THROWS
def cushion_flange(S=0.50, T=0.13, fl=0.03):
    """Pair of flanged cushions: a plump square with a flat 3 cm flange round the edge, one
    standing and one leaning against it."""
    P = {"fabric": []}
    for k, (x, tilt, yaw) in enumerate(((-0.10, 80, 4), (0.14, 68, -8))):
        c, _ = pc.soft_box(f"c{k}", (S - 2 * fl, S - 2 * fl, T), (0, 0, 0), 0.05, 10, 0.02, 0.0, welts=False)
        f = pc.box(f"f{k}", (S, S, 0.006), (0, 0, 0), 0.002)
        for o in (c, f):
            _rot([o], "x", tilt); _rot([o], "z", yaw); _move([o], (x, 0.04 - k * 0.10, S / 2 * 0.97))
        P["fabric"] += [c, f]
    return P


def cushion_colour_block(S=0.50, T=0.14):
    """Pair of colour-block cushions: each square split into two tones by a diagonal seam."""
    P = {"fabric": [], "accent": []}
    for k, (x, tilt, yaw) in enumerate(((-0.10, 80, 4), (0.14, 68, -8))):
        c, ws = _piped(f"c{k}", S, S, T, (x, 0.04 - k * 0.10, S / 2 * 0.97), tilt=tilt, yaw=yaw, welt=0.0035)
        P["fabric"].append(c); P["fabric"] += ws
        # front panel in the accent tone over one diagonal half, a thin appliqued layer
        tri = pc.extrude(f"t{k}", Polygon([(-S / 2 + 0.02, -S / 2 + 0.02), (S / 2 - 0.02, -S / 2 + 0.02), (S / 2 - 0.02, S / 2 - 0.02)]).buffer(-0.005), 0.002, "XY", 0.0)
        _move([tri], (0, 0, T / 2 - 0.012)); _rot([tri], "x", tilt); _rot([tri], "z", yaw); _move([tri], (x, 0.04 - k * 0.10, S / 2 * 0.97))
        P["accent"].append(tri)
    return P


def cushion_bolster_pair(L=0.50, Dm=0.18):
    """Pair of round bolster cushions with flat piped ends, lying side by side."""
    P = {"fabric": [], "accent": []}
    R = Dm / 2
    for k, y in enumerate((-0.10, 0.10)):
        b = pc.lathe(f"b{k}", [(0, -L / 2), (R * 0.85, -L / 2), (R, -L / 2 + 0.02), (R, L / 2 - 0.02), (R * 0.85, L / 2), (0, L / 2)], 64, smooth_angle=60)
        _rot([b], "y", 90); _move([b], (0, y, R)); P["fabric"].append(b)
        for s in (-1, 1):
            p = pc.lathe(f"p{k}{s}", [(R * 0.85 - 0.003, s * (L / 2 - 0.002)), (R * 0.85 + 0.003, s * (L / 2 - 0.002)), (R * 0.85 + 0.003, s * (L / 2 + 0.002)), (R * 0.85 - 0.003, s * (L / 2 + 0.002))], 48)
            _rot([p], "y", 90); _move([p], (0, y, R)); P["accent"].append(p)
    return P


def cushion_lumbar_stripe(W=0.60, H=0.35, T=0.13):
    """Lumbar cushion with a woven contrast band down its centre, standing."""
    P = {"fabric": [], "accent": []}
    c, ws = _piped("lum", W, H, T, (0, 0.0, H / 2 * 0.97), tilt=78, yaw=0, welt=0.0035)
    P["fabric"].append(c); P["fabric"] += ws
    band = pc.box("band", (0.10, 0.002, H - 0.03), (0, -T / 2 + 0.005, H / 2), 0.0)
    _rot([band], "x", -12, about=(0, 0, 0)); P["accent"].append(band)
    return P


def throw_stripe_folded(W=0.50, D=0.34, n=4, t=0.022):
    """Folded throw with a contrast stripe woven near each end, folded in eight."""
    P = {"fabric": [], "accent": []}
    rng = np.random.default_rng(34)
    for k in range(n):
        z = t / 2 + k * (t - 0.0015)
        c, _ = pc.soft_box(f"fold{k}", (W - 0.004 * k, D - 0.003 * k, t), (rng.normal(0, 0.003), rng.normal(0, 0.003), z), 0.008, 6, 0.004, 0.002, welts=False)
        P["fabric"].append(c)
    s = pc.box("stripe", (0.04, D - 0.003 * (n - 1) + 0.002, t - 0.004), (W / 2 - 0.08, 0, t / 2 + (n - 1) * (t - 0.0015)), 0.004)
    P["accent"].append(s)
    return P


def throw_bed_runner(W=2.00, D=0.55, t=0.012, drop=0.25, bed_h=0.0):
    """Bed runner: a long flat quilted band laid across the foot of a bed, shown flat with its two
    ends hanging over the sides (no bed)."""
    P = {"fabric": [], "accent": []}
    P["fabric"].append(pc.box("top", (W, D, t), (0, 0, drop + t / 2), 0.003))
    for s in (-1, 1):
        P["fabric"].append(pc.box(f"end{s}", (t, D, drop), (s * (W / 2 + t / 2 - 0.0005), 0, drop / 2), 0.003))
    for k in range(5):
        y = -D / 2 + (k + 1) * D / 6
        P["accent"].append(pc.box(f"q{k}", (W - 0.04, 0.004, 0.0015), (0, y, drop + t + 0.0004), 0.0))
    return P


# ================================================================== WINDOW / TABLE
def blind_roller(W=1.20, H=1.60, drop=None):
    """Roller blind: a fabric panel hanging from a slim aluminium cassette, with a bottom bar and
    pull bead chain; shown fully lowered (H = cassette top to bottom bar)."""
    P = {"fabric": [], "metal": []}
    drop = drop or H - 0.07 - 0.025
    P["metal"].append(pc.box("cassette", (W + 0.04, 0.07, 0.07), (0, 0, H - 0.035), 0.004))
    P["fabric"].append(pc.box("panel", (W, 0.0015, drop), (0, -0.01, H - 0.07 - drop / 2), 0.0))
    P["metal"].append(pc.box("bar", (W, 0.012, 0.025), (0, -0.01, H - 0.07 - drop - 0.012), 0.002))
    P["metal"].append(pc.cyl("chain", 0.0015, 0.9, (W / 2 + 0.01, -0.03, H - 0.07 - 0.9), 8, 0.0))
    return P


def blind_roman(W=1.20, H=1.60, drop=None, folds=4):
    """Roman blind: flat fabric panel pulled up into soft horizontal folds at the bottom, on a slim
    headrail; shown lowered to the sill (H = headrail top to lowest fold)."""
    P = {"fabric": [], "metal": []}
    drop = drop or H - 0.04
    P["metal"].append(pc.box("rail", (W + 0.02, 0.04, 0.04), (0, 0, H - 0.02), 0.003))
    flat = drop - folds * 0.08
    P["fabric"].append(pc.box("flat", (W, 0.004, flat), (0, -0.025, H - 0.04 - flat / 2), 0.0))
    z = H - 0.04 - flat
    for k in range(folds):
        f = pc.cyl(f"fold{k}", 0.04, W, (0, 0, 0), 32, 0.0); _rot([f], "y", 90); _move([f], (-W / 2, -0.05, z - 0.04)); f.scale = (1, 1, 1)
        P["fabric"].append(f); z -= 0.08
    return P


def table_runner_flat(W=0.40, L=1.80, t=0.004):
    """Table runner: a long flat woven runner with a stitched hem, laid flat."""
    P = {"fabric": [], "accent": []}
    P["fabric"].append(pc.box("runner", (W, L, t), (0, 0, t / 2), 0.0015))
    for s in (-1, 1):
        P["accent"].append(pc.box(f"hem{s}", (W - 0.01, 0.03, 0.0012), (0, s * (L / 2 - 0.04), t + 0.0002), 0.0))
    return P


def placemat_set(W=0.45, D=0.33, n=4, t=0.004):
    """Set of four rectangular woven placemats with rounded corners, stacked slightly fanned."""
    P = {"fabric": []}
    for k in range(n):
        m = _ext(f"m{k}", _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.03), k * t, (k + 1) * t - 0.0003, 0.0008)
        _rot([m], "z", (k - 1.5) * 6); _move([m], (k * 0.01, k * 0.005, 0)); P["fabric"].append(m)
    return P


def floor_cushion_square(S=0.70, T=0.14):
    """Floor cushion: a square tufted pad with box sides, eight button tufts and a carry handle."""
    P = {"fabric": [], "accent": []}
    c, ws = pc.soft_box("pad", (S, S, T), (0, 0, T / 2), 0.03, 10, 0.015, 0.006, True, 0.0035)
    P["fabric"] += [c] + ws
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if (i, j) == (0, 0): continue
            P["accent"].append(pc.cyl(f"t{i}{j}", 0.012, 0.006, (i * S / 3.2, j * S / 3.2, T - 0.006), 16, 0.002))
    P["accent"].append(pc.tube("handle", [(-0.06, S / 2 + 0.002, T * 0.6), (0, S / 2 + 0.03, T * 0.66), (0.06, S / 2 + 0.002, T * 0.6)], [0.008] * 3, 10))
    return P
