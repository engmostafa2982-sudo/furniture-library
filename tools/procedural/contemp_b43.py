"""Batch 43: contemporary, sixth set (living, bedroom, dining, office, lighting, textiles, decor).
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
    r = w / 2
    zc = z0 + h - r
    return sbox(-r, z0, r, zc).union(Point(0, zc).buffer(r, quad_segs=32).intersection(sbox(-r, zc, r, zc + r)))


def _sector(R0, R1, a0, a1, cx=0.0, cy=0.0, n=40):
    a = np.linspace(a0, a1, n)
    out = [(cx + R1 * math.cos(t), cy + R1 * math.sin(t)) for t in a]
    inn = [(cx + R0 * math.cos(t), cy + R0 * math.sin(t)) for t in a[::-1]]
    return Polygon(out + inn)


# ================================================================== SEATING
def sofa_curved_modular(R=1.60, n=3, D=0.95, H=0.74, seat_h=0.42, span=100):
    """Curved modular sofa: n soft seat modules set on an arc (concave to the front), each with
    its own curved back; small gaps between modules; on a recessed dark plinth."""
    P = {"fabric": [], "base": []}
    cy = -(R - D / 2)                                         # arc centre in front of the sofa (-Y), back on +Y
    a_mid = math.pi / 2; half = math.radians(span) / 2
    edges = np.linspace(a_mid - half, a_mid + half, n + 1)
    gap = 0.006 / R
    for k in range(n):
        a0, a1 = edges[k] + gap, edges[k + 1] - gap
        seat = _soft(_sector(R - D + 0.02, R - 0.18, a0, a1, 0, cy), 0.02)
        P["fabric"].append(_ext(f"seat{k}", seat, 0.10, seat_h, 0.03))
        back = _soft(_sector(R - 0.18 + 0.004, R, a0, a1, 0, cy), 0.02)
        P["fabric"].append(_ext(f"back{k}", back, 0.10, H, 0.008))
    P["base"].append(_ext("plinth", _sector(R - D + 0.10, R - 0.08, edges[0] + 0.02, edges[-1] - 0.02, 0, cy), 0.0, 0.0999, 0.0))
    # re-centre on the footprint
    objs = [o for v in P.values() for o in v]
    ys = [v.co[1] for o in objs for v in o.data.vertices]
    _move(objs, (0, -(max(ys) + min(ys)) / 2, 0))
    return P


def armchair_horseshoe_low(W=0.86, D=0.82, H=0.68, seat_h=0.40):
    """Low lounge chair: back and arms form one continuous rounded horseshoe of equal height
    around a deep loose seat cushion, on a recessed oak plinth."""
    P = {"fabric": [], "cushion": [], "base": []}
    pl = _rrect(W, D, 0.20)
    P["base"].append(_ext("plinth", _rrect(W - 0.10, D - 0.10, 0.15), 0, 0.06, 0.003))
    shoe = pl.difference(_rrect(W - 0.30, D - 0.15, 0.08, 0, -0.08)).difference(sbox(-W, -D, W, -D / 2 + 0.001))
    shoe = shoe.union(_rrect(W - 0.30 + 0.002, 0.10, 0.03, 0, -D / 2 + 0.05)) if False else shoe
    P["fabric"].append(_ext("shell", _soft(shoe, 0.03), 0.06, H, 0.05))
    P["fabric"].append(_ext("deck", _rrect(W - 0.302, D - 0.152, 0.08, 0, -0.08).intersection(sbox(-W, -D / 2 + 0.002, W, D)), 0.06, seat_h - 0.14, 0.01))
    c, ws = pc.soft_box("seat", (W - 0.31, D - 0.17, 0.14), (0, -0.085, seat_h - 0.07 + 0.001), 0.04, 8, 0.015, 0.005, False)
    P["cushion"].append(c)
    return P


def daybed_bolster(W=1.90, D=0.80, H=0.42):
    """Daybed: an upholstered pill-shaped mattress top on a slim recessed oak plinth with one
    round bolster at the left end."""
    P = {"fabric": [], "cushion": [], "wood": []}
    P["wood"].append(_ext("plinth", _pill(W - 0.10, D - 0.10), 0, 0.10, 0.004))
    P["fabric"].append(_ext("top", _pill(W, D), 0.10, H - 0.02, 0.05))
    b = pc.cyl("bolster", 0.11, D - 0.20, (0, 0, 0), 48, 0.03); _rot([b], "x", 90)
    _move([b], (-W / 2 + D / 2 + 0.02, (D - 0.20) / 2, H - 0.02 + 0.11 - 0.005)); P["cushion"].append(b)
    return P


# ================================================================== TABLES
def coffee_pebble_nesting(W=1.10, D=0.70, H=0.36):
    """Nesting coffee tables: a large pebble-shaped top and a smaller one 6 cm lower tucked under
    its edge, each on a solid recessed pebble base."""
    P = {"top": [], "base": []}
    big = affinity.rotate(_oval(W * 0.78, D * 0.86, -W * 0.11, D * 0.04), 8, origin=(0, 0))
    small = affinity.rotate(_oval(W * 0.50, D * 0.62, W * 0.24, -D * 0.12), -12, origin=(0, 0))
    P["top"].append(_ext("top_a", big, H - 0.03, H, 0.006))
    P["base"].append(_ext("base_a", big.buffer(-0.12), 0, H - 0.031, 0.004))
    low = H - 0.07
    P["top"].append(_ext("top_b", small, low - 0.03, low, 0.006))
    P["base"].append(_ext("base_b", small.difference(big.buffer(-0.10)).buffer(-0.06), 0, low - 0.031, 0.004))
    return P


def side_mushroom_wood(Dm=0.42, H=0.48):
    """Side table: a turned mushroom form, a soft domed round top over a slim waisted stem and a
    round foot, in one piece."""
    P = {"wood": []}
    R = Dm / 2
    prof = [(0, 0), (R * 0.62, 0), (R * 0.62, 0.012), (R * 0.40, 0.04), (R * 0.22, 0.12), (R * 0.20, H * 0.55), (R * 0.26, H - 0.09),
            (R * 0.80, H - 0.06), (R, H - 0.035), (R * 0.98, H - 0.012), (R * 0.85, H), (0, H)]
    P["wood"].append(pc.lathe("body", prof, 96, smooth_angle=40))
    return P


def console_arch_legs(W=1.30, D=0.38, H=0.80, t=0.04):
    """Console: a thick rounded-corner top on two solid panel legs each pierced by a round-topped
    arch opening."""
    P = {"top": [], "legs": []}
    P["top"].append(_ext("top", _rrect(W, D, 0.03), H - 0.035, H, 0.004))
    for s in (-1, 1):
        leg = pc.box(f"leg{s}", (t, D - 0.04, H - 0.036), (s * (W / 2 - 0.10), 0, (H - 0.036) / 2), 0.004)
        cut = pc.extrude(f"a{s}", _arch(D - 0.16, H - 0.20, 0.0), t * 3, "YZ" if False else "XZ", 0.0)
        _rot([cut], "z", 90); _move([cut], (s * (W / 2 - 0.10), 0, 0.0))
        _cut(leg, cut); P["legs"].append(leg)
    return P


def sideboard_arched_relief(W=1.80, D=0.46, H=0.78, plinth=0.08, n=4):
    """Sideboard: a rounded-corner case with n doors, each carrying a raised round-topped arch
    panel, on a recessed plinth; push-to-open."""
    P = {"body": [], "relief": [], "base": []}
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.06, plinth), (0, 0.01, plinth / 2), 0.0))
    b = _ext("case", _rrect(W, D, 0.04), plinth, H, 0.004)
    dw = (W - 0.06) / n
    for k in range(1, n):
        x = -W / 2 + 0.03 + k * dw
        _cut(b, pc.box(f"g{k}", (0.005, 0.03, H - plinth - 0.04), (x, -D / 2, plinth + (H - plinth) / 2), 0.0))
    P["body"].append(b)
    for k in range(n):
        x = -W / 2 + 0.03 + dw / 2 + k * dw
        a = pc.extrude(f"arch{k}", _arch(dw - 0.10, H - plinth - 0.12, 0), 0.010, "XZ", -D / 2 - 0.005, 0.003)
        _move([a], (x, 0, plinth + 0.06)); P["relief"].append(a)
    return P


def dining_round_trumpet(Dm=1.20, H=0.75):
    """Dining table: a round top on a single flared trumpet pedestal with a wide round foot."""
    P = {"top": [], "base": []}
    R = Dm / 2
    P["top"].append(pc.cyl("top", R, 0.035, (0, 0, H - 0.035), 128, 0.004))
    prof = [(0, 0), (R * 0.55, 0), (R * 0.55, 0.015), (R * 0.40, 0.06), (R * 0.20, 0.22), (R * 0.15, 0.45), (R * 0.18, H - 0.10), (R * 0.32, H - 0.036), (0, H - 0.036)]
    P["base"].append(pc.lathe("ped", prof, 96, smooth_angle=50))
    return P


def dining_tub_chair(W=0.56, D=0.56, H=0.78, seat_h=0.47):
    """Dining armchair: a low upholstered tub whose back curves round into short arms, on four
    slim round oak legs."""
    P = {"fabric": [], "wood": []}
    zs = seat_h - 0.08
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.016, zs, (sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), 0), 24, 0.002))
    pl = _rrect(W, D, 0.22)
    P["fabric"].append(_ext("seat", pl.buffer(-0.002), zs, seat_h, 0.025))
    shoe = pl.difference(_rrect(W - 0.12, D - 0.10, 0.18, 0, -0.03)).difference(sbox(-W, -D, W, -0.02))
    s = _ext("tub", _soft(shoe, 0.02), seat_h + 0.0005, H, 0.012)
    co = np.array([v.co[:] for v in s.data.vertices]); top = co[:, 2] > seat_h + 0.05
    k = np.clip((co[:, 1] + 0.02) / (D / 2 + 0.02), 0, 1)
    co[top, 2] = seat_h + (co[top, 2] - seat_h) * (0.55 + 0.45 * k[top])
    s.data.vertices.foreach_set("co", co.ravel()); s.data.update(); P["fabric"].append(s)
    return P


# ================================================================== BEDROOM
def bed_arched_headboard(mw=1.80, ml=2.00, head_h=1.40):
    """Bed: a tall upholstered headboard with a full round-arched top on a slim upholstered frame
    with low round oak feet; shown made up."""
    P = {"frame": [], "wood": [], "bedding": [], "cushion": []}
    W, L = mw + 0.08, ml + 0.06
    P["frame"].append(pc.extrude("head", _arch(W, head_h - 0.10, 0.10), 0.10, "XZ", L / 2 + 0.05, 0.03))
    c, ws = pc.soft_box("rail", (W, L, 0.22), (0, 0, 0.10 + 0.11), 0.03, 8, 0.006, 0.003, False)
    P["frame"].append(c)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"f{sx}{sy}", 0.025, 0.10, (sx * (W / 2 - 0.06), sy * (L / 2 - 0.06), 0), 24, 0.003))
    from modern_b36 import _bedding
    _bedding(mw, ml - 0.02, 0.335, P)
    return P


def nightstand_wall_pill(W=0.48, D=0.32, H=0.16, z0=0.50):
    """Wall-hung nightstand: a pill-plan drawer box with a shadow-gap pull, fixed so its top sits
    at 66 cm; z = 0 at the floor."""
    P = {"body": []}
    b = _ext("box", _pill(W, D), z0, z0 + H, 0.004)
    _cut(b, pc.box("gap", (W, 0.03, 0.012), (0, -D / 2 + 0.005, z0 + H - 0.03), 0.0))
    P["body"].append(b)
    return P


def wardrobe_reeded(W=1.50, D=0.60, H=2.30, n=3, plinth=0.08):
    """Wardrobe: n tall doors cut with fine vertical reeds, a slim plain top band and a recessed
    plinth; long slim pulls in the door seams."""
    P = {"body": [], "door": [], "handle": [], "base": []}
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.06, plinth), (0, 0.01, plinth / 2), 0.0))
    P["body"].append(pc.box("case", (W, D - 0.02, H - plinth), (0, 0.01, plinth + (H - plinth) / 2), 0.003))
    dw = W / n
    for k in range(n):
        x = -W / 2 + dw / 2 + k * dw
        d = pc.box(f"door{k}", (dw - 0.004, 0.02, H - plinth - 0.06), (x, -D / 2 + 0.0099, plinth + (H - plinth - 0.06) / 2 + 0.003), 0.002)
        nr = 10
        for j in range(nr):
            fx = x - dw / 2 + dw / (nr + 1) * (j + 1)
            _cut(d, pc.box(f"r{k}{j}", (0.006, 0.010, H - plinth - 0.20), (fx, -D / 2 - 0.0005, plinth + (H - plinth - 0.06) / 2), 0.0))
        P["door"].append(d)
        hx = x + (dw / 2 - 0.03) * (1 if k % 2 == 0 else -1)
        P["handle"].append(pc.box(f"h{k}", (0.012, 0.022, 0.50), (hx, -D / 2 - 0.0105, 1.05), 0.003))
    return P


# ================================================================== OFFICE
def office_storage_rounded(W=1.60, D=0.42, H=0.75, plinth=0.06):
    """Office storage: a low rounded-end case with two doors in the middle and an open rounded
    niche at each end, on a recessed plinth."""
    P = {"body": [], "door": [], "base": []}
    P["base"].append(_ext("plinth", _pill(W - 0.10, D - 0.08, 0, 0.01), 0, plinth, 0.0))
    b = _ext("case", _pill(W, D), plinth, H, 0.004)
    for s in (-1, 1):
        _cut(b, pc.box(f"n{s}", (D * 0.9, D, H - plinth - 0.08), (s * (W / 2 - D / 2 - 0.02), -0.04, plinth + (H - plinth) / 2), 0.0))
    P["body"].append(b)
    inner = W - 2 * (D * 0.9) - 0.12
    for s in (-1, 1):
        P["door"].append(pc.box(f"d{s}", (inner / 2 - 0.004, 0.02, H - plinth - 0.06), (s * inner / 4, -D / 2 - 0.0099, plinth + (H - plinth) / 2), 0.002))
    return P


# ================================================================== LIGHTING
def floor_lamp_column(H=1.50, Dm=0.30):
    """Floor lamp: a tall linen column shade from 25 cm to the top on a round oak foot; light
    glows through the column."""
    P = {"shade": [], "wood": []}
    P["wood"].append(pc.cyl("foot", Dm / 2 + 0.03, 0.04, (0, 0, 0), 64, 0.006))
    P["wood"].append(pc.cyl("stem", 0.015, 0.21, (0, 0, 0.04), 24, 0.0))
    P["shade"].append(pc.lathe("col", [(Dm / 2, 0.25), (Dm / 2, H), (Dm / 2 - 0.004, H), (Dm / 2 - 0.004, 0.25)], 96))
    return P


def pendant_globe_cascade(n=5, Dm=0.50, drop=1.2):
    """Pendant cluster: five opal glass globes of mixed sizes hung at stepped drops from one round
    canopy."""
    P = {"glass": [], "metal": []}
    rs = [0.10, 0.08, 0.12, 0.07, 0.09][:n]; zs = [0.0, 0.25, 0.12, 0.38, 0.30][:n]
    top = drop + 0.40
    for k in range(n):
        a = 2 * math.pi * k / n; x, y = Dm / 2 * 0.6 * math.cos(a), Dm / 2 * 0.6 * math.sin(a)
        P["glass"].append(pc.sphere(f"g{k}", rs[k], (x, y, zs[k] + rs[k]), 48))
        P["metal"].append(pc.cyl(f"cap{k}", 0.018, 0.03, (x, y, zs[k] + 2 * rs[k] - 0.004), 24, 0.002))
        P["metal"].append(_cable(f"c{k}", x, y, zs[k] + 2 * rs[k] + 0.026, top, 0.0012))
    P["metal"].append(_canopy("canopy", top, 0.10, 0.025))
    return P


def sconce_plaster_shell(W=0.30, H=0.18):
    """Wall up-light: a half-round plaster bowl shade open at the top, standing off a small
    back plate."""
    P = {"plaster": [], "metal": []}
    o = pc.lathe("bowl", [(0, 0), (W / 2 - 0.01, 0.0), (W / 2, H * 0.6), (W / 2, H), (W / 2 - 0.008, H), (W / 2 - 0.01, H * 0.6), (W / 2 - 0.018, 0.01), (0, 0.01)], 96, smooth_angle=50)
    _cut(o, pc.box("half", (W + 0.1, W, H + 0.1), (0, W / 2 + 0.002, H / 2), 0.0))
    _move([o], (0, -0.02, 1.80)); P["plaster"].append(o)
    P["metal"].append(pc.box("plate", (0.08, 0.018, 0.08), (0, -0.009, 1.80 + H / 2), 0.003))
    return P


# ================================================================== DECOR / TEXTILES
def mirror_arch_oak(W=0.70, H=1.20, f=0.06):
    """Wall mirror: a round-arched mirror in a thick rounded oak frame."""
    P = {"frame": [], "glass": []}
    out = _arch(W, H, 0.0); inn = _arch(W - 2 * f, H - 2 * f, f)
    P["frame"].append(pc.extrude("frame", out.difference(inn), 0.04, "XZ", 0.0, 0.012))
    P["glass"].append(pc.extrude("glass", inn.buffer(0.005), 0.005, "XZ", 0.006))
    return P


def sculpture_arcs_pair(H=0.34):
    """Sculpture: two thick stone arches, tall half-ellipses, standing crossed at right angles on a
    square plinth."""
    P = {"stone": [], "base": []}
    a_x = 0.11; t = 0.035
    P["base"].append(pc.box("plinth", (2 * a_x + 0.06, 2 * a_x + 0.06, 0.03), (0, 0, 0.015), 0.003))
    R = H - 0.03
    ring = Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - t, quad_segs=48)).intersection(sbox(-R, 0, R, R))
    ring = affinity.scale(ring, a_x / R, 1.0, origin=(0, 0))
    a = pc.extrude("arcA", ring, t, "XZ", 0.0, 0.004); _move([a], (0, 0, 0.03)); P["stone"].append(a)
    b = pc.extrude("arcB", ring, t, "XZ", 0.0, 0.004); _rot([b], "z", 90); _move([b], (0, 0, 0.03)); P["stone"].append(b)
    return P


def cushions_lumbar_set():
    """Cushion set: one long lumbar cushion leaning in front of two square cushions, plain woven
    fabrics with piped edges."""
    P = {"cushion_a": [], "cushion_b": []}
    for s in (-1, 1):
        c, ws = pc.soft_box(f"sq{s}", (0.50, 0.14, 0.50), (s * 0.27, 0.05, 0.25), 0.05, 10, 0.05, 0.004, True, 0.004)
        _rot([c] + ws, "x", 12, about=(s * 0.27, 0.05, 0.0)); P["cushion_a"] += [c] + ws
    c, ws = pc.soft_box("lum", (0.60, 0.12, 0.30), (0, -0.12, 0.15), 0.05, 10, 0.04, 0.004, True, 0.004)
    _rot([c] + ws, "x", 8, about=(0, -0.12, 0.0)); P["cushion_b"] += [c] + ws
    objs = [o for v in P.values() for o in v]
    _move(objs, (0, 0, -min(v.co[2] for o in objs for v in o.data.vertices)))
    return P


def rug_wavy_edge(W=2.40, D=1.70, t=0.012):
    """Rug: a soft wavy outline with a slightly lower inner panel in a second tone."""
    P = {"rug": [], "inner": []}
    n = 180; a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    rr = 1 + 0.025 * np.sin(7 * a)
    out = Polygon([(W / 2 * r * math.cos(t_), D / 2 * r * math.sin(t_)) for r, t_ in zip(rr, a)])
    out = _rrect(W, D, 0.45).intersection(out.buffer(0.15)).buffer(0)
    inner = out.buffer(-0.18)
    P["rug"].append(_ext("field", out.difference(inner.buffer(0.002)), 0, t, 0.003))
    P["inner"].append(_ext("panel", inner, 0, t - 0.003, 0.002))
    return P
