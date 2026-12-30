"""Batch 38: contemporary (soft curves, rounded plans, oak, boucle, travertine, plaster).
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
import proc_common as pc
from warm_living import _ext, _soft, _pill, _sector, _ribs
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _rrect(w, d, r, cx=0.0, cy=0.0):
    return sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2).buffer(-r, quad_segs=12).buffer(r, quad_segs=12)


# ================================================================== SEATING
def armchair_barrel(R=0.42, H=0.74, seat_h=0.43, th=0.11, swivel=True):
    """Barrel lounge chair: a round upholstered drum whose back wraps 270 degrees and steps down
    to low arms, with a loose round seat cushion, on a recessed swivel disc."""
    P = {"fabric": [], "cushion": [], "base": []}
    z0 = 0.06 if swivel else 0.04
    ring = Point(0, 0).buffer(R, quad_segs=32).difference(Point(0, 0).buffer(R - th, quad_segs=32))
    ring = ring.difference(Polygon([(0, 0), (-R * 1.6, -R * 1.6), (R * 1.6, -R * 1.6)]))
    sh = _ext("shell", _soft(ring, 0.03), z0, H, 0.04)
    co = np.array([v.co[:] for v in sh.data.vertices])             # back high, arms lower toward the front
    k = np.clip((co[:, 1] + R * 0.3) / (R * 1.3), 0, 1); top = co[:, 2] > z0 + 0.05
    co[top, 2] = z0 + (co[top, 2] - z0) * (0.80 + 0.20 * k[top])
    sh.data.vertices.foreach_set("co", co.ravel()); sh.data.update(); P["fabric"].append(sh)
    P["fabric"].append(_ext("seatbase", Point(0, 0).buffer(R - 0.005, quad_segs=32).difference(ring.buffer(0.001)), z0, seat_h - 0.11, 0.02))
    P["cushion"].append(_ext("cushion", _soft(Point(0, -0.01).buffer(R - th - 0.004, quad_segs=32).union(sbox(-R + th + 0.04, -R + 0.02, R - th - 0.04, 0)).intersection(Point(0, 0).buffer(R - 0.01, quad_segs=32)), 0.05),
                             seat_h - 0.11 + 0.001, seat_h, 0.035))
    P["base"].append(pc.cyl("disc", R * 0.55, z0 + 0.002, (0, 0, 0), 64, 0.003))
    return P


def chair_curved_oak(W=0.56, D=0.56, H=0.78, seat_h=0.46):
    """Dining chair: solid oak legs and seat frame, an upholstered seat and a curved upholstered
    back shell that wraps into short arms."""
    P = {"wood": [], "fabric": []}
    lw = 0.035; zs = seat_h - 0.06
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.05), sy * (D / 2 - 0.05)
            P["wood"].append(pc.tube(f"leg{sx}{sy}", [(x * 1.06, y * 1.06, 0), (x, y, zs)], [lw / 2 * 0.8, lw / 2], 16))
    P["wood"].append(_ext("frame", _rrect(W - 0.06, D - 0.06, 0.06), zs, zs + 0.025, 0.004))
    P["fabric"].append(_ext("seat", _rrect(W - 0.07, D - 0.08, 0.06, 0, -0.005), zs + 0.025, seat_h, 0.015))
    R = W / 2 - 0.02
    arc = [(R * math.cos(a), 0.0 + R * 0.85 * math.sin(a)) for a in np.linspace(math.radians(-15), math.radians(195), 40)]
    back = LineString(arc).buffer(0.025, cap_style=1, quad_segs=8)
    b = _ext("back", back, seat_h + 0.005, H, 0.012)
    co = np.array([v.co[:] for v in b.data.vertices]); top = co[:, 2] > seat_h + 0.05
    k = np.clip((co[:, 1] + 0.05) / (R * 0.85 + 0.05), 0, 1)
    co[top, 2] = seat_h + 0.005 + (co[top, 2] - seat_h - 0.005) * (0.55 + 0.45 * k[top])
    b.data.vertices.foreach_set("co", co.ravel()); b.data.update(); P["fabric"].append(b)
    return P


def bench_arc(L=1.60, D=0.42, H=0.46, R=2.2):
    """Curved bench: an arc-shaped upholstered seat on a slim recessed oak plinth of the same
    curve; for a bed end or a round dining table."""
    P = {"fabric": [], "wood": []}
    a = L / 2 / R; cy = -R + D / 2
    P["wood"].append(_ext("plinth", _soft(_sector(R - D + 0.05, R - 0.05, math.pi / 2 - a + 0.02, math.pi / 2 + a - 0.02, 64, cy=cy), 0.02), 0, 0.10, 0.003))
    P["fabric"].append(_ext("seat", _soft(_sector(R - D, R, math.pi / 2 - a, math.pi / 2 + a, 64, cy=cy), 0.08), 0.10, H, 0.04))
    return P


def pouf_ring(R=0.36, H=0.38, hole=0.10):
    """Ring pouf: a round upholstered pouf with a deep central dimple, a single welt around the
    top edge, on a hidden recessed base."""
    P = {"fabric": [], "base": []}
    prof = [(0.0, H - 0.05), (hole, H - 0.045), (hole + 0.06, H - 0.008), (R - 0.07, H), (R - 0.02, H - 0.012), (R, H - 0.05), (R, 0.05), (R - 0.02, 0.025), (R - 0.05, 0.02), (0.0, 0.02)]
    P["fabric"].append(pc.lathe("body", prof, 96, smooth_angle=60))
    P["base"].append(pc.cyl("base", R - 0.08, 0.0201, (0, 0, 0), 64, 0.0))
    return P


# ================================================================== BEDROOM
def bed_wrap_rounded(mw=1.80, ml=2.00, head_h=1.05, rail_h=0.36, ht=0.12, mat_h=0.24):
    """Upholstered bed: the headboard wraps forward around both head corners in one soft curve
    into the side rails; thick rounded frame, recessed plinth; shown made up."""
    P = {"frame": [], "base": [], "bedding": [], "cushion": []}
    W, L = mw + 2 * ht + 0.04, ml + ht + 0.12
    yb = L / 2 - 0.02
    P["base"].append(_ext("plinth", _rrect(W - 0.16, L - 0.16, 0.05), 0, 0.07, 0.002))
    P["frame"].append(_ext("rail", _soft(_rrect(W, L, 0.05).difference(_rrect(W - 0.10, L - 0.10, 0.02)), 0.02), 0.07, rail_h, 0.02))
    P["frame"].append(_ext("deck", _rrect(W - 0.10, L - 0.10, 0.02), 0.07, rail_h - 0.10, 0.005))
    Rw = 0.30
    path = [(-W / 2 + ht / 2, yb - Rw - 0.25)] + [(-W / 2 + Rw + (ht / 2 - Rw) * math.cos(a), yb - Rw + (Rw - ht / 2) * math.sin(a)) for a in np.linspace(math.pi, math.pi / 2, 12)] + \
           [(W / 2 - Rw - (ht / 2 - Rw) * math.cos(a), yb - Rw + (Rw - ht / 2) * math.sin(a)) for a in np.linspace(math.pi / 2, 0, 12)][::1] + [(W / 2 - ht / 2, yb - Rw - 0.25)]
    head = LineString(path).buffer(ht / 2, cap_style=1, quad_segs=8)
    P["frame"].append(_ext("head", head, 0.07, head_h, 0.04))
    zt = rail_h - 0.10
    from modern_b36 import _bedding
    _bedding(mw, ml - 0.02, zt, P)
    return P


def nightstand_pill(W=0.50, D=0.38, H=0.50, plinth=0.05):
    """Nightstand: a pill-shaped plan (rounded ends), two drawers with a finger-pull groove under
    each front, solid top, on a recessed plinth."""
    P = {"body": [], "top": [], "base": []}
    pl = _pill(W, D)
    P["base"].append(_ext("plinth", pl.buffer(-0.04), 0, plinth + 0.002, 0.002))
    b = _ext("body", pl, plinth, H - 0.025, 0.004); P["body"].append(b)
    dh = (H - 0.025 - plinth) / 2
    for k in range(2):
        z = plinth + (k + 1) * dh
        _cut(b, pc.box(f"g{k}", (W * 0.55, 0.03, 0.012), (0, -D / 2, z - 0.006 - (0.012 if k else 0.0)), 0.0))
    P["top"].append(_ext("top", pl.buffer(0.004), H - 0.025, H, 0.004))
    return P


def dresser_rounded(W=1.40, D=0.48, H=0.80, n=3, plinth=0.07):
    """Dresser: a long case with fully rounded vertical ends, two columns of three drawers with
    a shadow-gap pull along their top edge, solid top, recessed plinth."""
    P = {"body": [], "top": [], "base": []}
    pl = _pill(W, D)
    P["base"].append(_ext("plinth", _rrect(W - D, D - 0.08, 0.02), 0, plinth + 0.002, 0.002))
    b = _ext("body", pl, plinth, H - 0.03, 0.004); P["body"].append(b)
    dh = (H - 0.03 - plinth) / n
    for k in range(n):
        z = plinth + (k + 1) * dh
        _cut(b, pc.box(f"g{k}", (W - D - 0.02, 0.03, 0.01), (0, -D / 2, z - 0.005), 0.0))
    _cut(b, pc.box("mid", (0.006, 0.03, H), (0, -D / 2, H / 2), 0.0))
    P["top"].append(_ext("top", pl.buffer(0.004), H - 0.03, H, 0.004))
    return P


# ================================================================== TABLES / STORAGE
def coffee_oval_tiered(W=1.30, D=0.75, H=0.38, top_t=0.03):
    """Coffee table: an oval top over a smaller offset oval lower shelf, joined by a curved solid
    side panel at each end."""
    P = {"top": [], "base": []}
    ov = lambda w, d, cx=0.0: Point(cx, 0).buffer(1, quad_segs=48)
    from shapely import affinity
    o1 = affinity.scale(Point(0, 0).buffer(1, quad_segs=64), W / 2, D / 2)
    o2 = affinity.scale(Point(0, 0).buffer(1, quad_segs=64), W / 2 - 0.10, D / 2 - 0.07)
    P["top"].append(_ext("top", o1, H - top_t, H, 0.004))
    P["top"].append(_ext("shelf", o2, 0.10, 0.10 + top_t, 0.004))
    for s in (-1, 1):
        side = o2.buffer(-0.001).difference(o2.buffer(-0.05)).intersection(sbox(s * (W / 2 - 0.30), -D, s * W, D) if s > 0 else sbox(-W, -D, -(W / 2 - 0.30), D))
        P["base"].append(_ext(f"side{s}", side, 0.0, H - top_t - 0.001, 0.003))
    return P


def side_hourglass(Dm=0.40, H=0.50):
    """Side table: a solid lathe-turned hourglass body with a flat round top and foot, in one
    material (plaster, travertine or oak)."""
    P = {"body": []}
    R = Dm / 2
    prof = [(0, 0), (R * 0.85, 0), (R * 0.86, 0.02), (R * 0.42, H * 0.5), (R * 0.98, H - 0.025), (R, H - 0.006), (R - 0.006, H), (0, H)]
    P["body"].append(pc.lathe("body", prof, 96, smooth_angle=45))
    return P


def table_cone_pedestal(Dm=1.20, H=0.75, base_d=0.50):
    """Round dining table: a thin top on a solid truncated-cone pedestal that flares down to a
    wide round foot."""
    P = {"top": [], "base": []}
    P["top"].append(pc.cyl("top", Dm / 2, 0.035, (0, 0, H - 0.035), 128, 0.004))
    P["base"].append(pc.lathe("cone", [(0, 0), (base_d / 2, 0), (base_d / 2, 0.012), (0.12, H - 0.035), (0, H - 0.035)], 96, smooth_angle=30))
    return P


def console_demilune(W=1.20, D=0.40, H=0.80):
    """Console: a half-round (D-shaped) top with a deep curved apron, on a single curved panel
    leg that follows the front arc, back flat to the wall."""
    P = {"top": [], "base": []}
    R = W / 2; sy = D / R
    from shapely import affinity
    half = affinity.scale(Point(0, 0).buffer(R, quad_segs=64).intersection(sbox(-R, -R, R, 0)), 1, sy)
    half = affinity.translate(half, 0, D / 2)
    P["top"].append(_ext("top", half, H - 0.03, H, 0.003))
    ring = half.buffer(-0.02).difference(half.buffer(-0.06)).difference(sbox(-W, D / 2 - 0.05, W, D))
    P["base"].append(_ext("apron", ring, H - 0.15, H - 0.031, 0.002))
    leg = ring.intersection(sbox(-R * 0.35, -D, R * 0.35, D))
    P["base"].append(_ext("leg", leg, 0.0, H - 0.151, 0.002))
    P["base"].append(_ext("foot", half.buffer(-0.06).intersection(sbox(-R * 0.4, -D, R * 0.4, D)).difference(half.buffer(-0.20)), 0.0, 0.02, 0.002))
    return P


def sideboard_convex(W=1.80, D=0.46, H=0.78, n=3, plinth=0.08):
    """Sideboard: a gently convex (bowed) front of three doors with vertical shadow gaps, flat
    back, a thin top that follows the bow, recessed plinth."""
    P = {"body": [], "top": [], "base": []}
    bow = 0.06
    xs = np.linspace(-W / 2, W / 2, 49)
    front = [(x, -D / 2 + bow * (1 - (2 * x / W) ** 2) * 0 - bow * (1 - (2 * x / W) ** 2)) for x in xs]
    plan = Polygon(front + [(W / 2, D / 2), (-W / 2, D / 2)])
    plan = Polygon([(x, y + bow / 2) for x, y in plan.exterior.coords])
    P["base"].append(_ext("plinth", plan.buffer(-0.05, join_style=2), 0, plinth + 0.002, 0.002))
    b = _ext("body", plan, plinth, H - 0.025, 0.003); P["body"].append(b)
    for k in range(1, n):
        x = -W / 2 + k * W / n
        _cut(b, pc.box(f"g{k}", (0.006, 0.05, H - plinth - 0.06), (x, -D / 2 - bow / 2 + bow * (2 * x / W) ** 2 - 0.0, plinth + (H - plinth) / 2 - 0.01), 0.0))
    P["top"].append(_ext("top", plan.buffer(0.005, join_style=2), H - 0.025, H, 0.003))
    return P


def media_pill_low(W=2.00, D=0.42, H=0.45, plinth=0.06):
    """Low media unit: a pill-shaped plan with rounded ends, two centre flap doors and an open
    shelf in each rounded end, on a recessed plinth."""
    P = {"body": [], "base": []}
    pl = _pill(W, D)
    P["base"].append(_ext("plinth", _rrect(W - D, D - 0.08, 0.02), 0, plinth + 0.002, 0.002))
    b = _ext("body", pl, plinth, H, 0.005)
    for s in (-1, 1):
        _cut(b, pc.box(f"open{s}", (D * 0.55, D, H - plinth - 0.08), (s * (W / 2 - D * 0.45), -0.04, plinth + (H - plinth) / 2), 0.0))
    _cut(b, pc.box("g0", (0.006, 0.03, H - plinth - 0.06), (0, -D / 2, plinth + (H - plinth) / 2), 0.0))
    for s in (-1, 1):
        _cut(b, pc.box(f"gs{s}", (0.006, 0.03, H - plinth - 0.06), (s * (W / 2 - D * 0.9), -D / 2, plinth + (H - plinth) / 2), 0.0))
    P["body"].append(b)
    return P


def bookcase_round_end(W=1.20, D=0.36, H=1.80, t=0.025, n=5):
    """Bookcase: open shelving whose two outer uprights are full half-round ends, so every shelf
    is pill-shaped at the sides; solid back panel."""
    P = {"wood": [], "back": []}
    for k in range(n + 1):
        z = t / 2 + k * (H - t) / n
        P["wood"].append(_ext(f"s{k}", _pill(W, D), z - t / 2, z + t / 2, 0.002))
    for s in (-1, 1):
        cap = Point(s * (W / 2 - D / 2), 0).buffer(D / 2, quad_segs=24).difference(Point(s * (W / 2 - D / 2), 0).buffer(D / 2 - t, quad_segs=24)).intersection(
            sbox(s * (W / 2 - D / 2), -D, s * W, D) if s > 0 else sbox(-W, -D, -(W / 2 - D / 2), D))
        for k in range(n):
            z0 = t + k * (H - t) / n
            P["wood"].append(_ext(f"cap{s}{k}", cap, z0 + 0.0005, z0 + (H - t) / n - t - 0.0005, 0.001))
    P["back"].append(pc.box("back", (W - D, 0.012, H - 0.002), (0, D / 2 - 0.006 - 0.0005, H / 2), 0.0))
    return P


def desk_pill(W=1.40, D=0.65, H=0.75):
    """Desk: a pill-shaped top with a slim drawer box beneath, on two rounded solid panel legs set
    in from the ends."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _pill(W, D), H - 0.03, H, 0.004))
    P["base"].append(pc.box("drawer", (W * 0.45, D * 0.65, 0.07), (0, 0.02, H - 0.03 - 0.0351), 0.004))
    for s in (-1, 1):
        P["base"].append(_ext(f"leg{s}", _rrect(0.05, D * 0.6, 0.02, s * (W / 2 - 0.26), 0), 0, H - 0.031, 0.003))
    return P


