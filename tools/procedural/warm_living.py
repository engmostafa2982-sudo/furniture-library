"""Batch 10: living room, warm contemporary. Procedural builders (owned geometry).
Each returns {slot: [objects]} in metres, Z up, front -Y; wall items have the wall at +Y.
Warm contemporary language: soft radii, solid oak and travertine, boucle and linen
upholstery, rice paper and linen light, ribbed ceramics."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from sofa_straight import _welt

MIT = {"join_style": 2, "mitre_limit": 5.0}


def _sector(r0, r1, a0, a1, n=64, cx=0.0, cy=0.0):
    """Annulus sector between radii r0 < r1 and angles a0..a1 (radians)."""
    ang = np.linspace(a0, a1, n)
    outer = [(cx + r1 * math.cos(a), cy + r1 * math.sin(a)) for a in ang]
    inner = [(cx + r0 * math.cos(a), cy + r0 * math.sin(a)) for a in ang[::-1]]
    return Polygon(outer + inner)


def _pill(w, d, cx=0.0, cy=0.0):
    """Stadium (pill) outline w x d, rounded on the short ends."""
    r = d / 2
    return sbox(cx - w / 2 + r, cy - r, cx + w / 2 - r, cy + r).union(
        Point(cx - w / 2 + r, cy).buffer(r, quad_segs=24)).union(Point(cx + w / 2 - r, cy).buffer(r, quad_segs=24))


def _soft(geom, r):
    """Round every corner of a plan shape (convex and concave) to radius r, so a bevel
    larger than a sharp corner cannot fold over itself."""
    return geom.buffer(-r, quad_segs=8).buffer(2 * r, quad_segs=8).buffer(-r, quad_segs=8)


def _ext(name, geom, z0, z1, bevel=0.0):
    """Extrude a plan shape (XY) from z0 to z1."""
    return pc.extrude(name, geom, z1 - z0, "XY", (z0 + z1) / 2, bevel=bevel)


def _ribs(o, n, amp, z0=None, z1=None, margin=0.03):
    """Radial ribs on a lathed body: r *= 1 + amp*(|cos(n*a/2)| - 0.64), faded smoothly to
    zero over `margin` inside z0..z1 (the profile needs rings every few mm there)."""
    co = np.array([v.co[:] for v in o.data.vertices])
    rho = np.hypot(co[:, 0], co[:, 1]); a = np.arctan2(co[:, 1], co[:, 0])
    f = amp * (np.abs(np.cos(n * a / 2)) - 0.64)
    if z0 is not None:
        def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
        f = f * ss((co[:, 2] - z0) / margin) * ss((z1 - co[:, 2]) / margin)
    k = np.where(rho > 1e-6, 1 + f, 1)
    co[:, 0] *= k; co[:, 1] *= k
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    import bmesh                                       # ribbed quads are warped: split them so every face is planar
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free()
    for p in o.data.polygons: p.use_smooth = True
    return o


def _resample(pts, n):
    """Resample a profile polyline [(r, z)] to n points evenly spaced along its length."""
    p = np.array(pts, float); seg = np.hypot(*np.diff(p, axis=0).T); s = np.concatenate([[0], np.cumsum(seg)])
    t = np.linspace(0, s[-1], n)
    return list(zip(np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])))


# ================================================================== SOFAS
def sofa_curved(W=3.0, depth=1.0, R=2.8, H=0.76, seat_h=0.42, back_t=0.24, seats=3):
    """Crescent sofa: one continuous curved back on an upholstered base, three sector seat
    cushions, recessed oak plinth. The centre of curvature is in front (-Y)."""
    P = {"fabric": [], "cushion": [], "legs": []}
    a = math.asin(W / 2 / R)
    a0, a1 = math.pi / 2 - a, math.pi / 2 + a
    cy = -R + depth / 2                                 # centre of curvature, so the back's crown sits at y = depth/2
    ri, ro = R - depth, R
    z_pl, z_base = 0.07, seat_h - 0.14
    P["legs"].append(_ext("plinth", _sector(ri + 0.07, ro - 0.07, a0 + 0.02, a1 - 0.02, cy=cy), 0.0, z_pl + 0.004, 0.004))
    P["fabric"].append(_ext("base", _soft(_sector(ri, ro - back_t + 0.02, a0, a1, cy=cy), 0.05), z_pl, z_base, 0.02))
    P["fabric"].append(_ext("back", _soft(_sector(ro - back_t, ro, a0, a1, cy=cy), 0.08), z_pl, H, 0.05))
    gap = 0.008 / R
    for k in range(seats):
        b0 = a0 + (a1 - a0) * k / seats + (gap if k else 0.004)
        b1 = a0 + (a1 - a0) * (k + 1) / seats - (gap if k < seats - 1 else 0.004)
        P["cushion"].append(_ext(f"seat{k}", _soft(_sector(ri + 0.004, ro - back_t - 0.002, b0, b1, 48, cy=cy), 0.06), z_base + 0.001, seat_h, 0.035))
    return P


def sofa_modular(n=3, mw=0.96, D=1.08, H=0.70, seat_h=0.41, arm_w=0.22, arm_h=0.56):
    """Low modular sofa: deep upholstered module bases, a seat and a back box cushion per
    module, wide low rounded arms, recessed oak plinth bars."""
    P = {"fabric": [], "cushion": [], "legs": []}
    W = n * mw + 2 * arm_w; x0 = -W / 2 + arm_w
    z_pl, z_base = 0.06, seat_h - 0.15
    P["legs"].append(pc.box("plinth", (W - 0.12, D - 0.14, z_pl + 0.004), (0, 0.01, (z_pl + 0.004) / 2), 0.003))
    P["fabric"].append(pc.box("deck", (n * mw + 0.02, D - 0.02, z_base - z_pl), (0, 0, (z_pl + z_base) / 2), 0.02, 3))
    P["fabric"].append(pc.box("backframe", (n * mw + 0.02, 0.16, 0.42 - z_pl), (0, D / 2 - 0.08, (z_pl + 0.42) / 2 + 0.0), 0.03, 3))
    for s in (-1, 1):
        arm = pc.box(f"arm{s}", (arm_w, D, arm_h - z_pl), (s * (W - arm_w) / 2, 0, (z_pl + arm_h) / 2), 0.07, 6)
        P["fabric"].append(arm)
    for k in range(n):
        cx = x0 + mw * (k + 0.5)
        c, ws = pc.soft_box(f"seat{k}", (mw - 0.012, D - 0.20, seat_h - z_base), (cx, -0.09, (z_base + seat_h) / 2 + 0.001), 0.035, 7, 0.018, 0.008, welts=True)
        P["cushion"] += [c] + ws
        b, wb = pc.soft_box(f"back{k}", (mw - 0.03, 0.20, 0.40), (0, 0, 0), 0.04, 7, 0.03, 0.01, welts=True)
        for o in [b] + wb:
            o.rotation_euler = (math.radians(-12), 0, 0); o.location = (cx, D / 2 - 0.25, seat_h + 0.17); pc.apply_tf(o)
        P["cushion"] += [b] + wb
    return P


def sofa_corner(W=3.0, Lc=1.70, D=1.0, H=0.74, seat_h=0.42, arm_w=0.18, arm_h=0.58):
    """Corner sofa with an open-ended chaise on the left: upholstered L base, back along the
    rear, one arm on the right, box seat cushions, back cushions, recessed oak plinth."""
    P = {"fabric": [], "cushion": [], "legs": []}
    y_b, y_f, y_c = D / 2, -D / 2, D / 2 - Lc               # back, main front, chaise front
    xl, xr = -W / 2, W / 2
    ch_w = 0.95                                              # chaise width
    L = sbox(xl, y_f, xr, y_b).union(sbox(xl, y_c, xl + ch_w, y_b))
    z_pl, z_base = 0.06, seat_h - 0.14
    P["legs"].append(_ext("plinth", L.buffer(-0.07, **MIT), 0.0, z_pl + 0.004, 0.003))
    deck = L.difference(sbox(xr - arm_w, y_f - 1, xr + 1, y_b + 1)).difference(sbox(xl - 1, y_b - 0.18, xr + 1, y_b + 1))
    P["fabric"].append(_ext("deck", deck.buffer(0.004, **MIT), z_pl, z_base, 0.02))
    P["fabric"].append(_ext("back", sbox(xl, y_b - 0.18, xr, y_b), z_pl, H, 0.04))
    P["fabric"].append(_ext("arm", sbox(xr - arm_w, y_f, xr, y_b - 0.17), z_pl, arm_h, 0.06))
    # seats: chaise cushion plus two on the main run
    cz = (z_base + seat_h) / 2 + 0.001
    c, ws = pc.soft_box("chaise", (ch_w - 0.01, Lc - 0.19, seat_h - z_base), (xl + ch_w / 2, (y_c + y_b - 0.18) / 2, cz), 0.035, 8, 0.016, 0.008)
    P["cushion"] += [c] + ws
    run = (xr - arm_w) - (xl + ch_w); sw = run / 2
    for k in range(2):
        cx = xl + ch_w + sw * (k + 0.5)
        c, ws = pc.soft_box(f"seat{k}", (sw - 0.01, D - 0.19, seat_h - z_base), (cx, (y_f + y_b - 0.18) / 2, cz), 0.035, 7, 0.016, 0.008)
        P["cushion"] += [c] + ws
    bw = (xr - arm_w - xl) / 3
    for k in range(3):
        b, wb = pc.soft_box(f"back{k}", (bw - 0.02, 0.18, 0.38), (0, 0, 0), 0.04, 7, 0.028, 0.01)
        for o in [b] + wb:
            o.rotation_euler = (math.radians(-10), 0, 0); o.location = (xl + bw * (k + 0.5), y_b - 0.27, seat_h + 0.165); pc.apply_tf(o)
        P["cushion"] += [b] + wb
    return P


# ================================================================== CHAIRS
def armchair_shell(R=0.40, H=0.70, seat_h=0.42, th=0.12):
    """Low tub armchair: a continuous rounded back-and-arm shell in boucle, loose seat
    cushion, on a recessed solid-oak ring plinth."""
    P = {"fabric": [], "cushion": [], "legs": []}
    yc = 0.02
    arc = [(R * math.cos(a), yc + R * math.sin(a)) for a in np.linspace(math.radians(-30), math.radians(210), 56)]
    plan = LineString(arc).buffer(th / 2, cap_style=1, join_style=1, quad_segs=10)
    z0 = 0.07
    P["fabric"].append(_ext("shell", plan, z0, H, 0.045))
    disc = Point(0, yc).buffer(R - th / 2 + 0.01, quad_segs=32)
    P["fabric"].append(_ext("seatbase", disc, z0, seat_h - 0.11, 0.02))
    P["cushion"].append(_ext("cushion", _soft(Point(0, yc - 0.03).buffer(R - th / 2 - 0.006, quad_segs=32).union(
        sbox(-R + th / 2 + 0.03, yc - R - 0.02, R - th / 2 - 0.03, yc)).intersection(Point(0, yc).buffer(R + 0.03, quad_segs=32)), 0.06),
        seat_h - 0.11 + 0.001, seat_h, 0.04))
    P["legs"].append(_ext("plinth", Point(0, yc).buffer(R - 0.07, quad_segs=48).difference(Point(0, yc).buffer(R - 0.12, quad_segs=48)), 0.0, z0 + 0.004, 0.004))
    return P


def _side_frame(name, pts, t, x, width=0.045):
    """A flat solid-wood side frame in the YZ plane: polyline pts [(y, z)] of bar width,
    thickness t (along X), centred at x."""
    shape = LineString(pts).buffer(width / 2, cap_style=2, join_style=1, quad_segs=6)
    o = pc.extrude(name, shape, t, "YZ", x, bevel=0.004)
    return o


def chair_sling(W=0.68, D=0.78, H=0.74, seat_h=0.36):
    """Sling lounge chair: two solid-oak side frames (front leg, arm, raked back leg) joined
    by round stretchers; a saddle-leather sling hangs from the front rail to the top rail."""
    P = {"wood": [], "leather": []}
    xs = W / 2 - 0.0225
    yf, yb = -D / 2 + 0.03, D / 2 - 0.03
    side = [(yf, 0.0), (yf, 0.56), (yb - 0.12, 0.56)]
    back = [(yb - 0.26, 0.0), (yb, H - 0.02)]
    for s in (-1, 1):
        P["wood"].append(_side_frame(f"side{s}", side, 0.045, s * xs))
        P["wood"].append(_side_frame(f"back{s}", back, 0.045, s * xs, 0.04))
    inner = W - 0.09
    for y, z in ((yf + 0.03, 0.40), (yb - 0.025, H - 0.06), (yf + 0.03, 0.10), (yb - 0.24, 0.10)):
        P["wood"].append(pc.place(pc.cyl(f"rail{y:.2f}{z:.2f}", 0.016, inner + 0.03, (0, 0, -(inner + 0.03) / 2), 24, 0.0), (0, y, z), (0, 90, 0)))
    # sling: a sagging leather strip from the front rail over the seat and up to the top rail
    ys = np.linspace(yf + 0.03, yb - 0.025, 40); t = np.linspace(0, 1, 40)
    zf, zt = 0.40 + 0.017, H - 0.06 + 0.017
    zs = zf + (zt - zf) * t ** 2.2 - 0.12 * np.sin(np.pi * t) ** 1.5
    zs[0] = zf; zs[-1] = zt
    line = LineString(list(zip(ys, zs)))
    P["leather"].append(pc.extrude("sling", line.buffer(0.004, cap_style=1, quad_segs=4), inner - 0.01, "YZ", 0.0, bevel=0.0))
    return P


def chair_oak_box(W=0.74, D=0.80, H=0.76, seat_h=0.42):
    """Danish-style lounge chair: solid-oak frame with flat arms and a raked back, slatted
    seat, loose box seat and back cushions."""
    P = {"wood": [], "cushion": []}
    xs = W / 2 - 0.025
    yf, yb = -D / 2 + 0.03, D / 2 - 0.04
    for s in (-1, 1):
        P["wood"].append(_side_frame(f"front{s}", [(yf, 0.0), (yf, 0.60)], 0.05, s * xs, 0.045))
        P["wood"].append(_side_frame(f"rear{s}", [(yb - 0.10, 0.0), (yb - 0.06, 0.60), (yb, H - 0.01)], 0.05, s * xs, 0.045))
        P["wood"].append(_side_frame(f"arm{s}", [(yf - 0.03, 0.60), (yb - 0.04, 0.60)], 0.07, s * xs, 0.028))
        P["wood"].append(_side_frame(f"seatrail{s}", [(yf, 0.26), (yb - 0.09, 0.26)], 0.04, s * xs, 0.05))
    inner = W - 0.10
    for y in (yf + 0.01, yb - 0.09):
        P["wood"].append(pc.box(f"cross{y:.2f}", (inner + 0.01, 0.03, 0.06), (0, y, 0.26), 0.003))
    zc = 0.29
    c, ws = pc.soft_box("seat", (inner - 0.02, D - 0.16, seat_h - zc), (0, -0.04, (zc + seat_h) / 2 + 0.001), 0.03, 7, 0.012, 0.006)
    P["cushion"] += [c] + ws
    b, wb = pc.soft_box("back", (inner - 0.04, 0.10, 0.36), (0, 0, 0), 0.03, 7, 0.015, 0.006)
    for o in [b] + wb:
        o.rotation_euler = (math.radians(-16), 0, 0); o.location = (0, yb - 0.11, seat_h + 0.19); pc.apply_tf(o)
    P["cushion"] += [b] + wb
    P["wood"].append(pc.place(pc.cyl("backrail", 0.015, inner + 0.03, (0, 0, -(inner + 0.03) / 2), 24, 0.0), (0, yb - 0.025, H - 0.06), (0, 90, 0)))
    return P


def pouf_platform(R=0.50, H=0.38, e=0.07):
    """Round upholstered ottoman (boucle): softly crowned top, generous rounded edge,
    welt at the base, on a recessed plinth."""
    P = {"fabric": [], "legs": []}
    zb = 0.03
    prof = [(0, zb), (R - 0.02, zb), (R, zb + 0.02)]
    for z in np.linspace(zb + 0.02, H - e, 8)[1:]: prof.append((R, z))
    for t in np.linspace(0, 1, 9)[1:]:
        prof.append((R - e + e * math.cos(t * math.pi / 2), H - e + e * math.sin(t * math.pi / 2)))
    for r in np.linspace(R - e, 0, 10)[1:]: prof.append((r, H))
    o = pc.lathe("pouf", prof, segs=96)
    co = np.array([v.co[:] for v in o.data.vertices]); rho = np.hypot(co[:, 0], co[:, 1])
    co[:, 2] += 0.02 * np.clip(1 - (rho / R) ** 2, 0, 1) * (co[:, 2] > H - 0.001)
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    for p in o.data.polygons: p.use_smooth = True
    P["fabric"].append(o)
    P["fabric"].append(_welt("welt", o, zb + 0.022, radius=0.005))
    P["legs"].append(pc.cyl("plinth", R - 0.08, zb + 0.004, (0, 0, 0), 64, 0.002))
    return P


# ================================================================== TABLES
def coffee_round_plinth(Dm=1.00, H=0.36, top_t=0.045, base_d=0.56):
    """Round solid-oak coffee table: eased-edge top on a recessed drum base."""
    R = Dm / 2; e = 0.012
    top = pc.lathe("top", [(0, H - top_t), (R - e, H - top_t), (R, H - top_t + e), (R, H - e), (R - e, H), (0, H)], segs=128, smooth_angle=35)
    base = pc.lathe("base", [(0, 0), (base_d / 2 - 0.004, 0), (base_d / 2, 0.004), (base_d / 2, H - top_t + 0.002), (0, H - top_t + 0.002)], segs=96, smooth_angle=35)
    return {"top": [top], "base": [base]}


def coffee_nesting(D1=0.90, H1=0.38, D2=0.60, H2=0.32):
    """Pair of nesting round coffee tables: honed travertine top on a solid-oak drum (large),
    and an all-oak lower table tucked under its edge."""
    P = {"stone": [], "wood": []}
    R1, R2 = D1 / 2, D2 / 2
    x1, x2 = -0.12, R1 - 0.12 + 0.10
    P["stone"].append(pc.lathe("top1", [(0, H1 - 0.03), (R1 - 0.006, H1 - 0.03), (R1, H1 - 0.024), (R1, H1 - 0.006), (R1 - 0.006, H1), (0, H1)], segs=128, smooth_angle=35))
    P["wood"].append(pc.lathe("drum1", [(0, 0), (0.24, 0), (0.24, H1 - 0.029), (0, H1 - 0.029)], segs=96, smooth_angle=35))
    for o in P["stone"] + P["wood"]: o.location.x = x1; pc.apply_tf(o)
    t2 = pc.lathe("top2", [(0, H2 - 0.035), (R2 - 0.01, H2 - 0.035), (R2, H2 - 0.025), (R2, H2 - 0.01), (R2 - 0.01, H2), (0, H2)], segs=96, smooth_angle=35)
    legs = []
    for k in range(3):
        a = math.radians(90 + 120 * k)
        legs.append(pc.cyl(f"leg{k}", 0.022, H2 - 0.034, (0.19 * math.cos(a), 0.19 * math.sin(a), 0), 24, 0.003))
    for o in [t2] + legs: o.location.x += x2; o.location.y += -0.16; pc.apply_tf(o)
    P["wood"] += [t2] + legs
    return P


def coffee_pebble(W=1.20, D=0.78, H=0.34, top_t=0.05, seed=3):
    """Organic pebble-shaped coffee table in solid oak: a thick soft-edged top on an inset
    plinth of the same outline."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, 160, endpoint=False)
    k = 1 + 0.035 * np.sin(2 * a + rng.uniform(0, 6)) + 0.025 * np.sin(3 * a + rng.uniform(0, 6))
    e = 2.6
    x = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / e) * W / 2 * k
    y = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / e) * D / 2 * k
    out = Polygon(list(zip(x, y))).buffer(0)
    out = affinity.scale(out, W / (out.bounds[2] - out.bounds[0]), D / (out.bounds[3] - out.bounds[1]))
    top = _ext("top", out, H - top_t, H, 0.018)
    base = _ext("base", out.buffer(-0.16, quad_segs=16), 0.0, H - top_t + 0.002, 0.004)
    return {"top": [top], "base": [base]}


