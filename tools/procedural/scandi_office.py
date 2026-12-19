"""Procedural Scandinavian home-office pieces (batch 13). Every function returns {slot: [objects]}
in metres, Z up, front -Y (chairs and desks: user side at -Y; wall pieces: wall at +Y; ceiling
pieces: ceiling at the top). build_item.py assigns materials and normalises. Designs are original
to this library; sizes follow home-office furniture sold in Saudi Arabia (desk height 740-750 mm,
seat height 440-500 mm, sit-stand range 650-1250 mm)."""
import bpy, bmesh, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _sq_leg, _knob, _pillow
from entrance import _turned
from warm_living import _soft, _ext, _sector, _pill
from kids import _rr2, _panel_xz
from dining_office import _caster


# ================================================================ helpers
def _cylw(*a, **k):
    """pc.cyl with its location baked into the mesh (origin at the world origin), so a later
    rotation / location acts about the world origin like every other part here."""
    o = pc.cyl(*a, **k); pc.apply_tf(o); return o


def _rr(W, D, r, cx=0.0, cy=0.0):
    """Rounded rectangle in plan."""
    r = min(r, W / 2 - 1e-4, D / 2 - 1e-4)
    return sbox(cx - W / 2 + r, cy - D / 2 + r, cx + W / 2 - r, cy + D / 2 - r).buffer(r, quad_segs=10)


def _slab(name, W, D, t, z0, r=0.01, cx=0.0, cy=0.0, bevel=0.002):
    return _ext(name, _rr(W, D, r, cx, cy), z0, z0 + t, bevel)


def _rleg(name, top, bot, r_top=0.022, r_bot=0.015, ring=24):
    """Round tapered (splayed) leg from a top point to a floor point."""
    return pc.tube(name, [bot, top], [r_bot, r_top], ring=ring)


def _plate(name, W, H, t, R, y_back, z0, tilt=0.0, y_pivot=None):
    """Curved plate (backrest / crest rail): arc of radius R in plan, concave towards -Y,
    rear face at y_back, from z0 to z0 + H; optionally leaned back by `tilt` degrees about
    the X axis through (y_pivot, z0)."""
    half = W / 2 / R
    sec = _sector(R, R + t, math.pi / 2 - half, math.pi / 2 + half, 64, 0.0, y_back - R - t)
    o = _ext(name, sec, z0, z0 + H, 0.0015)
    if tilt:
        yp = y_back if y_pivot is None else y_pivot
        o.location = (0, -yp, -z0); pc.apply_tf(o)
        o.rotation_euler = (math.radians(-tilt), 0, 0); pc.apply_tf(o)
        o.location = (0, yp, z0); pc.apply_tf(o)
    return o


def _rot_x(o, deg, y, z):
    """Rotate an object about the X axis through (y, z)."""
    o.location = (0, -y, -z); pc.apply_tf(o)
    o.rotation_euler = (math.radians(deg), 0, 0); pc.apply_tf(o)
    o.location = (0, y, z); pc.apply_tf(o)
    return o


def _finger_front(name, W, H, t, x, y_front, z0, notch_r=0.022, notch_x=0.0, top=True):
    """Handle-less drawer / door front with a half-round finger notch in its top (or side) edge."""
    sh = sbox(-W / 2, 0, W / 2, H)
    if top: sh = sh.difference(Point(notch_x, H).buffer(notch_r, quad_segs=12))
    else: sh = sh.difference(Point(notch_x, 0.0).buffer(notch_r, quad_segs=12))
    o = pc.extrude(name, sh, t, "XZ", 0.0, bevel=0.0015)
    o.location = (x, y_front + t / 2, z0); pc.apply_tf(o)
    return o


def _helix(name, p0, p1, r, turns, wire=0.0012):
    """Tension spring: helix of radius r wound along the segment p0 -> p1."""
    p0, p1 = np.array(p0, float), np.array(p1, float)
    ax = p1 - p0; L = np.linalg.norm(ax); ax /= L
    ref = np.array((0, 0, 1.0)) if abs(ax[2]) < 0.9 else np.array((1.0, 0, 0))
    u = np.cross(ax, ref); u /= np.linalg.norm(u); v = np.cross(ax, u)
    n = int(turns * 16)
    pts = [tuple(p0 + ax * L * k / n + r * (u * math.cos(2 * math.pi * turns * k / n) + v * math.sin(2 * math.pi * turns * k / n))) for k in range(n + 1)]
    return pc.tube(name, pts, [wire] * len(pts), ring=6)


