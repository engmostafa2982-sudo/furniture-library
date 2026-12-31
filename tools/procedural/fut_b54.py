"""Batch 54: futuristic, sixth set. Lens forms, split slabs, ribbed gloss, tubular rings, bathroom.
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


# ================================================================== LIVING
def sofa_lens_back(W=2.40, D=0.95, H=0.74, seat_h=0.41):
    """Sofa: a deep upholstered seat block with a lens-shaped back that is thickest at its centre and
    tapers to the arms, the arms low rounded wedges, on a recessed LED-lit plinth."""
    P = {"fabric": [], "base": [], "light": []}
    zb = 0.08
    P["fabric"].append(_ext("seat", _rrect(W - 0.30, D - 0.20, 0.08, 0, -0.06), zb, seat_h, 0.04))
    xs = np.linspace(-W / 2 + 0.16, W / 2 - 0.16, 40)
    yb = D / 2 - 0.02
    lens = Polygon([(x, yb) for x in xs] + [(x, yb - 0.10 - 0.14 * math.cos(math.pi * x / (W - 0.32))) for x in xs[::-1]])
    P["fabric"].append(_ext("back", _soft(lens, 0.03), zb, H, 0.045))
    for s in (-1, 1):
        P["fabric"].append(_ext(f"arm{s}", _rrect(0.20, D - 0.02, 0.09, s * (W / 2 - 0.10), -0.01), zb, seat_h + 0.12, 0.05))
    P["base"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.06), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(W - 0.32, D - 0.32, 0.05).difference(_rrect(W - 0.36, D - 0.36, 0.04)), 0.0, 0.004, 0.0))
    return P


def armchair_split_shell(W=0.78, D=0.80, H=0.82, seat_h=0.40):
    """Armchair: two mirrored gloss half-shells with a vertical gap between them down the back, a
    white upholstered seat and back pad, on a polished disc foot."""
    P = {"shell": [], "fabric": [], "metal": []}
    zb = 0.14
    outer = _rrect(W, D, 0.32)
    ring = outer.difference(_rrect(W - 0.12, D, 0.26, 0, -0.06)).difference(sbox(-W, -D, W, -D / 2 + 0.26))
    for s in (-1, 1):
        half = ring.intersection(sbox(0.012 if s > 0 else -W, -D, W if s > 0 else -0.012, D))
        P["shell"].append(_ext(f"h{s}", _soft(half, 0.01), zb, H, 0.012))
    P["shell"].append(_ext("deck", _rrect(W - 0.10, D - 0.06, 0.24, 0, -0.03), zb, zb + 0.06, 0.01))
    P["fabric"].append(_ext("seat", _rrect(W - 0.14, D - 0.14, 0.20, 0, -0.05), zb + 0.058, seat_h, 0.035))
    b, _ = pc.soft_box("back", (W - 0.22, 0.12, H - seat_h - 0.06), (0, D / 2 - 0.12, seat_h + (H - seat_h - 0.06) / 2), 0.04, 8, 0.012, 0.0, False)
    P["fabric"].append(b)
    P["metal"].append(pc.cyl("stem", 0.05, zb - 0.010 + 0.002, (0, 0, 0.012), 48, 0.0))
    P["metal"].append(pc.cyl("foot", 0.28, 0.012, (0, 0, 0), 64, 0.003))
    return P


def coffee_split_slab(W=1.20, D=0.65, H=0.34, gap=0.03):
    """Coffee table: a thick gloss slab split diagonally into two pieces of different height, each
    on its own recessed plinth, with a fine gap between."""
    P = {"shell": [], "base": []}
    full = _rrect(W, D, 0.12)
    cut = LineString([(-W * 0.2, -D), (W * 0.2, D)]).buffer(gap / 2)
    parts = sorted(list(full.difference(cut).geoms), key=lambda g: g.centroid.x)
    for k, g in enumerate(parts):
        h = H if k == 0 else H - 0.05
        P["shell"].append(_ext(f"s{k}", _soft(g, 0.02), 0.06, h, 0.01))
        P["base"].append(_ext(f"p{k}", g.buffer(-0.08), 0.0, 0.062, 0.003))
    return P


def side_lens_glass(Dm=0.45, H=0.50):
    """Side table: a gloss biconvex lens top on a clear glass cylinder base with a polished foot ring."""
    P = {"shell": [], "glass": [], "metal": []}
    r = Dm / 2; t = 0.05
    prof = [(0, H - t)] + [(r * math.sin(a), H - t / 2 - t / 2 * math.cos(a)) for a in np.linspace(0.15, math.pi - 0.15, 16)] + [(0, H)]
    P["shell"].append(pc.lathe("lens", prof, 96))
    P["glass"].append(pc.lathe("col", [(0.10, 0.012), (0.11, 0.012), (0.11, H - t + 0.012), (0.10, H - t + 0.012)], 64))
    P["metal"].append(pc.lathe("foot", [(0, 0), (0.15, 0), (0.152, 0.006), (0.148, 0.014), (0, 0.014)], 64))
    return P


def tv_unit_ribbed(W=2.00, D=0.42, H=0.46):
    """Media unit: a low soft-cornered gloss cabinet with vertically ribbed push-open doors and a
    recessed LED plinth."""
    P = {"shell": [], "door": [], "base": [], "light": []}
    zb = 0.08
    P["shell"].append(_ext("body", _rrect(W, D - 0.02, 0.05, 0, 0.01), zb, H, 0.01))
    n = 3; dw = (W - 0.06) / n
    for k in range(n):
        x = -(W - 0.06) / 2 + dw * (k + 0.5)
        d = pc.box(f"d{k}", (dw - 0.006, 0.02, H - zb - 0.04), (x, -D / 2 + 0.004, zb + 0.02 + (H - zb - 0.04) / 2), 0.003)
        for j in range(int((dw - 0.04) / 0.03)):
            _cut(d, pc.box(f"g{k}{j}", (0.006, 0.02, H - zb - 0.10), (x - dw / 2 + 0.03 + j * 0.03, -D / 2 - 0.004, zb + 0.02 + (H - zb - 0.04) / 2), 0.0))
        P["door"].append(d)
    P["base"].append(_ext("plinth", _rrect(W - 0.16, D - 0.12, 0.04), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(W - 0.18, D - 0.14, 0.035).difference(_rrect(W - 0.22, D - 0.18, 0.03)), 0.0, 0.004, 0.0))
    return P


def room_divider_rings(W=1.20, H=1.80, n=4):
    """Room divider: a slim polished frame filled with a grid of interlocking thin gloss rings, on two
    flat feet."""
    P = {"metal": [], "shell": []}
    z0 = 0.03
    P["metal"].append(_loop("frame", _rrect(W, H - z0, 0.06, 0, z0 + (H - z0) / 2), 0.010, "XZ", 0.0, 12))
    cw = (W - 0.06) / n; m = int(round((H - z0 - 0.06) / cw)); ch = (H - z0 - 0.06) / m
    for i in range(n):
        for j in range(m):
            x = -(W - 0.06) / 2 + cw * (i + 0.5); z = z0 + 0.03 + ch * (j + 0.5)
            ring = Point(x, z).buffer(min(cw, ch) / 2 + 0.004, quad_segs=24).difference(Point(x, z).buffer(min(cw, ch) / 2 - 0.010, quad_segs=24))
            P["shell"].append(pc.extrude(f"r{i}{j}", ring, 0.012, "XZ", 0.0, 0.002))
    for s in (-1, 1):
        P["metal"].append(pc.box(f"ft{s}", (0.08, 0.36, z0 - 0.002), (s * (W / 2 - 0.06), 0, (z0 - 0.002) / 2), 0.004))
    return P


def art_lens_mirror(Dm=0.90):
    """Wall art: a convex polished mirror-chrome lens disc set in a matte black ring; underside at
    z = 0."""
    P = {"metal": [], "frame": []}
    r = Dm / 2
    o = pc.lathe("lens", [(0, 0)] + [(r * 0.86 * math.sin(a), 0.06 * math.cos(a)) for a in np.linspace(0.0, math.pi / 2, 16)][1:] + [(r * 0.86, 0.0)], 96)
    _rot([o], "x", 90); _move([o], (0, -0.02, r)); P["metal"].append(o)
    f = pc.cyl("ring", r, 0.035, (0, 0, -0.0175), 128, 0.006); _cut(f, pc.cyl("hole", r * 0.86 - 0.002, 0.1, (0, 0, -0.05), 128, 0.0))
    _rot([f], "x", 90); _move([f], (0, -0.0, r)); P["frame"].append(f)
    P["frame"].append(_disc_xz("back", r * 0.86, 0.01, 0.012, r, 96, 0.0))
    return _ground(P)


# ================================================================== DINING
def dining_lens_top(Dm=1.40, H=0.75):
    """Round dining table: a gloss top with a lens-thin bevelled edge on a wide clear glass drum base
    with a polished foot plate."""
    P = {"top": [], "glass": [], "metal": []}
    r = Dm / 2
    P["top"].append(pc.lathe("top", [(0, H - 0.04), (r * 0.70, H - 0.04), (r, H - 0.012), (r, H - 0.004), (r - 0.004, H), (0, H)], 128))
    P["glass"].append(pc.lathe("drum", [(0.24, 0.016), (0.255, 0.016), (0.255, H - 0.039), (0.24, H - 0.039)], 96))
    P["metal"].append(pc.lathe("plate", [(0, 0), (0.34, 0), (0.342, 0.008), (0.336, 0.016), (0, 0.016)], 96))
    P["metal"].append(pc.cyl("core", 0.04, H - 0.056, (0, 0, 0.016), 32, 0.0))
    return P


def dining_chair_ribbed_shell(W=0.50, D=0.54, H=0.82, seat_h=0.46):
    """Dining chair: a gloss tub shell with vertical ribs on its outer back, a white upholstered seat
    pad and a polished four-rod sled base."""
    P = {"shell": [], "fabric": [], "metal": []}
    zs = seat_h - 0.05
    outer = _rrect(W, D, 0.20)
    sh = outer.difference(_rrect(W - 0.05, D, 0.18, 0, -0.025)).difference(sbox(-W, -D, W, -D / 2 + 0.22))
    o = _ext("shell", _soft(sh, 0.006), zs, H, 0.004)
    P["shell"].append(o)
    P["shell"].append(_ext("pan", _rrect(W - 0.06, D - 0.04, 0.17, 0, -0.01), zs - 0.02, zs + 0.004, 0.006))
    for k in range(9):
        x = -W / 2 + 0.07 + (W - 0.14) * k / 8
        y = max(c[1] for c in outer.intersection(LineString([(x, -D), (x, D)])).coords) + 0.003
        P["shell"].append(pc.cyl(f"rib{k}", 0.006, H - zs - 0.04, (x, y, zs + 0.02), 12, 0.0))
    P["fabric"].append(_ext("seat", _rrect(W - 0.07, D - 0.06, 0.16, 0, -0.025), zs + 0.003, zs + 0.05, 0.02))
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"sled{s}", [(s * (W / 2 - 0.05), -D / 2 + 0.04, zs - 0.02), (s * (W / 2 - 0.03), -D / 2 + 0.06, 0.0072),
                                               (s * (W / 2 - 0.03), D / 2 - 0.06, 0.0072), (s * (W / 2 - 0.05), D / 2 - 0.04, zs - 0.02)], [0.009] * 4, 10))
    return P


def bench_lens_dining(W=1.60, D=0.38, H=0.46):
    """Dining bench: a lens-section gloss seat, thickest along its centre line, on two polished
    rounded hoop legs."""
    P = {"shell": [], "metal": []}
    xs = np.linspace(-D / 2, D / 2, 24)
    sec = Polygon([(y, 0.012 * math.cos(math.pi * y / D)) for y in xs] + [(y, -0.012 * math.cos(math.pi * y / D) - 0.03) for y in xs[::-1]])
    P["shell"].append(pc.extrude("seat", _soft(sec, 0.004), W, "YZ", 0.0, 0.006))
    _move(P["shell"], (0, 0, H - 0.012))
    for s in (-1, 1):
        lp = _rrect(D - 0.08, H - 0.05, 0.06, 0, 0.009 + (H - 0.05) / 2)
        P["metal"].append(_loop(f"hp{s}", lp, 0.009, "YZ", s * (W / 2 - 0.16), 12))
    return P


# ================================================================== BEDROOM
def bed_split_headboard(mw=1.80, ml=2.00, H=1.10):
    """Bed: an upholstered base with a headboard split into two rounded vertical gloss leaves with a
    glowing LED gap between them, and floating gloss side tables tied to it."""
    P = {"shell": [], "fabric": [], "light": [], "base": []}
    zp = 0.10; Wt = mw + 0.12; yb = ml / 2 + 0.06
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    c, _ = pc.soft_box("base", (Wt, ml + 0.06, 0.22), (0, -0.03, zp + 0.11), 0.04, 8, 0.012, 0.004, False); P["fabric"].append(c)
    for s in (-1, 1):
        leaf = _rrect(Wt / 2 - 0.02, H - zp, 0.14, s * (Wt / 4 + 0.01), zp + (H - zp) / 2)
        P["shell"].append(pc.extrude(f"leaf{s}", leaf, 0.08, "XZ", yb, 0.01))
        P["shell"].append(_ext(f"tab{s}", _rrect(0.46, 0.38, 0.10, s * (Wt / 2 + 0.25), ml / 2 - 0.12), 0.44, 0.52, 0.01))
    P["light"].append(pc.box("gap", (0.016, 0.03, H - zp - 0.20), (0, yb + 0.02, zp + (H - zp) / 2), 0.0))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.22 - 0.04, P)


def wardrobe_ribbed_gloss(W=1.60, D=0.60, H=2.20, n=2):
    """Wardrobe: tall gloss doors with soft vertical ribs across their faces, push-open, with a slim
    LED reveal between each pair and a recessed plinth."""
    P = {"shell": [], "door": [], "light": [], "base": []}
    zb = 0.08
    P["shell"].append(pc.box("body", (W, D - 0.03, H - zb), (0, 0.015, zb + (H - zb) / 2), 0.006))
    m = 2 * n; dw = (W - 0.01) / m
    for k in range(m):
        x = -(W - 0.01) / 2 + dw * (k + 0.5)
        P["door"].append(pc.box(f"d{k}", (dw - 0.004, 0.02, H - zb - 0.01), (x, -D / 2 + 0.005, zb + (H - zb) / 2), 0.003))
        for j in range(int(dw / 0.05)):
            P["door"].append(pc.cyl(f"rb{k}{j}", 0.009, H - zb - 0.06, (x - dw / 2 + 0.025 + j * 0.05, -D / 2 - 0.004, zb + 0.025), 12, 0.0))
    for k in range(1, n):
        P["light"].append(pc.box(f"led{k}", (0.006, 0.006, H - zb - 0.06), (-(W - 0.01) / 2 + 2 * dw * k, -D / 2 - 0.0, zb + (H - zb) / 2), 0.0))
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.10, zb), (0, 0.02, zb / 2), 0.002))
    return P


def chest_lens_drawers(W=1.00, D=0.48, H=0.90, n=4):
    """Chest of drawers: a soft-cornered gloss chest with n drawer fronts, each with a lens-shaped
    finger recess at its top edge, on a recessed plinth."""
    P = {"shell": [], "door": [], "base": []}
    zb = 0.08
    P["shell"].append(pc.box("body", (W, D - 0.02, H - zb), (0, 0.01, zb + (H - zb) / 2), 0.02))
    dh = (H - zb - 0.02) / n
    for k in range(n):
        z = zb + 0.01 + dh * (k + 0.5)
        d = pc.box(f"d{k}", (W - 0.04, 0.02, dh - 0.006), (0, -D / 2 + 0.004, z), 0.003)
        _cut(d, pc.extrude(f"rec{k}", _oval(0.22, 0.03, 0, z + dh / 2 - 0.02), 0.04, "XZ", -D / 2 - 0.006, 0.0))
        P["door"].append(d)
    P["base"].append(pc.box("plinth", (W - 0.10, D - 0.10, zb), (0, 0.02, zb / 2), 0.002))
    return P


def bench_bed_end_lens(W=1.40, D=0.42, H=0.45):
    """Bed-end bench: a long lens-plan upholstered seat on a gloss lens-plan base, recessed so it
    floats."""
    P = {"fabric": [], "shell": []}
    lens = _oval(W, D)
    P["shell"].append(_ext("base", lens.buffer(-0.06), 0.0, 0.12, 0.01))
    P["fabric"].append(_ext("seat", lens, 0.118, H, 0.06))
    return P


# ================================================================== KIDS
def kids_bed_rocket_capsule(mw=0.90, ml=1.90, H=1.00):
    """Children's bed: a gloss capsule-shaped surround with rounded ends rising higher at the head
    as a hooded shell, round porthole cut-outs along the side, on a recessed plinth."""
    P = {"shell": [], "base": [], "fabric": []}
    zb = 0.08; Wt = mw + 0.10; Lt = ml + 0.12
    outer = _pill(Lt, Wt); outer = affinity.rotate(outer, 90, origin=(0, 0))
    wall = outer.difference(outer.buffer(-0.035))
    P["shell"].append(_ext("wall", wall, zb, zb + 0.34, 0.01))
    hood = wall.intersection(sbox(-Wt, Lt / 2 - 0.50, Wt, Lt))
    hd = _ext("hood", hood, zb + 0.339, H, 0.01)
    P["shell"].append(hd)
    w = P["shell"][0]
    for s in (-1, 1):
        for k, y in enumerate((-ml * 0.28, 0.0, ml * 0.28 - 0.25)):
            c = pc.cyl(f"po{s}{k}", 0.06, 0.2, (0, 0, -0.1), 32, 0.0); _rot([c], "y", 90); _move([c], (s * Wt / 2, y, zb + 0.20)); _cut(w, c)
    P["fabric"].append(_ext("mattress", outer.buffer(-0.04), zb + 0.08, zb + 0.24, 0.04))
    P["shell"].append(_ext("deck", outer.buffer(-0.03), zb, zb + 0.081, 0.004))
    P["base"].append(_ext("plinth", outer.buffer(-0.12), 0.0, zb + 0.002, 0.003))
    return P


def kids_table_round_pods(Dm=0.70, H=0.52):
    """Children's play table: a round gloss top with a raised soft rim on a fat rounded gloss drum."""
    P = {"shell": [], "base": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("top", [(0, H - 0.04), (r - 0.02, H - 0.04), (r, H - 0.02), (r, H - 0.006), (r - 0.012, H), (r - 0.024, H - 0.01), (0, H - 0.01)], 96))
    P["base"].append(pc.lathe("drum", [(0, 0), (r * 0.42, 0), (r * 0.46, 0.04), (r * 0.46, H - 0.08), (r * 0.40, H - 0.039), (0, H - 0.039)], 96))
    return P


