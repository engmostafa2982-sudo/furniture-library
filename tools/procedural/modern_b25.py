"""Batch 25: modern pieces for the room slots the modern style was short of (cushions, throws,
wall lights, mirrors, majlis service, entrance storage, bathroom fittings, kids' room,
desk accessories). Procedural builders, owned geometry. Each returns {slot: [objects]} in
metres, Z up, front -Y; wall pieces have the wall at +Y (z = 0 at their underside, the
mounting height is in the spec text). All designs are original."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from bedroom import _pillow
from modern_family import _tube, _fillet


def _tubeU(name, pts, rad, bend=0.04, ring=20):
    """Bent tube with consecutive duplicate points removed (they make doubled rings and faces)."""
    q = _fillet(pts, bend); out = [q[0]]
    for p in q[1:]:
        if np.linalg.norm(np.array(p) - np.array(out[-1])) > 1e-4: out.append(p)
    return pc.tube(name, out, [rad] * len(out), ring)


def _diskY(name, r, t, y_front, x=0.0, z=0.0, verts=64, bevel=0.0015):
    """Disc facing -Y, front face at y_front, depth t towards +Y."""
    o = pc.cyl(name, r, t, (0, 0, 0), verts, bevel)
    _rot([o], "x", -90)                                          # cylinder z 0..t -> y 0..t
    _move([o], (x, y_front, z))
    return o


def _boxY(name, w, d, h, x, y_front, z0, bevel=0.002):
    """Box w x d x h whose front face is at y_front and underside at z0."""
    return pc.box(name, (w, d, h), (x, y_front + d / 2, z0 + h / 2), bevel)


# ================================================================== TEXTILES
def _piped(name, w, d, t, loc, tilt=0.0, yaw=0.0, welt=0.004):
    c, ws = pc.soft_box(name, (w, d, t), (0, 0, 0), bevel=min(0.03, t * 0.3), cuts=10, crown=t * 0.35, side=0.008, welts=True, welt_r=welt)
    objs = [c] + ws
    for o in objs:
        o.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); o.location = loc; pc.apply_tf(o)
    return c, ws


def cushion_trio(S=0.50, s2=0.45, lw=0.60, lh=0.30):
    """Three sofa cushions as styled on a sofa corner: a piped square at the back, a smaller
    knife-edge square leaning on it, and a lumbar in front."""
    P = {"cushion": [], "fabric": [], "accent": []}
    c, ws = _piped("sq", S, S, 0.15, (0.0, 0.10, S / 2 * 0.98), tilt=78)
    P["cushion"].append(c); P["cushion"] += ws
    P["fabric"].append(_pillow("sq2", s2, s2, 0.14, (0.10, 0.0, s2 / 2 * 0.95), tilt=72, yaw=-6))
    P["accent"].append(_pillow("lum", lw, lh, 0.12, (0.02, -0.14, lh / 2 * 0.92), tilt=70, yaw=3))
    return P


def cushion_pair_piped(S=0.50, T=0.15):
    """Pair of piped box-edge velvet cushions, one standing, one leaning against it."""
    P = {"fabric": [], "accent": []}
    for k, (x, tilt, yaw) in enumerate(((-0.10, 80, 4), (0.14, 68, -8))):
        c, ws = _piped(f"c{k}", S, S, T, (x, 0.04 - k * 0.10, S / 2 * 0.97), tilt=tilt, yaw=yaw, welt=0.0045)
        P["fabric"].append(c); P["accent"] += ws
    return P


def throw_plain(W=0.50, D=0.34, n=4, t=0.02):
    """Folded throw with a plain stitched hem (no fringe): a 130 x 170 cm blanket folded in eight."""
    P = {"fabric": []}
    rng = np.random.default_rng(25)
    for k in range(n):
        c, _ = pc.soft_box(f"fold{k}", (W - 0.004 * k, D - 0.003 * k, t), (rng.normal(0, 0.003), rng.normal(0, 0.003), t / 2 + k * (t - 0.0015)),
                           0.008, 6, 0.004, 0.002, welts=False)
        P["fabric"].append(c)
    # rolled hem showing on the open edge
    P["fabric"].append(pc.tube("hem", [(-W / 2 + 0.01, -D / 2 + 0.004, n * (t - 0.0015) + 0.002), (W / 2 - 0.01, -D / 2 + 0.004, n * (t - 0.0015) + 0.002)], [0.004, 0.004], 10))
    return P


# ================================================================== LIGHTING
def sconce_cylinder(R=0.045, H=0.16, square=False, plate=0.11):
    """Up/down wall light: back plate, short stand-off, body (round tube or square box) open
    at both ends with recessed opal lenses. Wall at +Y."""
    P = {"metal": [], "glass": []}
    proj = 0.04 + R
    if square:
        P["metal"].append(_boxY("plate", plate * 0.55, 0.012, plate, 0, -0.012, H / 2 - plate / 2, 0.002))
        body = pc.extrude("body", sbox(-R, -R, R, R).difference(sbox(-R + 0.004, -R + 0.004, R - 0.004, R - 0.004)), H, "XY", H / 2)
        _move([body], (0, -proj, 0)); P["metal"].append(body)
        for z in (0.012, H - 0.016):
            P["glass"].append(pc.box(f"lens{z}", (2 * R - 0.01, 2 * R - 0.01, 0.004), (0, -proj, z), 0.0005))
    else:
        P["metal"].append(_diskY("plate", plate / 2 * 0.6, 0.012, -0.012, 0, H / 2))
        body = pc.lathe("body", [(R, 0), (R, H), (R - 0.0025, H), (R - 0.0025, 0)], segs=72)
        _move([body], (0, -proj, 0)); P["metal"].append(body)
        for z in (0.012, H - 0.016):
            P["glass"].append(pc.cyl(f"lens{z}", R - 0.004, 0.004, (0, -proj, z), 64, 0.0005))
    P["metal"].append(pc.box("arm", (0.022, proj - R + 0.002, 0.03), (0, -(proj - R) / 2 - 0.012, H / 2), 0.002))
    return P


def sconce_plate(Dm=0.30, depth=0.06):
    """Disc wall light: an opal disc held off the wall on a slim drum, the light washing the
    wall round its edge; a thin metal ring frames the face. Wall at +Y."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    P["metal"].append(_diskY("drum", R * 0.55, depth - 0.012, -(depth - 0.012), 0, R))
    P["glass"].append(_diskY("disc", R - 0.004, 0.01, -depth, 0, R, 128, 0.002))
    ring = pc.lathe("ring", [(R - 0.005, 0), (R, 0), (R, 0.014), (R - 0.005, 0.014)], segs=128)
    _rot([ring], "x", -90); _move([ring], (0, -depth - 0.002, R)); P["metal"].append(ring)
    return P


