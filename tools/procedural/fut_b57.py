"""Batch 57: futuristic, ninth set. Cantilever planes, wire grids, crescents, cocoon, tubes, voids.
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
from fut_b52 import _ground
from fut_b55 import _blob


def _crescent(R, t, ang=0.0, cx=0.0, cy=0.0):
    """Crescent: disc of radius R minus a disc shifted by t*R."""
    a = math.radians(ang)
    c = Point(cx, cy).buffer(R, quad_segs=48).difference(Point(cx + t * R * math.cos(a), cy + t * R * math.sin(a)).buffer(R * 0.92, quad_segs=48))
    return c


# ================================================================== LIVING
def sofa_crescent(R=1.50, D=0.90, H=0.74, seat_h=0.41):
    """Curved sofa: a crescent-plan seat sweeping round a centre, with a tall gloss crescent back shell
    and white upholstered seat and back, on a recessed plinth."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.08
    outer = Point(0, 0).buffer(R, quad_segs=64); inner = Point(0, 0).buffer(R - D, quad_segs=64)
    arc = outer.difference(inner).intersection(sbox(-R, 0.0, R, R))
    arc = _soft(arc, 0.10)
    miny = arc.bounds[1]; maxy = arc.bounds[3]
    arc = affinity.translate(arc, 0, -(miny + maxy) / 2)
    back = arc.difference(affinity.translate(Point(0, 0).buffer(R - 0.12, quad_segs=64), 0, -(miny + maxy) / 2))
    P["shell"].append(_ext("shell", _soft(back, 0.01), zb, H, 0.012))
    seat = arc.difference(back.buffer(0.002))
    P["fabric"].append(_ext("seat", _soft(seat.buffer(-0.004), 0.04), zb, seat_h, 0.04))
    bc = seat.intersection(affinity.translate(Point(0, 0).buffer(R - 0.12, quad_segs=64), 0, -(miny + maxy) / 2)).difference(
        affinity.translate(Point(0, 0).buffer(R - 0.28, quad_segs=64), 0, -(miny + maxy) / 2))
    bc = bc.intersection(sbox(-R + 0.30, -9, R - 0.30, 9))
    P["fabric"].append(_ext("back", _soft(bc, 0.03), seat_h - 0.002, H - 0.04, 0.035))
    P["base"].append(_ext("plinth", arc.buffer(-0.14), 0.0, zb + 0.002, 0.003))
    return P


def cocoon_chair_swivel(W=0.86, D=0.84, H=1.20, seat_h=0.42):
    """Hooded lounge chair: a tall soft-cornered gloss box hood with a large rounded opening at the
    front, lined with white upholstery, on a polished disc foot."""
    P = {"shell": [], "fabric": [], "metal": []}
    zb = 0.12
    body = pc.box("hood", (W, D, H - zb), (0, 0, zb + (H - zb) / 2), 0.20)
    _cut(body, pc.box("cav", (W - 0.08, D, H - zb - 0.10), (0, -0.06, zb + 0.04 + (H - zb - 0.10) / 2), 0.14))
    P["shell"].append(body)
    P["fabric"].append(pc.box("seat", (W - 0.10, D - 0.12, seat_h - zb - 0.04), (0, -0.04, zb + 0.04 + (seat_h - zb - 0.04) / 2), 0.04))
    b, _ = pc.soft_box("back", (W - 0.16, 0.12, H - seat_h - 0.14), (0, D / 2 - 0.12, seat_h + (H - seat_h - 0.14) / 2), 0.05, 8, 0.012, 0.0, False)
    P["fabric"].append(b)
    P["metal"].append(pc.cyl("stem", 0.05, zb - 0.010 + 0.002, (0, 0, 0.012), 48, 0.0))
    P["metal"].append(pc.cyl("foot", 0.32, 0.012, (0, 0, 0), 64, 0.003))
    return P