# ================================================================== LIGHTING
def pendant_lens_disc(Dm=0.50, drop=0.9):
    """Pendant: a lens-shaped gloss disc, thick at its centre and knife-thin at its rim, with an opal
    LED underside, hung on one cable."""
    P = {"shell": [], "glass": [], "metal": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("lens", [(0, 0.012)] + [(r * u, 0.012 + 0.05 * (1 - u * u)) for u in np.linspace(0.05, 1, 16)] + [(r, 0.012)], 96))
    P["glass"].append(pc.lathe("led", [(0, 0), (r - 0.02, 0), (r - 0.02, 0.0125), (0, 0.0125)], 96))
    top = 0.062 + drop
    P["metal"].append(_cable("c", 0, 0, 0.06, top - 0.02, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return P


def wall_light_split_disc(Dm=0.28):
    """Wall light: two half-discs of gloss offset from each other with an opal LED line glowing in the
    split; underside at z = 0."""
    P = {"shell": [], "glass": []}
    r = Dm / 2
    for s in (-1, 1):
        half = Point(0, r).buffer(r, quad_segs=48).intersection(sbox(-r, r + s * 0.006 if s > 0 else -1, r, 2 * r + 1 if s > 0 else r - 0.006))
        P["shell"].append(pc.extrude(f"h{s}", half, 0.04, "XZ", -0.02 - (0.012 if s > 0 else 0.0), 0.006))
    P["glass"].append(pc.box("led", (Dm - 0.04, 0.03, 0.010), (0, -0.02, r), 0.0))
    return _ground(P)


def floor_lamp_ribbon_led(H=1.60):
    """Floor lamp: a flat gloss ribbon that rises from a round base in a slow S-twist with an opal LED
    strip along its inner edge."""
    P = {"shell": [], "glass": [], "metal": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (0.18, 0), (0.183, 0.008), (0.176, 0.022), (0, 0.022)], 64))
    n = 40
    for k in range(n):
        z = 0.022 + (H - 0.03) * k / n; a = math.radians(70) * math.sin(math.pi * k / n)
        x = 0.05 * math.sin(2 * math.pi * k / n)
        seg = pc.box(f"s{k}", (0.07, 0.012, (H - 0.03) / n + 0.0005), (0, 0, 0), 0.0)
        _rot([seg], "z", math.degrees(a)); _move([seg], (x, 0, z + (H - 0.03) / n / 2)); P["shell"].append(seg)
        led = pc.box(f"l{k}", (0.004, 0.006, (H - 0.03) / n + 0.0005), (0.037, 0, 0), 0.0)
        _rot([led], "z", math.degrees(a)); _move([led], (x, 0, z + (H - 0.03) / n / 2)); P["glass"].append(led)
    return P


