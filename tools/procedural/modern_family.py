"""Batch 19: the modern family (pure modern, minimal, modern luxury, design schools).
Procedural builders (owned geometry). Each returns {slot: [objects]} in metres, Z up,
front -Y; wall items have the wall at +Y. All designs are original: the mid-century,
Bauhaus and brutalist pieces follow the period's construction and proportions without
copying any named product."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill, _side_frame


# ------------------------------------------------------------------ helpers
def _fillet(pts, r, n=8):
    """Round the interior corners of a 3D polyline with arcs of radius r (tube bends)."""
    P = [np.array(p, float) for p in pts]; out = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]
        u, v = (a - b), (c - b); lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        u, v = u / lu, v / lv
        ang = math.acos(max(-1.0, min(1.0, float(u @ v))))
        if ang > math.pi - 1e-3: out.append(b); continue
        t = min(r / math.tan(ang / 2), 0.45 * lu, 0.45 * lv)
        p0, p1 = b + u * t, b + v * t
        for k in range(n + 1):                                   # quadratic Bezier approximates the arc closely
            s = k / n
            out.append((1 - s) ** 2 * p0 + 2 * (1 - s) * s * b + s ** 2 * p1)
    out.append(P[-1])
    return [tuple(p) for p in out]


def _tube(name, pts, rad, bend=0.04, ring=20):
    q = _fillet(pts, bend)
    return pc.tube(name, q, [rad] * len(q), ring)


def _taper_leg(name, top, foot, r_top, r_foot, segs=20):
    """Round tapered leg from point top to point foot (splayed legs)."""
    top, foot = np.array(top, float), np.array(foot, float)
    pts = [tuple(top + (foot - top) * t) for t in np.linspace(0, 1, 6)]
    rr = list(np.linspace(r_top, r_foot, 6))
    return pc.tube(name, pts, rr, segs)


def _sq_bar(name, a, b, w):
    """Square-section steel bar of width w between points a and b (axis-aligned)."""
    a, b = np.array(a, float), np.array(b, float)
    d = np.abs(b - a)
    size = np.where(d > 1e-9, d + w, w if d[2] > 1e-9 else w * 0.9)   # cross bars slightly slimmer: no coincident faces at joints
    return pc.box(name, tuple(size), tuple((a + b) / 2), 0.0015, 2)


# ================================================================== PURE MODERN: majlis, entrance, kids
def mabkhara_modern(D=0.13, H=0.22):
    """Modern incense burner: a turned cylinder body (smoked oak or concrete) with a shallow
    recess, a spun-metal charcoal bowl and a pierced domed lid."""
    R = D / 2; zb = H - 0.065
    body = pc.lathe("body", [(0, 0), (R - 0.004, 0), (R, 0.004), (R, zb - 0.004), (R - 0.004, zb), (R - 0.016, zb), (R - 0.016, zb - 0.02), (0, zb - 0.02)], 96, smooth_angle=35)
    bowl = pc.lathe("bowl", [(0, zb - 0.02), (R - 0.018, zb - 0.02), (R - 0.006, zb + 0.012), (R - 0.004, zb + 0.016), (R - 0.009, zb + 0.016), (R - 0.02, zb - 0.014), (0, zb - 0.014)], 96, smooth_angle=40)
    lid = pc.lathe("lid", [(R - 0.006, zb + 0.016)] + [((R - 0.006) * math.cos(t), zb + 0.016 + 0.042 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 14)[1:]], 96, smooth_angle=50)
    md = lid.modifiers.new("sol", "SOLIDIFY"); md.thickness = 0.0015; pc.apply_mods(lid)
    for k in range(12):                                         # vertical slots through the dome
        a = 2 * math.pi * k / 12
        cut = pc.box(f"slot{k}", (0.006, 0.03, 0.022), (0, 0, 0), 0.0, 1)
        cut.rotation_euler = (0, 0, a); cut.location = ((R - 0.012) * math.cos(a + math.pi / 2), (R - 0.012) * math.sin(a + math.pi / 2), zb + 0.03)
        pc.apply_tf(cut)
        m = lid.modifiers.new("b", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"; pc.apply_mods(lid)
        bpy.data.objects.remove(cut, do_unlink=True)
    knob = pc.sphere("knob", 0.009, (0, 0, zb + 0.062), 16)
    return {"body": [body], "metal": [bowl, lid, knob]}


def dallah_modern(H=0.28):
    """Modern dallah (Arabic coffee pot): a smooth spun body with a long beak spout and a
    stepped lid, reduced to clean lines; loop handle in wood."""
    prof = [(0, 0), (0.068, 0), (0.072, 0.006)]
    for t in np.linspace(0, 1, 18)[1:]:
        z = 0.006 + t * 0.15
        prof.append((0.072 - 0.034 * (t ** 1.4), z))
    prof += [(0.036, 0.17), (0.031, 0.18), (0.044, 0.19), (0.046, 0.195), (0.03, 0.215), (0.022, 0.23), (0.018, 0.24)]
    prof += [(0.0, 0.24)]
    body = pc.lathe("body", prof, 96, smooth_angle=30)
    fin = pc.lathe("finial", [(0, 0.24), (0.008, 0.24), (0.012, 0.25), (0.006, H - 0.006), (0, H)], 32, smooth_angle=60)
    sp = [(0.0, -0.06, 0.05), (0.0, -0.085, 0.10), (0.0, -0.12, 0.165), (0.0, -0.165, 0.205)]
    spout = pc.tube("spout", sp, [0.013, 0.010, 0.007, 0.0045], 20)
    hp = [(0.0, 0.05, 0.05), (0.0, 0.10, 0.07), (0.0, 0.115, 0.13), (0.0, 0.09, 0.185), (0.0, 0.04, 0.19)]
    q = _fillet(hp, 0.03)
    handle = pc.tube("handle", q, [0.0075] * len(q), 16)
    return {"metal": [body, fin, spout], "handle": [handle]}


def coffee_set_tray(W=0.50, D=0.32, cups=6):
    """Majlis coffee service: a rimmed rectangular tray, six handleless finjan cups and a
    slim vacuum flask with a matt cap."""
    P = {"tray": [], "ceramic": [], "metal": []}
    outer = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.03)
    P["tray"].append(_ext("base", outer, 0, 0.012, 0.002))
    P["tray"].append(_ext("rim", outer.difference(outer.buffer(-0.012)), 0.008, 0.035, 0.002))
    cup = [(0, 0.0125), (0.021, 0.0125), (0.024, 0.0165), (0.031, 0.05), (0.028, 0.05), (0.021, 0.0195), (0, 0.0195)]
    for k in range(cups):
        x = -W / 2 + 0.07 + (k % 3) * 0.075; y = -D / 2 + 0.08 + (k // 3) * 0.08
        o = pc.lathe(f"cup{k}", cup, 48, smooth_angle=50); o.location = (x, y, 0); pc.apply_tf(o)
        P["ceramic"].append(o)
    fx, fy = W / 2 - 0.11, 0.0
    fl = pc.lathe("flask", [(0, 0.0125), (0.05, 0.0125), (0.055, 0.02), (0.055, 0.24), (0.04, 0.27), (0.03, 0.275), (0, 0.275)], 64, smooth_angle=40)
    cap = pc.lathe("cap", [(0, 0.268), (0.034, 0.268), (0.034, 0.31), (0.03, 0.315), (0, 0.315)], 64, smooth_angle=40)
    for o in (fl, cap): o.location = (fx, fy, 0); pc.apply_tf(o)
    P["metal"].append(fl); P["ceramic"].append(cap)
    return P


def console_sled(W=1.40, D=0.38, H=0.78, t=0.04, bar=0.02):
    """Entrance console: a thick smoked-oak top and a low shelf on two black steel sled
    frames (square tube) joined by a rear stretcher."""
    P = {"wood": [], "metal": []}
    P["wood"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.003, 2))
    P["wood"].append(pc.box("shelf", (W - 0.16, D - 0.06, 0.025), (0, 0, 0.16), 0.002, 2))
    for s in (-1, 1):
        x = s * (W / 2 - 0.10)
        y0, y1 = -D / 2 + 0.03, D / 2 - 0.03
        for y in (y0, y1):
            P["metal"].append(_sq_bar(f"post{s}{y:.2f}", (x, y, bar / 2), (x, y, H - t - bar / 2), bar))
        P["metal"].append(_sq_bar(f"foot{s}", (x, y0, bar / 2), (x, y1, bar / 2), bar))
        P["metal"].append(_sq_bar(f"head{s}", (x, y0, H - t - bar / 2), (x, y1, H - t - bar / 2), bar))
        P["metal"].append(_sq_bar(f"rail{s}", (x, y0, 0.16 - 0.0125 - bar / 2), (x, y1, 0.16 - 0.0125 - bar / 2), bar))
    P["metal"].append(_sq_bar("stretch", (-(W / 2 - 0.10), D / 2 - 0.03, H - t - bar / 2), ((W / 2 - 0.10), D / 2 - 0.03, H - t - bar / 2), bar))
    return P


def coat_stand_frame(W=0.90, D=0.38, H=1.75, bar=0.02):
    """Hall rack: black steel frame with a top shelf, hanging rail with hooks and a slatted
    oak shoe shelf at the foot."""
    P = {"metal": [], "wood": []}
    for s in (-1, 1):
        x = s * W / 2
        for y in (-D / 2, D / 2):
            P["metal"].append(_sq_bar(f"post{s}{y}", (x, y, bar / 2), (x, y, H - bar / 2), bar))
        for z in (bar / 2, 0.30, H - 0.03, H - bar / 2):
            P["metal"].append(_sq_bar(f"cross{s}{z:.2f}", (x, -D / 2, z), (x, D / 2, z), bar))
    P["metal"].append(pc.tube("rail", [(-W / 2, 0, H - 0.18), (W / 2, 0, H - 0.18)], [0.012, 0.012], 20))
    for k in range(3):
        x = -W / 2 + 0.12 + k * (W - 0.24) / 2
        P["metal"].append(_tube(f"hook{k}", [(x, 0, H - 0.17), (x, 0, H - 0.30), (x, -0.05, H - 0.30)], 0.004, 0.02, 10))
    for k in range(5):
        y = -D / 2 + 0.03 + k * (D - 0.06) / 4
        P["wood"].append(pc.box(f"slat{k}", (W - bar, 0.055, 0.02), (0, y, 0.30 + 0.02), 0.002, 2))
    P["wood"].append(pc.box("topshelf", (W + 0.02, D + 0.02, 0.025), (0, 0, H + 0.0125), 0.002, 2))
    return P


def bed_kid_cabin(mw=0.90, ml=1.90, plinth=0.30, head_h=0.78, mat_h=0.16):
    """Child's cabin bed: lacquered plinth with two deep drawers on the long side, a flat
    headboard with radiused top corners, mattress and made bedding."""
    P = {"wood": [], "drawer": [], "bedding": []}
    W, L = mw + 0.06, ml + 0.06
    y0 = -L / 2
    P["wood"].append(pc.box("plinth", (W, L, plinth), (0, 0, plinth / 2), 0.004, 2))
    hb = _soft(sbox(-W / 2, 0, W / 2, head_h), 0.0).union(sbox(-W / 2, 0, W / 2, head_h - 0.12))
    hb = sbox(-W / 2, 0, W / 2, head_h - 0.10).union(Point(-W / 2 + 0.10, head_h - 0.10).buffer(0.10, quad_segs=12)).union(
        Point(W / 2 - 0.10, head_h - 0.10).buffer(0.10, quad_segs=12)).union(sbox(-W / 2 + 0.10, 0, W / 2 - 0.10, head_h))
    P["wood"].append(pc.extrude("head", hb, 0.03, "XZ", L / 2 - 0.015, bevel=0.004))
    dl = (L - 0.18) / 2
    for k in range(2):
        cy = y0 + 0.06 + dl / 2 + k * (dl + 0.02)
        P["drawer"].append(pc.box(f"drw{k}", (0.02, dl, plinth - 0.06), (-W / 2 - 0.008, cy, plinth / 2), 0.003, 2))
        P["drawer"].append(pc.box(f"pull{k}", (0.004, 0.14, 0.022), (-W / 2 - 0.02, cy, plinth - 0.06), 0.001, 1))
    m, ws = pc.soft_box("mattress", (mw, ml, mat_h), (0, -0.015, plinth + mat_h / 2), 0.03, 6, 0.006, 0.004, welts=False)
    P["bedding"].append(m)
    d, _ = pc.soft_box("duvet", (mw + 0.05, ml * 0.70, 0.06), (0, -L / 2 + ml * 0.35 + 0.02, plinth + mat_h + 0.02), 0.03, 6, 0.01, 0.004, welts=False)
    P["bedding"].append(d)
    pw, _ = pc.soft_box("pillow", (mw * 0.72, 0.38, 0.12), (0, L / 2 - 0.26, plinth + mat_h + 0.05), 0.05, 6, 0.03, 0.006, welts=False)
    P["bedding"].append(pw)
    return P


# ================================================================== DESIGN SCHOOLS: mid-century
def sideboard_mcm(W=1.80, D=0.45, H=0.76, leg_h=0.20, doors=4):
    """Mid-century sideboard: walnut case with four sliding-look flush doors cut with
    vertical finger grooves, set on four splayed tapered legs under a recessed apron."""
    P = {"wood": [], "legs": []}
    ch = H - leg_h
    P["wood"].append(pc.box("case", (W, D, ch), (0, 0, leg_h + ch / 2), 0.004, 2))
    dw = (W - 0.04) / doors
    for k in range(doors):
        x = -W / 2 + 0.02 + dw * (k + 0.5)
        P["wood"].append(pc.box(f"door{k}", (dw - 0.004, 0.018, ch - 0.06), (x, -D / 2 - 0.006, leg_h + ch / 2), 0.002, 2))
        gx = x + (dw / 2 - 0.06) * (1 if k % 2 == 0 else -1)
        P["legs"].append(pc.box(f"groove{k}", (0.012, 0.004, ch * 0.42), (gx, -D / 2 - 0.016, leg_h + ch * 0.55), 0.001, 1))
    P["wood"].append(pc.box("apron", (W - 0.20, D - 0.10, 0.04), (0, 0, leg_h - 0.02), 0.002, 2))
    for sx in (-1, 1):
        for sy in (-1, 1):
            top = (sx * (W / 2 - 0.16), sy * (D / 2 - 0.10), leg_h - 0.01)
            foot = (sx * (W / 2 - 0.11), sy * (D / 2 - 0.06), 0.0)
            P["legs"].append(_taper_leg(f"leg{sx}{sy}", top, foot, 0.019, 0.011))
    return P


def armchair_mcm(W=0.74, D=0.80, H=0.78, seat_h=0.40):
    """Mid-century lounge chair: solid teak side frames whose legs run up into flat floating
    arms, two seat rails, loose seat and back cushions on a slanted back."""
    P = {"wood": [], "cushion": []}
    for s in (-1, 1):
        x = s * (W / 2 - 0.025)
        P["wood"].append(_side_frame(f"side{s}", [(-D / 2 + 0.06, 0.0), (-D / 2 + 0.09, 0.56), (-D / 2 + 0.02, 0.58), (D / 2 - 0.10, 0.58)], 0.04, x, 0.045))
        P["wood"].append(_side_frame(f"rear{s}", [(D / 2 - 0.08, 0.0), (D / 2 - 0.12, 0.56)], 0.04, x, 0.045))
    for y, z in ((-D / 2 + 0.10, seat_h - 0.12), (D / 2 - 0.16, seat_h - 0.16)):
        P["wood"].append(pc.box(f"rail{y:.2f}", (W - 0.07, 0.04, 0.05), (0, y, z), 0.003, 2))
    bk = pc.box("backrail", (W - 0.07, 0.035, 0.05), (0, 0, 0), 0.003, 2)
    bk.rotation_euler = (math.radians(-18), 0, 0); bk.location = (0, D / 2 - 0.06, H - 0.04); pc.apply_tf(bk); P["wood"].append(bk)
    c, ws = pc.soft_box("seat", (W - 0.10, D - 0.20, 0.13), (0, -0.04, seat_h - 0.06), 0.03, 7, 0.016, 0.006, welts=True)
    P["cushion"] += [c] + ws
    b, wb = pc.soft_box("back", (W - 0.12, 0.12, 0.46), (0, 0, 0), 0.03, 7, 0.02, 0.006, welts=True)
    for o in [b] + wb:
        o.rotation_euler = (math.radians(-18), 0, 0); o.location = (0, D / 2 - 0.14, seat_h + 0.20); pc.apply_tf(o)
    P["cushion"] += [b] + wb
    return P


def sofa_mcm(W=2.10, D=0.84, H=0.80, seat_h=0.42, leg_h=0.17, arm_w=0.10, seats=3):
    """Mid-century three-seater: slim upholstered shell with thin square arms and a tight
    buttoned back, three loose seat cushions, on splayed tapered walnut legs."""
    P = {"fabric": [], "cushion": [], "legs": []}
    zb = leg_h; zd = seat_h - 0.13
    P["fabric"].append(pc.box("base", (W - 2 * arm_w + 0.02, D - 0.01, zd - zb), (0, 0, (zb + zd) / 2), 0.02, 3))
    for s in (-1, 1):
        P["fabric"].append(pc.box(f"arm{s}", (arm_w, D, 0.64 - zb), (s * (W - arm_w) / 2, 0, (zb + 0.64) / 2), 0.025, 3))
    bk, bw = pc.soft_box("backpanel", (W - 2 * arm_w, 0.15, H - zd), (0, 0, 0), 0.03, 8, 0.012, 0.004, welts=False)
    bk.rotation_euler = (math.radians(-8), 0, 0); bk.location = (0, D / 2 - 0.09, (zd + H) / 2); pc.apply_tf(bk)
    P["fabric"].append(bk)
    sw = (W - 2 * arm_w) / seats
    for k in range(seats):
        cx = -W / 2 + arm_w + sw * (k + 0.5)
        c, ws = pc.soft_box(f"seat{k}", (sw - 0.008, D - 0.20, seat_h - zd), (cx, -0.08, (zd + seat_h) / 2), 0.03, 7, 0.016, 0.006, welts=True)
        P["cushion"] += [c] + ws
        for z in (zd + 0.17, zd + 0.30):
            bt = pc.sphere(f"btn{k}{z:.2f}", 0.009, (cx, D / 2 - 0.17 - (z - zd) * 0.14, z), 12, (1, 0.5, 1))
            P["cushion"].append(bt)
    for sx in (-1, 1):
        for sy in (-1, 1):
            top = (sx * (W / 2 - 0.12), sy * (D / 2 - 0.10), zb + 0.005)
            foot = (sx * (W / 2 - 0.07), sy * (D / 2 - 0.05), 0.0)
            P["legs"].append(_taper_leg(f"leg{sx}{sy}", top, foot, 0.018, 0.010))
    return P


def coffee_mcm(W=1.20, D=0.62, H=0.40, top_t=0.03):
    """Mid-century coffee table: surfboard (elongated ellipse) solid top with a softened
    edge on four splayed tapered legs."""
    P = {"wood": []}
    pts = [(W / 2 * math.copysign(abs(math.cos(t)) ** 0.7, math.cos(t)), D / 2 * math.copysign(abs(math.sin(t)) ** 0.7, math.sin(t))) for t in np.linspace(0, 2 * math.pi, 120, endpoint=False)]
    P["wood"].append(_ext("top", Polygon(pts), H - top_t, H, 0.008))
    for sx in (-1, 1):
        for sy in (-1, 1):
            top = (sx * W * 0.30, sy * D * 0.24, H - top_t + 0.002)
            foot = (sx * W * 0.36, sy * D * 0.32, 0.0)
            P["wood"].append(_taper_leg(f"leg{sx}{sy}", top, foot, 0.019, 0.011))
    return P


def floor_lamp_cone(H=1.55):
    """Mid-century floor lamp: walnut tripod, slim black stem and a tilting black metal cone
    shade with a white interior."""
    P = {"wood": [], "metal": [], "shade": [], "bulb": []}
    zc = 0.62
    for k in range(3):
        a = math.radians(90 + 120 * k)
        P["wood"].append(_taper_leg(f"leg{k}", (0.02 * math.cos(a), 0.02 * math.sin(a), zc), (0.26 * math.cos(a), 0.26 * math.sin(a), 0.0), 0.014, 0.009))
    P["wood"].append(pc.cyl("hub", 0.03, 0.06, (0, 0, zc - 0.03), 32, 0.003))
    top = H - 0.03
    P["metal"].append(pc.cyl("stem", 0.008, top - zc - 0.03, (0, 0, zc + 0.03), 16, 0.0))
    prof = [(0.0, 0.03), (0.022, 0.028), (0.03, 0.0), (0.16, -0.20), (0.158, -0.202), (0.028, -0.002), (0.0, -0.002)]   # cone opening downward, closed top cap
    sh = pc.lathe("shade", prof, 96, smooth_angle=60)
    sh_in = pc.lathe("shade_in", [(0.156, -0.199), (0.0275, -0.004)], 96, smooth_angle=60)
    bulb = pc.sphere("bulb", 0.03, (0, 0, -0.06), 20)
    for o in (sh, sh_in, bulb):
        o.rotation_euler = (math.radians(-40), 0, 0); o.location = (0, -0.03, top); pc.apply_tf(o)
    P["metal"].append(sh); P["shade"].append(sh_in); P["bulb"].append(bulb)
    P["metal"].append(pc.sphere("joint", 0.014, (0, -0.012, top - 0.004), 16))
    return P


# ================================================================== DESIGN SCHOOLS: Bauhaus
def chair_cantilever(W=0.47, D=0.56, H=0.82, seat_h=0.45, r=0.0125):
    """Bauhaus-school cantilever side chair: one continuous bent chrome tube (floor runner,
    front bend, seat rails, back uprights) with stitched black leather sling seat and back."""
    P = {"metal": [], "leather": []}
    x = W / 2 - r; yb, yf = D / 2 - 0.06, -D / 2 + 0.02
    path = []
    for s in (-1, 1):
        side = [(s * x, yb + 0.04, H), (s * x, yb, seat_h + 0.01), (s * x, yf, seat_h), (s * x, yf - 0.02, r), (s * x, yb, r)]
        path += side if s == -1 else side[::-1]
    q = _fillet(path, 0.06, 10)
    P["metal"].append(pc.tube("frame", q, [r] * len(q), 20))
    seat = pc.box("seat", (W - 2 * r - 0.01, yb - yf - 0.02, 0.012), ((0, (yb + yf) / 2, seat_h + 0.008)), 0.004, 3)
    P["leather"].append(seat)
    bk = pc.box("back", (W - 2 * r - 0.01, 0.012, 0.22), (0, 0, 0), 0.004, 3)
    bk.rotation_euler = (math.radians(-10), 0, 0); bk.location = (0, yb + 0.03, H - 0.14); pc.apply_tf(bk)
    P["leather"].append(bk)
    return P


def sofa_tube(W=1.90, D=0.82, H=0.72, seat_h=0.42, r=0.014):
    """Bauhaus-school sofa: black leather box body with two loose seat cushions, standing on
    two bent chrome sled runners."""
    P = {"metal": [], "leather": []}
    zb = 0.10
    P["leather"].append(pc.box("base", (W - 0.26, D - 0.17, seat_h - 0.12 - zb), (0, -0.075, (zb + seat_h - 0.12) / 2), 0.02, 3))
    P["leather"].append(pc.box("back", (W, 0.16, H - zb), (0, D / 2 - 0.08, (zb + H) / 2), 0.02, 3))
    for s in (-1, 1):
        P["leather"].append(pc.box(f"arm{s}", (0.14, D - 0.15, 0.60 - zb - 0.004), (s * (W / 2 - 0.072), -0.075, (zb + 0.60) / 2 - 0.002), 0.02, 3))
    for k in range(2):
        cx = (k - 0.5) * (W - 0.28) / 2
        c, ws = pc.soft_box(f"seat{k}", ((W - 0.28) / 2 - 0.006, D - 0.18, 0.12), (cx, -0.08, seat_h - 0.06), 0.02, 6, 0.01, 0.005, welts=True)
        P["leather"] += [c] + ws
    for s in (-1, 1):
        x = s * (W / 2 - 0.10)
        q = _fillet([(x, -D / 2 + 0.06, zb), (x, -D / 2 + 0.02, r), (x, D / 2 - 0.02, r), (x, D / 2 - 0.06, zb)], 0.05, 10)
        P["metal"].append(pc.tube(f"runner{s}", q, [r] * len(q), 20))
    return P


def side_tube(Dt=0.46, H=0.55, r=0.011):
    """Bauhaus-school side table: smoked glass disc on a three-leg chrome tube frame bent
    from a single ring at the floor."""
    P = {"metal": [], "glass": []}
    R = Dt / 2 - 0.03
    P["metal"].append(pc.tube("ring", [(R * math.cos(t), R * math.sin(t), r) for t in np.linspace(0, 2 * math.pi, 73)], [r] * 73, 16))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        q = _fillet([(R * math.cos(a), R * math.sin(a), r), (R * math.cos(a), R * math.sin(a), H - 0.03), (0.6 * R * math.cos(a), 0.6 * R * math.sin(a), H - 0.012)], 0.03, 8)
        P["metal"].append(pc.tube(f"leg{k}", q, [r] * len(q), 16))
    P["glass"].append(pc.cyl("top", Dt / 2, 0.010, (0, 0, H - 0.01), 96, 0.002))
    return P


def nest_tube(W=0.56, D=0.40, H=0.50, n=3, r=0.010):
    """Bauhaus-school nesting tables: three lacquered tops on bent chrome U-frames, each
    smaller and lower, so they slide inside one another."""
    P = {"metal": []}
    for k in range(n):
        w, d, h = W - 0.06 * k, D - 0.02 * k, H - 0.045 * k
        x0 = -0.09 * k
        slot = f"top_{'abc'[k]}"
        P[slot] = [pc.box(f"top{k}", (w, d, 0.018), (x0, 0, h - 0.009), 0.003, 2)]
        for s in (-1, 1):
            xs = x0 + s * (w / 2 - 0.02)
            q = _fillet([(xs, -d / 2 + 0.03, r), (xs, -d / 2 + 0.03, h - 0.018 - r), (xs, d / 2 - 0.03, h - 0.018 - r), (xs, d / 2 - 0.03, r)], 0.03, 8)
            P["metal"].append(pc.tube(f"frame{k}{s}", q, [r] * len(q), 16))
    return P


# ================================================================== DESIGN SCHOOLS: brutalist
def coffee_concrete(W=1.20, D=0.70, H=0.33):
    """Brutalist coffee table: a cast-concrete slab resting off-centre on a lower block, so
    one end cantilevers; edges eased, not rounded."""
    P = {"concrete": []}
    P["concrete"].append(pc.box("block", (W * 0.55, D * 0.78, H - 0.076), (-W * 0.16, 0.02, (H - 0.076) / 2), 0.004, 2))
    P["concrete"].append(pc.box("slab", (W, D, 0.08), (0, 0, H - 0.04), 0.004, 2))
    return P


def console_concrete(W=1.40, D=0.36, H=0.80, top_t=0.07):
    """Brutalist console: a thick concrete top on a single concrete pier set off-centre, with
    a smoked-oak shelf passing through the pier."""
    P = {"concrete": [], "wood": []}
    P["concrete"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004, 2))
    P["concrete"].append(pc.box("pier", (0.26, D - 0.04, H - top_t + 0.004), (W * 0.18, 0, (H - top_t + 0.004) / 2), 0.004, 2))
    P["wood"].append(pc.box("shelf", (W * 0.80, D - 0.08, 0.035), (-W * 0.02, 0, 0.30), 0.002, 2))
    return P


def pedestal_concrete(S=0.40, H=0.50):
    """Brutalist side table / plinth: two stacked concrete blocks, the upper turned 45
    degrees and slightly larger, read as solid mass."""
    P = {"concrete": []}
    P["concrete"].append(pc.box("lower", (S * 0.78, S * 0.78, H - 0.116), (0, 0, (H - 0.116) / 2), 0.004, 2))
    up = pc.box("upper", (S * 0.72, S * 0.72, 0.12), (0, 0, 0), 0.004, 2)
    up.rotation_euler = (0, 0, math.radians(45)); up.location = (0, 0, H - 0.06); pc.apply_tf(up)
    P["concrete"].append(up)
    return P


def sofa_block(W=2.40, D=1.00, H=0.70, seat_h=0.42, plinth=0.12):
    """Brutalist block sofa: heavy rectilinear upholstered mass (thick back and arms, two
    deep seat cushions) on a cast-concrete plinth."""
    P = {"fabric": [], "cushion": [], "concrete": []}
    P["concrete"].append(pc.box("plinth", (W, D, plinth), (0, 0, plinth / 2), 0.004, 2))
    zd = seat_h - 0.16
    pz = plinth - 0.003                                                    # upholstery sits into the plinth: no coincident faces
    P["fabric"].append(pc.box("deck", (W - 0.52, D - 0.27, zd - pz), (0, -0.135, (zd + pz) / 2), 0.012, 3))
    P["fabric"].append(pc.box("back", (W - 0.006, 0.26, H - pz), (0, D / 2 - 0.133, (pz + H) / 2), 0.015, 3))
    for s in (-1, 1):
        P["fabric"].append(pc.box(f"arm{s}", (0.25, D - 0.262, 0.58 - pz), (s * (W / 2 - 0.128), -0.131, (pz + 0.58) / 2), 0.015, 3))
    for k in range(2):
        cx = (k - 0.5) * (W - 0.50) / 2
        c, ws = pc.soft_box(f"seat{k}", ((W - 0.50) / 2 - 0.006, D - 0.27, seat_h - zd), (cx, -0.13, (zd + seat_h) / 2), 0.02, 7, 0.01, 0.004, welts=False)
        P["cushion"].append(c)
    return P


# ================================================================== FUTURISTIC / MONOCHROME / LUXURY
def sofa_blob(W=2.50, D=1.05, H=0.74, seat_h=0.40):
    """Futuristic sofa: one continuous high-gloss lacquered shell (moulded composite) whose
    back sweeps down into rounded arms, with a fitted upholstered seat pad and two bolsters."""
    P = {"shell": [], "cushion": []}
    plan = _pill(W, D)
    inner = affinity.translate(_pill(W - 0.36, D - 0.20), 0, -0.10)
    ring = plan.difference(inner.union(sbox(-W / 2 + 0.30, -D, W / 2 - 0.30, -D / 2 + 0.12)))
    ring = _soft(ring, 0.05)                                         # ring is 0.18-0.20 thick: keep bevel well under half of it
    base = _ext("base", plan.buffer(-0.08), 0.012, seat_h - 0.098, 0.05)
    shell = _ext("shell", ring, 0.0, H, 0.03)
    P["shell"] += [base, shell]
    seat = _soft(plan.buffer(-0.02).intersection(inner.buffer(0.04)), 0.12)
    P["cushion"].append(_ext("seat", seat, seat_h - 0.10, seat_h, 0.045))
    for s in (-1, 1):
        b = pc.tube(f"bolster{s}", [(s * 0.15, D / 2 - 0.30, seat_h + 0.10), (s * (W / 2 - 0.55), D / 2 - 0.30, seat_h + 0.10)], [0.10, 0.10], 32)
        P["cushion"].append(b)
    return P


def coffee_ring(Dt=1.00, H=0.34):
    """Futuristic coffee table: a gloss-lacquered disc top floating on an open drum ring
    (moulded composite) set well in from the edge, with a recessed shadow gap between them."""
    R = Dt / 2
    ring = Point(0, 0).buffer(0.34, quad_segs=48).difference(Point(0, 0).buffer(0.25, quad_segs=48))
    P = {"shell": []}
    P["shell"].append(_ext("ring", ring, 0.0, H - 0.045, 0.02))
    P["shell"].append(pc.cyl("gap", 0.30, 0.016, (0, 0, H - 0.047), 96, 0.0))
    P["shell"].append(pc.lathe("top", [(0, H - 0.032), (R - 0.02, H - 0.032), (R, H - 0.02), (R - 0.004, H), (0, H)], 128, smooth_angle=35))
    return P


def chair_pod(W=0.86, D=0.80, H=0.74, seat_h=0.40):
    """Futuristic lounge chair: a rounded gloss shell (moulded composite) on a polished disc
    base with a swivel column, upholstered inner seat and back pad."""
    P = {"shell": [], "cushion": [], "metal": []}
    yc = 0.06; R = W / 2
    arc = [(R * math.cos(a), yc + R * 0.95 * math.sin(a)) for a in np.linspace(math.radians(-25), math.radians(205), 64)]
    plan = LineString(arc).buffer(0.06, cap_style=1, join_style=1, quad_segs=12)
    P["shell"].append(_ext("wall", _soft(plan, 0.05), 0.20, H, 0.035))
    P["shell"].append(_ext("tub", Point(0, yc).buffer(R - 0.03, quad_segs=48), 0.206, seat_h - 0.08, 0.05))
    P["cushion"].append(_ext("seat", _soft(Point(0, yc - 0.02).buffer(R - 0.09, quad_segs=48), 0.05), seat_h - 0.08, seat_h, 0.035))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.30, 0), (0.305, 0.006), (0.29, 0.014), (0.05, 0.03), (0.04, 0.032), (0, 0.032)], 96, smooth_angle=30))
    P["metal"].append(pc.cyl("column", 0.035, 0.20 - 0.032, (0, 0, 0.032), 32, 0.002))
    return P


def pendant_rings(D=0.80, drop=1.0):
    """LED ring pendant: two slim aluminium rings (80 and 56 cm) with opal diffusers on the
    underside, hung at staggered heights on steel wires from a round canopy."""
    P = {"metal": [], "glass": []}
    for k, (Dk, z) in enumerate(((D, 0.0), (D * 0.7, 0.14))):
        R = Dk / 2
        P["metal"].append(pc.lathe(f"ring{k}", [(R - 0.02, z + 0.004), (R + 0.002, z + 0.004), (R + 0.002, z + 0.03), (R - 0.02, z + 0.03), (R - 0.02, z + 0.004)], 160, smooth_angle=20))
        P["glass"].append(pc.lathe(f"diff{k}", [(R - 0.019, z), (R + 0.001, z), (R + 0.001, z + 0.004), (R - 0.019, z + 0.004), (R - 0.019, z)], 160, smooth_angle=20))
    top = 0.14 + drop
    for k in range(3):
        a = math.radians(90 + 120 * k)
        for Rk, z in ((D / 2 - 0.01, 0.03), (D * 0.35 - 0.01, 0.17)):
            P["metal"].append(pc.tube(f"wire{k}{z}", [(Rk * math.cos(a), Rk * math.sin(a), z), (0.03 * math.cos(a), 0.03 * math.sin(a), top - 0.03)], [0.0008, 0.0008], 6))
    P["metal"].append(pc.lathe("canopy", [(0, top), (0.08, top), (0.08, top - 0.025), (0.075, top - 0.03), (0, top - 0.03)], 64))
    return P


def console_gloss(W=1.40, D=0.38, H=0.80, t=0.03, r=0.03):
    """Monochrome waterfall console: one folded slab of high-gloss lacquer (top and two
    sides with radiused bends) and a recessed lower shelf."""
    P = {"body": []}
    path = LineString([(-W / 2 + t / 2, 0.0), (-W / 2 + t / 2, H - t / 2), (W / 2 - t / 2, H - t / 2), (W / 2 - t / 2, 0.0)])
    shape = path.buffer(t / 2, cap_style=2, join_style=1, quad_segs=12)          # round outer bend, radius t/2
    shape = _soft(shape, 0.006).intersection(sbox(-W / 2, 0, W / 2, H))           # small inner radius too
    P["body"].append(pc.extrude("fold", shape, D, "XZ", 0.0, bevel=0.0))
    P["body"].append(pc.box("shelf", (W - 2 * t - 0.002, D - 0.05, 0.022), (0, 0.02, 0.22), 0.002, 2))   # 1 mm clear of the sides (fixed on hidden pins)
    return P


def coffee_plinth_walnut(W=1.30, D=0.75, H=0.32, top_t=0.05):
    """Quiet-luxury coffee table: solid walnut top with a slim shadow gap over a recessed
    walnut plinth, bevelled underside so the top reads thin."""
    P = {"wood": []}
    top = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.05)
    P["wood"].append(_ext("top", top, H - top_t, H, 0.006))
    P["wood"].append(_ext("plinth", _soft(sbox(-W / 2 + 0.12, -D / 2 + 0.10, W / 2 - 0.12, D / 2 - 0.10), 0.03), 0.0, H - top_t - 0.012, 0.004))
    P["wood"].append(_ext("shadow", _soft(sbox(-W / 2 + 0.16, -D / 2 + 0.14, W / 2 - 0.16, D / 2 - 0.14), 0.03), H - top_t - 0.013, H - top_t + 0.001, 0.0))
    return P


def shoe_cabinet_flush(W=1.00, D=0.25, H=1.20, plinth=0.08, n=3):
    """Modern slim shoe cabinet: handleless flush tilt-out fronts with a routed finger pull
    along each top edge, on a recessed plinth; wall-fixed."""
    P = {"body": [], "drawer": [], "handle": []}
    ch = H - plinth
    P["body"].append(pc.box("case", (W, D - 0.02, ch), (0, 0.01, plinth + ch / 2), 0.002, 2))
    P["body"].append(pc.box("plinth", (W - 0.06, D - 0.06, plinth), (0, 0.02, plinth / 2), 0.001, 1))
    fh = (ch - 0.006 * (n + 1)) / n
    for k in range(n):
        z0 = plinth + 0.006 + k * (fh + 0.006)
        P["drawer"].append(pc.box(f"front{k}", (W - 0.006, 0.019, fh - 0.022), (0, -D / 2 + 0.0095 - 0.0005, z0 + (fh - 0.022) / 2), 0.0015, 2))
        P["handle"].append(pc.box(f"pull{k}", (W - 0.006, 0.012, 0.018), (0, -D / 2 + 0.012, z0 + fh - 0.011), 0.001, 1))
    return P