def coffee_cantilever_planes(W=1.20, D=0.60, H=0.38):
    """Coffee table: two gloss planes, a top and a floor plate, joined only at one end by a thick
    rounded gloss upright, so the top cantilevers."""
    P = {"shell": []}
    t = 0.035
    P["shell"].append(_ext("top", _rrect(W, D, 0.08), H - t, H, 0.01))
    P["shell"].append(_ext("foot", _rrect(W * 0.92, D * 0.92, 0.07), 0.0, 0.03, 0.008))
    P["shell"].append(_ext("up", _rrect(0.10, D * 0.86, 0.04, -W / 2 + 0.09, 0), 0.029, H - t + 0.001, 0.006))
    return P


def side_wire_grid_cube(W=0.45, H=0.45):
    """Side table: a cube of fine polished wire grid with a gloss top tray and a gloss floor pad."""
    P = {"metal": [], "shell": []}
    n = 6; r = 0.0035; seen = set()
    s = W / 2 - 0.004
    for i in range(n + 1):
        u = -s + 2 * s * i / n
        for (a, b) in (((u, -s), (u, s)), ((-s, u), (s, u))):
            for z in (0.022, H - 0.025):
                P["metal"].append(pc.tube(f"h{i}{a[0]:.2f}{z:.2f}", [(a[0], a[1], z), (b[0], b[1], z)], [r] * 2, 6))
        for x, y in ((u, -s), (u, s), (-s, u), (s, u)):
            key = (round(x, 4), round(y, 4))
            if key in seen: continue
            seen.add(key)
            P["metal"].append(pc.tube(f"v{i}{x:.2f}{y:.2f}", [(x, y, 0.022), (x, y, H - 0.025)], [r] * 2, 6))
    P["shell"].append(_ext("tray", _rrect(W, W, 0.04), H - 0.025, H, 0.006))
    P["shell"].append(_ext("pad", _rrect(W, W, 0.04), 0.0, 0.022, 0.004))
    return P


def media_tube_frame(W=2.00, D=0.42, H=0.50):
    """Media unit: a long gloss capsule drawer box carried in a continuous polished tube frame that
    loops to the floor at each end."""
    P = {"shell": [], "metal": []}
    zb = 0.14
    P["shell"].append(_ext("box", _pill(W - 0.10, D - 0.04), zb, H - 0.02, 0.012))
    for s in (-1, 1):
        lp = _rrect(D - 0.06, H - 0.02, 0.06, 0, 0.012 + (H - 0.024) / 2)
        P["metal"].append(_loop(f"lp{s}", lp, 0.012, "YZ", s * (W / 2 - 0.02), 12))
    for y in (-1, 1):
        P["metal"].append(pc.tube(f"rl{y}", [(-(W / 2 - 0.02), y * (D / 2 - 0.09), zb - 0.012), ((W / 2 - 0.02), y * (D / 2 - 0.09), zb - 0.012)], [0.012] * 2, 12))
    return _ground(P)


def bookcase_void_frames(W=1.20, D=0.36, H=1.80):
    """Bookcase: a stack of soft-cornered gloss frames of different widths, each an open rounded box,
    piled off-centre on one another."""
    P = {"shell": []}
    z = 0.0; k = 0; rng = np.random.default_rng(7)
    while z < H - 0.20:
        h = min(rng.choice([0.32, 0.38, 0.44]), H - z)
        w = W * rng.uniform(0.62, 1.0); x = (W - w) / 2 * rng.uniform(-1, 1)
        fr = _rrect(w, h, 0.06, x, z + h / 2).difference(_rrect(w - 0.05, h - 0.05, 0.04, x, z + h / 2))
        P["shell"].append(pc.extrude(f"f{k}", fr, D, "XZ", 0.0, 0.004))
        z += h; k += 1
    return P


def art_crescent_moon(Dm=0.90):
    """Wall art: a gloss crescent relief over a matte disc with an LED glow behind the disc;
    underside at z = 0."""
    P = {"shell": [], "frame": [], "light": []}
    R = Dm / 2
    P["frame"].append(_disc_xz("disc", R, 0.02, 0.0, R, 128, 0.004))
    c = _crescent(R * 0.82, 0.30, 35, 0, R)
    P["shell"].append(pc.extrude("cres", _soft(c, 0.01), 0.03, "XZ", -0.025, 0.006))
    P["light"].append(_disc_xz("glow", R * 0.94, 0.004, 0.012, R, 128, 0.0))
    return _ground(P)


