"""Batch 55: futuristic, seventh set. Fins, perforated gloss, blob plans, arches, glass bridges.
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


def _blob(W, D, k=5, amp=0.08, seed=3, n=96):
    """Soft organic plan outline of width W and depth D (smooth radial wobble)."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 2 * math.pi, 3)
    pts = []
    for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
        f = 1 + amp * (math.sin(2 * t + ph[0]) + 0.6 * math.sin(3 * t + ph[1]) + 0.3 * math.sin(k * t + ph[2])) / 1.9
        pts.append((W / 2 * f * math.cos(t), D / 2 * f * math.sin(t)))
    g = Polygon(pts)
    minx, miny, maxx, maxy = g.bounds
    g = affinity.scale(g, W / (maxx - minx), D / (maxy - miny), origin=(0, 0))
    minx, miny, maxx, maxy = g.bounds
    return affinity.translate(g, -(minx + maxx) / 2, -(miny + maxy) / 2)


# ================================================================== LIVING
def sofa_blob_modular(W=2.80, D=1.05, H=0.70, seat_h=0.40, seed=3):
    """Modular sofa: a soft organic-plan upholstered seat island with a separate pebble back cushion
    and pebble arm bolster, on a recessed gloss plinth with LED glow."""
    P = {"fabric": [], "base": [], "light": []}
    zb = 0.08
    pl = _blob(W, D - 0.04, seed=seed)
    P["fabric"].append(_ext("seat", pl, zb, seat_h, 0.06))
    back = affinity.translate(_rrect(W * 0.62, 0.24, 0.11), -W * 0.12, D / 2 - 0.20)
    P["fabric"].append(_ext("back", back, seat_h - 0.04, H, 0.05))
    arm = affinity.translate(_rrect(0.26, D * 0.55, 0.12), W / 2 - 0.30, 0.02)
    P["fabric"].append(_ext("arm", arm, seat_h - 0.04, seat_h + 0.16, 0.05))
    P["base"].append(_ext("plinth", pl.buffer(-0.14), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", pl.buffer(-0.15).difference(pl.buffer(-0.19)), 0.0, 0.004, 0.0))
    return P


def chair_fin_lounge(W=0.74, D=0.86, H=0.78, seat_h=0.38, n=9):
    """Lounge chair: a seat and back formed by n parallel gloss fins of the same curved side profile,
    spaced by fine gaps, carrying a white upholstered seat pad."""
    P = {"shell": [], "fabric": []}
    prof = _smooth_pts([(-D / 2 + 0.02, 0.0), (-D / 2 + 0.02, seat_h - 0.08), (-D / 2 + 0.08, seat_h - 0.04), (D / 2 - 0.22, seat_h - 0.06),
                        (D / 2 - 0.10, seat_h + 0.04), (D / 2 - 0.05, H), (D / 2, H - 0.02), (D / 2 - 0.06, seat_h - 0.10), (D / 2 - 0.04, 0.0)], 3)
    shp = Polygon(prof + [(D / 2 - 0.04, 0.0)]).buffer(0)
    shp = shp.difference(_rrect(D - 0.30, seat_h - 0.18, 0.10, -0.02, (seat_h - 0.18) / 2 + 0.0)).buffer(0)
    shp = _soft(shp, 0.01)
    fw = (W - 0.008 * (n - 1)) / n
    for k in range(n):
        x = -W / 2 + fw / 2 + k * (fw + 0.008)
        P["shell"].append(pc.extrude(f"f{k}", shp, fw, "YZ", x, 0.003))
    c, _ = pc.soft_box("pad", (W - 0.04, D - 0.36, 0.05), (0, -0.10, seat_h - 0.035), 0.022, 8, 0.01, 0.0, False)
    _rot([c], "x", 2); P["fabric"].append(c)
    return P


def coffee_blob_glass(W=1.20, D=0.75, H=0.36, seed=5):
    """Coffee table: an organic-plan clear glass top floating on a smaller organic gloss pedestal
    with an LED glow ring at its top edge."""
    P = {"glass": [], "shell": [], "light": []}
    t = 0.015
    top = _blob(W, D, seed=seed)
    P["glass"].append(_ext("top", top, H - t, H, 0.003))
    ped = _blob(W * 0.48, D * 0.48, seed=seed + 4, amp=0.06)
    P["shell"].append(_ext("ped", ped, 0.0, H - t - 0.006, 0.02))
    P["light"].append(_ext("led", ped.buffer(-0.02).difference(ped.buffer(-0.035)), H - t - 0.0062, H - t + 0.0001, 0.0))
    return P


def side_perforated_drum(Dm=0.44, H=0.48):
    """Side table: a gloss drum perforated with a field of small round holes that let an inner LED
    glow through, with a solid gloss top."""
    P = {"shell": [], "light": []}
    r = Dm / 2
    d = pc.lathe("drum", [(r - 0.006, 0.0), (r, 0.004), (r, H - 0.03), (r - 0.006, H - 0.03), (r - 0.006, 0.0)], 96)
    for i, z in enumerate(np.linspace(0.06, H - 0.08, 7)):
        for j in range(18):
            a = 2 * math.pi * (j + 0.5 * (i % 2)) / 18
            c = pc.cyl(f"h{i}{j}", 0.011, 0.04, (0, 0, -0.02), 16, 0.0); _rot([c], "y", 90); _rot([c], "z", math.degrees(a)); _move([c], (r * math.cos(a), r * math.sin(a), z)); _cut(d, c)
    P["shell"].append(d)
    P["shell"].append(pc.lathe("top", [(0, H - 0.03), (r, H - 0.03), (r, H - 0.006), (r - 0.006, H), (0, H)], 96))
    P["light"].append(pc.cyl("core", 0.05, H - 0.10, (0, 0, 0.04), 32, 0.0))
    return P


def console_arch_glass(W=1.30, D=0.38, H=0.80):
    """Console: two gloss arches of rounded section bridged by a clear glass top, the arches set at
    each end."""
    P = {"shell": [], "glass": []}
    t = 0.012
    for s in (-1, 1):
        arch = sbox(-D / 2, 0, D / 2, H - t).difference(sbox(-D / 2 + 0.05, 0, D / 2 - 0.05, (H - t) - D / 2 + 0.05 - 0.10).union(
            Point(0, (H - t) - D / 2 - 0.10 + 0.05).buffer(D / 2 - 0.05, quad_segs=32)))
        P["shell"].append(pc.extrude(f"a{s}", _soft(arch, 0.012), 0.06, "YZ", s * (W / 2 - 0.10), 0.008))
    P["glass"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.002))
    return P


def bookcase_arch_niches(W=1.00, D=0.34, H=1.90, rows=4):
    """Bookcase: a soft-cornered gloss cabinet with rows of arched niches cut into its face, each lit
    by a soft LED line at the top of the arch."""
    P = {"shell": [], "light": []}
    b = pc.box("body", (W, D, H), (0, 0, H / 2), 0.02)
    cols = 2 if W < 1.3 else 3
    cw = (W - 0.06) / cols; rh = (H - 0.10) / rows
    for i in range(cols):
        for j in range(rows):
            x = -(W - 0.06) / 2 + cw * (i + 0.5); z0 = 0.06 + rh * j
            nw = cw - 0.04; nh = rh - 0.05
            arch = sbox(x - nw / 2, z0, x + nw / 2, z0 + nh - nw / 2).union(Point(x, z0 + nh - nw / 2).buffer(nw / 2, quad_segs=32))
            _cut(b, pc.extrude(f"n{i}{j}", arch, D, "XZ", -0.03, 0.0))
            P["light"].append(pc.box(f"l{i}{j}", (0.012, D - 0.08, 0.004), (x, 0.0, z0 + nh - 0.006), 0.0))
    P["shell"].append(b)
    return P


def tv_wall_arch_panel(W=2.60, H=2.40, D=0.06):
    """TV wall panel: a full gloss wall panel with a tall arched recess for the screen, LED glowing
    round the arch, and a floating gloss shelf below; underside at z = 0."""
    P = {"shell": [], "light": []}
    p = pc.box("panel", (W, D, H), (0, 0, H / 2), 0.006)
    aw = W * 0.62; ah = H - 0.40
    arch = sbox(-aw / 2, 0.45, aw / 2, 0.45 + ah - aw / 2 * 0.5).union(
        affinity.scale(Point(0, 0.45 + ah - aw / 2 * 0.5).buffer(aw / 2, quad_segs=48), 1, 0.5, origin=(0, 0.45 + ah - aw / 2 * 0.5)))
    _cut(p, pc.extrude("rec", arch, D, "XZ", -D / 2 - 0.02, 0.0)); P["shell"].append(p)
    P["light"].append(pc.extrude("glow", arch.buffer(0.0).difference(arch.buffer(-0.02)), 0.004, "XZ", 0.004 - 0.0))
    P["shell"].append(_ext("shelf", _rrect(aw - 0.10, 0.34, 0.06, 0, -0.17 - D / 2), 0.38, 0.43, 0.008))
    return P


# ================================================================== MAJLIS
def majlis_floor_wave(W=2.40, D=0.80, H=0.70, seat_h=0.24):
    """Majlis floor seating run: a low white leather floor mattress with a continuous gloss wave
    backrest rising and falling along its length, LED-lit at its base."""
    P = {"fabric": [], "shell": [], "light": []}
    P["fabric"].append(_ext("mattress", _rrect(W, D - 0.16, 0.06, 0, -0.08), 0.0, seat_h, 0.05))
    xs = np.linspace(-W / 2, W / 2, 80)
    top = [(x, H - 0.10 + 0.08 * math.cos(2 * math.pi * x / (W / 2))) for x in xs]
    prof = Polygon([(-W / 2, 0.0)] + top + [(W / 2, 0.0)])
    P["shell"].append(pc.extrude("back", _soft(prof, 0.03), 0.16, "XZ", D / 2 - 0.08, 0.012))
    for k, x in enumerate(np.linspace(-W / 2 + W / 6, W / 2 - W / 6, 3)):
        b, _ = pc.soft_box(f"bk{k}", (W / 3 - 0.06, 0.14, 0.34), (x, D / 2 - 0.16 - 0.07, seat_h + 0.17), 0.05, 8, 0.012, 0.0, False)
        _rot([b], "x", -8, about=(x, D / 2 - 0.16, seat_h)); P["fabric"].append(b)
    P["light"].append(pc.box("led", (W - 0.10, 0.006, 0.010), (0, D / 2 - 0.163, 0.02), 0.0))
    return P


def majlis_tray_table_ring(Dm=0.70, H=0.34):
    """Majlis tray table: a removable polished tray with a raised rim resting in a gloss ring stand on
    three soft feet."""
    P = {"metal": [], "shell": []}
    r = Dm / 2
    P["metal"].append(pc.lathe("tray", [(0, H - 0.03), (r - 0.01, H - 0.03), (r, H - 0.025), (r, H), (r - 0.008, H), (r - 0.01, H - 0.022), (0, H - 0.022)], 96))
    P["shell"].append(_ring("ring", r * 0.82, 0.018, H - 0.05, 128, 16))
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        x, y = r * 0.82 * math.cos(a), r * 0.82 * math.sin(a)
        P["shell"].append(pc.tube(f"lg{k}", [(x, y, H - 0.05), (x * 0.86, y * 0.86, 0.020)], [0.016, 0.020], 14))
        P["shell"].append(pc.sphere(f"ft{k}", 0.022, (x * 0.86, y * 0.86, 0.022), 16))
    return P


# ================================================================== DINING
def dining_blob_top(W=2.00, D=1.05, H=0.75, seed=7):
    """Dining table: an organic-plan gloss top with a soft rolled edge on two sculpted gloss
    pedestals that flare to the floor."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _blob(W, D, amp=0.05, seed=seed), H - 0.04, H, 0.015))
    for s in (-1, 1):
        prof = [(0, 0), (0.24, 0), (0.24, 0.012)] + [(0.07 + 0.17 * (1 - u) ** 2.4, 0.012 + (H - 0.052) * u) for u in np.linspace(0.05, 1, 16)] + [(0, H - 0.04 + 0.001)]
        o = pc.lathe(f"ped{s}", prof, 64); _move([o], (s * W * 0.26, 0, 0)); P["base"].append(o)
    return P


def dining_chair_perforated(W=0.48, D=0.53, H=0.84, seat_h=0.46):
    """Dining chair: a one-piece gloss shell whose back is perforated with a graded field of round
    holes, on four slim polished legs."""
    P = {"shell": [], "metal": [], "fabric": []}
    zs = seat_h - 0.03
    P["shell"].append(_ext("seat", _rrect(W, D - 0.04, 0.10, 0, -0.02), zs - 0.012, zs, 0.004))
    back = _rrect(W - 0.02, H - zs, 0.14, 0, zs + (H - zs) / 2)
    for i, z in enumerate(np.linspace(zs + 0.10, H - 0.06, 7)):
        m = 5 if i % 2 == 0 else 4
        for j in range(m):
            x = (j - (m - 1) / 2) * (W - 0.12) / 4
            back = back.difference(Point(x, z).buffer(0.010 + 0.002 * i, quad_segs=12))
    b = pc.extrude("back", back, 0.012, "XZ", D / 2 - 0.04, 0.003)
    _rot([b], "x", -8, about=(0, D / 2 - 0.04, zs)); P["shell"].append(b)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"l{sx}{sy}", 0.010, zs - 0.012, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.08) - 0.02, 0.0), 20, 0.0))
    P["fabric"].append(_ext("pad", _rrect(W - 0.06, D - 0.12, 0.08, 0, -0.04), zs - 0.001, zs + 0.035, 0.015))
    return P


# ================================================================== BEDROOM
def bed_blob_platform(mw=1.80, ml=2.00, H=0.95, seed=11):
    """Bed: a wide organic-plan gloss platform that extends round the mattress as a floating ledge,
    with a pebble-shaped upholstered headboard, LED glow underneath."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zp = 0.12
    pl = affinity.translate(_blob(mw + 0.80, ml + 0.40, amp=0.05, seed=seed), 0, 0.0)
    P["shell"].append(_ext("ledge", pl, zp, zp + 0.10, 0.02))
    P["base"].append(_ext("plinth", pl.buffer(-0.40), 0.0, zp + 0.002, 0.003))
    P["light"].append(_ext("led", pl.buffer(-0.41).difference(pl.buffer(-0.45)), 0.0, 0.004, 0.0))
    yb = ml / 2 + 0.06
    hb = _blob(mw + 0.30, H - zp - 0.10, amp=0.05, seed=seed + 1)
    hb = affinity.translate(hb, 0, zp + 0.10 + (H - zp - 0.10) / 2)
    P["fabric"].append(pc.extrude("head", hb, 0.12, "XZ", yb, 0.04))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.10 - 0.02, P)


