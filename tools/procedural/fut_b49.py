"""Batch 49: futuristic, first set. Moulded gloss shells, chrome, opal LED lines, floating bases.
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
from modern_b36 import _bedding


def _rrect(w, d, r, cx=0.0, cy=0.0):
    return sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2).buffer(-r, quad_segs=12).buffer(r, quad_segs=12)


def _oval(w, d, cx=0.0, cy=0.0):
    return affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=64), w / 2, d / 2), cx, cy)


def _ring(name, R, r, z=0.0, n=96, ring=14):
    """Closed circular tube of centre radius R and section radius r in the XY plane at height z."""
    pts = [(R * math.cos(2 * math.pi * k / n), R * math.sin(2 * math.pi * k / n), z) for k in range(n + 1)]
    return pc.tube(name, pts, [r] * (n + 1), ring, cap=False)


def _loop(name, geom, r, plane="YZ", off=0.0, ring=14):
    """Closed tube following the outline of a shapely polygon drawn in a vertical plane."""
    c = list(geom.exterior.coords)
    if plane == "YZ": pts = [(off, u, v) for u, v in c]
    else: pts = [(u, off, v) for u, v in c]
    return pc.tube(name, pts, [r] * len(pts), ring, cap=False)


def _band(pts, t):
    """A smooth thick ribbon along a polyline (2D), as a polygon."""
    return LineString(pts).buffer(t, quad_segs=12, join_style=1)


def _smooth_pts(pts, it=3, closed=False):
    p = np.array(pts, float)
    for _ in range(it):
        q = [p[0]] if not closed else []
        rng = range(len(p) - (0 if closed else 1))
        for i in rng:
            a, b = p[i], p[(i + 1) % len(p)]
            q += [0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b]
        if not closed: q.append(p[-1])
        p = np.array(q)
    return [tuple(x) for x in p]


# ================================================================== LIVING
def sofa_shell_curve(W=2.40, D=0.95, H=0.72, seat_h=0.42):
    """Sofa: one continuous moulded shell with rounded corners forms the back and arms, on a deeply
    recessed plinth so it seems to float; loose seat and back cushions inside."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.09; arm = 0.18; back = 0.20
    outer = _rrect(W, D, 0.34)
    inner = _rrect(W - 2 * arm, D - back, 0.06, 0, -back / 2).union(sbox(-(W / 2 - arm), -D, W / 2 - arm, -back / 2))
    shell = _soft(outer.difference(inner), 0.02)
    P["shell"].append(_ext("shell", shell, zb, H, 0.015))
    P["shell"].append(_ext("deck", _rrect(W - 2 * arm - 0.004, D - back - 0.01, 0.05, 0, -back / 2 - 0.005), zb, seat_h - 0.13, 0.008))
    P["base"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.20), 0.0, zb + 0.002, 0.004))
    sd = D - back - 0.015
    c, ws = pc.soft_box("seat", (W - 2 * arm - 0.01, sd, 0.13), (0, -back / 2 - 0.0075, seat_h - 0.065), 0.04, 8, 0.012, 0.004, False)
    P["fabric"].append(c)
    n = 2 if W < 2.6 else 3; cw = (W - 2 * arm - 0.02) / n
    for k in range(n):
        x = -(W / 2 - arm - 0.01) + cw * (k + 0.5)
        b, _ = pc.soft_box(f"bk{k}", (cw - 0.01, 0.17, H - seat_h + 0.01), (x, D / 2 - back - 0.10, seat_h + (H - seat_h + 0.01) / 2 + 0.002), 0.05, 8, 0.015, 0.004, False)
        P["fabric"].append(b)
    return P