# ================================================================== DINING
def dining_cantilever_planes(W=1.80, D=0.90, H=0.75):
    """Dining table: a gloss top joined to a gloss floor plate by one thick rounded end panel at
    one end and a slim polished post at the other."""
    P = {"top": [], "base": [], "metal": []}
    t = 0.04
    P["top"].append(_ext("top", _rrect(W, D, 0.10), H - t, H, 0.012))
    P["base"].append(_ext("plate", _rrect(W * 0.86, D * 0.60, 0.08), 0.0, 0.025, 0.006))
    P["base"].append(_ext("panel", _rrect(0.12, D * 0.56, 0.05, -W * 0.43 + 0.06, 0), 0.024, H - t + 0.001, 0.008))
    P["metal"].append(pc.cyl("post", 0.03, H - t - 0.024 + 0.001, (W * 0.36, 0, 0.024), 32, 0.0))
    return P


def dining_chair_wire_shell(W=0.50, D=0.53, H=0.80, seat_h=0.46):
    """Dining chair: a polished wire-grid bucket shell with a white upholstered seat pad, on four slim
    polished legs."""
    P = {"metal": [], "fabric": []}
    zs = seat_h - 0.03; r = 0.003
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"l{sx}{sy}", 0.010, zs, (sx * (W / 2 - 0.07), sy * (D / 2 - 0.10), 0.0), 20, 0.0))
    rc = list(_rrect(W - 0.04, D - 0.04, 0.16).exterior.coords)
    rim = pc.tube("rim", [(x, y, zs) for x, y in rc], [0.006] * len(rc), 10)
    P["metal"].append(rim)
    for k in range(13):
        a = math.pi * (k + 0.5) / 13
        x = (W / 2 - 0.02) * math.cos(a); y = D / 2 - 0.02 - 0.05 * (1 - math.sin(a))
        P["metal"].append(pc.tube(f"w{k}", [(x, y - 0.03, zs), (x * 1.02, y, zs + 0.10), (x * 1.04, y + 0.02, H - 0.01)], [r] * 3, 6))
    top = [((W / 2 - 0.02) * 1.04 * math.cos(a), D / 2 - 0.02 - 0.05 * (1 - math.sin(a)) + 0.02, H - 0.01) for a in np.linspace(0.5 * math.pi / 13, math.pi * 12.5 / 13, 30)]
    P["metal"].append(pc.tube("toprail", top, [0.005] * len(top), 8))
    P["fabric"].append(_ext("pad", _rrect(W - 0.08, D - 0.10, 0.12, 0, -0.02), zs - 0.006, zs + 0.04, 0.02))
    return P


def bar_cabinet_capsule_glass(W=1.00, D=0.45, H=1.40):
    """Display cabinet for glassware and coffee cups: a tall gloss capsule-ended cabinet with a clear
    glass centre door, glass shelves and LED lines, flanked by solid gloss doors."""
    P = {"shell": [], "glass": [], "light": [], "door": []}
    zb = 0.06
    P["shell"].append(_ext("body", _pill(W, D), zb, H, 0.01))
    P["shell"].append(_ext("plinth", _pill(W - 0.12, D - 0.10), 0.0, zb + 0.002, 0.003))
    cw = W * 0.40
    P["glass"].append(pc.box("gdoor", (cw - 0.01, 0.008, H - zb - 0.06), (0, -D / 2 - 0.002, zb + (H - zb) / 2), 0.002))
    for s in (-1, 1):
        P["door"].append(pc.box(f"sd{s}", ((W - cw) / 2 - 0.20, 0.016, H - zb - 0.06), (s * (cw / 2 + ((W - cw) / 2 - 0.20) / 2 + 0.004), -D / 2 + 0.06, zb + (H - zb) / 2), 0.003))
    for k in range(1, 4):
        z = zb + (H - zb) * k / 4
        P["light"].append(pc.box(f"l{k}", (cw - 0.06, 0.010, 0.004), (0, -D / 2 + 0.010, z), 0.0))
    return P


