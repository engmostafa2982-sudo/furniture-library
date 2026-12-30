"""Batch 44: contemporary, seventh set (office, bathroom, entrance, majlis, kids, lighting, decor).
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
    r = w / 2; zc = z0 + h - r
    return sbox(-r, z0, r, zc).union(Point(0, zc).buffer(r, quad_segs=32).intersection(sbox(-r, zc, r, zc + r)))


# ================================================================== OFFICE
def office_chair_soft(W=0.62, D=0.60, H=0.92, seat_h=0.47):
    """Task chair: a soft upholstered seat and a separate rounded upholstered back on a slim
    curved support, gas column and five-star base with castors; fixed at its mid height."""
    P = {"fabric": [], "metal": [], "base": []}
    for k in range(5):
        a = 2 * math.pi * k / 5 + math.pi / 2; L = 0.31
        P["base"].append(pc.tube(f"arm{k}", [(0.03 * math.cos(a), 0.03 * math.sin(a), 0.085), (L * math.cos(a), L * math.sin(a), 0.07)], [0.016, 0.013], 16))
        P["base"].append(pc.sphere(f"cst{k}", 0.025, ((L - 0.01) * math.cos(a), (L - 0.01) * math.sin(a), 0.025), 24))
        P["base"].append(pc.cyl(f"st{k}", 0.006, 0.026, ((L - 0.01) * math.cos(a), (L - 0.01) * math.sin(a), 0.045), 12, 0.0))
    P["base"].append(pc.cyl("hub", 0.045, 0.05, (0, 0, 0.06), 32, 0.004))
    P["metal"].append(pc.cyl("gas", 0.025, seat_h - 0.08 - 0.11, (0, 0, 0.11), 32, 0.0))
    P["metal"].append(pc.box("mech", (0.22, 0.20, 0.03), (0, 0, seat_h - 0.08 - 0.015), 0.004))
    c, ws = pc.soft_box("seat", (W - 0.10, D - 0.10, 0.08), (0, -0.02, seat_h - 0.04), 0.035, 8, 0.012, 0.004, False)
    P["fabric"].append(c)
    P["metal"].append(pc.tube("spine", [(0, D / 2 - 0.12, seat_h - 0.085), (0, D / 2 - 0.02, seat_h - 0.05), (0, D / 2 - 0.02, seat_h + 0.12)], [0.012] * 3, 16))
    back = pc.extrude("back", _rrect(W - 0.14, H - seat_h - 0.10, 0.10, 0, seat_h + 0.10 + (H - seat_h - 0.10) / 2), 0.06, "XZ", D / 2 - 0.02 - 0.03 - 0.012, 0.025)
    P["fabric"].append(back)
    return P


def wall_shelves_rounded_rails(W=1.20, H=1.80, n=4, D=0.26):
    """Wall shelving: two slim vertical oak rails carrying n rounded-end oak shelves; fixed from
    40 cm above the floor."""
    P = {"wood": [], "metal": []}
    z0 = 0.40
    for s in (-1, 1):
        P["wood"].append(pc.box(f"rail{s}", (0.03, 0.02, H), (s * (W / 2 - 0.15), D / 2 - 0.01, z0 + H / 2), 0.003))
    for k in range(n):
        z = z0 + 0.15 + k * (H - 0.30) / (n - 1)
        P["wood"].append(_ext(f"sh{k}", _pill(W, D - 0.02, 0, -0.01), z, z + 0.025, 0.004))
        for s in (-1, 1):
            P["metal"].append(pc.box(f"br{k}{s}", (0.012, D - 0.06, 0.012), (s * (W / 2 - 0.15), -0.01, z - 0.0061), 0.0))
    return P


# ================================================================== BEDROOM / KIDS
def bed_storage_rounded(mw=1.80, ml=2.00, head_h=1.00):
    """Storage bed: a rounded-corner upholstered platform with two wide drawers in each side,
    and a softly rounded rectangular headboard; shown made up."""
    P = {"frame": [], "wood": [], "bedding": [], "cushion": []}
    W, L = mw + 0.06, ml + 0.06
    b = _ext("box", _rrect(W, L, 0.06), 0.02, 0.36, 0.01)
    for sx in (-1, 1):
        for k in (-1, 1):
            _cut(b, pc.box(f"g{sx}{k}", (0.03, 0.80, 0.006), (sx * W / 2, k * 0.42 - 0.10, 0.20), 0.0))
            _cut(b, pc.box(f"v{sx}{k}", (0.03, 0.006, 0.26), (sx * W / 2, k * 0.84 - 0.10, 0.19), 0.0))
    P["frame"].append(b)
    P["wood"].append(_ext("plinth", _rrect(W - 0.10, L - 0.10, 0.04), 0.0, 0.0199, 0.0))
    P["frame"].append(pc.extrude("head", _rrect(W + 0.04, head_h - 0.02, 0.12, 0, 0.02 + (head_h - 0.02) / 2), 0.09, "XZ", L / 2 + 0.046, 0.03))
    from modern_b36 import _bedding
    _bedding(mw, ml - 0.02, 0.36, P)
    return P


def kids_bookcase_arch(W=0.80, D=0.30, H=1.10):
    """Child's bookcase: a low case whose outline ends in a round arch, with three open shelves
    and a front lip on each shelf for picture books."""
    P = {"body": [], "shelf": []}
    shp = _arch(W, H, 0.0)
    b = pc.extrude("case", shp, D, "XZ", 0.0, 0.004)
    _cut(b, pc.extrude("hollow", _arch(W - 0.04, H - 0.04, 0.02), D, "XZ", 0.02))
    P["body"].append(b)
    for k in range(3):
        z = 0.02 + 0.30 * (k + 1)
        if z > H - W / 2: break
        P["shelf"].append(pc.box(f"sh{k}", (W - 0.0405, D - 0.021, 0.018), (0, 0.0095, z), 0.0))
        P["shelf"].append(pc.box(f"lip{k}", (W - 0.0405, 0.012, 0.05), (0, -D / 2 + 0.0055, z + 0.034), 0.002))
    return P


def kids_rug_cloud(W=1.60, D=1.10, t=0.014):
    """Child's rug: a soft cloud outline made of overlapping rounded lobes, plain wool."""
    P = {"rug": []}
    lobes = [(-0.30, -0.08, 0.36), (0.02, 0.10, 0.42), (0.34, -0.04, 0.34), (-0.05, -0.20, 0.30), (0.20, -0.22, 0.26)]
    s = None
    for x, y, r in lobes:
        c = Point(x * W, y * D).buffer(r * D, quad_segs=32); s = c if s is None else s.union(c)
    s = _soft(s, 0.05)
    mn = s.bounds; s = affinity.translate(s, -(mn[0] + mn[2]) / 2, -(mn[1] + mn[3]) / 2)
    P["rug"].append(_ext("rug", s, 0, t, 0.004))
    return P


