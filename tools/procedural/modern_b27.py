"""Batch 27: modern sub-styles (monochrome, brutalist, mid-century, quiet luxury). Procedural
builders, owned geometry, all designs original. Each returns {slot: [objects]} in metres, Z up,
front -Y, origin at the footprint centre on the floor (pendants: z = 0 at the underside of the
shade, ceiling at the top)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from modern_family import _taper_leg
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _void(target, geom, z0, z1):
    """Cut a plan-shaped void (XY extrusion) out of target."""
    _cut(target, _ext("void", geom, z0, z1))


def _voidXZ(target, geom, y0, y1):
    """Cut a front-elevation-shaped void (XZ, through y0..y1)."""
    c = pc.extrude("voidxz", geom, y1 - y0, "XZ", 0.0); _move([c], (0, (y0 + y1) / 2, 0)); _cut(target, c)


# ================================================================== MONOCHROME
def coffee_drum_split(Dm=0.90, H=0.36, top_t=0.05, base_r=0.62, gap=0.025):
    """Round coffee table: a top disc over a narrower drum base, the two parted by a recessed
    shadow gap so the top reads as floating."""
    P = {"top": [], "base": []}
    R = Dm / 2
    P["top"].append(pc.cyl("top", R, top_t, (0, 0, H - top_t), 128, 0.004))
    P["base"].append(pc.cyl("drum", R * base_r, H - top_t - gap, (0, 0, 0.0), 128, 0.003))
    P["base"].append(pc.cyl("neck", R * base_r - 0.04, gap + 0.0005, (0, 0, H - top_t - gap - 0.0002), 96, 0.0))
    return P


def side_cube_open(S=0.42, H=0.50, bar=0.018, top_t=0.02):
    """Open cube side table: square-section steel frame with a stone top laid in flush and a
    lower stone shelf."""
    P = {"metal": [], "stone": []}
    h = S / 2 - bar / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"post{sx}{sy}", (bar, bar, H - top_t), (sx * h, sy * h, (H - top_t) / 2), 0.001))
    for z in (bar / 2 + 0.0004, H - top_t - bar / 2):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"rx{z:.2f}{sy}", (S - 2 * bar - 0.0008, bar, bar), (0, sy * h, z), 0.001))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"ry{z:.2f}{sx}", (bar, S - 2 * bar - 0.0008, bar), (sx * h, 0, z), 0.001))
    P["stone"].append(pc.box("top", (S, S, top_t), (0, 0, H - top_t / 2), 0.002))
    P["stone"].append(pc.box("shelf", (S - 2 * bar - 0.002, S - 2 * bar - 0.002, 0.015), (0, 0, bar + 0.0075 + 0.0008), 0.0015))
    return P


def dining_chair_parsons(W=0.48, D=0.56, H=0.86, seat_h=0.47, leg=0.025):
    """Upholstered dining chair: tailored seat block and a straight padded back with a slight
    rake, on four slim square black-steel legs, the rear two continuing up inside the back."""
    P = {"fabric": [], "metal": []}
    st = 0.09
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"fl{sx}", (leg, leg, seat_h - st), (sx * (W / 2 - 0.03), -D / 2 + 0.04, (seat_h - st) / 2), 0.001))
        P["metal"].append(pc.box(f"rl{sx}", (leg, leg, seat_h - st), (sx * (W / 2 - 0.03), D / 2 - 0.05, (seat_h - st) / 2), 0.001))
    P["metal"].append(pc.box("frame", (W - 0.04, D - 0.07, 0.025), (0, -0.005, seat_h - st - 0.0125), 0.001))
    c, ws = pc.soft_box("seat", (W, D - 0.02, st), (0, -0.01, seat_h - st / 2 + 0.0005), 0.02, 8, 0.008, 0.004, welts=True, welt_r=0.003)
    P["fabric"] += [c] + ws
    bh = H - seat_h + 0.01
    b, bw = pc.soft_box("back", (W, 0.075, bh), (0, 0, 0), 0.02, 8, 0.008, 0.003, welts=True, welt_r=0.003)
    for o in [b] + bw:
        o.rotation_euler = (math.radians(-6), 0, 0); o.location = (0, D / 2 - 0.04, seat_h - 0.01 + bh / 2); pc.apply_tf(o)
    P["fabric"] += [b] + bw
    return P


def table_slab_blades(W=2.00, D=0.95, H=0.75, top_t=0.03, blade_t=0.10, inset=0.30):
    """Dining table: a thin stone slab top on two solid-surface blade legs set in from the ends,
    each blade a deep rectangle with softened edges, with a recessed steel plate under the top."""
    P = {"top": [], "base": []}
    P["top"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.003))
    lh = H - top_t - 0.012
    for sx in (-1, 1):
        x = sx * (W / 2 - inset)
        P["base"].append(pc.box(f"blade{sx}", (blade_t, D - 0.24, lh), (x, 0, lh / 2), 0.006))
        P["base"].append(pc.box(f"plate{sx}", (blade_t - 0.03, D - 0.30, 0.0125), (x, 0, lh + 0.0062), 0.0))
    return P


def pendant_disc(Dm=0.50, t=0.035, drop=0.90):
    """Disc pendant: a flat round metal shade with a softly radiused rim and an opal diffuser set
    into its underside, hung on three fine steel wires from a round canopy."""
    P = {"metal": [], "glass": [], "base": []}
    R = Dm / 2
    prof = [(0.0, 0.0), (R - 0.03, 0.0), (R - 0.03, 0.004), (R - 0.006, 0.004), (R, 0.012), (R, t - 0.008), (R - 0.008, t), (0.0, t)]
    P["metal"].append(pc.lathe("disc", prof, 128, smooth_angle=35))
    P["glass"].append(pc.cyl("diffuser", R - 0.032, 0.0035, (0, 0, 0.0005), 96, 0.0))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        x, y = 0.6 * R * math.cos(a), 0.6 * R * math.sin(a)
        top = (0.055 * math.cos(a), 0.055 * math.sin(a), t + drop - 0.03)               # wires gather to the canopy
        P["base"].append(pc.tube(f"wire{k}", [(x, y, t - 0.001), top], [0.0008, 0.0008], 8))
    P["base"].append(_cable("cord", 0, 0, t, t + drop - 0.03, 0.0025))
    P["base"].append(_canopy("canopy", t + drop, 0.07, 0.03))
    return P


def vases_pair_bw(H1=0.42, H2=0.28):
    """Two vases, one tall bottle in black, one squat round vase in white."""
    P = {"black": [], "white": []}
    t = 0.006
    p1 = [(0.0, 0.0), (0.055, 0.0), (0.07, 0.03), (0.075, H1 * 0.45), (0.05, H1 * 0.75), (0.022, H1 * 0.86), (0.022, H1),
          (0.022 - t, H1), (0.022 - t, H1 * 0.86), (0.0, H1 * 0.86)]
    v1 = pc.lathe("tall", p1, 96, smooth_angle=50); _move([v1], (-0.08, 0.02, 0)); P["black"].append(v1)
    p2 = [(0.0, 0.0), (0.07, 0.0), (0.12, H2 * 0.35), (0.11, H2 * 0.75), (0.06, H2 * 0.95), (0.05, H2), (0.05 - t, H2),
          (0.05 - t, H2 * 0.9), (0.0, H2 * 0.9)]
    v2 = pc.lathe("round", p2, 96, smooth_angle=50); _move([v2], (0.12, -0.03, 0)); P["white"].append(v2)
    return P


def table_lamp_globe(base=0.13, H=0.52, R=0.12, round_base=False):
    """Table lamp: a solid block base, a slim polished stem and an opal glass globe."""
    P = {"base": [], "metal": [], "glass": []}
    bh = base * 0.75
    if round_base: P["base"].append(pc.cyl("base", base / 2, bh, (0, 0, 0), 64, 0.004))
    else: P["base"].append(pc.box("base", (base, base, bh), (0, 0, bh / 2), 0.004))
    zc = H - R
    P["metal"].append(pc.cyl("stem", 0.007, zc - R * 0.6 - bh + 0.002, (0, 0, bh - 0.001), 24, 0.0))
    P["metal"].append(pc.cyl("cup", 0.03, 0.025, (0, 0, zc - R * 0.6 - 0.02), 48, 0.002))
    P["glass"].append(pc.sphere("globe", R, (0, 0, zc), 48))
    return P


# ================================================================== BRUTALIST
def coffee_blocks(W=1.10, D=0.62, H=0.34, top_t=0.09):
    """Coffee table in cast concrete: a thick top slab resting on two offset blocks of different
    size, one under each end, so the slab overhangs unevenly."""
    P = {"concrete": []}
    P["concrete"].append(pc.box("slab", (W, D, top_t), (0, 0, H - top_t / 2), 0.005))
    bh = H - top_t
    P["concrete"].append(pc.box("blockA", (0.34, D - 0.14, bh - 0.001), (-W / 2 + 0.26, 0.03, (bh - 0.001) / 2), 0.004))
    P["concrete"].append(pc.box("blockB", (0.22, D * 0.55, bh - 0.001), (W / 2 - 0.20, -0.06, (bh - 0.001) / 2), 0.004))
    return P


def side_drum_void(Dm=0.45, H=0.48, slot=0.14):
    """Side table: a cast concrete drum with a deep horizontal slot cut through the front for a
    book or a tray."""
    P = {"concrete": []}
    d = pc.cyl("drum", Dm / 2, H, (0, 0, 0), 96, 0.004)
    z0 = H * 0.42
    _cut(d, pc.box("slot", (Dm * 0.78, Dm * 0.7, slot), (0, -Dm * 0.2, z0 + slot / 2), 0.0))
    P["concrete"].append(d)
    return P


def console_slab(W=1.60, D=0.40, H=0.78, top_t=0.08, leg_w=0.22):
    """Console: a board-formed concrete top slab on two solid end blocks set in 12 cm, a thin
    shadow gap between top and blocks."""
    P = {"concrete": []}
    P["concrete"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004))
    lh = H - top_t - 0.01
    for sx in (-1, 1):
        P["concrete"].append(pc.box(f"leg{sx}", (leg_w, D - 0.05, lh), (sx * (W / 2 - 0.12 - leg_w / 2), 0, lh / 2), 0.004))
        P["concrete"].append(pc.box(f"pad{sx}", (leg_w - 0.06, D - 0.11, 0.0105), (sx * (W / 2 - 0.12 - leg_w / 2), 0, lh + 0.0052), 0.0))
    return P


def table_concrete_monolith(W=2.20, D=1.00, H=0.75, top_t=0.06, leg_t=0.14):
    """Dining table in cast concrete: a thin-edged top on two thick slab legs set in from the
    ends; each leg tapers in plan from 80 cm at the top to 60 cm at the floor."""
    P = {"concrete": []}
    P["concrete"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004))
    lh = H - top_t
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.38)
        prof = Polygon([(-0.30, 0.0), (0.30, 0.0), (0.40, lh - 0.0005), (-0.40, lh - 0.0005)])
        leg = pc.extrude(f"leg{sx}", prof, leg_t, "YZ", 0.0, bevel=0.004)
        _move([leg], (x, 0, 0)); P["concrete"].append(leg)
    return P


def bench_concrete(W=1.60, D=0.40, H=0.45, seat_t=0.04):
    """Bench: a cast concrete U (two end walls and a thick bottom-free span) with a solid oak
    seat board laid on top."""
    P = {"concrete": [], "wood": []}
    sh = H - seat_t
    body = pc.box("body", (W, D, sh), (0, 0, sh / 2), 0.004)
    _cut(body, pc.box("arch", (W - 0.24, D + 0.02, sh - 0.10), (0, 0, (sh - 0.10) / 2 - 0.001), 0.0))
    P["concrete"].append(body)
    P["wood"].append(pc.box("seat", (W - 0.02, D - 0.02, seat_t), (0, 0, sh + seat_t / 2 + 0.0004), 0.003))
    return P


def floor_lamp_monolith(S=0.16, H=1.45):
    """Floor lamp: a square concrete column with an opal glass cap that washes light up the
    wall and ceiling; foot switch on a cord at the back."""
    P = {"concrete": [], "glass": []}
    col = pc.box("column", (S, S, H - 0.06), (0, 0, (H - 0.06) / 2), 0.004)
    P["concrete"].append(col)
    P["glass"].append(pc.box("cap", (S - 0.02, S - 0.02, 0.0605), (0, 0, H - 0.06 + 0.03), 0.006))
    return P


def lamp_mushroom_concrete(Dm=0.34, H=0.42):
    """Table lamp in cast concrete: a thick round stem and a heavy dome shade, its underside
    open over an opal diffuser."""
    P = {"concrete": [], "glass": []}
    R = Dm / 2; zs = H * 0.55
    P["concrete"].append(pc.lathe("stem", [(0, 0), (0.08, 0), (0.08, 0.02), (0.05, 0.04), (0.045, zs), (0, zs)], 64))
    prof = [(0, H), (R * 0.35, H - 0.004), (R * 0.8, H - 0.05), (R, zs + 0.03), (R, zs), (R - 0.02, zs), (R - 0.02, zs + 0.025),
            (R * 0.75, H - 0.065), (0.06, H - 0.03), (0.06, zs + 0.06), (0, zs + 0.06)]
    P["concrete"].append(pc.lathe("dome", prof, 96, smooth_angle=40))
    P["glass"].append(pc.cyl("diffuser", R - 0.0205, 0.003, (0, 0, zs + 0.02), 96, 0.0))
    return P


def sculpture_stacked(H=0.45):
    """Table sculpture: three cast concrete forms balanced on one another, a square block, a
    disc on edge's worth of drum and a half sphere."""
    P = {"concrete": []}
    P["concrete"].append(pc.box("block", (0.22, 0.16, 0.16), (0, 0, 0.08), 0.004))
    P["concrete"].append(pc.cyl("drum", 0.075, 0.12, (0.02, 0.0, 0.1605), 64, 0.003))
    hs = pc.lathe("half", [(0, 0), (0.09, 0), (0.09 * math.cos(math.radians(30)), 0.045), (0.045, 0.078), (0, 0.09)], 64)
    _move([hs], (0.01, 0.0, 0.2810)); P["concrete"].append(hs)
    return P