# ================================================================== BEDROOM
def bed_crescent_headboard(mw=1.80, ml=2.00, H=1.30):
    """Bed: an upholstered base with a crescent-shaped gloss headboard whose horns curve forward
    round the pillows as bedside shelves, LED glowing behind."""
    P = {"shell": [], "fabric": [], "light": [], "base": []}
    zp = 0.10; Wt = mw + 0.12; yb = ml / 2 + 0.04
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    c, _ = pc.soft_box("base", (Wt, ml + 0.06, 0.22), (0, -0.03, zp + 0.11), 0.04, 8, 0.012, 0.004, False); P["fabric"].append(c)
    R = Wt / 2 + 0.40
    cres = Point(0, yb + R * 0.55).buffer(R, quad_segs=64).difference(Point(0, yb + R * 0.55 + 0.32).buffer(R, quad_segs=64))
    cres = cres.intersection(sbox(-R, yb - 0.70, R, yb + 0.20)).difference(sbox(-Wt / 2, -9, Wt / 2, yb))
    hb = cres.union(sbox(-Wt / 2, yb, Wt / 2, yb + 0.10)).buffer(0)
    P["shell"].append(_ext("head", _soft(hb, 0.02), zp, H, 0.012))
    for s in (-1, 1):
        P["shell"].append(_ext(f"shelf{s}", _rrect(0.40, 0.36, 0.08, s * (Wt / 2 + 0.24), yb - 0.30), 0.48, 0.53, 0.008))
    P["light"].append(pc.box("glow", (Wt - 0.10, 0.004, H - zp - 0.20), (0, yb + 0.102, zp + (H - zp) / 2), 0.0))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.22 - 0.04, P)


def wardrobe_void_niche(W=2.00, D=0.60, H=2.30):
    """Wardrobe: tall gloss push-open doors either side of an open rounded central niche with glass
    shelves and an LED line, on a recessed plinth."""
    P = {"shell": [], "door": [], "glass": [], "light": [], "base": []}
    zb = 0.08
    b = pc.box("body", (W, D - 0.03, H - zb), (0, 0.015, zb + (H - zb) / 2), 0.01)
    nw = W * 0.24
    _cut(b, pc.extrude("niche", _rrect(nw, H - zb - 0.16, 0.08, 0, zb + (H - zb) / 2), D, "XZ", -0.05, 0.0)); P["shell"].append(b)
    side = (W - nw) / 2
    for s in (-1, 1):
        for k in range(2):
            dw = side / 2
            x = s * (nw / 2 + dw * (k + 0.5))
            P["door"].append(pc.box(f"d{s}{k}", (dw - 0.004, 0.02, H - zb - 0.01), (x, -D / 2 + 0.005, zb + (H - zb) / 2), 0.003))
    for k in range(1, 4):
        z = zb + 0.08 + (H - zb - 0.16) * k / 4
        P["glass"].append(pc.box(f"g{k}", (nw - 0.01, D - 0.10, 0.008), (0, -0.01, z), 0.0))
    P["light"].append(pc.box("led", (nw - 0.10, 0.012, 0.004), (0, -D / 2 + 0.10, H - 0.085), 0.0))
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.10, zb), (0, 0.02, zb / 2), 0.002))
    return P


def nightstand_cantilever_c(W=0.44, D=0.38, H=0.50):
    """Bedside table: a C-shaped gloss plane folding top, back and base, with a small floating drawer
    under the top."""
    P = {"shell": [], "door": []}
    t = 0.03
    c = pc.extrude("c", _soft(Polygon([(-D / 2, 0), (D / 2, 0), (D / 2, H), (-D / 2, H), (-D / 2, H - t), (D / 2 - t, H - t), (D / 2 - t, t), (-D / 2, t)]), 0.008), W, "YZ", 0.0, 0.006)
    P["shell"].append(c)
    P["door"].append(pc.box("drw", (W - 0.06, D - t - 0.04, 0.10), (0, -0.0 - t / 2 + 0.0, H - t - 0.051), 0.01))
    return P