def sconce_globe_arm(R=0.075, reach=0.22):
    """Wall light: round back plate, a slim horizontal arm turning down at its end, opal globe
    on a small cup. Wall at +Y."""
    P = {"metal": [], "glass": []}
    z = 0.06 + 2 * R
    P["metal"].append(_diskY("plate", 0.04, 0.012, -0.012, 0, z))
    P["metal"].append(_tube("arm", [(0, -0.012, z), (0, -reach, z), (0, -reach, z - 0.03)], 0.006, 0.02))
    P["metal"].append(pc.cyl("cup", 0.026, 0.018, (0, -reach, z - 0.048), 48))
    P["glass"].append(pc.sphere("globe", R, (0, -reach, z - 0.048 - R + 0.008), 48))
    _move(P["metal"] + P["glass"], (0, 0, -(z - 0.048 - 2 * R + 0.008)))
    return P


def bar_light(L=0.60, r=0.018, proj=0.06):
    """IP44 bathroom bar light over a mirror: opal tube with metal end caps on two stand-off arms. Wall at +Y."""
    P = {"metal": [], "glass": []}
    z = 0.04
    P["glass"].append(pc.tube("tube", [(-L / 2 + 0.02, -proj, z), (L / 2 - 0.02, -proj, z)], [r, r], 48))
    P["glass"].append(pc.tube("diff", [(-L / 2 + 0.03, -proj, z), (L / 2 - 0.03, -proj, z)], [r * 0.7, r * 0.7], 32))
    P["glass"].append(pc.tube("led", [(-L / 2 + 0.03, -proj, z), (L / 2 - 0.03, -proj, z)], [r * 0.35, r * 0.35], 24))
    for s in (-1, 1):
        cap = pc.cyl(f"cap{s}", r + 0.003, 0.03, (0, 0, 0), 48); _rot([cap], "y", 90); _move([cap], (s * (L / 2 - 0.02) + (0.0 if s > 0 else -0.03) + (-0.0), -proj, z))
        P["metal"].append(cap)
        P["metal"].append(pc.box(f"arm{s}", (0.012, proj, 0.012), (s * (L / 2 - 0.08), -proj / 2, z), 0.002))
        P["metal"].append(_diskY(f"rose{s}", 0.022, 0.01, -0.01, s * (L / 2 - 0.08), z))
    _move(P["metal"] + P["glass"], (0, 0, 0.004))
    return P