def _grid_shell(name, fn, nu, nv, thick):
    """Surface from fn(u, v) -> (x, y, z) on u in [-1, 1], v in [0, 1], solidified."""
    verts = [fn(-1 + 2 * i / nu, j / nv) for j in range(nv + 1) for i in range(nu + 1)]
    faces = [(j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i) for j in range(nv) for i in range(nu)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = pc.link(name, me)
    s = o.modifiers.new("sol", "SOLIDIFY"); s.thickness = thick; s.offset = 0.0
    b = o.modifiers.new("bev", "BEVEL"); b.width = thick * 0.35; b.segments = 2; b.limit_method = "ANGLE"
    pc.apply_mods(o)
    for p in o.data.polygons: p.use_smooth = True
    return o


def _cone_shade(name, r_bot, r_top, h, z0, t=0.0015, segs=64):
    """Open conical metal shade (spun), rim at z0, top at z0 + h, with a rolled lip."""
    prof = [(r_top, z0 + h), (r_bot, z0), (r_bot + t, z0 - 0.001), (r_bot + t, z0 + 0.002), (r_top + t, z0 + h + t), (r_top, z0 + h)]
    out = [(r_bot - 0.0005, z0)] + [(r_bot + (r_top - r_bot) * k / 12, z0 + h * k / 12) for k in range(13)]
    inn = [(r - t, z) for r, z in out[::-1]]
    return pc.lathe(name, out + [(r_top, z0 + h + t)] + inn + [(r_bot - 0.0005, z0)], segs=segs, smooth_angle=60)


def _bulb(name, x, y, z, r=0.03):
    return pc.sphere(name, r, (x, y, z), 24, (1, 1, 1.2))


def _canopy(name, z_top, r=0.055, h=0.025):
    return pc.lathe(name, [(0, z_top - h), (r * 0.8, z_top - h), (r, z_top - h * 0.3), (r, z_top), (0, z_top)], segs=48)


def _books(P, slot_a, slot_b, x0, x1, y, z0, seed=13, lean_last=False):
    """A row of cloth-bound books between x0 and x1 (spines facing -Y), page edges in `paper`."""
    rng = np.random.default_rng(seed)
    x = x0
    k = 0
    while True:
        t = rng.uniform(0.018, 0.035); h = rng.uniform(0.20, 0.26); d = rng.uniform(0.14, 0.17)
        if x + t > x1: break
        slot = slot_a if k % 3 != 1 else slot_b
        P[slot].append(pc.box(f"bk{k}", (t, d, h), (x + t / 2, y, z0 + h / 2), 0.0015))
        P["paper"].append(pc.box(f"pg{k}", (t - 0.004, d - 0.004, h - 0.006), (x + t / 2, y + 0.0025, z0 + h / 2), 0.0))
        x += t + 0.0005; k += 1


# ================================================================ DESKS
def desk_scandi(W=1.40, D=0.70, H=0.75, top_t=0.025, apron=0.075):
    """Writing desk: white-oiled oak top with softened corners, slim apron with one wide
    handle-less drawer (finger notch), four round tapered legs splayed 4 degrees."""
    P = {"top": [], "body": [], "drawer": [], "legs": []}
    zt = H - top_t
    P["top"].append(_slab("top", W, D, top_t, zt, 0.012))
    za = zt - apron; ix, iy = W / 2 - 0.07, D / 2 - 0.07
    for sy in (-1, 1):
        if sy == -1:
            for sx in (-1, 1):
                P["body"].append(pc.box(f"apf{sx}", (ix - 0.32, 0.02, apron), (sx * (ix + 0.28) / 2, -iy + 0.01, za + apron / 2), 0.001))
        else:
            P["body"].append(pc.box("apb", (2 * ix - 0.04, 0.02, apron), (0, iy - 0.01, za + apron / 2), 0.001))
    for sx in (-1, 1):
        P["body"].append(pc.box(f"aps{sx}", (0.02, 2 * iy - 0.044, apron), (sx * (ix - 0.01), 0, za + apron / 2), 0.001))
    P["body"].append(pc.box("drawer_box", (0.58, 2 * iy - 0.06, 0.012), (0, 0.0, za + 0.008), 0.0))
    P["drawer"].append(_finger_front("drawer", 0.596, apron - 0.006, 0.02, 0, -iy, za + 0.003, 0.02, 0.0, top=False))
    sp = math.tan(math.radians(4))
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = sx * (ix - 0.025), sy * (iy - 0.025)
            P["legs"].append(_rleg(f"leg{sx}{sy}", (tx, ty, zt), (tx + sx * sp * zt, ty + sy * sp * zt * 0.6, 0.0), 0.022, 0.015))
    return P


def desk_sit_stand(W=1.60, D=0.80, H=0.72, top_t=0.025):
    """Electric sit-stand desk shown at seated height: oak-veneer top on a white powder-coated
    twin-motor frame (three-stage columns, flat feet with glides), memory control pad and a
    cable tray."""
    P = {"top": [], "metal": [], "trim": []}
    zt = H - top_t
    P["top"].append(_slab("top", W, D, top_t, zt, 0.03))
    xs = W / 2 - 0.20
    for sx in (-1, 1):
        x = sx * xs
        P["metal"].append(pc.box(f"foot{sx}", (0.07, D - 0.10, 0.035), (x, 0, 0.03), 0.012, 3))
        for sy in (-1, 1):
            P["trim"].append(_cylw(f"glide{sx}{sy}", 0.016, 0.012, (x, sy * (D / 2 - 0.08), 0.0), 24, 0.002))
        for k, (w, d, z0, z1) in enumerate(((0.090, 0.070, 0.045, 0.30), (0.080, 0.060, 0.30, 0.50), (0.070, 0.050, 0.50, zt - 0.03))):
            P["metal"].append(pc.box(f"col{sx}{k}", (w, d, z1 - z0), (x, 0.02, (z0 + z1) / 2), 0.004, 2))
        P["metal"].append(pc.box(f"arm{sx}", (0.06, D - 0.12, 0.03), (x, 0, zt - 0.015), 0.004))
    P["metal"].append(pc.box("beam", (2 * xs, 0.05, 0.03), (0, 0.06, zt - 0.015), 0.004))
    ct = pc.extrude("tray_end", Polygon([(0, 0), (0.12, 0), (0.12, 0.10), (0.116, 0.10), (0.116, 0.004), (0.004, 0.004), (0.004, 0.10), (0, 0.10)]), 0.90, "YZ", 0.0, 0.0)
    ct.location = (0, D / 2 - 0.20, zt - 0.11); pc.apply_tf(ct); P["metal"].append(ct)
    P["trim"].append(pc.box("pad", (0.13, 0.05, 0.018), (W / 2 - 0.25, -D / 2 + 0.03, zt - 0.009), 0.004, 2))
    for k in range(4):
        P["metal"].append(pc.box(f"btn{k}", (0.016, 0.006, 0.008), (W / 2 - 0.295 + k * 0.03, -D / 2 + 0.0045, zt - 0.009), 0.001))
    return P


def desk_l_shape(W=1.60, L=1.50, D=0.70, H=0.75, top_t=0.025):
    """Corner (L) desk: oak-veneer L top (main run along the back wall, return on the right),
    white lacquered panel ends, a round oak leg at the inside corner, modesty panel."""
    P = {"top": [], "body": [], "legs": []}
    zt = H - top_t
    yb = L / 2
    main = sbox(-W / 2, yb - D, W / 2, yb)
    ret = sbox(W / 2 - 0.60, -L / 2, W / 2, yb)
    shape = _soft(unary_union([main, ret]), 0.012)
    P["top"].append(_ext("top", shape, zt, H, 0.002))
    t = 0.025
    P["body"].append(pc.box("end_l", (t, D - 0.04, zt), (-W / 2 + 0.03, yb - D / 2, zt / 2), 0.002))
    P["body"].append(pc.box("end_r", (0.56, t, zt), (W / 2 - 0.30, -L / 2 + 0.03, zt / 2), 0.002))
    P["body"].append(pc.box("modesty", (W - 0.62, 0.018, 0.40), (-0.31 + 0.0, yb - 0.05, zt - 0.22), 0.002))
    P["body"].append(pc.box("modesty_r", (0.018, L - D - 0.02, 0.40), (W / 2 - 0.05, -L / 2 + (L - D) / 2 + 0.03, zt - 0.22), 0.002))
    cx, cy = W / 2 - 0.60 + 0.05, yb - D + 0.05
    P["legs"].append(_rleg("leg", (cx, cy, zt), (cx, cy, 0.0), 0.028, 0.022))
    return P


def desk_trestle(W=1.50, D=0.75, H=0.75, top_t=0.03):
    """Trestle desk: solid oak top on two A-frame oak trestles with a lower cross bar, tied by
    a slim black steel stretcher."""
    P = {"top": [], "legs": [], "metal": []}
    zt = H - top_t
    P["top"].append(_slab("top", W, D, top_t, zt, 0.006))
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.22)
        P["legs"].append(pc.box(f"rail{sx}", (0.045, D - 0.08, 0.05), (x, 0, zt - 0.025), 0.002))
        for sy in (-1, 1):
            a = math.atan2(0.18, zt - 0.05)
            leg = pc.box(f"leg{sx}{sy}", (0.04, 0.045, (zt - 0.05) / math.cos(a)), (0, 0, 0), 0.002)
            leg.rotation_euler = (sy * a, 0, 0); pc.apply_tf(leg)
            leg.location = (x, sy * 0.21, (zt - 0.05) / 2); pc.apply_tf(leg)
            P["legs"].append(leg)
        P["legs"].append(pc.box(f"bar{sx}", (0.03, D - 0.30, 0.035), (x, 0, 0.26), 0.002))
    P["metal"].append(_cylw("tie", 0.008, W - 0.44 - 0.04, (0, 0, 0), 16, 0.0))
    P["metal"][-1].rotation_euler = (0, math.radians(90), 0); pc.apply_tf(P["metal"][-1])
    P["metal"][-1].location = (-(W - 0.48) / 2, 0.0, 0.26); pc.apply_tf(P["metal"][-1])
    return P


def desk_wall_fold(W=0.80, H=0.75, D=0.20, flap=0.45, hinge_z=0.30, t=0.018):
    """Wall-mounted fold-down desk shown open: oak-veneer cabinet with pigeonholes and a shelf,
    drop-front writing flap on two steel stays, small cupboard below. Wall at +Y."""
    P = {"body": [], "panel": [], "metal": []}
    yb = D / 2
    P["body"].append(pc.box("back", (W, 0.008, H), (0, yb - 0.004, H / 2), 0.0))
    for sx in (-1, 1):
        P["body"].append(pc.box(f"side{sx}", (t, D, H), (sx * (W / 2 - t / 2), 0, H / 2), 0.0015))
    for z in (t / 2, hinge_z - t / 2, H - t / 2):
        P["body"].append(pc.box(f"h{z:.3f}", (W - 2 * t, D - 0.008, t), (0, -0.004, z), 0.0015))
    P["body"].append(pc.box("shelf", (W - 2 * t, D - 0.04, 0.012), (0, -0.016, hinge_z + 0.22), 0.001))
    for k in range(3):
        x = -W / 2 + t + (W - 2 * t) * (k + 1) / 4
        P["body"].append(pc.box(f"div{k}", (0.010, D - 0.04, 0.20), (x, -0.016, hinge_z + 0.22 + 0.006 + 0.10), 0.001))
    P["body"].append(_finger_front("door", W - 0.004, hinge_z - 0.004, t, 0, -D / 2 - t, 0.002, 0.02, 0.0))
    P["panel"].append(pc.box("flap", (W - 0.004, flap, t), (0, -D / 2 - flap / 2, hinge_z - t / 2), 0.0015))
    for sx in (-1, 1):
        x = sx * (W / 2 - t - 0.012)
        p0 = (x, -D / 2 + 0.02, hinge_z + 0.20); p1 = (x, -D / 2 - flap * 0.6, hinge_z + 0.002)
        P["metal"].append(pc.tube(f"stay{sx}", [p0, ((p0[0]), (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2 + 0.01), p1], [0.004] * 3, 8))
    return P


def secretary_desk(W=0.90, D=0.55, H=1.25, desk_h=0.75, hutch_d=0.25):
    """Writing desk with a hutch: oak top and tapered legs, one handle-less drawer, white
    lacquered hutch with pigeonholes, two small drawers and a top shelf."""
    P = {"top": [], "body": [], "drawer": [], "legs": []}
    zt = desk_h - 0.022
    P["top"].append(_slab("top", W, D, 0.022, zt, 0.006))
    P["body"].append(pc.box("apron", (W - 0.08, D - 0.08, 0.08), (0, 0, zt - 0.04), 0.002))
    P["drawer"].append(_finger_front("drawer", W * 0.55, 0.07, 0.018, 0, -D / 2 + 0.04 - 0.018, zt - 0.075, 0.02, 0.0, top=False))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), zt - 0.0, 0.036, 0.024))
    yb = D / 2; t = 0.016; hz0 = desk_h; hh = H - desk_h
    yc = yb - hutch_d / 2
    P["body"].append(pc.box("h_back", (W, 0.008, hh), (0, yb - 0.004, hz0 + hh / 2), 0.0))
    for sx in (-1, 1):
        P["body"].append(pc.box(f"h_side{sx}", (t, hutch_d, hh - t), (sx * (W / 2 - t / 2), yc, hz0 + (hh - t) / 2), 0.001))
    P["body"].append(pc.box("h_top", (W, hutch_d + 0.01, t), (0, yc - 0.005, H - t / 2), 0.001))
    P["body"].append(pc.box("h_mid", (W - 2 * t, hutch_d - 0.008, t), (0, yc - 0.004, hz0 + 0.12), 0.001))
    for x in (-W / 6, W / 6):
        P["body"].append(pc.box(f"h_div{x:.2f}", (t, hutch_d - 0.008, hh - 0.12 - t), (x, yc - 0.004, hz0 + 0.12 + (hh - 0.12) / 2), 0.001))
    P["body"].append(pc.box("h_shelf", (W - 2 * t, hutch_d - 0.02, 0.012), (0, yc - 0.01, hz0 + 0.30), 0.001))
    for sx in (-1, 1):
        P["drawer"].append(_finger_front(f"hdr{sx}", W / 2 - t - 0.012, 0.10, 0.016, sx * W / 4, yb - hutch_d - 0.016, hz0 + 0.01, 0.016, 0.0, top=True))
    return P


