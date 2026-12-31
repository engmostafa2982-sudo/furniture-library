"""Batch 52: futuristic, fourth set. Tube frames, cantilevers, LED shelving, relief waves, majlis.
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
from fut_b51 import _disc_xz


def _ground(P):
    """Move every part so the lowest point sits on z = 0 (wall and hanging pieces too)."""
    bpy.context.view_layer.update()
    objs = sum(P.values(), [])
    zmin = min((o.matrix_world @ v.co).z for o in objs for v in o.data.vertices)
    _move(objs, (0, 0, -zmin))
    return P


# ================================================================== LIVING
def sofa_tube_frame(W=2.20, D=0.88, H=0.72, seat_h=0.42):
    """Sofa: a continuous polished tube frame of two rounded side loops joined by rails, carrying a
    thick floating seat slab and a separate back slab, both upholstered."""
    P = {"metal": [], "fabric": []}
    for s in (-1, 1):
        x = s * (W / 2 - 0.03)
        side = _rrect(D - 0.08, H - 0.04, 0.10, 0.0, 0.012 + (H - 0.04) / 2)
        P["metal"].append(_loop(f"side{s}", side, 0.013, "YZ", x, 14))
    for y, z in ((-D / 2 + 0.10, seat_h - 0.14), (D / 2 - 0.10, seat_h - 0.14), (D / 2 - 0.05, H - 0.10)):
        P["metal"].append(pc.tube(f"rail{y:.2f}{z:.2f}", [(-(W / 2 - 0.03), y, z), (W / 2 - 0.03, y, z)], [0.011] * 2, 12))
    c, _ = pc.soft_box("seat", (W - 0.10, D - 0.12, 0.13), (0, -0.03, seat_h - 0.065), 0.04, 8, 0.012, 0.004, False)
    P["fabric"].append(c)
    b, _ = pc.soft_box("back", (W - 0.10, 0.14, H - seat_h - 0.02), (0, D / 2 - 0.13, seat_h + (H - seat_h - 0.02) / 2 + 0.002), 0.04, 8, 0.012, 0.004, False)
    _rot([b], "x", -6, about=(0, D / 2 - 0.13, seat_h)); P["fabric"].append(b)
    return P


def lounge_cantilever_z(W=0.68, D=0.80, H=0.80, seat_h=0.40):
    """Lounge chair: a moulded gloss shell bent in a Z, back and seat over a base blade that runs
    forward on the floor, with a white upholstered seat pad."""
    P = {"shell": [], "fabric": []}
    zs = seat_h - 0.04
    pts = _smooth_pts([(D / 2 - 0.02, H - 0.02), (D / 2 - 0.10, zs + 0.03), (D / 2 - 0.16, zs), (-D / 2 + 0.06, zs), (-D / 2 + 0.03, zs - 0.06),
                       (-D / 2 + 0.03, 0.10), (-D / 2 + 0.10, 0.016), (D / 2 - 0.06, 0.016)], 3)
    P["shell"].append(pc.extrude("z", _band(pts, 0.016), W, "YZ", 0.0, 0.006))
    c, _ = pc.soft_box("pad", (W - 0.06, D - 0.30, 0.06), (0, -0.07, zs + 0.016 + 0.03), 0.025, 8, 0.01, 0.0, False)
    P["fabric"].append(c)
    return P


def coffee_trefoil(W=1.00, H=0.36):
    """Coffee table: a three-lobed gloss top with softly rounded edges on a recessed central drum."""
    P = {"shell": [], "base": []}
    r = W * 0.27; d = W / 2 - r
    top = unary_union([Point(d * math.cos(a), d * math.sin(a)).buffer(r, quad_segs=48) for a in (math.pi / 2, math.pi / 2 + 2.094, math.pi / 2 + 4.189)])
    top = _soft(top.union(Point(0, 0).buffer(d * 0.8)), 0.06)
    P["shell"].append(_ext("top", top, H - 0.05, H, 0.015))
    P["base"].append(pc.cyl("drum", W * 0.20, H - 0.05 + 0.001, (0, 0, 0), 96, 0.004))
    return P


def nesting_capsule_pair(W=0.60, D=0.40, H=0.45):
    """Nesting side tables: two gloss capsule tops on bent polished rod frames, the smaller sliding
    under the larger."""
    P = {"shell": [], "metal": []}
    for k, (s, x, y) in enumerate([(1.0, 0.0, 0.0), (0.80, 0.10, -0.06)]):
        w, d, h = W * s, D * s, H * (0.86 if k else 1.0)
        P["shell"].append(_ext(f"top{k}", _pill(w, d, x, y), h - 0.025, h, 0.008))
        for sx in (-1, 1):
            lp = _rrect(d - 0.06, h - 0.025 - 0.01, 0.04, y, 0.007 + (h - 0.035) / 2)
            P["metal"].append(_loop(f"fr{k}{sx}", lp, 0.007, "YZ", x + sx * (w / 2 - d / 2 + 0.01), 10))
    return P


def vitrine_led(W=0.90, D=0.42, H=1.80, n=4):
    """Display vitrine: a clear glass case on a gloss soft-cornered plinth and top, with glass shelves
    lit by LED lines under each."""
    P = {"shell": [], "glass": [], "light": []}
    zb = 0.12; zt = H - 0.06
    P["shell"].append(_ext("plinth", _rrect(W, D, 0.06), 0.0, zb, 0.008))
    P["shell"].append(_ext("cap", _rrect(W, D, 0.06), zt, H, 0.008))
    case = _rrect(W - 0.02, D - 0.02, 0.05); P["glass"].append(_ext("case", case.difference(case.buffer(-0.008)), zb - 0.001, zt + 0.001, 0.0))
    for k in range(1, n):
        z = zb + (zt - zb) * k / n
        P["glass"].append(_ext(f"sh{k}", _rrect(W - 0.05, D - 0.05, 0.035), z, z + 0.010, 0.0))
        P["light"].append(pc.box(f"l{k}", (W - 0.12, 0.010, 0.004), (0, D / 2 - 0.06, z - 0.003), 0.0))
    return P


def shelves_floating_led(W=1.40, H=1.40, n=4, D=0.26):
    """Wall shelving: soft-cornered gloss shelves floating at staggered lengths, each with an LED
    line glowing on the wall beneath it; z = 0 at the lowest LED line (fix about 40 cm above the floor)."""
    P = {"shell": [], "light": []}
    z0 = 0.40
    for k in range(n):
        z = z0 + k * (H - 0.06) / max(1, n - 1); w = W * (1.0 if k % 2 == 0 else 0.72); x = 0 if k % 2 == 0 else W * 0.14
        P["shell"].append(_ext(f"s{k}", _rrect(w, D, 0.06, x, 0.0), z, z + 0.05, 0.008))
        P["light"].append(pc.box(f"l{k}", (w - 0.10, 0.004, 0.010), (x, D / 2 - 0.004, z - 0.012), 0.0))
    return _ground(P)


def art_wave_relief(W=1.00, H=1.00, n=7):
    """Wall art: a gloss panel of horizontal ridges that swell and narrow in a slow wave across it;
    underside at z = 0."""
    P = {"panel": []}
    P["panel"].append(pc.extrude("back", _rrect(W, H, 0.03, 0, H / 2), 0.02, "XZ", 0.01, 0.003))
    xs = np.linspace(-W / 2 + 0.04, W / 2 - 0.04, 60)
    for k in range(n):
        zc = 0.08 + (H - 0.16) * k / (n - 1); ph = k * 0.7
        top = [(x, zc + 0.012 + 0.018 * (1 + math.sin(2 * math.pi * (x / W) + ph)) / 2) for x in xs]
        bot = [(x, zc - 0.012) for x in xs[::-1]]
        P["panel"].append(pc.extrude(f"r{k}", _soft(Polygon(top + bot), 0.004), 0.014, "XZ", -0.007, 0.003))
    return P


# ================================================================== BEDROOM
def bed_cantilever_wings(mw=1.80, ml=2.00, H=1.00):
    """Bed: a gloss frame cantilevered off a small central plinth with an LED glow, a soft rounded
    upholstered headboard with integrated floating gloss bedside wings."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zp = 0.14; Wt, Lt = mw + 0.10, ml + 0.08
    P["base"].append(_ext("plinth", _rrect(mw * 0.55, ml * 0.55, 0.08), 0.0, zp + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(mw * 0.55 - 0.02, ml * 0.55 - 0.02, 0.07).difference(_rrect(mw * 0.55 - 0.06, ml * 0.55 - 0.06, 0.06)), 0.0, 0.004, 0.0))
    P["shell"].append(_ext("frame", _rrect(Wt, Lt, 0.08, 0, -0.02), zp, zp + 0.16, 0.012))
    hb, ws = pc.soft_box("head", (Wt, 0.12, H - zp), (0, ml / 2 + 0.08, zp + (H - zp) / 2), 0.05, 8, 0.012, 0.004, False)
    P["fabric"].append(hb)
    for s in (-1, 1):
        P["shell"].append(_ext(f"wing{s}", _rrect(0.50, 0.40, 0.08, s * (Wt / 2 + 0.25), ml / 2 - 0.08), 0.42, 0.54, 0.01))
        P["light"].append(_ext(f"wl{s}", _rrect(0.44, 0.34, 0.06, s * (Wt / 2 + 0.25), ml / 2 - 0.08), 0.417, 0.421, 0.0))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.16 - 0.04, P)