def coffee_slab(W=1.30, D=0.70, H=0.35, top_t=0.05, leg_w=0.18):
    """Honed travertine slab coffee table on two block legs set in from the ends."""
    P = {"stone": []}
    P["stone"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004, 2))
    for s in (-1, 1):
        P["stone"].append(pc.box(f"leg{s}", (leg_w, D - 0.10, H - top_t + 0.002), (s * (W / 2 - 0.18 - leg_w / 2), 0, (H - top_t + 0.002) / 2), 0.004, 2))
    return P


def side_mushroom(Dt=0.45, H=0.50):
    """Turned solid-oak side table: domed-edge round top on a flared mushroom stem."""
    R = Dt / 2
    prof = [(0, 0), (0.17, 0), (0.175, 0.006), (0.17, 0.012)]
    for t in np.linspace(0, 1, 14)[1:]:                    # stem: flared foot narrowing to the neck, then flaring under the top
        z = 0.012 + t * (H - 0.06)
        r = 0.075 + 0.085 * (1 - t) ** 3 + 0.06 * t ** 4
        prof.append((r, z))
    prof += [(R - 0.02, H - 0.045), (R, H - 0.03), (R, H - 0.012), (R - 0.012, H), (0, H)]
    return {"wood": [pc.lathe("table", prof, segs=96, smooth_angle=35)]}