def dressing_table_arch(W=1.10, D=0.45, H=1.60):
    """Dressing table: a floating gloss desk with one drawer, an arched mirror above framed by an LED
    halo, on two slim polished legs at the front."""
    P = {"shell": [], "glass": [], "light": [], "metal": []}
    zt = 0.76
    P["shell"].append(_ext("top", _rrect(W, D, 0.05), zt - 0.12, zt, 0.008))
    for s in (-1, 1):
        P["metal"].append(pc.cyl(f"l{s}", 0.012, zt - 0.12, (s * (W / 2 - 0.06), -D / 2 + 0.06, 0.0), 20, 0.0))
        P["metal"].append(pc.cyl(f"lb{s}", 0.012, zt - 0.12, (s * (W / 2 - 0.06), D / 2 - 0.06, 0.0), 20, 0.0))
    mw = W * 0.62; mh = H - zt - 0.06
    arch = sbox(-mw / 2, zt + 0.04, mw / 2, zt + 0.04 + mh - mw / 2).union(Point(0, zt + 0.04 + mh - mw / 2).buffer(mw / 2, quad_segs=48))
    P["glass"].append(pc.extrude("mirror", arch, 0.008, "XZ", D / 2 - 0.02))
    P["light"].append(pc.extrude("halo", arch.buffer(0.02).difference(arch.buffer(-0.002)), 0.006, "XZ", D / 2 - 0.012))
    P["shell"].append(pc.extrude("back", arch.buffer(0.022), 0.012, "XZ", D / 2 - 0.003, 0.004))
    return P