# ================================================================ SEATING
def chair_shell_oak(W=0.52, D=0.53, H=0.80, seat_h=0.46):
    """Desk / side chair: fully upholstered moulded shell (seat flowing into a low curved back
    with slight wings) on four splayed solid-oak legs with a black steel mounting plate."""
    P = {"seat": [], "legs": [], "metal": []}
    hs = seat_h
    def fn(u, v):
        if v < 0.5:
            s = v / 0.5
            y = -D / 2 + 0.03 + s * (D * 0.72)
            z = hs + 0.012 * math.sin(math.pi * s) * 0 - 0.01 * (1 - s) + 0.03 * u ** 4
            w = W * (0.46 - 0.02 * s)
        else:
            s = (v - 0.5) / 0.5
            a = s * math.pi / 2 * 0.92
            y = -D / 2 + 0.03 + D * 0.72 + 0.11 * math.sin(a) - 0.10 * u ** 2 * s
            z = hs + 0.11 * (1 - math.cos(a)) + (H - hs - 0.11) * s ** 1.2 + 0.03 * u ** 4 * (1 - s)
            w = W * (0.44 + 0.06 * s)
        return (u * w, y, z)
    P["seat"].append(_grid_shell("shell", fn, 40, 48, 0.022))
    P["metal"].append(pc.box("plate", (0.30, 0.28, 0.012), (0, 0.0, hs - 0.02), 0.002))
    sp = 0.06
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = sx * 0.13, sy * 0.12
            P["legs"].append(_rleg(f"leg{sx}{sy}", (tx, ty, hs - 0.026), (tx + sx * sp, ty + sy * sp, 0.0), 0.017, 0.012))
    return P


def task_chair_oak(W=0.62, H=0.96, seat_h=0.47):
    """Swivel task chair: five-star white aluminium base on twin-wheel castors, gas lift,
    synchro mechanism, oak-veneer seat shell with an upholstered pad and a curved oak-veneer
    backrest with an upholstered lumbar pad on a steel spine."""
    P = {"seat": [], "wood": [], "metal": [], "trim": []}
    R = W / 2 - 0.02
    for k in range(5):
        a = 2 * math.pi * k / 5 + math.pi / 2
        x, y = R * math.cos(a), R * math.sin(a)
        P["metal"].append(pc.tube(f"arm{k}", [(0, 0, 0.11), (x * 0.5, y * 0.5, 0.095), (x, y, 0.075)], [0.022, 0.017, 0.014], 12))
        P["trim"] += _caster(f"c{k}", x, y, 0.025)
    P["metal"].append(_cylw("hub", 0.035, 0.06, (0, 0, 0.07), 32, 0.004))
    P["trim"].append(_cylw("gas", 0.025, 0.17, (0, 0, 0.13), 32, 0.002))
    P["metal"].append(_cylw("gas_top", 0.016, seat_h - 0.30 - 0.06, (0, 0, 0.30), 24, 0.001))
    P["trim"].append(pc.box("mech", (0.22, 0.26, 0.05), (0, 0.0, seat_h - 0.085), 0.008, 3))
    P["trim"].append(pc.box("lever", (0.12, 0.012, 0.012), (0.14, -0.06, seat_h - 0.08), 0.004))
    shell = _slab("seat_shell", 0.50, 0.48, 0.014, seat_h - 0.06, 0.08)
    P["wood"].append(shell)
    pad, _ = pc.soft_box("seat_pad", (0.48, 0.46, 0.05), (0, 0, seat_h - 0.02), bevel=0.02, cuts=10, crown=0.01, side=0.004, welts=False)
    P["seat"].append(pad)
    yb = 0.22
    P["metal"].append(pc.tube("spine", [(0, 0.05, seat_h - 0.08), (0, 0.20, seat_h - 0.06), (0, 0.30, seat_h + 0.10), (0, 0.335, H - 0.24)], [0.012, 0.014, 0.014, 0.012], 12))
    back = _plate("back", 0.46, 0.44, 0.012, 0.42, yb + 0.06, H - 0.46, tilt=12)
    P["wood"].append(back)
    lum, _ = pc.soft_box("lumbar", (0.42, 0.30, 0.04), (0, 0, 0), bevel=0.016, cuts=8, crown=0.008, side=0.003, welts=False)
    lum.rotation_euler = (math.radians(90 - 12), 0, 0); lum.location = (0, 0.28, H - 0.27); pc.apply_tf(lum)
    P["seat"].append(lum)
    return P


def chair_spindle(W=0.50, D=0.50, H=0.82, seat_h=0.45):
    """Spindle-back desk chair in solid oak: dished seat, four splayed round legs with H
    stretchers, seven turned spindles into a curved crest rail."""
    P = {"wood": []}
    ts = 0.035
    seat = _ext("seat", _soft(Polygon([(-W / 2, -D / 2 + 0.02), (W / 2, -D / 2 + 0.02), (W / 2 - 0.03, D / 2), (-W / 2 + 0.03, D / 2)]), 0.06), seat_h - ts, seat_h, 0.006)
    co = np.array([v.co[:] for v in seat.data.vertices])
    top = co[:, 2] > seat_h - 0.001
    dish = 0.012 * (1 - np.clip((co[:, 0] / (W / 2)) ** 2 + ((co[:, 1] + 0.03) / (D / 2)) ** 2, 0, 1))
    co[top, 2] -= dish[top]
    seat.data.vertices.foreach_set("co", co.ravel()); seat.data.update()
    P["wood"].append(seat)
    sp = 0.055
    feet = {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = sx * (W / 2 - 0.07), sy * (D / 2 - 0.08)
            fx, fy = tx + sx * sp, ty + sy * sp
            feet[(sx, sy)] = ((tx, ty), (fx, fy))
            P["wood"].append(_rleg(f"leg{sx}{sy}", (tx, ty, seat_h - ts + 0.005), (fx, fy, 0.0), 0.019, 0.014))
    zs = 0.20; f = zs / (seat_h - ts)
    def at(sx, sy):
        (tx, ty), (fx, fy) = feet[(sx, sy)]
        return (fx + (tx - fx) * f, fy + (ty - fy) * f, zs)
    for sx in (-1, 1):
        P["wood"].append(pc.tube(f"str{sx}", [at(sx, -1), at(sx, 1)], [0.011, 0.011], 12))
    a, b = at(-1, -1), at(-1, 1); c, d = at(1, -1), at(1, 1)
    P["wood"].append(pc.tube("strx", [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, zs), ((c[0] + d[0]) / 2, (c[1] + d[1]) / 2, zs)], [0.010, 0.010], 12))
    yb = D / 2 - 0.02; Rr = 0.40
    crest = _plate("crest", W - 0.02, 0.07, 0.026, Rr, yb + 0.05, H - 0.07)
    P["wood"].append(crest)
    n = 7; half = (W - 0.12) / 2 / Rr
    for k in range(n):
        ang = math.pi / 2 - half + 2 * half * k / (n - 1)
        xt = Rr * math.cos(ang) * 1.0; yt = (yb + 0.05 - Rr - 0.026) + (Rr + 0.013) * math.sin(ang)
        xb = xt * 0.85; ybt = yb - 0.045 + (yt - (yb + 0.05 - 0.013)) * 0.6
        P["wood"].append(pc.tube(f"sp{k}", [(xb, ybt, seat_h - 0.005), (xt, yt, H - 0.06)], [0.0085, 0.0065], 10))
    return P


