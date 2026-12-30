"""Batch 33: modern coffee and side tables, benches, poufs, table lamps, pendants, mirrors, wall
art, vases, planters and accessories. Procedural builders, owned geometry, all designs original.
Each returns {slot: [objects]} in metres, Z up, front -Y, origin at the footprint centre on the
floor (pendants: z = 0 at the underside, ceiling at the top; wall pieces stand on z = 0)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from modern_family import _taper_leg
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _bar(name, a, b, r):
    return pc.tube(name, [a, b], [r, r], 16)


def _rbox(name, w, d, z0, z1, r, cx=0.0, cy=0.0, bevel=0.002):
    return _ext(name, _soft(sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2), r), z0, z1, bevel)


def _ring(name, R, r, z, n=64):
    pts = [(R * math.cos(2 * math.pi * k / n), R * math.sin(2 * math.pi * k / n), z) for k in range(n + 1)]
    return pc.tube(name, pts, [r] * (n + 1), 12, cap=False)


# ================================================================== COFFEE / SIDE TABLES
def coffee_square_low(S=1.00, H=0.30):
    """Low square coffee table: a thick top with a deep shadow gap over a smaller square base box,
    the top edges chamfered underneath so it reads thin."""
    P = {"top": [], "base": []}
    t = 0.06
    top = pc.box("top", (S, S, t), (0, 0, H - t / 2), 0.004)
    for sx, sy, w, d in ((0, -1, S, 0.05), (0, 1, S, 0.05), (-1, 0, 0.05, S), (1, 0, 0.05, S)):
        c = pc.box("ch", (w + 0.1, d + 0.1, 0.06), (sx * S / 2, sy * S / 2, H - t - 0.012), 0.0)
        _rot([c], "x" if sy else "y", 45 * (sy or -sx), about=(sx * S / 2, sy * S / 2, H - t)); _cut(top, c)
    P["top"].append(top)
    P["base"].append(pc.box("base", (S * 0.62, S * 0.62, H - t - 0.02), (0, 0, (H - t - 0.02) / 2), 0.003))
    P["base"].append(pc.box("neck", (S * 0.58, S * 0.58, 0.0202), (0, 0, H - t - 0.0101), 0.0))
    return P


def coffee_ring_glass(Dm=0.95, H=0.38):
    """Round coffee table: a clear glass disc resting on a ring of polished tube that stands on
    three bent-rod legs."""
    P = {"glass": [], "metal": []}
    R = Dm / 2
    P["glass"].append(pc.cyl("glass", R, 0.012, (0, 0, H - 0.012), 128, 0.002))
    P["metal"].append(_ring("ring", R * 0.82, 0.012, H - 0.024, 96))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        top = (R * 0.82 * math.cos(a), R * 0.82 * math.sin(a), H - 0.024)
        foot = (R * 0.6 * math.cos(a), R * 0.6 * math.sin(a), 0.012)
        P["metal"].append(pc.tube(f"leg{k}", [top, ((top[0] + foot[0]) / 2 * 1.05, (top[1] + foot[1]) / 2 * 1.05, H * 0.5), foot], [0.012] * 3, 16))
    return P


def coffee_nesting_pair(W=0.90, H=0.38):
    """Pair of nesting coffee tables: a larger rectangle and a smaller one that slides under it,
    both as thin tops on slim square steel frames open at one side."""
    P = {"top": [], "metal": []}
    for k, (w, d, h, x, y) in enumerate(((W, 0.55, H, 0.0, 0.05), (W * 0.62, 0.42, H - 0.06, 0.20, -0.10))):
        P["top"].append(pc.box(f"top{k}", (w, d, 0.02), (x, y, h - 0.01), 0.002))
        for sx in (-1, 1):
            xx = x + sx * (w / 2 - 0.012)
            for sy in (-1, 1):
                P["metal"].append(pc.box(f"l{k}{sx}{sy}", (0.016, 0.016, h - 0.02), (xx, y + sy * (d / 2 - 0.012), (h - 0.02) / 2), 0.001))
            P["metal"].append(pc.box(f"f{k}{sx}", (0.016, d - 0.024, 0.016), (xx, y, 0.008), 0.001))
    return P


def coffee_two_level(W=1.20, D=0.65, H=0.38):
    """Coffee table: two rectangular tops at different heights that overlap in plan, the upper on
    a central block, the lower on a recessed plinth, like stepped slabs."""
    P = {"top": [], "base": []}
    P["top"].append(pc.box("low", (W * 0.70, D, 0.04), (-W * 0.15, 0, H - 0.10 - 0.02), 0.003))
    P["top"].append(pc.box("high", (W * 0.55, D * 0.80, 0.04), (W * 0.225, -0.02, H - 0.02), 0.003))
    P["base"].append(pc.box("plinth", (W * 0.55, D - 0.12, H - 0.14), (-W * 0.18, 0, (H - 0.14) / 2), 0.003))
    P["base"].append(pc.box("block", (W * 0.30, D * 0.50, H - 0.04), (W * 0.30, -0.02, (H - 0.04) / 2), 0.003))
    return P


def side_c_steel(W=0.45, D=0.38, H=0.60):
    """C-shaped side table that slides under a sofa: a top and a floor plate joined by one upright
    at the back, all bent from one band of steel."""
    P = {"metal": [], "top": []}
    t = 0.008
    sec = LineString([(-D / 2 + 0.02, H - t / 2), (D / 2 - t / 2, H - t / 2), (D / 2 - t / 2, t / 2), (-D / 2 + 0.02, t / 2)]).buffer(t / 2, cap_style=2, join_style=1, quad_segs=6)
    P["metal"].append(pc.extrude("band", sec, W, "YZ", 0.0))
    P["top"].append(pc.box("inlay", (W - 0.04, D - 0.06, 0.006), (0, -0.01, H + 0.003), 0.001))
    return P


def side_drum_tray(Dm=0.42, H=0.52):
    """Side table: a round tray top with a raised rim on a slim drum of vertical round rods."""
    P = {"top": [], "metal": []}
    R = Dm / 2
    P["top"].append(pc.lathe("tray", [(0, H - 0.03), (R, H - 0.03), (R, H), (R - 0.008, H), (R - 0.008, H - 0.022), (0, H - 0.022)], 96, smooth_angle=30))
    n = 18
    for k in range(n):
        a = 2 * math.pi * k / n
        P["metal"].append(pc.cyl(f"rod{k}", 0.006, H - 0.03 - 0.012, ((R - 0.04) * math.cos(a), (R - 0.04) * math.sin(a), 0.012), 12, 0.0))
    P["metal"].append(_ring("foot", R - 0.04, 0.008, 0.008, 64))
    return P


def side_cylinder_split(Dm=0.38, H=0.50):
    """Side table: a solid cylinder split horizontally into a top half and bottom half in two
    materials, with a slim recessed waist between."""
    P = {"top": [], "base": []}
    R = Dm / 2
    P["base"].append(pc.cyl("lower", R, H * 0.55, (0, 0, 0), 96, 0.004))
    P["base"].append(pc.cyl("waist", R - 0.02, 0.0202, (0, 0, H * 0.55 - 0.0001), 96, 0.0))
    P["top"].append(pc.cyl("upper", R, H * 0.45 - 0.02, (0, 0, H * 0.55 + 0.02), 96, 0.004))
    return P


def side_triangle(S=0.48, H=0.52):
    """Side table: a triangular top with rounded corners on three slim square legs at the corners,
    joined near the floor by a triangular frame."""
    P = {"top": [], "metal": []}
    pts = [(S / math.sqrt(3) * math.cos(math.radians(90 + 120 * k)), S / math.sqrt(3) * math.sin(math.radians(90 + 120 * k))) for k in range(3)]
    tri = _soft(Polygon(pts), 0.04)
    P["top"].append(_ext("top", tri, H - 0.02, H, 0.002))
    ins = tri.buffer(-0.04)
    cs = list(ins.exterior.coords)
    corners = [min(cs, key=lambda c: (c[0] - p[0]) ** 2 + (c[1] - p[1]) ** 2) for p in pts]
    for k, (x, y) in enumerate(corners):
        P["metal"].append(pc.box(f"l{k}", (0.018, 0.018, H - 0.02), (x, y, (H - 0.02) / 2), 0.001))
    for k in range(3):
        a, b = corners[k], corners[(k + 1) % 3]
        P["metal"].append(_bar(f"r{k}", (a[0], a[1], 0.06), (b[0], b[1], 0.06), 0.007))
    return P


# ================================================================== BENCHES / POUFS
def bench_waterfall(W=1.40, D=0.38, H=0.45, t=0.04):
    """Waterfall bench: one continuous thick board folding down at both ends to the floor, with a
    slim steel stretcher hidden under the seat."""
    P = {"wood": [], "metal": []}
    sec = LineString([(-W / 2 + t / 2, 0.0), (-W / 2 + t / 2, H - t / 2), (W / 2 - t / 2, H - t / 2), (W / 2 - t / 2, 0.0)]).buffer(t / 2, cap_style=2, join_style=2)
    sec = sec.intersection(sbox(-W, 0.0, W, H))
    P["wood"].append(pc.extrude("board", sec, D, "XZ", 0.0, bevel=0.002))
    P["metal"].append(pc.box("str", (W - 2 * t - 0.01, 0.02, 0.02), (0, 0, H - t - 0.01), 0.001))
    return P


def bench_upholstered_steel(W=1.30, D=0.42, H=0.46):
    """Bench: a tailored upholstered seat pad on a slim black steel frame of two rectangular ends
    and a long bottom rail."""
    P = {"fabric": [], "metal": []}
    b = 0.02
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.05)
        sec = sbox(-D / 2 + 0.02, 0, D / 2 - 0.02, H - 0.08).difference(sbox(-D / 2 + 0.02 + b, b, D / 2 - 0.02 - b, H - 0.08 - b))
        e = pc.extrude(f"end{sx}", sec, b, "YZ", x); P["metal"].append(e)
    P["metal"].append(pc.box("rail", (W - 0.10, b, b), (0, 0, b / 2), 0.001))
    P["metal"].append(pc.box("pan", (W - 0.06, D - 0.06, 0.012), (0, 0, H - 0.08 + 0.006), 0.001))
    c, ws = pc.soft_box("seat", (W, D, 0.07), (0, 0, H - 0.035), 0.02, 8, 0.008, 0.004, True, 0.003)
    P["fabric"] += [c] + ws
    return P


def pouf_cylinder_band(Dm=0.50, H=0.42):
    """Pouf: an upholstered drum with a contrast leather band around the middle and welted
    top edge."""
    P = {"fabric": [], "leather": []}
    R = Dm / 2
    P["fabric"].append(pc.lathe("drum", [(0, 0.0), (R - 0.02, 0.0), (R, 0.02), (R, H - 0.03), (R - 0.03, H), (0, H + 0.006)], 96, smooth_angle=40))
    P["leather"].append(pc.lathe("band", [(R - 0.001, H * 0.42), (R + 0.004, H * 0.42), (R + 0.004, H * 0.58), (R - 0.001, H * 0.58), (R - 0.001, H * 0.42)], 96))
    return P


def pouf_square_tailored(S=0.55, H=0.40):
    """Square pouf: a tailored upholstered cube with welts, on four tiny recessed metal glides."""
    P = {"fabric": [], "metal": []}
    c, ws = pc.soft_box("cube", (S, S, H - 0.02), (0, 0, 0.02 + (H - 0.02) / 2), 0.025, 8, 0.012, 0.006, True, 0.0035)
    P["fabric"] += [c] + ws
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"g{sx}{sy}", 0.015, 0.022, (sx * (S / 2 - 0.06), sy * (S / 2 - 0.06), 0.0), 24, 0.001))
    return P


# ================================================================== LAMPS
def table_lamp_mushroom_metal(Dm=0.32, H=0.42):
    """Table lamp: a spun-metal mushroom dome on a slim stem and flat round base, the dome lit from
    inside onto the base."""
    P = {"metal": [], "bulb": []}
    R = Dm / 2
    P["metal"].append(pc.cyl("base", 0.09, 0.015, (0, 0, 0), 64, 0.002))
    P["metal"].append(pc.cyl("stem", 0.009, H - 0.13, (0, 0, 0.015), 24, 0.0))
    P["metal"].append(pc.lathe("dome", [(0.012, H), (0.06, H - 0.006), (0.13, H - 0.05), (R, H - 0.12), (R - 0.003, H - 0.122), (0.128, H - 0.053), (0.058, H - 0.009), (0.012, H - 0.004)], 96))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, H - 0.08), 24))
    return P


def table_lamp_cube_glass(S=0.20, H=0.32):
    """Table lamp: a cube of opal glass resting on a thin square metal tray base."""
    P = {"glass": [], "metal": []}
    P["metal"].append(pc.box("tray", (S + 0.03, S + 0.03, 0.02), (0, 0, 0.01), 0.002))
    P["glass"].append(pc.box("cube", (S, S, H - 0.02), (0, 0, 0.02 + (H - 0.02) / 2), 0.012, 4))
    return P


def table_lamp_cone_stem(H=0.55):
    """Table lamp: an upturned tapered drum shade on a thin straight stem rising from a solid
    cylinder base."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    P["base"].append(pc.cyl("base", 0.07, 0.10, (0, 0, 0), 64, 0.004))
    P["metal"].append(pc.cyl("stem", 0.008, H - 0.30, (0, 0, 0.10), 24, 0.0))
    P["shade"].append(pc.lathe("shade", [(0.11, H - 0.20), (0.18, H), (0.177, H), (0.107, H - 0.20)], 96))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, H - 0.17), 24))
    return P