def media_slab(W=2.00, D=0.40, H=0.38, t=0.05):
    """Low TV bench in glass-fibre reinforced concrete: a long box with a full-height open bay
    at one end and two push-to-open drawers, set on a recessed plinth."""
    P = {"concrete": [], "drawer": []}
    plinth = 0.05
    P["concrete"].append(pc.box("plinth", (W - 0.10, D - 0.08, plinth), (0, 0.01, plinth / 2), 0.002))
    body = pc.box("body", (W, D, H - plinth), (0, 0, plinth + (H - plinth) / 2 + 0.0005), 0.004)
    bay = 0.62
    _cut(body, pc.box("bay", (bay, D, H - plinth - 2 * t), (-W / 2 + t + bay / 2, -t, plinth + (H - plinth) / 2), 0.0))
    _cut(body, pc.box("dr", (W - 3 * t - bay, D, H - plinth - 2 * t), (W / 2 - t - (W - 3 * t - bay) / 2, -t, plinth + (H - plinth) / 2), 0.0))
    P["concrete"].append(body)
    dw = (W - 3 * t - bay) / 2 - 0.002; x0 = -W / 2 + 2 * t + bay
    for k in range(2):
        P["drawer"].append(pc.box(f"front{k}", (dw - 0.002, 0.02, H - plinth - 2 * t - 0.004),
                                  (x0 + dw / 2 + k * (dw + 0.004), -D / 2 + 0.012, plinth + (H - plinth) / 2), 0.002))
    return P