def side_c(W=0.45, D=0.40, H=0.56, t=0.025, r=0.06):
    """C-shaped side table in bent oak plywood: top, upright and base in one band with
    rounded bends; the base slides under a sofa."""
    path = [(W / 2 - 0.0, H - t / 2), (-W / 2 + t / 2, H - t / 2), (-W / 2 + t / 2, t / 2), (W / 2 - 0.0, t / 2)]
    ln = LineString(path)
    band = ln.buffer(t / 2, cap_style=2, join_style=1, quad_segs=10)
    # round the inner bends
    band = band.buffer(-0.004, join_style=1).buffer(0.004, join_style=1)
    o = pc.extrude("c", band, D, "XZ", 0.0, bevel=0.003)
    return {"wood": [o]}


def side_ribbed(Dm=0.42, H=0.48, ribs=28):
    """Glazed ceramic drum side table with deep vertical ribs and a flat top."""
    R = Dm / 2
    prof = [(0, 0), (R - 0.02, 0), (R - 0.012, 0.012)]
    for z in np.linspace(0.02, H - 0.02, 60): prof.append((R, z))
    prof += [(R - 0.012, H - 0.008), (R - 0.025, H), (0, H)]
    o = pc.lathe("drum", prof, segs=ribs * 8, smooth_angle=60)
    _ribs(o, ribs, 0.05, 0.02, H - 0.02, 0.04)
    return {"ceramic": [o]}