def kids_wardrobe_capsule(W=1.00, D=0.55, H=1.60):
    """Children's wardrobe: a soft-cornered gloss cabinet with two round-topped push-open doors and
    circular finger pulls, on a recessed plinth."""
    P = {"shell": [], "door": [], "base": []}
    zb = 0.06
    P["shell"].append(pc.extrude("body", _rrect(W, H - zb, 0.18, 0, zb + (H - zb) / 2), D - 0.02, "XZ", 0.01, 0.01))
    P["base"].append(pc.box("plinth", (W - 0.10, D - 0.10, zb), (0, 0.02, zb / 2), 0.002))
    dw = (W - 0.06) / 2
    for s in (-1, 1):
        x = s * (dw / 2 + 0.005)
        dr = _rrect(dw, H - zb - 0.06, 0.12, x, zb + 0.03 + (H - zb - 0.06) / 2)
        dr = dr.difference(Point(x - s * (dw / 2 - 0.08), zb + (H - zb) * 0.55).buffer(0.025, quad_segs=24))
        P["door"].append(pc.extrude(f"d{s}", dr, 0.02, "XZ", -D / 2 - 0.0, 0.004))
    return P


def kids_rug_planet(Dm=1.60):
    """Children's round rug: a planet with one tilted ring band and two small moons in second tones."""
    R = Dm / 2; o = Point(0, 0).buffer(R, quad_segs=64)
    e = affinity.rotate(_oval(Dm * 0.80, Dm * 0.22), 18, origin=(0, 0))
    regs = [("accent", Point(0, 0).buffer(R * 0.42, quad_segs=48), True),
            ("accent2", e.buffer(0.03).difference(e.buffer(-0.03)).difference(Point(0, 0).buffer(R * 0.44, quad_segs=48)), True),
            ("accent2", Point(R * 0.55, R * 0.48).buffer(R * 0.07, quad_segs=24), True),
            ("accent", Point(-R * 0.58, -R * 0.42).buffer(R * 0.05, quad_segs=24), True)]
    return _quad(_rug(o, regs), Dm, Dm)