def armchair_ribbon_lounge(W=0.78, D=0.86, H=0.76, seat_h=0.38):
    """Lounge chair: a single moulded ribbon loop forms runner, rear support, back and seat in one
    line; upholstered seat and back pads follow it."""
    P = {"shell": [], "fabric": []}
    t = 0.018
    yb, yf = D / 2 - 0.06, -D / 2 + 0.06
    zs = seat_h - 0.07
    pts = [(yf + 0.06, t), (yb - 0.08, t), (yb, 0.10), (yb, H - 0.12), (yb - 0.05, H - t),
           (yb - 0.12, H - 0.10), (yb - 0.20, zs + 0.05), (yb - 0.26, zs), (yf + 0.04, zs), (yf - 0.02, zs - 0.06), (yf + 0.06, t)]
    ring_ = Polygon(_smooth_pts(pts[:-1], 3, True))
    band = ring_.buffer(t, quad_segs=12).difference(ring_.buffer(-t, quad_segs=12))
    P["shell"].append(pc.extrude("ribbon", band, W, "YZ", 0.0, 0.006))
    c, _ = pc.soft_box("seat", (W - 0.06, yb - 0.26 - yf - 0.02, 0.07), (0, (yb - 0.26 + yf) / 2 - 0.01, zs + t + 0.035), 0.03, 8, 0.012, 0.0, False)
    P["fabric"].append(c)
    L = math.hypot(0.08, H - 0.10 - zs - 0.05); ang = math.degrees(math.atan2(0.08, H - 0.10 - zs - 0.05))
    b, _ = pc.soft_box("back", (W - 0.06, 0.06, L * 0.85), (0, 0, 0), 0.025, 8, 0.01, 0.0, False)
    _rot([b], "x", -ang); _move([b], (0, yb - 0.16 - t - 0.035, zs + 0.05 + (H - 0.10 - zs - 0.05) / 2 + 0.03))
    P["fabric"].append(b)
    return P


def coffee_float_disc(Dm=1.00, H=0.34):
    """Coffee table: a thick gloss disc top with a softly rounded edge on a small chrome cone, a
    concealed LED ring glowing on the floor beneath it."""
    P = {"shell": [], "base": [], "light": []}
    r = Dm / 2; t = 0.06
    P["shell"].append(pc.lathe("top", [(0, H - t), (r - 0.03, H - t), (r - 0.005, H - t + 0.01), (r, H - t / 2), (r - 0.005, H - 0.01), (r - 0.03, H), (0, H)], 96))
    P["base"].append(pc.lathe("cone", [(0, 0), (0.16, 0), (0.16, 0.012), (0.07, H - t), (0, H - t)], 64))
    P["light"].append(_ring("led", r - 0.12, 0.006, H - t - 0.007, 96, 10))
    return P


def side_capsule_slot(Dm=0.42, H=0.50):
    """Side table: a gloss capsule drum with a deep horizontal slot near the top, giving a floating
    top and a small open shelf."""
    P = {"shell": []}
    r = Dm / 2; z1 = H - 0.12; z2 = H - 0.05
    prof = [(0, 0), (r - 0.03, 0), (r, 0.03), (r, z1 - 0.02), (r - 0.02, z1), (r - 0.07, z1), (r - 0.07, z2), (r - 0.02, z2),
            (r, z2 + 0.015), (r, H - 0.02), (r - 0.02, H), (0, H)]
    P["shell"].append(pc.lathe("body", prof, 96))
    return P


def pouf_capsule(W=0.90, D=0.45, H=0.42):
    """Bench pouf: a soft capsule-shaped upholstered seat on a recessed chrome plinth."""
    P = {"fabric": [], "base": []}
    P["base"].append(_ext("plinth", _pill(W - 0.12, D - 0.12), 0.0, 0.05, 0.003))
    P["fabric"].append(_ext("seat", _pill(W, D), 0.05, H, 0.04))
    return P


def sculpture_gyro(H=0.42):
    """Table sculpture: three nested polished rings at different angles on a slim stem and gloss
    base, like a gyroscope at rest."""
    P = {"metal": [], "base": []}
    R = (H - 0.06) / 2 - 0.01; zc = 0.06 + R + 0.01
    P["base"].append(pc.lathe("base", [(0, 0), (0.07, 0), (0.075, 0.01), (0.07, 0.03), (0, 0.03)], 64))
    P["metal"].append(pc.cyl("stem", 0.005, zc - R - 0.03 + 0.006, (0, 0, 0.028), 16, 0.0))
    for k, (rr, ax, deg) in enumerate([(R, "x", 90), (R * 0.80, "y", 60), (R * 0.60, "x", 25)]):
        o = _ring(f"r{k}", rr, 0.006, 0.0, 96, 12); _rot([o], ax, deg); _move([o], (0, 0, zc)); P["metal"].append(o)
    return P