# ================================================================== STORAGE
def media_rounded(W=2.20, D=0.45, H=0.50, plinth=0.08, reed_r=0.009):
    """Pill-shaped oak media unit: rounded ends, three reeded doors across the straight
    front, oak top, recessed plinth, cable outlet at the back."""
    P = {"body": [], "door": [], "legs": []}
    pl = _pill(W, D)
    P["legs"].append(_ext("plinth", pl.buffer(-0.06, quad_segs=16), 0.0, plinth + 0.004, 0.003))
    P["body"].append(_ext("carcass", pl, plinth, H - 0.03, 0.006))
    P["body"].append(_ext("top", pl.buffer(0.004, quad_segs=24), H - 0.03 - 0.001, H, 0.006))
    flat = W - D                                            # straight front run
    n_d = 3; dw = flat / n_d
    yf = -D / 2
    for k in range(n_d):
        x0 = -flat / 2 + dw * k + 0.003; x1 = x0 + dw - 0.006
        P["door"].append(pc.box(f"door{k}", (x1 - x0, 0.016, H - 0.03 - plinth - 0.03), ((x0 + x1) / 2, yf - 0.002, (plinth + H - 0.03) / 2), 0.002))
        nr = int((x1 - x0) / (2 * reed_r + 0.002))
        step = (x1 - x0) / nr
        hz = H - 0.03 - plinth - 0.06
        for i in range(nr):
            P["door"].append(pc.cyl(f"reed{k}_{i}", reed_r, hz, (x0 + step * (i + 0.5), yf - 0.010 + 0.0005, plinth + 0.03), 12, 0.0))
    return P


def shelving_grid(W=1.60, D=0.35, H=1.80, cols=4, rows=5, t=0.028):
    """Open solid-oak shelving: through-tenoned uprights and shelves in a regular grid, a
    travertine slab on one shelf, standing on low feet."""
    P = {"wood": [], "stone": []}
    foot = 0.05
    for i in range(cols + 1):
        x = -W / 2 + t / 2 + (W - t) * i / cols
        P["wood"].append(pc.box(f"up{i}", (t, D, H - foot), (x, 0, foot + (H - foot) / 2), 0.002))
        P["wood"].append(pc.box(f"foot{i}", (t + 0.01, D - 0.06, foot + 0.002), (x, 0, (foot + 0.002) / 2), 0.002))
    for j in range(rows + 1):
        z = foot + t / 2 + (H - foot - t) * j / rows
        P["wood"].append(pc.box(f"sh{j}", (W - 0.004, D - 0.004, t - 0.002), (0, 0, z), 0.002))
    cw = (W - t) / cols; ch = (H - foot - t) / rows
    zt = foot + t + ch * 2 - 0.001
    P["stone"].append(pc.box("slab", (cw - t - 0.01, D - 0.06, 0.03), (-W / 2 + t / 2 + cw * 1.5, -0.01, foot + t + ch * 1 + 0.015), 0.003))
    return P