def kids_bunk_rounded(mw=0.90, ml=2.00, H=1.60):
    """Child's bunk bed: two single beds stacked in a rounded-corner oak frame with round corner
    posts, a full guard rail on the top bunk and a fixed vertical ladder at the foot end; both
    bunks shown made up."""
    P = {"wood": [], "bedding": [], "cushion": []}
    W, L = mw + 0.08, ml + 0.08
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"post{sx}{sy}", 0.03, H, (sx * (W / 2 - 0.03), sy * (L / 2 - 0.03), 0), 32, 0.01))
    for z in (0.18, 1.00):
        for sx in (-1, 1):
            P["wood"].append(pc.box(f"rl{sx}{z}", (0.03, L - 0.12, 0.12), (sx * (W / 2 - 0.03), 0, z + 0.06), 0.004))
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"rw{sy}{z}", (W - 0.12, 0.03, 0.12), (0, sy * (L / 2 - 0.03), z + 0.06), 0.004))
        P["wood"].append(pc.box(f"deck{z}", (W - 0.091, L - 0.091, 0.02), (0, 0, z + 0.06), 0.0))
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"gw{sy}", (W - 0.12, 0.03, 0.10), (0, sy * (L / 2 - 0.03), H - 0.08), 0.004))
    P["wood"].append(pc.box("gr", (0.03, L * 0.62, 0.10), (W / 2 - 0.03, L * 0.14, H - 0.08), 0.004))
    for k in range(4):
        P["wood"].append(pc.box(f"lad{k}", (0.03, 0.03, 0.3), (W / 2 - 0.03, -L / 2 + 0.25 + 0.0, 1.24 + 0.0), 0.0)) if False else None
    for k in range(4):
        r = pc.cyl(f"rung{k}", 0.014, 0.40, (0, 0, 0), 20, 0.0); _rot([r], "x", 90)
        _move([r], (W / 2 - 0.03, -L / 2 + 0.03 + 0.40, 0.42 + k * 0.26)); P["wood"].append(r)
    from modern_b36 import _bedding
    _bedding(mw, ml - 0.02, 0.26, P)
    top = {}
    _bedding(mw, ml - 0.02, 1.08, top)
    for k, v in top.items():
        for o in v: o.name = o.name + "_top"
        P.setdefault(k, []).extend(v)
    return P


