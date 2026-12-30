"""Batch 36: modern bedroom pieces, lighting, mirrors and decor. Procedural builders, owned
geometry, original designs. Metres, Z up, front -Y (headboards and backs at +Y)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _bar(name, a, b, r):
    return pc.tube(name, [a, b], [r, r], 16)


def _sq(name, s, z0, z1, x, y):
    return pc.box(name, (s, s, z1 - z0), (x, y, (z0 + z1) / 2), 0.001)


def _bedding(W, L, z, P, slot="bedding", pillow="cushion"):
    """Mattress with a fitted cover, a duvet folded back at the head and two pillows."""
    m, _ = pc.soft_box("mattress", (W - 0.02, L - 0.03, 0.24), (0, -0.01, z + 0.12), 0.04, 10, 0.02, 0.0, welts=False)
    d, _ = pc.soft_box("duvet", (W + 0.04, L * 0.68, 0.06), (0, -L * 0.16, z + 0.24 + 0.025), 0.02, 10, 0.012, 0.0, welts=False)
    P.setdefault(slot, []).extend([m, d])
    for s in (-1, 1):
        p, _ = pc.soft_box(f"pil{s}", (W / 2 - 0.08, 0.40, 0.14), (s * (W / 4), L / 2 - 0.30, z + 0.24 + 0.07), 0.05, 10, 0.025, 0.0, welts=False)
        _rot([p], "x", -18, about=(s * (W / 4), L / 2 - 0.30, z + 0.24)); P.setdefault(pillow, []).append(p)
    return P


# ================================================================== BEDS
def bed_plinth_recessed(W=1.80, L=2.00, H=1.00):
    """Platform bed: a solid upholstered surround on a deeply recessed black plinth so it seems to
    float, a tall plain upholstered headboard panel."""
    P = {"fabric": [], "base": []}
    zp = 0.10
    P["base"].append(pc.box("plinth", (W - 0.20, L - 0.30, zp), (0, 0, zp / 2), 0.002))
    c, ws = pc.soft_box("surround", (W + 0.10, L + 0.10, 0.22), (0, -0.04, zp + 0.11), 0.03, 8, 0.012, 0.004, True, 0.003)
    P["fabric"] += [c] + ws
    h, ws = pc.soft_box("head", (W + 0.10, 0.10, H - zp), (0, L / 2 + 0.06, zp + (H - zp) / 2), 0.03, 8, 0.012, 0.004, True, 0.003)
    P["fabric"] += [h] + ws
    return _bedding(W, L, zp + 0.17, P)


def bed_steel_canopy(W=1.80, L=2.00, H=2.10):
    """Half-tester canopy bed: thin black square-tube steel head posts carrying a top frame that
    reaches 70 cm over the head end, low foot posts, a low wood
    platform and a plain upholstered headboard pad hung between the back posts."""
    P = {"metal": [], "wood": [], "fabric": []}
    b = 0.03
    yb, ro = L / 2 + 0.03, 0.70                                    # half-tester: frame over the head end only
    for sx in (-1, 1):
        P["metal"].append(_sq(f"post{sx}", b, 0, H, sx * (W / 2 + 0.03), yb))
        P["metal"].append(_sq(f"foot{sx}", b, 0, 0.40, sx * (W / 2 + 0.03), -L / 2 - 0.03))
        P["metal"].append(pc.box(f"tl{sx}", (b, ro, b), (sx * (W / 2 + 0.03), yb - ro / 2 - b / 2 + 0.0005, H - b / 2), 0.001))
    P["metal"].append(pc.box("tw_b", (W + 0.06 - b, b, b), (0, yb, H - b / 2), 0.001))
    P["metal"].append(pc.box("tw_f", (W + 0.06 - b, b, b), (0, yb - ro, H - b / 2), 0.001))
    P["wood"].append(pc.box("platform", (W + 0.06 - b, L + 0.06 - b, 0.06), (0, 0, 0.25), 0.002))
    c, ws = pc.soft_box("pad", (W, 0.06, 0.60), (0, L / 2, 0.28 + 0.30 + 0.20), 0.02, 8, 0.01, 0.0, False, 0.003)
    P["fabric"] += [c]
    return _bedding(W, L, 0.28, P)


def bed_wing_headboard(W=1.80, L=2.00, H=1.15):
    """Bed with a wide upholstered headboard that wraps forward in two short wings at the ends, on a
    slim upholstered frame and low black legs."""
    P = {"fabric": [], "metal": []}
    hb = Polygon([(-W / 2 - 0.20, L / 2 - 0.25), (-W / 2 - 0.20, L / 2 + 0.10), (W / 2 + 0.20, L / 2 + 0.10), (W / 2 + 0.20, L / 2 - 0.25),
                  (W / 2 + 0.10, L / 2 - 0.25), (W / 2 + 0.05, L / 2), (-W / 2 - 0.05, L / 2), (-W / 2 - 0.10, L / 2 - 0.25)])
    P["fabric"].append(_ext("head", _soft(hb, 0.03), 0.10, H, 0.02))
    c, ws = pc.soft_box("frame", (W + 0.08, L + 0.02, 0.20), (0, -0.02, 0.10 + 0.10), 0.03, 8, 0.012, 0.004, True, 0.003)
    P["fabric"] += [c] + ws
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"l{sx}{sy}", 0.02, 0.10, (sx * (W / 2 - 0.05), sy * (L / 2 - 0.08), 0), 24, 0.002))
    return _bedding(W, L, 0.30, P)


# ================================================================== BEDROOM STORAGE
def nightstand_drum(Dm=0.45, H=0.55):
    """Bedside table: a round drum with a curved sliding door showing an open shelf behind, on a
    recessed base ring."""
    P = {"body": [], "base": []}
    R = Dm / 2
    P["base"].append(pc.cyl("base", R - 0.03, 0.04, (0, 0, 0), 64, 0.002))
    body = pc.cyl("body", R, H - 0.04, (0, 0, 0.04), 96, 0.003)
    win = pc.box("open", (R * 1.0, R, H * 0.40), (0, -R * 0.75, 0.04 + H * 0.45), 0.0)
    _cut(body, win); P["body"].append(body)
    return P


def nightstand_wall_drawer(W=0.45, D=0.32, H=0.16):
    """Floating bedside drawer: a single wall-hung box with a push-open drawer and a thin top
    that overhangs; z = 0 at its underside (mount at about 45 cm)."""
    P = {"body": [], "top": []}
    b = pc.box("box", (W, D, H - 0.02), (0, 0, (H - 0.02) / 2), 0.002)
    _cut(b, pc.box("g", (W - 0.02, 0.006, 0.003), (0, -D / 2, H * 0.5), 0.0)); P["body"].append(b)
    P["top"].append(pc.box("top", (W + 0.03, D + 0.01, 0.02), (0, 0.005, H - 0.01), 0.002))
    return P


def nightstand_frame_tray(W=0.45, D=0.38, H=0.55):
    """Bedside table: an open black steel frame of square bar with a lacquered tray top and a
    lower open shelf."""
    P = {"metal": [], "top": []}
    b = 0.016
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_sq(f"l{sx}{sy}", b, 0, H - 0.03, sx * (W / 2 - b / 2), sy * (D / 2 - b / 2)))
    t = pc.box("tray", (W, D, 0.03), (0, 0, H - 0.015), 0.002); _cut(t, pc.box("in", (W - 0.02, D - 0.02, 0.03), (0, 0, H + 0.005), 0.0))
    P["top"].append(t)
    P["top"].append(pc.box("shelf", (W - 2 * b - 0.001, D - 2 * b - 0.001, 0.018), (0, 0, 0.16), 0.002))
    return P


def wardrobe_glass_doors(W=1.20, D=0.60, H=2.20, n=2):
    """Wardrobe: a black aluminium-framed case with smoked-glass hinged doors showing hanging rail
    and shelves inside, on a recessed plinth."""
    P = {"metal": [], "glass": [], "body": []}
    z0 = 0.06
    case = pc.box("case", (W, D, H - z0), (0, 0, z0 + (H - z0) / 2), 0.002)
    _cut(case, pc.box("in", (W - 0.04, D - 0.02, H - z0 - 0.04), (0, -0.02, z0 + (H - z0) / 2), 0.0)); P["body"].append(case)
    P["body"].append(pc.box("plinth", (W - 0.06, D - 0.06, z0), (0, 0.02, z0 / 2), 0.0))
    for z in (z0 + 0.40, H - 0.40):
        P["body"].append(pc.box(f"sh{z:.2f}", (W - 0.041, D - 0.04, 0.02), (0, 0.0, z), 0.001))
    P["metal"].append(_bar("rail", (-W / 2 + 0.02, 0.0, H - 0.50), (W / 2 - 0.02, 0.0, H - 0.50), 0.012))
    dw = W / n
    for k in range(n):
        x = -W / 2 + dw / 2 + k * dw
        fr = pc.extrude(f"df{k}", sbox(x - dw / 2 + 0.002, z0 + 0.002, x + dw / 2 - 0.002, H - 0.002).difference(sbox(x - dw / 2 + 0.025, z0 + 0.025, x + dw / 2 - 0.025, H - 0.025)), 0.022, "XZ", -D / 2 - 0.011)
        gl = pc.extrude(f"dg{k}", sbox(x - dw / 2 + 0.024, z0 + 0.024, x + dw / 2 - 0.024, H - 0.024), 0.005, "XZ", -D / 2 - 0.011)
        hd = pc.box(f"h{k}", (0.012, 0.02, 0.40), (x + (dw / 2 - 0.05) * (1 if k % 2 == 0 else -1), -D / 2 - 0.035, z0 + 1.0), 0.002)
        P["metal"] += [fr, hd]; P["glass"].append(gl)
    return P


def dressing_mirror_table(W=1.00, D=0.42, H=0.76, Mh=0.70):
    """Dressing table: a slim top with two drawers on four tapered legs, a round mirror rising from
    the back edge on a flat metal stand."""
    P = {"body": [], "metal": [], "glass": []}
    P["body"].append(pc.box("top", (W, D, 0.03), (0, 0, H - 0.015), 0.002))
    dr = pc.box("drawers", (W - 0.10, D - 0.06, 0.10), (0, 0.0, H - 0.031 - 0.05), 0.002)
    _cut(dr, pc.box("g", (0.004, 0.01, 0.10), (0, -D / 2 + 0.03, H - 0.08), 0.0)); P["body"].append(dr)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(pc.tube(f"l{sx}{sy}", [(sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), H - 0.031), (sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), 0.0)], [0.018, 0.011], 12))
    R = Mh / 2
    P["metal"].append(pc.box("stand", (0.04, 0.012, 0.14), (0, D / 2 - 0.04, H + 0.07), 0.001))
    m = pc.cyl("mirror", R, 0.006, (0, 0, 0), 96, 0.002); _rot([m], "x", 90); _move([m], (0, D / 2 - 0.05, H + 0.10 + R)); P["glass"].append(m)
    ring = pc.tube("ring", [(R * math.cos(2 * math.pi * k / 64), D / 2 - 0.05, H + 0.10 + R + R * math.sin(2 * math.pi * k / 64)) for k in range(65)], [0.006] * 65, 10, cap=False)
    P["metal"].append(ring)
    return P


def bench_bed_end(W=1.40, D=0.42, H=0.46):
    """End-of-bed bench: a long tailored upholstered top with channel stitching across it, on a
    slim black steel sled base."""
    P = {"fabric": [], "metal": []}
    n = 6
    for k in range(n):
        x = -W / 2 + W / n * (k + 0.5)
        c, _ = pc.soft_box(f"ch{k}", (W / n - 0.003, D, 0.10), (x, 0, H - 0.05), 0.03, 8, 0.015, 0.0, welts=False)
        P["fabric"].append(c)
    P["metal"].append(pc.box("pan", (W - 0.04, D - 0.04, 0.012), (0, 0, H - 0.10 - 0.006), 0.001))
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.08)
        P["metal"].append(pc.extrude(f"sled{sx}", sbox(-D / 2 + 0.03, 0, D / 2 - 0.03, H - 0.1121).difference(sbox(-D / 2 + 0.05, 0.02, D / 2 - 0.05, H - 0.13)), 0.02, "YZ", x))
    return P


# ================================================================== LIGHTING
def pendant_stacked_discs(Dm=0.45, n=3, drop=0.90):
    """Pendant: three thin metal discs of falling size stacked with gaps on a central stem, the
    light reflecting down between them."""
    P = {"metal": [], "glass": [], "base": []}
    z = 0.0
    for k in range(n):
        r = Dm / 2 * (1 - 0.22 * k)
        P["metal"].append(pc.lathe(f"d{k}", [(0.01, z + 0.03), (r, z + 0.004), (r, z), (r - 0.004, z), (0.01, z + 0.026)], 96))
        z += 0.06
    P["glass"].append(pc.cyl("diff", 0.04, 0.02, (0, 0, -0.012), 48, 0.003))
    P["metal"].append(pc.cyl("stem", 0.01, z + 0.02, (0, 0, -0.01), 24, 0.0))
    P["base"].append(_cable("cord", 0, 0, z + 0.01, z + drop - 0.025, 0.0025))
    P["base"].append(_canopy("canopy", z + drop, 0.06, 0.025))
    return P


def table_lamp_glass_dome(Dm=0.26, H=0.36):
    """Table lamp: a clear glass dome over a short metal column with an exposed lamp, on a flat
    round base."""
    P = {"glass": [], "metal": [], "bulb": []}
    R = Dm / 2
    P["metal"].append(pc.cyl("base", R + 0.01, 0.02, (0, 0, 0), 64, 0.003))
    P["metal"].append(pc.cyl("col", 0.02, H * 0.35, (0, 0, 0.02), 32, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, 0.02 + H * 0.35 + 0.03), 24))
    P["glass"].append(pc.lathe("dome", [(R, 0.02), (R, H - R), (R * 0.7, H - R * 0.3), (0.0, H), (0.0, H - 0.004), (R * 0.7 - 0.003, H - R * 0.3 - 0.003), (R - 0.004, H - R), (R - 0.004, 0.02)], 96, smooth_angle=50))
    return P


def wall_swing_disc(L=0.55):
    """Swing-arm wall light: a flat wall plate, a slim horizontal arm on a pivot and a downward
    disc head; for bedsides and reading."""
    P = {"metal": [], "glass": []}
    P["metal"].append(pc.cyl("plate", 0.05, 0.012, (0, 0, 0), 48, 0.002)); _rot([P["metal"][-1]], "x", 90); _move([P["metal"][-1]], (0, -0.006, 0.10))
    P["metal"].append(_bar("arm", (0, -0.012, 0.10), (0, -L, 0.10), 0.007))
    P["metal"].append(pc.cyl("head", 0.07, 0.02, (0, -L, 0.06), 48, 0.003))
    P["metal"].append(_bar("drop", (0, -L, 0.10), (0, -L, 0.08), 0.007))
    P["glass"].append(pc.cyl("diff", 0.062, 0.003, (0, -L, 0.058), 48, 0.0))
    return P


def floor_lamp_line_arc(H=1.90, reach=1.10):
    """Floor lamp: one thin LED line that rises from a flat square base and bends over in a
    smooth arc to hang above a seat."""
    P = {"metal": [], "base": [], "glass": []}
    P["base"].append(pc.box("base", (0.30, 0.30, 0.025), (0, 0, 0.0125), 0.003))
    pts = []
    for k in range(40):
        t = k / 39
        a = t * math.pi * 0.95
        pts.append((reach / 2 * (1 - math.cos(a)), 0, 0.025 + (H - 0.025 - 0.15) * math.sin(min(a, math.pi / 2)) + (0 if a <= math.pi / 2 else -0.15 * (a - math.pi / 2) / (math.pi / 2))))
    P["metal"].append(pc.tube("line", pts, [0.009] * len(pts), 12))
    x, y, z = pts[-1]
    P["glass"].append(pc.cyl("diff", 0.012, 0.10, (x, y, z - 0.10), 16, 0.0))
    return P


# ================================================================== MIRRORS / ART / DECOR
def mirror_organic(W=0.70, H=1.00, seed=3):
    """Wall mirror: an irregular pebble-shaped frameless mirror on a slim back panel."""
    rng = np.random.default_rng(seed)
    pts = [(W / 2 * (1 + rng.uniform(-0.07, 0.07)) * math.cos(2 * math.pi * k / 12), H / 2 * (1 + rng.uniform(-0.07, 0.07)) * math.sin(2 * math.pi * k / 12)) for k in range(12)]
    shp = Polygon(pts).buffer(0.12, quad_segs=24).buffer(-0.12, quad_segs=24)
    shp = affinity.scale(shp, W / (shp.bounds[2] - shp.bounds[0]), H / (shp.bounds[3] - shp.bounds[1]))
    shp = affinity.translate(shp, 0, H / 2 - (shp.bounds[1] + shp.bounds[3]) / 2)
    P = {"glass": [pc.extrude("mirror", shp, 0.005, "XZ", -0.0025)], "panel": [pc.extrude("back", shp.buffer(-0.04), 0.018, "XZ", 0.009)]}
    return P


def mirror_rect_thin(W=0.60, H=1.70):
    """Full-length wall mirror: a tall rectangle in a 10 mm metal frame with rounded corners."""
    P = {"glass": [], "metal": []}
    shp = _soft(sbox(-W / 2, 0, W / 2, H), 0.05)
    P["metal"].append(pc.extrude("frame", shp.difference(shp.buffer(-0.010)), 0.022, "XZ", 0.0))
    P["glass"].append(pc.extrude("glass", shp.buffer(-0.0095), 0.005, "XZ", -0.002))
    P["metal"].append(pc.extrude("back", shp.buffer(-0.010), 0.008, "XZ", 0.005))
    return P


def art_line_wire(W=0.70, H=0.90, seed=5):
    """Wall art: one continuous bent black wire line drawing (an abstract flowing wave, no crossings) floating
    in a deep white box frame."""
    P = {"frame": [], "panel": [], "wire": []}
    P["frame"].append(pc.extrude("frame", sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + 0.015, 0.015, W / 2 - 0.015, H - 0.015)), 0.05, "XZ", 0.0))
    P["panel"].append(pc.box("panel", (W - 0.03, 0.006, H - 0.03), (0, 0.022, H / 2), 0.0))
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, 140)
    xs = -0.32 * W + 0.64 * W * t
    zs = H / 2 + 0.26 * H * np.sin(3 * math.pi * t) * (1 - 0.4 * t)
    P["wire"].append(pc.tube("wire", [(float(x), 0.012, float(z)) for x, z in zip(xs, zs)], [0.0018] * len(xs), 8))
    return P


def art_plaster_relief(W=0.80, H=1.00):
    """Wall art: a square panel of textured plaster raked in broad horizontal ridges, in a slim
    wood float frame."""
    P = {"frame": [], "plaster": []}
    P["frame"].append(pc.extrude("frame", sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + 0.012, 0.012, W / 2 - 0.012, H - 0.012)), 0.04, "XZ", 0.0))
    P["plaster"].append(pc.box("panel", (W - 0.05, 0.012, H - 0.05), (0, 0.008, H / 2), 0.0))
    n = 9
    for k in range(n):
        z = 0.06 + k * (H - 0.12) / (n - 1)
        r = pc.cyl(f"r{k}", 0.008, W - 0.07, (0, 0, 0), 12, 0.0); _rot([r], "y", 90); _move([r], (-(W - 0.07) / 2, 0.002, z)); P["plaster"].append(r)
    return P


def sculpture_stacked_spheres(H=0.42):
    """Sculpture: three spheres of falling size balanced in a column, on a flat square plinth."""
    P = {"stone": [], "base": []}
    P["base"].append(pc.box("plinth", (0.16, 0.16, 0.02), (0, 0, 0.01), 0.002))
    z = 0.02
    for k, r in enumerate((0.075, 0.058, 0.042)):
        P["stone"].append(pc.sphere(f"s{k}", r, (0.006 * (k % 2), 0, z + r - 0.004), 48))
        z += 2 * r - 0.012
    return P


def sculpture_twist(H=0.50, W=0.12):
    """Sculpture: a square-section column twisted a quarter turn from base to top, on a round
    base disc."""
    P = {"stone": [], "base": []}
    P["base"].append(pc.cyl("disc", W * 0.9, 0.02, (0, 0, 0), 64, 0.003))
    col = pc.box("col", (W, W, H - 0.02), (0, 0, 0.02 + (H - 0.02) / 2), 0.0)
    m = col.modifiers.new("sub", "SUBSURF"); m.levels = 0
    bpy.context.view_layer.objects.active = col
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.subdivide(number_cuts=24); bpy.ops.object.mode_set(mode="OBJECT")
    col.modifiers.clear()
    for v in col.data.vertices:
        t = (v.co.z - 0.02) / (H - 0.02); a = t * math.pi / 2
        x, y = v.co.x, v.co.y
        v.co.x = x * math.cos(a) - y * math.sin(a); v.co.y = x * math.sin(a) + y * math.cos(a)
    P["stone"].append(col)
    return P


def books_stack_decor(n=4):
    """Stack of four hardback books with plain cloth covers, for styling shelves and tables."""
    P = {"cover": [], "pages": []}
    rng = np.random.default_rng(36)
    z = 0.0
    for k in range(n):
        w, d, t = 0.24 - 0.02 * k, 0.17 - 0.012 * k, 0.025 + 0.008 * (k % 2)
        yaw = rng.uniform(-8, 8)
        c = pc.box(f"c{k}", (w, d, t), (0, 0, z + t / 2), 0.0015)
        p = pc.box(f"p{k}", (w - 0.006, d - 0.004, t - 0.004), (0.0035, 0, z + t / 2), 0.0)
        _rot([c, p], "z", yaw, about=(0, 0, 0)); P["cover"].append(c); P["pages"].append(p)
        z += t
    return P


def lantern_tube_candle(Dm=0.18, H=0.45):
    """Hurricane lantern: a clear glass tube on a flat metal base with a pillar candle inside."""
    P = {"glass": [], "metal": [], "wax": []}
    R = Dm / 2
    P["metal"].append(pc.cyl("base", R + 0.015, 0.02, (0, 0, 0), 64, 0.003))
    P["glass"].append(pc.lathe("tube", [(R, 0.02), (R, H), (R - 0.004, H), (R - 0.004, 0.02)], 96))
    P["wax"].append(pc.cyl("candle", 0.04, 0.15, (0, 0, 0.02), 48, 0.003))
    return P
