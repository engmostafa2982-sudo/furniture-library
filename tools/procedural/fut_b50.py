"""Batch 50: futuristic, second set. Pods, rounded cells, LED reveals, glowing rings.
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts


# ================================================================== LIVING
def sofa_arc_pods(R=1.60, n=3, D=0.85, H=0.74, seat_h=0.42):
    """Curved sectional: n upholstered pod modules set on an arc, each a soft seat with its own
    rounded back segment, on a shared recessed gloss plinth."""
    P = {"fabric": [], "base": []}
    span = math.radians(26) * n; a0 = -span / 2; da = span / n
    ri, ro = R - D / 2, R + D / 2
    ann = Point(0, R).buffer(ro, quad_segs=96).difference(Point(0, R).buffer(ri, quad_segs=96))
    for k in range(n):
        a1, a2 = a0 + k * da + 0.004, a0 + (k + 1) * da - 0.004
        wedge = Polygon([(0, R)] + [(0 + 3 * R * math.sin(a), R - 3 * R * math.cos(a)) for a in np.linspace(a1, a2, 12)])
        seg = _soft(ann.intersection(wedge), 0.06)
        P["fabric"].append(_ext(f"seat{k}", seg, 0.08, seat_h, 0.03))
        back = Point(0, R).buffer(ri + 0.22, quad_segs=96).difference(Point(0, R).buffer(ri, quad_segs=96)).intersection(wedge)
        P["fabric"].append(_ext(f"back{k}", _soft(back, 0.05), seat_h - 0.002, H, 0.028))
    plin = Point(0, R).buffer(ro - 0.14, quad_segs=96).difference(Point(0, R).buffer(ri + 0.14, quad_segs=96)).intersection(
        Polygon([(0, R)] + [(3 * R * math.sin(a), R - 3 * R * math.cos(a)) for a in np.linspace(a0 + 0.05, a0 + span - 0.05, 24)]))
    P["base"].append(_ext("plinth", _soft(plin, 0.03), 0.0, 0.082, 0.003))
    return P


def chaise_wave(W=0.62, L=1.60, H=0.80):
    """Chaise longue: a single moulded gloss wave rising from foot to head on a chrome blade base,
    with a thin upholstered pad following the curve."""
    P = {"shell": [], "fabric": [], "metal": []}
    ys = np.linspace(-L / 2 + 0.03, L / 2 - 0.03, 40); u = (ys - ys[0]) / (ys[-1] - ys[0])
    zs = 0.30 + 0.10 * np.sin(math.pi * u * 0.9) * (1 - u) + (H - 0.34) * u ** 2.4
    pts = list(zip(ys, zs))
    P["shell"].append(pc.extrude("wave", _band(pts, 0.016), W, "YZ", 0.0, 0.006))
    pad = [(y, z + 0.016 + 0.018) for y, z in pts[3:-2]]
    P["fabric"].append(pc.extrude("pad", _band(pad, 0.018), W - 0.06, "YZ", 0.0, 0.012))
    for y in (-L * 0.22, L * 0.22):
        zt = float(np.interp(y, ys, zs)) - 0.012
        bl = _rrect(0.36, zt + 0.02, 0.05, y, zt / 2 - 0.01).intersection(sbox(-L, 0, L, zt))
        P["metal"].append(pc.extrude(f"blade{y:.2f}", bl, 0.02, "YZ", 0.0, 0.0))
    return P


def coffee_lens_glass(W=1.10, D=0.70, H=0.36):
    """Coffee table: a lens-shaped clear glass top on three polished hoop legs."""
    P = {"glass": [], "metal": []}
    lens = Point(0, -0.55 * D).buffer(1.05 * D).intersection(Point(0, 0.55 * D).buffer(1.05 * D))
    lens = affinity.scale(lens, W / (lens.bounds[2] - lens.bounds[0]), D / (lens.bounds[3] - lens.bounds[1]))
    P["glass"].append(_ext("top", lens, H - 0.012, H, 0.002))
    for k, (x, y) in enumerate([(-W * 0.26, 0.0), (W * 0.18, -D * 0.12), (W * 0.18, D * 0.12)]):
        hp = _rrect(0.16, H - 0.030, 0.07, 0, 0.009 + (H - 0.030) / 2)
        o = _loop(f"hoop{k}", hp, 0.008, "XZ", 0.0, 12)
        _rot([o], "z", 90 if k == 0 else 25 * (1 if y > 0 else -1)); _move([o], (x, y, 0)); P["metal"].append(o)
    return P


def coffee_monolith_led(W=1.20, D=0.70, H=0.32):
    """Coffee table: a soft-cornered gloss block that floats on a recessed base lit by a hidden LED
    line."""
    P = {"shell": [], "base": [], "light": []}
    P["shell"].append(_ext("block", _rrect(W, D, 0.16), 0.06, H, 0.02))
    P["base"].append(_ext("base", _rrect(W - 0.20, D - 0.20, 0.10), 0.0, 0.062, 0.003))
    P["light"].append(_ext("led", _rrect(W - 0.22, D - 0.22, 0.10).difference(_rrect(W - 0.26, D - 0.26, 0.09)), 0.0, 0.004, 0.0))
    return P


def console_wave_wall(W=1.20, D=0.32, H=0.82):
    """Wall console: a moulded gloss C-curve, top shelf flowing down the wall and back out as a
    lower shelf, fixed to the wall only."""
    P = {"shell": []}
    pts = _smooth_pts([(-D / 2, H), (D / 2 - 0.02, H), (D / 2 - 0.02, H - 0.20), (D / 2 - 0.02, 0.38), (D / 2 - 0.02, 0.30), (-D / 2 + 0.06, 0.30)], 3)
    P["shell"].append(pc.extrude("c", _band(pts, 0.012), W, "YZ", 0.0, 0.005))
    return P


def bookcase_rounded_cells(W=1.20, D=0.35, H=1.80, cols=3, rows=5):
    """Bookcase: one thick gloss panel pierced by a grid of soft-cornered cells, with a back panel."""
    P = {"shell": [], "back": []}
    t = 0.03; cw = (W - (cols + 1) * t) / cols; ch = (H - (rows + 1) * t) / rows
    holes = [_rrect(cw, ch, 0.06, -W / 2 + t + cw / 2 + c * (cw + t), t + ch / 2 + r * (ch + t)) for c in range(cols) for r in range(rows)]
    pan = _rrect(W, H, 0.10, 0, H / 2)
    for h in holes: pan = pan.difference(h)
    P["shell"].append(pc.extrude("grid", pan, D - 0.012, "XZ", -0.006, 0.004))
    P["back"].append(pc.extrude("back", _rrect(W - 0.02, H - 0.02, 0.09, 0, H / 2), 0.012, "XZ", D / 2 - 0.006, 0.0))
    return P


# ================================================================== BEDROOM
def bed_round_platform(Dm=2.40, mat=2.10, H=0.90):
    """Round bed: a gloss disc platform on a recessed plinth with LED glow, a curved low headboard
    on the back half and a round mattress with a round duvet and two pillows."""
    P = {"shell": [], "base": [], "light": [], "fabric": [], "bedding": [], "cushion": []}
    R = Dm / 2; zp = 0.10; zt = 0.32
    P["base"].append(pc.cyl("plinth", R - 0.25, zp + 0.002, (0, 0, 0), 96, 0.003))
    P["light"].append(_ext("led", Point(0, 0).buffer(R - 0.27, quad_segs=48).difference(Point(0, 0).buffer(R - 0.30, quad_segs=48)), 0.0, 0.004, 0.0))
    P["shell"].append(pc.lathe("deck", [(0, zp), (R - 0.02, zp), (R, zp + 0.02), (R, zt - 0.02), (R - 0.02, zt), (0, zt)], 128))
    hb = Point(0, 0).buffer(R, quad_segs=96).difference(Point(0, 0).buffer(R - 0.12, quad_segs=96)).intersection(sbox(-R, 0.25, R, R))
    P["fabric"].append(_ext("head", _soft(hb, 0.04), zt - 0.01, H, 0.04))
    r = mat / 2
    P["bedding"].append(pc.lathe("mattress", [(0, zt), (r - 0.05, zt), (r, zt + 0.05), (r, zt + 0.20), (r - 0.05, zt + 0.25), (0, zt + 0.25)], 96))
    duv = pc.lathe("duvet", [(0, zt + 0.24), (r + 0.02, zt + 0.24), (r + 0.04, zt + 0.25), (r + 0.03, zt + 0.29), (r - 0.04, zt + 0.31), (0, zt + 0.31)], 96)
    _cut(duv, pc.box("fold", (2 * r + 0.2, r, 0.2), (0, r * 0.55 + r / 2 - 0.1, zt + 0.30), 0.0))
    P["bedding"].append(duv)
    for s in (-1, 1):
        p, _ = pc.soft_box(f"pil{s}", (0.55, 0.36, 0.14), (s * 0.31, r * 0.52, zt + 0.25 + 0.07), 0.05, 10, 0.025, 0.0, welts=False)
        P["cushion"].append(p)
    return P


def kids_bed_pod(mw=0.90, ml=2.00, H=1.30):
    """Children's capsule bed: a gloss pod with high rounded sides and a soft hood over the head
    end, a wide side opening, low to the floor, with a mattress and pillow."""
    P = {"shell": [], "bedding": [], "cushion": [], "light": []}
    Wt, Lt = mw + 0.12, ml + 0.10
    P["shell"].append(_ext("tray", _rrect(Wt, Lt, 0.20), 0.04, 0.30, 0.02))
    P["shell"].append(_ext("foot", _rrect(Wt - 0.20, Lt - 0.30, 0.12), 0.0, 0.042, 0.003))
    hood = _rrect(Wt, 2 * (H - 0.28), 0.40, 0, 0.28).intersection(sbox(-Wt, 0.28, Wt, H)).difference(_rrect(Wt - 0.10, 2 * (H - 0.36), 0.34, 0, 0.28))
    for y in (Lt / 2 - 0.03, ):
        P["shell"].append(pc.extrude("hood", hood, 0.06, "XZ", y, 0.01))
    side = _rrect(Lt * 0.62, 0.40, 0.18, Lt / 2 - Lt * 0.31, 0.30 + 0.10)
    P["shell"].append(pc.extrude("side", side, 0.05, "YZ", Wt / 2 - 0.025, 0.01))
    P["light"].append(pc.extrude("led", _rrect(Wt - 0.16, 0.014, 0.006, 0, H - 0.12), 0.006, "XZ", Lt / 2 - 0.063, 0.0))
    m, _ = pc.soft_box("mattress", (mw - 0.02, ml - 0.02, 0.16), (0, 0, 0.30 + 0.08), 0.04, 10, 0.02, 0.0, welts=False)
    P["bedding"].append(m)
    d, _ = pc.soft_box("duvet", (mw + 0.02, ml * 0.62, 0.05), (0, -ml * 0.18, 0.46 + 0.02), 0.02, 10, 0.012, 0.0, welts=False)
    P["bedding"].append(d)
    p, _ = pc.soft_box("pil", (mw - 0.20, 0.36, 0.12), (0, ml / 2 - 0.26, 0.46 + 0.06), 0.05, 10, 0.02, 0.0, welts=False)
    P["cushion"].append(p)
    return P


def wardrobe_led_reveal(W=1.80, D=0.60, H=2.40, n=3):
    """Wardrobe: tall gloss push-open doors separated by vertical LED reveal lines, a recessed
    plinth and a flush top."""
    P = {"body": [], "door": [], "light": [], "base": []}
    zb = 0.08; dw = (W - 0.02) / n
    P["body"].append(pc.box("carcass", (W, D - 0.025, H - zb), (0, 0.0125, zb + (H - zb) / 2), 0.004))
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.09, zb), (0, 0.03, zb / 2), 0.002))
    for k in range(n):
        x = -W / 2 + 0.01 + dw * (k + 0.5)
        P["door"].append(pc.box(f"d{k}", (dw - 0.012, 0.022, H - zb - 0.01), (x, -D / 2 + 0.011, zb + 0.005 + (H - zb - 0.01) / 2), 0.003))
        if k: P["light"].append(pc.box(f"l{k}", (0.006, 0.006, H - zb - 0.10), (-W / 2 + 0.01 + dw * k, -D / 2 + 0.016, zb + (H - zb) / 2), 0.0))
    return P


# ================================================================== OFFICE
def office_chair_shell(W=0.62, D=0.60, H=0.92, seat_h=0.46):
    """Task chair: a one-piece moulded gloss shell with a soft seat pad on a chrome gas column and a
    five-star chrome base with castors."""
    P = {"shell": [], "fabric": [], "metal": []}
    for k in range(5):
        a = 2 * math.pi * k / 5 + math.pi / 2; L = 0.31
        P["metal"].append(pc.tube(f"arm{k}", [(0.03 * math.cos(a), 0.03 * math.sin(a), 0.085), (L * math.cos(a), L * math.sin(a), 0.07)], [0.016, 0.012], 16))
        P["metal"].append(pc.sphere(f"cst{k}", 0.025, ((L - 0.01) * math.cos(a), (L - 0.01) * math.sin(a), 0.025), 24))
        P["metal"].append(pc.cyl(f"st{k}", 0.006, 0.026, ((L - 0.01) * math.cos(a), (L - 0.01) * math.sin(a), 0.045), 12, 0.0))
    P["metal"].append(pc.cyl("hub", 0.045, 0.05, (0, 0, 0.06), 32, 0.004))
    P["metal"].append(pc.cyl("gas", 0.025, seat_h - 0.11 - 0.10, (0, 0, 0.11), 32, 0.0))
    P["metal"].append(pc.box("mech", (0.22, 0.20, 0.03), (0, 0, seat_h - 0.10 + 0.015 - 0.03), 0.004))
    zs = seat_h - 0.07
    pts = _smooth_pts([(-D / 2 + 0.03, zs + 0.01), (-D / 2 + 0.08, zs), (D / 2 - 0.16, zs), (D / 2 - 0.06, zs + 0.10), (D / 2 - 0.02, H - 0.01)], 3)
    P["shell"].append(pc.extrude("shell", _band(pts, 0.011), W - 0.08, "YZ", 0.0, 0.005))
    c, _ = pc.soft_box("pad", (W - 0.14, D - 0.26, 0.05), (0, -0.07, zs + 0.011 + 0.025), 0.02, 8, 0.01, 0.0, False)
    P["fabric"].append(c)
    return P


def desk_wall_floating_led(W=1.40, D=0.55, H=0.75):
    """Wall desk: a thick soft-cornered gloss slab cantilevered from the wall with a slim drawer and
    an LED line glowing under its front edge."""
    P = {"shell": [], "light": []}
    t = 0.10
    b = _ext("slab", _rrect(W, D, 0.08), H - t, H, 0.01)
    _cut(b, pc.box("grip", (W * 0.4, 0.03, 0.012), (0, -D / 2 + 0.008, H - t + 0.03), 0.0))
    P["shell"].append(b)
    P["light"].append(pc.box("led", (W - 0.20, 0.012, 0.004), (0, -D / 2 + 0.05, H - t - 0.001), 0.0))
    return P


# ================================================================== LIGHTING
def ceiling_halo_ring(Dm=0.80, H=0.08):
    """Ceiling light: a wide LED halo ring held a few centimetres below the ceiling on three slim
    rods; z = 0 at its underside."""
    P = {"glass": [], "metal": []}
    R = Dm / 2
    P["metal"].append(_ring("ring", R, 0.016, 0.026, 160, 16))
    P["glass"].append(_ring("led", R, 0.010, 0.0105, 160, 12))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.cyl(f"rod{k}", 0.003, H - 0.03, (R * math.cos(a), R * math.sin(a), 0.03), 10, 0.0))
    P["metal"].append(pc.cyl("plate", 0.06, 0.012, (0, 0, H - 0.012), 48, 0.003))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"arm{k}", [(0.05 * math.cos(a), 0.05 * math.sin(a), H - 0.006), (R * math.cos(a), R * math.sin(a), H - 0.006)], [0.003] * 2, 8))
    return P


def pendant_disc_float(Dm=0.60, drop=1.0):
    """Pendant: a thin gloss disc with an opal LED face beneath, hung level on three fine cables."""
    P = {"shell": [], "glass": [], "metal": []}
    R = Dm / 2
    P["shell"].append(pc.lathe("disc", [(0, 0.012), (R - 0.008, 0.012), (R, 0.018), (R - 0.004, 0.03), (0, 0.032)], 128))
    P["glass"].append(pc.cyl("face", R - 0.03, 0.0125, (0, 0, 0.0), 96, 0.002))
    top = 0.03 + drop
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        ca, sa = math.cos(a), math.sin(a)
        P["metal"].append(pc.tube(f"c{k}", [((R - 0.04) * ca, (R - 0.04) * sa, 0.031), (0.045 * ca, 0.045 * sa, top - 0.021)], [0.0015, 0.0015], 8))
    P["metal"].append(pc.cyl("canopy", 0.065, 0.02, (0, 0, top - 0.02), 64, 0.003))  # small ceiling canopy; cables converge to it
    return P


def floor_lamp_blade(H=1.60):
    """Floor lamp: a slim vertical gloss blade on a round base, its front edge an opal LED line."""
    P = {"shell": [], "glass": [], "metal": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (0.15, 0), (0.155, 0.007), (0.15, 0.022), (0, 0.022)], 64))
    bl = _rrect(0.09, H - 0.02, 0.04, 0, 0.022 + (H - 0.02) / 2 - 0.001)
    P["shell"].append(pc.extrude("blade", bl, 0.022, "YZ", 0.0, 0.004))
    P["glass"].append(pc.extrude("led", _rrect(0.012, H - 0.20, 0.003, -0.046, 0.12 + (H - 0.20) / 2), 0.008, "YZ", 0.0, 0.0))
    return P


def table_lamp_halo_arc(H=0.42):
    """Table lamp: an opal LED ring standing on edge, broken at the bottom where it rises from a
    polished round base."""
    P = {"glass": [], "metal": []}
    R = (H - 0.03) / 2; zc = 0.03 + R
    n = 120; gap = math.radians(40)
    pts = [(R * math.sin(a), 0.0, zc - R * math.cos(a)) for a in np.linspace(gap / 2, 2 * math.pi - gap / 2, n)]
    P["glass"].append(pc.tube("arc", pts, [0.012] * n, 14))
    a = gap / 2
    for s in (-1, 1):
        x0 = s * R * math.sin(a); z0 = zc - R * math.cos(a)
        P["metal"].append(pc.tube(f"st{s}", [(x0, 0, z0), (x0 * 0.5, 0, 0.02)], [0.008, 0.008], 12))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.09, 0), (0.092, 0.006), (0.085, 0.022), (0, 0.022)], 64))
    return P


def mirror_round_led_rim(Dm=0.80):
    """Wall mirror: a round mirror with an opal LED rim set in a slim chrome bezel; underside at
    z = 0."""
    P = {"glass": [], "light": [], "metal": []}
    R = Dm / 2; c = Point(0, R).buffer(R, quad_segs=96)
    P["metal"].append(pc.extrude("bezel", c.difference(c.buffer(-0.012)), 0.03, "XZ", 0.0))
    P["light"].append(pc.extrude("rim", c.buffer(-0.012).difference(c.buffer(-0.032)), 0.006, "XZ", -0.01))
    P["glass"].append(pc.extrude("mirror", c.buffer(-0.0325), 0.006, "XZ", -0.01))
    P["metal"].append(pc.extrude("back", c.buffer(-0.012), 0.012, "XZ", 0.006))
    return P


# ================================================================== DECOR
def art_lightbox_orbit(W=0.90, H=0.90):
    """Wall art: a gloss panel with an off-centre recessed circle lit from within and a thin
    orbit line in relief; underside at z = 0."""
    P = {"panel": [], "light": [], "metal": []}
    pan = _rrect(W, H, 0.04, 0, H / 2)
    cx, cz, r = -W * 0.12, H * 0.56, min(W, H) * 0.22
    P["panel"].append(pc.extrude("panel", pan.difference(Point(cx, cz).buffer(r, quad_segs=64)), 0.035, "XZ", 0.0, 0.004))
    P["light"].append(pc.extrude("disc", Point(cx, cz).buffer(r, quad_segs=64), 0.01, "XZ", 0.0125))
    orb = affinity.rotate(_oval(W * 0.78, H * 0.36, cx * 0.2, cz), -18, origin=(cx * 0.2, cz))
    line = orb.buffer(0.004).difference(orb.buffer(-0.004)).difference(Point(cx, cz).buffer(r + 0.01, quad_segs=64)).intersection(pan.buffer(-0.04))
    P["metal"].append(pc.extrude("orbit", line, 0.006, "XZ", -0.0205))
    return P


def planter_pod_tripod(H=0.75, Dm=0.40):
    """Planter: a gloss egg-shaped pod on a chrome tripod, open at the top."""
    P = {"pot": [], "metal": []}
    r = Dm / 2; h = 0.42 * H / 0.75; z0 = H - h
    prof = [(0, z0), (r * 0.5, z0 + 0.01), (r * 0.9, z0 + h * 0.25), (r, z0 + h * 0.55), (r * 0.92, z0 + h * 0.88), (r * 0.82, z0 + h),
            (r * 0.78, z0 + h), (r * 0.86, z0 + h * 0.86), (r * 0.94, z0 + h * 0.55), (r * 0.84, z0 + h * 0.25), (r * 0.44, z0 + 0.03), (0, z0 + 0.03)]
    P["pot"].append(pc.lathe("pod", prof, 96))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"lg{k}", [(r * 0.95 * math.cos(a), r * 0.95 * math.sin(a), 0.006), (r * 0.62 * math.cos(a), r * 0.62 * math.sin(a), z0 + h * 0.18)], [0.007] * 2, 12))
    P["metal"].append(_ring("band", r * 0.66, 0.006, z0 + h * 0.15, 96, 10))
    return P


def rug_orbit_lines(W=2.00, L=3.00):
    """Rug: a plain field crossed by three thin elliptical orbit lines in a second tone."""
    o = _rrect(W, L, 0.06)
    regs = []
    for k, (a, b, ang) in enumerate([(0.85, 0.42, 20), (0.62, 0.30, -25), (0.40, 0.18, 70)]):
        e = affinity.rotate(_oval(W * a * 2, L * b * 2), ang, origin=(0, 0))
        regs.append(("accent", e.buffer(0.018).difference(e.buffer(-0.018)).intersection(o.buffer(-0.08)), True))
    return _quad(_rug(o, regs), W, L)


# ================================================================== BATHROOM
def basin_bubble_vessel(Dm=0.42, H=0.15):
    """Countertop basin: a gloss bubble-form vessel cut by a flat rim, sitting on a counter;
    z = 0 at its underside."""
    P = {"ceramic": []}
    r = Dm / 2
    prof = [(0, 0), (r * 0.45, 0), (r * 0.85, H * 0.25), (r, H * 0.62), (r * 0.97, H), (r * 0.90, H), (r * 0.92, H * 0.62),
            (r * 0.78, H * 0.28), (r * 0.40, 0.012), (0, 0.012)]
    P["ceramic"].append(pc.lathe("bowl", prof, 96))
    return P


def dining_chair_cantilever_shell(W=0.50, D=0.56, H=0.80, seat_h=0.46):
    """Dining chair: a moulded gloss shell on a cantilevered chrome tube frame that runs back
    along the floor and up under the seat."""
    P = {"shell": [], "metal": []}
    zs = seat_h - 0.012
    pts = _smooth_pts([(-D / 2 + 0.02, zs - 0.02), (-D / 2 + 0.06, zs), (D / 2 - 0.14, zs - 0.005), (D / 2 - 0.05, zs + 0.06), (D / 2 - 0.02, H - 0.01)], 3)
    P["shell"].append(pc.extrude("shell", _band(pts, 0.009), W - 0.02, "YZ", 0.0, 0.004))
    for s in (-1, 1):
        x = s * (W / 2 - 0.06)
        path = _smooth_pts([(x, D / 2 - 0.10, seat_h - 0.03), (x, -D / 2 + 0.08, seat_h - 0.03), (x, -D / 2 + 0.03, seat_h - 0.20),
                            (x, -D / 2 + 0.05, 0.012), (x, D / 2 - 0.04, 0.012)], 3)
        P["metal"].append(pc.tube(f"fr{s}", path, [0.010] * len(path), 14))
    P["metal"].append(pc.tube("x", [(-(W / 2 - 0.06), D / 2 - 0.04, 0.012), (W / 2 - 0.06, D / 2 - 0.04, 0.012)], [0.010] * 2, 14))
    P["metal"].append(pc.tube("xs", [(-(W / 2 - 0.06), D / 2 - 0.12, seat_h - 0.03), (W / 2 - 0.06, D / 2 - 0.12, seat_h - 0.03)], [0.008] * 2, 12))
    return P