def lounge_reading(W=0.74, D=0.80, H=0.78, seat_h=0.40):
    """Reading lounge chair: solid-oak frame with flat arms and a reclined back frame, loose
    seat and back cushions in woven fabric."""
    P = {"legs": [], "frame": [], "fabric": []}
    lx = W / 2 - 0.035
    for sx in (-1, 1):
        x = sx * lx
        P["legs"].append(_sq_leg(f"fl{sx}", x, -D / 2 + 0.05, 0.56, 0.042, 0.032))
        bl = pc.box(f"bl{sx}", (0.042, 0.042, 0.60), (0, 0, 0.30), 0.003)
        _rot_x(bl, -14, 0.0, 0.0); bl.location = (x, D / 2 - 0.12, 0.0); pc.apply_tf(bl)
        P["legs"].append(bl)
        P["frame"].append(pc.box(f"arm{sx}", (0.065, 0.80, 0.028), (x, 0.02, 0.575), 0.006, 3))
        P["frame"].append(pc.box(f"srail{sx}", (0.03, D - 0.16, 0.07), (x, 0.0, seat_h - 0.16), 0.003))
    for y in (-D / 2 + 0.06, D / 2 - 0.14):
        P["frame"].append(pc.box(f"xrail{y:.2f}", (2 * lx - 0.04, 0.03, 0.07), (0, y, seat_h - 0.16), 0.003))
    for k, z in enumerate((0.36, 0.62)):
        r_ = pc.box(f"brail{k}", (2 * lx - 0.04, 0.026, 0.06), (0, 0, z), 0.003)
        P["frame"].append(_place_on_back(r_, D, z))
    sc, ws = pc.soft_box("seat", (2 * lx - 0.07, D - 0.20, 0.12), (0, -0.04, seat_h - 0.06), bevel=0.035, cuts=10, crown=0.012, side=0.006, welts=True)
    P["fabric"] += [sc] + ws
    bc, wb = pc.soft_box("back", (2 * lx - 0.08, 0.42, 0.11), (0, 0, 0), bevel=0.035, cuts=10, crown=0.012, side=0.006, welts=True)
    for o in [bc] + wb:
        o.rotation_euler = (math.radians(90 - 14), 0, 0); o.location = (0, 0.37, 0.61); pc.apply_tf(o)
    P["fabric"] += [bc] + wb
    return P


def _place_on_back(o, D, z):
    """Back rail between the reclined back legs at height z."""
    y = D / 2 - 0.12 + math.tan(math.radians(14)) * z
    o.location = (0, y, 0); pc.apply_tf(o)
    return o


def footstool_oak(W=0.55, D=0.42, H=0.40):
    """Footstool to match the reading chair: oak frame and legs, loose welted cushion."""
    P = {"legs": [], "frame": [], "fabric": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_sq_leg(f"l{sx}{sy}", sx * (W / 2 - 0.03), sy * (D / 2 - 0.03), H - 0.10, 0.036, 0.028))
    for sx in (-1, 1):
        P["frame"].append(pc.box(f"rs{sx}", (0.025, D - 0.06, 0.06), (sx * (W / 2 - 0.03), 0, H - 0.13), 0.002))
    for sy in (-1, 1):
        P["frame"].append(pc.box(f"rf{sy}", (W - 0.06, 0.025, 0.06), (0, sy * (D / 2 - 0.03), H - 0.13), 0.002))
    P["frame"].append(pc.box("deck", (W - 0.05, D - 0.05, 0.012), (0, 0, H - 0.106), 0.0))
    c, ws = pc.soft_box("cushion", (W - 0.01, D - 0.01, 0.10), (0, 0, H - 0.05), bevel=0.03, cuts=10, crown=0.01, side=0.005, welts=True)
    P["fabric"] += [c] + ws
    return P


# ================================================================ STORAGE
def pedestal_mobile(W=0.42, D=0.55, H=0.60):
    """Mobile pedestal: white lacquered carcass, oak top, two box drawers and a file drawer
    with finger notches, four soft castors."""
    P = {"body": [], "drawer": [], "top": [], "metal": []}
    zc = 0.055; zt = H - 0.018
    P["body"].append(pc.box("case", (W, D - 0.02, zt - zc), (0, 0.01, (zt + zc) / 2), 0.002))
    P["top"].append(_slab("top", W + 0.006, D + 0.004, 0.018, zt, 0.004))
    hs = (0.12, 0.12, zt - zc - 0.26 - 0.008)
    z = zt - 0.004
    for k, h in enumerate(hs):
        z -= h
        P["drawer"].append(_finger_front(f"dr{k}", W - 0.006, h - 0.004, 0.018, 0, -D / 2 - 0.008, z, 0.022))
        z -= 0.004
    P["body"].append(pc.box("base", (W - 0.02, D - 0.04, 0.012), (0, 0.0, zc - 0.006), 0.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_cylw(f"w{sx}{sy}", 0.022, 0.03, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), 0.0), 24, 0.004))
            P["metal"].append(_cylw(f"h{sx}{sy}", 0.012, 0.025, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), 0.03), 16, 0.002))
    return P


def bookcase_slatted(W=1.00, D=0.35, H=1.90, low=0.48):
    """Bookcase: oak posts with vertical-slat sides, five oak shelves, a closed bottom section
    with two white lacquered doors and oak knobs."""
    P = {"wood": [], "door": [], "handle": []}
    p = 0.036
    for sx in (-1, 1):
        x = sx * (W / 2 - p / 2)
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"post{sx}{sy}", (p, p, H), (x, sy * (D / 2 - p / 2), H / 2), 0.002))
        n = 4
        for k in range(n):
            y = -D / 2 + p + (D - 2 * p) * (k + 0.5) / n
            P["wood"].append(pc.box(f"slat{sx}{k}", (0.012, 0.034, H - 0.16), (x, y, 0.08 + (H - 0.16) / 2), 0.001))
    zs = [0.07, low, low + 0.33, low + 0.66, low + 0.99, H - 0.02]
    for k, z in enumerate(zs):
        P["wood"].append(pc.box(f"sh{k}", (W - 2 * p + 0.004, D - 0.004, 0.022), (0, 0, z), 0.0015))
    P["wood"].append(pc.box("back_low", (W - 2 * p, 0.008, low - 0.07), (0, D / 2 - 0.01, (low + 0.07) / 2), 0.0))
    dw = (W - 2 * p - 0.006) / 2
    for sx in (-1, 1):
        P["door"].append(pc.box(f"door{sx}", (dw, 0.018, low - 0.07 - 0.016), (sx * (dw / 2 + 0.0015), -D / 2 + 0.006, (low + 0.07) / 2), 0.0015))
        P["handle"].append(_knob(f"knob{sx}", sx * 0.035, -D / 2 - 0.003, (low + 0.07) / 2 + 0.08, 0.014))
    return P


