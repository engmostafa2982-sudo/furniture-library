"""Batch 60: futuristic, twelfth set. Hex cells, rib cages, cylinders cut on the bias, glass blocks.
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


def _hex(r, cx=0.0, cy=0.0, rot=0.0):
    return Polygon([(cx + r * math.cos(math.radians(60 * k + rot)), cy + r * math.sin(math.radians(60 * k + rot))) for k in range(6)])


def _ribs(name_prefix, outline_pts, n, r, P, key, z0, z1):
    """n vertical round ribs placed evenly along a 2D polyline, from z0 to z1."""
    L = LineString(outline_pts)
    for k in range(n):
        p = L.interpolate(k / max(1, n - 1), normalized=True)
        P[key].append(pc.cyl(f"{name_prefix}{k}", r, z1 - z0, (p.x, p.y, z0), 16, 0.0))


# ================================================================== LIVING
def sofa_rib_cage(W=2.30, D=0.90, H=0.74, seat_h=0.42, n=26):
    """Sofa: a white upholstered seat block and back cushions held in an open cage of slim polished
    vertical ribs that wrap the back and arms on a gloss perimeter rail."""
    P = {"fabric": [], "metal": [], "shell": []}
    zb = 0.08
    P["shell"].append(_ext("base", _rrect(W, D, 0.10), zb, zb + 0.06, 0.01))
    P["shell"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.06), 0.0, zb + 0.002, 0.003))
    P["fabric"].append(_ext("seat", _rrect(W - 0.16, D - 0.14, 0.06, 0, -0.05), zb + 0.059, seat_h, 0.04))
    b, _ = pc.soft_box("back", (W - 0.20, 0.18, H - seat_h - 0.04), (0, D / 2 - 0.14, seat_h + (H - seat_h - 0.04) / 2), 0.05, 8, 0.012, 0.0, False)
    P["fabric"].append(b)
    path = [(-W / 2 + 0.03, -D / 2 + 0.10), (-W / 2 + 0.03, D / 2 - 0.03), (W / 2 - 0.03, D / 2 - 0.03), (W / 2 - 0.03, -D / 2 + 0.10)]
    _ribs("rb", path, n, 0.007, P, "metal", zb + 0.059, H)
    rail = [(x, y, H - 0.006) for x, y in _smooth_pts(path, 3)]
    P["metal"].append(pc.tube("rail", rail, [0.009] * len(rail), 10))
    return P


def chair_hex_cell(W=0.80, D=0.78, H=0.78, seat_h=0.40):
    """Lounge chair: a gloss hexagonal-plan tub with a white upholstered seat and a hexagon back
    cushion, on a recessed hexagonal plinth."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.08; R = W / 2 / math.cos(math.pi / 6)
    hx = affinity.scale(_hex(R, 0, 0, 30), 1, D / W, origin=(0, 0))
    tub = hx.difference(affinity.scale(_hex(R - 0.07, 0, -0.06, 30), 1, D / W, origin=(0, 0))).difference(sbox(-W, -D, W, -D / 2 + 0.26))
    P["shell"].append(_ext("tub", _soft(tub, 0.01), zb, H, 0.012))
    P["shell"].append(_ext("deck", hx.buffer(-0.02), zb, zb + 0.06, 0.008))
    P["fabric"].append(_ext("seat", _soft(hx.buffer(-0.07), 0.04), zb + 0.058, seat_h, 0.035))
    bk = _hex(0.22, 0, 0, 0)
    o = pc.extrude("back", _soft(bk, 0.03), 0.12, "XZ", 0.0, 0.03); _move([o], (0, D / 2 - 0.16, seat_h + 0.20)); P["fabric"].append(o)
    P["base"].append(_ext("plinth", hx.buffer(-0.12), 0.0, zb + 0.002, 0.003))
    return P