def track_light(L=2.0, n=4):
    """Surface ceiling track with adjustable cylinder spots. The ceiling is the top (z = H)."""
    P = {"metal": []}
    H = 0.26
    P["metal"].append(pc.box("track", (L, 0.035, 0.035), (0, 0, H - 0.0175), 0.002))
    xs = np.linspace(-L / 2 + 0.25, L / 2 - 0.25, n)
    for k, x in enumerate(xs):
        P["metal"].append(pc.box(f"adp{k}", (0.05, 0.03, 0.03), (x, 0, H - 0.05), 0.003))
        P["metal"].append(pc.cyl(f"stem{k}", 0.006, 0.04, (x, 0, H - 0.105), 16))
        ang = [-25, 20, -15, 30][k % 4]
        head = pc.lathe(f"head{k}", [(0.0, 0.0), (0.03, 0.0), (0.032, 0.002), (0.032, 0.13), (0.03, 0.13), (0.026, 0.115), (0.0, 0.115)], segs=48)
        _move([head], (0, 0, -0.13)); _rot([head], "x", ang); _move([head], (x, 0, H - 0.105))
        P["metal"].append(head)
        P["metal"].append(pc.box(f"yoke{k}", (0.07, 0.006, 0.03), (x, 0, H - 0.11), 0.002))
    return P


# ================================================================== MIRRORS
def mirror_rounded(W=0.80, H=1.20, r=0.12, frame=0.012, depth=0.025):
    """Wall mirror, rounded-corner rectangle in a slim metal frame. Wall at +Y."""
    P = {"frame": [], "glass": []}
    outer = _soft(sbox(-W / 2, 0, W / 2, H), r)
    inner = _soft(sbox(-W / 2 + frame, frame, W / 2 - frame, H - frame), max(r - frame, 0.01))
    f = pc.extrude("frame", outer.difference(inner), depth, "XZ", 0.0, bevel=0.001)
    _move([f], (0, -depth / 2, 0)); P["frame"].append(f)
    g = pc.extrude("glass", inner.buffer(0.003), 0.005, "XZ", 0.0)
    _move([g], (0, -depth / 2 + 0.004, 0)); P["glass"].append(g)
    P["frame"].append(pc.box("back", (W - 0.06, 0.01, H - 0.06), (0, -0.005, H / 2), 0.001))
    return P


def mirror_round_wood(Dm=1.00, band=0.06, depth=0.035):
    """Large round wall mirror in a solid-wood frame with a softly rounded face. Wall at +Y."""
    P = {"frame": [], "glass": []}
    R = Dm / 2
    prof = [(R - band, 0.0), (R - 0.004, 0.0), (R, 0.004), (R, depth - 0.012), (R - 0.012, depth), (R - band + 0.008, depth), (R - band, depth - 0.008), (R - band, 0.0)]
    f = pc.lathe("frame", prof, segs=160); _rot([f], "x", 90); _move([f], (0, 0, R)); P["frame"].append(f)
    g = _diskY("glass", R - band + 0.006, 0.005, -depth + 0.012, 0, R, 160, 0.0)
    P["glass"].append(g)
    return P


# ================================================================== MAJLIS SERVICE
def mabkhara_block(S=0.12, H=0.17):
    """Incense burner: cast block on a recessed foot, a spun brass charcoal bowl set into the
    top, and a pierced brass lid."""
    P = {"body": [], "metal": []}
    P["body"].append(pc.box("foot", (S - 0.016, S - 0.016, 0.012), (0, 0, 0.006), 0.002))
    blk = _ext("block", _soft(sbox(-S / 2, -S / 2, S / 2, S / 2), 0.006).difference(Point(0, 0).buffer(0.042, quad_segs=24)), 0.012, H - 0.04, bevel=0.002)
    P["body"].append(blk)
    P["metal"].append(pc.lathe("bowl", [(0.0, H - 0.075), (0.036, H - 0.072), (0.043, H - 0.045), (0.047, H - 0.04), (0.044, H - 0.04), (0.04, H - 0.046), (0.0, H - 0.05)], segs=64))
    lid = pc.lathe("lid", [(0.046, H - 0.04), (0.046, H - 0.034), (0.03, H - 0.012), (0.008, H - 0.004), (0.0, H - 0.004), (0.0, H - 0.008), (0.006, H - 0.008), (0.027, H - 0.015), (0.043, H - 0.036), (0.043, H - 0.04)], segs=64)
    P["metal"].append(lid)
    P["metal"].append(pc.sphere("knob", 0.009, (0, 0, H + 0.002), 20))
    return P