def table_lamp_arc_disc(H=0.45):
    """Table lamp: a quarter-circle flat steel arm rising from a disc base and ending in a small
    flat disc shade facing down."""
    P = {"metal": [], "glass": []}
    P["metal"].append(pc.cyl("base", 0.10, 0.02, (0, 0, 0), 64, 0.003))
    R = H - 0.05
    arc = Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - 0.015, quad_segs=48)).intersection(sbox(0, 0, R + 0.01, R + 0.01))
    a = pc.extrude("arm", arc, 0.012, "XZ", 0.0); _move([a], (-R + 0.0075, 0, 0.02)); P["metal"].append(a)
    P["metal"].append(pc.cyl("disc", 0.09, 0.015, (-R + 0.0075 - 0.0, 0, R + 0.02 - 0.0), 64, 0.002))
    P["glass"].append(pc.cyl("diff", 0.08, 0.003, (-R + 0.0075, 0, R + 0.0185), 64, 0.0))
    return P


def pendant_cylinder_tube(Dm=0.12, L=0.40, drop=0.90):
    """Pendant: a slim vertical metal cylinder open at the bottom with a recessed opal disc, on a
    fine cord to a small canopy; meant to hang in rows."""
    P = {"metal": [], "glass": [], "base": []}
    R = Dm / 2
    P["metal"].append(pc.lathe("tube", [(R - 0.003, 0.0), (R, 0.0), (R, L), (0.0, L), (0.0, L - 0.003), (R - 0.003, L - 0.003)], 64))
    P["glass"].append(pc.cyl("diff", R - 0.004, 0.003, (0, 0, 0.02), 48, 0.0))
    P["base"].append(_cable("cord", 0, 0, L, L + drop - 0.025, 0.002))
    P["base"].append(_canopy("canopy", L + drop, 0.05, 0.025))
    return P