# ================================================================== LIGHTING
def floor_lamp_globe_stem(H=1.55, R=0.16):
    """Floor lamp: a large opal glass globe on a slim straight stem and a heavy round stone
    base."""
    P = {"glass": [], "metal": [], "base": []}
    P["base"].append(pc.cyl("base", 0.14, 0.04, (0, 0, 0), 64, 0.006))
    P["metal"].append(pc.cyl("stem", 0.008, H - 2 * R - 0.03, (0, 0, 0.04), 24, 0.0))
    P["metal"].append(pc.cyl("cup", 0.04, 0.02, (0, 0, H - 2 * R - 0.0), 32, 0.002))
    P["glass"].append(pc.sphere("globe", R, (0, 0, H - R + 0.005), 64))
    return P


def pendant_mushroom(Dm=0.45, H=0.24, drop=0.9):
    """Pendant: a wide shallow opal glass mushroom cap over a smaller opal diffuser dome."""
    P = {"glass": [], "base": [], "metal": []}
    R = Dm / 2
    P["glass"].append(pc.lathe("cap", [(0.02, H), (R * 0.6, H - 0.02), (R * 0.92, H * 0.55), (R, H * 0.40), (R - 0.006, H * 0.40), (R * 0.9, H * 0.53), (R * 0.58, H - 0.026), (0.02, H - 0.006)], 96))
    P["glass"].append(pc.lathe("dome", [(0, H * 0.42), (R * 0.45, H * 0.42), (R * 0.40, H * 0.60), (R * 0.25, H * 0.70), (0, H * 0.73)], 64))
    P["metal"].append(pc.cyl("fit", 0.025, 0.03, (0, 0, H - 0.01), 32, 0.002))
    P["base"].append(_cable("cord", 0, 0, H + 0.02, H + drop - 0.025, 0.003))
    P["base"].append(_canopy("canopy", H + drop, 0.05, 0.025))
    return P


