"""Batch 41: contemporary, fourth set (living, majlis, dining, office, entrance, kids).
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill, _ribs
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _rrect(w, d, r, cx=0.0, cy=0.0):
    return sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2).buffer(-r, quad_segs=12).buffer(r, quad_segs=12)


def _oval(w, d, cx=0.0, cy=0.0):
    return affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=64), w / 2, d / 2), cx, cy)


# ================================================================== SEATING
def sofa_floor_majlis(W=2.40, D=0.85, H=0.62, seat_h=0.36):
    """Low contemporary majlis sofa: a thick rounded floor-level seat cushion on a slim oak
    plinth, a deep rounded back bolster and two rounded end bolsters."""
    P = {"fabric": [], "cushion": [], "wood": []}
    P["wood"].append(_ext("plinth", _rrect(W - 0.04, D - 0.04, 0.06), 0, 0.08, 0.003))
    c, ws = pc.soft_box("seat", (W, D, seat_h - 0.08), (0, 0, 0.08 + (seat_h - 0.08) / 2 + 0.001), 0.05, 10, 0.02, 0.008)
    P["fabric"] += [c] + ws
    b = pc.cyl("back", 0.13, W - 0.30, (0, 0, 0), 48, 0.03); _rot([b], "y", 90); _move([b], (-(W - 0.30) / 2, D / 2 - 0.14, seat_h + 0.13)); P["cushion"].append(b)
    for s in (-1, 1):
        e = pc.cyl(f"end{s}", 0.11, D - 0.32, (0, 0, 0), 48, 0.03); _rot([e], "x", 90); _move([e], (s * (W / 2 - 0.12), (D - 0.32) / 2 - 0.13, seat_h + 0.11)); P["cushion"].append(e)
    return P


def chair_lounge_tilt(W=0.78, D=0.86, H=0.76, seat_h=0.38):
    """Lounge chair: one soft upholstered body with a rounded tilted back and low rounded arms,
    on a recessed swivel-free oak disc base."""
    P = {"fabric": [], "cushion": [], "base": []}
    pl = _rrect(W, D, 0.22)
    P["base"].append(pc.cyl("disc", 0.26, 0.06, (0, 0, 0), 64, 0.004))
    P["fabric"].append(_ext("body", pl, 0.06, seat_h - 0.12, 0.04))
    ring = pl.difference(_rrect(W - 0.30, D - 0.22, 0.10, 0, -0.04)).difference(sbox(-W, -D, W, -D / 2 + 0.12))
    a = _ext("arms", _soft(ring, 0.03), seat_h - 0.12, H, 0.015)
    co = np.array([v.co[:] for v in a.data.vertices]); top = co[:, 2] > seat_h
    k = np.clip((co[:, 1] + D / 2 - 0.12) / (D - 0.12), 0, 1) ** 1.6
    co[top, 2] = seat_h + (co[top, 2] - seat_h) * (0.40 + 0.60 * k[top])
    a.data.vertices.foreach_set("co", co.ravel()); a.data.update(); P["fabric"].append(a)
    P["cushion"].append(_ext("seat", _soft(_rrect(W - 0.31, D - 0.24, 0.10, 0, -0.05), 0.04), seat_h - 0.12 + 0.001, seat_h, 0.035))
    return P


def ottoman_oval_tufted(W=1.10, D=0.70, H=0.42):
    """Ottoman: an oval upholstered top with a soft crowned seat, on a slightly smaller oval
    oak plinth."""
    P = {"fabric": [], "wood": []}
    P["wood"].append(_ext("plinth", _oval(W - 0.10, D - 0.10), 0, 0.08, 0.004))
    P["fabric"].append(_ext("top", _oval(W, D), 0.08, H, 0.06))
    return P


def bar_chair_round_back(W=0.48, D=0.50, H=0.66, seat_h=0.46):
    """Desk or vanity chair: a round upholstered seat with a low curved back band on four slim
    splayed oak legs."""
    P = {"fabric": [], "wood": []}
    zs = seat_h - 0.07
    for k in range(4):
        a = math.radians(45 + 90 * k); r = W / 2 - 0.06
        P["wood"].append(pc.tube(f"l{k}", [(r * 1.18 * math.cos(a), r * 1.18 * math.sin(a), 0), (r * math.cos(a), r * math.sin(a), zs + 0.005)], [0.012, 0.016], 16))
    P["fabric"].append(_ext("seat", Point(0, 0).buffer(W / 2, quad_segs=32), zs, seat_h, 0.025))
    R = W / 2 - 0.02
    arc = [(R * math.cos(a), R * math.sin(a)) for a in np.linspace(math.radians(25), math.radians(155), 30)]
    P["fabric"].append(_ext("back", LineString(arc).buffer(0.025, cap_style=1, quad_segs=8), seat_h + 0.002, H, 0.02))
    return P


# ================================================================== TABLES
def coffee_round_split_level(Dm=1.00, H=0.38):
    """Coffee table: a round top in two half-discs at two heights on a solid round drum base,
    the lower half recessed by 6 cm."""
    P = {"top": [], "base": []}
    R = Dm / 2
    P["base"].append(pc.cyl("drum", R * 0.55, H - 0.10, (0, 0, 0), 96, 0.004))
    for s, z in ((1, H), (-1, H - 0.06)):
        half = Point(0, 0).buffer(R, quad_segs=64).intersection(sbox(-R, 0, R, R) if s > 0 else sbox(-R, -R, R, 0))
        half = half.buffer(-0.003) if s < 0 else half
        P["top"].append(_ext(f"top{s}", half, z - 0.04, z, 0.004))
    P["base"].append(pc.cyl("riser", R * 0.55, 0.0201, (0, 0, H - 0.1001), 96, 0.0))
    return P


def side_table_ring_legs(Dm=0.45, H=0.52):
    """Side table: a round top on three bent oak legs that sweep inward and meet a lower ring."""
    P = {"top": [], "wood": []}
    R = Dm / 2
    P["top"].append(pc.cyl("top", R, 0.025, (0, 0, H - 0.025), 96, 0.004))
    ring = pc.extrude("ring", Point(0, 0).buffer(R * 0.62, quad_segs=48).difference(Point(0, 0).buffer(R * 0.62 - 0.02, quad_segs=48)), 0.02, "XY", 0.15, 0.003)
    P["wood"].append(ring)
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        pts = [(R * 0.80 * math.cos(a), R * 0.80 * math.sin(a), H - 0.026), (R * 0.70 * math.cos(a), R * 0.70 * math.sin(a), 0.30), (R * 0.61 * math.cos(a), R * 0.61 * math.sin(a), 0.15), (R * 0.75 * math.cos(a), R * 0.75 * math.sin(a), 0.0)]
        P["wood"].append(pc.tube(f"leg{k}", pts, [0.013] * 4, 16))
    return P


def dining_oval_slab_base(W=2.00, D=1.05, H=0.75):
    """Dining table: an oval top on a single long rounded slab base (a pill-plan solid wall),
    set well in from the ends."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _oval(W, D), H - 0.035, H, 0.004))
    P["base"].append(_ext("slab", _pill(W * 0.55, 0.20), 0.0, H - 0.036, 0.006))
    return P