def pendant_saucer_wide(Dm=0.70, drop=0.80):
    """Pendant: a wide shallow saucer shade of spun metal, white inside, with an opal disc closing
    the bottom opening."""
    P = {"metal": [], "glass": [], "base": []}
    R = Dm / 2
    prof = [(0.03, 0.14), (0.06, 0.135), (R * 0.75, 0.05), (R, 0.012), (R - 0.004, 0.009), (R * 0.75 - 0.003, 0.046), (0.058, 0.131), (0.03, 0.136)]
    P["metal"].append(pc.lathe("saucer", prof, 128))
    P["glass"].append(pc.cyl("diff", R * 0.40, 0.004, (0, 0, 0.065), 96, 0.0))
    P["base"].append(_cable("cord", 0, 0, 0.14, 0.14 + drop - 0.03, 0.0025))
    P["base"].append(_canopy("canopy", 0.14 + drop, 0.07, 0.03))
    return P


def pendant_linear_bar(L=1.20, drop=0.80):
    """Linear pendant: a slim rectangular aluminium bar with an opal diffuser along its underside,
    hung on two fine wires; over dining tables."""
    P = {"metal": [], "glass": [], "base": []}
    P["metal"].append(pc.box("bar", (L, 0.05, 0.035), (0, 0, 0.0175 + 0.003), 0.003))
    P["glass"].append(pc.box("diff", (L - 0.01, 0.04, 0.004), (0, 0, 0.002), 0.0))
    for sx in (-1, 1):
        P["base"].append(_cable(f"w{sx}", sx * (L / 2 - 0.10), 0, 0.038, 0.038 + drop - 0.025, 0.0009))
        P["base"].append(_canopy(f"c{sx}", 0.038 + drop, 0.035, 0.025) if False else pc.cyl(f"c{sx}", 0.035, 0.02, (sx * (L / 2 - 0.10), 0, 0.038 + drop - 0.02), 32, 0.002))
    return P