def tray_serving(W=0.45, D=0.30, H=0.05, t=0.008):
    """Rectangular serving tray: solid-wood base and low rim, flat metal loop handles at the ends."""
    P = {"wood": [], "metal": []}
    out = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.02)
    P["wood"].append(_ext("base", out, 0.0, 0.012, bevel=0.001))
    P["wood"].append(_ext("rim", out.difference(out.buffer(-t, join_style=1)), 0.012, H, bevel=0.0015))
    for s in (-1, 1):
        x = s * (W / 2 + 0.012)
        P["metal"].append(_tube(f"h{s}", [(s * (W / 2 - 0.001), -0.06, H - 0.012), (x, -0.06, H - 0.012), (x, 0.06, H - 0.012), (s * (W / 2 - 0.001), 0.06, H - 0.012)], 0.004, 0.008))
    return P


def thermos_set(R=0.05, H=0.28, cups=4):
    """Arabic coffee service: a slim vacuum flask with a push lid, small handle-less cups
    (finjan), all on a round tray."""
    P = {"metal": [], "ceramic": [], "tray": []}
    Rt = 0.17
    P["tray"].append(pc.lathe("tray", [(0, 0), (Rt - 0.01, 0), (Rt, 0.004), (Rt + 0.002, 0.018), (Rt - 0.004, 0.018), (Rt - 0.008, 0.008), (0, 0.008)], segs=128))
    z0 = 0.008; fx = -0.06
    body = pc.lathe("flask", [(0, 0), (R - 0.004, 0), (R, 0.006), (R, H * 0.78), (R - 0.006, H * 0.82), (0.03, H * 0.86), (0.03, H * 0.9), (0, H * 0.9)], segs=72)
    _move([body], (fx, 0.02, z0)); P["metal"].append(body)
    cap = pc.lathe("cap", [(0, H * 0.9), (0.032, H * 0.9), (0.034, H * 0.96), (0.028, H), (0, H)], segs=64)
    _move([cap], (fx, 0.02, z0)); P["ceramic"].append(cap)
    for k in range(cups):
        a = math.radians(-40 + k * 30); x, y = 0.07 + 0.06 * math.cos(a), -0.02 + 0.07 * math.sin(a)
        c = pc.lathe(f"cup{k}", [(0, 0), (0.018, 0), (0.021, 0.004), (0.026, 0.045), (0.0235, 0.045), (0.019, 0.007), (0, 0.007)], segs=48)
        _move([c], (x, y, z0)); P["ceramic"].append(c)
    return P


def bowl_low(Dm=0.40, H=0.09, t=0.012):
    """Wide low centrepiece bowl with a thick rounded rim on a short foot ring."""
    P = {"body": []}
    R = Dm / 2
    prof = [(0, 0.012), (R * 0.32, 0.012), (R * 0.34, 0.0), (R * 0.40, 0.0), (R * 0.42, 0.012), (R * 0.8, H * 0.45), (R, H - 0.006), (R - 0.004, H), (R - t, H - 0.004),
            (R * 0.78 - t, H * 0.48), (R * 0.3, 0.012 + t), (0, 0.012 + t)]
    P["body"].append(pc.lathe("bowl", prof, segs=128))
    return P


def candles_concrete(n=3):
    """Three cast candle holders of different heights, each with a pillar candle."""
    P = {"body": [], "candle": []}
    spec = [(-0.08, 0.02, 0.055, 0.10, 0.10), (0.03, -0.02, 0.05, 0.16, 0.08), (0.12, 0.04, 0.045, 0.07, 0.12)][:n]
    for k, (x, y, r, h, ch) in enumerate(spec):
        b = pc.lathe(f"h{k}", [(0, 0), (r, 0), (r, h), (r * 0.72, h), (r * 0.72, h - 0.008), (0, h - 0.008)], segs=64)
        _move([b], (x, y, 0)); P["body"].append(b)
        c = pc.lathe(f"c{k}", [(0, 0), (r * 0.68, 0), (r * 0.68, ch - 0.004), (r * 0.6, ch), (0, ch - 0.006)], segs=48)
        _move([c], (x, y, h - 0.008)); P["candle"].append(c)
        P["candle"].append(pc.cyl(f"w{k}", 0.0012, 0.012, (x, y, h - 0.008 + ch - 0.006), 8, 0))
    return P