# ================================================================== MID-CENTURY
def lounge_mcm(W=0.74, D=0.80, H=0.78, seat_h=0.40):
    """Lounge chair: two solid-teak side frames (tapered front and back legs joined by a flat
    armrest), a raked seat and back with loose cushions on a slung webbing frame."""
    P = {"wood": [], "cushion": []}
    ar = 0.58
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.03)
        P["wood"].append(_taper_leg(f"fl{sx}", (x, -D / 2 + 0.10, ar - 0.01), (x + sx * 0.02, -D / 2 + 0.06, 0.0), 0.017, 0.011))
        P["wood"].append(_taper_leg(f"bl{sx}", (x, D / 2 - 0.14, ar - 0.01), (x + sx * 0.02, D / 2 - 0.04, 0.0), 0.017, 0.011))
        P["wood"].append(pc.box(f"arm{sx}", (0.055, D - 0.14, 0.024), (x, -0.03, ar + 0.002), 0.004))
        P["wood"].append(pc.box(f"rail{sx}", (0.03, D - 0.22, 0.05), (x, 0.0, seat_h - 0.12), 0.003))
    P["wood"].append(pc.box("front", (W - 0.09, 0.03, 0.05), (0, -D / 2 + 0.10, seat_h - 0.12), 0.003))
    P["wood"].append(pc.box("rearx", (W - 0.09, 0.03, 0.05), (0, D / 2 - 0.12, seat_h - 0.12), 0.003))
    c, ws = pc.soft_box("seat", (W - 0.10, D - 0.24, 0.11), (0, 0, 0), 0.03, 8, 0.012, 0.005, welts=True, welt_r=0.0035)
    for o in [c] + ws:
        o.rotation_euler = (math.radians(-4), 0, 0); o.location = (0, -0.02, seat_h - 0.05); pc.apply_tf(o)
    P["cushion"] += [c] + ws
    bh = H - seat_h + 0.02
    b, bw = pc.soft_box("back", (W - 0.10, 0.10, bh), (0, 0, 0), 0.03, 8, 0.012, 0.005, welts=True, welt_r=0.0035)
    for o in [b] + bw:
        o.rotation_euler = (math.radians(-16), 0, 0); o.location = (0, D / 2 - 0.10, seat_h + bh / 2 - 0.04); pc.apply_tf(o)
    P["cushion"] += [b] + bw
    P["wood"].append(pc.box("backrail", (W - 0.09, 0.025, 0.05), (0, D / 2 - 0.035, seat_h + 0.05), 0.003))
    return P