def pendant_glass_cylinder(Dm=0.18, H=0.30, drop=0.90):
    """Pendant: a clear ribbed glass cylinder closed at the top by a metal cap, an exposed filament
    lamp inside."""
    P = {"glass": [], "metal": [], "bulb": [], "base": []}
    R = Dm / 2
    g = pc.lathe("glass", [(R, 0.0), (R, H - 0.02), (R - 0.004, H - 0.02), (R - 0.004, 0.0)], 96)
    P["glass"].append(g)
    P["metal"].append(pc.cyl("cap", R + 0.004, 0.03, (0, 0, H - 0.025), 96, 0.003))
    P["bulb"].append(pc.sphere("bulb", 0.035, (0, 0, H * 0.45), 24, (1, 1, 1.3)))
    P["base"].append(_cable("cord", 0, 0, H + 0.005, H + drop - 0.025, 0.0025))
    P["base"].append(_canopy("canopy", H + drop, 0.05, 0.025))
    return P


# ================================================================== MIRRORS / WALL ART
def mirror_arch_slim(W=0.70, H=1.60):
    """Arched wall mirror: a tall round-headed mirror in a very slim metal frame."""
    P = {"glass": [], "metal": []}
    shp = sbox(-W / 2, 0, W / 2, H - W / 2).union(Point(0, H - W / 2).buffer(W / 2, quad_segs=48))
    P["metal"].append(pc.extrude("frame", shp.difference(shp.buffer(-0.012)), 0.025, "XZ", 0.0))
    P["glass"].append(pc.extrude("glass", shp.buffer(-0.011), 0.005, "XZ", -0.002))
    P["metal"].append(pc.extrude("back", shp.buffer(-0.0115), 0.008, "XZ", 0.005))
    return P