def credenza_slatted(W=1.60, D=0.42, H=0.70, leg_h=0.18):
    """Low credenza: white lacquered case, two sliding doors faced in vertical solid-oak
    slats, one open bay, on an oak base frame with four tapered legs."""
    P = {"body": [], "door": [], "legs": []}
    zc = leg_h
    P["body"].append(pc.box("case", (W, D, H - zc), (0, 0, zc + (H - zc) / 2), 0.003))
    cut = pc.box("bay", (W / 3 - 0.04, D - 0.03, H - zc - 0.05), (W / 2 - W / 6, -0.02, zc + (H - zc) / 2), 0.0)
    m = P["body"][0].modifiers.new("b", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"
    pc.apply_mods(P["body"][0]); bpy.data.objects.remove(cut)
    P["body"].append(pc.box("bay_shelf", (W / 3 - 0.04, D - 0.04, 0.016), (W / 2 - W / 6, -0.02, zc + (H - zc) / 2), 0.001))
    dw = (2 * W / 3 - 0.03) / 2
    for k, x0 in enumerate((-W / 2 + 0.015, -W / 2 + 0.015 + dw)):
        y = -D / 2 - 0.009 - k * 0.012
        P["door"].append(pc.box(f"dback{k}", (dw, 0.008, H - zc - 0.03), (x0 + dw / 2, y + 0.004, zc + (H - zc) / 2), 0.0))
        n = int(dw / 0.026)
        for j in range(n):
            P["door"].append(pc.box(f"sl{k}_{j}", (0.020, 0.012, H - zc - 0.03), (x0 + (j + 0.5) * dw / n, y - 0.006, zc + (H - zc) / 2), 0.0018, 2))
    P["legs"].append(pc.box("frame_f", (W - 0.10, 0.03, 0.05), (0, -D / 2 + 0.05, zc - 0.025), 0.002))
    P["legs"].append(pc.box("frame_b", (W - 0.10, 0.03, 0.05), (0, D / 2 - 0.05, zc - 0.025), 0.002))
    for sx in (-1, 1):
        P["legs"].append(pc.box(f"frame_s{sx}", (0.03, D - 0.10, 0.05), (sx * (W / 2 - 0.05), 0, zc - 0.025), 0.002))
        for sy in (-1, 1):
            P["legs"].append(_rleg(f"leg{sx}{sy}", (sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), zc - 0.01), (sx * (W / 2 - 0.045), sy * (D / 2 - 0.05), 0.0), 0.022, 0.016))
    return P


def cabinet_tall(W=0.80, D=0.42, H=1.80, leg_h=0.14):
    """Tall storage cabinet: white lacquered case on an oak base with tapered legs, two oak
    doors with a shared half-round finger pull, four shelves inside (not modelled)."""
    P = {"body": [], "door": [], "legs": []}
    P["body"].append(pc.box("case", (W, D - 0.02, H - leg_h), (0, 0.01, leg_h + (H - leg_h) / 2), 0.003))
    dw = W / 2 - 0.003
    for sx in (-1, 1):
        sh = sbox(-dw / 2, 0, dw / 2, H - leg_h - 0.006).difference(Point(-sx * dw / 2, 0.95 - leg_h).buffer(0.024, quad_segs=12))
        d = pc.extrude(f"door{sx}", sh, 0.019, "XZ", 0.0, bevel=0.0015)
        d.location = (sx * (dw / 2 + 0.0015), -D / 2 + 0.02 - 0.0095, leg_h + 0.003); pc.apply_tf(d)
        P["door"].append(d)
    P["legs"].append(pc.box("base", (W - 0.04, D - 0.06, 0.04), (0, 0.01, leg_h - 0.02), 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), leg_h - 0.03, 0.036, 0.026))
    return P


def shelving_rail(W=0.80, H=1.80, D=0.28):
    """Wall-rail shelving: two white steel slotted uprights with brackets, four oak shelves and
    a small oak cabinet with a drop door. Wall at +Y; uprights screwed to the wall."""
    P = {"metal": [], "wood": []}
    yb = D / 2
    xs = W / 2 - 0.12
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"up{sx}", (0.022, 0.012, H), (sx * xs, yb - 0.006, H / 2), 0.001))
        for k in range(int(H / 0.05)):
            P["metal"].append(pc.box(f"slot{sx}{k}", (0.006, 0.002, 0.03), (sx * xs, yb - 0.0125, 0.03 + k * 0.05), 0.0))
    for k, z in enumerate((0.30, 0.70, 1.10, 1.70)):
        d = D if k != 1 else D + 0.04
        P["wood"].append(pc.box(f"sh{k}", (W, d, 0.022), (0, yb - d / 2 - 0.012, z), 0.0015))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"br{k}{sx}", (0.006, d - 0.03, 0.03), (sx * xs, yb - 0.012 - (d - 0.03) / 2, z - 0.026), 0.001))
    cz0, ch = 1.20, 0.36
    P["wood"].append(pc.box("cab", (W - 0.30, D - 0.02, ch), (0.0, yb - 0.012 - (D - 0.02) / 2, cz0 + ch / 2), 0.002))
    P["wood"].append(_finger_front("cab_door", W - 0.31, ch - 0.01, 0.016, 0, -D / 2 - 0.004, cz0 + 0.005, 0.02))
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"cbr{sx}", (0.006, D - 0.05, 0.03), (sx * xs, yb - 0.012 - (D - 0.05) / 2, cz0 - 0.015), 0.001))
    return P


def pegboard_wall(W=0.90, H=0.60, t=0.018, pitch=0.04):
    """Wall pegboard: birch-ply board with a 40 mm grid of 8 mm holes on 20 mm battens, two
    oak shelves on dowels and four oak pegs. Wall at +Y."""
    P = {"panel": [], "wood": []}
    holes = [Point(x, z).buffer(0.004, quad_segs=4) for x in np.arange(-W / 2 + pitch, W / 2 - pitch / 2, pitch) for z in np.arange(pitch, H - pitch / 2, pitch)]
    board = _rr2(-W / 2, 0, W / 2, H, 0.012).difference(unary_union(holes))
    yb = 0.02 + t / 2
    P["panel"].append(pc.extrude("board", board, t, "XZ", -0.0, bevel=0.001))
    P["panel"][-1].location = (0, 0.02 - t / 2 + 0.0, 0); pc.apply_tf(P["panel"][-1])
    for z in (0.08, H - 0.08):
        P["wood"].append(pc.box(f"batten{z:.2f}", (W - 0.10, 0.02, 0.03), (0, 0.03, z), 0.0))
    yf = 0.02 - t
    def peg_x(i): return -W / 2 + pitch * i
    for k, (i0, j, L) in enumerate(((3, 4, 8), (13, 9, 7))):
        x0 = peg_x(i0); zz = pitch * j
        P["wood"].append(pc.box(f"shelf{k}", (pitch * L + 0.02, 0.12, 0.016), (x0 + pitch * L / 2, yf - 0.06, zz + 0.012), 0.0015))
        for e in (0, L):
            d = _cylw(f"dw{k}{e}", 0.004, 0.13, (0, 0, 0), 12, 0.0); d.rotation_euler = (math.radians(90), 0, 0); pc.apply_tf(d)
            d.location = (x0 + pitch * e, 0.012, zz); pc.apply_tf(d); P["wood"].append(d)
    for k, (i, j) in enumerate(((2, 11), (5, 11), (18, 4), (20, 4))):
        g = pc.lathe(f"peg{k}", [(0, 0), (0.004, 0), (0.004, 0.03), (0.007, 0.034), (0.008, 0.07), (0.006, 0.076), (0, 0.077)], segs=16)
        g.rotation_euler = (math.radians(90), 0, 0); g.location = (peg_x(i), yf + 0.012, pitch * j); pc.apply_tf(g)
        P["wood"].append(g)
    return P


def builtin_desk_wall(W=2.40, H=2.40, D=0.60, desk_w=1.20, desk_h=0.75):
    """Built-in study wall: two full-height cupboards with white lacquered doors either side of
    an oak desk bay with two open oak shelves and an overhead cupboard; recessed plinth."""
    P = {"body": [], "door": [], "top": [], "handle": []}
    cw = (W - desk_w) / 2; pl = 0.08
    for sx in (-1, 1):
        xc = sx * (desk_w / 2 + cw / 2)
        P["body"].append(pc.box(f"case{sx}", (cw, D - 0.02, H - pl), (xc, 0.01, pl + (H - pl) / 2), 0.002))
        P["body"].append(pc.box(f"plinth{sx}", (cw - 0.02, D - 0.08, pl), (xc, 0.04, pl / 2), 0.0))
        for k in range(2):
            dw = cw / 2 - 0.003
            x = xc + (k - 0.5) * (dw + 0.003)
            sh = sbox(-dw / 2, 0, dw / 2, H - pl - 0.006).difference(Point((0.5 - k) * dw, 1.05 - pl).buffer(0.024, quad_segs=12))
            d = pc.extrude(f"door{sx}{k}", sh, 0.019, "XZ", 0.0, bevel=0.0015)
            d.location = (x, -D / 2 + 0.02 - 0.0095, pl + 0.003); pc.apply_tf(d); P["door"].append(d)
    yb = D / 2
    P["top"].append(pc.box("desk", (desk_w, D, 0.03), (0, 0, desk_h - 0.015), 0.0015))
    P["body"].append(pc.box("bay_back", (desk_w, 0.012, H - pl), (0, yb - 0.006, pl + (H - pl) / 2), 0.0))
    P["body"].append(pc.box("bay_plinth", (desk_w, D - 0.08, pl), (0, 0.04, pl / 2), 0.0))
    for k, z in enumerate((1.25, 1.60)):
        P["top"].append(pc.box(f"shelf{k}", (desk_w, 0.28, 0.025), (0, yb - 0.152, z), 0.0015))
    oz0 = 1.95
    P["body"].append(pc.box("over", (desk_w, 0.36, H - oz0), (0, yb - 0.18 - 0.006, oz0 + (H - oz0) / 2), 0.002))
    for k in range(2):
        dw = desk_w / 2 - 0.003
        sh = sbox(-dw / 2, 0, dw / 2, H - oz0 - 0.006).difference(Point((0.5 - k) * dw, 0.0).buffer(0.024, quad_segs=12))
        d = pc.extrude(f"odoor{k}", sh, 0.019, "XZ", 0.0, bevel=0.0015)
        d.location = ((k - 0.5) * (dw + 0.003), yb - 0.36 - 0.0095 - 0.006, oz0 + 0.003); pc.apply_tf(d); P["door"].append(d)
    P["handle"].append(pc.box("cable_grommet", (0.08, 0.04, 0.004), (desk_w / 2 - 0.12, yb - 0.06, desk_h + 0.001), 0.001))
    return P