def coffee_kidney(W=1.20, D=0.62, H=0.38, top_t=0.03):
    """Coffee table with a free-form kidney-shaped top in walnut, on three splayed tapered legs."""
    P = {"wood": []}
    pts = []
    for a in np.linspace(0, 2 * math.pi, 120, endpoint=False):
        r = 1 + 0.18 * math.cos(2 * a + 0.4) - 0.10 * math.sin(a)
        pts.append((W / 2 * math.cos(a) * r / 1.12, D / 2 * math.sin(a) * (1 - 0.25 * math.cos(a) ** 2) / 0.92))
    g = Polygon(pts).buffer(0)
    minx, miny, maxx, maxy = g.bounds
    g = affinity.translate(g, -(minx + maxx) / 2, -(miny + maxy) / 2)
    g = affinity.scale(g, W / (maxx - minx), D / (maxy - miny))
    P["wood"].append(_ext("top", g, H - top_t, H, bevel=0.006))
    for k, (u, v) in enumerate(((-0.30, -0.15), (0.32, -0.10), (0.0, 0.18))):
        x, y = u * W, v * D
        if not g.buffer(-0.05).contains(Point(x, y)):
            p = g.buffer(-0.07).exterior.interpolate(g.buffer(-0.07).exterior.project(Point(x, y))); x, y = p.x, p.y
        d = np.array([x, y]); n = d / (np.linalg.norm(d) + 1e-9)
        P["wood"].append(_taper_leg(f"leg{k}", (x, y, H - top_t + 0.001), (x + n[0] * 0.07, y + n[1] * 0.07, 0.0), 0.018, 0.010))
    return P