def mirror_offset_rect(W=0.60, H=0.90):
    """Wall mirror: two overlapping rectangles, a frameless mirror laid over a slightly offset solid
    panel that shows on two sides as a coloured border."""
    P = {"glass": [], "panel": []}
    P["panel"].append(pc.box("panel", (W, 0.018, H), (0.03, 0.009, H / 2 - 0.03 + 0.03), 0.002))
    P["glass"].append(pc.box("mirror", (W, 0.005, H), (-0.0, -0.0025, H / 2 + 0.03), 0.0015))
    return P


def mirror_round_shelf(Dm=0.70):
    """Wall mirror: a round frameless mirror with a thin wood shelf ledge passing across its lower
    third."""
    P = {"glass": [], "wood": []}
    R = Dm / 2
    g = pc.cyl("mirror", R, 0.005, (0, 0, 0), 128, 0.0015); _rot([g], "x", 90); _move([g], (0, 0.0, R))
    P["glass"].append(g)
    P["wood"].append(pc.box("ledge", (Dm * 0.85, 0.12, 0.022), (0, -0.06 - 0.005, R * 0.62), 0.002))
    P["wood"].append(pc.box("cleat", (Dm * 0.85, 0.02, 0.06), (0, 0.005, R * 0.62 - 0.02), 0.001))
    return P


def art_relief_circles(W=0.80, H=1.00):
    """Wall art: a framed white panel with a raised relief of overlapping circles of different sizes,
    in a slim float frame."""
    P = {"panel": [], "relief": [], "frame": []}
    P["frame"].append(pc.extrude("frame", sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + 0.012, 0.012, W / 2 - 0.012, H - 0.012)), 0.04, "XZ", 0.0))
    P["panel"].append(pc.box("panel", (W - 0.05, 0.01, H - 0.05), (0, 0.012, H / 2), 0.0))
    for k, (x, z, r) in enumerate(((-0.12, 0.60, 0.20), (0.10, 0.42, 0.14), (0.15, 0.72, 0.09), (-0.05, 0.25, 0.07))):
        c = pc.cyl(f"c{k}", r, 0.012 + 0.004 * k, (0, 0, 0), 96, 0.003); _rot([c], "x", 90); _move([c], (x * W / 0.8, 0.007, z * H))
        P["relief"].append(c)
    return P


