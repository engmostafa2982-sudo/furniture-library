"""Batch 30: modern pieces for the types the modern style was thinnest in (chairs, stools, wall and
ceiling lights, bowls, sculptures, dressers, candle holders, clocks, cabinets, headboards, trays,
screens, ottomans, chests, lanterns, chandeliers, bookcases, plinths, shelves, mirrors, hooks).
Procedural builders, owned geometry, all designs original. Each returns {slot: [objects]} in
metres, Z up, front -Y, origin at the footprint centre on the floor (wall pieces: back face at
y = +D/2; pendants: z = 0 at the underside of the light, ceiling at the top)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from modern_family import _taper_leg
from dining_office import _cable, _canopy
from modern_b26 import _cut


def _bar(name, a, b, r):
    """Round bar from point a to point b."""
    return pc.tube(name, [a, b], [r, r], 16)


def _rbox(name, w, d, z0, z1, r, cx=0.0, cy=0.0, bevel=0.002):
    """Plan-rounded block (corner radius r) from z0 to z1."""
    return _ext(name, _soft(sbox(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2), r), z0, z1, bevel)


def _drawer_fronts(P, slot, x0, x1, z0, z1, n, y, t=0.02, gap=0.004, groove=True):
    """n stacked flush drawer fronts between x0..x1, z0..z1 at front face y (fronts proud by t)."""
    h = (z1 - z0 - gap * (n + 1)) / n
    for k in range(n):
        zb = z0 + gap + k * (h + gap)
        P[slot].append(pc.box(f"{slot}{k}", (x1 - x0 - 2 * gap, t, h), ((x0 + x1) / 2, y - t / 2, zb + h / 2), 0.0015))
    return h


# ================================================================== SEATING
def chair_cantilever(W=0.50, D=0.58, H=0.80, seat_h=0.46, r=0.011):
    """Cantilever chair: one continuous chromed steel tube per side running floor skid, up the front,
    back under the seat and up as the back post, with an upholstered seat pad and back pad."""
    P = {"metal": [], "fabric": []}
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.02)
        pts = [(x, D / 2 - 0.05, r), (x, -D / 2 + 0.06, r), (x, -D / 2 + 0.02, 0.04), (x, -D / 2 + 0.02, seat_h - 0.10),
               (x, -D / 2 + 0.06, seat_h - 0.06), (x, D / 2 - 0.10, seat_h - 0.06), (x, D / 2 - 0.06, seat_h - 0.02),
               (x, D / 2 - 0.03, H - 0.04), (x, D / 2 - 0.03, H - 0.012)]
        P["metal"].append(pc.tube(f"run{sx}", pts, [r] * len(pts), 16))
    P["metal"].append(_bar("xseat", (-(W / 2 - 0.02), 0.0, seat_h - 0.06), ((W / 2 - 0.02), 0.0, seat_h - 0.06), 0.008))
    c, ws = pc.soft_box("seat", (W - 0.02, D - 0.10, 0.055), (0, -0.02, seat_h - 0.025), 0.016, 6, 0.006, 0.003, True, 0.003)
    P["fabric"] += [c] + ws
    b, bw = pc.soft_box("back", (W - 0.03, 0.045, 0.24), (0, 0, 0), 0.014, 6, 0.005, 0.003, True, 0.003)
    for o in [b] + bw:
        o.rotation_euler = (math.radians(-8), 0, 0); o.location = (0, D / 2 - 0.055, H - 0.15); pc.apply_tf(o)
    P["fabric"] += [b] + bw
    return P


def chair_ply_shell(W=0.50, D=0.53, H=0.79, seat_h=0.45, leg=0.012):
    """Dining chair: a one-piece moulded plywood seat-and-back shell (thin, with a curved transition)
    on four slim round steel legs with a welded under-frame."""
    P = {"wood": [], "metal": []}
    t = 0.012
    prof = [(-D / 2 + 0.03, seat_h), (D / 2 - 0.12, seat_h - 0.012), (D / 2 - 0.06, seat_h + 0.02), (D / 2 - 0.035, seat_h + 0.12),
            (D / 2 - 0.02, H)]
    from shapely.geometry import LineString
    sec = LineString(prof).buffer(t / 2, cap_style=1, join_style=1, quad_segs=6)
    sh = pc.extrude("shell", sec, W - 0.02, "YZ", 0.0, bevel=0.002)
    for v in sh.data.vertices:                                                       # waist the back slightly
        k = max(0.0, (v.co.z - seat_h) / (H - seat_h)); v.co.x *= 1 - 0.08 * k
    P["wood"].append(sh)
    fx, fy = W / 2 - 0.05, D / 2 - 0.08
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(_taper_leg(f"leg{sx}{sy}", (sx * (fx - 0.02), sy * (fy - 0.02), seat_h - 0.03),
                                         (sx * fx, sy * fy, 0.0), leg, leg * 0.8))
    for a, b in (((-fx + 0.02, -fy + 0.02), (fx - 0.02, -fy + 0.02)), ((-fx + 0.02, fy - 0.02), (fx - 0.02, fy - 0.02)),
                 ((-fx + 0.02, -fy + 0.02), (-fx + 0.02, fy - 0.02)), ((fx - 0.02, -fy + 0.02), (fx - 0.02, fy - 0.02))):
        P["metal"].append(_bar("rail", (a[0], a[1], seat_h - 0.035), (b[0], b[1], seat_h - 0.035), 0.008))
    return P


def stool_tri_steel(Dm=0.36, H=0.46, leg=0.012):
    """Low stool: three splayed black steel rod legs with a ring stretcher, under a round leather
    seat pad on a thin steel pan."""
    P = {"metal": [], "leather": []}
    R = Dm / 2
    for k in range(3):
        a = math.radians(90 + 120 * k)
        P["metal"].append(_taper_leg(f"leg{k}", (0.11 * math.cos(a), 0.11 * math.sin(a), H - 0.045),
                                     ((R - 0.01) * math.cos(a), (R - 0.01) * math.sin(a), 0.0), leg, leg))
    rr = (0.11 + (R - 0.01 - 0.11) * 0.62)
    ring = [(rr * math.cos(2 * math.pi * k / 48), rr * math.sin(2 * math.pi * k / 48), H * 0.38) for k in range(49)]
    P["metal"].append(pc.tube("ring", ring, [0.006] * 49, 10, cap=False))
    P["metal"].append(pc.cyl("pan", 0.15, 0.006, (0, 0, H - 0.046), 64, 0.001))
    P["leather"].append(pc.lathe("pad", [(0, H - 0.04), (R - 0.02, H - 0.04), (R, H - 0.03), (R, H - 0.015), (R - 0.02, H), (0, H)], 96))
    return P


def stool_block_arch(W=0.42, D=0.32, H=0.45):
    """Solid block stool cut through front to back by a deep round-headed arch, leaving two thick
    legs and a bridge seat; corners softly radiused."""
    P = {"wood": []}
    b = _rbox("block", W, D, 0.0, H, 0.015)
    aw = W * 0.48
    arch = sbox(-aw / 2, -0.01, aw / 2, H - 0.13).union(Point(0, H - 0.13).buffer(aw / 2, quad_segs=24)).intersection(sbox(-W, -0.01, W, H - 0.07))
    c = pc.extrude("archv", arch, D + 0.1, "XZ", 0.0); _cut(b, c)
    P["wood"].append(b)
    return P


# ================================================================== LIGHTING
def wall_light_halo(Dm=0.30, depth=0.06):
    """Wall light: a flat round metal disc stood off the wall on a hidden drum, washing a halo of
    light onto the wall behind; opal ring diffuser in the gap."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    d1 = pc.cyl("disc", R, 0.012, (0, 0, 0), 128, 0.003); _rot([d1], "x", 90); _move([d1], (0, -depth / 2 + 0.012, R))
    d2 = pc.cyl("drum", R * 0.55, depth - 0.012, (0, 0, 0), 96, 0.001); _rot([d2], "x", 90); _move([d2], (0, depth / 2, R))
    g = pc.cyl("ring", R * 0.56, 0.004, (0, 0, 0), 96, 0.0); _rot([g], "x", 90); _move([g], (0, -depth / 2 + 0.016, R))
    P["metal"] += [d1, d2]; P["glass"].append(g)
    return P


