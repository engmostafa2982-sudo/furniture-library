"""Batch 58: futuristic, tenth set. Streamline aero forms and stepped pixel blocks.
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


def _teardrop(L, W, cx=0.0, cy=0.0, n=64):
    """Streamline teardrop plan, round nose at -X, fine tail at +X, length L, width W."""
    pts = []
    for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
        x = math.cos(t); y = math.sin(t) * (0.5 + 0.5 * (1 - x) / 2) ** 1.0
        pts.append((x, y))
    g = Polygon(pts)
    minx, miny, maxx, maxy = g.bounds
    g = affinity.scale(g, L / (maxx - minx), W / (maxy - miny), origin=(0, 0))
    minx, miny, maxx, maxy = g.bounds
    return affinity.translate(g, cx - (minx + maxx) / 2, cy - (miny + maxy) / 2)


def _steps(w, d, n, step, cx=0.0, cy=0.0):
    """Stepped pixel outline: a rectangle whose corners are notched in n square steps."""
    g = sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for k in range(n):
                a = step * (n - k); b = step * (k + 1)
                x0 = cx + sx * w / 2; y0 = cy + sy * d / 2
                g = g.difference(sbox(min(x0, x0 - sx * a), min(y0, y0 - sy * b), max(x0, x0 - sx * a), max(y0, y0 - sy * b)))
    return g


# ================================================================== LIVING
def sofa_aero_wing(W=2.40, D=0.92, H=0.72, seat_h=0.41):
    """Sofa: a streamlined gloss body whose arms sweep back as long tapering wings beside a deep white
    upholstered seat and back, on a recessed plinth."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.08
    P["shell"].append(_ext("deck", _rrect(W - 0.30, D - 0.06, 0.08, 0, 0.0), zb, seat_h - 0.12, 0.008))
    for s in (-1, 1):
        prof = Polygon([(-D / 2, zb), (D / 2, zb), (D / 2, seat_h + 0.18), (D / 2 - 0.20, seat_h + 0.20), (-D / 2 + 0.10, seat_h + 0.04), (-D / 2, seat_h - 0.04)])
        a = pc.extrude(f"wing{s}", _soft(prof, 0.03), 0.18, "YZ", s * (W / 2 - 0.09), 0.02)
        P["shell"].append(a)
    P["fabric"].append(_ext("seat", _rrect(W - 0.32, D - 0.24, 0.06, 0, -0.08), seat_h - 0.121, seat_h, 0.04))
    b, _ = pc.soft_box("back", (W - 0.32, 0.22, H - seat_h + 0.10), (0, D / 2 - 0.14, seat_h - 0.10 + (H - seat_h + 0.10) / 2), 0.05, 8, 0.012, 0.004, False)
    P["fabric"].append(b)
    P["base"].append(_ext("plinth", _rrect(W - 0.36, D - 0.30, 0.05), 0.0, zb + 0.002, 0.003))
    return P


def chair_pixel_block(W=0.80, D=0.80, H=0.74, seat_h=0.40, step=0.06):
    """Lounge chair: a block armchair whose outer edges are stepped in square pixel notches, gloss
    sides, white upholstered seat and back."""
    P = {"shell": [], "fabric": []}
    side = Polygon([(-D / 2, 0), (D / 2, 0), (D / 2, H), (D / 2 - step, H), (D / 2 - step, H - step), (D / 2 - 2 * step, H - step),
                    (D / 2 - 2 * step, seat_h + 0.14), (-D / 2 + 2 * step, seat_h + 0.14), (-D / 2 + 2 * step, seat_h + 0.14 - step),
                    (-D / 2 + step, seat_h + 0.14 - step), (-D / 2 + step, seat_h + 0.14 - 2 * step), (-D / 2, seat_h + 0.14 - 2 * step)])
    for s in (-1, 1):
        P["shell"].append(pc.extrude(f"side{s}", side, 0.12, "YZ", s * (W / 2 - 0.06), 0.004))
    P["shell"].append(pc.box("deck", (W - 0.24, D - 0.02, seat_h - 0.14), (0, 0, (seat_h - 0.14) / 2), 0.004))
    P["fabric"].append(pc.box("seat", (W - 0.24, D - 0.18, 0.14), (0, -0.08, seat_h - 0.07), 0.03))
    P["fabric"].append(pc.box("back", (W - 0.24, 0.16, H - seat_h - 0.02), (0, D / 2 - 0.08, seat_h + (H - seat_h - 0.02) / 2 - 0.001), 0.03))
    return P