def art_panel_stripes(W=1.20, H=0.80):
    """Wall art: a canvas of broad horizontal colour bands with thin dividing lines, on a deep
    stretcher (no frame)."""
    P = {"canvas": [], "band": []}
    P["canvas"].append(pc.box("canvas", (W, 0.035, H), (0, 0, H / 2), 0.002))
    for k, (z0, z1) in enumerate(((0.10, 0.34), (0.42, 0.50), (0.58, 0.88))):
        P["band"].append(pc.box(f"b{k}", (W - 0.002, 0.002, (z1 - z0) * H), (0, -0.0185, (z0 + z1) / 2 * H), 0.0))
    return P


def art_triptych_shapes(W=1.50, H=0.60):
    """Wall art: three square framed panels in a row, each with one flat geometric shape (circle,
    half-circle, square) laid on it."""
    P = {"panel": [], "shape": [], "frame": []}
    s = (W - 0.10) / 3
    for k in range(3):
        x = -W / 2 + s / 2 + k * (s + 0.05)
        P["frame"].append(pc.extrude(f"f{k}", sbox(x - s / 2, 0, x + s / 2, s).difference(sbox(x - s / 2 + 0.012, 0.012, x + s / 2 - 0.012, s - 0.012)), 0.03, "XZ", 0.0))
        P["panel"].append(pc.box(f"p{k}", (s - 0.03, 0.006, s - 0.03), (x, 0.008, s / 2), 0.0))
        shp = [Point(x, s / 2).buffer(s * 0.28, quad_segs=48), Point(x, s * 0.30).buffer(s * 0.32, quad_segs=48).intersection(sbox(x - s, s * 0.30, x + s, s)), sbox(x - s * 0.22, s * 0.28, x + s * 0.22, s * 0.72)][k]
        P["shape"].append(pc.extrude(f"s{k}", shp, 0.003, "XZ", 0.0035))
    return P


# ================================================================== VASES / PLANTERS / ACCESSORIES
def vase_cylinder_tall(Dm=0.16, H=0.55):
    """Tall straight cylinder vase with a thick base and a thin lip."""
    P = {"ceramic": []}
    R = Dm / 2
    P["ceramic"].append(pc.lathe("v", [(0, 0), (R, 0), (R, H), (R - 0.006, H), (R - 0.006, 0.03), (0, 0.03)], 96, smooth_angle=40))
    return P


def vases_geometric_trio():
    """Three vases of pure solids: a sphere with a short neck, a cone and a squat cylinder."""
    P = {"ceramic": []}
    t = 0.006
    P["ceramic"].append(pc.lathe("sph", [(0, 0), (0.05, 0.003), (0.11, 0.06), (0.12, 0.12), (0.10, 0.19), (0.04, 0.23), (0.03, 0.27), (0.03 - t, 0.27), (0.03 - t, 0.22), (0, 0.22)], 96))
    c = pc.lathe("cone", [(0, 0), (0.09, 0), (0.035, 0.34), (0.035 - t, 0.34), (0.035 - t, 0.30), (0, 0.30)], 96, smooth_angle=30); _move([c], (0.22, 0.05, 0)); P["ceramic"].append(c)
    d = pc.lathe("cyl", [(0, 0), (0.08, 0), (0.08, 0.14), (0.08 - t, 0.14), (0.08 - t, 0.02), (0, 0.02)], 96, smooth_angle=30); _move([d], (-0.20, -0.04, 0)); P["ceramic"].append(d)
    return P


def planter_cylinder_stand(Dm=0.40, H=0.62):
    """Indoor planter: a straight cylinder pot sitting in a slim four-leg black steel stand (shown empty)."""
    P = {"pot": [], "metal": []}
    R = Dm / 2
    z0 = 0.16
    P["pot"].append(pc.lathe("pot", [(0, z0), (R, z0), (R, H), (R - 0.012, H), (R - 0.012, z0 + 0.02), (0, z0 + 0.02)], 96, smooth_angle=30))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        x, y = (R + 0.008) * math.cos(a), (R + 0.008) * math.sin(a)
        P["metal"].append(pc.cyl(f"l{k}", 0.008, z0 + 0.10, (x, y, 0), 16, 0.0))
    P["metal"].append(_ring("ring", R + 0.008, 0.007, z0 + 0.10, 64))
    return P


