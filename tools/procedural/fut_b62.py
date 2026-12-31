"""Batch 62: futuristic, fourteenth set. Faceted low-poly forms, helix and twisted stacks.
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
from fut_b52 import _ground


def _facet(name, prof, n, rot=0.0):
    """A faceted solid of revolution: a lathe with only n sides, so it reads as cut planes."""
    o = pc.lathe(name, prof, n)
    if rot:
        _rot([o], "z", rot)
    return o


def _helix(name, R, z0, z1, turns, r, n=160, phase=0.0):
    pts = [(R * math.cos(phase + 2 * math.pi * turns * t), R * math.sin(phase + 2 * math.pi * turns * t), z0 + (z1 - z0) * t) for t in np.linspace(0, 1, n)]
    return pc.tube(name, pts, [r] * len(pts), 10)


def _twist(name, outline, z0, z1, n, deg, gap=0.004, bev=0.003):
    """A stack of n slabs of one outline, each turned deg on the one below."""
    out = []; h = (z1 - z0) / n
    for k in range(n):
        o = _ext(f"{name}{k}", outline, z0 + k * h, z0 + (k + 1) * h - (gap if k < n - 1 else 0.0), bev)
        _rot([o], "z", deg * k); out.append(o)
    return out


# ================================================================== LIVING
def sofa_faceted(W=2.30, D=0.95, H=0.72, seat_h=0.42):
    """Sofa: an upholstered body cut into flat facets like a low-poly sculpture, with facetted arms
    and back, on a recessed gloss plinth."""
    P = {"fabric": [], "base": []}
    zb = 0.06
    seat = Polygon([(-W / 2 + 0.22, -D / 2), (W / 2 - 0.22, -D / 2), (W / 2 - 0.20, D / 2 - 0.22), (-W / 2 + 0.20, D / 2 - 0.22)])
    P["fabric"].append(_ext("seat", seat, zb, seat_h, 0.012))
    back = Polygon([(-W / 2 + 0.06, D / 2 - 0.24), (W / 2 - 0.06, D / 2 - 0.24), (W / 2 - 0.02, D / 2), (-W / 2 + 0.02, D / 2)])
    b = _ext("back", back, zb, H, 0.012); P["fabric"].append(b)
    for s in (-1, 1):
        arm = Polygon([(s * (W / 2 - 0.24), -D / 2 + 0.02), (s * (W / 2 - 0.02), -D / 2 + 0.08), (s * (W / 2), D / 2 - 0.24), (s * (W / 2 - 0.22), D / 2 - 0.24)])
        P["fabric"].append(_ext(f"arm{s}", arm, zb, seat_h + 0.16, 0.012))
    P["base"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.04), 0.0, zb + 0.002, 0.003))
    return P


def chair_faceted(W=0.84, D=0.82, H=0.76, seat_h=0.40):
    """Lounge chair: a gloss low-poly faceted tub, a flat hexagonal plan with sloped cut facets, with a
    white upholstered seat pad."""
    P = {"shell": [], "fabric": []}
    R = W / 2
    tub = _facet("tub", [(0, 0), (R * 0.70, 0), (R * 0.70, 0.004), (R, H * 0.55), (R * 0.96, H), (R * 0.84, H), (R * 0.88, H * 0.55), (R * 0.58, 0.10), (0, 0.10)], 7, 90 / 7)
    _cut(tub, pc.box("open", (W * 0.86, D, H), (0, -D * 0.52, seat_h + H / 2), 0.0))
    P["shell"].append(tub)
    P["fabric"].append(_facet("seat", [(0, 0.10), (R * 0.84, 0.10), (R * 0.86, seat_h - 0.02), (R * 0.82, seat_h), (0, seat_h)], 7, 90 / 7))
    return P


def coffee_faceted_gem(W=1.00, H=0.36):
    """Coffee table: a gloss faceted gem block with a flat top and cut sloping facets down to a
    smaller base."""
    P = {"shell": []}
    R = W / 2
    P["shell"].append(_facet("gem", [(0, 0), (R * 0.60, 0), (R * 0.95, H * 0.55), (R, H - 0.02), (R * 0.97, H), (0, H)], 8, 22.5))
    return P


def side_helix_column(Dm=0.42, H=0.52):
    """Side table: a gloss disc top on a column of two polished helix rods twisting round each other,
    on a round foot."""
    P = {"shell": [], "metal": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("top", [(0, H - 0.024), (r, H - 0.024), (r, H - 0.005), (r - 0.005, H), (0, H)], 96))
    P["shell"].append(pc.lathe("foot", [(0, 0), (0.16, 0), (0.16, 0.012), (0.15, 0.02), (0, 0.02)], 96))
    for k in range(2):
        P["metal"].append(_helix(f"h{k}", 0.05, 0.02, H - 0.024, 1.25, 0.011, 140, math.pi * k))
    return P


def console_faceted(W=1.30, D=0.38, H=0.82):
    """Console: a gloss top on two faceted solid legs each cut like a low-poly wedge, wide at the top
    and narrow at the floor."""
    P = {"shell": []}
    P["shell"].append(_ext("top", _rrect(W, D, 0.01), H - 0.03, H, 0.004))
    for s in (-1, 1):
        x = s * (W / 2 - 0.14)
        prof = Polygon([(x - 0.12, H - 0.03), (x + 0.12, H - 0.03), (x + 0.04 * s + 0.04, 0.0), (x + 0.04 * s - 0.04, 0.0)])
        P["shell"].append(pc.extrude(f"leg{s}", prof, D - 0.04, "XZ", 0.0, 0.004))
    return P


def bookcase_twist_stack(W=0.60, H=1.70):
    """Bookcase: a column of open square gloss box shelves, each turned a few degrees on the one below so
    the stack twists."""
    P = {"shell": []}
    n = 6; h = H / n
    for k in range(n):
        o = pc.box(f"b{k}", (W, W, h - 0.004), (0, 0, k * h + (h - 0.004) / 2), 0.006)
        _cut(o, pc.box(f"c{k}", (W - 0.04, W + 0.1, h - 0.044), (0, 0, k * h + (h - 0.004) / 2), 0.0))
        _rot([o], "z", 9 * k); P["shell"].append(o)
    return P


def tv_unit_faceted(W=2.00, D=0.44, H=0.46):
    """Media unit: a gloss low unit whose push-open fronts are cut into faceted low-poly triangles, on a
    recessed plinth."""
    P = {"shell": [], "door": [], "base": []}
    zb = 0.06
    P["base"].append(_ext("plinth", _rrect(W - 0.24, D - 0.14, 0.02), 0.0, zb + 0.002, 0.003))
    P["shell"].append(pc.box("body", (W, D - 0.03, H - zb), (0, 0.015, zb + (H - zb) / 2), 0.006))
    n = 4; dw = (W - 0.02) / n
    for k in range(n):
        x = -(W - 0.02) / 2 + dw * (k + 0.5)
        P["door"].append(pc.box(f"d{k}", (dw - 0.006, 0.02, H - zb - 0.01), (x, -D / 2 + 0.01, zb + (H - zb) / 2), 0.002))
        for j, (a, b, c) in enumerate((((-1, -1), (1, -1), (0, 1)), ((-1, 1), (0, 1), (-1, -1)), ((1, 1), (1, -1), (0, 1)))):
            tri = Polygon([(x + p[0] * (dw / 2 - 0.02), zb + (H - zb) / 2 + p[1] * ((H - zb) / 2 - 0.02)) for p in (a, b, c)]).buffer(-0.006)
            if not tri.is_empty:
                o = pc.extrude(f"f{k}{j}", tri, 0.008, "XZ", -D / 2 - 0.003 - 0.004 * j, 0.002); P["door"].append(o)
    return P


# ================================================================== DINING / MAJLIS
def dining_faceted_base(W=1.90, D=0.95, H=0.75):
    """Dining table: a gloss top on two faceted low-poly gloss pedestal bases."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _rrect(W, D, 0.05), H - 0.04, H, 0.008))
    for s in (-1, 1):
        o = _facet(f"b{s}", [(0, 0), (0.24, 0), (0.24, 0.006), (0.08, H * 0.45), (0.20, H - 0.04 - 0.001), (0, H - 0.04 - 0.001)], 6, 30)
        _move([o], (s * W * 0.28, 0, 0)); P["base"].append(o)
    return P


