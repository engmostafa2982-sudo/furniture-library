"""Batch 40: contemporary, third set (bedroom, bathroom, textiles, lighting, decor).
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
from modern_b36 import _bedding


def _rrect(w, d, r, cx=0.0, cy=0.0):
    return sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2).buffer(-r, quad_segs=12).buffer(r, quad_segs=12)


def _oval(w, d, cx=0.0, cy=0.0):
    return affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=64), w / 2, d / 2), cx, cy)


# ================================================================== BEDROOM
def bed_low_channel(mw=1.80, ml=2.00, head_h=0.95, rail_h=0.30, ht=0.10, n=9):
    """Low bed: a rounded-corner upholstered frame and a low headboard of vertical channels with
    a rounded top, on a recessed plinth; shown made up."""
    P = {"frame": [], "base": [], "bedding": [], "cushion": []}
    W, L = mw + 0.10, ml + 0.10 + ht
    yb = L / 2
    P["base"].append(_ext("plinth", _rrect(W - 0.16, L - 0.16, 0.05), 0, 0.06, 0.002))
    P["frame"].append(_ext("rail", _rrect(W, L - ht, 0.06, 0, -ht / 2), 0.06, rail_h, 0.02))
    cw = W / n
    for k in range(n):
        x = -W / 2 + cw * (k + 0.5)
        c, _ = pc.soft_box(f"ch{k}", (cw - 0.004, ht, head_h - 0.06), (x, yb - ht / 2, 0.06 + (head_h - 0.06) / 2), 0.03, 6, 0.01, 0.004, welts=False)
        P["frame"].append(c)
    _bedding(mw, ml, rail_h, P)
    for o in P["bedding"] + P["cushion"]:
        o.location.y -= ht / 2 + 0.005; pc.apply_tf(o)
    return P


def bed_oak_floating(mw=1.80, ml=2.00, head_h=1.00, frame_h=0.28):
    """Bed: a solid oak platform with rounded corners that appears to float on a deeply
    recessed dark plinth, with an upholstered pillow headboard on an oak back panel; made up."""
    P = {"wood": [], "base": [], "fabric": [], "bedding": [], "cushion": []}
    W, L = mw + 0.16, ml + 0.20
    P["base"].append(_ext("plinth", _rrect(W - 0.40, L - 0.40, 0.05), 0, 0.12, 0.002))
    P["wood"].append(_ext("platform", _rrect(W, L, 0.08), 0.12, frame_h, 0.006))
    yb = L / 2
    P["wood"].append(pc.box("panel", (W, 0.04, head_h - frame_h), (0, yb - 0.02, frame_h + (head_h - frame_h) / 2), 0.004))
    c, ws = pc.soft_box("pad", (W - 0.16, 0.10, (head_h - frame_h) * 0.62), (0, yb - 0.04 - 0.052, frame_h + 0.06 + (head_h - frame_h) * 0.31 + 0.12), 0.03, 8, 0.02, 0.008)
    P["fabric"] += [c] + ws
    _bedding(mw, ml, frame_h, P)
    for o in P["bedding"] + P["cushion"]:
        o.location.y -= 0.06; pc.apply_tf(o)
    return P


def nightstand_drum(Dm=0.45, H=0.52, plinth=0.05):
    """Nightstand: a round drum with one drawer whose front follows the curve, a shadow-gap pull,
    on a recessed round plinth."""
    P = {"body": [], "base": []}
    R = Dm / 2
    P["base"].append(pc.cyl("plinth", R - 0.04, plinth + 0.002, (0, 0, 0), 64, 0.0))
    b = pc.cyl("body", R, H - plinth, (0, 0, plinth), 96, 0.004)
    _cut(b, pc.box("g1", (Dm * 0.7, 0.05, 0.01), (0, -R, H - 0.15), 0.0))
    _cut(b, pc.box("g2", (Dm * 0.7, 0.05, 0.008), (0, -R, H - 0.006), 0.0)); P["body"].append(b)
    return P


def chest_tall_rounded(W=0.80, D=0.46, H=1.20, n=5, plinth=0.07):
    """Tall chest of five drawers with rounded vertical corners and a shadow-gap pull along the
    top of each drawer, on a recessed plinth."""
    P = {"body": [], "base": []}
    pl = _rrect(W, D, 0.08)
    P["base"].append(_ext("plinth", _rrect(W - 0.08, D - 0.08, 0.05), 0, plinth + 0.002, 0.002))
    b = _ext("body", pl, plinth, H, 0.004)
    dh = (H - plinth) / n
    for k in range(n):
        _cut(b, pc.box(f"g{k}", (W - 0.18, 0.03, 0.01), (0, -D / 2, plinth + (k + 1) * dh - 0.005), 0.0))
    P["body"].append(b)
    return P


def dressing_table_oval_mirror(W=1.10, D=0.45, H=0.76, mH=0.70):
    """Dressing table: a rounded-end top with a slim drawer box, on four slim round legs, with an
    oval mirror on a rounded stand fixed at the back."""
    P = {"wood": [], "glass": []}
    P["wood"].append(_ext("top", _pill(W, D), H - 0.03, H, 0.004))
    P["wood"].append(_ext("box", _rrect(W - D, D - 0.06, 0.03), H - 0.15, H - 0.031, 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.018, H - 0.151, (sx * (W / 2 - D / 2), sy * (D / 2 - 0.07), 0), 24, 0.002))
    ov = _oval(mH * 0.72, mH, 0, H + 0.02 + mH / 2)
    P["wood"].append(pc.extrude("mframe", ov.difference(ov.buffer(-0.025)), 0.025, "XZ", D / 2 - 0.04, 0.004))
    P["glass"].append(pc.extrude("mirror", ov.buffer(-0.024), 0.005, "XZ", D / 2 - 0.05))
    P["wood"].append(pc.box("stand", (0.06, 0.04, 0.05), (0, D / 2 - 0.04, H + 0.025), 0.003))
    return P


def bench_pill_upholstered(W=1.40, D=0.42, H=0.46):
    """Bed-end bench: a fully upholstered pill-shaped seat on four slim round oak legs."""
    P = {"fabric": [], "wood": []}
    P["fabric"].append(_ext("seat", _pill(W, D), H - 0.16, H, 0.04))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.tube(f"l{sx}{sy}", [(sx * (W / 2 - 0.20) * 1.03, sy * (D / 2 - 0.08) * 1.08, 0), (sx * (W / 2 - 0.20), sy * (D / 2 - 0.08), H - 0.159)], [0.012, 0.016], 16))
    return P


def chair_slipper_round(W=0.62, D=0.68, H=0.80, seat_h=0.43):
    """Slipper chair: an armless upholstered chair with a rounded tapering back flowing into a
    deep seat, on four short round oak legs."""
    P = {"fabric": [], "wood": []}
    zs = 0.16
    seat = _rrect(W, D - 0.06, 0.12, 0, -0.03)
    P["fabric"].append(_ext("seat", seat, zs, seat_h, 0.04))
    back = _oval(W, 0.34, 0, D / 2 - 0.12).intersection(sbox(-W, D / 2 - 0.22, W, D))
    b = _ext("back", _soft(back, 0.02), zs, H, 0.05)
    co = np.array([v.co[:] for v in b.data.vertices]); top = co[:, 2] > seat_h
    xr = np.abs(co[:, 0]) / (W / 2)
    co[top, 2] = seat_h + (co[top, 2] - seat_h) * (1 - 0.35 * xr[top] ** 2)
    b.data.vertices.foreach_set("co", co.ravel()); b.data.update(); P["fabric"].append(b)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"l{sx}{sy}", 0.018, zs + 0.002, (sx * (W / 2 - 0.08), sy * (D / 2 - 0.10) - 0.02, 0), 24, 0.002))
    return P


# ================================================================== BATH
def basin_dome_round(R=0.20, H=0.14):
    """Countertop basin: a round vessel whose outside rises in a soft dome to a thin rim."""
    P = {"ceramic": []}
    P["ceramic"].append(pc.lathe("b", [(0, 0), (R * 0.6, 0), (R * 0.92, H * 0.35), (R, H * 0.8), (R - 0.004, H), (R - 0.012, H), (R - 0.016, H * 0.8), (R * 0.85, H * 0.3), (R * 0.3, 0.012), (0, 0.012)], 96, smooth_angle=40))
    return P


def towel_ring_round(R=0.10):
    """Towel ring: a round solid ring hung from a short arm on a round wall rose."""
    P = {"metal": []}
    r = pc.extrude("ring", Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - 0.012, quad_segs=48)), 0.012, "XZ", -0.05, 0.004)
    _move([r], (0, 0, R)); P["metal"].append(r)
    rose = pc.cyl("rose", 0.03, 0.012, (0, 0, 0), 32, 0.002); _rot([rose], "x", -90); _move([rose], (0, 0.0, 2 * R + 0.02)); P["metal"].append(rose)
    P["metal"].append(pc.tube("arm", [(0, -0.002, 2 * R + 0.02), (0, -0.05, 2 * R + 0.02), (0, -0.05, 2 * R - 0.004)], [0.006] * 3, 12))
    return P


def mirror_pill_shelf(W=0.55, H=0.95, t=0.03):
    """Bathroom mirror: a pill-shaped mirror on a thin rounded-end ledge shelf at its base."""
    P = {"glass": [], "wood": []}
    shp = _pill(H, W); shp = affinity.rotate(shp, 90, origin=(0, 0)); shp = affinity.translate(shp, 0, 0.04 + H / 2)
    P["glass"].append(pc.extrude("glass", shp, 0.006, "XZ", 0.0))
    P["wood"].append(_ext("shelf", _pill(W + 0.10, 0.12, 0, -0.06), 0.0, 0.025, 0.003))
    return P


# ================================================================== LIGHTING
def pendant_ovoid_cluster(W=0.60, n=3, drop=0.9):
    """Pendant: three opal glass ovoids at staggered heights hung from a pill-shaped canopy."""
    P = {"glass": [], "base": []}
    zc = drop + 0.30
    P["base"].append(_ext("canopy", _pill(W, 0.10), zc, zc + 0.03, 0.006))
    for k in range(n):
        x = -W / 2 + 0.10 + k * (W - 0.20) / (n - 1); z = 0.12 + (k % 2) * 0.16
        g = pc.sphere(f"o{k}", 0.09, (x, 0, z), 48, (1, 1, 1.35)); P["glass"].append(g)
        P["base"].append(_cable(f"c{k}", x, 0, z + 0.12, zc, 0.0025))
    return P


def floor_lamp_paper_column(H=1.30, Dm=0.30):
    """Floor lamp: a tall cylinder of ribbed rice paper on a slim round foot ring."""
    P = {"shade": [], "base": [], "bulb": []}
    R = Dm / 2
    sh = pc.lathe("col", [(R, 0.03), (R, H), (R - 0.003, H), (R - 0.003, 0.03)], 128); _ribs(sh, 64, 0.012); P["shade"].append(sh)
    P["base"].append(pc.lathe("foot", [(0, 0), (R + 0.01, 0), (R + 0.01, 0.03), (0, 0.03)], 96))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, H * 0.6), 24))
    return P


def table_lamp_orb_plinth(H=0.40, R=0.13):
    """Table lamp: an opal glass orb resting in a shallow cup on a square-rounded stone plinth."""
    P = {"glass": [], "base": []}
    P["base"].append(_ext("plinth", _rrect(0.20, 0.20, 0.04), 0, 0.10, 0.006))
    P["base"].append(pc.lathe("cup", [(0, 0.10), (0.06, 0.10), (0.07, 0.13), (0.065, 0.13), (0.055, 0.11), (0, 0.11)], 64))
    P["glass"].append(pc.sphere("orb", R, (0, 0, 0.10 + R - 0.0), 64))
    return P


def ceiling_dome_soft(Dm=0.40, H=0.12):
    """Flush ceiling light: a soft opal dome in a slim round plaster-white rim; z = 0 at the
    bottom of the dome."""
    P = {"glass": [], "metal": []}
    R = Dm / 2
    P["glass"].append(pc.lathe("dome", [(0, 0), (R * 0.5, 0.008), (R * 0.85, 0.035), (R - 0.02, H - 0.03), (0, H - 0.03)], 96, smooth_angle=60))
    P["metal"].append(pc.lathe("rim", [(R - 0.03, H - 0.031), (R, H - 0.031), (R, H), (R - 0.03, H)], 96))
    return P


# ================================================================== DECOR / TEXTILES
def mirror_wavy(W=0.70, H=0.95, amp=0.025, n=6, t=0.022):
    """Wall mirror: an oval with a softly wavy edge in a slim continuous frame."""
    P = {"frame": [], "glass": []}
    a = np.linspace(0, 2 * math.pi, 240, endpoint=False)
    r = 1 + amp / (W / 2) * np.sin(n * a)
    shp = Polygon(np.c_[W / 2 * r * np.cos(a), H / 2 + H / 2 * r * np.sin(a)])
    P["frame"].append(pc.extrude("frame", shp.difference(shp.buffer(-0.016)), t, "XZ", 0.0, 0.002))
    P["glass"].append(pc.extrude("glass", shp.buffer(-0.015), 0.005, "XZ", -t / 2 + 0.006))
    return P


def art_plaster_arcs(W=0.70, H=0.90, t=0.03):
    """Wall art: a framed plaster panel with three nested raised arcs in low relief."""
    P = {"panel": [], "relief": [], "frame": []}
    P["frame"].append(pc.extrude("frame", sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + 0.025, 0.025, W / 2 - 0.025, H - 0.025)), t, "XZ", 0.0, 0.002))
    P["panel"].append(pc.extrude("panel", sbox(-W / 2 + 0.025, 0.025, W / 2 - 0.025, H - 0.025), 0.012, "XZ", t / 2 - 0.006 - 0.004))
    for k, r in enumerate((0.26, 0.19, 0.12)):
        arc = Point(0, 0.12).buffer(r, quad_segs=48).difference(Point(0, 0.12).buffer(r - 0.025, quad_segs=48)).intersection(sbox(-W, 0.12, W, H))
        arc = arc.union(sbox(-r, 0.06, -r + 0.025, 0.12)).union(sbox(r - 0.025, 0.06, r, 0.12))
        o = pc.extrude(f"arc{k}", arc, 0.012, "XZ", t / 2 - 0.016 - 0.006 - 0.0005, 0.003); _move([o], (0, 0, 0.10)); P["relief"].append(o)
    return P


def vase_amphora_soft(H=0.45, R=0.13):
    """Vase: a soft amphora-like body with a narrow neck and a wide rolled lip, matt glaze."""
    P = {"ceramic": []}
    prof = [(0, 0), (R * 0.45, 0), (R * 0.85, H * 0.12), (R, H * 0.35), (R * 0.85, H * 0.6), (R * 0.32, H * 0.82), (R * 0.28, H * 0.92), (R * 0.42, H * 0.985), (R * 0.40, H), (R * 0.22, H), (R * 0.22, H * 0.9), (0, H * 0.9)]
    P["ceramic"].append(pc.lathe("v", prof, 96, smooth_angle=60))
    return P


def candle_spheres(n=3):
    """Candle set: three ivory sphere candles of different sizes on a round oak tray."""
    P = {"wax": [], "wood": []}
    P["wood"].append(pc.lathe("tray", [(0, 0), (0.15, 0), (0.15, 0.018), (0.142, 0.018), (0.14, 0.008), (0, 0.008)], 96))
    for k, (x, y, r) in enumerate(((-0.06, 0.02, 0.05), (0.05, 0.03, 0.04), (0.02, -0.06, 0.032))[:n]):
        P["wax"].append(pc.sphere(f"c{k}", r, (x, y, 0.008 + r - 0.004), 48))
    return P


def tray_oval_oak(W=0.50, D=0.32, H=0.04):
    """Tray: a solid oak oval tray with a softly raised rim and two finger slots."""
    P = {"wood": []}
    o = _oval(W, D)
    b = _ext("base", o, 0, 0.012, 0.002)
    rim = _ext("rim", o.difference(o.buffer(-0.012)), 0.012, H, 0.004)
    for s in (-1, 1):
        _cut(rim, pc.box(f"slot{s}", (0.04, 0.10, 0.012), (s * (W / 2 - 0.006), 0, H - 0.01), 0.0))
    P["wood"] += [b, rim]
    return P


def rug_pebble_round(Dm=2.00, t=0.014, seed=5):
    """Round rug: a soft circle with three carved pebble shapes in a lower pile."""
    P = {"field": [], "pebble": []}
    R = Dm / 2; rng = np.random.default_rng(seed)
    disc = Point(0, 0).buffer(R, quad_segs=64)
    peb = []
    for (cx, cy, s) in ((-R * 0.35, R * 0.2, 0.30), (R * 0.25, -R * 0.15, 0.24), (R * 0.1, R * 0.45, 0.16)):
        a = np.linspace(0, 2 * math.pi, 9)[:-1]
        pts = [(cx + R * s * (0.8 + 0.3 * rng.random()) * math.cos(t_), cy + R * s * 0.7 * (0.8 + 0.3 * rng.random()) * math.sin(t_)) for t_ in a]
        peb.append(Polygon(pts).buffer(R * s * 0.2, quad_segs=16))
    from shapely.ops import unary_union
    pu = unary_union(peb).intersection(disc.buffer(-0.08))
    P["field"].append(_ext("field", disc.difference(pu.buffer(0.001)), 0, t, 0.002))
    P["pebble"].append(_ext("peb", pu, 0, t - 0.005, 0.0))
    return P


def throw_soft_folded(W=0.60, D=0.40, n=4):
    """Throw: a heavy knit throw folded in a neat stack of soft layers."""
    P = {"fabric": []}
    for k in range(n):
        c, _ = pc.soft_box(f"l{k}", (W - 0.004 * k, D - 0.004 * k, 0.022), (0.002 * k, 0, 0.013 + k * 0.027), 0.007, 6, 0.003, 0.0, welts=False)
        P["fabric"].append(c)
    return P