def coffee_pixel_stack(W=1.10, D=0.70, H=0.36, step=0.08):
    """Coffee table: a gloss slab top with stepped pixel corners on a smaller stepped block base."""
    P = {"shell": [], "base": []}
    P["shell"].append(_ext("top", _steps(W, D, 2, step / 2), H - 0.05, H, 0.004))
    P["base"].append(_ext("block", _steps(W * 0.58, D * 0.58, 2, step / 2), 0.0, H - 0.05 + 0.001, 0.004))
    return P


def side_aero_drop(W=0.50, D=0.32, H=0.50):
    """Side table: a teardrop-plan gloss top on a teardrop column that leans back toward the tail."""
    P = {"shell": [], "base": []}
    td = _teardrop(W, D)
    P["shell"].append(_ext("top", td, H - 0.03, H, 0.01))
    col = _teardrop(W * 0.30, D * 0.40, W * 0.10, 0)
    P["base"].append(_ext("col", col, 0.02, H - 0.029, 0.01))
    P["base"].append(_ext("foot", _teardrop(W * 0.80, D * 0.80), 0.0, 0.021, 0.006))
    return P


def shelving_pixel_wall(W=1.20, H=1.60, D=0.28, step=0.20):
    """Wall shelving: an open gloss frame whose outline steps up and down in square pixel blocks
    with internal shelves on the step lines; z = 0 at its underside."""
    P = {"shell": []}
    cols = int(round(W / step)); rng = np.random.default_rng(5)
    hs = [H - step * rng.integers(0, 3) for _ in range(cols)]
    for i in range(cols):
        x0 = -W / 2 + i * step; h = hs[i]
        fr = sbox(x0 + 0.001, 0, x0 + step - 0.001, h).difference(sbox(x0 + 0.015, 0.015, x0 + step - 0.015, h - 0.015))
        P["shell"].append(pc.extrude(f"c{i}", fr, D, "XZ", 0.0, 0.002))
        for k in range(1, int(h / step)):
            if (i + k) % 2 == 0:
                P["shell"].append(pc.box(f"s{i}{k}", (step - 0.03, D - 0.004, 0.015), (x0 + step / 2, 0, k * step), 0.0))
    return P