def dining_chair_faceted(W=0.50, D=0.54, H=0.82, seat_h=0.46):
    """Dining chair: a gloss faceted shell, seat and back cut as flat planes meeting at sharp creases, with
    a white seat pad, on four slim splayed legs."""
    P = {"shell": [], "fabric": [], "metal": []}
    zs = seat_h - 0.03
    P["shell"].append(_ext("seat", Polygon([(-W / 2, -D / 2 + 0.02), (W / 2, -D / 2 + 0.02), (W / 2 - 0.02, D / 2 - 0.06), (-W / 2 + 0.02, D / 2 - 0.06)]), zs - 0.012, zs, 0.002))
    P["fabric"].append(_ext("pad", Polygon([(-W / 2 + 0.02, -D / 2 + 0.04), (W / 2 - 0.02, -D / 2 + 0.04), (W / 2 - 0.04, D / 2 - 0.08), (-W / 2 + 0.04, D / 2 - 0.08)]), zs, seat_h, 0.008))
    bk = Polygon([(-W / 2 + 0.02, seat_h), (W / 2 - 0.02, seat_h), (W / 2, H - 0.08), (W / 2 - 0.08, H), (-W / 2 + 0.08, H), (-W / 2, H - 0.08)])
    o = pc.extrude("back", bk, 0.014, "XZ", D / 2 - 0.06, 0.002); _rot([o], "x", -10, about=(0, D / 2 - 0.06, seat_h)); P["shell"].append(o)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = (sx * (W / 2 - 0.06), sy * (D / 2 - 0.10), zs - 0.012); b = (sx * (W / 2 - 0.03), sy * (D / 2 - 0.06), 0.008)
            P["metal"].append(pc.tube(f"l{sx}{sy}", [a, b], [0.009, 0.009], 12))
    return _ground(P)