def nightstand_perforated_cube(W=0.45, D=0.40, H=0.48):
    """Bedside table: a soft-cornered gloss cube with a perforated front door glowing from an inner
    LED, on a recessed plinth."""
    P = {"shell": [], "door": [], "light": [], "base": []}
    zb = 0.05
    b = pc.box("body", (W, D, H - zb), (0, 0, zb + (H - zb) / 2), 0.02)
    _cut(b, pc.box("cav", (W - 0.04, D - 0.04, H - zb - 0.08), (0, -0.03, zb + (H - zb) / 2), 0.0)); P["shell"].append(b)
    d = _rrect(W - 0.03, H - zb - 0.05, 0.02, 0, zb + (H - zb) / 2)
    for i, z in enumerate(np.linspace(zb + 0.07, H - 0.07, 6)):
        for j in range(6):
            x = -W / 2 + 0.07 + j * (W - 0.14) / 5 + (0.018 if i % 2 else 0)
            if abs(x) < W / 2 - 0.05:
                d = d.difference(Point(x, z).buffer(0.010, quad_segs=12))
    P["door"].append(pc.extrude("door", d, 0.016, "XZ", -D / 2 - 0.006, 0.003))
    P["light"].append(pc.box("led", (W - 0.08, 0.01, H - zb - 0.14), (0, D / 2 - 0.04, zb + (H - zb) / 2), 0.0))
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.08, zb), (0, 0, zb / 2), 0.002))
    return P