def desk_floating_shelf(W=1.20, D=0.50, H=0.75):
    """Wall desk: a rounded-corner shelf desk hung on the wall with a slim drawer under the
    front, a rounded upstand at the back and a slim wall cable cover running down to the floor;
    z = 0 at the floor (fixings at 75 cm)."""
    P = {"wood": []}
    P["wood"].append(_ext("top", _rrect(W, D, 0.06), H - 0.03, H, 0.004))
    P["wood"].append(_ext("drawer", _rrect(W * 0.5, D * 0.7, 0.04, 0, -0.03), H - 0.10, H - 0.031, 0.003))
    P["wood"].append(pc.box("upstand", (W - 0.12, 0.02, 0.06), (0, D / 2 - 0.01, H + 0.03), 0.006))
    P["wood"].append(pc.box("cleat", (W - 0.20, 0.02, 0.10), (0, D / 2 - 0.011, H - 0.08), 0.003))
    P["wood"].append(pc.box("trunk", (0.06, 0.02, H - 0.10), (W * 0.30, D / 2 - 0.011, (H - 0.10) / 2), 0.003))  # wall cable cover from desk to floor
    return P


# ================================================================== STORAGE / ENTRANCE
def console_curved_wall(W=1.40, D=0.36, H=0.82):
    """Console: a curved-front solid panel console (the front bows out in plan) with a thin top
    and an open recessed shelf near the floor."""
    P = {"top": [], "body": []}
    bow = 0.08
    xs = np.linspace(-W / 2, W / 2, 49)
    front = [(x, -D / 2 - bow * (1 - (2 * x / W) ** 2) + bow / 2) for x in xs]
    plan = Polygon(front + [(W / 2, D / 2), (-W / 2, D / 2)])
    P["top"].append(_ext("top", plan.buffer(0.005, join_style=2), H - 0.03, H, 0.003))
    shell = plan.difference(plan.buffer(-0.025, join_style=2)).difference(sbox(-W, D / 2 - 0.03, W, D))
    b = _ext("shell", shell, 0.0, H - 0.031, 0.002)
    _cut(b, pc.box("open", (W * 0.7, D * 2, 0.20), (0, -D / 2, 0.20), 0.0)); P["body"].append(b)
    P["body"].append(_ext("shelf", plan.buffer(-0.026, join_style=2), 0.08, 0.10, 0.002))
    return P