# ================================================================== ENTRANCE
def shoe_cabinet_slatted_round(W=1.00, D=0.36, H=0.90, plinth=0.08):
    """Shoe cabinet: a rounded-end case with two doors made of vertical half-round oak slats
    (ventilated gaps between) and a solid top, on a recessed plinth."""
    P = {"body": [], "slat": [], "base": []}
    P["base"].append(_ext("plinth", _pill(W - 0.08, D - 0.06, 0, 0.01), 0, plinth, 0.0))
    b = _ext("case", _pill(W, D), plinth, H, 0.004)
    inner = W - D - 0.02
    _cut(b, pc.box("front", (inner, D, H - plinth - 0.06), (0, -D / 2 + 0.01, plinth + (H - plinth) / 2), 0.0))
    P["body"].append(b)
    n = int(inner / 0.032)
    for k in range(n):
        x = -inner / 2 + 0.016 + k * inner / n
        s = pc.cyl(f"sl{k}", 0.012, H - plinth - 0.061, (x, -D / 2 + 0.014 + 0.006, plinth + 0.0305), 16, 0.0)
        P["slat"].append(s)
    P["body"].append(pc.box("back", (inner, 0.012, H - plinth - 0.061), (0, D / 2 - 0.02, plinth + 0.0305 + (H - plinth - 0.061) / 2), 0.0))
    return P


def umbrella_stand_ribbed(Dm=0.24, H=0.50):
    """Umbrella stand: a ribbed ceramic cylinder with a soft rolled rim."""
    P = {"ceramic": []}
    R = Dm / 2
    prof = [(0, 0), (R, 0)] + [(R, z) for z in np.linspace(0.01, H - 0.02, 40)] + [(R - 0.004, H), (R - 0.012, H), (R - 0.012, 0.012), (0, 0.012)]
    o = pc.lathe("body", prof, 128, smooth_angle=60)
    from warm_living import _ribs
    _ribs(o, 24, 0.03, 0.02, H - 0.03, 0.02)
    P["ceramic"].append(o)
    return P


# ================================================================== BATHROOM
def vanity_legs_rounded(W=0.90, D=0.50, H=0.86):
    """Freestanding vanity: a rounded-corner two-drawer cabinet on four slim round legs with a
    stone top and a round ceramic vessel basin; deck-mounted spout."""
    P = {"body": [], "top": [], "basin": [], "metal": [], "wood": []}
    zt = H - 0.14
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.018, 0.30, (sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), 0), 24, 0.002))
    b = _ext("box", _rrect(W, D - 0.02, 0.05, 0, -0.01), 0.30, zt - 0.02, 0.003)
    _cut(b, pc.box("gap", (W + 0.1, 0.03, 0.010), (0, -D / 2 + 0.005, 0.30 + (zt - 0.32) / 2), 0.0)); P["body"].append(b)
    P["top"].append(_ext("top", _rrect(W, D, 0.05), zt - 0.02, zt, 0.002))
    P["basin"].append(pc.lathe("basin", [(0, 0), (0.12, 0), (0.20, 0.05), (0.20, 0.13), (0.19, 0.13), (0.185, 0.055), (0.115, 0.012), (0, 0.012)], 96, smooth_angle=60))
    _move([P["basin"][-1]], (0, -0.02, zt))
    P["metal"].append(pc.cyl("tap", 0.014, 0.20, (0.0, D / 2 - 0.07, zt), 24, 0.002))
    P["metal"].append(pc.tube("spout", [(0, D / 2 - 0.07, zt + 0.19), (0, D / 2 - 0.20, zt + 0.19)], [0.009, 0.009], 16))
    return P