# ================================================================== ENTRANCE
def entrance_console_fin_mirror(W=1.20, D=0.36, H=1.90):
    """Entrance unit: a floating gloss console drawer on the wall with a tall pill mirror rising
    behind it and three gloss fins standing at one side as a key and coat rail; underside at z = 0."""
    P = {"shell": [], "glass": []}
    P["shell"].append(_ext("cons", _rrect(W, D, 0.05), 0.0, 0.16, 0.01))
    mw = W * 0.45
    pill = affinity.translate(affinity.rotate(_pill(H - 0.20, mw), 90, origin=(0, 0)), -W * 0.15, 0.18 + (H - 0.20) / 2)
    P["glass"].append(pc.extrude("mirror", pill, 0.008, "XZ", D / 2 - 0.01))
    P["shell"].append(pc.extrude("mback", pill.buffer(0.01), 0.012, "XZ", D / 2 - 0.002, 0.004))
    xr = W / 2 - 0.17
    P["shell"].append(pc.box("rail", (0.30, 0.012, 0.30), (xr, D / 2 + 0.004, 1.40), 0.004))
    for k in range(3):
        x = xr - 0.09 + k * 0.09
        P["shell"].append(pc.box(f"fin{k}", (0.022, 0.12, 0.22), (x, D / 2 - 0.0605, 1.40), 0.006))
    return P