def majlis_tea_faceted(Dm=0.70, H=0.32):
    """Majlis tea table: a low gloss faceted octagonal drum with a flat top."""
    P = {"shell": []}
    r = Dm / 2
    P["shell"].append(_facet("d", [(0, 0), (r * 0.80, 0), (r, H * 0.5), (r, H - 0.01), (r - 0.01, H), (0, H)], 8, 22.5))
    return P


# ================================================================== BEDROOM
def bed_faceted_headboard(mw=1.80, ml=2.00, H=1.15):
    """Bed: an upholstered base and a headboard of faceted upholstered triangles, like a low-poly
    relief, on a recessed plinth."""
    P = {"fabric": [], "base": []}
    zp = 0.10; Wt = mw + 0.16
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.08), 0.0, zp + 0.002, 0.003))
    c, _ = pc.soft_box("base", (Wt, ml + 0.08, 0.22), (0, -0.04, zp + 0.11), 0.03, 8, 0.01, 0.004, False); P["fabric"].append(c)
    yb = ml / 2 + 0.04; nx = 6; nz = 3
    xs = np.linspace(-Wt / 2, Wt / 2, nx + 1); zs = np.linspace(zp, H, nz + 1)
    for i in range(nx):
        for j in range(nz):
            x0, x1, z0, z1 = xs[i], xs[i + 1], zs[j], zs[j + 1]
            for k, tri in enumerate(((x0, z0, x1, z0, x0, z1), (x1, z0, x1, z1, x0, z1))):
                t = Polygon([(tri[0], tri[1]), (tri[2], tri[3]), (tri[4], tri[5])]).buffer(-0.004)
                d = 0.05 + 0.02 * ((i + j + k) % 3)
                P["fabric"].append(pc.extrude(f"t{i}{j}{k}", t, d, "XZ", yb + 0.04 - d / 2, 0.006))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.22 - 0.04, P)


def nightstand_faceted(W=0.46, H=0.50):
    """Bedside table: a gloss faceted pentagonal prism with a push-open drawer."""
    P = {"shell": [], "door": []}
    R = W / 2
    o = _facet("body", [(0, 0), (R * 0.86, 0), (R, H * 0.5), (R * 0.92, H), (0, H)], 5, 18)
    P["shell"].append(o)
    ap = R * 0.965 * math.cos(math.pi / 5)
    P["door"].append(pc.box("drw", (R * 0.90, 0.012, H * 0.22), (0, -ap - 0.002, H * 0.72), 0.002))
    return P


# ================================================================== LIGHTING
def pendant_helix(Dm=0.40, drop=0.9):
    """Pendant: an opal LED tube wound as an open helix around a vertical axis, on one cable."""
    P = {"glass": [], "metal": []}
    h = Dm * 0.9
    P["glass"].append(_helix("hx", Dm / 2 - 0.012, 0.012, h, 3.0, 0.012, 240))
    P["metal"].append(pc.cyl("hub", 0.02, 0.03, (0, 0, h - 0.01), 24, 0.004))
    P["metal"].append(pc.tube("arm", [(0, 0, h + 0.005), (Dm / 2 - 0.012, 0, h)], [0.004, 0.004], 8))
    P["metal"].append(_cable("c", 0, 0, h + 0.018, h + drop, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.05, 0.02, (0, 0, h + drop), 48, 0.003))
    return _ground(P)


def pendant_faceted_drop(Dm=0.30, drop=1.0):
    """Pendant: a faceted opal glass drop like a cut gem, on one cable."""
    P = {"glass": [], "metal": []}
    r = Dm / 2; h = Dm * 1.1
    P["glass"].append(_facet("g", [(0, 0), (r * 0.30, h * 0.10), (r, h * 0.45), (r * 0.50, h * 0.92), (0, h)], 8, 22.5))
    P["metal"].append(pc.cyl("cap", 0.03, 0.02, (0, 0, h - 0.004), 24, 0.003))
    P["metal"].append(_cable("c", 0, 0, h + 0.014, h + drop, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.05, 0.02, (0, 0, h + drop), 48, 0.003))
    return P