def console_pill(W=1.40, D=0.38, H=0.78, top_t=0.04):
    """Solid-oak console: pill-shaped top on two thick pill-section slab legs."""
    P = {"wood": []}
    P["wood"].append(_ext("top", _pill(W, D), H - top_t, H, 0.008))
    leg = affinity.rotate(_pill(D - 0.06, 0.09), 90, origin=(0, 0))
    for s in (-1, 1):
        P["wood"].append(_ext(f"leg{s}", affinity.translate(leg, s * (W / 2 - 0.22), 0), 0.0, H - top_t + 0.002, 0.006))
    return P


def sideboard_slat(W=1.90, D=0.45, H=0.76, leg_h=0.16, n=4):
    """Oak sideboard: carcass with four doors faced in vertical oak battens, saddle-leather
    tab pulls, on a solid-oak frame base with tapered legs."""
    P = {"body": [], "door": [], "handle": [], "legs": []}
    hb = H - leg_h
    P["body"].append(pc.box("carcass", (W, D - 0.02, hb), (0, 0.01, leg_h + hb / 2), 0.004, 2))
    dw = (W - 0.04) / n; yf = -D / 2 + 0.01
    for k in range(n):
        x0 = -W / 2 + 0.02 + dw * k + 0.002; x1 = x0 + dw - 0.004
        P["door"].append(pc.box(f"door{k}", (x1 - x0, 0.018, hb - 0.04), ((x0 + x1) / 2, yf - 0.009 + 0.0005, leg_h + hb / 2), 0.002))
        nb = int((x1 - x0) / 0.024); step = (x1 - x0) / nb
        for i in range(nb):
            P["door"].append(pc.box(f"bat{k}_{i}", (step - 0.006, 0.012, hb - 0.07), (x0 + step * (i + 0.5), yf - 0.018 - 0.006 + 0.0005, leg_h + hb / 2), 0.0015))
        hx = x1 - 0.03 if k % 2 == 0 else x0 + 0.03
        P["handle"].append(pc.box(f"tab{k}", (0.03, 0.006, 0.07), (hx, yf - 0.03 - 0.003 + 0.0005, leg_h + hb - 0.10), 0.0015))
    P["legs"].append(pc.box("rail_f", (W - 0.10, 0.04, 0.05), (0, -D / 2 + 0.06, leg_h - 0.025), 0.003))
    P["legs"].append(pc.box("rail_b", (W - 0.10, 0.04, 0.05), (0, D / 2 - 0.06, leg_h - 0.025), 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = pc.lathe(f"leg{sx}{sy}", [(0, 0), (0.016, 0), (0.024, leg_h + 0.002), (0, leg_h + 0.002)], segs=24, smooth_angle=40)
            leg.location = (sx * (W / 2 - 0.08), sy * (D / 2 - 0.07), 0); pc.apply_tf(leg)
            P["legs"].append(leg)
    return P


def bench_cushion(W=1.60, D=0.42, H=0.46, cush=0.07):
    """Solid-oak bench with chunky square legs and a loose box cushion on top."""
    P = {"wood": [], "cushion": []}
    zt = H - cush
    P["wood"].append(pc.box("top", (W, D, 0.04), (0, 0, zt - 0.02), 0.004))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"leg{sx}{sy}", (0.06, 0.06, zt - 0.04 + 0.002), (sx * (W / 2 - 0.08), sy * (D / 2 - 0.07), (zt - 0.038) / 2), 0.004))
        P["wood"].append(pc.box(f"stretch{sx}", (0.04, D - 0.14, 0.04), (sx * (W / 2 - 0.08), 0, 0.12), 0.003))
    P["wood"].append(pc.box("stretch", (W - 0.16, 0.035, 0.04), (0, 0, 0.12), 0.003))
    c, ws = pc.soft_box("cushion", (W - 0.02, D - 0.02, cush), (0, 0, zt + cush / 2 + 0.001), 0.025, 8, 0.012, 0.005)
    P["cushion"] += [c] + ws
    return P


def cabinet_arch(W=0.90, D=0.40, H=1.90, plinth=0.08, t=0.025):
    """Arched solid-oak display cabinet: round-headed carcass, three oak shelves, glazed
    arched door with a slim oak frame and a brass knob, on a recessed plinth."""
    P = {"wood": [], "glass": [], "handle": []}
    hb = H - plinth
    O = pc.arch(-W / 2, W / 2, hb - W / 2)
    O = affinity.translate(O, 0, plinth)
    ring = O.difference(O.buffer(-t, quad_segs=24))
    P["wood"].append(pc.extrude("carcass", ring, D - 0.02, "XZ", 0.01, bevel=0.002))
    P["wood"].append(pc.extrude("back", O.buffer(-t + 0.001, quad_segs=24), 0.012, "XZ", D / 2 - 0.006 - 0.0, bevel=0.0))
    for k, z in enumerate((plinth + hb * 0.25, plinth + hb * 0.48, plinth + hb * 0.70)):
        P["wood"].append(pc.box(f"shelf{k}", (W - 2 * t + 0.002, D - 0.06, 0.02), (0, 0.0, z), 0.002))
    P["wood"].append(pc.box("plinth", (W - 0.06, D - 0.08, plinth + 0.002), (0, 0.01, (plinth + 0.002) / 2), 0.002))
    fy = -D / 2 + 0.01 - 0.011
    frame = O.buffer(-0.002, quad_segs=24).difference(O.buffer(-0.05, quad_segs=24))
    P["wood"].append(pc.extrude("doorframe", frame, 0.022, "XZ", fy, bevel=0.002))
    P["glass"].append(pc.extrude("glass", O.buffer(-0.044, quad_segs=24), 0.005, "XZ", fy, bevel=0.0))
    knob = pc.sphere("knob", 0.014, (W / 2 - 0.05, fy - 0.011 - 0.012, plinth + hb * 0.5), 24)
    stem = pc.place(pc.cyl("kstem", 0.005, 0.014, (0, 0, 0), 16, 0.0), (W / 2 - 0.05, fy - 0.011 + 0.002, plinth + hb * 0.5), (90, 0, 0))
    P["handle"] += [knob, stem]
    return P


def stool_spool(Dm=0.40, H=0.45):
    """Turned solid-oak spool stool: wide top and foot joined by a waisted column."""
    R = Dm / 2
    prof = [(0, 0), (R - 0.01, 0), (R, 0.01), (R, 0.04)]
    for t in np.linspace(0, 1, 16)[1:-1]:
        z = 0.04 + t * (H - 0.08)
        prof.append((R - (R - 0.09) * math.sin(math.pi * t) ** 0.8, z))
    prof += [(R, H - 0.04), (R, H - 0.01), (R - 0.01, H), (0, H)]
    return {"wood": [pc.lathe("stool", prof, segs=96, smooth_angle=35)]}