# ================================================================ TABLES / TROLLEY
def side_table_tray(Dm=0.42, H=0.50):
    """Round side table: solid-oak tray top with a raised lip, three splayed legs, lower ring
    shelf."""
    P = {"top": [], "legs": []}
    R = Dm / 2
    P["top"].append(pc.lathe("tray", [(0, H - 0.022), (R, H - 0.022), (R, H + 0.006), (R - 0.012, H + 0.006), (R - 0.012, H - 0.004), (0, H - 0.004)], segs=96, smooth_angle=30))
    rs = R * 0.72
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        P["legs"].append(_rleg(f"leg{k}", (0.62 * R * math.cos(a), 0.62 * R * math.sin(a), H - 0.022), (0.86 * R * math.cos(a), 0.86 * R * math.sin(a), 0.0), 0.016, 0.012))
    P["top"].append(_cylw("shelf", rs, 0.016, (0, 0, 0.18), 96, 0.002))
    return P


def trolley_office(W=0.42, D=0.42, H=0.78):
    """Office trolley: three oak shelves with white steel rims on four steel tube uprights and
    soft castors; top tier with a raised rim."""
    P = {"wood": [], "metal": [], "trim": []}
    r = 0.009; lx, ly = W / 2 - 0.015, D / 2 - 0.015
    for k, z in enumerate((0.12, 0.42, H - 0.04)):
        P["wood"].append(pc.box(f"sh{k}", (W - 0.02, D - 0.02, 0.016), (0, 0, z), 0.0015))
        rim = sbox(-W / 2, -D / 2, W / 2, D / 2).difference(sbox(-W / 2 + 0.003, -D / 2 + 0.003, W / 2 - 0.003, D / 2 - 0.003))
        hh = 0.05 if k == 2 else 0.03
        P["metal"].append(_ext(f"rim{k}", rim, z - 0.012, z - 0.012 + hh, 0.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_cylw(f"post{sx}{sy}", r, H - 0.07 + 0.01, (sx * lx, sy * ly, 0.06), 20, 0.0))
            P["trim"] += _caster(f"c{sx}{sy}", sx * lx, sy * ly, 0.025)
    return P


# ================================================================ LIGHTING
def lamp_desk_pivot(base_d=0.16, H=0.48, reach=0.38):
    """Pivoting desk lamp: white-oiled oak base, white steel post and twin arms with tension
    springs and knuckle joints, conical white shade with an LED bulb."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    P["base"].append(_cylw("base", base_d / 2, 0.035, (0, 0, 0), 64, 0.004))
    P["metal"].append(_cylw("post", 0.012, 0.04, (0, 0, 0.035), 24, 0.001))
    j1 = np.array((0.0, 0.03, 0.09)); j2 = np.array((0.0, -0.10, 0.40)); j3 = np.array((0.0, -reach + 0.06, 0.38))
    P["metal"].append(_cylw("knuckle0", 0.016, 0.03, (0, 0.0, 0.065), 24, 0.002))
    for k, (a, b) in enumerate(((j1, j2), (j2, j3))):
        for dx in (-0.008, 0.008):
            P["metal"].append(pc.tube(f"arm{k}{dx}", [tuple(a + (dx, 0, 0)), tuple(b + (dx, 0, 0))], [0.0035, 0.0035], 8))
        m = (a + b) / 2
        P["metal"].append(_helix(f"spring{k}", tuple(a + (a - m) * -0.3 + (0, 0, 0.012)), tuple(m + (0, 0, 0.012)), 0.005, 18))
        kn = _cylw(f"knuckle{k + 1}", 0.012, 0.03, (0, 0, -0.015), 24, 0.002)
        kn.rotation_euler = (0, math.radians(90), 0); kn.location = tuple(b); pc.apply_tf(kn); P["metal"].append(kn)
    sh = _cone_shade("shade", 0.075, 0.035, 0.12, 0.0)
    sh.rotation_euler = (math.radians(-15), 0, 0); sh.location = (0, -reach, 0.27); pc.apply_tf(sh)
    P["shade"].append(sh)
    cap = _cylw("cap", 0.036, 0.03, (0, 0, 0), 32, 0.002)
    cap.rotation_euler = (math.radians(-15), 0, 0); cap.location = (0, -reach + 0.03, 0.385); pc.apply_tf(cap); P["shade"].append(cap)
    b = _bulb("bulb", 0, -reach + 0.005, 0.31, 0.022); P["bulb"].append(b)
    return P


def lamp_mushroom_opal(H=0.32, dome_d=0.30):
    """Table lamp: hand-blown opal glass mushroom dome on an opal stem, white-oiled oak foot."""
    P = {"base": [], "glass": [], "bulb": []}
    P["base"].append(_cylw("foot", 0.075, 0.03, (0, 0, 0), 64, 0.004))
    P["glass"].append(_cylw("stem", 0.03, H - 0.10 - 0.03, (0, 0, 0.03), 48, 0.003))
    R = dome_d / 2; z0 = H - 0.12
    prof = [(0.03, z0 + 0.01)] + [(R * math.sin(a), z0 + 0.12 * math.cos(a)) for a in np.linspace(0.05, math.pi / 2, 24)]
    prof += [(R + 0.002, z0 - 0.004), (R - 0.004, z0 - 0.002)] + [((R - 0.004) * math.sin(a), z0 + 0.116 * math.cos(a) - 0.004) for a in np.linspace(math.pi / 2, 0.05, 24)] + [(0.03, z0 + 0.006)]
    P["glass"].append(pc.lathe("dome", prof, segs=96, smooth_angle=50))
    P["bulb"].append(_bulb("bulb", 0, 0, z0 + 0.03, 0.03))
    return P


def pendant_plates(Dm=0.50, drop=0.80):
    """Pendant: three stacked spun-aluminium plates in white (diffuse glare-free light), held
    on three thin rods; white canopy and textile cable. Ceiling at the top."""
    P = {"metal": [], "trim": [], "bulb": []}
    Hc = drop
    z0 = 0.0
    plates = ((Dm / 2, 0.08, 0.00), (Dm * 0.38, 0.07, 0.085), (Dm * 0.22, 0.09, 0.17))
    for k, (R, h, dz) in enumerate(plates):
        sh = _cone_shade(f"plate{k}", R, R * 0.35 if k < 2 else 0.035, h, z0 + dz, 0.0015, 96)
        P["metal"].append(sh)
    for k in range(3):
        a = 2 * math.pi * k / 3
        x, y = 0.07 * math.cos(a), 0.07 * math.sin(a)
        P["metal"].append(_cylw(f"rod{k}", 0.0018, 0.25, (x, y, 0.0), 8, 0.0))
    P["bulb"].append(_bulb("bulb", 0, 0, 0.09, 0.035))
    top = 0.26
    P["trim"].append(_cylw("cable", 0.0025, Hc - top - 0.025, (0, 0, top), 12, 0.0))
    P["metal"].append(_canopy("canopy", Hc, 0.055, 0.025))
    return P


def pendant_oak_ribbon(Dm=0.40, H=0.36, drop=0.85, n=24, strip=0.032):
    """Pendant: oak-veneer ribbons bent over a globe form (24 strips with open gaps), white
    top and bottom collars, textile cable and canopy. Ceiling at the top."""
    P = {"wood": [], "metal": [], "trim": [], "bulb": []}
    R = Dm / 2
    zc = H / 2
    m = 28
    for k in range(n):
        th = 2 * math.pi * k / n
        verts, faces = [], []
        for j in range(m + 1):
            phi = -math.pi / 2 * 0.86 + math.pi * 0.86 * j / m
            r_ = R * math.cos(phi) * (1 + 0.06 * math.sin(phi)); z = zc + (H / 2) * math.sin(phi) / math.sin(math.pi / 2 * 0.86)
            w = strip * (0.25 + 0.75 * math.cos(phi)) / 2
            for s in (-1, 1):
                a = th + s * w / max(r_, 1e-3)
                verts.append((r_ * math.cos(a), r_ * math.sin(a), z))
        for j in range(m):
            faces.append((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2))
        me = bpy.data.meshes.new(f"rib{k}"); me.from_pydata(verts, [], faces); me.update()
        o = pc.link(f"rib{k}", me)
        s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = 0.0012; s.offset = 1.0
        pc.apply_mods(o)
        for p in o.data.polygons: p.use_smooth = True
        P["wood"].append(o)
    rt = R * math.cos(math.pi / 2 * 0.86) * 1.06
    P["metal"].append(_cylw("collar_t", rt + 0.004, 0.02, (0, 0, H - 0.012), 48, 0.002))
    P["metal"].append(_cylw("collar_b", rt + 0.004, 0.012, (0, 0, -0.004), 48, 0.002))
    P["bulb"].append(_bulb("bulb", 0, 0, zc, 0.035))
    P["trim"].append(_cylw("cable", 0.0025, drop - H - 0.02, (0, 0, H + 0.008), 12, 0.0))
    P["metal"].append(_canopy("canopy", drop, 0.055, 0.025))
    return P


def floor_lamp_tripod(H=1.50, shade_d=0.45, shade_h=0.30, foot_r=0.30):
    """Tripod floor lamp: three solid-oak legs from a black steel hub, linen drum shade."""
    P = {"legs": [], "metal": [], "shade": [], "bulb": []}
    zh = H - shade_h - 0.02
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        P["legs"].append(_rleg(f"leg{k}", (0.02 * math.cos(a), 0.02 * math.sin(a), zh - 0.02), (foot_r * math.cos(a), foot_r * math.sin(a), 0.0), 0.016, 0.012))
    P["metal"].append(_cylw("hub", 0.024, 0.06, (0, 0, zh - 0.06), 32, 0.003))
    P["metal"].append(_cylw("stem", 0.007, 0.10, (0, 0, zh), 16, 0.0))
    zs = H - shade_h
    R = shade_d / 2
    P["shade"].append(pc.lathe("drum", [(R, zs), (R, H), (R - 0.002, H), (R - 0.002, zs), (R, zs)], segs=128, smooth_angle=30))
    for z in (zs + 0.006, H - 0.006):
        P["metal"].append(pc.lathe(f"ring{z:.2f}", [(R - 0.002, z - 0.003), (R - 0.0045, z - 0.003), (R - 0.0045, z + 0.003), (R - 0.002, z + 0.003), (R - 0.002, z - 0.003)], segs=128))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"spoke{k}", [(0, 0, H - 0.08), ((R - 0.004) * math.cos(a), (R - 0.004) * math.sin(a), H - 0.006)], [0.0015, 0.0015], 6))
    P["metal"].append(_cylw("socket", 0.016, 0.06, (0, 0, zh + 0.10), 24, 0.001))
    P["bulb"].append(_bulb("bulb", 0, 0, zh + 0.20, 0.032))
    return P


def wall_swing_light(L=0.55, H=0.30):
    """Swing-arm wall lamp (reading / desk): round white wall plate, white steel arm with an
    oak grip, conical white shade aimed down. Shown with the arm swung straight out. Wall at +Y."""
    P = {"metal": [], "wood": [], "shade": [], "bulb": []}
    pl = _cylw("plate", 0.06, 0.018, (0, 0, -0.009), 48, 0.003)
    pl.rotation_euler = (math.radians(90), 0, 0); pl.location = (0, 0.0, 0.14); pc.apply_tf(pl); P["metal"].append(pl)
    P["metal"].append(_cylw("pivot", 0.012, 0.10, (0, -0.03, 0.09), 24, 0.002))
    P["metal"].append(pc.tube("arm", [(0, -0.03, 0.18), (0, -0.20, 0.18), (0, -L + 0.03, 0.18)], [0.006] * 3, 12))
    P["wood"].append(pc.tube("grip", [(0, -0.26, 0.18), (0, -0.36, 0.18)], [0.011, 0.011], 24))
    P["metal"].append(pc.tube("drop", [(0, -L + 0.03, 0.18), (0, -L + 0.005, 0.175), (0, -L, 0.15)], [0.006] * 3, 12))
    P["shade"].append(_cone_shade("shade", 0.08, 0.035, 0.13, 0.0))
    P["shade"][-1].location = (0, -L, 0.02); pc.apply_tf(P["shade"][-1])
    P["bulb"].append(_bulb("bulb", 0, -L, 0.06, 0.024))
    return P


def track_spots(L=1.50, n=3):
    """Ceiling track with three adjustable LED spotlights in white. Ceiling at the top."""
    P = {"metal": [], "glass": []}
    zt = 0.17
    P["metal"].append(pc.box("track", (L, 0.035, 0.035), (0, 0, zt - 0.0175), 0.002))
    for sx in (-1, 1):
        P["metal"].append(pc.box(f"end{sx}", (0.01, 0.036, 0.036), (sx * (L / 2 + 0.003), 0, zt - 0.0175), 0.002))
    for k in range(n):
        x = -L / 2 + L * (k + 0.5) / n
        P["metal"].append(pc.box(f"adapt{k}", (0.07, 0.028, 0.03), (x, 0, zt - 0.05), 0.004))
        P["metal"].append(_cylw(f"yoke{k}", 0.006, 0.03, (x, 0, zt - 0.095), 12, 0.0))
        head = _cylw(f"head{k}", 0.032, 0.11, (0, 0, -0.055), 48, 0.003)
        lens = _cylw(f"lens{k}", 0.026, 0.003, (0, 0, -0.057), 48, 0.0)
        tilt = (-25, 0, 20)[k]
        for o in (head, lens):
            o.rotation_euler = (math.radians(tilt), 0, 0); o.location = (x, 0, zt - 0.10); pc.apply_tf(o)
        P["metal"].append(head); P["glass"].append(lens)
    return P


# ================================================================ TEXTILES
def roller_blind(W=1.20, H=1.60, lowered=0.95):
    """Roller blind, light-filtering linen-look fabric, white aluminium cassette, oak bottom bar,
    side bead chain. Hung inside a window recess; wall (glass) at +Y. Shown lowered 950 mm."""
    P = {"fabric": [], "metal": [], "wood": [], "trim": []}
    cz = H - 0.035
    P["metal"].append(pc.box("cassette", (W, 0.07, 0.07), (0, 0.0, cz), 0.008, 3))
    zb = H - 0.07 - lowered
    P["fabric"].append(pc.box("sheet", (W - 0.03, 0.0015, lowered), (0, -0.005, zb + lowered / 2), 0.0))
    P["wood"].append(_cylw("bar", 0.011, W - 0.03, (0, 0, 0), 24, 0.002))
    P["wood"][-1].rotation_euler = (0, math.radians(90), 0); P["wood"][-1].location = (-(W - 0.03) / 2, -0.005, zb); pc.apply_tf(P["wood"][-1])
    x = W / 2 + 0.012
    for side in (-0.006, 0.006):
        pts = [(x, -0.005 + side, z) for z in np.linspace(cz, cz - 1.0, 2)]
        P["trim"].append(pc.tube(f"chain{side}", pts, [0.0022, 0.0022], 8))
    P["trim"].append(_cylw("weight", 0.008, 0.03, (x, -0.005, cz - 1.03), 16, 0.002))
    return P


def desk_pad(W=0.80, D=0.40, t=0.004):
    """Desk mat: pressed wool felt, rounded corners, with a stitched channel 10 mm in."""
    P = {"fabric": []}
    o = _ext("pad", _rr(W, D, 0.02), 0.0, t, 0.001)
    P["fabric"].append(o)
    ring = _rr(W - 0.02, D - 0.02, 0.012).difference(_rr(W - 0.024, D - 0.024, 0.010))
    P["fabric"].append(_ext("stitch", ring, t - 0.0005, t + 0.0004, 0.0))
    return P


# ================================================================ DECOR
def desk_organiser():
    """Desk organiser set: oak pen tray with three compartments, oak pen pot with pencils,
    two-tier white steel letter tray, oak phone stand."""
    P = {"wood": [], "metal": [], "trim": [], "paper": []}
    tray = _rr(0.30, 0.11, 0.012, -0.10, -0.08)
    for k in range(3):
        tray = tray.difference(_rr(0.088, 0.09, 0.008, -0.10 - 0.096 + k * 0.096, -0.08))
    P["wood"].append(_ext("pen_tray_rim", tray, 0.0, 0.035, 0.0015))
    P["wood"].append(_ext("pen_tray_floor", _rr(0.30, 0.11, 0.012, -0.10, -0.08), 0.0, 0.008, 0.0))
    P["wood"].append(pc.lathe("pot", [(0, 0), (0.038, 0), (0.038, 0.10), (0.032, 0.10), (0.032, 0.008), (0, 0.008)], segs=64, smooth_angle=30))
    P["wood"][-1].location = (0.13, -0.07, 0); pc.apply_tf(P["wood"][-1])
    rng = np.random.default_rng(3)
    for k in range(5):
        a = 2 * math.pi * k / 5; ox, oy = 0.13 + 0.015 * math.cos(a), -0.07 + 0.015 * math.sin(a)
        tip = (ox + 0.03 * math.cos(a), oy + 0.03 * math.sin(a), 0.17 + 0.01 * rng.random())
        P["trim"].append(pc.tube(f"pencil{k}", [(ox, oy, 0.01), tip], [0.0038, 0.0038], 6))
    for k, z in enumerate((0.0, 0.075)):
        sh = sbox(-0.13, 0, 0.13, 0.33)
        P["metal"].append(_ext(f"lt_base{k}", sbox(-0.135, 0.02, 0.135, 0.35), z, z + 0.002, 0.0))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"lt_side{k}{sx}", (0.002, 0.33, 0.05), (sx * 0.134, 0.185, z + 0.027), 0.0))
        P["metal"].append(pc.box(f"lt_back{k}", (0.27, 0.002, 0.05), (0, 0.349, z + 0.027), 0.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_cylw(f"lt_post{sx}{sy}", 0.003, 0.075, (sx * 0.13, 0.185 + sy * 0.15, 0.0), 8, 0.0))
    P["paper"].append(pc.box("paper", (0.21, 0.297, 0.006), (0, 0.18, 0.08), 0.0))
    st = pc.extrude("phone_stand", Polygon([(-0.04, 0), (0.04, 0), (0.04, 0.01), (-0.01, 0.10), (-0.025, 0.10), (-0.025, 0.02), (-0.04, 0.02)]), 0.08, "YZ", 0.0, 0.002)
    st.location = (0.25, 0.12, 0); pc.apply_tf(st); P["wood"].append(st)
    return P


def bookends_books(W=0.42):
    """Pair of bookends (solid oak blocks on black steel L plates) holding a row of books."""
    P = {"wood": [], "metal": [], "book": [], "cover": [], "paper": []}
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.035)
        P["wood"].append(pc.box(f"block{sx}", (0.07, 0.12, 0.15), (x, 0, 0.075), 0.004, 3))
        P["metal"].append(pc.box(f"plate{sx}", (0.12, 0.12, 0.003), (x - sx * 0.03, 0, 0.0015), 0.0005))
    _books(P, "book", "cover", -W / 2 + 0.072, W / 2 - 0.072, 0.0, 0.003, seed=21)
    return P


def magazine_files(n=3, w=0.09, d=0.25, h=0.31, t=0.004):
    """Set of magazine files in pressed wool felt (angled cut-away side), with magazines."""
    P = {"fabric": [], "paper": []}
    side = Polygon([(-d / 2, 0), (d / 2, 0), (d / 2, h), (-d / 2 + 0.06, h * 0.45), (-d / 2, h * 0.45)])
    for k in range(n):
        x = (k - (n - 1) / 2) * (w + 0.008)
        for sx in (-1, 1):
            s = pc.extrude(f"side{k}{sx}", side, t, "YZ", x + sx * (w / 2 - t / 2), 0.001)
            P["fabric"].append(s)
        P["fabric"].append(pc.box(f"back{k}", (w - 2 * t, t, h), (x, d / 2 - t / 2, h / 2), 0.001))
        P["fabric"].append(pc.box(f"front{k}", (w - 2 * t, t, h * 0.45 - 0.01), (x, -d / 2 + t / 2, (h * 0.45 - 0.01) / 2), 0.001))
        P["fabric"].append(pc.box(f"bot{k}", (w - 2 * t, d - 2 * t, t), (x, 0, t / 2), 0.001))
        for j in range(3):
            mg = pc.box(f"mag{k}{j}", (0.008, 0.21, 0.28), (0, 0, 0), 0.0005)
            mg.rotation_euler = (0, math.radians(-4 + 4 * j), 0); mg.location = (x - 0.025 + j * 0.022, 0.01, t + 0.14); pc.apply_tf(mg)
            P["paper"].append(mg)
    return P


def felt_basket(Dm=0.32, H=0.35, t=0.006):
    """Felt storage basket / paper bin: pressed wool felt cylinder with two cut handles
    trimmed in tan leather."""
    P = {"fabric": [], "leather": []}
    R = Dm / 2
    o = pc.lathe("basket", [(0, 0), (R, 0), (R, H), (R - t, H), (R - t, t), (0, t)], segs=96, smooth_angle=30)
    for sx in (-1, 1):
        cut = pc.box(f"cut{sx}", (0.06, 0.10, 0.03), (sx * R, 0, H - 0.05), 0.0)
        cut.data.polygons.foreach_set("use_smooth", [False] * len(cut.data.polygons))
        m = o.modifiers.new(f"b{sx}", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"
        pc.apply_mods(o); bpy.data.objects.remove(cut)
        lt = pc.box(f"tab{sx}", (0.004, 0.13, 0.055), (sx * (R + 0.002), 0, H - 0.05), 0.001)
        P["leather"].append(lt)
    P["fabric"].append(o)
    return P


def clock_oak(Dm=0.30, depth=0.03):
    """Wall clock: solid white-oiled oak disc, inset black dot markers, black hands, silent
    quartz movement. Wall at +Y; face to -Y."""
    P = {"wood": [], "metal": []}
    R = Dm / 2
    d = _cylw("disc", R, depth, (0, 0, -depth / 2), 96, 0.004)
    d.rotation_euler = (math.radians(90), 0, 0); d.location = (0, 0, R); pc.apply_tf(d); P["wood"].append(d)
    yf = -depth / 2
    for k in range(12):
        a = 2 * math.pi * k / 12
        r_ = 0.007 if k % 3 == 0 else 0.004
        m = _cylw(f"dot{k}", r_, 0.002, (0, 0, -0.001), 24, 0.0)
        m.rotation_euler = (math.radians(90), 0, 0); m.location = ((R - 0.022) * math.sin(a), yf - 0.0005, R + (R - 0.022) * math.cos(a)); pc.apply_tf(m)
        P["metal"].append(m)
    for name, L, w, ang, y in (("hour", R * 0.50, 0.008, 300, yf - 0.003), ("min", R * 0.78, 0.005, 60, yf - 0.005)):
        h = pc.box(name, (w, 0.0015, L + 0.02), (0, 0, L / 2 - 0.01), 0.0)
        h.rotation_euler = (0, math.radians(ang), 0); h.location = (0, y, R); pc.apply_tf(h)
        P["metal"].append(h)
    hub = _cylw("hub", 0.007, 0.008, (0, 0, -0.004), 24, 0.0)
    hub.rotation_euler = (math.radians(90), 0, 0); hub.location = (0, yf - 0.006, R); pc.apply_tf(hub); P["metal"].append(hub)
    return P


# ================================================================ ARCHITECTURAL
def felt_wall_panel(W=0.60, H=2.40, t=0.024, pitch=0.10, groove=0.012):
    """Acoustic wall panel: pressed PET/wool felt board with vertical V-grooves, oak top cap.
    Wall at +Y."""
    P = {"fabric": [], "wood": []}
    pts = [(-W / 2, t / 2)]
    xs = np.arange(-W / 2 + pitch / 2, W / 2, pitch)
    pts.append((-W / 2, -t / 2))
    for x in xs:
        pts += [(x - groove / 2, -t / 2), (x, -t / 2 + groove * 0.6), (x + groove / 2, -t / 2)]
    pts += [(W / 2, -t / 2), (W / 2, t / 2)]
    P["fabric"].append(_ext("panel", Polygon(pts), 0.0, H - 0.02, 0.0))
    P["wood"].append(pc.box("cap", (W, t + 0.004, 0.02), (0, 0.002, H - 0.01), 0.0015))
    return P