# ================================================================== DINING / ENTRANCE
def trolley_round(W=0.70, D=0.40, H=0.80, r=0.011):
    """Serving trolley: bent steel tube frame with rounded corners and a push handle, two
    solid-wood shelves with low rims, two castors and two glides."""
    P = {"metal": [], "wood": []}
    for s in (-1, 1):
        y = s * (D / 2 - r)
        pts = [(-W / 2 + r, y, 0.05), (-W / 2 + r, y, H - 0.02), (W / 2 - r, y, H - 0.02), (W / 2 - r, y, 0.05)]
        P["metal"].append(_tubeU(f"side{s}", pts, r, 0.06))
    P["metal"].append(_tubeU("handle", [(-W / 2 + r, -D / 2 + r, H - 0.02), (-W / 2 - 0.06, -D / 2 + r, H + 0.0), (-W / 2 - 0.06, D / 2 - r, H + 0.0), (-W / 2 + r, D / 2 - r, H - 0.02)], r, 0.04))
    for zz in (0.18, H - 0.14):
        top = _soft(sbox(-W / 2 + 2 * r, -D / 2 + 2 * r, W / 2 - 2 * r, D / 2 - 2 * r), 0.01)
        P["wood"].append(_ext(f"shelf{zz}", top, zz, zz + 0.018, bevel=0.0015))
        P["wood"].append(_ext(f"rim{zz}", top.buffer(-0.0005).difference(top.buffer(-0.012)), zz + 0.0185, zz + 0.045, bevel=0.0015))
        for s in (-1, 1):
            P["metal"].append(pc.tube(f"rail{zz}{s}", [(-W / 2 + r, s * (D / 2 - r), zz - 0.005), (W / 2 - r, s * (D / 2 - r), zz - 0.005)], [r * 0.8] * 2, 16))
    for x in (-W / 2 + r, W / 2 - r):
        for s in (-1, 1):
            y = s * (D / 2 - r)
            if x < 0:
                P["metal"].append(pc.cyl(f"glide{x}{s}", r * 1.2, 0.05, (x, y, 0.0), 24))
            else:
                P["metal"].append(pc.box(f"fork{s}", (0.03, 0.03, 0.02), (x, y, 0.045), 0.002))
                w = pc.cyl(f"wheel{s}", 0.03, 0.022, (0, 0, 0), 32); _rot([w], "y", 90); _move([w], (x - 0.011, y, 0.03))
                P["metal"].append(w)
    return P


def shoe_bench_slat(W=1.20, D=0.38, H=0.47):
    """Entrance shoe bench: slatted solid-wood seat on a closed-end frame with a slatted shoe
    shelf below and a loose upholstered pad on half the seat."""
    P = {"wood": [], "fabric": []}
    t = 0.03
    for s in (-1, 1):
        P["wood"].append(pc.box(f"end{s}", (t, D, H), (s * (W / 2 - t / 2), 0, H / 2), 0.002))
    n = 9; sw = (D - 0.02) / n
    for zz, nm in ((H - 0.028, "seat"), (0.09, "shelf")):
        for k in range(n):
            y = -D / 2 + 0.01 + sw * (k + 0.5)
            P["wood"].append(pc.box(f"{nm}{k}", (W - 2 * t, sw - 0.008, 0.028), (0, y, zz + 0.014), 0.0015))
        P["wood"].append(pc.box(f"{nm}rail", (W - 2 * t, 0.02, 0.05), (0, D / 2 - 0.01, zz - 0.025), 0.0015))
    c, _ = pc.soft_box("pad", (W / 2 - 0.04, D - 0.04, 0.05), (-W / 4 + 0.01, 0, H + 0.025), 0.015, 6, 0.006, 0.003, welts=False)
    P["fabric"].append(c)
    return P


def coat_rail(W=0.80, n=5, H=0.30, D=0.24):
    """Wall coat rack: solid-wood shelf on two flat steel brackets, a steel flat bar below
    carrying round-ended hooks. Wall at +Y."""
    P = {"metal": [], "wood": []}
    P["wood"].append(pc.box("shelf", (W, D, 0.024), (0, -D / 2, H - 0.012), 0.002))
    for s in (-1, 1):
        x = s * (W / 2 - 0.08)
        br = pc.extrude(f"br{s}", Polygon([(0, H - 0.024), (-D + 0.04, H - 0.024), (-D + 0.04, H - 0.03), (-0.006, H - 0.12), (0, H - 0.12)]), 0.006, "YZ", x)
        P["metal"].append(br)
    P["metal"].append(pc.box("bar", (W, 0.006, 0.05), (0, -0.003, 0.06), 0.0015))
    for k, x in enumerate(np.linspace(-W / 2 + 0.08, W / 2 - 0.08, n)):
        P["metal"].append(_tube(f"hook{k}", [(x, -0.006, 0.06), (x, -0.07, 0.06), (x, -0.085, 0.085)], 0.005, 0.02))
        P["metal"].append(pc.sphere(f"knob{k}", 0.009, (x, -0.086, 0.088), 16))
    return P