def umbrella_stand_perforated(Dm=0.26, H=0.56):
    """Umbrella stand: a gloss cylinder perforated near its top with a band of round holes, with a
    removable polished drip tray."""
    P = {"shell": [], "metal": []}
    r = Dm / 2
    c = pc.lathe("body", [(r - 0.006, 0.02), (r, 0.02), (r, H - 0.006), (r - 0.006, H), (r - 0.006, 0.02)], 96)
    for j in range(20):
        a = 2 * math.pi * j / 20
        h = pc.cyl(f"h{j}", 0.012, 0.04, (0, 0, -0.02), 16, 0.0); _rot([h], "y", 90); _rot([h], "z", math.degrees(a)); _move([h], (r * math.cos(a), r * math.sin(a), H - 0.08)); _cut(c, h)
    P["shell"].append(c)
    P["metal"].append(pc.lathe("tray", [(0, 0), (r + 0.006, 0), (r + 0.006, 0.026), (r - 0.0065, 0.026), (r - 0.0065, 0.006), (0, 0.006)], 96))
    return P


# ================================================================== LIGHTING
def pendant_fin_ring(Dm=0.70, n=24, drop=0.8):
    """Pendant: a ring of n thin radial gloss fins around an opal LED ring, hung on three cables."""
    P = {"shell": [], "glass": [], "metal": []}
    R = Dm / 2
    P["glass"].append(_ring("led", R * 0.70, 0.010, 0.06, 128, 12))
    for k in range(n):
        a = 2 * math.pi * k / n
        f = pc.box(f"f{k}", (R * 0.42, 0.004, 0.12), (R * 0.74, 0, 0.06), 0.001); _rot([f], "z", math.degrees(a)); P["shell"].append(f)
    P["shell"].append(_ring("rim", R * 0.53, 0.006, 0.06, 96, 10))
    top = 0.12 + drop
    for j in range(3):
        a = 2 * math.pi * j / 3
        P["metal"].append(_cable(f"c{j}", R * 0.53 * math.cos(a), R * 0.53 * math.sin(a), 0.066, top - 0.02, 0.0012))
    P["metal"].append(pc.cyl("canopy", 0.10, 0.02, (0, 0, top - 0.02), 64, 0.003))
    return _ground(P)