def dining_chair_mcm(W=0.48, D=0.52, H=0.78, seat_h=0.45):
    """Dining chair in teak: tapered round legs, the back legs rising and bending back to carry a
    curved, wide top rail; upholstered drop-in seat."""
    P = {"wood": [], "fabric": []}
    sz = seat_h - 0.06
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.035)
        P["wood"].append(_taper_leg(f"fl{sx}", (x, -D / 2 + 0.04, sz), (x + sx * 0.012, -D / 2 + 0.025, 0.0), 0.016, 0.011))
        pts = [(x + sx * 0.012, D / 2 - 0.01, 0.0), (x, D / 2 - 0.05, sz * 0.5), (x, D / 2 - 0.055, sz), (x, D / 2 - 0.04, seat_h + 0.12), (x * 0.98, D / 2 - 0.005, H - 0.03)]
        P["wood"].append(pc.tube(f"bl{sx}", pts, [0.011, 0.014, 0.016, 0.015, 0.013], 20))
    arc = [(x, D / 2 - 0.005 + 0.05 * (1 - (x / (W / 2)) ** 2)) for x in np.linspace(-W / 2 + 0.02, W / 2 - 0.02, 40)]
    rail = Polygon(arc + [(x, y - 0.022) for x, y in reversed(arc)]).buffer(0)
    P["wood"].append(_ext("toprail", rail, H - 0.10, H, bevel=0.004))
    P["wood"].append(pc.box("apronF", (W - 0.09, 0.02, 0.05), (0, -D / 2 + 0.04, sz - 0.025), 0.002))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"apron{sx}", (0.02, D - 0.13, 0.05), (sx * (W / 2 - 0.035), 0.0, sz - 0.025), 0.002))
    P["wood"].append(pc.box("apronB", (W - 0.09, 0.02, 0.05), (0, D / 2 - 0.055, sz - 0.025), 0.002))
    c, ws = pc.soft_box("seat", (W - 0.03, D - 0.05, 0.06), (0, -0.01, seat_h - 0.03), 0.018, 8, 0.008, 0.003, welts=False)
    P["fabric"] += [c] + ws
    return P


