"""Batch 63: futuristic, fifteenth set. Space-frame lattices of struts and nodes, and tension-cable
(tensegrity) structures. Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts
from fut_b52 import _ground


def _strut(name, a, b, r):
    return pc.tube(name, [a, b], [r, r], 10)


def _frame(name, nodes, edges, r, rn, P, key="metal", nkey=None):
    """A space frame: struts along edges and small spherical nodes at each used node."""
    seen = set()
    for k, (i, j) in enumerate(edges):
        if (min(i, j), max(i, j)) in seen:
            continue
        seen.add((min(i, j), max(i, j)))
        a, b = np.array(nodes[i], float), np.array(nodes[j], float)
        u = (b - a) / np.linalg.norm(b - a)
        P[key].append(_strut(f"{name}e{k}", tuple(a + u * rn * 0.6), tuple(b - u * rn * 0.6), r))  # ends hidden inside the nodes
    used = sorted({i for e in edges for i in e})
    for i in used:
        x, y, z = nodes[i]
        P[nkey or key].append(pc.lathe(f"{name}n{i}", [(0, z - rn), (rn * 0.7, z - rn * 0.7), (rn, z), (rn * 0.7, z + rn * 0.7), (0, z + rn)], 16))
        _move([P[nkey or key][-1]], (x, y, 0))


def _truss_box(W, D, z0, z1, inset=0.0):
    """Nodes and edges of a box truss with face diagonals on the long sides."""
    x0, x1, y0, y1 = -W / 2 + inset, W / 2 - inset, -D / 2 + inset, D / 2 - inset
    nodes = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7), (0, 5), (3, 6), (1, 6), (0, 7)]
    return nodes, edges


# ================================================================== LIVING
def sofa_spaceframe(W=2.30, D=0.92, H=0.72, seat_h=0.42):
    """Sofa: white upholstered seat and back cushions on a polished space-frame base of slim struts and
    ball nodes."""
    P = {"fabric": [], "metal": []}
    zt = 0.22
    nodes, edges = _truss_box(W - 0.10, D - 0.10, 0.012, zt - 0.012)
    _frame("f", nodes, edges, 0.008, 0.014, P)
    P["metal"].append(_ext("deck", _rrect(W - 0.06, D - 0.06, 0.03), zt - 0.004, zt + 0.012, 0.003))
    P["fabric"].append(_ext("seat", _rrect(W, D - 0.16, 0.05, 0, -0.06), zt + 0.012, seat_h, 0.04))
    b, _ = pc.soft_box("back", (W, 0.20, H - zt - 0.012), (0, D / 2 - 0.10, zt + 0.012 + (H - zt - 0.012) / 2), 0.05, 8, 0.012, 0.004, False)
    P["fabric"].append(b)
    return _ground(P)


def chair_spaceframe(W=0.80, D=0.82, H=0.74, seat_h=0.40):
    """Lounge chair: a white upholstered seat and back on a polished space-frame cube base."""
    P = {"fabric": [], "metal": []}
    zt = 0.20
    nodes, edges = _truss_box(W - 0.08, D - 0.08, 0.012, zt - 0.012)
    _frame("f", nodes, edges, 0.007, 0.013, P)
    P["metal"].append(_ext("deck", _rrect(W - 0.04, D - 0.04, 0.03), zt - 0.004, zt + 0.012, 0.003))
    P["fabric"].append(_ext("seat", _rrect(W, D - 0.14, 0.05, 0, -0.05), zt + 0.012, seat_h, 0.04))
    b, _ = pc.soft_box("back", (W, 0.18, H - zt - 0.012), (0, D / 2 - 0.09, zt + 0.012 + (H - zt - 0.012) / 2), 0.05, 8, 0.012, 0.004, False)
    P["fabric"].append(b)
    return _ground(P)


def coffee_tensegrity(W=1.00, D=0.60, H=0.38):
    """Coffee table: a clear glass top held on a tensegrity base, two polished T-frames hooked by thin
    steel cables so the top seems to float."""
    P = {"glass": [], "metal": []}
    t = 0.012; zt = H - t
    P["metal"].append(_ext("plate", _rrect(W * 0.80, D * 0.60, 0.03), 0.0, 0.016, 0.003))
    P["metal"].append(_ext("frame", _rrect(W * 0.80, D * 0.60, 0.03), zt - 0.016, zt, 0.003))
    x = W * 0.25
    P["metal"].append(_strut("up", (-x, 0, 0.016), (-x, 0, zt * 0.66), 0.012))
    P["metal"].append(_strut("arm", (-x, 0, zt * 0.66), (x * 0.4, 0, zt * 0.66), 0.012))
    P["metal"].append(_strut("dn", (x, 0, zt - 0.016), (x, 0, zt * 0.34), 0.012))
    P["metal"].append(_strut("arm2", (x, 0, zt * 0.34), (-x * 0.4, 0, zt * 0.34), 0.012))
    P["metal"].append(_strut("hook", (x * 0.4, 0, zt * 0.66), (-x * 0.4, 0, zt * 0.34), 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_strut(f"c{sx}{sy}", (sx * W * 0.38, sy * D * 0.28, 0.016), (sx * W * 0.38, sy * D * 0.28, zt - 0.016), 0.0018))
    P["glass"].append(_ext("top", _rrect(W, D, 0.04), zt, H, 0.002))
    return P


def side_spaceframe_cube(W=0.45, H=0.50):
    """Side table: a gloss top on a polished space-frame cube of struts with ball nodes."""
    P = {"shell": [], "metal": []}
    nodes, edges = _truss_box(W - 0.02, W - 0.02, 0.012, H - 0.03)
    _frame("f", nodes, edges, 0.006, 0.012, P)
    P["shell"].append(_ext("top", _rrect(W, W, 0.02), H - 0.03 + 0.004, H, 0.004))
    return _ground(P)


def console_tension(W=1.30, D=0.36, H=0.82):
    """Console: a gloss top on two slim polished A-legs braced by crossed steel tension cables along
    the back."""
    P = {"shell": [], "metal": []}
    P["shell"].append(_ext("top", _rrect(W, D, 0.01), H - 0.03, H, 0.004))
    for s in (-1, 1):
        x = s * (W / 2 - 0.08)
        P["metal"].append(_strut(f"a{s}f", (x, -D / 2 + 0.03, 0.008), (x, 0, H - 0.03), 0.010))
        P["metal"].append(_strut(f"a{s}b", (x, D / 2 - 0.03, 0.008), (x, 0, H - 0.03), 0.010))
        P["metal"].append(_strut(f"a{s}t", (x, -D / 2 + 0.03, 0.008), (x, D / 2 - 0.03, 0.008), 0.008))
    x = W / 2 - 0.08
    P["metal"].append(_strut("x1", (-x, D / 2 - 0.03, 0.012), (x, 0.0, H - 0.04), 0.0018))
    P["metal"].append(_strut("x2", (x, D / 2 - 0.03, 0.012), (-x, 0.0, H - 0.04), 0.0018))
    return _ground(P)


def bookcase_spaceframe(W=1.00, D=0.34, H=1.80, n=5):
    """Bookcase: gloss shelves held in a polished space-frame tower of slim struts with diagonal
    bracing and ball nodes."""
    P = {"shell": [], "metal": []}
    zs = np.linspace(0.012, H - 0.012, n)
    x0, x1, y0, y1 = -W / 2 + 0.012, W / 2 - 0.012, -D / 2 + 0.012, D / 2 - 0.012
    nodes = []; edges = []
    for k, z in enumerate(zs):
        nodes += [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        b = 4 * k
        edges += [(b, b + 1), (b + 1, b + 2), (b + 2, b + 3), (b + 3, b)]
        if k:
            a = 4 * (k - 1)
            edges += [(a, b), (a + 1, b + 1), (a + 2, b + 2), (a + 3, b + 3)]
            edges += [(a + 3, b + 2) if k % 2 else (a + 2, b + 3)]
            edges += [(a, b + 3) if k % 2 else (a + 3, b)]
            edges += [(a + 1, b + 2) if k % 2 else (a + 2, b + 1)]
    _frame("f", nodes, edges, 0.006, 0.012, P)
    for k, z in enumerate(zs[:-1]):
        P["shell"].append(pc.box(f"s{k}", (W - 0.05, D - 0.05, 0.016), (0, 0, z + 0.020), 0.003))
    P["shell"].append(pc.box("top", (W - 0.05, D - 0.05, 0.016), (0, 0, zs[-1] - 0.020), 0.003))
    return _ground(P)


def tv_unit_spaceframe(W=2.00, D=0.42, H=0.46):
    """Media unit: a gloss closed box with push-open fronts sitting in a low polished space-frame
    base."""
    P = {"shell": [], "door": [], "metal": []}
    zt = 0.12
    nodes, edges = _truss_box(W - 0.08, D - 0.06, 0.012, zt - 0.012)
    _frame("f", nodes, edges, 0.007, 0.013, P)
    P["shell"].append(pc.box("body", (W, D - 0.03, H - zt), (0, 0.015, zt + (H - zt) / 2), 0.006))
    n = 4; dw = (W - 0.02) / n
    for k in range(n):
        x = -(W - 0.02) / 2 + dw * (k + 0.5)
        P["door"].append(pc.box(f"d{k}", (dw - 0.006, 0.016, H - zt - 0.01), (x, -D / 2 + 0.008, zt + (H - zt) / 2), 0.002))
    return _ground(P)


# ================================================================== DINING / MAJLIS
def dining_spaceframe(W=1.90, D=0.95, H=0.75):
    """Dining table: a gloss top on a polished space-frame truss base, two pyramids joined by a
    spine."""
    P = {"top": [], "base": []}
    t = 0.04; zt = H - t
    P["top"].append(_ext("top", _rrect(W, D, 0.05), zt, H, 0.008))
    x = W * 0.30; a = D * 0.32
    nodes = [(-x - a, -a, zt - 0.012), (-x + a, -a, zt - 0.012), (-x + a, a, zt - 0.012), (-x - a, a, zt - 0.012), (-x, 0, 0.03),
             (x - a, -a, zt - 0.012), (x + a, -a, zt - 0.012), (x + a, a, zt - 0.012), (x - a, a, zt - 0.012), (x, 0, 0.03)]
    edges = [(0, 4), (1, 4), (2, 4), (3, 4), (5, 9), (6, 9), (7, 9), (8, 9), (0, 1), (1, 2), (2, 3), (3, 0), (5, 6), (6, 7), (7, 8), (8, 5), (4, 9), (1, 5), (2, 8)]
    _frame("f", nodes, edges, 0.012, 0.022, P, key="base")
    P["base"].append(pc.cyl("f0", 0.10, 0.008, (-x, 0, 0), 32, 0.002))
    P["base"].append(pc.cyl("f1", 0.10, 0.008, (x, 0, 0), 32, 0.002))
    return P


def dining_chair_spaceframe(W=0.48, D=0.52, H=0.82, seat_h=0.46):
    """Dining chair: a white upholstered seat and back pad on a polished space-frame of slim struts with
    ball nodes."""
    P = {"fabric": [], "metal": []}
    zs = seat_h - 0.04
    x, y = W / 2 - 0.03, D / 2 - 0.03
    nodes = [(-x, -y, 0.01), (x, -y, 0.01), (x, y, 0.01), (-x, y, 0.01), (-x, -y, zs), (x, -y, zs), (x, y, zs), (-x, y, zs), (-x, y + 0.02, H - 0.02), (x, y + 0.02, H - 0.02)]
    edges = [(0, 4), (1, 5), (2, 6), (3, 7), (4, 5), (5, 6), (6, 7), (7, 4), (0, 5), (3, 6), (7, 8), (6, 9), (8, 9), (0, 3), (1, 2)]
    _frame("f", nodes, edges, 0.007, 0.012, P)
    P["fabric"].append(_ext("seat", _rrect(W, D, 0.05), zs + 0.008, seat_h, 0.02))
    b = pc.extrude("back", _rrect(W - 0.04, 0.22, 0.04, 0, H - 0.15), 0.04, "XZ", y - 0.02, 0.015); P["fabric"].append(b)
    return _ground(P)


def majlis_tea_tension(Dm=0.70, H=0.32):
    """Majlis tea table: a round gloss tray top on a tension base, a polished ring foot and an upper ring
    joined by a circle of fine steel cables and one central strut."""
    P = {"shell": [], "metal": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("top", [(0, H - 0.03), (r, H - 0.03), (r, H), (r - 0.012, H), (r - 0.012, H - 0.012), (0, H - 0.012)], 96))
    P["metal"].append(_ring("foot", r * 0.62, 0.010, 0.010, 96, 12))
    P["metal"].append(_ring("up", r * 0.62, 0.010, H - 0.04, 96, 12))
    P["metal"].append(_strut("post", (0, 0, 0.0), (0, 0, H - 0.03), 0.018))
    for k in range(16):
        a = 2 * math.pi * k / 16; b = a + math.pi / 4
        P["metal"].append(_strut(f"c{k}", (r * 0.62 * math.cos(a), r * 0.62 * math.sin(a), 0.010), (r * 0.62 * math.cos(b), r * 0.62 * math.sin(b), H - 0.04), 0.0016))
    return P


# ================================================================== BEDROOM
def bed_spaceframe(mw=1.80, ml=2.00, H=1.05):
    """Bed: a gloss deck platform on a polished space-frame base with an upholstered headboard panel
    framed by a space-frame grid."""
    P = {"shell": [], "metal": [], "fabric": []}
    zt = 0.20; Wt = mw + 0.10
    nodes, edges = _truss_box(Wt - 0.20, ml - 0.20, 0.012, zt - 0.012)
    _frame("f", nodes, edges, 0.009, 0.016, P)
    P["shell"].append(_ext("deck", _rrect(Wt, ml + 0.04, 0.04, 0, -0.02), zt - 0.004, zt + 0.04, 0.006))
    yb = ml / 2 + 0.03
    hb = [(-Wt / 2 + 0.012, yb, zt + 0.04), (Wt / 2 - 0.012, yb, zt + 0.04), (Wt / 2 - 0.012, yb, H - 0.012), (-Wt / 2 + 0.012, yb, H - 0.012), (0, yb, H - 0.012), (0, yb, zt + 0.04)]
    _frame("h", hb, [(0, 3), (1, 2), (3, 4), (4, 2), (0, 5), (5, 1), (4, 5), (0, 4), (4, 1)], 0.008, 0.014, P)
    P["fabric"].append(pc.extrude("pad", _rrect(Wt - 0.12, H - zt - 0.14, 0.04, 0, (zt + 0.04 + H) / 2), 0.06, "XZ", yb - 0.04, 0.02))
    from modern_b36 import _bedding
    _ground(P)
    return _bedding(mw, ml, zt + 0.04 - 0.02 + 0.004, P)


def nightstand_spaceframe(W=0.46, D=0.40, H=0.50):
    """Bedside table: a gloss drawer box held in a polished space-frame cube."""
    P = {"shell": [], "door": [], "metal": []}
    nodes, edges = _truss_box(W - 0.02, D - 0.02, 0.012, H - 0.012)
    _frame("f", nodes, edges, 0.006, 0.012, P)
    P["shell"].append(pc.box("box", (W - 0.06, D - 0.06, H * 0.38), (0, 0, H - 0.03 - H * 0.19), 0.006))
    P["door"].append(pc.box("drw", (W - 0.08, 0.010, H * 0.34), (0, -(D - 0.06) / 2 - 0.004, H - 0.03 - H * 0.19), 0.002))
    P["shell"].append(pc.box("shelf", (W - 0.06, D - 0.06, 0.016), (0, 0, 0.10), 0.003))
    return _ground(P)


# ================================================================== LIGHTING
def pendant_spaceframe_ring(Dm=0.80, drop=0.9):
    """Pendant: a polished space-frame ring of triangulated struts with opal LED tubes along the lower
    chord, hung on three cables."""
    P = {"glass": [], "metal": []}
    R = Dm / 2; n = 12; h = 0.10
    lo = [(R * math.cos(2 * math.pi * k / n), R * math.sin(2 * math.pi * k / n), 0.02) for k in range(n)]
    hi = [((R - 0.04) * math.cos(2 * math.pi * (k + 0.5) / n), (R - 0.04) * math.sin(2 * math.pi * (k + 0.5) / n), 0.02 + h) for k in range(n)]
    nodes = lo + hi
    edges = [(k, n + k) for k in range(n)] + [((k + 1) % n, n + k) for k in range(n)] + [(n + k, n + (k + 1) % n) for k in range(n)]
    _frame("f", nodes, edges, 0.005, 0.010, P)
    for k in range(n):
        P["glass"].append(_strut(f"g{k}", lo[k], lo[(k + 1) % n], 0.010))
    top = 0.02 + h + drop
    for k in range(3):
        x, y, z = hi[4 * k]; a = math.atan2(y, x)
        P["metal"].append(pc.tube(f"c{k}", [(x, y, z), (0.045 * math.cos(a), 0.045 * math.sin(a), top - 0.021)], [0.0012, 0.0012], 8))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return _ground(P)


def floor_lamp_tension(H=1.55):
    """Floor lamp: a slim polished mast held upright on a disc foot by three fine steel tension cables
    to a small collar, an opal LED wand along the upper half."""
    P = {"glass": [], "metal": []}
    P["metal"].append(pc.lathe("foot", [(0, 0), (0.17, 0), (0.17, 0.012), (0.16, 0.02), (0, 0.02)], 96))
    P["metal"].append(pc.cyl("mast", 0.008, H * 0.55, (0, 0, 0.02), 16, 0.0))
    P["glass"].append(pc.cyl("wand", 0.014, H * 0.45 - 0.02, (0, 0, 0.02 + H * 0.55), 24, 0.004))
    P["metal"].append(pc.cyl("collar", 0.018, 0.02, (0, 0, H * 0.45), 24, 0.003))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(_strut(f"c{k}", (0.15 * math.cos(a), 0.15 * math.sin(a), 0.02), (0.016 * math.cos(a), 0.016 * math.sin(a), H * 0.45 + 0.01), 0.0015))
    return P


def table_lamp_spaceframe(H=0.40):
    """Table lamp: an opal glass cube glowing inside a polished space-frame cube of struts and ball
    nodes."""
    P = {"glass": [], "metal": []}
    w = H * 0.62
    nodes, edges = _truss_box(w, w, 0.012, H - 0.012)
    _frame("f", nodes, edges, 0.004, 0.009, P)
    P["glass"].append(_ext("cube", _rrect(w - 0.05, w - 0.05, 0.012), 0.035, H - 0.035, 0.006))
    return _ground(P)


def wall_light_spaceframe(W=0.30):
    """Wall light: a small polished triangulated space-frame bracket holding an opal glass rod; underside
    at z = 0."""
    P = {"glass": [], "metal": []}
    nodes = [(-W / 2, 0, 0.012), (W / 2, 0, 0.012), (0, 0, 0.14), (0, -0.10, 0.07)]
    _frame("f", nodes, [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)], 0.005, 0.010, P)
    P["glass"].append(_strut("rod", (-W / 2 + 0.02, -0.10, 0.07), (W / 2 - 0.02, -0.10, 0.07), 0.016))
    return _ground(P)


# ================================================================== DECOR / RUGS
def sculpture_tensegrity(H=0.40):
    """Sculpture: a tensegrity prism, three polished struts that never touch held in the air by fine steel
    cables between two triangular gloss plates."""
    P = {"metal": [], "shell": []}
    r = 0.10
    P["shell"].append(_ext("base", _soft(Polygon([(r * 1.3 * math.cos(2 * math.pi * k / 3), r * 1.3 * math.sin(2 * math.pi * k / 3)) for k in range(3)]), 0.02), 0.0, 0.02, 0.004))
    lo = [(r * math.cos(2 * math.pi * k / 3), r * math.sin(2 * math.pi * k / 3), 0.04) for k in range(3)]
    hi = [(r * math.cos(2 * math.pi * k / 3 + 2.4), r * math.sin(2 * math.pi * k / 3 + 2.4), H - 0.02) for k in range(3)]
    for k in range(3):
        P["metal"].append(_strut(f"s{k}", lo[k], hi[k], 0.008))
        P["metal"].append(_strut(f"c{k}", lo[k], hi[(k + 1) % 3], 0.0012))
        P["metal"].append(_strut(f"t{k}", hi[k], hi[(k + 1) % 3], 0.0012))
        P["metal"].append(_strut(f"b{k}", lo[k], lo[(k + 1) % 3], 0.0012))
        P["metal"].append(_strut(f"p{k}", (lo[k][0], lo[k][1], 0.02), lo[k], 0.0012))
    return P


def rug_lattice(W=2.00, D=1.40):
    """Rug: a rounded field with a triangulated lattice of fine lines in a second tone."""
    o = _rrect(W, D, 0.10)
    lines = []; s = 0.30
    for k in range(-12, 13):
        lines.append(LineString([(-W, k * s * 0.866 * 2 / 2 - W * 0.577), (W, k * s * 0.866 * 2 / 2 + W * 0.577)]))
        lines.append(LineString([(-W, k * s * 0.866 * 2 / 2 + W * 0.577), (W, k * s * 0.866 * 2 / 2 - W * 0.577)]))
    for k in range(-8, 9):
        lines.append(LineString([(-W, k * s * 0.866), (W, k * s * 0.866)]))
    import shapely, bmesh
    grid = unary_union([l.buffer(0.008, join_style=2) for l in lines]).intersection(o.buffer(-0.10))
    grid = shapely.set_precision(grid, 0.001).buffer(0).simplify(0.0008)
    P = _quad(_rug(o, [("accent", grid, True)]), W, D)
    for objs in P.values():
        for ob in objs:
            bm = bmesh.new(); bm.from_mesh(ob.data)
            bmesh.ops.dissolve_degenerate(bm, dist=1e-4, edges=bm.edges)
            ng = [f for f in bm.faces if len(f.verts) > 3 and abs(f.normal.z) > 0.99]
            if ng: bmesh.ops.triangulate(bm, faces=ng, quad_method="BEAUTY", ngon_method="BEAUTY")
            bad = [f for f in bm.faces if 2 * f.calc_area() / max(e.calc_length() for e in f.edges) < 2e-5]
            if bad: bmesh.ops.delete(bm, geom=bad, context="FACES")
            bm.to_mesh(ob.data); ob.data.update(); bm.free()
    return P