# ================================================================== OFFICE
def storage_capsule_tall(W=0.90, D=0.42, H=1.40):
    """Office storage: a tall soft-cornered gloss cabinet with two push-open doors below and an open
    rounded niche above lit by an LED line."""
    P = {"shell": [], "door": [], "light": []}
    b = pc.extrude("body", _rrect(W, H, 0.10, 0, H / 2), D - 0.02, "XZ", 0.01, 0.01)
    _cut(b, pc.extrude("niche", _rrect(W - 0.08, H * 0.32, 0.06, 0, H - 0.04 - H * 0.16), D, "XZ", -0.04, 0.0)); P["shell"].append(b)
    for s in (-1, 1):
        P["door"].append(pc.extrude(f"d{s}", _rrect((W - 0.05) / 2, H * 0.58, 0.04, s * ((W - 0.05) / 4 + 0.0025), 0.03 + H * 0.29), 0.018, "XZ", -D / 2 + 0.0, 0.003))
    P["light"].append(pc.box("led", (W - 0.16, 0.012, 0.004), (0, -0.05, H - 0.045), 0.0))
    return P


def desk_l_gloss(W=1.60, D=0.70, R=1.20, H=0.75):
    """Corner desk: a gloss L-top with a large inside radius, on a gloss waterfall end panel and a
    soft-cornered drawer pod under the return."""
    P = {"shell": []}
    t = 0.03
    top = sbox(-W / 2, -D / 2, W / 2, D / 2).union(sbox(W / 2 - D, -D / 2, W / 2, -D / 2 + R))
    top = _soft(top, 0.10)
    P["shell"].append(_ext("top", top, H - t, H, 0.008))
    P["shell"].append(_ext("end", _rrect(0.04, D - 0.04, 0.02, -W / 2 + 0.03, 0.0), 0.0, H - t + 0.001, 0.006))
    P["shell"].append(_ext("pod", _rrect(D - 0.10, 0.50, 0.06, W / 2 - D / 2, -D / 2 + R - 0.30), 0.0, H - t + 0.001, 0.01))
    return P