def sconce_globe_plate(R=0.08, plate=0.16):
    """Wall light: an opal glass globe held off a round plaster or metal back plate by a short
    arm; z = 0 at the plate's lower edge."""
    P = {"glass": [], "metal": []}
    p = pc.cyl("plate", plate / 2, 0.015, (0, 0, 0), 64, 0.003); _rot([p], "x", -90); _move([p], (0, 0.0, plate / 2)); P["metal"].append(p)
    P["metal"].append(pc.tube("arm", [(0, 0.0, plate / 2), (0, -0.10, plate / 2)], [0.008, 0.008], 16))
    P["glass"].append(pc.sphere("g", R, (0, -0.10 - R + 0.012, plate / 2), 48))
    return P


def table_lamp_pebble(H=0.42):
    """Table lamp: a smooth flattened pebble-shaped ceramic base with a pleated drum linen shade."""
    P = {"base": [], "shade": [], "metal": []}
    P["base"].append(pc.lathe("body", [(0, 0), (0.08, 0), (0.12, 0.03), (0.13, 0.07), (0.10, 0.12), (0.03, 0.15), (0.015, 0.155), (0, 0.155)], 64, smooth_angle=60))
    P["metal"].append(pc.cyl("stem", 0.007, H - 0.155 - 0.12, (0, 0, 0.155), 16, 0.0))
    sh = pc.lathe("shade", [(0.17, H - 0.24), (0.15, H), (0.146, H), (0.166, H - 0.24)], 96); _ribs(sh, 48, 0.02); P["shade"].append(sh)
    return P