# ================================================================== LIGHTING
def pendant_tube_cluster(n=7, drop=0.8):
    """Pendant: a cluster of n vertical opal glass tubes of varied length hung at even height from a
    gloss disc canopy."""
    P = {"glass": [], "metal": [], "shell": []}
    rng = np.random.default_rng(3)
    pts = [(0.0, 0.0)] + [(0.10 * math.cos(2 * math.pi * k / (n - 1)), 0.10 * math.sin(2 * math.pi * k / (n - 1))) for k in range(n - 1)]
    Lmax = 0.50; top = Lmax + drop
    for k, (x, y) in enumerate(pts):
        L = Lmax * rng.uniform(0.45, 1.0) if k else Lmax
        z0 = Lmax - L
        P["glass"].append(pc.cyl(f"t{k}", 0.025, L, (x, y, z0), 32, 0.006))
        P["metal"].append(_cable(f"c{k}", x, y, z0 + L, top - 0.02, 0.0012))
    P["shell"].append(pc.cyl("canopy", 0.18, 0.03, (0, 0, top - 0.03), 64, 0.006))
    return _ground(P)


def floor_lamp_crescent(H=1.65):
    """Floor lamp: a large gloss crescent standing on its tip in a polished base, its inner curve
    lined with an opal LED strip."""
    P = {"shell": [], "glass": [], "metal": []}
    R = (H - 0.03) / 2
    c = _crescent(R, 0.24, 0.0, 0, 0.03 + R).intersection(sbox(-R, 0.03, R, H))
    xt = c.intersection(sbox(-R, 0.0, R, 0.12)).centroid.x
    c = affinity.translate(c, -xt, 0)
    P["shell"].append(pc.extrude("cres", _soft(c, 0.008), 0.04, "XZ", 0.0, 0.008))
    inner = Point(0.24 * R - xt, 0.03 + R).buffer(R * 0.92, quad_segs=48)
    strip = inner.buffer(0.005).difference(inner.buffer(-0.002)).intersection(c.buffer(0.006)).intersection(sbox(-R, 0.10, R, H - 0.08))
    P["glass"].append(pc.extrude("led", strip, 0.014, "XZ", 0.0))
    P["metal"].append(pc.cyl("base", 0.16, 0.03, (0, 0, 0), 64, 0.004))
    return P


def table_lamp_wire_cube(W=0.24, H=0.36):
    """Table lamp: an opal glass cube light inside a fine polished wire-frame cube, on a gloss pad."""
    P = {"glass": [], "metal": [], "shell": []}
    s = W / 2; r = 0.0025; z0 = 0.02; z1 = H
    for x in (-s, s):
        for y in (-s, s):
            P["metal"].append(pc.tube(f"v{x:.2f}{y:.2f}", [(x, y, z0), (x, y, z1 - r)], [r] * 2, 6))
    for z in (z0, z1 - r):
        for (a, b) in (((-s, -s), (s, -s)), ((s, -s), (s, s)), ((s, s), (-s, s)), ((-s, s), (-s, -s))):
            P["metal"].append(pc.tube(f"h{a}{b}{z:.2f}", [(a[0], a[1], z), (b[0], b[1], z)], [r] * 2, 6))
    P["glass"].append(pc.box("cube", (W * 0.62, W * 0.62, (H - z0) * 0.62), (0, 0, z0 + (H - z0) / 2), 0.01))
    P["metal"].append(pc.cyl("stem", 0.012, (H - z0) * 0.19 + 0.002, (0, 0, z0), 16, 0.0))
    P["shell"].append(_ext("pad", _rrect(W + 0.02, W + 0.02, 0.02), 0.0, z0, 0.004))
    return P


def wall_light_crescent(Dm=0.30):
    """Wall light: a gloss crescent with an opal LED glowing from its inner curve onto the wall;
    underside at z = 0."""
    P = {"shell": [], "glass": []}
    R = Dm / 2
    c = _crescent(R, 0.30, 60, 0, R)
    P["shell"].append(pc.extrude("cres", _soft(c, 0.006), 0.04, "XZ", -0.02, 0.006))
    P["glass"].append(_disc_xz("glow", R * 0.80, 0.006, 0.003, R, 96, 0.0))
    _move(P["glass"], (0.30 * R * math.cos(math.radians(60)) * 0.6, 0, 0.30 * R * math.sin(math.radians(60)) * 0.6))
    return _ground(P)