# ================================================================== LIGHTING
def floor_lamp_pleated(H=1.60, base_d=0.30, shade_top=0.30, shade_bot=0.46, shade_h=0.34, pleats=48):
    """Floor lamp: solid-oak round base, brass stem, pleated linen empire shade, E27 LED."""
    P = {"wood": [], "metal": [], "shade": [], "bulb": []}
    rb = base_d / 2
    P["wood"].append(pc.lathe("base", [(0, 0), (rb - 0.006, 0), (rb, 0.006), (rb, 0.028), (rb - 0.01, 0.036), (0, 0.036)], segs=96, smooth_angle=35))
    zs = H - shade_h
    P["metal"].append(pc.cyl("stem", 0.011, zs + 0.05 - 0.035, (0, 0, 0.035), 24, 0.0))
    P["metal"].append(pc.cyl("holder", 0.02, 0.05, (0, 0, zs + 0.02), 24, 0.002))
    rt, rbot = shade_top / 2, shade_bot / 2
    prof = []
    for z in np.linspace(zs, H, 10): prof.append((rbot + (rt - rbot) * (z - zs) / shade_h, z))
    for z in np.linspace(H, zs, 10): prof.append((rbot + (rt - rbot) * (z - zs) / shade_h - 0.003, z))
    sh = pc.lathe("shade", prof, segs=pleats * 4, smooth_angle=70)
    co = np.array([v.co[:] for v in sh.data.vertices]); a = np.arctan2(co[:, 1], co[:, 0]); rho = np.hypot(co[:, 0], co[:, 1])
    k = 1 + 0.03 * np.abs(np.sin(pleats * a / 2)); co[:, 0] *= k; co[:, 1] *= k
    sh.data.vertices.foreach_set("co", co.ravel()); sh.data.update()
    for p in sh.data.polygons: p.use_smooth = True
    P["shade"].append(sh)
    for z, r in ((zs + 0.004, rbot - 0.004), (H - 0.004, rt - 0.004)):
        P["metal"].append(pc.lathe(f"ring{z:.2f}", [(r - 0.002, z - 0.002), (r, z - 0.002), (r, z + 0.002), (r - 0.002, z + 0.002), (r - 0.002, z - 0.002)], segs=96))
    for k_ in range(3):
        a_ = math.radians(90 + 120 * k_)
        P["metal"].append(pc.tube(f"spider{k_}", [(0, 0, H - 0.004), ((rt - 0.005) * math.cos(a_), (rt - 0.005) * math.sin(a_), H - 0.004)], [0.0018, 0.0018], 8))
    P["metal"].append(pc.cyl("hub", 0.012, 0.012, (0, 0, H - 0.01), 16, 0.0))
    P["metal"].append(pc.cyl("rod", 0.004, H - 0.01 - (zs + 0.07), (0, 0, zs + 0.07), 12, 0.0))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.11), 24, (1, 1, 1.3)))
    return P


def table_lamp_ceramic(H=0.58, body_d=0.24, shade_d=0.38, shade_h=0.24, ribs=20):
    """Table lamp: ribbed glazed-ceramic gourd base, brass neck, linen drum shade, E27 LED."""
    P = {"ceramic": [], "metal": [], "shade": [], "bulb": []}
    R = body_d / 2; hb = 0.30
    prof = [(0, 0), (0.07, 0), (0.075, 0.006)]
    for t in np.linspace(0, 1, 50)[1:]:
        z = 0.006 + t * (hb - 0.006)
        r = 0.04 + (R - 0.04) * math.sin(math.pi * min(t * 1.15, 1.0)) ** 0.7
        prof.append((max(r, 0.035), z))
    prof.append((0, hb))
    body = pc.lathe("body", prof, segs=ribs * 8, smooth_angle=60)
    _ribs(body, ribs, 0.05, 0.02, hb - 0.03)
    P["ceramic"].append(body)
    P["metal"].append(pc.cyl("neck", 0.018, 0.05, (0, 0, hb - 0.004), 32, 0.002))
    zs = H - shade_h
    P["metal"].append(pc.cyl("stem", 0.006, zs + 0.06 - (hb + 0.04), (0, 0, hb + 0.04), 16, 0.0))
    P["metal"].append(pc.cyl("holder", 0.017, 0.045, (0, 0, zs + 0.03), 24, 0.002))
    rs = shade_d / 2
    P["shade"].append(pc.lathe("shade", [(rs, zs), (rs, H), (rs - 0.003, H), (rs - 0.003, zs), (rs, zs)], segs=128, smooth_angle=70))
    P["metal"].append(pc.cyl("hub", 0.012, 0.01, (0, 0, zs + 0.075), 16, 0.0))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, zs + 0.08), ((rs - 0.004) * math.cos(a), (rs - 0.004) * math.sin(a), zs + 0.08)], [0.0018, 0.0018], 8))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.12), 24, (1, 1, 1.3)))
    return P


def pendant_drum(Dm=0.60, sh_h=0.30, drop=1.0):
    """Large linen drum pendant with an opal acrylic bottom diffuser, brass spider and
    canopy, fabric cord. Hung so the bottom is at z = 0."""
    P = {"shade": [], "glass": [], "metal": []}
    R = Dm / 2
    P["shade"].append(pc.lathe("shade", [(R, 0), (R, sh_h), (R - 0.003, sh_h), (R - 0.003, 0), (R, 0)], segs=128, smooth_angle=70))
    P["glass"].append(pc.cyl("diffuser", R - 0.004, 0.003, (0, 0, 0.012), 96, 0.0))
    for z in (0.006, sh_h - 0.006):
        P["metal"].append(pc.lathe(f"ring{z:.2f}", [(R - 0.006, z - 0.002), (R - 0.0035, z - 0.002), (R - 0.0035, z + 0.002), (R - 0.006, z + 0.002), (R - 0.006, z - 0.002)], segs=96))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, sh_h - 0.006), ((R - 0.006) * math.cos(a), (R - 0.006) * math.sin(a), sh_h - 0.006)], [0.002, 0.002], 8))
    P["metal"].append(pc.cyl("hub", 0.02, 0.05, (0, 0, sh_h - 0.03), 24, 0.002))
    top = sh_h + drop
    P["metal"].append(pc.cyl("cord", 0.003, top - 0.03 - (sh_h + 0.02), (0, 0, sh_h + 0.02), 12, 0.0))
    P["metal"].append(pc.lathe("canopy", [(0, top), (0.07, top), (0.07, top - 0.026), (0.066, top - 0.03), (0, top - 0.03)], segs=48))
    return P