def table_lamp_arc_led(H=0.48):
    """Desk lamp: a polished round base with a thin tube that arcs up and over, ending in a slim
    opal LED head facing down."""
    P = {"metal": [], "glass": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (0.09, 0), (0.092, 0.006), (0.085, 0.022), (0, 0.022)], 64))
    a = np.linspace(0, math.pi * 0.62, 50); R = (H - 0.04) * 0.62
    pts = [(R * (1 - math.cos(t)) * 0.9, 0.0, 0.02 + (H - 0.05) * math.sin(t)) for t in a]
    zmax = max(p[2] for p in pts); pts = [(x, y, 0.02 + (z - 0.02) * (H - 0.05) / (zmax - 0.02)) for x, y, z in pts]
    P["metal"].append(pc.tube("arc", pts, [0.006] * len(pts), 12))
    x1, _, z1 = pts[-1]
    P["metal"].append(pc.box("head", (0.18, 0.05, 0.016), (x1 + 0.07, 0, z1 - 0.004), 0.004))
    P["glass"].append(pc.box("led", (0.16, 0.035, 0.003), (x1 + 0.07, 0, z1 - 0.0135), 0.0))
    _move(sum(P.values(), []), (-0.12, 0, 0))
    return P


# ================================================================== LIGHTING
def pendant_rings_stack(Dm=0.60, n=3, drop=0.9):
    """Pendant: n horizontal opal LED rings of falling size stacked into a cone, hung on three
    cables."""
    P = {"glass": [], "metal": []}
    for k in range(n):
        r = Dm / 2 * (1 - 0.22 * k); z = 0.012 + 0.10 * k
        P["glass"].append(_ring(f"r{k}", r, 0.012, z, 128, 14))
    top = 0.012 + 0.10 * (n - 1) + drop
    for j in range(3):
        a = 2 * math.pi * j / 3
        ca, sa = math.cos(a), math.sin(a)
        pts = [(Dm / 2 * (1 - 0.22 * k) * ca, Dm / 2 * (1 - 0.22 * k) * sa, 0.012 + 0.10 * k) for k in range(n)]
        pts.append((0.045 * ca, 0.045 * sa, top - 0.021))
        P["metal"].append(pc.tube(f"c{j}", pts, [0.0015] * len(pts), 8))
    P["metal"].append(pc.cyl("canopy", 0.065, 0.02, (0, 0, top - 0.02), 64, 0.003))
    return P