def table_lamp_lens_halo(H=0.42):
    """Table lamp: a vertical opal LED ring standing on a lens-shaped polished base, a smaller gloss
    lens disc floating at its centre."""
    P = {"glass": [], "metal": [], "shell": []}
    R = (H - 0.03) / 2
    P["metal"].append(pc.lathe("base", [(0, 0)] + [(0.11 * u, 0.025 * (1 - u * u)) for u in np.linspace(0.05, 1, 12)] + [(0.11, 0)], 64))
    o = _ring("ring", R, 0.012, 0.0, 128, 14); _rot([o], "x", 90); _move([o], (0, 0, 0.024 + R)); P["glass"].append(o)
    d = _disc_xz("lens", R * 0.45, 0.02, 0, 0.024 + R, 64, 0.008); P["shell"].append(d)
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"sp{s}", [(s * R * 0.45, 0, 0.024 + R), (s * (R - 0.012), 0, 0.024 + R)], [0.003] * 2, 8))
    return P


# ================================================================== BATHROOM
def vanity_ribbed_wall(W=1.20, D=0.48, H=0.50):
    """Wall-hung vanity: a soft-cornered gloss cabinet with a vertically ribbed drawer front and an
    integrated gloss basin top with one soft oval bowl; underside at z = 0 (fix at about 0.40 m)."""
    P = {"shell": [], "door": [], "ceramic": []}
    P["shell"].append(_ext("body", _rrect(W, D - 0.02, 0.05, 0, 0.01), 0.0, H - 0.04, 0.01))
    d = pc.box("drw", (W - 0.02, 0.02, H - 0.06), (0, -D / 2 + 0.004, (H - 0.04) / 2), 0.003)
    P["door"].append(d)
    for j in range(int((W - 0.06) / 0.04)):
        P["door"].append(pc.cyl(f"rb{j}", 0.008, H - 0.10, (-(W - 0.06) / 2 + 0.02 + j * 0.04, -D / 2 - 0.006, 0.02), 12, 0.0))
    top = _ext("top", _rrect(W + 0.01, D, 0.05), H - 0.04, H, 0.008)
    _cut(top, _ext("bowl", _oval(0.50, 0.32, 0, -0.02), H - 0.035, H + 0.05, 0.06))
    P["ceramic"].append(top)
    return P