def pendant_bowl(Dm=0.45, bowl_h=0.16, drop=0.9):
    """Alabaster-look bowl pendant: opal glass bowl hung on three brass rods from a round
    brass canopy, LED lamp inside. Bowl bottom at z = 0."""
    P = {"glass": [], "metal": [], "bulb": []}
    R = Dm / 2; w = 0.006
    out = [(R * math.sin(t), bowl_h * (1 - math.cos(t))) for t in np.linspace(0, math.pi / 2, 18)]
    out = [(0, 0)] + [(r, z) for r, z in out[1:]]
    inn = [(max(r - w, 0), z + w) for r, z in out[::-1]]
    prof = out + [(R - w, bowl_h)] + inn[1:-1] + [(0, w)]
    P["glass"].append(pc.lathe("bowl", prof, segs=96, smooth_angle=60))
    top = bowl_h + drop
    for k in range(3):
        a = math.radians(90 + 120 * k)
        p0 = ((R - 0.004) * math.cos(a), (R - 0.004) * math.sin(a), bowl_h - 0.01)
        p1 = (0.05 * math.cos(a), 0.05 * math.sin(a), top - 0.03)
        P["metal"].append(pc.tube(f"rod{k}", [p0, p1], [0.002, 0.002], 8))
        P["metal"].append(pc.sphere(f"clip{k}", 0.006, (R * math.cos(a), R * math.sin(a), bowl_h - 0.004), 12))
    P["metal"].append(pc.lathe("canopy", [(0, top), (0.08, top), (0.08, top - 0.026), (0.076, top - 0.03), (0, top - 0.03)], segs=48))
    P["metal"].append(pc.cyl("holder", 0.02, 0.05, (0, 0, 0.03), 24, 0.002))
    P["metal"].append(pc.cyl("lampcord", 0.003, top - 0.03 - 0.08, (0, 0, 0.08), 12, 0.0))
    P["bulb"].append(pc.sphere("bulb", 0.035, (0, 0, 0.11), 24))
    return P


def sconce_plaster(W=0.30, H=0.16, proj=0.10):
    """Half-moon wall sconce in hand-finished plaster (limewash), up-and-down LED light,
    brass back plate. Wall at +Y."""
    P = {"panel": [], "metal": [], "bulb": []}
    R = W / 2; t = 0.012
    half = Point(0, 0).buffer(R, quad_segs=32).intersection(sbox(-R, -R, R, 0))       # half disc, flat side to the wall
    sc = affinity.scale(half, 1, proj / R, origin=(0, 0))
    ring = sc.difference(affinity.scale(Point(0, 0).buffer(R - t, quad_segs=32).intersection(sbox(-R, -R, R, 0.001)), 1, (proj - t) / (R - t), origin=(0, 0)))
    P["panel"].append(_ext("shell", ring, 0.0, H, 0.003))
    P["metal"].append(pc.box("plate", (W * 0.5, 0.008, H * 0.7), (0, 0.004, H / 2), 0.002))
    P["bulb"].append(pc.box("led", (W * 0.6, 0.012, 0.012), (0, -proj * 0.4, H / 2), 0.002))
    return P


def lantern_paper(H=1.50, Dg=0.50, tripod=True, foot=0.36):
    """Rice-paper globe lantern on a wire frame: on a solid-oak tripod (floor) or a small
    oak disc base (table), E27 LED."""
    P = {"shade": [], "wood": [], "metal": [], "bulb": []}
    R = Dg / 2
    zc = H - R
    # paper shell, open at the bottom (fitting) and top (vent)
    outer = [(R * math.cos(t), zc + R * math.sin(t)) for t in np.linspace(math.radians(-75), math.radians(80), 32)]
    inner = [(r - 0.0025, z) for r, z in outer[::-1]]
    sh = pc.lathe("globe", outer + inner + [outer[0]], segs=96, smooth_angle=60)
    co = np.array([v.co[:] for v in sh.data.vertices]); z = co[:, 2]
    k = 1 - 0.012 * np.abs(np.sin((z - zc) / R * 7.5 * math.pi))         # gentle ribs from the wire spiral
    co[:, 0] *= k; co[:, 1] *= k
    sh.data.vertices.foreach_set("co", co.ravel()); sh.data.update()
    for p in sh.data.polygons: p.use_smooth = True
    P["shade"].append(sh)
    zb = zc - R * math.sin(math.radians(75))
    P["metal"].append(pc.lathe("botring", [(R * math.cos(math.radians(75)) - 0.004, zb - 0.002), (R * math.cos(math.radians(75)), zb - 0.002), (R * math.cos(math.radians(75)), zb + 0.002), (R * math.cos(math.radians(75)) - 0.004, zb + 0.002), (R * math.cos(math.radians(75)) - 0.004, zb - 0.002)], segs=48))
    P["metal"].append(pc.cyl("holder", 0.02, 0.05, (0, 0, zc - 0.06), 24, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.035, (0, 0, zc), 24, (1, 1, 1.2)))
    if tripod:
        hub = zb - 0.04
        P["wood"].append(pc.cyl("hub", 0.03, 0.05, (0, 0, hub - 0.01), 32, 0.004))
        for k_ in range(3):
            a = math.radians(90 + 120 * k_)
            P["wood"].append(pc.tube(f"leg{k_}", [(0.02 * math.cos(a), 0.02 * math.sin(a), hub + 0.02), (foot * math.cos(a), foot * math.sin(a), 0.012)], [0.016, 0.012], 16))
            P["wood"].append(pc.sphere(f"foot{k_}", 0.013, (foot * math.cos(a), foot * math.sin(a), 0.013), 16))
        P["metal"].append(pc.cyl("rod", 0.006, zc - 0.06 - (hub + 0.03), (0, 0, hub + 0.03), 16, 0.0))
    else:
        P["wood"].append(pc.lathe("base", [(0, 0), (0.09, 0), (0.095, 0.005), (0.095, 0.025), (0.088, 0.032), (0, 0.032)], segs=64, smooth_angle=35))
        P["metal"].append(pc.cyl("rod", 0.006, zc - 0.06 - 0.031, (0, 0, 0.031), 16, 0.0))
    return P