def wall_panel_vgroove(W=1.20, H=2.40, t=0.018, pitch=0.10):
    """Painted MDF wall panel with vertical V-grooves (boards with chamfered front edges, so
    each joint reads as a V), over a shadow-gap skirting. Wall at +Y."""
    P = {"panel": []}
    n = int(round(W / pitch)); bw = W / n
    for k in range(n):
        x = -W / 2 + bw * (k + 0.5)
        h = bw / 2 - 0.0004                                      # 0.8 mm joint between boards
        prof = Polygon([(-h, 0), (h, 0), (h, -t + 0.004), (h - 0.004, -t), (-h + 0.004, -t), (-h, -t + 0.004)])
        b = pc.extrude(f"b{k}", prof, H - 0.10, "XY", 0.10 + (H - 0.10) / 2)
        _move([b], (x, 0, 0)); P["panel"].append(b)
    P["panel"].append(pc.box("skirt", (W, t - 0.008, 0.08), (0, -(t - 0.008) / 2, 0.04), 0.001))
    return P


def tray_leather(W=0.30, D=0.20, H=0.04):
    """Catch-all valet tray: one piece of leather with its sides turned up and each corner
    pinched into a tab held by a metal press stud."""
    P = {"leather": [], "metal": []}
    th = 0.003
    outer = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.004)
    P["leather"].append(_ext("base", outer, 0.0, th, bevel=0.0006))
    P["leather"].append(_ext("walls", outer.buffer(-0.0003).difference(outer.buffer(-th, join_style=2)), th + 0.0004, H, bevel=0.0006))
    for sx in (-1, 1):
        for sy in (-1, 1):
            tab = Polygon([(0, 0), (0.016, 0.0), (0.016, H * 0.75), (0, H * 0.9)])
            t = pc.extrude(f"tab{sx}{sy}", tab, th, "XZ", 0.0, bevel=0.0)
            _rot([t], "z", 45 * sx * sy + (180 if sx < 0 else 0)); _move([t], (sx * (W / 2 - 0.002), sy * (D / 2 - 0.002), th))
            P["leather"].append(t)
            P["metal"].append(pc.sphere(f"stud{sx}{sy}", 0.0045, (sx * (W / 2 + 0.006), sy * (D / 2 + 0.006), H * 0.55), 16))
    return P


def umbrella_stand_square(S=0.24, H=0.52):
    """Umbrella stand: square folded-steel sleeve with a bevelled top edge, a removable drip tray
    and a slim cross divider."""
    P = {"metal": []}
    t = 0.003
    ring = sbox(-S / 2, -S / 2, S / 2, S / 2).difference(sbox(-S / 2 + t, -S / 2 + t, S / 2 - t, S / 2 - t))
    P["metal"].append(_ext("sleeve", ring, 0.012, H, bevel=0.0008))
    P["metal"].append(_ext("tray", sbox(-S / 2 - 0.004, -S / 2 - 0.004, S / 2 + 0.004, S / 2 + 0.004).difference(sbox(-S / 2 + 0.002, -S / 2 + 0.002, S / 2 - 0.002, S / 2 - 0.002)), 0.0, 0.03, bevel=0.0008))
    P["metal"].append(pc.box("floor", (S - 0.004, S - 0.004, 0.004), (0, 0, 0.012), 0.0005))
    P["metal"].append(pc.box("div1", (S - 2 * t, 0.003, 0.08), (0, 0, H - 0.06), 0.0005))
    P["metal"].append(pc.box("div2", (0.003, S - 2 * t, 0.08), (0, 0, H - 0.06), 0.0005))
    return P


# ================================================================== BATHROOM
def hamper_felt(Dm=0.40, H=0.55):
    """Laundry hamper: thick wool-felt cylinder with a fitted felt lid and two leather pull tabs."""
    P = {"fabric": [], "leather": []}
    R = Dm / 2; t = 0.006
    P["fabric"].append(pc.lathe("body", [(0, 0), (R - 0.004, 0), (R, 0.006), (R, H), (R - t, H), (R - t, t), (0, t)], segs=96))
    lid = pc.lathe("lid", [(0, H + 0.004), (R + 0.004, H + 0.004), (R + 0.004, H - 0.03), (R + 0.004 - t, H - 0.03), (R + 0.004 - t, H + 0.004 - t * 0), (0, H + 0.004)], segs=96)
    P["fabric"].append(pc.cyl("lidtop", R + 0.004, t, (0, 0, H), 96, 0.002))
    P["fabric"].append(pc.lathe("lidskirt", [(R + 0.004, H), (R + 0.004, H - 0.03), (R - 0.0005, H - 0.03), (R - 0.0005, H)], segs=96))
    bpy.data.objects.remove(lid)
    P["leather"].append(_tube("tab", [(-0.04, 0, H + t + 0.002), (0, 0, H + t + 0.02), (0.04, 0, H + t + 0.002)], 0.005, 0.02))
    for s in (-1, 1):
        tb = pc.box(f"side{s}", (0.06, 0.004, 0.03), (0, 0, 0), 0.001); _rot([tb], "z", 90 * s + 90); _move([tb], (s * (R + 0.002), 0, H - 0.08))
        P["leather"].append(tb)
    return P