def coffee_hex_cluster(R=0.32, H=0.36):
    """Coffee table: three gloss hexagonal tables of slightly different heights nested edge to edge as
    one cluster."""
    P = {"shell": []}
    a = R * math.sqrt(3)
    for k, (dx, dy, h) in enumerate(((0, 0, H), (a * 0.5 + 0.004, R * 1.5 + 0.004, H - 0.04), (a + 0.008, 0, H - 0.08))):
        P["shell"].append(_ext(f"h{k}", _soft(_hex(R, dx, dy, 30), 0.02), 0.0, h, 0.01))
    c = unary_union([_hex(R, dx, dy, 30) for dx, dy in ((0, 0), (a * 0.5, R * 1.5), (a, 0))]).centroid
    _move(P["shell"], (-c.x, -c.y, 0))
    return P


def side_bias_cylinder(Dm=0.42, H=0.50):
    """Side table: a gloss cylinder with a slanted bias-cut slot through its front forming a tilted
    magazine recess under a level top."""
    P = {"shell": []}
    r = Dm / 2
    o = pc.cyl("body", r, H, (0, 0, 0), 96, 0.006)
    c = pc.box("slot", (Dm * 1.6, Dm * 0.9, 0.09), (0, -r * 0.55, 0), 0.0); _rot([c], "y", 14); _move([c], (0, 0, H * 0.58)); _cut(o, c)
    P["shell"].append(o)
    return P


def console_glass_block(W=1.20, D=0.36, H=0.80):
    """Console: a clear thick glass slab top on two stacked clear glass block legs with polished
    end caps."""
    P = {"glass": [], "metal": []}
    t = 0.04
    P["glass"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.004))
    for s in (-1, 1):
        x = s * (W / 2 - 0.12)
        z = 0.012
        while z < H - t - 0.01:
            h = min(0.19, H - t - z)
            P["glass"].append(pc.box(f"b{s}{z:.2f}", (0.19, D - 0.04, h - 0.004), (x, 0, z + (h - 0.004) / 2), 0.006))
            z += h
        P["metal"].append(pc.box(f"cap{s}", (0.20, D - 0.03, 0.012), (x, 0, 0.006), 0.002))
    return P


def media_hex_wall(W=2.40, H=1.20, D=0.30, r=0.16):
    """Wall media and storage unit: a field of gloss hexagonal cells of open niches and closed
    push-open fronts, with LED lines in the open cells; underside at z = 0."""
    P = {"shell": [], "door": [], "light": []}
    a = r * math.sqrt(3)
    cells = []
    j = 0; y = r
    while y < H - r * 0.8:
        x = -W / 2 + a / 2 + (a / 2 if j % 2 else 0)
        while x < W / 2 - a / 2 + 0.001:
            cells.append((x, y)); x += a
        y += r * 1.5; j += 1
    for k, (x, y) in enumerate(cells):
        hx = _hex(r - 0.004, x, y, 30)
        o = pc.extrude(f"c{k}", hx.difference(hx.buffer(-0.018)), D, "XZ", 0.0, 0.003)
        P["shell"].append(o)
        P["shell"].append(pc.extrude(f"bk{k}", hx.buffer(-0.017), 0.012, "XZ", D / 2 - 0.006, 0.0))
        if k % 3 == 1:
            P["door"].append(pc.extrude(f"d{k}", hx.buffer(-0.02), 0.016, "XZ", -D / 2 + 0.010, 0.003))
        else:
            P["light"].append(pc.box(f"l{k}", (r * 0.70, 0.010, 0.004), (x, -D / 2 + 0.06, y + r * 0.50), 0.0))
    return _ground(P)