# ================================================================== TEXTILES
def rug_organic(W=2.0, L=2.6, t=0.014, seed=8):
    """Hand-tufted wool rug with an organic, softly irregular outline (loop pile)."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, 180, endpoint=False)
    k = 1 + 0.05 * np.sin(2 * a + rng.uniform(0, 6)) + 0.04 * np.sin(3 * a + rng.uniform(0, 6)) + 0.02 * np.sin(5 * a)
    e = 3.0
    x = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / e) * k
    y = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / e) * k
    p = Polygon(list(zip(x, y))).buffer(0)
    b = p.bounds
    p = affinity.scale(p, W / (b[2] - b[0]), L / (b[3] - b[1]), origin=(0, 0))
    b = p.bounds; p = affinity.translate(p, -b[0], -b[1])                  # positive quadrant for 1:1 mapping
    return {"fabric": [_ext("rug", p, 0.0, t, 0.004)]}


def cushion_trio():
    """Three sofa cushions standing in a row: two 50 x 50 cm feather cushions and a 30 x
    50 cm lumbar in front, as styled on a sofa (front -Y)."""
    from bedroom import _pillow
    P = {"cushion": [], "fabric": []}
    for s, yaw in ((-1, 6), (1, -5)):
        P["cushion"].append(_pillow(f"sq{s}", 0.50, 0.50, 0.15, (s * 0.27, 0.05, 0.245), tilt=74, yaw=yaw))
    P["fabric"].append(_pillow("lumbar", 0.50, 0.30, 0.13, (0.05, -0.13, 0.145), tilt=70, yaw=-3))
    return P


# ================================================================== DECOR
def vases_ribbed():
    """Set of three ribbed stoneware vases (tall bottle, medium amphora-like, low bowl
    vase), glazed, grouped as styled."""
    P = {"ceramic": []}

    def vase(name, pts, ribs, x, y):
        w = 0.006
        pts = _resample(pts, 48)
        out = [(0, 0)] + pts
        inn = [(max(r - w, 0.0), z) for r, z in pts[::-1]][:-1]
        prof = out + inn[:-1] + [(0, w)]
        o = pc.lathe(name, prof, segs=ribs * 6, smooth_angle=60)
        _ribs(o, ribs, 0.06, pts[0][1] + 0.01, pts[-1][1] - 0.02, 0.025)
        o.location = (x, y, 0); pc.apply_tf(o)
        return o
    tall = [(0.05, 0.0), (0.075, 0.03), (0.09, 0.14), (0.085, 0.24), (0.05, 0.30), (0.028, 0.34), (0.025, 0.40), (0.032, 0.42)]
    mid = [(0.06, 0.0), (0.10, 0.04), (0.12, 0.13), (0.10, 0.22), (0.06, 0.26), (0.055, 0.28), (0.062, 0.29)]
    low = [(0.07, 0.0), (0.12, 0.03), (0.14, 0.09), (0.12, 0.14), (0.10, 0.15)]
    P["ceramic"].append(vase("tall", tall, 18, -0.16, 0.05))
    P["ceramic"].append(vase("mid", mid, 22, 0.05, 0.06))
    P["ceramic"].append(vase("low", low, 26, 0.22, -0.06))
    return P


def sculpture_pebbles(n=4, seed=6):
    """Balanced stack of four honed travertine pebbles on a solid-oak block base."""
    rng = np.random.default_rng(seed)
    P = {"stone": [], "wood": []}
    P["wood"].append(pc.box("base", (0.20, 0.14, 0.05), (0, 0, 0.025), 0.004))
    z = 0.05
    sizes = [(0.085, 0.034), (0.07, 0.03), (0.055, 0.026), (0.04, 0.022)]
    for k, (r, h) in enumerate(sizes[:n]):
        s = pc.sphere(f"p{k}", 1.0, (0, 0, 0), 32, (r, r * rng.uniform(0.75, 0.9), h))
        s.rotation_euler = (0, 0, rng.uniform(0, 3)); s.location = (rng.normal(0, 0.006), rng.normal(0, 0.004), z + h - 0.004); pc.apply_tf(s)
        P["stone"].append(s)
        z += 2 * h - 0.008
    return P


def mirror_organic(W=0.90, H=1.10, frame=0.04, depth=0.03, seed=11):
    """Wall mirror with an organic (pebble) outline in a solid-oak frame. Wall at +Y."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, 160, endpoint=False)
    k = 1 + 0.04 * np.sin(2 * a + rng.uniform(0, 6)) + 0.03 * np.sin(3 * a + rng.uniform(0, 6))
    e = 2.4
    x = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / e) * k
    y = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / e) * k
    p = Polygon(list(zip(x, y))).buffer(0)
    b = p.bounds; p = affinity.scale(p, W / (b[2] - b[0]), H / (b[3] - b[1]), origin=(0, 0))
    b = p.bounds; p = affinity.translate(p, -(b[0] + b[2]) / 2, -b[1])
    ring = p.difference(p.buffer(-frame, quad_segs=16))
    P = {"wood": [], "glass": []}
    P["wood"].append(pc.extrude("frame", ring, depth, "XZ", 0.0, bevel=0.006))
    P["glass"].append(pc.extrude("mirror", p.buffer(-frame + 0.006, quad_segs=16), 0.005, "XZ", depth / 2 - 0.012, bevel=0.0))
    P["wood"].append(pc.extrude("back", p.buffer(-frame + 0.004, quad_segs=16), 0.006, "XZ", depth / 2 - 0.004, bevel=0.0))
    return P


def candles_tray(W=0.40, D=0.22):
    """Solid-oak tray with raised rim and three ivory pillar candles of different heights."""
    P = {"wood": [], "candle": []}
    o = sbox(-W / 2 + 0.03, -D / 2 + 0.03, W / 2 - 0.03, D / 2 - 0.03).buffer(0.03, quad_segs=10)
    o = affinity.scale(o, W / (o.bounds[2] - o.bounds[0]), D / (o.bounds[3] - o.bounds[1]))
    P["wood"].append(_ext("floor", o.buffer(-0.002), 0.0, 0.012, 0.002))
    P["wood"].append(_ext("rim", o.difference(o.buffer(-0.012, quad_segs=10)), 0.0, 0.03, 0.002))
    for k, (x, y, r, h) in enumerate(((-0.11, 0.02, 0.040, 0.20), (0.01, -0.02, 0.040, 0.15), (0.12, 0.025, 0.035, 0.10))):
        c = pc.lathe(f"candle{k}", [(0, 0.012), (r - 0.003, 0.012), (r, 0.015), (r, 0.012 + h - 0.006), (r - 0.006, 0.012 + h), (0.004, 0.012 + h - 0.004), (0, 0.012 + h - 0.004)], segs=48, smooth_angle=40)
        c.location = (x, y, 0.0005); pc.apply_tf(c)
        P["candle"].append(c)
    return P