# ================================================================== DECOR / TEXTILE
def mirror_double_circle(W=0.80, H=1.00, t=0.025):
    """Wall mirror: two overlapping circles of different sizes in a single slim continuous frame."""
    P = {"frame": [], "glass": []}
    r1, r2 = W * 0.42, W * 0.30
    shp = Point(-W / 2 + r1, H - r1).buffer(r1, quad_segs=48).union(Point(W / 2 - r2, r2).buffer(r2, quad_segs=48))
    f = pc.extrude("frame", shp.difference(shp.buffer(-0.018)), t, "XZ", 0.0, 0.002); P["frame"].append(f)
    P["glass"].append(pc.extrude("glass", shp.buffer(-0.017), 0.005, "XZ", -t / 2 + 0.006))
    return P


def vases_bubble(n=3):
    """Vase set: three bubble vases of stacked soft spheres in matt ceramic, different heights."""
    P = {"ceramic": []}
    specs = ((-0.11, 0, (0.07, 0.055, 0.04)), (0.05, 0.02, (0.06, 0.045)), (0.16, -0.03, (0.05,)))
    for k, (x, y, rs) in enumerate(specs[:n]):
        z = 0.0; prof = [(0, 0)]
        for r in rs:
            for a in np.linspace(-60, 60, 9):
                prof.append((max(0.012, r * math.cos(math.radians(a))), z + r + r * math.sin(math.radians(a))))
            z += 1.97 * r
        prof += [(0.014, z + 0.01), (0.0, z + 0.01)]
        o = pc.lathe(f"v{k}", prof, 64, smooth_angle=70); _move([o], (x, y, 0)); P["ceramic"].append(o)
    return P


def sculpture_ring_base(R=0.16, t=0.03):
    """Sculpture: a thick soft-section ring standing upright in a slot cut into a block base."""
    P = {"ring": [], "base": []}
    ring = Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - t, quad_segs=48))
    o = pc.extrude("ring", ring, t, "XZ", 0.0, 0.012); _move([o], (0, 0, R + 0.04)); P["ring"].append(o)
    P["base"].append(pc.box("base", (0.16, 0.08, 0.05), (0, 0, 0.025), 0.004))
    return P


def rug_rounded_border(W=2.00, L=3.00, r=0.25, b=0.10, t=0.012):
    """Rug: a rounded-corner rectangle with a carved low-pile border band inset from the edge."""
    P = {"field": [], "border": []}
    outer = _rrect(W, L, r); band = outer.buffer(-b).difference(outer.buffer(-b - 0.05))
    P["field"].append(_ext("field", outer.difference(band.buffer(0.0005)), 0, t, 0.002))
    P["border"].append(_ext("band", band, 0, t - 0.004, 0.0))
    return P