def wall_light_tube(L=0.60, r=0.035, D=0.09):
    """Linear wall light: a horizontal opal tube held at both ends by round metal caps on short arms
    from a slim backplate."""
    P = {"metal": [], "glass": []}
    z = 0.06
    yc = -D / 2 + r + 0.005
    t = pc.cyl("tube", r, L - 0.06, (0, 0, 0), 64, 0.0); _rot([t], "y", 90); _move([t], (-(L - 0.06) / 2, yc, z))
    P["glass"].append(t)
    for sx in (-1, 1):
        c = pc.cyl(f"cap{sx}", r + 0.004, 0.03, (0, 0, 0), 48, 0.002); _rot([c], "y", 90)
        _move([c], (-L / 2 if sx < 0 else L / 2 - 0.03, yc, z)); P["metal"].append(c)
        P["metal"].append(pc.box(f"arm{sx}", (0.014, D / 2 - yc - 0.004, 0.014), (sx * (L / 2 - 0.015), (yc + D / 2 - 0.008) / 2, z), 0.001))
    P["metal"].append(pc.box("plate", (L - 0.02, 0.008, 0.045), (0, D / 2 - 0.004, z), 0.002))
    return P


def ceiling_ring_flush(Dm=0.60, H=0.06):
    """Flush ceiling light: a slim circular aluminium ring with an opal LED diffuser on its underside,
    held off the ceiling on a central round plate by three fine rods."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    w = 0.05
    prof = [(R - w, 0.0), (R, 0.0), (R, 0.024), (R - w, 0.024), (R - w, 0.0)]
    P["metal"].append(pc.lathe("ring", [(R - w, 0.003), (R, 0.003), (R, 0.024), (R - w, 0.024), (R - w, 0.003)], 160, smooth_angle=30))
    P["glass"].append(pc.lathe("diff", [(R - w + 0.004, 0.0), (R - 0.004, 0.0), (R - 0.004, 0.0035), (R - w + 0.004, 0.0035), (R - w + 0.004, 0.0)], 160))
    P["metal"].append(pc.cyl("plate", 0.08, 0.015, (0, 0, H - 0.015), 64, 0.002))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        P["metal"].append(_bar(f"rod{k}", (0.06 * math.cos(a), 0.06 * math.sin(a), H - 0.015), ((R - w / 2) * math.cos(a), (R - w / 2) * math.sin(a), 0.024), 0.003))
    return P


def ceiling_square_flush(S=0.45, H=0.08):
    """Flush ceiling light: a shallow square metal tray with softened corners and a flush opal
    diffuser, the tray stepped back from the ceiling by a smaller square neck."""
    P = {"metal": [], "glass": []}
    P["metal"].append(_rbox("tray", S, S, 0.004, 0.05, 0.02))
    P["glass"].append(_rbox("diff", S - 0.02, S - 0.02, 0.0, 0.0045, 0.015, bevel=0.0))
    P["metal"].append(_rbox("neck", S * 0.5, S * 0.5, 0.05, H, 0.01))
    return P


def chandelier_rings(D1=0.80, D2=0.55, drop=0.90):
    """Chandelier: two concentric slim LED rings hung at different heights on fine steel wires from
    a round canopy, the inner ring higher; opal diffusers on the underside."""
    P = {"metal": [], "glass": [], "base": []}
    for i, (Dm, z) in enumerate(((D1, 0.0), (D2, 0.18))):
        R = Dm / 2; w = 0.032
        P["metal"].append(pc.lathe(f"ring{i}", [(R - w, z + 0.003), (R, z + 0.003), (R, z + 0.03), (R - w, z + 0.03), (R - w, z + 0.003)], 160, smooth_angle=30))
        P["glass"].append(pc.lathe(f"diff{i}", [(R - w + 0.004, z), (R - 0.004, z), (R - 0.004, z + 0.0035), (R - w + 0.004, z + 0.0035), (R - w + 0.004, z)], 160))
        for k in range(3):
            a = math.radians(30 + 120 * k + 60 * i)
            x, y = (R - w / 2) * math.cos(a), (R - w / 2) * math.sin(a)
            P["base"].append(pc.tube(f"w{i}{k}", [(x, y, z + 0.03), (0.07 * math.cos(a), 0.07 * math.sin(a), drop - 0.03)], [0.0008, 0.0008], 8))
    P["base"].append(_canopy("canopy", drop, 0.09, 0.03))
    return P


def lantern_cube(S=0.26, H=0.40):
    """Lantern: a black steel square-section frame with four clear glass panes and a solid top with
    a flat loop handle; a pillar candle on the base plate."""
    P = {"metal": [], "glass": [], "wax": []}
    b = 0.012
    h = S / 2 - b / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"post{sx}{sy}", (b, b, H - 0.04), (sx * h, sy * h, 0.02 + (H - 0.04) / 2), 0.0008))
    P["metal"].append(pc.box("base", (S, S, 0.02), (0, 0, 0.01), 0.002))
    P["metal"].append(pc.box("top", (S, S, 0.02), (0, 0, H - 0.01), 0.002))
    for sy in (-1, 1):
        P["glass"].append(pc.box(f"gy{sy}", (S - 2 * b, 0.003, H - 0.04), (0, sy * h, 0.02 + (H - 0.04) / 2), 0.0))
    for sx in (-1, 1):
        P["glass"].append(pc.box(f"gx{sx}", (0.003, S - 2 * b, H - 0.04), (sx * h, 0, 0.02 + (H - 0.04) / 2), 0.0))
    hd = pc.extrude("handle", sbox(-0.07, 0, 0.07, 0.07).difference(sbox(-0.058, -0.01, 0.058, 0.058)), 0.012, "XZ", 0.0)
    _move([hd], (0, 0, H)); P["metal"].append(hd)
    P["wax"].append(pc.cyl("candle", 0.04, 0.15, (0, 0, 0.02), 48, 0.002))
    return P


# ================================================================== DECOR
def bowl_wide_low(Dm=0.46, H=0.11):
    """Centrepiece bowl: wide, shallow and thick-walled, turned from solid stone with a flat
    foot ring and a squared-off rim."""
    P = {"stone": []}
    R = Dm / 2
    prof = [(0, 0.0), (R * 0.45, 0.0), (R * 0.47, 0.006), (R * 0.85, H * 0.45), (R, H), (R - 0.016, H), (R * 0.82, H * 0.55),
            (R * 0.45, 0.022), (0, 0.022)]
    P["stone"].append(pc.lathe("bowl", prof, 128, smooth_angle=40))
    return P


def bowl_footed_steel(Dm=0.32, H=0.16):
    """Footed bowl: a hemispherical spun-metal bowl on a slim stem and flat round foot."""
    P = {"metal": []}
    R = Dm / 2; t = 0.003
    prof = [(0, 0.0), (0.07, 0.0), (0.07, 0.005), (0.012, 0.012), (0.012, 0.05)]
    for k in range(1, 13):
        a = math.radians(90 - 90 * k / 12 * 0.95)
        prof.append((max(0.012, R * math.cos(a)), 0.05 + (H - 0.05) * (1 - math.sin(a)) + 0.0))
    prof = prof[:5] + [(p[0], p[1]) for p in prof[5:]]
    top = prof[-1]
    prof += [(top[0] - t, top[1])] + [(max(0.0, p[0] - t), p[1] + t) for p in reversed(prof[5:-1])] + [(0, 0.05 + t)]
    P["metal"].append(pc.lathe("bowl", prof, 96, smooth_angle=40))
    return P


def sculpture_ring_block(W=0.24, H=0.40):
    """Table sculpture: a heavy flat metal ring stood upright in a slot in a low stone block."""
    P = {"metal": [], "stone": []}
    R = 0.15
    ring = pc.extrude("ring", Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - 0.035, quad_segs=48)), 0.025, "XZ", 0.0)
    _move([ring], (0, 0, H - R)); P["metal"].append(ring)
    P["stone"].append(pc.box("block", (W, 0.12, H - 2 * R + 0.02), (0, 0, (H - 2 * R + 0.02) / 2), 0.003))
    return P


def sculpture_arcs(W=0.36, H=0.42):
    """Table sculpture: two interlocking flat arcs of different radii, one standing inside the other,
    on a thin round base."""
    P = {"metal": [], "base": []}
    for i, (R, w, y) in enumerate(((0.17, 0.03, -0.012), (0.12, 0.03, 0.012))):
        a = Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - w, quad_segs=48)).intersection(sbox(-R, 0, R, R))
        o = pc.extrude(f"arc{i}", a, 0.02, "XZ", 0.0); _move([o], (0, y, 0.012)); P["metal"].append(o)
    P["base"].append(pc.cyl("base", 0.20, 0.012, (0, 0, 0), 96, 0.002))
    return P


def candle_columns(W=0.36):
    """Candle holders: three solid metal cylinders of graduated heights grouped on a line, each
    holding a pillar candle."""
    P = {"metal": [], "wax": []}
    for i, (h, x, y) in enumerate(((0.22, -0.11, 0.01), (0.15, 0.0, -0.02), (0.09, 0.11, 0.015))):
        P["metal"].append(pc.cyl(f"col{i}", 0.045, h, (x, y, 0), 64, 0.002))
        P["wax"].append(pc.cyl(f"cdl{i}", 0.035, 0.10, (x, y, h - 0.012), 48, 0.002))
    return P


def clock_bar(Dm=0.40):
    """Wall clock: a round face with no numerals, twelve slim raised bar indices, and two flat
    hands; thin metal bezel."""
    P = {"face": [], "metal": []}
    R = Dm / 2
    f = pc.cyl("face", R - 0.004, 0.02, (0, 0, 0), 128, 0.0015); _rot([f], "x", 90); _move([f], (0, 0.012, R)); P["face"].append(f)
    bz = pc.extrude("bezel", Point(0, 0).buffer(R, quad_segs=64).difference(Point(0, 0).buffer(R - 0.006, quad_segs=64)), 0.028, "XZ", 0.0)
    _move([bz], (0, -0.002, R)); P["metal"].append(bz)
    for k in range(12):
        a = math.radians(90 - 30 * k); L = 0.035 if k % 3 == 0 else 0.022
        ix = pc.box(f"i{k}", (0.006, 0.003, L), (0, 0, 0), 0.0)
        _rot([ix], "y", -(90 - 30 * k) + 90); _move([ix], ((R - 0.03) * math.cos(a), -0.0095, R + (R - 0.03) * math.sin(a)))
        P["metal"].append(ix)
    for name, L, ang, dy in (("hh", R * 0.5, 60, -0.011), ("mh", R * 0.78, -40, -0.0135)):
        hnd = pc.box(name, (0.008, 0.002, L), (0, 0, L / 2 - 0.015), 0.0)
        _rot([hnd], "y", ang); _move([hnd], (0, dy, R)); P["metal"].append(hnd)
    P["metal"].append(pc.cyl("hub", 0.009, 0.01, (0, 0, 0), 24, 0.001)); _rot(P["metal"][-1:], "x", 90); _move(P["metal"][-1:], (0, -0.006, R))
    return P


def tray_rect_rim(W=0.50, D=0.32):
    """Serving tray: rectangular, with a folded metal rim and rounded corners, and an inset stone
    or leather base panel."""
    P = {"metal": [], "base": []}
    r = 0.03
    outer = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), r)
    P["metal"].append(_ext("rim", outer.difference(outer.buffer(-0.006)), 0.0, 0.045))
    P["metal"].append(_ext("floor", outer.buffer(-0.002), 0.0, 0.004))
    P["base"].append(_ext("panel", outer.buffer(-0.008), 0.004, 0.010))
    return P


def plinth_cube(S=0.40, H=0.90, shadow=0.012):
    """Display plinth: a tall square column with a recessed shadow-gap toe and a separate top slab."""
    P = {"body": [], "top": []}
    P["body"].append(pc.box("col", (S, S, H - 0.04 - 0.03), (0, 0, 0.03 + (H - 0.07) / 2), 0.002))
    P["body"].append(pc.box("toe", (S - 2 * shadow, S - 2 * shadow, 0.0302), (0, 0, 0.0151), 0.0))
    P["top"].append(pc.box("top", (S + 0.01, S + 0.01, 0.04), (0, 0, H - 0.02), 0.002))
    return P


def hooks_dots(W=0.60, n=5):
    """Wall hooks: a row of round solid knobs on short stems, each with a flat face, on individual
    round backplates (no rail)."""
    P = {"metal": []}
    for k in range(n):
        x = -W / 2 + 0.05 + k * (W - 0.10) / (n - 1)
        bp = pc.cyl(f"bp{k}", 0.022, 0.006, (0, 0, 0), 48, 0.001); _rot([bp], "x", 90); _move([bp], (x, 0.022, 0.03))
        st = pc.cyl(f"st{k}", 0.008, 0.035, (0, 0, 0), 24, 0.0); _rot([st], "x", 90); _move([st], (x, 0.016, 0.03))
        kn = pc.cyl(f"kn{k}", 0.02, 0.016, (0, 0, 0), 48, 0.003); _rot([kn], "x", 90); _move([kn], (x, -0.018, 0.03))
        P["metal"] += [bp, st, kn]
    return P


# ================================================================== STORAGE
def dresser_grooved(W=1.40, D=0.48, H=0.82, n_col=2, n_row=3):
    """Low chest of drawers: flush drawer fronts with a continuous routed finger groove along the top
    edge of each front (no handles), on a recessed plinth."""
    P = {"body": [], "drawer": [], "legs": []}
    pl = 0.08
    P["legs"].append(pc.box("plinth", (W - 0.08, D - 0.08, pl), (0, 0.02, pl / 2), 0.0015))
    P["body"].append(pc.box("case", (W, D - 0.02, H - pl), (0, 0.01, pl + (H - pl) / 2), 0.002))
    cw = (W - 0.03) / n_col
    for c in range(n_col):
        x0 = -W / 2 + 0.015 + c * cw
        h = (H - pl - 0.03 - 0.004 * (n_row + 1)) / n_row
        for k in range(n_row):
            zb = pl + 0.015 + 0.004 + k * (h + 0.004)
            f = pc.box(f"dr{c}{k}", (cw - 0.008, 0.02, h), (x0 + cw / 2, -D / 2 + 0.01, zb + h / 2), 0.0015)
            g = pc.box("g", (cw - 0.06, 0.03, 0.018), (x0 + cw / 2, -D / 2 + 0.002, zb + h - 0.012), 0.0); _cut(f, g)
            P["drawer"].append(f)
    return P


def dresser_tall_chest(W=0.80, D=0.46, H=1.25, n=5):
    """Tall chest: five flush drawers whose fronts are cut back at a bevel along one vertical edge to
    form a continuous finger pull, on four slim tapered legs."""
    P = {"body": [], "drawer": [], "legs": []}
    lh = 0.16
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_taper_leg(f"leg{sx}{sy}", (sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), lh + 0.005), (sx * (W / 2 - 0.04), sy * (D / 2 - 0.05), 0.0), 0.017, 0.011))
    P["body"].append(pc.box("case", (W, D - 0.02, H - lh), (0, 0.01, lh + (H - lh) / 2), 0.002))
    h = (H - lh - 0.03 - 0.004 * (n + 1)) / n
    for k in range(n):
        zb = lh + 0.015 + 0.004 + k * (h + 0.004)
        f = pc.box(f"dr{k}", (W - 0.038, 0.02, h), (0, -D / 2 + 0.01, zb + h / 2), 0.0015)
        cutter = pc.box("cb", (0.06, 0.04, h + 0.02), (W / 2 - 0.019, -D / 2 - 0.006, zb + h / 2), 0.0)
        _rot([cutter], "z", 35, about=(W / 2 - 0.019, -D / 2, 0)); _cut(f, cutter)
        P["drawer"].append(f)
    return P


def vitrine_steel(W=0.90, D=0.40, H=1.80):
    """Display cabinet: slim black steel square-tube frame, clear glass sides, top and doors, glass
    shelves on steel clips and a solid wood base drawer."""
    P = {"metal": [], "glass": [], "wood": []}
    b = 0.02
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"p{sx}{sy}", (b, b, H), (sx * (W / 2 - b / 2), sy * (D / 2 - b / 2), H / 2), 0.001))
    for z in (0.02 + 0.22, H - b / 2):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"rx{z:.2f}{sy}", (W - 2 * b, b, b), (0, sy * (D / 2 - b / 2), z), 0.001))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"ry{z:.2f}{sx}", (b, D - 2 * b, b), (sx * (W / 2 - b / 2), 0, z), 0.001))
    P["metal"].append(pc.box("mull", (b, b, H - 0.27 - b), (0, -D / 2 + b / 2, 0.25 + (H - 0.27 - b) / 2), 0.001))
    P["wood"].append(pc.box("base", (W - 2 * b, D - 2 * b, 0.21), (0, 0, 0.125), 0.002))
    P["wood"].append(pc.box("drw", (W - 2 * b - 0.01, 0.02, 0.17), (0, -D / 2 + 0.01, 0.125), 0.0015))
    zg0, zg1 = 0.25, H - b
    for sx in (-1, 1):
        P["glass"].append(pc.box(f"door{sx}", ((W - 3 * b) / 2, 0.005, zg1 - zg0), (sx * (W / 4 - b / 4), -D / 2 + b / 2, (zg0 + zg1) / 2), 0.0))
        P["glass"].append(pc.box(f"side{sx}", (0.005, D - 2 * b, zg1 - zg0), (sx * (W / 2 - b / 2), 0, (zg0 + zg1) / 2), 0.0))
    P["glass"].append(pc.box("back", (W - 2 * b, 0.005, zg1 - zg0), (0, D / 2 - b / 2, (zg0 + zg1) / 2), 0.0))
    P["glass"].append(pc.box("roof", (W - 2 * b, D - 2 * b, 0.005), (0, 0, H - 0.003), 0.0))
    for z in (0.75, 1.25):
        P["glass"].append(pc.box(f"sh{z}", (W - 2 * b - 0.004, D - 2 * b - 0.004, 0.008), (0, 0, z), 0.0))
    return P


def cabinet_reeded(W=1.00, D=0.45, H=1.10):
    """Cabinet: two doors faced in close vertical reeds, a flush top with a shadow gap, inside
    shelves; on a slim black steel base frame."""
    P = {"body": [], "door": [], "legs": []}
    lh = 0.14
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(pc.box(f"l{sx}{sy}", (0.02, 0.02, lh), (sx * (W / 2 - 0.04), sy * (D / 2 - 0.05), lh / 2), 0.001))
    P["legs"].append(pc.box("frame", (W - 0.06, D - 0.08, 0.02), (0, 0.01, lh - 0.01), 0.001))
    P["body"].append(pc.box("case", (W, D - 0.025, H - lh), (0, 0.0125, lh + (H - lh) / 2), 0.002))
    dw = (W - 0.012) / 2
    for sx in (-1, 1):
        x0 = sx * (dw / 2 + 0.002)
        P["door"].append(pc.box(f"dpan{sx}", (dw, 0.014, H - lh - 0.012), (x0, -D / 2 + 0.007, lh + (H - lh) / 2), 0.001))
        n = int(dw / 0.022)
        for k in range(n):
            x = x0 - dw / 2 + 0.011 + k * (dw - 0.022) / (n - 1)
            P["door"].append(pc.cyl(f"reed{sx}{k}", 0.0085, H - lh - 0.03, (x, -D / 2 - 0.002, lh + 0.015), 16, 0.0))
    return P


def chest_flush(W=1.20, D=0.45, H=0.46):
    """Blanket chest: a plain lacquered box with a lift-up lid separated by a crisp shadow gap and a
    recessed finger pull at the front, on a recessed plinth."""
    P = {"body": [], "lid": []}
    pl = 0.05
    P["body"].append(pc.box("plinth", (W - 0.06, D - 0.06, pl), (0, 0, pl / 2), 0.0015))
    P["body"].append(pc.box("box", (W, D, H - pl - 0.05), (0, 0, pl + (H - pl - 0.05) / 2), 0.002))
    lid = pc.box("lid", (W, D, 0.042), (0, 0, H - 0.021), 0.002)
    _cut(lid, pc.box("pull", (0.18, 0.03, 0.022), (0, -D / 2, H - 0.042), 0.0))
    P["lid"].append(lid)
    return P


def ottoman_block(W=1.10, D=0.60, H=0.42):
    """Ottoman: a tailored upholstered block with welted edges, floating on a recessed dark plinth."""
    P = {"fabric": [], "base": []}
    pl = 0.06
    P["base"].append(pc.box("plinth", (W - 0.10, D - 0.10, pl), (0, 0, pl / 2), 0.0015))
    c, ws = pc.soft_box("block", (W, D, H - pl), (0, 0, pl + (H - pl) / 2), 0.03, 8, 0.012, 0.004, True, 0.0035)
    P["fabric"] += [c] + ws
    return P


def tray_table_x(Dm=0.60, H=0.52):
    """Tray table: a round lift-off metal tray with a raised rim, on a folding X-stand of flat black
    steel bars with a strap between the pairs."""
    P = {"metal": [], "frame": []}
    R = Dm / 2
    P["metal"].append(pc.lathe("tray", [(0, H - 0.04), (R, H - 0.04), (R, H), (R - 0.006, H), (R - 0.006, H - 0.034), (0, H - 0.034)], 128, smooth_angle=30))
    a = R * 0.62
    for sy in (-1, 1):
        for sx in (-1, 1):
            b = pc.box(f"bar{sx}{sy}", (0.018, 0.008, math.hypot(2 * a, H - 0.045)), (0, 0, 0), 0.001)
            _rot([b], "y", sx * math.degrees(math.atan2(2 * a, H - 0.045)))
            _move([b], (0, sy * (R * 0.55), (H - 0.045) / 2))
            P["frame"].append(b)
        P["frame"].append(pc.box(f"strap{sy}", (2 * a - 0.04, 0.006, 0.02), (0, sy * (R * 0.55), H - 0.055), 0.001))
    return P


def bookcase_grid(W=1.20, D=0.35, H=2.00, cols=3, rows=5):
    """Open bookcase: a black steel grid of square-tube uprights and rails, wood shelves dropped into
    each bay, and a few bays closed at the back by steel panels."""
    P = {"metal": [], "wood": []}
    b = 0.02
    xs = [-W / 2 + b / 2 + i * (W - b) / cols for i in range(cols + 1)]
    for x in xs:
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"u{x:.2f}{sy}", (b, b, H), (x, sy * (D / 2 - b / 2), H / 2), 0.001))
    zs = [0.06 + k * (H - 0.08) / rows for k in range(rows + 1)]
    for z in zs:
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"r{z:.2f}{sy}", (W - b, 0.012, 0.012), (0, sy * (D / 2 - b / 2), z), 0.0005))
        for c in range(cols):
            x = (xs[c] + xs[c + 1]) / 2
            P["wood"].append(pc.box(f"s{z:.2f}{c}", (xs[c + 1] - xs[c] - b - 0.002, D - 2 * b - 0.002, 0.022), (x, 0, z + 0.017), 0.0015))
    for (c, r) in [cr for cr in ((0, 1), (2, 3), (1, 4)) if cr[0] < cols and cr[1] < rows]:
        x = (xs[c] + xs[c + 1]) / 2
        P["metal"].append(pc.box(f"bk{c}{r}", (xs[c + 1] - xs[c] - b, 0.004, zs[r + 1] - zs[r] - 0.03), (x, D / 2 - b / 2, (zs[r] + zs[r + 1]) / 2 + 0.014), 0.0))
    return P


def bookcase_stagger(W=1.60, D=0.32, H=1.80):
    """Bookcase: thick solid shelves between slim vertical dividers that step left and right from
    shelf to shelf, so the bays stagger like brickwork."""
    P = {"wood": [], "divider": []}
    t = 0.03
    n = 5
    zs = [k * (H - t) / n for k in range(n + 1)]
    for k, z in enumerate(zs):
        P["wood"].append(pc.box(f"sh{k}", (W, D, t), (0, 0, z + t / 2), 0.002))
    for k in range(n):
        offs = (-0.30, 0.25) if k % 2 == 0 else (-0.05, 0.50)
        for i, x in enumerate((-W / 2 + t / 2, *offs, W / 2 - t / 2)):
            if i in (0, 3) and k % 2: continue                            # open ends on alternate rows
            P["divider"].append(pc.box(f"d{k}{i}", (t * 0.7, D - 0.01, zs[k + 1] - zs[k] - t), (x, 0, zs[k] + t + (zs[k + 1] - zs[k] - t) / 2), 0.0015))
    return P


def shelves_floating(W=1.20, D=0.24, n=3, gap=0.32):
    """Wall shelves: a set of thick floating shelves on hidden brackets, stepped in length."""
    P = {"wood": []}
    for k in range(n):
        w = W * (1.0 - 0.18 * k)
        x = (W - w) / 2 * (1 if k % 2 else -1)
        P["wood"].append(pc.box(f"sh{k}", (w, D, 0.045), (x, 0, 0.0225 + k * gap), 0.003))
    return P


def screen_slat_frame(W=1.50, H=1.80, n=3):
    """Room divider: three hinged panels, each a black steel frame filled with vertical wood slats
    spaced their own width apart."""
    P = {"metal": [], "wood": []}
    pw = W / n
    for p in range(n):
        x0 = -W / 2 + p * pw + 0.004
        x1 = x0 + pw - 0.008
        b = 0.018
        for x in (x0 + b / 2, x1 - b / 2):
            P["metal"].append(pc.box(f"st{p}{x:.2f}", (b, b, H - 0.02), (x, 0, 0.02 + (H - 0.02) / 2), 0.001))
        for z in (0.12, H - b / 2):
            P["metal"].append(pc.box(f"rl{p}{z:.2f}", (x1 - x0 - 2 * b, b, b), ((x0 + x1) / 2, 0, z), 0.001))
        for x in (x0 + b / 2, x1 - b / 2):
            P["metal"].append(pc.box(f"ft{p}{x:.2f}", (0.03, 0.30, 0.02), (x, 0, 0.01), 0.001))
        m = int((x1 - x0 - 2 * b) / 0.06)
        for k in range(m):
            x = x0 + b + 0.015 + k * (x1 - x0 - 2 * b - 0.03) / (m - 1)
            P["wood"].append(pc.box(f"sl{p}{k}", (0.03, 0.03, H - 0.12 - b - b / 2), (x, 0, 0.12 + b / 2 + (H - 0.12 - b - b / 2) / 2), 0.001))
    return P


def headboard_channel(W=1.90, H=1.20, D=0.08, n=8):
    """Wall headboard: a wide upholstered panel divided into deep vertical channels, set in a slim
    wood frame that runs across the top and down both sides."""
    P = {"fabric": [], "wood": []}
    f = 0.025
    cw = (W - 2 * f) / n
    for k in range(n):
        x = -W / 2 + f + cw / 2 + k * cw
        P["fabric"].append(pc.box(f"ch{k}", (cw - 0.003, D - 0.02, H - f - 0.08), (x, -0.005, 0.08 + (H - f - 0.08) / 2), 0.028, 5))
    P["wood"].append(pc.box("top", (W, D, f), (0, 0, H - f / 2), 0.002))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"side{sx}", (f, D, H - f), (sx * (W / 2 - f / 2), 0, (H - f) / 2), 0.002))
    return P


def dressing_floating(W=1.00, D=0.42, H=0.76):
    """Dressing table: a slim lacquered top with one shallow drawer, on a single bent black-steel sled
    frame at each end (floor rail, upright and top rail in one), and nothing else."""
    P = {"body": [], "drawer": [], "metal": []}
    P["body"].append(pc.box("top", (W, D, 0.10), (0, 0, H - 0.05), 0.002))
    f = pc.box("dr", (W - 0.30, 0.018, 0.07), (0, -D / 2 + 0.009, H - 0.05), 0.0015)
    _cut(f, pc.box("g", (0.25, 0.03, 0.016), (0, -D / 2, H - 0.10 + 0.008), 0.0)); P["drawer"].append(f)
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.06)
        b = 0.02
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"up{sx}{sy}", (b, b, H - 0.10), (x, sy * (D / 2 - 0.04), (H - 0.10) / 2), 0.001))
        P["metal"].append(pc.box(f"rail{sx}", (b, D - 0.08 - b - 0.001, b), (x, 0, b / 2), 0.001))
    return P


def mirror_backlit(W=0.70, H=1.00, D=0.04):
    """Wall mirror: a frameless rounded-rectangle mirror on a hidden box that throws an LED halo onto
    the wall; opal light strip set back behind the glass edge."""
    P = {"glass": [], "metal": []}
    r = 0.06
    g = pc.extrude("mirror", _soft(sbox(-W / 2, 0, W / 2, H), r), 0.006, "XZ", -D / 2 + 0.003)
    P["glass"].append(g)
    P["metal"].append(pc.extrude("box", _soft(sbox(-W / 2 + 0.05, 0.05, W / 2 - 0.05, H - 0.05), r * 0.6), D - 0.006, "XZ", 0.003))
    return P