def ceiling_wave_panel(W=0.90, D=0.50, H=0.07):
    """Flush ceiling light: a soft-cornered gloss panel with an opal LED face shaped like a slow
    wave across its underside; z = 0 at its underside."""
    P = {"shell": [], "glass": []}
    P["shell"].append(_ext("body", _rrect(W, D, 0.08), 0.012, H, 0.008))
    xs = np.linspace(-W / 2 + 0.06, W / 2 - 0.06, 60)
    wave = Polygon([(x, 0.06 * math.sin(2 * math.pi * x / W) + 0.04) for x in xs] + [(x, 0.06 * math.sin(2 * math.pi * x / W) - 0.04) for x in xs[::-1]])
    P["glass"].append(_ext("led", _soft(wave, 0.01), 0.0, 0.0125, 0.003))
    return P


def sconce_capsule_vertical(W=0.12, H=0.40):
    """Wall light: a vertical gloss capsule with an opal LED slot down its face and soft glow at
    both ends; underside at z = 0."""
    P = {"shell": [], "glass": []}
    cap = affinity.translate(affinity.rotate(_pill(H, W), 90, origin=(0, 0)), 0, H / 2)
    P["shell"].append(pc.extrude("body", cap, 0.07, "XZ", -0.035, 0.012))
    slot = affinity.translate(affinity.rotate(_pill(H - 0.10, 0.022), 90, origin=(0, 0)), 0, H / 2)
    P["glass"].append(pc.extrude("slot", slot, 0.004, "XZ", -0.0715))
    return P


# ================================================================== BATHROOM
def towel_warmer_loop(W=0.50, H=1.20):
    """Towel warmer: a tall rounded loop of polished tube with five rounded horizontal bars inside,
    wall fixed; z = 0 at its underside (fix about 20 cm above the floor)."""
    P = {"metal": []}
    z0 = 0.20
    P["metal"].append(_loop("loop", _rrect(W, H, 0.12, 0, z0 + H / 2), 0.014, "XZ", -0.09, 14))
    for k in range(5):
        z = z0 + 0.18 + (H - 0.36) * k / 4
        P["metal"].append(pc.tube(f"b{k}", [(-W / 2 + 0.002, -0.09, z), (W / 2 - 0.002, -0.09, z)], [0.010] * 2, 12))
    for s in (-1, 1):
        for z in (z0 + 0.12, z0 + H - 0.12):
            P["metal"].append(pc.tube(f"st{s}{z:.2f}", [(s * W / 2, -0.09, z), (s * W / 2, -0.005, z)], [0.010] * 2, 12))
    return _ground(P)


def bathtub_capsule_rect(W=1.70, D=0.78, H=0.56):
    """Freestanding bathtub: a soft capsule-cornered gloss shell with straight sides, a thin rim
    and a recessed plinth that makes it float."""
    P = {"ceramic": [], "base": []}
    zb = 0.05
    o = _ext("tub", _rrect(W, D, 0.30), zb, H, 0.02)
    _cut(o, _ext("in", _rrect(W - 0.07, D - 0.07, 0.27), zb + 0.08, H + 0.05, 0.04))
    P["ceramic"].append(o)
    P["base"].append(_ext("plinth", _rrect(W - 0.24, D - 0.24, 0.18), 0.0, zb + 0.002, 0.003))
    return P