def floor_lamp_arch_led(W=0.60, H=1.70):
    """Floor lamp: a tall gloss arch of rounded section with an opal LED strip along its inner face,
    standing on two small polished feet."""
    P = {"shell": [], "glass": [], "metal": []}
    t = 0.05
    arch = sbox(-W / 2, 0.02, W / 2, H - W / 2).union(Point(0, H - W / 2).buffer(W / 2, quad_segs=48))
    inner = sbox(-W / 2 + t, 0.0, W / 2 - t, H - W / 2).union(Point(0, H - W / 2).buffer(W / 2 - t, quad_segs=48))
    band = arch.difference(inner)
    a = pc.extrude("arch", _soft(band, 0.008), 0.05, "XZ", -0.025, 0.004)
    mid = inner.buffer(t / 2 + 0.008).difference(inner.buffer(t / 2 - 0.008)).intersection(sbox(-W, 0.10, W, H))
    _cut(a, pc.extrude("chan", mid.buffer(0.003), 0.02, "XZ", -0.03, 0.0))
    P["shell"].append(a)
    P["glass"].append(pc.extrude("led", mid, 0.004, "XZ", -0.0215))
    P["glass"].append(pc.extrude("led2", inner.buffer(0.004).difference(inner.buffer(-0.002)).intersection(sbox(-W, 0.10, W, H)), 0.012, "XZ", -0.006))
    P["metal"].append(pc.box("plate", (W + 0.06, 0.26, 0.02), (0, 0, 0.01), 0.004))
    return P


def table_lamp_perforated_dome(H=0.38):
    """Table lamp: a gloss dome perforated with graded round holes over an opal LED core, on a
    polished disc base."""
    P = {"shell": [], "glass": [], "metal": []}
    R = 0.15; zc = H - R
    d = pc.lathe("dome", [(R - 0.004, zc)] + [((R) * math.cos(a), zc + R * math.sin(a)) for a in np.linspace(0, math.pi / 2 - 0.02, 16)] +
                 [((R - 0.004) * math.cos(a), zc + (R - 0.004) * math.sin(a)) for a in np.linspace(math.pi / 2 - 0.02, 0, 16)], 96)
    for i, el in enumerate(np.linspace(0.25, 1.15, 5)):
        m = int(18 * math.cos(el))
        for j in range(m):
            az = 2 * math.pi * (j + 0.5 * (i % 2)) / m
            h = pc.cyl(f"h{i}{j}", 0.006 + 0.0015 * i, 0.03, (0, 0, -0.015), 12, 0.0)
            _rot([h], "y", 90 - math.degrees(el)); _rot([h], "z", math.degrees(az))
            _move([h], (R * math.cos(el) * math.cos(az), R * math.cos(el) * math.sin(az), zc + R * math.sin(el))); _cut(d, h)
    P["shell"].append(d)
    P["glass"].append(pc.sphere("core", 0.06, (0, 0, zc + 0.02), 32))
    P["metal"].append(pc.cyl("stem", 0.015, zc - 0.02, (0, 0, 0.016), 24, 0.0))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.12, 0), (0.122, 0.006), (0.118, 0.016), (0, 0.016)], 64))
    return P