def nightstand_mcm(W=0.50, D=0.40, H=0.55, leg_h=0.20):
    """Bedside table in walnut: a box with one drawer over an open shelf, a sculpted finger pull
    cut into the drawer's top edge, on four splayed tapered legs."""
    P = {"wood": [], "drawer": []}
    bh = H - leg_h; t = 0.018
    body = pc.box("box", (W, D, bh), (0, 0, leg_h + bh / 2), 0.004)
    _cut(body, pc.box("open", (W - 2 * t, D, bh - 2 * t), (0, -t, leg_h + bh / 2), 0.0))
    P["wood"].append(body)
    P["wood"].append(pc.box("shelf", (W - 2 * t - 0.001, D - t - 0.002, t), (0, t / 2, leg_h + bh * 0.45), 0.001))
    dh = bh * 0.55 - t - 0.006
    dr = pc.box("drawer", (W - 2 * t - 0.004, 0.02, dh), (0, -D / 2 + 0.010, H - t - 0.003 - dh / 2), 0.002)
    _cut(dr, pc.cyl("pull", 0.045, 0.05, (0, -D / 2 - 0.01, H - t - 0.003 - 0.012), 48, 0.0))
    P["drawer"].append(dr)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.05), sy * (D / 2 - 0.05)
            P["wood"].append(_taper_leg(f"leg{sx}{sy}", (x, y, leg_h + 0.001), (x + sx * 0.025, y + sy * 0.02, 0.0), 0.016, 0.010))
    return P