# ================================================================== DECOR
def vase_ring_hole(W=0.30, H=0.32, T=0.09):
    """Vase: a gloss upright disc pierced by a round hole, with a small opening in the top edge."""
    P = {"ceramic": []}
    shp = Point(0, H / 2).buffer(H / 2, quad_segs=48)
    shp = affinity.scale(shp, W / H, 1, origin=(0, H / 2)).intersection(sbox(-W, 0.02, W, H)).difference(Point(0, H * 0.52).buffer(H * 0.16, quad_segs=48))
    shp = affinity.translate(shp, 0, -0.02)
    P["ceramic"].append(pc.extrude("vase", _soft(shp, 0.01), T, "XZ", 0.0, 0.02))
    return P


# ================================================================== MAJLIS
def majlis_shell_seat(W=2.00, D=0.80, H=0.62, seat_h=0.30):
    """Majlis low seat: a long gloss shell back that curves round at both ends over a low
    upholstered seat, on a recessed LED-lit plinth."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zb = 0.06
    outer = _rrect(W, D, 0.30)
    shell = outer.difference(_rrect(W - 0.14, D, 0.24, 0, -0.07)).difference(sbox(-W, -D, W, -D / 2 + 0.25))
    P["shell"].append(_ext("shell", _soft(shell, 0.02), zb, H, 0.012))
    P["fabric"].append(_ext("seat", _rrect(W - 0.16, D - 0.09, 0.16, 0, -0.04), zb, seat_h, 0.04))
    for k, x in enumerate(np.linspace(-(W - 0.16) / 2 + (W - 0.16) / 6, (W - 0.16) / 2 - (W - 0.16) / 6, 3)):
        b, _ = pc.soft_box(f"bk{k}", ((W - 0.18) / 3 - 0.01, 0.16, H - seat_h - 0.02), (x, D / 2 - 0.07 - 0.09, seat_h + (H - seat_h - 0.02) / 2 + 0.002), 0.05, 8, 0.012, 0.0, False)
        P["fabric"].append(b)
    P["base"].append(_ext("plinth", _rrect(W - 0.24, D - 0.24, 0.16), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(W - 0.26, D - 0.26, 0.15).difference(_rrect(W - 0.30, D - 0.30, 0.14)), 0.0, 0.004, 0.0))
    return P


def tea_disc_low(Dm=0.80, H=0.30):
    """Low majlis tea table: a gloss disc with a raised soft rim on a recessed polished drum."""
    P = {"shell": [], "base": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("top", [(0, H - 0.04), (r - 0.02, H - 0.04), (r, H - 0.025), (r, H - 0.006), (r - 0.012, H), (r - 0.03, H - 0.012), (0, H - 0.012)], 96))
    P["base"].append(pc.cyl("drum", r * 0.55, H - 0.04 + 0.001, (0, 0, 0), 96, 0.004))
    return P


# ================================================================== ENTRANCE
def bench_shoe_capsule(W=1.20, D=0.38, H=0.46):
    """Entrance shoe bench: a gloss capsule with an upholstered top pad and a long open rounded
    shoe niche, on a recessed plinth."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.06
    b = _ext("body", _pill(W, D), zb, H - 0.06, 0.012)
    _cut(b, pc.extrude("niche", _rrect(W - 0.30, H - 0.06 - zb - 0.08, 0.05, 0, zb + 0.04 + (H - 0.06 - zb - 0.08) / 2), D, "XZ", -0.04, 0.0)); P["shell"].append(b)
    P["fabric"].append(_ext("pad", _pill(W - 0.02, D - 0.02), H - 0.062, H, 0.025))
    P["base"].append(_ext("plinth", _pill(W - 0.16, D - 0.12), 0.0, zb + 0.002, 0.003))
    return P