def mirror_cabinet_rounded(W=0.70, H=0.75, D=0.14):
    """Bathroom mirror cabinet: a wall-hung rounded-corner cabinet with two mirrored doors and an
    open rounded shelf niche below; fixed at 1.20 m."""
    P = {"body": [], "glass": []}
    z0 = 1.20
    b = _ext("box", _rrect(W, D, 0.03), z0, z0 + H, 0.003)
    _cut(b, pc.box("niche", (W - 0.06, D, 0.12), (0, -0.03, z0 + 0.10), 0.0)); P["body"].append(b)
    for s in (-1, 1):
        P["glass"].append(pc.box(f"m{s}", (W / 2 - 0.035, 0.006, H - 0.22), (s * (W / 4 - 0.0075), -D / 2 - 0.0029, z0 + 0.19 + (H - 0.22) / 2), 0.001))
    return P


# ================================================================== MAJLIS
def majlis_corner_seat(A=2.20, B=1.60, D=0.75, seat_h=0.20):
    """Majlis corner floor seating: two floor mattresses meeting in an L, with back cushions
    along both walls and a corner cushion."""
    P = {"fabric": [], "cushion": []}
    c1, w1 = pc.soft_box("seatA", (A, D, seat_h), (0, B / 2 - D / 2, seat_h / 2 + 0.017), 0.05, 8, 0.016, 0.006, True, 0.004)
    c2, w2 = pc.soft_box("seatB", (D, B - D - 0.01, seat_h), (-A / 2 + D / 2, -D / 2 - 0.005, seat_h / 2 + 0.017), 0.05, 8, 0.016, 0.006, True, 0.004)
    P["fabric"] += [c1, c2] + w1 + w2
    zb = seat_h + 0.034 + 0.22 + 0.02
    b1, _ = pc.soft_box("backA", (A - D - 0.02, 0.18, 0.44), ((D) / 2 + 0.01, B / 2 - 0.10, zb), 0.06, 8, 0.02, 0.006, False)
    b2, _ = pc.soft_box("backB", (0.18, B - 0.22, 0.44), (-A / 2 + 0.10, -0.12, zb), 0.06, 8, 0.02, 0.006, False)
    P["cushion"] += [b1, b2]
    return P


def majlis_backrest_row(n=3, W=0.55, H=0.45):
    """Majlis back-rest set: a row of n firm upholstered back cushions with a rounded top, each
    with a contrasting piped edge, to stand against a wall on floor seating."""
    P = {"fabric": [], "piping": []}
    for k in range(n):
        x = -(n - 1) * (W + 0.01) / 2 + k * (W + 0.01)
        c, ws = pc.soft_box(f"bk{k}", (W, 0.16, H), (x, 0, H / 2 + 0.021), 0.06, 8, 0.02, 0.006, True, 0.005)
        P["fabric"].append(c); P["piping"] += ws
    return P


# ================================================================== LIGHTING / DECOR
def pendant_linear_soft(L=1.40, D=0.12, H=0.08, drop=0.9):
    """Linear pendant: a long soft-edged opal LED bar on two thin cables, for dining tables and
    desks."""
    P = {"glass": [], "metal": []}
    P["metal"].append(_ext("body", _pill(L, D), 0.03, H, 0.01))
    P["glass"].append(_ext("diff", _pill(L - 0.02, D - 0.02), 0.0, 0.0301, 0.006))
    for s in (-1, 1):
        P["metal"].append(_cable(f"c{s}", s * (L / 2 - 0.15), 0, H, H + drop, 0.0012))
        P["metal"].append(_canopy(f"cn{s}", H + drop, 0.04, 0.02) if False else pc.cyl(f"cn{s}", 0.035, 0.02, (s * (L / 2 - 0.15), 0, H + drop - 0.02), 32, 0.003))
    return P