def desk_mcm(W=1.20, D=0.60, H=0.74, top_t=0.025):
    """Writing desk in teak: a thin top with a lipped back edge, a two-drawer pod hung under the
    right end, on four splayed tapered legs."""
    P = {"wood": [], "drawer": []}
    P["wood"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.003))
    P["wood"].append(pc.box("lip", (W - 0.004, 0.018, 0.02), (0, D / 2 - 0.009, H + 0.01 - 0.0005), 0.003))
    pw = 0.40; ph = 0.16; px = W / 2 - 0.06 - pw / 2
    pod = pc.box("pod", (pw, D - 0.06, ph), (px, 0.0, H - top_t - ph / 2 - 0.0005), 0.003)
    P["wood"].append(pod)
    for k in range(2):
        P["drawer"].append(pc.box(f"dr{k}", (pw - 0.02, 0.015, ph / 2 - 0.012), (px, -(D - 0.06) / 2 - 0.0065, H - top_t - 0.006 - (k + 0.5) * (ph / 2)), 0.002))
        P["drawer"].append(pc.box(f"pull{k}", (0.10, 0.012, 0.012), (px, -(D - 0.06) / 2 - 0.019, H - top_t - 0.012 - k * (ph / 2) - 0.006), 0.003))
    P["wood"].append(pc.box("apron", (W - pw - 0.16, 0.02, 0.06), (-0.06 - pw / 2 + 0.02, D / 2 - 0.08, H - top_t - 0.03 - 0.0005), 0.002))
    lt = H - top_t - 0.0005
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.08), sy * (D / 2 - 0.08)
            if sx > 0: x = W / 2 - 0.06 - pw / 2 + sx * (pw / 2 - 0.03)
            P["wood"].append(_taper_leg(f"leg{sx}{sy}", (x, y, lt - (ph if sx > 0 else 0)), (x + sx * 0.03, y + sy * 0.03, 0.0), 0.019, 0.011))
    return P


# ================================================================== QUIET LUXURY
def side_pedestal_flared(Dm=0.45, H=0.52, waist=0.55):
    """Side table: a solid stone pedestal, its column waisted between a flared base and a round
    top, honed matt."""
    P = {"stone": []}
    R = Dm / 2; rw = R * waist * 0.55
    prof = [(0, 0), (R * 0.82, 0), (R * 0.82, 0.03), (rw * 1.25, 0.12), (rw, H * 0.55), (rw * 1.15, H - 0.08), (R * 0.6, H - 0.035),
            (R, H - 0.032), (R, H - 0.004), (R - 0.004, H), (0, H)]
    P["stone"].append(pc.lathe("ped", prof, 128, smooth_angle=35))
    return P


def lamp_travertine(H=0.58, shade_d=0.40, shade_h=0.26):
    """Table lamp: two stacked stone forms (a low disc and a squat urn) under a straight-sided
    linen drum shade; bronze fittings."""
    P = {"stone": [], "metal": [], "shade": [], "bulb": []}
    P["stone"].append(pc.cyl("disc", 0.085, 0.03, (0, 0, 0), 96, 0.004))
    P["stone"].append(pc.lathe("urn", [(0, 0.03), (0.05, 0.03), (0.09, 0.09), (0.085, 0.16), (0.045, 0.21), (0.03, 0.22), (0, 0.22)], 96))
    zt = H - shade_h
    P["metal"].append(pc.cyl("rod", 0.008, zt + 0.06 - 0.22, (0, 0, 0.2195), 24, 0.0))
    P["metal"].append(pc.cyl("harp", 0.035, 0.008, (0, 0, zt + 0.06), 32, 0.0))
    R = shade_d / 2
    P["shade"].append(pc.lathe("shade", [(R, zt), (R, H), (R - 0.003, H), (R - 0.003, zt)], 128))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zt + 0.10), 24))
    return P