def vases_drop_trio(H=0.34):
    """Three gloss vases with a falling-drop silhouette in three heights."""
    P = {"ceramic": []}
    for k, (s, x, y) in enumerate([(1.0, -0.09, 0.02), (0.74, 0.07, -0.03), (0.55, 0.16, 0.06)]):
        h = H * s; r = 0.075 * s
        prof = [(0, 0), (r * 0.55, 0), (r * 0.9, h * 0.12), (r, h * 0.28), (r * 0.85, h * 0.48), (r * 0.45, h * 0.72), (r * 0.18, h * 0.9),
                (r * 0.16, h), (r * 0.12, h), (r * 0.12, h * 0.6), (0, h * 0.6)]
        o = pc.lathe(f"v{k}", prof, 64); _move([o], (x, y, 0)); P["ceramic"].append(o)
    return P


# ================================================================== DINING
def dining_fin_base(W=2.00, D=1.00, H=0.75):
    """Dining table: a soft-edged oval gloss top on two sculpted fin legs that pinch at the waist."""
    P = {"top": [], "base": []}
    t = 0.035
    P["top"].append(_ext("top", _oval(W, D), H - t, H, 0.012))
    hw = (D - 0.36) / 2; z1 = H - t
    side = [(-hw, 0)] + [(-(0.07 + (hw - 0.07) * (1 - math.sin(math.pi * k / 12)) ** 1.4), z1 * k / 12) for k in range(1, 12)] + [(-hw * 0.85, z1)]
    shp = Polygon(side + [(-u, z) for u, z in side[::-1]]).buffer(0)
    for s in (-1, 1):
        P["base"].append(pc.extrude(f"fin{s}", _soft(shp, 0.01), 0.06, "YZ", s * W * 0.26, 0.008))
    return P


def dining_chair_shell_sled(W=0.50, D=0.55, H=0.80, seat_h=0.46):
    """Dining chair: a one-piece moulded gloss shell, seat curving up into the back, on a chrome
    sled frame of two rounded loops."""
    P = {"shell": [], "metal": []}
    t = 0.009; zs = seat_h - 0.012
    pts = _smooth_pts([(-D / 2 + 0.02, zs - 0.02), (-D / 2 + 0.06, zs), (D / 2 - 0.14, zs - 0.005), (D / 2 - 0.05, zs + 0.06), (D / 2 - 0.02, H - 0.01)], 3)
    P["shell"].append(pc.extrude("shell", _band(pts, t), W - 0.02, "YZ", 0.0, 0.004))
    loop = _rrect(D - 0.10, seat_h - 0.035, 0.06, -0.01, (seat_h - 0.035) / 2 + 0.010)
    for s in (-1, 1):
        P["metal"].append(_loop(f"sled{s}", loop, 0.009, "YZ", s * (W / 2 - 0.07)))
    for y in (-D / 2 + 0.09, D / 2 - 0.15):
        P["metal"].append(pc.tube(f"x{y:.2f}", [(-(W / 2 - 0.07), y, seat_h - 0.035), (W / 2 - 0.07, y, seat_h - 0.035)], [0.008] * 2, 12))
    return P


def bar_stool_saucer(H=0.75, Dm=0.40):
    """Bar stool: a dished gloss saucer seat on a chrome column and weighted disc base, with a
    chrome foot ring."""
    P = {"shell": [], "metal": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (0.20, 0), (0.205, 0.006), (0.19, 0.016), (0.05, 0.03), (0, 0.03)], 64))
    P["metal"].append(pc.cyl("col", 0.025, H - 0.06 - 0.03, (0, 0, 0.03), 32, 0.0))
    r = Dm / 2
    P["shell"].append(pc.lathe("seat", [(0, H - 0.06), (0.06, H - 0.06), (r - 0.01, H - 0.02), (r, H - 0.008), (r - 0.012, H), (r - 0.05, H - 0.004), (0, H - 0.022)], 96))
    P["metal"].append(_ring("foot", 0.18, 0.009, 0.30, 96, 12))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"sp{k}", [(0.024 * math.cos(a), 0.024 * math.sin(a), 0.30), (0.175 * math.cos(a), 0.175 * math.sin(a), 0.30)], [0.006] * 2, 10))
    return P