def shower_niche_shelf_led(W=0.60, H=0.36, D=0.12):
    """Shower niche insert: a soft-cornered gloss niche box with one glass shelf and an LED line
    along its top; underside at z = 0."""
    P = {"shell": [], "glass": [], "light": []}
    o = pc.extrude("box", _rrect(W, H, 0.04, 0, H / 2), D, "XZ", 0.0, 0.004)
    _cut(o, pc.extrude("in", _rrect(W - 0.03, H - 0.03, 0.03, 0, H / 2), D, "XZ", -0.02, 0.0)); P["shell"].append(o)
    P["glass"].append(pc.box("shelf", (W - 0.032, D - 0.03, 0.008), (0, -0.005, H * 0.45), 0.0))
    P["light"].append(pc.box("led", (W - 0.08, 0.01, 0.004), (0, -D / 2 + 0.03, H - 0.0175), 0.0))
    return P


# ================================================================== DECOR
def sculpture_split_ring(Dm=0.36):
    """Sculpture: a thick gloss ring sliced through and its two halves offset, standing on a slim
    polished plinth."""
    P = {"shell": [], "metal": []}
    r = Dm / 2; zc = r + 0.03
    for s in (-1, 1):
        ring = Point(0, zc).buffer(r, quad_segs=48).difference(Point(0, zc).buffer(r * 0.55, quad_segs=48))
        half = ring.intersection(sbox(-r if s < 0 else 0.004, 0, 0 - 0.004 if s < 0 else r, 2 * zc))
        P["shell"].append(pc.extrude(f"h{s}", half, 0.07, "XZ", s * 0.02, 0.008))
    P["metal"].append(pc.box("plinth", (0.16, 0.12, 0.03), (0, 0, 0.015), 0.004))
    for s in (-1, 1):
        P["metal"].append(pc.cyl(f"pin{s}", 0.006, zc - r + 0.02, (s * 0.02 + 0.0, s * 0.02, 0.02), 12, 0.0))
    return P


def clock_lens_led(Dm=0.40):
    """Wall clock: a gloss lens disc with an opal LED ring for the hour track and two slim polished
    hands; underside at z = 0."""
    P = {"shell": [], "glass": [], "metal": []}
    r = Dm / 2
    o = pc.lathe("lens", [(0, 0)] + [(r * u, 0.035 * (1 - u * u) + 0.004) for u in np.linspace(0.05, 1, 16)] + [(r, 0.0)], 96)
    _rot([o], "x", 90); _move([o], (0, 0.0, r)); P["shell"].append(o)
    g = _ring("track", r * 0.82, 0.004, 0.0, 128, 8); _rot([g], "x", 90); _move([g], (0, -0.015, r)); P["glass"].append(g)
    for k, (L, a) in enumerate([(r * 0.55, 50), (r * 0.75, -60)]):
        h = pc.box(f"hand{k}", (0.008, 0.004, L), (0, 0, L / 2), 0.0); _rot([h], "y", a); _move([h], (0, -0.042 - 0.005 * k, r)); P["metal"].append(h)
    return _ground(P)