def bath_spout_wall(reach=0.20, W=0.20):
    """Wall-mounted bath spout with a separate round mixer plate and lever above. Wall at +Y.
    z = 0 is the underside of the spout (mounted about 150 mm over the bath rim)."""
    P = {"metal": []}
    z = 0.025
    P["metal"].append(_diskY("rose", 0.03, 0.01, -0.01, 0, z))
    P["metal"].append(pc.box("spout", (0.05, reach, 0.025), (0, -reach / 2 - 0.01, z), 0.006))
    P["metal"].append(pc.box("lip", (0.04, 0.012, 0.006), (0, -reach - 0.004, z - 0.012), 0.001))
    zp = 0.18
    P["metal"].append(_diskY("plate", 0.075, 0.008, -0.008, 0, zp, 96, 0.002))
    P["metal"].append(_diskY("hub", 0.022, 0.03, -0.038, 0, zp))
    P["metal"].append(pc.box("lever", (0.012, 0.012, 0.09), (0, -0.044, zp + 0.04), 0.004))
    return P


def hooks_bar(W=0.30, n=3):
    """Robe hook bar: flat bar on two concealed fixings with round pins ending in a disc. Wall at +Y."""
    P = {"metal": []}
    P["metal"].append(pc.box("bar", (W, 0.01, 0.025), (0, -0.005, 0.0125), 0.003))
    for k, x in enumerate(np.linspace(-W / 2 + 0.05, W / 2 - 0.05, n)):
        P["metal"].append(pc.tube(f"pin{k}", [(x, -0.01, 0.0125), (x, -0.06, 0.0125)], [0.005, 0.005], 20))
        P["metal"].append(_diskY(f"end{k}", 0.012, 0.005, -0.065, x, 0.0125))
    return P


def bath_set_cast(n=3):
    """Bathroom counter set: soap dispenser, tumbler and soap dish in cast stone-resin, with a
    metal pump."""
    P = {"ceramic": [], "metal": []}
    disp = pc.lathe("disp", [(0, 0), (0.035, 0), (0.037, 0.006), (0.037, 0.15), (0.03, 0.16), (0.012, 0.165), (0, 0.165)], segs=64)
    _move([disp], (-0.09, 0.02, 0)); P["ceramic"].append(disp)
    P["metal"].append(pc.cyl("collar", 0.014, 0.012, (-0.09, 0.02, 0.163), 32))
    P["metal"].append(pc.cyl("stem", 0.006, 0.03, (-0.09, 0.02, 0.175), 16))
    P["metal"].append(pc.box("nozzle", (0.012, 0.045, 0.012), (-0.09, -0.002, 0.205), 0.003))
    tum = pc.lathe("tumbler", [(0, 0), (0.035, 0), (0.037, 0.005), (0.037, 0.11), (0.031, 0.11), (0.031, 0.008), (0, 0.008)], segs=64)
    _move([tum], (0.0, 0.03, 0)); P["ceramic"].append(tum)
    dish = pc.lathe("dish", [(0, 0), (0.05, 0), (0.055, 0.004), (0.058, 0.02), (0.052, 0.02), (0.045, 0.01), (0, 0.01)], segs=64)
    _rot([dish], "z", 0); _move([dish], (0.10, -0.01, 0)); P["ceramic"].append(dish)
    return P


def shattaf_plate(H=0.30):
    """Hand bidet sprayer on a square wall plate that carries the stop valve, outlet and holder,
    with a smooth hose and a slim square spray head. Wall at +Y."""
    P = {"metal": []}
    m = P["metal"]
    m.append(_boxY("plate", 0.06, 0.01, 0.12, 0, -0.01, H - 0.14, 0.003))
    m.append(_diskY("valve", 0.014, 0.025, -0.035, -0.012, H - 0.04))
    m.append(pc.box("vlever", (0.04, 0.008, 0.008), (-0.012, -0.04, H - 0.04), 0.002))
    m.append(_diskY("outlet", 0.01, 0.02, -0.03, 0.015, H - 0.12))
    m.append(pc.box("holder", (0.035, 0.03, 0.012), (0.0, -0.025, H - 0.08), 0.003))
    head = pc.box("head", (0.03, 0.022, 0.13), (0.0, -0.045, H - 0.085), 0.006)
    m.append(head)
    # hose: down from the outlet, a wide U at the bottom, up the other side to the head's tail
    hp = [(0.015, -0.03, H - 0.125), (0.03, -0.05, H - 0.17), (0.035, -0.06, 0.10), (0.025, -0.065, 0.03), (-0.01, -0.065, 0.012),
          (-0.045, -0.06, 0.03), (-0.05, -0.05, H - 0.21), (0.0, -0.045, H - 0.16)]
    m.append(_tubeU("hose", hp, 0.0055, 0.04, 14))
    return P