def table_lamp_mushroom_glass(H=0.34, Dm=0.30):
    """Table lamp: an opal glass mushroom, a wide domed shade sitting on a slim cylindrical opal
    stem with a round base."""
    P = {"glass": [], "metal": []}
    R = Dm / 2
    P["metal"].append(pc.cyl("base", 0.07, 0.015, (0, 0, 0), 48, 0.004))
    P["glass"].append(pc.cyl("stem", 0.035, H - 0.10 - 0.015, (0, 0, 0.015), 48, 0.006))
    P["glass"].append(pc.lathe("shade", [(0, H - 0.10), (R, H - 0.10), (R * 0.98, H - 0.06), (R * 0.75, H - 0.015), (R * 0.4, H), (0, H)], 96, smooth_angle=60))
    return P


def ceiling_soft_square(W=0.50, H=0.09):
    """Ceiling light: a flush soft-square opal diffuser with generously rounded corners in a
    slim white rim."""
    P = {"glass": [], "metal": []}
    P["metal"].append(_ext("rim", _rrect(W, W, 0.12), 0.06, H, 0.004))
    P["glass"].append(_ext("diff", _rrect(W - 0.02, W - 0.02, 0.11), 0.0, 0.0601, 0.02))
    return P


def art_arches_relief(W=0.80, H=1.00, n=3):
    """Wall art: a plaster panel carrying n raised round-topped arches of falling height, in a
    slim oak float frame."""
    P = {"frame": [], "plaster": []}
    P["frame"].append(pc.extrude("frame", sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + 0.012, 0.012, W / 2 - 0.012, H - 0.012)), 0.04, "XZ", 0.0))
    P["plaster"].append(pc.box("panel", (W - 0.05, 0.012, H - 0.05), (0, 0.008, H / 2), 0.0))
    aw = (W - 0.16) / n
    for k in range(n):
        x = -W / 2 + 0.08 + aw / 2 + k * aw
        h = (H - 0.20) * (1 - 0.18 * k)
        a = pc.extrude(f"a{k}", _arch(aw - 0.04, h, 0.10), 0.010, "XZ", 0.0 - 0.0029, 0.002); _move([a], (x, 0, 0)); P["plaster"].append(a)
    return P


def clock_wall_oak(Dm=0.40):
    """Wall clock: a solid oak disc face with no numerals, slim black hands and a small brass
    centre cap."""
    P = {"wood": [], "metal": []}
    R = Dm / 2
    f = pc.cyl("face", R, 0.025, (0, 0, 0), 96, 0.006); _rot([f], "x", 90); _move([f], (0, 0.025, R)); P["wood"].append(f)
    P["metal"].append(pc.box("hh", (0.012, 0.003, R * 0.55), (0, -0.0015, R + R * 0.25), 0.0))
    m = pc.box("mh", (0.008, 0.003, R * 0.80), (0, -0.0045, R), 0.0); _rot([m], "y", 60, about=(0, 0, R)) if False else None
    P["metal"].append(pc.box("mh", (R * 0.80, 0.003, 0.008), (R * 0.37, -0.0045, R), 0.0))
    P["metal"].append(pc.cyl("cap", 0.012, 0.008, (0, 0, 0), 24, 0.001)); _rot([P["metal"][-1]], "x", 90); _move([P["metal"][-1]], (0, -0.006, R))
    return P


def tray_rounded_rect(W=0.50, D=0.32, H=0.05):
    """Tray: a rounded-rectangle solid oak tray with a low soft rim and cut finger holds."""
    P = {"wood": []}
    t = _ext("tray", _rrect(W, D, 0.06), 0, H, 0.006)
    _cut(t, _ext("well", _rrect(W - 0.03, D - 0.03, 0.05), 0.012, H + 0.01, 0.0))
    for s in (-1, 1):
        _cut(t, pc.box(f"h{s}", (0.03, 0.10, 0.018), (s * (W / 2 - 0.006), 0, H - 0.015), 0.0))
    P["wood"].append(t)
    return P