# ================================================================== BATHROOM / ENTRANCE / DECOR
def basin_crescent_wall(W=0.60, D=0.42, H=0.14):
    """Wall-hung basin: a gloss basin with a crescent-plan bowl set to one side and a flat ledge on the
    other; underside at z = 0 (fix the rim at about 85 cm)."""
    P = {"ceramic": []}
    o = _ext("basin", _rrect(W, D, 0.08), 0.0, H, 0.012)
    bowl = _oval(W * 0.60, D * 0.70, -W * 0.12, -0.02)
    _cut(o, _ext("bowl", bowl, 0.03, H + 0.05, 0.06))
    P["ceramic"].append(o)
    return P


def mirror_crescent_led(Dm=0.80):
    """Wall mirror: a round mirror with a gloss crescent frame on one side and an LED glow behind;
    underside at z = 0."""
    P = {"glass": [], "shell": [], "light": []}
    R = Dm / 2
    P["glass"].append(_disc_xz("mirror", R * 0.92, 0.006, -0.01, R, 128, 0.0))
    c = _crescent(R, 0.16, 200, 0, R)
    P["shell"].append(pc.extrude("frame", _soft(c, 0.004), 0.03, "XZ", -0.005, 0.005))
    P["light"].append(_disc_xz("glow", R * 0.85, 0.004, 0.012, R, 128, 0.0))
    P["shell"].append(_disc_xz("back", R * 0.88, 0.012, 0.001, R, 128, 0.0))
    return _ground(P)


def coat_rack_wall_dots(W=0.90):
    """Wall coat rack: a gloss capsule rail with five round gloss knobs of falling size;
    underside at z = 0."""
    P = {"shell": []}
    P["shell"].append(pc.extrude("rail", affinity.translate(_pill(W, 0.10), 0, 0.05), 0.025, "XZ", 0.0, 0.006))
    for k in range(5):
        x = -W / 2 + 0.10 + k * (W - 0.20) / 4; r = 0.035 - 0.003 * k
        kb = _disc_xz(f"k{k}", r, 0.05, -0.0375, 0.05, 48, 0.012); _move([kb], (x, 0, 0)); P["shell"].append(kb)
    return P


def planter_crescent_stand(Dm=0.42, H=0.70):
    """Planter: a gloss cylinder pot held in a polished crescent-shaped wire stand."""
    P = {"ceramic": [], "metal": []}
    r = Dm / 2; zp = 0.18
    P["ceramic"].append(pc.lathe("pot", [(0, zp), (r - 0.01, zp), (r, zp + 0.01), (r, H), (r - 0.012, H), (r - 0.012, zp + 0.03), (0, zp + 0.03)], 96))
    arc = [((r + 0.012) * math.cos(a), (r + 0.012) * math.sin(a), zp + 0.10 + 0.10 * math.cos(a)) for a in np.linspace(-0.4 * math.pi, 1.4 * math.pi, 40)]
    P["metal"].append(pc.tube("arc", arc, [0.008] * len(arc), 10))
    for a in (-0.4 * math.pi, 0.5 * math.pi, 1.4 * math.pi):
        x, y = (r + 0.012) * math.cos(a), (r + 0.012) * math.sin(a)
        z = zp + 0.10 + 0.10 * math.cos(a)
        P["metal"].append(pc.tube(f"lg{a:.2f}", [(x, y, z), (x * 1.15, y * 1.15, 0.008)], [0.008] * 2, 10))
    P["metal"].append(_ring("cradle", r - 0.02, 0.006, zp - 0.006, 96, 8))
    for a in (0.2, 2.3, 4.4):
        P["metal"].append(pc.tube(f"sp{a}", [((r - 0.02) * math.cos(a), (r - 0.02) * math.sin(a), zp - 0.006), ((r + 0.012) * math.cos(a), (r + 0.012) * math.sin(a), zp + 0.10 + 0.10 * math.cos(a))], [0.005] * 2, 8))
    return _ground(P)