# ================================================================== DINING
def dining_hex_top(R=0.75, H=0.75):
    """Dining table: a gloss hexagonal top with soft corners on a hexagonal gloss column and plate,
    seats six."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _soft(_hex(R, 0, 0, 0), 0.08), H - 0.04, H, 0.012))
    P["base"].append(_ext("col", _soft(_hex(0.18, 0, 0, 0), 0.02), 0.024, H - 0.04 + 0.001, 0.008))
    P["base"].append(_ext("plate", _soft(_hex(0.42, 0, 0, 0), 0.04), 0.0, 0.025, 0.006))
    return P


def dining_chair_rib_back(W=0.48, D=0.53, H=0.84, seat_h=0.46, n=9):
    """Dining chair: a white upholstered seat on a gloss seat frame with a curved cage back of slim
    polished vertical ribs, on four slim legs."""
    P = {"fabric": [], "metal": [], "shell": []}
    zs = seat_h - 0.05
    P["shell"].append(_ext("frame", _rrect(W, D - 0.04, 0.12, 0, -0.02), zs - 0.02, zs, 0.004))
    P["fabric"].append(_ext("pad", _rrect(W - 0.03, D - 0.07, 0.11, 0, -0.03), zs - 0.001, seat_h, 0.02))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"l{sx}{sy}", 0.010, zs - 0.02, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.08) - 0.02, 0.0), 20, 0.0))
    arc = [((W / 2 - 0.03) * math.cos(a), D / 2 - 0.06 + 0.05 * math.sin(a) - 0.05, 0) for a in np.linspace(math.pi * 0.05, math.pi * 0.95, 30)]
    for k in range(n):
        p = arc[int(k * (len(arc) - 1) / (n - 1))]
        P["metal"].append(pc.cyl(f"rb{k}", 0.006, H - zs, (p[0], p[1], zs), 12, 0.0))
    top = [(x, y, H - 0.006) for x, y, _ in arc]
    P["metal"].append(pc.tube("rail", top, [0.008] * len(top), 10))
    return P


# ================================================================== BEDROOM
def bed_hex_headboard(mw=1.80, ml=2.00, H=1.30, r=0.16):
    """Bed: an upholstered base with a headboard of gloss hexagonal cells, some filled with puffed
    upholstered hex pads, LED glowing behind."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zp = 0.10; Wt = mw + 0.12; yb = ml / 2 + 0.06
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    c, _ = pc.soft_box("base", (Wt, ml + 0.06, 0.22), (0, -0.03, zp + 0.11), 0.04, 8, 0.012, 0.004, False); P["fabric"].append(c)
    a = r * math.sqrt(3); j = 0; z = zp + 0.30 + r; k = 0
    while z < H - r * 0.8:
        x = -Wt / 2 + a / 2 + (a / 2 if j % 2 else 0)
        while x < Wt / 2 - a / 2 + 0.001:
            hx = _hex(r - 0.004, x, z, 30)
            if (k + j) % 3 == 0:
                P["shell"].append(pc.extrude(f"h{k}", hx, 0.05, "XZ", yb, 0.01))
            else:
                P["fabric"].append(pc.extrude(f"f{k}", hx, 0.07, "XZ", yb - 0.01, 0.025))
            x += a; k += 1
        z += r * 1.5; j += 1
    P["shell"].append(pc.box("board", (Wt, 0.03, H - zp), (0, yb + 0.045, zp + (H - zp) / 2), 0.006))
    P["light"].append(pc.box("glow", (Wt - 0.10, 0.004, H - zp - 0.20), (0, yb + 0.062, zp + (H - zp) / 2), 0.0))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.22 - 0.04, P)


def wardrobe_glass_rib(W=1.60, D=0.60, H=2.20):
    """Wardrobe: a gloss carcass with fluted clear glass doors in slim polished frames, LED lines inside
    showing the hanging, on a recessed plinth."""
    P = {"shell": [], "glass": [], "metal": [], "light": [], "base": []}
    zb = 0.08
    P["shell"].append(pc.box("body", (W, D - 0.03, H - zb), (0, 0.015, zb + (H - zb) / 2), 0.01))
    n = 4; dw = (W - 0.01) / n
    for k in range(n):
        x = -(W - 0.01) / 2 + dw * (k + 0.5)
        P["metal"].append(_loop(f"fr{k}", _rrect(dw - 0.02, H - zb - 0.03, 0.01, x, zb + (H - zb) / 2), 0.008, "XZ", -D / 2 - 0.004, 8))
        for j in range(int((dw - 0.04) / 0.025)):
            P["glass"].append(pc.cyl(f"fl{k}{j}", 0.0105, H - zb - 0.06, (x - dw / 2 + 0.03 + j * 0.025, -D / 2 - 0.004, zb + 0.03), 12, 0.0))
    for k in range(n):
        x = -(W - 0.01) / 2 + dw * (k + 0.5)
        P["light"].append(pc.box(f"l{k}", (0.006, 0.006, H - zb - 0.20), (x - dw / 2 + 0.02, -D / 2 + 0.04, zb + (H - zb) / 2), 0.0))
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.10, zb), (0, 0.02, zb / 2), 0.002))
    return P