def floor_lamp_helix(H=1.50):
    """Floor lamp: an opal LED tube wound as a tall slim helix round a polished rod, on a round foot."""
    P = {"glass": [], "metal": []}
    P["metal"].append(pc.lathe("foot", [(0, 0), (0.15, 0), (0.15, 0.012), (0.14, 0.02), (0, 0.02)], 96))
    P["metal"].append(pc.cyl("rod", 0.008, H - 0.02, (0, 0, 0.02), 16, 0.0))
    P["glass"].append(_helix("hx", 0.08, 0.10, H - 0.02, 5.0, 0.012, 300))
    return P


def table_lamp_faceted(H=0.42):
    """Table lamp: a faceted opal glass gem shade on a faceted gloss base."""
    P = {"glass": [], "shell": []}
    zb = H * 0.40
    P["shell"].append(_facet("base", [(0, 0), (0.08, 0), (0.06, zb), (0, zb)], 6, 30))
    r = 0.13
    P["glass"].append(_facet("shade", [(0, zb - 0.002), (0.04, zb - 0.002), (r, zb + (H - zb) * 0.45), (r * 0.70, H), (0, H)], 6, 30))
    return P


def wall_light_faceted(W=0.24):
    """Wall light: a faceted gloss half-gem on the wall with an opal LED glowing from its cut edges;
    underside at z = 0."""
    P = {"shell": [], "light": []}
    r = W / 2
    o = _facet("gem", [(0, 0), (r, 0), (r * 0.6, 0.06), (0, 0.08)], 6, 30)
    _rot([o], "x", 90); _move([o], (0, 0, r)); P["shell"].append(o)
    l = pc.cyl("glow", r + 0.004, 0.006, (0, 0, 0), 6, 0.0); _rot([l], "z", 30); _rot([l], "x", 90); _move([l], (0, 0.004, r)); P["light"].append(l)
    return _ground(P)


# ================================================================== BATH / DECOR / RUGS
def mirror_faceted(W=0.70, H=0.90):
    """Wall mirror: an irregular faceted polygon mirror like a cut gem on a gloss backing plate; underside
    at z = 0."""
    P = {"glass": [], "shell": []}
    pts = [(0, 0), (W * 0.36, H * 0.06), (W / 2, H * 0.42), (W * 0.40, H * 0.86), (0, H), (-W * 0.42, H * 0.84), (-W / 2, H * 0.36), (-W * 0.30, H * 0.05)]
    pg = Polygon(pts)
    P["glass"].append(pc.extrude("mirror", pg, 0.006, "XZ", -0.01))
    P["shell"].append(pc.extrude("back", pg.buffer(-0.02, join_style=2), 0.02, "XZ", 0.003, 0.003))
    return _ground(P)


def vase_faceted(H=0.32):
    """Vase: a gloss ceramic vessel cut into flat facets like a low-poly gem, with a small mouth."""
    P = {"ceramic": []}
    o = _facet("v", [(0, 0), (0.06, 0), (0.10, H * 0.40), (0.07, H * 0.85), (0.03, H), (0.022, H), (0.022, 0.02), (0, 0.02)], 7, 0)
    P["ceramic"].append(o)
    return P


def sculpture_helix_pair(H=0.44):
    """Sculpture: two polished helix ribbons twisting round each other on a gloss disc base."""
    P = {"metal": [], "shell": []}
    P["shell"].append(pc.cyl("base", 0.08, 0.03, (0, 0, 0), 48, 0.006))
    for k in range(2):
        P["metal"].append(_helix(f"h{k}", 0.05, 0.03, H, 1.5, 0.007, 160, math.pi * k))
    return P


def rug_faceted(W=2.00, D=1.40):
    """Rug: a rounded field with a low-poly triangle pattern in a second tone."""
    o = _rrect(W, D, 0.10)
    rng = np.random.default_rng(7); regs = []
    xs = np.linspace(-W / 2 + 0.10, W / 2 - 0.10, 7); ys = np.linspace(-D / 2 + 0.10, D / 2 - 0.10, 5)
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            if rng.random() < 0.5:
                t = Polygon([(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i], ys[j + 1])]) if (i + j) % 2 else Polygon([(xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])])
                regs.append(t.buffer(-0.02, join_style=2))
    return _quad(_rug(o, [("accent", unary_union(regs), True)]), W, D)