def planter_trough(W=0.90, D=0.30, H=0.45):
    """Indoor planter: a long rectangular trough with a recessed plinth (shown empty)."""
    P = {"pot": []}
    outer = pc.box("trough", (W, D, H - 0.04), (0, 0, 0.04 + (H - 0.04) / 2), 0.004)
    _cut(outer, pc.box("in", (W - 0.03, D - 0.03, H), (0, 0, 0.06 + H / 2), 0.0)); P["pot"].append(outer)
    P["pot"].append(pc.box("plinth", (W - 0.06, D - 0.06, 0.0402), (0, 0, 0.0201), 0.0))
    return P


def tray_round_leather(Dm=0.45):
    """Round valet tray: a stitched leather tray with a soft upturned rim."""
    P = {"leather": []}
    R = Dm / 2
    P["leather"].append(pc.lathe("tray", [(0, 0), (R - 0.02, 0), (R, 0.01), (R + 0.004, 0.035), (R, 0.036), (R - 0.006, 0.012), (R - 0.022, 0.004), (0, 0.004)], 96))
    return P


def candle_holder_ring(Dm=0.30):
    """Candle holder: a flat metal ring lying on the table carrying five taper candles in small cups
    spaced around it."""
    P = {"metal": [], "wax": []}
    R = Dm / 2
    P["metal"].append(pc.extrude("ring", Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - 0.025, quad_segs=48)), 0.008, "XY", 0.004))
    for k in range(5):
        a = math.radians(90 + 72 * k)
        x, y = (R - 0.0125) * math.cos(a), (R - 0.0125) * math.sin(a)
        P["metal"].append(pc.cyl(f"cup{k}", 0.014, 0.03, (x, y, 0.008), 32, 0.001))
        P["wax"].append(pc.cyl(f"taper{k}", 0.009, 0.22, (x, y, 0.03), 16, 0.001))
    return P


def bookends_slab(W=0.30):
    """Pair of bookends: two heavy L-shaped slabs of stone or metal."""
    P = {"stone": []}
    for sx in (-1, 1):
        sec = sbox(0, 0, 0.12, 0.018).union(sbox(0, 0, 0.022, 0.16))
        o = pc.extrude(f"be{sx}", sec, 0.10, "XZ", 0.0, bevel=0.0015)
        if sx > 0:
            for v in o.data.vertices: v.co.x = -v.co.x
            o.data.flip_normals()
        _move([o], (sx * (-W / 2), 0, 0)); P["stone"].append(o)
    return P


def wall_shelf_box(W=0.60, D=0.22, H=0.30):
    """Wall shelf: an open rectangular box with one vertical divider set off-centre, hung by
    hidden cleat."""
    P = {"wood": []}
    b = pc.box("box", (W, D, H), (0, 0, H / 2), 0.002)
    _cut(b, pc.box("in1", (W * 0.62 - 0.03, D, H - 0.04), (-W / 2 + 0.02 + (W * 0.62 - 0.03) / 2, -0.02, H / 2), 0.0))
    _cut(b, pc.box("in2", (W * 0.38 - 0.03, D, H - 0.04), (W / 2 - 0.02 - (W * 0.38 - 0.03) / 2, -0.02, H / 2), 0.0))
    P["wood"].append(b)
    return P


def magazine_rack_steel(W=0.40, D=0.25, H=0.45):
    """Magazine rack: a bent black steel rod frame forming a V-section holder on two loop legs,
    with a leather sling inside."""
    P = {"metal": [], "leather": []}
    for sx in (-1, 1):
        x = sx * W / 2
        P["metal"].append(pc.tube(f"loop{sx}", [(x, -D / 2, 0.006), (x, -D / 2, H - 0.05), (x, -D / 2 + 0.03, H - 0.01), (x, D / 2 - 0.03, H - 0.01), (x, D / 2, H - 0.05), (x, D / 2, 0.006)], [0.006] * 6, 12))
    for sy in (-1, 1):
        P["metal"].append(_bar(f"bar{sy}", (-W / 2, sy * D / 2, H - 0.06), (W / 2, sy * D / 2, H - 0.06), 0.006))
    sec = LineString([(-D / 2 + 0.01, H - 0.06), (0, 0.10), (D / 2 - 0.01, H - 0.06)]).buffer(0.0025, cap_style=2)
    P["leather"].append(pc.extrude("sling", sec, W - 0.02, "YZ", 0.0))
    return P