def nightstand_hex(R=0.25, H=0.50):
    """Bedside table: a gloss hexagonal prism with one push-open drawer and an open hex niche below."""
    P = {"shell": [], "door": []}
    hx = _soft(_hex(R, 0, 0, 0), 0.015)
    b = _ext("body", hx, 0.0, H, 0.008)
    yf = -R * math.cos(math.pi / 6)
    _cut(b, pc.box("niche", (R * 0.80, R * 1.4, H * 0.36), (0, yf + R * 0.55, H * 0.30), 0.02))
    _cut(b, pc.box("gap", (R * 0.86, 0.012, H * 0.30), (0, yf + 0.002, H * 0.72), 0.0))
    P["shell"].append(b)
    P["door"].append(pc.box("drw", (R * 0.82, 0.016, H * 0.28), (0, yf + 0.004, H * 0.72), 0.003))
    return P


# ================================================================== LIGHTING
def pendant_hex_cluster(r=0.14, drop=0.9):
    """Pendant: seven opal glass hexagonal tiles in a honeycomb, each edged in a fine polished rim,
    hung flat on three cables."""
    P = {"glass": [], "metal": []}
    a = r * math.sqrt(3)
    cells = [(0, 0)] + [(a * math.cos(math.radians(60 * k + 30)), a * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    for k, (x, y) in enumerate(cells):
        hx = _hex(r - 0.004, x, y, 0)
        P["glass"].append(_ext(f"g{k}", hx.buffer(-0.006), 0.0, 0.03, 0.003))
        P["metal"].append(_ext(f"m{k}", hx.difference(hx.buffer(-0.006)), 0.0, 0.032, 0.0))
    top = 0.032 + drop
    for k in range(3):
        x, y = cells[1 + 2 * k]
        P["metal"].append(_cable(f"c{k}", x, y, 0.031, top - 0.02, 0.0012))
    P["metal"].append(pc.cyl("canopy", 0.10, 0.02, (0, 0, top - 0.02), 6, 0.003))
    return P


def floor_lamp_glass_blocks(H=1.40):
    """Floor lamp: a column of stacked opal glass blocks, each turned a few degrees on the one below,
    glowing, on a polished square base."""
    P = {"glass": [], "metal": []}
    P["metal"].append(_ext("base", _rrect(0.30, 0.30, 0.02), 0.0, 0.02, 0.004))
    z = 0.021; k = 0; h = 0.11
    while z + h <= H + 0.001:
        o = _ext(f"b{k}", _rrect(0.16, 0.16, 0.012), z, z + h - 0.003, 0.004); _rot([o], "z", 7 * k); P["glass"].append(o)
        z += h; k += 1
    return P


def table_lamp_bias_cylinder(H=0.40):
    """Table lamp: an opal glass cylinder cut on a bias with a polished cap on the slant."""
    P = {"glass": [], "metal": []}
    r = 0.07
    g = pc.cyl("g", r, H, (0, 0, 0), 64, 0.004)
    cut = pc.box("cut", (0.6, 0.6, 0.6), (0, 0, H + 0.30 - 0.06), 0.0); _rot([cut], "x", 25, about=(0, 0, H - 0.06)); _cut(g, cut)
    P["glass"].append(g)
    cap = pc.cyl("cap", r + 0.004, 0.012, (0, 0, -0.006), 64, 0.003); _rot([cap], "x", 25); _move([cap], (0, 0, H - 0.06 + 0.002)); P["metal"].append(cap)
    return P


def wall_light_hex(r=0.14):
    """Wall light: a gloss hexagonal plate with an opal LED glowing round its edge onto the wall;
    underside at z = 0."""
    P = {"shell": [], "light": []}
    hx = _hex(r, 0, r, 0)
    P["shell"].append(pc.extrude("plate", _soft(hx, 0.01), 0.03, "XZ", -0.025, 0.006))
    P["light"].append(pc.extrude("glow", hx.buffer(-0.01).difference(hx.buffer(-0.025)), 0.006, "XZ", -0.007))
    return _ground(P)


# ================================================================== BATH / DECOR / RUGS
def mirror_hex_led(r=0.40):
    """Bathroom mirror: a hexagonal mirror with an LED halo glowing round its edge; underside at
    z = 0."""
    P = {"glass": [], "light": [], "shell": []}
    hx = _hex(r, 0, r, 0)
    P["glass"].append(pc.extrude("mirror", hx, 0.006, "XZ", -0.01))
    P["shell"].append(pc.extrude("back", hx.buffer(-0.03), 0.02, "XZ", 0.003, 0.003))
    P["light"].append(pc.extrude("halo", hx.buffer(-0.035).difference(hx.buffer(-0.05)), 0.004, "XZ", 0.015))
    return _ground(P)


def shelf_bath_hex_cluster(r=0.15, D=0.14):
    """Bathroom wall shelf: three gloss open hexagonal cells in a cluster; underside at z = 0."""
    P = {"shell": []}
    a = r * math.sqrt(3)
    for k, (x, z) in enumerate(((0, r), (a, r), (a / 2, r + 1.5 * r))):
        hx = _hex(r - 0.003, x - a / 2, z, 30)
        P["shell"].append(pc.extrude(f"c{k}", hx.difference(hx.buffer(-0.015)), D, "XZ", 0.0, 0.003))
    return _ground(P)


def vase_bias_cylinder(H=0.34):
    """Vase: a gloss ceramic cylinder whose top is cut on a steep bias, with a round opening."""
    P = {"ceramic": []}
    r = 0.065
    o = pc.cyl("v", r, H, (0, 0, 0), 64, 0.004)
    cut = pc.box("cut", (0.5, 0.5, 0.5), (0, 0, H + 0.25 - 0.08), 0.0); _rot([cut], "x", 35, about=(0, 0, H - 0.08)); _cut(o, cut)
    _cut(o, pc.cyl("in", r - 0.008, H, (0, 0, 0.02), 48, 0.0))
    P["ceramic"].append(o)
    return P


def sculpture_rib_sphere(Dm=0.32, n=12):
    """Sculpture: a sphere drawn by n slim polished meridian ribs on a gloss disc base."""
    P = {"metal": [], "shell": []}
    R = Dm / 2; zc = R + 0.03
    for k in range(n):
        o = _ring(f"m{k}", R, 0.004, 0.0, 96, 8); _rot([o], "x", 90); _rot([o], "z", 180 * k / n); _move([o], (0, 0, zc)); P["metal"].append(o)
    P["shell"].append(pc.cyl("base", 0.08, 0.03 + 0.004, (0, 0, 0), 48, 0.006))
    return P


def rug_hex_field(W=2.00, D=1.40, r=0.16):
    """Rug: a rounded field with a drift of hexagon outlines in a second tone."""
    o = _rrect(W, D, 0.15)
    a = r * math.sqrt(3); rng = np.random.default_rng(4); regs = []
    j = 0; y = -D / 2 + r
    while y < D / 2 - r:
        x = -W / 2 + a / 2 + (a / 2 if j % 2 else 0)
        while x < W / 2 - a / 2:
            if rng.random() < 0.45:
                hx = _hex(r - 0.01, x, y, 30); regs.append(hx.difference(hx.buffer(-0.025)))
            x += a
        y += 1.5 * r; j += 1
    return _quad(_rug(o, [("accent", unary_union(regs), True)]), W, D)