def tv_unit_aero(W=2.00, D=0.42, H=0.42):
    """Media unit: a long streamlined gloss body tapering at both ends, with a grooved drawer front
    and a recessed LED plinth."""
    P = {"shell": [], "base": [], "light": []}
    zb = 0.08
    pl = _oval(W, D).intersection(sbox(-W, -D / 2, W, D / 2 - 0.0)).union(sbox(-W / 2 + D / 2, 0, W / 2 - D / 2, D / 2))
    body = _ext("body", _soft(pl, 0.02), zb, H, 0.015)
    for k in range(2):
        _cut(body, pc.box(f"g{k}", (W * 0.70, 0.02, 0.006), (0, -D / 2 + 0.002, zb + (H - zb) * (0.36 + 0.30 * k)), 0.0))
    P["shell"].append(body)
    P["base"].append(_ext("plinth", pl.buffer(-0.10), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", pl.buffer(-0.11).difference(pl.buffer(-0.14)), 0.0, 0.004, 0.0))
    return P


def ottoman_pixel_cube(W=0.50, H=0.42, step=0.05):
    """Ottoman: an upholstered cube with stepped pixel top edges on a gloss recessed base."""
    P = {"fabric": [], "base": []}
    zb = 0.05
    P["fabric"].append(_ext("core", sbox(-W / 2, -W / 2, W / 2, W / 2), zb, H - step, 0.01))
    P["fabric"].append(_ext("top", sbox(-W / 2 + step, -W / 2 + step, W / 2 - step, W / 2 - step), H - step - 0.001, H, 0.01))
    P["base"].append(_ext("base", sbox(-W / 2 + 0.05, -W / 2 + 0.05, W / 2 - 0.05, W / 2 - 0.05), 0.0, zb + 0.002, 0.003))
    return P


# ================================================================== DINING
def dining_aero_blade(W=2.00, D=0.95, H=0.75):
    """Dining table: a soft-edged gloss top on two streamlined blade legs whose sections taper like
    a wing toward the floor."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _rrect(W, D, 0.22), H - 0.04, H, 0.012))
    for s in (-1, 1):
        prof = Polygon([(-D * 0.36, H - 0.04), (D * 0.36, H - 0.04), (D * 0.10, 0.0), (-D * 0.10, 0.0)])
        o = pc.extrude(f"leg{s}", _soft(prof, 0.02), 0.06, "YZ", s * W * 0.32, 0.008)
        P["base"].append(o)
    return P


def dining_chair_aero(W=0.48, D=0.54, H=0.82, seat_h=0.46):
    """Dining chair: a seat and back of one streamlined gloss shell whose sides sweep back as fins, a
    white upholstered pad, on a polished sled."""
    P = {"shell": [], "fabric": [], "metal": []}
    zs = seat_h - 0.03
    P["shell"].append(_ext("seat", _rrect(W, D - 0.04, 0.10, 0, -0.02), zs - 0.014, zs, 0.004))
    bk = Polygon([(-W / 2, zs), (W / 2, zs), (W / 2 - 0.02, H - 0.08), (W / 2 - 0.10, H), (-W / 2 + 0.10, H), (-W / 2 + 0.02, H - 0.08)])
    b = pc.extrude("back", _soft(bk, 0.04), 0.014, "XZ", D / 2 - 0.05, 0.004); _rot([b], "x", -9, about=(0, D / 2 - 0.05, zs)); P["shell"].append(b)
    for s in (-1, 1):
        fin = Polygon([(-D / 2 + 0.10, zs), (D / 2 - 0.05, zs), (D / 2 - 0.02, zs + 0.18), (D / 2 - 0.12, zs + 0.04)])
        P["shell"].append(pc.extrude(f"fin{s}", _soft(fin, 0.01), 0.012, "YZ", s * (W / 2 - 0.006), 0.003))
    P["fabric"].append(_ext("pad", _rrect(W - 0.06, D - 0.12, 0.08, 0, -0.04), zs - 0.001, zs + 0.035, 0.015))
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"sled{s}", [(s * (W / 2 - 0.06), -D / 2 + 0.06, zs - 0.014), (s * (W / 2 - 0.04), -D / 2 + 0.08, 0.0072),
                                               (s * (W / 2 - 0.04), D / 2 - 0.08, 0.0072), (s * (W / 2 - 0.06), D / 2 - 0.06, zs - 0.014)], [0.009] * 4, 10))
    return P


def bar_stool_pixel(W=0.40, H=0.75, step=0.04):
    """Counter stool: a stepped pixel-edged gloss seat block with a low back step, on a single
    polished column and disc foot; seat height H."""
    P = {"shell": [], "metal": [], "fabric": []}
    P["shell"].append(_ext("seat", _steps(W, W, 1, step), H - 0.06, H, 0.004))
    P["shell"].append(pc.box("back", (W - 2 * step, step, 0.12), (0, W / 2 - step / 2, H + 0.06), 0.004))
    P["fabric"].append(_ext("pad", sbox(-W / 2 + step, -W / 2 + step, W / 2 - step, W / 2 - step - step), H - 0.001, H + 0.025, 0.008))
    P["metal"].append(pc.cyl("col", 0.03, H - 0.06 - 0.012 + 0.001, (0, 0, 0.012), 32, 0.0))
    P["metal"].append(pc.cyl("foot", 0.20, 0.012, (0, 0, 0), 64, 0.003))
    P["metal"].append(_ring("rest", 0.16, 0.009, 0.28, 64, 10))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"sp{k}", [(0.03 * math.cos(a), 0.03 * math.sin(a), 0.28), (0.16 * math.cos(a), 0.16 * math.sin(a), 0.28)], [0.006] * 2, 8))
    return P


# ================================================================== BEDROOM
def bed_aero_wings(mw=1.80, ml=2.00, H=1.05):
    """Bed: a streamlined gloss surround with a headboard that sweeps forward on both sides as
    tapering wings that end in floating bedside shelves."""
    P = {"shell": [], "base": [], "light": []}
    zp = 0.12; Wt = mw + 0.12; Lt = ml + 0.10
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(mw - 0.22, ml - 0.42, 0.09).difference(_rrect(mw - 0.26, ml - 0.46, 0.08)), 0.0, 0.004, 0.0))
    P["shell"].append(_ext("frame", _rrect(Wt, Lt, 0.10, 0, -0.02), zp, zp + 0.20, 0.014))
    yb = ml / 2 + 0.06
    prof = Polygon([(-Wt / 2 - 0.50, zp + 0.36), (-Wt / 2, H - 0.10), (-Wt / 2 + 0.20, H), (Wt / 2 - 0.20, H), (Wt / 2, H - 0.10), (Wt / 2 + 0.50, zp + 0.36), (Wt / 2 + 0.50, zp + 0.30), (-Wt / 2 - 0.50, zp + 0.30)]).union(
        sbox(-Wt / 2, zp, Wt / 2, H - 0.05))
    P["shell"].append(pc.extrude("head", _soft(prof.buffer(0), 0.04), 0.10, "XZ", yb, 0.02))
    for s in (-1, 1):
        P["shell"].append(_ext(f"tab{s}", _rrect(0.46, 0.36, 0.08, s * (Wt / 2 + 0.27), yb - 0.17), zp + 0.30, zp + 0.36, 0.008))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.20 - 0.04, P)


def dresser_pixel_front(W=1.20, D=0.48, H=0.84, n=3):
    """Dresser: a gloss chest whose drawer fronts are offset in stepped pixel blocks, each drawer a
    different width, on a recessed plinth."""
    P = {"shell": [], "door": [], "base": []}
    zb = 0.08
    P["shell"].append(pc.box("body", (W, D - 0.03, H - zb), (0, 0.015, zb + (H - zb) / 2), 0.008))
    dh = (H - zb - 0.02) / n
    for k in range(n):
        z = zb + 0.01 + dh * (k + 0.5)
        f = 0.55 + 0.15 * ((k + 1) % 3)
        for j, (x0, x1) in enumerate(((-W / 2 + 0.01, -W / 2 + 0.01 + (W - 0.02) * f), (-W / 2 + 0.01 + (W - 0.02) * f + 0.006, W / 2 - 0.01))):
            P["door"].append(pc.box(f"d{k}{j}", (x1 - x0 - 0.004, 0.022 + 0.012 * j, dh - 0.008), ((x0 + x1) / 2, -D / 2 - 0.004 - 0.006 * j, z), 0.003))
    P["base"].append(pc.box("plinth", (W - 0.10, D - 0.10, zb), (0, 0.02, zb / 2), 0.002))
    return P


# ================================================================== LIGHTING
def pendant_aero_pod(L=0.80, drop=0.9):
    """Pendant: a long streamlined gloss pod with an opal LED strip along its underside, hung level on
    two cables."""
    P = {"shell": [], "glass": [], "metal": []}
    td = _teardrop(L, 0.12)
    P["shell"].append(_ext("pod", td, 0.012, 0.08, 0.03))
    P["glass"].append(_ext("led", td.buffer(-0.02), 0.0, 0.0125, 0.0))
    top = 0.08 + drop
    for x in (-L * 0.30, L * 0.30):
        P["metal"].append(_cable(f"c{x:.2f}", x, 0, 0.075, top - 0.02, 0.0012))
    P["metal"].append(pc.box("canopy", (L * 0.70, 0.06, 0.02), (0, 0, top - 0.01), 0.004))
    return P


def pendant_pixel_cube(W=0.30, drop=0.9, step=0.05):
    """Pendant: an opal glass cube with stepped pixel corners in a fine polished frame, on one cable."""
    P = {"glass": [], "metal": []}
    P["glass"].append(_ext("cube", _steps(W, W, 1, step), 0.0, W - step, 0.004))
    P["glass"].append(_ext("cap", sbox(-W / 2 + step, -W / 2 + step, W / 2 - step, W / 2 - step), W - step - 0.001, W, 0.004))
    top = W + drop
    P["metal"].append(_cable("c", 0, 0, W, top - 0.02, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return P


def floor_lamp_aero_blade(H=1.60):
    """Floor lamp: a tall streamlined gloss blade, teardrop in section, with an opal LED strip down its
    trailing edge, on a teardrop base."""
    P = {"shell": [], "glass": [], "metal": []}
    sec = _teardrop(0.14, 0.05)
    P["shell"].append(_ext("blade", sec, 0.02, H, 0.012))
    P["glass"].append(pc.box("led", (0.006, 0.010, H - 0.16), (0.072, 0, 0.02 + (H - 0.02) / 2), 0.0))
    P["metal"].append(_ext("base", _teardrop(0.36, 0.26), 0.0, 0.021, 0.006))
    return P


def table_lamp_pixel_tower(H=0.44, step=0.03):
    """Table lamp: a tower of stacked opal glass blocks stepping in and out like pixels, on a polished
    square base."""
    P = {"glass": [], "metal": []}
    z = 0.02; k = 0
    while z < H - 0.01:
        h = min(0.06, H - z); w = 0.14 + step * ((k % 3) - 1)
        P["glass"].append(_ext(f"b{k}", sbox(-w / 2, -w / 2, w / 2, w / 2), z, z + h - 0.002, 0.003))
        z += h; k += 1
    P["metal"].append(_ext("base", sbox(-0.10, -0.10, 0.10, 0.10), 0.0, 0.021, 0.004))
    return P


def wall_light_aero(W=0.36):
    """Wall light: a horizontal streamlined gloss pod with up and down opal LED faces; underside at
    z = 0."""
    P = {"shell": [], "glass": []}
    td = _teardrop(W, 0.08)
    o = pc.extrude("pod", affinity.translate(td, 0, 0.05), 0.07, "XZ", -0.035, 0.012)
    P["shell"].append(o)
    P["glass"].append(_ext("up", td.buffer(-0.01).intersection(sbox(-W, -0.03, W, 0.03)), 0.091, 0.094, 0.0))
    P["glass"].append(_ext("dn", td.buffer(-0.01).intersection(sbox(-W, -0.03, W, 0.03)), 0.006, 0.009, 0.0))
    _move(P["glass"], (0, -0.035, 0))
    return _ground(P)


# ================================================================== BATH / DECOR / RUGS
def bathtub_aero(W=1.75, D=0.80, H=0.60):
    """Freestanding bathtub: a streamlined gloss shell, round at the backrest end and tapering at the
    tap end, with a rising back profile, on a recessed plinth."""
    P = {"ceramic": [], "base": []}
    pl = _teardrop(W, D)
    o = _ext("tub", pl, 0.05, H, 0.03)
    _cut(o, _ext("in", pl.buffer(-0.05), 0.13, H + 0.05, 0.04))
    P["ceramic"].append(o)
    P["base"].append(_ext("plinth", pl.buffer(-0.14), 0.0, 0.052, 0.003))
    return P


def vase_pixel(W=0.16, H=0.34, step=0.02):
    """Vase: a tall gloss vessel stepped in and out in square pixel tiers."""
    P = {"ceramic": []}
    z = 0.0; k = 0
    while z < H - 0.001:
        h = min(0.04, H - z); w = W - step * abs((k % 5) - 2)
        g = sbox(-w / 2, -w / 2, w / 2, w / 2)
        o = _ext(f"t{k}", g, z, z + h - 0.0005, 0.002)
        if z + h >= H - 0.001:
            _cut(o, _ext("mouth", sbox(-0.02, -0.02, 0.02, 0.02), z + 0.002, H + 0.05, 0.0))
        P["ceramic"].append(o); z += h; k += 1
    return P


def sculpture_aero_wing(L=0.60):
    """Sculpture: a streamlined gloss wing form rising from a slim polished pin on a gloss base."""
    P = {"shell": [], "metal": []}
    td = _teardrop(L, 0.08)
    o = _ext("wing", td, 0.0, 0.02, 0.008); _rot([o], "y", -18); _move([o], (0, 0, 0.32)); P["shell"].append(o)
    P["metal"].append(pc.cyl("pin", 0.006, 0.30, (0, 0, 0.02), 12, 0.0))
    P["shell"].append(_ext("base", _teardrop(0.22, 0.12), 0.0, 0.021, 0.006))
    return _ground(P)


def rug_pixel_field(W=2.00, D=1.40, step=0.10):
    """Rug: a field with stepped pixel corners and a scatter of square pixels fading across it in a
    second tone."""
    o = _steps(W, D, 2, step)
    rng = np.random.default_rng(9); px = []
    for i in range(int(W / step)):
        for j in range(int(D / step)):
            x = -W / 2 + step * (i + 0.5); y = -D / 2 + step * (j + 0.5)
            if rng.random() < 0.55 * (i / (W / step)) ** 2:
                px.append(sbox(x - step * 0.45, y - step * 0.45, x + step * 0.45, y + step * 0.45))
    acc = unary_union(px).intersection(o.buffer(-0.03)).buffer(0).simplify(0.0005)
    P = _quad(_rug(o, [("accent", acc, True)]), W, D)
    import bmesh
    for objs in P.values():
        for ob in objs:
            bm = bmesh.new(); bm.from_mesh(ob.data)
            bmesh.ops.dissolve_degenerate(bm, dist=1e-4, edges=bm.edges)
            bad = [f for f in bm.faces if f.calc_area() < 1e-8]
            if bad: bmesh.ops.delete(bm, geom=bad, context="FACES")
            bm.to_mesh(ob.data); ob.data.update(); bm.free()
    return P


def rug_aero_stream(W=2.40, D=1.60):
    """Rug: a rounded field crossed by three streamline bands tapering from one end to the other in
    second tones."""
    o = _rrect(W, D, 0.12)
    regs = []
    for k, (y, wd, key) in enumerate(((-D * 0.22, 0.20, "accent"), (0.0, 0.12, "accent2"), (D * 0.24, 0.16, "accent"))):
        regs.append((key, _teardrop(W * 0.95, wd, 0, y), True))
    return _quad(_rug(o, regs), W, D)