# ================================================================== BEDROOM
def bed_floating_shell(mw=1.80, ml=2.00, H=1.05):
    """Bed: a rounded gloss surround on a deeply recessed plinth with a floor LED glow, a tall
    soft-cornered gloss headboard with an upholstered inset panel."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zp = 0.12; Wt, Lt = mw + 0.16, ml + 0.12
    P["base"].append(_ext("plinth", _rrect(Wt - 0.40, Lt - 0.50, 0.10), 0.0, zp + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(Wt - 0.42, Lt - 0.52, 0.10).difference(_rrect(Wt - 0.46, Lt - 0.56, 0.09)), 0.0, 0.004, 0.0))
    P["shell"].append(_ext("surround", _rrect(Wt, Lt, 0.14, 0, -0.03), zp, zp + 0.22, 0.02))
    hz0 = zp; hh = H - hz0
    P["shell"].append(pc.extrude("head", _rrect(Wt + 0.04, hh, 0.16, 0, hz0 + hh / 2), 0.09, "XZ", ml / 2 + 0.03 + 0.045, 0.012))
    p, _ = pc.soft_box("panel", (mw - 0.10, 0.05, hh - 0.42), (0, ml / 2 + 0.03 - 0.024, zp + 0.24 + (hh - 0.42) / 2 + 0.06), 0.02, 8, 0.01, 0.0, False)
    P["fabric"].append(p)
    return _bedding(mw, ml, zp + 0.22 - 0.06, P)


def nightstand_wall_capsule(W=0.50, D=0.34, H=0.18):
    """Bedside: a wall-hung gloss capsule with a push-open drawer and an LED glow under it;
    underside 45 cm above the floor."""
    P = {"shell": [], "light": []}
    z0 = 0.45
    b = _ext("body", _pill(W, D), z0, z0 + H, 0.012)
    _cut(b, pc.box("grip", (W * 0.45, 0.03, 0.014), (0, -D / 2 + 0.008, z0 + H - 0.03), 0.0))
    P["shell"].append(b)
    P["light"].append(_ext("led", _pill(W - 0.08, D - 0.08), z0 - 0.003, z0 + 0.001, 0.0))
    return P


def mirror_capsule_halo(W=0.60, H=1.00):
    """Wall mirror: a capsule-shaped mirror floating 3 cm off the wall on an opal back plate that
    throws a soft halo; underside at z = 0."""
    P = {"glass": [], "light": [], "metal": []}
    shp = _pill(H, W); shp = affinity.rotate(shp, 90, origin=(0, 0)); shp = affinity.translate(shp, 0, H / 2)
    P["glass"].append(pc.extrude("mirror", shp, 0.006, "XZ", -0.003))
    P["light"].append(pc.extrude("halo", shp.buffer(-0.04), 0.004, "XZ", 0.028))
    P["metal"].append(pc.extrude("spacer", shp.buffer(-0.08), 0.024, "XZ", 0.0145))
    return P


def sideboard_capsule_grooves(W=1.80, D=0.45, H=0.72):
    """Sideboard: a long gloss capsule body with three fine horizontal grooves across the push-open
    doors, on a recessed chrome plinth."""
    P = {"shell": [], "base": []}
    zb = 0.10
    b = _ext("body", _rrect(W, D, 0.14), zb, H, 0.012)
    for k in range(3):
        _cut(b, pc.box(f"g{k}", (W - 0.30, 0.03, 0.006), (0, -D / 2 + 0.005, zb + (H - zb) * (0.30 + 0.20 * k)), 0.0))
    P["shell"].append(b)
    P["base"].append(_ext("plinth", _rrect(W - 0.24, D - 0.12, 0.08), 0.0, zb + 0.002, 0.003))
    return P


def media_floating_led(W=2.20, D=0.40, H=0.30):
    """Media unit: a wall-hung soft-cornered gloss box with three push-open flaps and an LED glow
    along its underside; underside 30 cm above the floor."""
    P = {"shell": [], "light": []}
    z0 = 0.30
    b = _ext("body", _rrect(W, D, 0.08), z0, z0 + H, 0.01)
    for k in (-1, 1):
        _cut(b, pc.box(f"j{k}", (0.004, 0.02, H - 0.04), (k * W / 6, -D / 2 + 0.004, z0 + H / 2), 0.0))
    P["shell"].append(b)
    P["light"].append(_ext("led", _rrect(W - 0.10, D - 0.10, 0.05), z0 - 0.003, z0 + 0.001, 0.0))
    return P


# ================================================================== OFFICE
def desk_cockpit(W=1.60, D=0.75, H=0.75):
    """Desk: a gloss top with a concave front that wraps the sitter, on a full-depth gloss side panel
    and a chrome column at the other end."""
    P = {"shell": [], "metal": []}
    t = 0.03
    top = _soft(_rrect(W, D, 0.28).difference(Point(0, -D / 2 - 0.52).buffer(0.72, quad_segs=48)), 0.02)
    P["shell"].append(_ext("top", top, H - t, H, 0.008))
    P["shell"].append(_ext("side", _rrect(0.04, D - 0.12, 0.02, -W / 2 + 0.14, 0.02), 0.0, H - t + 0.001, 0.006))
    P["metal"].append(pc.cyl("col", 0.03, H - t, (W / 2 - 0.20, 0.08, 0.0), 32, 0.002))
    P["metal"].append(pc.cyl("foot", 0.14, 0.012, (W / 2 - 0.20, 0.08, 0.0), 64, 0.003))
    return P


# ================================================================== LIGHTING
def pendant_orbit_rings(Dm=0.60, drop=0.9):
    """Pendant: two opal LED rings at opposing tilts, one inside the other, hung on three thin
    cables from a slim canopy."""
    P = {"glass": [], "metal": []}
    R1, R2 = Dm / 2, Dm / 2 - 0.07; zc = 0.10
    r1 = _ring("r1", R1, 0.011, 0.0, 128, 14); _rot([r1], "x", 12); _move([r1], (0, 0, zc)); P["glass"].append(r1)
    r2 = _ring("r2", R2, 0.010, 0.0, 128, 14); _rot([r2], "x", -14); _move([r2], (0, 0, zc)); P["glass"].append(r2)
    top = zc + R1 + drop
    a12 = math.radians(12)
    for k in range(3):
        a = math.pi / 2 + 2 * math.pi * k / 3
        x, y = R1 * math.cos(a), R1 * math.sin(a); z = zc + y * math.sin(a12); y = y * math.cos(a12)
        P["metal"].append(_cable(f"c{k}", x, y, z + 0.01, top - 0.02, 0.0012))
    P["metal"].append(pc.cyl("canopy", R1 + 0.01, 0.02, (0, 0, top - 0.02), 64, 0.003))
    return P


def floor_lamp_led_loop(H=1.70, W=0.40):
    """Floor lamp: a tall capsule-shaped loop of polished tube lined with an opal LED strip on its
    inner face, standing on a heavy round base."""
    P = {"metal": [], "glass": []}
    zb = 0.03
    P["metal"].append(pc.lathe("base", [(0, 0), (0.17, 0), (0.175, 0.008), (0.17, zb), (0, zb)], 64))
    lp = _pill(H - zb - 0.02, W); lp = affinity.rotate(lp, 90, origin=(0, 0)); lp = affinity.translate(lp, 0, zb + 0.012 + (H - zb - 0.02) / 2)
    P["metal"].append(_loop("loop", lp, 0.012, "XZ", 0.0))
    P["glass"].append(_loop("led", lp.buffer(-0.016, quad_segs=24), 0.006, "XZ", 0.0))
    return P


def table_lamp_orb_cradle(H=0.32):
    """Table lamp: an opal glass orb resting in a polished ring held on three slim legs over a round
    base."""
    P = {"glass": [], "metal": []}
    R = H * 0.40; rr = R * 0.68; zr = 0.085; zc = zr + math.sqrt(R * R - rr * rr)
    P["metal"].append(pc.lathe("base", [(0, 0), (0.11, 0), (0.112, 0.006), (0.105, 0.016), (0, 0.016)], 64))
    P["metal"].append(_ring("cradle", rr + 0.005, 0.005, zr, 96, 10))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"lg{k}", [(0.085 * math.cos(a), 0.085 * math.sin(a), 0.014), ((rr + 0.005) * math.cos(a), (rr + 0.005) * math.sin(a), zr)], [0.004] * 2, 10))
    P["glass"].append(pc.sphere("orb", R, (0, 0, zc), 48))
    return P


def wall_light_eclipse(Dm=0.30):
    """Wall light: a solid disc held 4 cm off the wall in front of an opal plate, so light escapes
    as a ring around it like an eclipse; underside at z = 0."""
    P = {"metal": [], "light": []}
    r = Dm / 2; zc = r
    disc = pc.cyl("disc", r, 0.014, (0, 0, 0), 96, 0.004); _rot([disc], "x", 90); _move([disc], (0, -0.03, zc)); P["metal"].append(disc)
    plate = pc.cyl("plate", r - 0.02, 0.006, (0, 0, 0), 96, 0.0); _rot([plate], "x", 90); _move([plate], (0, 0.0, zc)); P["light"].append(plate)
    st = pc.cyl("stand", 0.03, 0.026, (0, 0, 0), 32, 0.0); _rot([st], "x", 90); _move([st], (0, -0.003, zc)); P["metal"].append(st)
    return P


# ================================================================== BATHROOM
def vanity_floating_pill(W=1.00, D=0.48, H=0.45):
    """Bathroom vanity: a wall-hung capsule cabinet in solid surface with an integrated oval basin
    carved into its top, a push-open drawer line and a slim chrome wall spout; top at 85 cm."""
    P = {"body": [], "metal": []}
    z1 = 0.85; z0 = z1 - H
    b = _ext("body", _pill(W, D), z0, z1, 0.012)
    bas = _ext("bowl", _oval(W * 0.48, D * 0.58, 0, -0.02), z1 - 0.12, z1 + 0.05, 0.03)
    _cut(b, bas)
    _cut(b, pc.box("line", (W - 0.30, 0.02, 0.005), (0, -D / 2 + 0.004, z1 - 0.17), 0.0))
    P["body"].append(b)
    P["metal"].append(pc.tube("spout", [(0, D / 2, z1 + 0.16), (0, D / 2 - 0.10, z1 + 0.16)], [0.012] * 2, 20))
    rose = pc.cyl("rose", 0.03, 0.008, (0, 0, -0.004), 32, 0.002); _rot([rose], "x", 90); _move([rose], (0, D / 2 - 0.004, z1 + 0.16))
    P["metal"].append(rose)
    return P


def bathtub_shell_oval(W=1.70, D=0.80, H=0.58):
    """Freestanding bathtub: a seamless oval gloss shell that narrows toward a recessed foot, thin
    rounded rim."""
    P = {"ceramic": []}
    r = D / 2
    prof = [(0, 0.06), (r * 0.62, 0.06), (r * 0.70, 0.0), (r * 0.80, 0.0), (r * 0.90, 0.08), (r * 0.98, H * 0.55), (r, H - 0.01),
            (r - 0.008, H), (r - 0.022, H - 0.004), (r - 0.03, H * 0.60), (r * 0.80, 0.14), (r * 0.6, 0.10), (0, 0.10)]
    o = pc.lathe("tub", prof, 128)
    o.scale = (W / D, 1, 1); pc.apply_tf(o)
    P["ceramic"].append(o)
    return P