# ================================================================== BATHROOM
def wc_floor_blob(W=0.38, D=0.58, H=0.40):
    """Back-to-wall WC: a seamless gloss ceramic pan with soft organic sides that sweep into its
    base, and a slim soft-close seat."""
    P = {"ceramic": [], "seat": []}
    pl = _oval(W, D, 0, 0.0).union(_rrect(W * 0.86, D * 0.40, 0.08, 0, D * 0.30)).intersection(sbox(-W, -D / 2, W, D / 2))
    o = _ext("pan", _soft(pl, 0.03), 0.0, H - 0.02, 0.05)
    _cut(o, _ext("bowl", _oval(W * 0.62, D * 0.58, 0, -0.06), H - 0.20, H + 0.05, 0.08)); P["ceramic"].append(o)
    seat = _oval(W - 0.01, D * 0.80, 0, -0.06).difference(_oval(W * 0.60, D * 0.52, 0, -0.06))
    P["seat"].append(_ext("seat", seat, H - 0.021, H, 0.006))
    P["seat"].append(_ext("lid0", _rrect(W * 0.6, 0.06, 0.02, 0, D / 2 - 0.08), H - 0.021, H + 0.006, 0.004))
    return P


def bath_blob_freestanding(W=1.70, D=0.85, H=0.58, seed=13):
    """Freestanding bathtub: an organic-plan seamless gloss shell with a thin rim and a soft
    asymmetric profile, on a recessed plinth."""
    P = {"ceramic": [], "base": []}
    pl = _blob(W, D, amp=0.04, seed=seed)
    o = _ext("tub", pl, 0.05, H, 0.03)
    _cut(o, _ext("in", pl.buffer(-0.045), 0.13, H + 0.05, 0.08))
    P["ceramic"].append(o)
    P["base"].append(_ext("plinth", pl.buffer(-0.12), 0.0, 0.052, 0.003))
    return P


# ================================================================== DECOR
def vase_blob_pair(H=0.36, seed=17):
    """Vases: a pair of soft organic gloss vessels of different heights, each with a small round
    mouth."""
    P = {"ceramic": []}
    for k, (h, x, s) in enumerate([(H, -0.07, seed), (H * 0.66, 0.09, seed + 1)]):
        rng = np.random.default_rng(s); a = rng.uniform(0.8, 1.2)
        prof = [(0, 0)] + [(0.05 + 0.055 * math.sin(math.pi * u) * a + 0.01 * math.sin(3 * math.pi * u), u * h) for u in np.linspace(0.02, 0.93, 20)] + [(0.022, h), (0.018, h), (0.018, h - 0.03), (0, h - 0.03)]
        o = pc.lathe(f"v{k}", prof, 64); _move([o], (x, 0, 0)); P["ceramic"].append(o)
    return P


def mirror_blob_led(W=0.70, H=0.95, seed=19):
    """Wall mirror: an organic-outline mirror with an LED glow behind its edge; underside at z = 0."""
    P = {"glass": [], "light": [], "shell": []}
    pl = affinity.translate(_blob(W, H, amp=0.06, seed=seed), 0, H / 2)
    P["glass"].append(pc.extrude("mirror", pl, 0.006, "XZ", -0.012))
    P["shell"].append(pc.extrude("back", pl.buffer(-0.04), 0.018, "XZ", 0.0, 0.003))
    P["light"].append(pc.extrude("glow", pl.buffer(-0.045).difference(pl.buffer(-0.06)), 0.004, "XZ", 0.011))
    return _ground(P)


def rug_blob_contour(W=2.00, D=1.40, seed=23):
    """Organic rug: a soft blob-outline rug with two inset contour rings in second tones."""
    o = _blob(W, D, amp=0.06, seed=seed)
    r1 = o.buffer(-0.14).difference(o.buffer(-0.18))
    r2 = o.buffer(-0.34).difference(o.buffer(-0.37))
    return _quad(_rug(o, [("accent", r1, True), ("accent2", r2, True)]), W, D)
