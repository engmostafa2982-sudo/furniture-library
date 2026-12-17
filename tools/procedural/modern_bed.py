"""Procedural modern master-bedroom pieces (batch 08). Every function returns {slot: [objects]}
in metres, Z up, front -Y (beds: foot end at -Y, headboard at +Y; wall items: wall at +Y);
build_item.py assigns materials and normalises. Designs are original to this library; sizes
follow Saudi retail and joinery products (king mattress 180 x 200, super king 200 x 200)."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _bedding, _rrect, _sq_leg, _case, _fronts


def _rot_xz(o, y, z):
    """Stand a panel built flat in XY up into the XZ plane (face towards -Y) and place it."""
    o.rotation_euler = (math.radians(90), 0, 0); o.location = (0, y, z); pc.apply_tf(o); return o


# ================================================================ BEDS
def bed_floating(mw=1.80, ml=2.00, head_h=1.05, head_t=0.11, wing=0.55, base_h=0.24, plinth=0.10, mat_h=0.25):
    """King bed with a floating look: upholstered platform on a deeply recessed black plinth,
    and an extra-wide upholstered headboard (three horizontal channels) that carries two
    cantilevered smoked-oak bedside ledges; made up with bedding."""
    P = {"fabric": [], "wood": [], "legs": [], "bedding": [], "cushion": []}
    W = mw + 0.08; L = ml + 0.06 + head_t; yh = L / 2
    HW = W + 2 * wing
    P["legs"].append(pc.box("plinth", (W - 0.40, L - head_t - 0.45, plinth), (0, -head_t / 2 + 0.05, plinth / 2), 0.003))
    base, ws = pc.soft_box("base", (W, L - head_t - 0.004, base_h), (0, -head_t / 2 - 0.002, plinth + base_h / 2 + 0.0005), 0.025, 8, 0.004, 0.004, welts=True, welt_r=0.004)
    P["fabric"] += [base] + ws
    # headboard: three stacked horizontal channels on a thin back board
    nch = 3; zc0 = 0.25; chh = (head_h - zc0) / nch
    for i in range(nch):
        c, _ = pc.soft_box(f"ch{i}", (HW - 0.01, chh - 0.004, head_t * 0.62), (0, 0, 0), 0.03, 10, 0.02, 0.006, welts=False)
        c.rotation_euler = (math.radians(90), 0, 0); c.location = (0, yh - head_t * 0.45, zc0 + chh * (i + 0.5)); pc.apply_tf(c)
        P["fabric"].append(c)
    P["fabric"].append(pc.box("hb_back", (HW, head_t * 0.36, head_h - 0.02), (0, yh - head_t * 0.18, (head_h - 0.02) / 2 + 0.01), 0.004))
    # cantilevered bedside ledges with a drawer box underneath, fixed through the headboard
    for s in (-1, 1):
        x = s * (W / 2 + wing / 2 + 0.002)
        y0 = yh - head_t * 0.45 - head_t * 0.31 - 0.001
        P["wood"].append(pc.box(f"ledge{s}", (wing - 0.02, 0.40, 0.03), (x, y0 - 0.20, 0.53), 0.003))
        P["wood"].append(pc.box(f"drawer{s}", (wing - 0.06, 0.36, 0.11), (x, y0 - 0.19, 0.53 - 0.015 - 0.055 - 0.0005), 0.003))
    _bedding(P, mw, ml, plinth + base_h - 0.05, mat_h, yh - head_t - 0.01, seed=8, r=0.10, drop=0.22)
    return P


def bed_wrap(mw=2.00, ml=2.00, head_h=1.10, head_t=0.12, R=0.30, ret=0.32, rail_h=0.30, plinth=0.06, mat_h=0.25):
    """Super-king bed with a wraparound headboard: the upholstered headboard curves forward
    round both corners (radius 300 mm) like a shallow U, flush upholstered rails on a
    recessed plinth; made up with bedding."""
    P = {"fabric": [], "legs": [], "bedding": [], "cushion": []}
    W = mw + 0.10; L = ml + 0.06 + head_t; yh = L / 2
    # plan of the headboard: centre line of a U, buffered to thickness
    xo = W / 2 + head_t / 2; yb = yh - head_t / 2
    pts = [(-xo, yb - R - ret)]
    pts += [(-xo + R - R * math.cos(a), yb - R + R * math.sin(a)) for a in np.linspace(0, math.pi / 2, 10)]
    pts += [(xo - R + R * math.cos(a), yb - R + R * math.sin(a)) for a in np.linspace(math.pi / 2, 0, 10)]
    pts += [(xo, yb - R - ret)]
    plan = LineString(pts).buffer(head_t / 2, cap_style=1, join_style=1, quad_segs=8)
    hb = pc.extrude("headboard", plan, head_h - plinth - 0.002, "XY", plinth + 0.001 + (head_h - plinth - 0.002) / 2, bevel=0.035)
    P["fabric"].append(hb)
    # side and foot rails, mattress deck
    rl = L - head_t - 0.004
    rail, ws = pc.soft_box("rail", (W - 0.004, rl, rail_h), (0, -head_t / 2 - 0.002, plinth + rail_h / 2 + 0.0005), 0.03, 8, 0.004, 0.004, welts=True, welt_r=0.004)
    P["fabric"] += [rail] + ws
    P["legs"].append(pc.box("plinth", (W - 0.20, L - head_t - 0.20, plinth), (0, -head_t / 2, plinth / 2), 0.003))
    _bedding(P, mw, ml, plinth + rail_h - 0.06, mat_h, yh - head_t - 0.01, seed=9, r=0.10, drop=0.22)
    return P


# ================================================================ CASEGOODS
def nightstand_floating(W=0.50, D=0.34, H=0.17):
    """Wall-hung bedside drawer: smoked-oak box with one push-to-open drawer and a
    finger groove along the bottom; concealed wall cleat. Wall at +Y."""
    P = {"body": [], "drawer": []}
    t = 0.018
    P["body"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.002))
    P["body"].append(pc.box("bottom", (W, D - 0.03, t), (0, 0.015, t / 2), 0.002))
    for s in (-1, 1):
        P["body"].append(pc.box(f"side{s}", (t, D, H - 2 * t - 0.001), (s * (W / 2 - t / 2), 0, H / 2), 0.002))
    P["body"].append(pc.box("back", (W - 2 * t - 0.001, t, H - 2 * t - 0.001), (0, D / 2 - t / 2, H / 2), 0.001))
    P["drawer"].append(pc.box("front", (W - 2 * t - 0.004, 0.018, H - 2 * t - 0.022), (0, -D / 2 + 0.009 + 0.0015, t + 0.02 + (H - 2 * t - 0.022) / 2), 0.0015))
    return P


def dresser_groove(W=1.60, D=0.50, H=0.80, base_h=0.12):
    """Handle-less six-drawer dresser in lacquer: each front has a full-width shadow gap
    above it as the finger pull; slim black steel sled base."""
    P = {"body": [], "drawer": [], "metal": []}
    ch = H - base_h
    P["body"].append(pc.box("case", (W, D - 0.02, ch), (0, 0.01, base_h + ch / 2), 0.003))
    rows, cols, gap = 3, 2, 0.003
    pull = 0.022
    fw = (W - 0.03 - gap) / cols; fh = (ch - 0.03 - rows * pull) / rows
    for r in range(rows):
        for c in range(cols):
            cx = -W / 2 + 0.015 + fw / 2 + c * (fw + gap)
            cz = base_h + 0.015 + fh / 2 + r * (fh + pull)
            P["drawer"].append(pc.box(f"dr{r}{c}", (fw, 0.019, fh), (cx, -(D - 0.02) / 2 + 0.01 - 0.0095 - 0.0005, cz), 0.0015))
    # sled base: two rectangular-tube U frames under the case
    tt = 0.02
    for s in (-1, 1):
        x = s * (W / 2 - 0.10)
        P["metal"].append(pc.box(f"foot{s}", (tt, D - 0.06, tt), (x, 0.01, tt / 2), 0.002))
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"post{s}{sy}", (tt, tt, base_h - tt - 0.001), (x, 0.01 + sy * ((D - 0.06) / 2 - tt / 2), tt + (base_h - tt - 0.001) / 2), 0.002))
    return P


def wardrobe_groove(W=2.00, D=0.60, H=2.60, doors=4, plinth=0.08):
    """Floor-to-ceiling handle-less hinged wardrobe: four lacquered doors in pairs, a
    vertical routed J-groove at the meeting edges as the pull, recessed plinth."""
    P = {"body": [], "door": [], "handle": []}
    _case(P, W, D, H - plinth, plinth)
    P["body"].append(pc.box("plinth", (W - 0.04, D - 0.05, plinth), (0, 0.02, plinth / 2), 0.002))
    gap = 0.003; groove = 0.024
    pairs = doors // 2
    pw = (W - gap * (pairs + 1)) / pairs
    dw = (pw - groove) / 2
    yd = -D / 2 - 0.0095 - 0.0005
    for p in range(pairs):
        cx = -W / 2 + gap + pw / 2 + p * (pw + gap)
        for s in (-1, 1):
            x = cx + s * (groove / 2 + dw / 2)
            P["door"].append(pc.box(f"door{p}{s}", (dw, 0.019, H - plinth - 2 * gap), (x, yd, plinth + (H - plinth) / 2), 0.0015))
        P["handle"].append(pc.box(f"groove{p}", (groove - 0.002, 0.012, H - plinth - 2 * gap - 0.01), (cx, yd + 0.002, plinth + (H - plinth) / 2), 0.002))
    return P


def wardrobe_glass(W=1.80, D=0.60, H=2.40, doors=3, plinth=0.06):
    """Glass-door wardrobe: smoked-oak open carcass (rails and shelves), three full-height
    doors of slim black aluminium frames with bronze glass, LED strips under the top."""
    P = {"body": [], "metal": [], "glass": [], "bulb": []}
    t = 0.019; Di = D - 0.03
    P["body"].append(pc.box("plinth", (W - 0.04, Di - 0.04, plinth), (0, 0.02, plinth / 2), 0.002))
    for s in (-1, 1):
        P["body"].append(pc.box(f"side{s}", (t, Di, H - plinth - 0.001), (s * (W / 2 - t / 2), 0.015, plinth + 0.0005 + (H - plinth - 0.001) / 2), 0.002))
    inner = W - 2 * t - 0.002
    P["body"].append(pc.box("top", (inner, Di, t), (0, 0.015, H - t / 2), 0.002))
    P["body"].append(pc.box("bottom", (inner, Di, t), (0, 0.015, plinth + t / 2 + 0.0005), 0.002))
    P["body"].append(pc.box("back", (inner, 0.008, H - plinth - 2 * t - 0.004), (0, D / 2 - 0.004, plinth + t + 0.002 + (H - plinth - 2 * t - 0.004) / 2), 0.001))
    bay = inner / 3
    for k in (-1, 1):
        P["body"].append(pc.box(f"div{k}", (t, Di - 0.02, H - plinth - 2 * t - 0.004), (k * bay / 2, 0.005, plinth + t + 0.002 + (H - plinth - 2 * t - 0.004) / 2), 0.002))
    sw = bay - t - 0.004
    for z in (0.55, 1.05, 1.55, 2.0):
        P["body"].append(pc.box(f"shelfL{z}", (sw - 0.002, Di - 0.04, t), (-bay, 0.0, plinth + z), 0.002))
    for z in (0.45, 2.0):
        P["body"].append(pc.box(f"shelfR{z}", (sw - 0.002, Di - 0.04, t), (bay, 0.0, plinth + z), 0.002))
    P["body"].append(pc.box("shelfC", (sw - 0.002, Di - 0.04, t), (0, 0.0, plinth + 2.0), 0.002))
    for x in (0.0, bay):
        P["metal"].append(pc.tube(f"rail{x}", [(x - sw / 2 + 0.001, 0.01, plinth + 1.88), (x + sw / 2 - 0.001, 0.01, plinth + 1.88)], [0.0125, 0.0125], 16))
    for x in (-bay, 0.0, bay):
        P["bulb"].append(pc.box(f"led{x}", (sw - 0.04, 0.012, 0.006), (x, -Di / 2 + 0.05, H - t - 0.0035), 0.001))
    # doors
    dw = (W - 0.004 * (doors + 1)) / doors; dh = H - plinth - 0.006; fr = 0.022
    yd = -D / 2 - 0.011
    for i in range(doors):
        cx = -W / 2 + 0.004 + dw / 2 + i * (dw + 0.004)
        ring = sbox(-dw / 2, 0, dw / 2, dh).difference(sbox(-dw / 2 + fr, fr, dw / 2 - fr, dh - fr))
        f = pc.extrude(f"frame{i}", ring, 0.022, "XZ", 0.0, bevel=0.001); f.location = (cx, yd, plinth + 0.003); pc.apply_tf(f)
        P["metal"].append(f)
        g = pc.box(f"glass{i}", (dw - 2 * fr + 0.008, 0.005, dh - 2 * fr + 0.008), (cx, yd, plinth + 0.003 + dh / 2), 0.0005)
        P["glass"].append(g)
        px = cx + (dw / 2 - fr / 2) * (1 if i % 2 == 0 else -1)
        P["metal"].append(pc.box(f"pull{i}", (0.012, 0.022, 0.60), (px, yd - 0.022, plinth + 1.05), 0.003))
    return P


def bench_slat(W=1.30, D=0.40, H=0.45, t=0.035):
    """Bed-end bench in smoked oak: waterfall solid end panels and a top of eleven slats
    with 8 mm gaps."""
    P = {"wood": []}
    for s in (-1, 1):
        P["wood"].append(pc.box(f"end{s}", (t, D, H), (s * (W / 2 - t / 2), 0, H / 2), 0.003))
    n = 11; g = 0.008; sw = (D - g * (n - 1)) / n
    for k in range(n):
        y = -D / 2 + sw / 2 + k * (sw + g)
        P["wood"].append(pc.box(f"slat{k}", (W - 2 * t - 0.002, sw, 0.028), (0, y, H - 0.014 - 0.012), 0.002))
    P["wood"].append(pc.box("rail", (W - 2 * t - 0.002, 0.05, 0.06), (0, 0, H - 0.04 - 0.03 - 0.0005 - 0.0), 0.002))
    return P


def vanity_metal(W=1.20, D=0.45, H=0.76, top_t=0.025, apron=0.12):
    """Dressing table: smoked-oak top over a slim two-drawer box, black steel U-frame legs."""
    P = {"body": [], "drawer": [], "metal": []}
    P["body"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.003))
    za = H - top_t - apron / 2 - 0.0005
    P["body"].append(pc.box("box", (W - 0.14, D - 0.06, apron), (0, 0.02, za), 0.002))
    for s in (-1, 1):
        P["drawer"].append(pc.box(f"dr{s}", ((W - 0.14) / 2 - 0.006, 0.018, apron - 0.012), (s * ((W - 0.14) / 4), -(D - 0.06) / 2 + 0.02 - 0.009 - 0.0005, za), 0.0015))
    tt = 0.02
    for s in (-1, 1):
        x = s * (W / 2 - 0.045)
        P["metal"].append(pc.box(f"foot{s}", (tt, D - 0.04, tt), (x, 0, tt / 2), 0.002))
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"leg{s}{sy}", (tt, tt, H - top_t - tt - 0.001), (x, sy * ((D - 0.04) / 2 - tt / 2), tt + (H - top_t - tt - 0.001) / 2), 0.002))
        P["metal"].append(pc.box(f"bar{s}", (tt, D - 0.04 - 2 * tt - 0.002, tt), (x, 0, H - top_t - tt / 2 - 0.0005), 0.002))
    return P


# ================================================================ SEATING / TABLES
def chair_barrel(W=0.78, D=0.76, H=0.72, seat_h=0.42, base_r=0.24):
    """Swivel barrel lounge chair: continuous curved back-and-arm shell upholstered in a
    woven fabric, loose seat cushion, black steel disc base on a swivel."""
    P = {"fabric": [], "cushion": [], "metal": []}
    R = W / 2; th = 0.10; yc = (D - W) / 2 * -1 + 0.0
    arc = [(R * math.cos(a), yc + R * math.sin(a)) for a in np.linspace(math.radians(-25), math.radians(205), 48)]
    plan = LineString(arc).buffer(th / 2, cap_style=1, join_style=1, quad_segs=8)
    z0 = 0.10
    shell = pc.extrude("shell", plan, H - z0, "XY", z0 + (H - z0) / 2, bevel=0.03)
    P["fabric"].append(shell)
    inner = Point(0, yc).buffer(R - th / 2 - 0.002, quad_segs=24)
    P["fabric"].append(pc.extrude("seatbase", inner.union(sbox(-R + th, yc - R - 0.02, R - th, yc)).intersection(Point(0, yc).buffer(R + 0.02, quad_segs=24)),
                                  seat_h - 0.09 - z0, "XY", z0 + (seat_h - 0.09 - z0) / 2, bevel=0.02))
    cplan = Point(0, yc - 0.03).buffer(R - th / 2 - 0.01, quad_segs=24).intersection(sbox(-R, yc - R - 0.04, R, yc + R - 0.06))
    cu = pc.extrude("cushion", cplan, 0.10, "XY", seat_h - 0.09 + 0.05 + 0.001, bevel=0.035)
    P["cushion"].append(cu)
    P["metal"].append(pc.lathe("base", [(0, 0), (base_r, 0), (base_r, 0.012), (base_r - 0.02, 0.018), (0.04, 0.02), (0.035, z0 - 0.001), (0, z0 - 0.001)], segs=64))
    return P


def side_table_drum(D=0.40, H=0.48):
    """Solid travertine drum side table with softly radiused edges (one piece)."""
    R = D / 2
    prof = [(0, 0), (R - 0.008, 0), (R, 0.008), (R, H - 0.008), (R - 0.008, H), (0, H)]
    return {"stone": [pc.lathe("drum", prof, segs=96, smooth_angle=40)]}


# ================================================================ LIGHTING
def pendant_globe(Dg=0.25, drop=0.90):
    """Bedside pendant: hand-blown opal glass globe on a short black metal neck, slim cord
    and round ceiling canopy."""
    P = {"glass": [], "metal": []}
    R = Dg / 2
    P["glass"].append(pc.sphere("globe", R, (0, 0, R), 48))
    zt = 2 * R - 0.006
    P["metal"].append(pc.lathe("neck", [(0, zt - 0.004), (0.034, zt - 0.004), (0.036, zt + 0.03), (0.012, zt + 0.045), (0, zt + 0.045)], segs=48))
    P["metal"].append(pc.cyl("cord", 0.003, drop - 0.03 - (zt + 0.045), (0, 0, zt + 0.045), 12, 0.0))
    P["metal"].append(pc.lathe("canopy", [(0, drop), (0.06, drop), (0.06, drop - 0.026), (0.056, drop - 0.03), (0, drop - 0.03)], segs=48))
    return P


def table_lamp_cyl(H=0.45, base_d=0.16, shade_d=0.14, shade_h=0.22):
    """Table lamp: black steel disc base and slim stem, opal glass cylinder shade with a
    closed top, E27 LED."""
    P = {"metal": [], "glass": [], "bulb": []}
    rb = base_d / 2
    P["metal"].append(pc.lathe("base", [(0, 0), (rb, 0), (rb, 0.014), (rb - 0.004, 0.018), (0, 0.018)], segs=64))
    zs = H - shade_h
    P["metal"].append(pc.cyl("stem", 0.007, zs - 0.018 + 0.03, (0, 0, 0.0175), 16, 0.0))
    rs = shade_d / 2
    sh = pc.lathe("shade", [(rs - 0.004, zs), (rs, zs + 0.004), (rs, H - 0.006), (rs - 0.006, H), (0, H), (0, H - 0.004), (rs - 0.009, H - 0.004),
                            (rs - 0.004, H - 0.008), (rs - 0.004, zs + 0.006), (rs - 0.006, zs + 0.002), (rs - 0.004, zs)], segs=64, smooth_angle=40)
    P["glass"].append(sh)                                  # open-bottom glass sleeve, 4 mm wall
    P["metal"].append(pc.cyl("holder", 0.016, 0.04, (0, 0, zs - 0.005), 24, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.09), 24, (1, 1, 1.3)))
    return P


def wall_linear(L=0.60, h=0.06, proj=0.07):
    """Linear LED wall light: black extruded aluminium profile with an opal diffuser on the
    front, up and down light. Wall at +Y."""
    P = {"metal": [], "glass": []}
    prof = Polygon([(-proj, 0.0), (0.0, 0.0), (0.0, h), (-proj, h), (-proj, h - 0.01), (-0.012, h - 0.01), (-0.012, 0.01), (-proj, 0.01)])
    body = pc.extrude("body", prof, L, "YZ", 0.0, bevel=0.0)
    P["metal"].append(body)
    P["glass"].append(pc.box("diffuser", (L - 0.004, 0.006, h - 0.022), (0, -proj + 0.003 + 0.004, h / 2), 0.001))
    return P


def mirror_led(Dm=0.80, depth=0.035):
    """Round backlit wall mirror: 5 mm silver mirror on a set-back backplate with a warm LED
    halo. Wall at +Y."""
    P = {"mirror": [], "body": [], "bulb": []}
    R = Dm / 2
    m = pc.cyl("mirror", R, 0.005, (0, 0, 0), 128, 0.0008); m.rotation_euler = (math.radians(-90), 0, 0); m.location = (0, -depth + 0.005, R); pc.apply_tf(m)
    P["mirror"].append(m)
    b = pc.cyl("back", R - 0.06, depth - 0.006, (0, 0, 0), 96, 0.001); b.rotation_euler = (math.radians(-90), 0, 0); b.location = (0, -0.001, R); pc.apply_tf(b)
    P["body"].append(b)
    led = [((R - 0.064) * math.cos(a), -depth / 2, R + (R - 0.064) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 97)]
    P["bulb"].append(pc.tube("halo", led, [0.004] * 97, 8, cap=False))
    return P


# ================================================================ DECOR
def vases_modern():
    """Set of three matt glazed vessels: tall cylinder, wide sphere vase and a low
    flattened bottle."""
    P = {"ceramic": []}
    t = 0.006
    def ves(name, outer, x, y):
        r_top, z_top = outer[-1]
        inner = [(max(r - t, 0.002), z) for r, z in reversed(outer[1:])]
        inner[-1] = (max(outer[0][0] - t, 0.002), outer[0][1] + t)
        prof = [(0, outer[0][1])] + outer + [(r_top - t / 2, z_top + t * 0.45)] + inner + [(0, outer[0][1] + t)]
        o = pc.lathe(name, prof, 96, smooth_angle=50); o.location = (x, y, 0); pc.apply_tf(o); return o
    P["ceramic"].append(ves("tall", [(0.055, 0.0), (0.062, 0.004), (0.062, 0.40), (0.05, 0.41)], -0.17, 0.02))
    sph = [(0.04, 0.0)] + [(0.13 * math.sin(a), 0.13 - 0.13 * math.cos(a)) for a in np.linspace(0.32, math.pi - 0.42, 16)] + [(0.05, 0.262)]
    P["ceramic"].append(ves("sphere", sph, 0.04, 0.0))
    P["ceramic"].append(ves("bottle", [(0.06, 0.0), (0.09, 0.02), (0.095, 0.06), (0.06, 0.10), (0.022, 0.12), (0.02, 0.17), (0.024, 0.175)], 0.26, -0.03))
    return P


def sculpture_loop(base=0.16, H=0.42):
    """Abstract sculpture: an open twisted steel loop on a travertine block."""
    P = {"metal": [], "stone": []}
    bh = 0.06
    P["stone"].append(pc.box("block", (base, base, bh), (0, 0, bh / 2), 0.003))
    pts = []
    for a in np.linspace(0, 2 * math.pi * 0.92, 90):
        r = 0.11 + 0.025 * math.sin(2 * a)
        pts.append((r * math.sin(a) * 0.9, 0.035 * math.sin(3 * a), bh + 0.012 + (H - bh - 0.03) * (0.5 - 0.5 * math.cos(a))))
    P["metal"].append(pc.tube("loop", pts, [0.010] * len(pts), 16))
    P["metal"].append(pc.cyl("pin", 0.006, 0.02, (pts[0][0], pts[0][1], bh - 0.004), 12, 0.0))
    return P


# ================================================================ ARCHITECTURAL
def wall_slat(W=0.60, H=2.60, slat=0.027, gap=0.013, depth=0.021, felt=0.009):
    """Acoustic slat wall panel: smoked-oak veneer slats on a black acoustic felt backing
    (one 600 mm module; repeat side by side). Wall at +Y."""
    P = {"panel": [], "wood": []}
    P["panel"].append(pc.box("felt", (W, felt, H), (0, -felt / 2, H / 2), 0.0))
    n = int(round((W + gap) / (slat + gap)))
    x0 = -W / 2 + gap / 2 + slat / 2
    for k in range(n):
        P["wood"].append(pc.box(f"slat{k}", (slat, depth, H - 0.002), (x0 + k * (slat + gap), -felt - depth / 2 - 0.0005, H / 2), 0.001, 1))
    return P


def door_flush(W=0.90, H=2.40, t=0.045, wall=0.15):
    """Flush handle-less-look interior door set: lacquered flush leaf in a concealed
    (architrave-free) aluminium frame with 3 mm shadow gaps, slim black lever on a round rose."""
    P = {"door": [], "frame": [], "handle": []}
    fw = 0.02
    ring = sbox(-W / 2 - fw, 0, W / 2 + fw, H + fw).difference(sbox(-W / 2, 0, W / 2, H))
    P["frame"].append(pc.extrude("frame", ring, wall, "XZ", 0.0))
    P["door"].append(pc.box("leaf", (W - 0.006, t, H - 0.006), (0, -wall / 2 + t / 2 + 0.001, (H - 0.006) / 2 + 0.003), 0.001))
    yf = -wall / 2 + 0.001
    for s, (y0, sg) in (("f", (yf, -1)), ("b", (yf + t, 1))):
        x = W / 2 - 0.07
        rose = pc.cyl(f"rose{s}", 0.026, 0.008, (0, 0, 0), 32, 0.001); rose.rotation_euler = (math.radians(90), 0, 0); rose.location = (x, y0 + sg * 0.0045, 1.05); pc.apply_tf(rose)
        P["handle"].append(rose)
        arc = [(x - 0.02 + 0.02 * math.cos(math.radians(a)), y0 + sg * (0.035 + 0.02 * math.sin(math.radians(a))), 1.05) for a in (0, 22.5, 45, 67.5, 90)]
        pts = [(x, y0 + sg * 0.009, 1.05)] + arc + [(x - 0.14, y0 + sg * 0.057, 1.05)]
        P["handle"].append(pc.tube(f"lever{s}", pts, [0.009] * (len(pts) - 1) + [0.008], 16))
    return P