def hall_cabinet_pill_doors(W=1.00, D=0.38, H=1.00, plinth=0.07):
    """Hall cabinet: a box with two doors whose fronts carry a raised pill-shaped panel, a thin
    top and a recessed plinth."""
    P = {"body": [], "base": [], "relief": []}
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.06, plinth), (0, 0.01, plinth / 2), 0.0))
    b = pc.box("case", (W, D, H - plinth), (0, 0, plinth + (H - plinth) / 2), 0.003)
    _cut(b, pc.box("g", (0.006, 0.02, H - plinth - 0.04), (0, -D / 2, plinth + (H - plinth) / 2), 0.0)); P["body"].append(b)
    for s in (-1, 1):
        pl = _pill(H - plinth - 0.14, W / 2 - 0.12); pl = affinity.rotate(pl, 90, origin=(0, 0))
        o = pc.extrude(f"pill{s}", pl, 0.012, "XZ", -D / 2 - 0.006, 0.004); _move([o], (s * W / 4, 0, plinth + (H - plinth) / 2)); P["relief"].append(o)
    return P


def mirror_round_shelf_ledge(Dm=0.70):
    """Entrance mirror: a round mirror with a slim rounded oak ledge shelf crossing its lower
    third."""
    P = {"glass": [], "wood": []}
    R = Dm / 2
    P["glass"].append(pc.extrude("glass", Point(0, R).buffer(R, quad_segs=64), 0.006, "XZ", 0.0))
    P["wood"].append(_ext("ledge", _pill(Dm * 0.92, 0.12, 0, -0.06), R * 0.55, R * 0.55 + 0.025, 0.003))
    return P


def bookcase_arched_niches(W=1.00, D=0.32, H=1.90, n=3):
    """Bookcase: a solid case with three stacked open niches, each with an arched top, painted
    inside; on a recessed plinth."""
    P = {"body": [], "base": []}
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.04, 0.06), (0, 0.01, 0.03), 0.0))
    b = pc.box("case", (W, D, H - 0.06), (0, 0, 0.06 + (H - 0.06) / 2), 0.003)
    nh = (H - 0.06 - 0.04 * (n + 1)) / n
    for k in range(n):
        z0 = 0.06 + 0.04 + k * (nh + 0.04); w = W - 0.10
        shp = sbox(-w / 2, z0, w / 2, z0 + nh - w / 2).union(Point(0, z0 + nh - w / 2).buffer(w / 2, quad_segs=32).intersection(sbox(-w, z0 + nh - w / 2, w, z0 + nh)))
        cutter = pc.extrude(f"n{k}", shp, D, "XZ", -0.02)
        _cut(b, cutter)
    P["body"].append(b)
    return P


# ================================================================== LIGHTING / DECOR
def floor_lamp_arc_globe(H=1.90, reach=1.10):
    """Arc floor lamp: a slim brass arc from a round travertine base ending in an opal globe."""
    P = {"metal": [], "base": [], "glass": []}
    P["base"].append(pc.cyl("base", 0.17, 0.05, (0, 0, 0), 64, 0.008))
    pts = [(0, 0, 0.05), (0, 0, H * 0.6)] + [(reach * (1 - math.cos(a)) * 0.9, 0, H * 0.6 + (H * 0.35) * math.sin(a)) for a in np.linspace(0.3, math.pi / 2, 8)] + [(reach, 0, H * 0.93), (reach + 0.05, 0, H * 0.86)]
    P["metal"].append(pc.tube("arc", pts, [0.008] * len(pts), 16))
    P["glass"].append(pc.sphere("globe", 0.12, (reach + 0.06, 0, H * 0.86 - 0.12), 48))
    return P