# ================================================================== KIDS / OFFICE
def nightstand_kid_round(W=0.40, D=0.34, H=0.45, plinth=0.05):
    """Child's bedside: rounded-corner cabinet with an open niche over a drawer with a round
    finger hole, on a recessed plinth."""
    P = {"body": [], "drawer": [], "base": []}
    P["base"].append(_ext("plinth", _soft(sbox(-W / 2 + 0.03, -D / 2 + 0.03, W / 2 - 0.03, D / 2 - 0.03), 0.02), 0.0, plinth, bevel=0.002))
    shell = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.05)
    P["body"].append(_ext("carcass", shell, plinth, H, bevel=0.004))
    hz = H - plinth
    zn0, zn1 = plinth + hz * 0.52, H - 0.03
    cut = pc.box("niche", (W - 0.04, D, zn1 - zn0), (0, -D / 2 + 0.02, (zn0 + zn1) / 2), 0.0)
    m = P["body"][0].modifiers.new("b", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"; pc.apply_mods(P["body"][0]); bpy.data.objects.remove(cut)
    dr = _soft(sbox(-W / 2 + 0.03, 0, W / 2 - 0.03, hz * 0.52 - 0.05), 0.02).difference(Point(0, hz * 0.52 - 0.09).buffer(0.016, quad_segs=24))
    f = pc.extrude("drawer", dr, 0.018, "XZ", 0.0, bevel=0.0015); _move([f], (0, -D / 2 - 0.007, plinth + 0.02))
    P["drawer"].append(f)
    return P


def desk_pad(W=0.80, D=0.40):
    """Desk pad in leather with stitched edges, plus a solid-wood pen tray with two wells."""
    P = {"leather": [], "wood": []}
    pad = _ext("pad", _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.02), 0.0, 0.004, bevel=0.0012)
    P["leather"].append(pad)
    P["leather"].append(_ext("stitch", _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.02).buffer(-0.008).difference(_soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.02).buffer(-0.0095)), 0.004, 0.0048))
    tw, td, th = 0.26, 0.08, 0.025
    tray = _ext("tray", _soft(sbox(-tw / 2, -td / 2, tw / 2, td / 2), 0.012), 0.0, th, bevel=0.002)
    for k, x in enumerate((-0.06, 0.06)):
        cut = _ext(f"well{k}", _pill(0.10, 0.05, x, 0), 0.008, th + 0.01)
        mm = tray.modifiers.new(f"w{k}", "BOOLEAN"); mm.object = cut; mm.operation = "DIFFERENCE"; pc.apply_mods(tray); bpy.data.objects.remove(cut)
    _move([tray], (W / 2 + 0.03 + tw / 2 - 0.29, D / 2 + td / 2 + 0.03, 0))
    P["wood"].append(tray)
    return P


def magazine_files_steel(n=2, W=0.10, D=0.25, H=0.31):
    """Pair of magazine files in folded powder-coated steel, the front cut on a slope, with a
    round finger hole, holding a few periodicals."""
    P = {"metal": [], "paper": []}
    t = 0.0015
    side = Polygon([(-D / 2, 0), (D / 2, 0), (D / 2, H), (0.02, H), (-D / 2, H * 0.45)])
    for k in range(n):
        x0 = (k - (n - 1) / 2) * (W + 0.012)
        for s in (-1, 1):
            p = pc.extrude(f"side{k}{s}", side.difference(Point(D / 2 - 0.04, H - 0.05).buffer(0.014, quad_segs=16)), t, "YZ", x0 + s * (W / 2 - t / 2))
            P["metal"].append(p)
        wi = W - 2 * t - 0.0004                                   # panels sit between the sides, not over them
        P["metal"].append(pc.box(f"back{k}", (wi, t, H - t - 0.0002), (x0, D / 2 - t / 2 - 0.0002, t + (H - t) / 2), 0.0004))
        P["metal"].append(pc.box(f"floor{k}", (wi, D - 0.0008, t), (x0, 0, t / 2 + 0.0002), 0.0004))
        P["metal"].append(pc.box(f"front{k}", (wi, t, H * 0.45 - t - 0.0002), (x0, -D / 2 + t / 2 + 0.0002, t + (H * 0.45 - t) / 2), 0.0004))
        for j in range(3):
            P["paper"].append(pc.box(f"mag{k}{j}", (W - 0.01, 0.006, H * 0.9 - j * 0.01), (x0, 0.04 + j * 0.008 - 0.03, H * 0.45 - j * 0.005 + 0.005), 0.001))
            _rot([P["paper"][-1]], "x", -8, about=(x0, 0.04, 0.0))
    return P