def pendant_tiered_rings(Dm=0.60, n=3, drop=0.9):
    """Pendant: three concentric soft-section opal rings stepped down in height, LED, on a thin
    suspension."""
    P = {"glass": [], "base": []}
    for k in range(n):
        R = Dm / 2 * (1 - 0.25 * k); z = 0.12 * k
        rg = pc.extrude(f"r{k}", Point(0, 0).buffer(R, quad_segs=64).difference(Point(0, 0).buffer(R - 0.03, quad_segs=64)), 0.03, "XY", z + 0.015, 0.012)
        P["glass"].append(rg)
        for a in (0, 2.09, 4.19):
            P["base"].append(_cable(f"c{k}{a:.1f}", (R - 0.015) * math.cos(a + k), (R - 0.015) * math.sin(a + k), z + 0.03, 0.12 * n + drop, 0.0012))
    P["base"].append(_canopy("canopy", 0.12 * n + drop, 0.06, 0.025))
    return P


def table_lamp_cone_shade(H=0.50):
    """Table lamp: a solid ceramic cylinder base with a soft rounded top and a wide shallow cone
    linen shade."""
    P = {"base": [], "shade": [], "metal": []}
    P["base"].append(pc.lathe("body", [(0, 0), (0.07, 0), (0.07, 0.22), (0.06, 0.245), (0.02, 0.25), (0, 0.25)], 64, smooth_angle=50))
    P["metal"].append(pc.cyl("stem", 0.006, H - 0.25 - 0.10, (0, 0, 0.25), 16, 0.0))
    P["shade"].append(pc.lathe("shade", [(0.22, H - 0.16), (0.07, H), (0.066, H), (0.216, H - 0.16)], 96))
    return P


def art_soft_shapes(W=0.60, H=0.80, t=0.03):
    """Wall art: a framed print of overlapping soft organic shapes in muted tones, modelled as
    shallow relief cut-outs on a paper panel."""
    P = {"frame": [], "paper": [], "shape_a": [], "shape_b": []}
    P["frame"].append(pc.extrude("frame", sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + 0.02, 0.02, W / 2 - 0.02, H - 0.02)), t, "XZ", 0.0, 0.002))
    P["paper"].append(pc.extrude("paper", sbox(-W / 2 + 0.02, 0.02, W / 2 - 0.02, H - 0.02), 0.004, "XZ", t / 2 - 0.006))
    a = _oval(W * 0.48, H * 0.40, -W * 0.08, H * 0.58); b_ = Point(W * 0.10, H * 0.36).buffer(W * 0.20, quad_segs=48)
    P["shape_a"].append(pc.extrude("a", a, 0.002, "XZ", t / 2 - 0.009))
    P["shape_b"].append(pc.extrude("b", b_.difference(a.buffer(0.004)), 0.002, "XZ", t / 2 - 0.009))
    return P


def kids_bed_rounded(mw=0.90, ml=2.00, head_h=0.85):
    """Child's bed: a single bed with a rounded-corner oak frame, a low arched headboard and a
    matching low footboard, on short round legs; shown made up."""
    P = {"wood": [], "bedding": [], "cushion": []}
    W, L = mw + 0.08, ml + 0.08
    P["wood"].append(_ext("frame", _rrect(W, L, 0.05).difference(_rrect(W - 0.06, L - 0.06, 0.03)), 0.18, 0.30, 0.004))
    P["wood"].append(pc.box("deck", (W - 0.061, L - 0.061, 0.02), (0, 0, 0.27), 0.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.025, 0.26, (sx * (W / 2 - 0.065), sy * (L / 2 - 0.065), 0), 24, 0.003))
    for y, h, nm in ((L / 2 + 0.012, head_h, "head"), (-L / 2 - 0.012, 0.50, "foot")):
        shp = sbox(-W / 2, 0.18, W / 2, h - W / 2 * 0.5).union(_oval(W, W * 0.5 * 2, 0, h - W / 2 * 0.5).intersection(sbox(-W, h - W / 2 * 0.5, W, h)))
        P["wood"].append(pc.extrude(nm, shp, 0.024, "XZ", y, 0.004))
    from modern_b36 import _bedding
    _bedding(mw, ml, 0.28, P)
    return P


def pouf_kids_pebble(W=0.55, D=0.45, H=0.32):
    """Kids' floor pouf: a soft pebble-shaped upholstered seat with a gently crowned top."""
    P = {"fabric": []}
    P["fabric"].append(_ext("p", _oval(W, D), 0, H, 0.08))
    return P
