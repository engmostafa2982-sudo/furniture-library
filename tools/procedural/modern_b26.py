"""Batch 26: modern pieces for the five room-kit slots still thin after batch 25 (children's
nightstand, serving trolley, entrance joinery, roll holder, robe hooks). Procedural builders,
owned geometry. Each returns {slot: [objects]} in metres, Z up, front -Y; wall pieces have the
wall at +Y (z = 0 at their underside, the mounting height is in the spec text). All designs
are original."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
import proc_common as pc
from warm_living import _ext, _soft
from classic_living import _rot, _move
from modern_b25 import _diskY, _boxY, _tubeU


def _cut(target, cutter):
    m = target.modifiers.new("c", "BOOLEAN"); m.object = cutter; m.operation = "DIFFERENCE"
    pc.apply_mods(target); bpy.data.objects.remove(cutter)


def _roll(name, x, y, z, axis="x", L=0.098):
    """Toilet roll (outer 58 mm radius, 23 mm core) centred at (x, y, z), axis along x or z."""
    r = pc.lathe(name, [(0.023, -L / 2), (0.058, -L / 2), (0.058, L / 2), (0.023, L / 2), (0.023, -L / 2)], 64)
    if axis == "x": _rot([r], "y", 90)
    _move([r], (x, y, z))
    return r


# ================================================================== KIDS' NIGHTSTANDS
def nightstand_kid_open(W=0.38, D=0.32, H=0.48, leg_h=0.14, r=0.04):
    """Child's open bedside: a rounded lacquered box with two open cubbies one over the other
    (no drawers, nothing to trap fingers), on four short round oak legs."""
    P = {"body": [], "legs": []}
    shell = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), r)
    body = _ext("body", shell, leg_h, H, bevel=0.004)
    t = 0.018; hz = H - leg_h; mid = leg_h + hz / 2
    for k, (z0, z1) in enumerate(((leg_h + t, mid - t / 2), (mid + t / 2, H - t))):
        c = pc.box(f"cub{k}", (W - 2 * t, D, z1 - z0), (0, -t - 0.001, (z0 + z1) / 2), 0.0)
        _cut(body, c)
    P["body"].append(body)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(pc.cyl(f"leg{sx}{sy}", 0.016, leg_h - 0.0004, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), 0.0), 32, 0.002))
    return P


def nightstand_kid_drum(Dm=0.38, H=0.46, top_t=0.025):
    """Child's drum bedside: a lacquered cylinder with a tall rounded opening at the front and a
    shelf inside, under a solid oak lid that overhangs by 1 cm."""
    P = {"body": [], "top": []}
    R = Dm / 2; t = 0.015
    body = pc.lathe("drum", [(0, 0), (R - 0.004, 0), (R, 0.004), (R, H - top_t - 0.0004), (R - t, H - top_t - 0.0004), (R - t, t), (0, t)], segs=96)
    op = _soft(sbox(-0.12, 0.05, 0.12, H - top_t - 0.05), 0.06)
    c = pc.extrude("open", op, Dm, "XZ", 0.0); _move([c], (0, -R, 0))
    _cut(body, c)
    P["body"].append(body)
    P["body"].append(pc.cyl("shelf", R - t - 0.0005, 0.015, (0, 0, (H - top_t) * 0.5), 96, 0.001))
    P["top"].append(pc.cyl("lid", R + 0.01, top_t, (0, 0, H - top_t), 96, 0.004))
    return P


# ================================================================== SERVING TROLLEYS
def trolley_glass(W=0.80, D=0.45, H=0.82, s=0.02):
    """Serving trolley: square-section steel frame with a side push bar, two tempered smoked-glass
    shelves set into the frame, two castors and two glides."""
    P = {"metal": [], "glass": []}
    xs, ys = (-W / 2 + s / 2, W / 2 - s / 2), (-D / 2 + s / 2, D / 2 - s / 2)
    for x in xs:
        for y in ys:
            P["metal"].append(pc.box(f"post{x}{y}", (s, s, H - 0.06), (x, y, 0.06 + (H - 0.06) / 2), 0.001))
    for zz in (0.20, H - 0.02):
        for y in ys:
            P["metal"].append(pc.box(f"rx{zz}{y}", (W - 2 * s - 0.0006, s, s), (0, y, zz - s / 2), 0.001))
        for x in xs:
            P["metal"].append(pc.box(f"ry{zz}{x}", (s, D - 2 * s - 0.0006, s), (x, 0, zz - s / 2), 0.001))
        P["glass"].append(pc.box(f"glass{zz}", (W - 2 * s - 0.004, D - 2 * s - 0.004, 0.008), (0, 0, zz - s + 0.004 + 0.0004), 0.001))
    P["metal"].append(_tubeU("bar", [(W / 2 - s / 2, -D / 2 + 0.06, H - 0.10), (W / 2 + 0.05, -D / 2 + 0.06, H - 0.10),
                                     (W / 2 + 0.05, D / 2 - 0.06, H - 0.10), (W / 2 - s / 2, D / 2 - 0.06, H - 0.10)], 0.009, 0.025))
    for y in ys:
        P["metal"].append(pc.cyl(f"glide{y}", 0.012, 0.06, (xs[0], y, 0.0), 24))
        P["metal"].append(pc.box(f"fork{y}", (0.03, 0.03, 0.02), (xs[1], y, 0.05), 0.002))
        w = pc.cyl(f"wheel{y}", 0.032, 0.022, (0, 0, 0), 32); _rot([w], "y", 90); _move([w], (xs[1] - 0.011, y, 0.032))
        P["metal"].append(w)
    return P


def trolley_tiers(W=0.46, D=0.36, H=0.78, n=3):
    """Three-tier utility trolley: pressed-steel trays with rolled 6 cm rims on four round posts,
    a top handle loop and four castors."""
    P = {"metal": [], "trim": []}
    r = 0.009; zs = np.linspace(0.12, H - 0.16, n)
    tray = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.03)
    for k, z in enumerate(zs):
        P["metal"].append(_ext(f"tray{k}", tray, z, z + 0.002, bevel=0.0006))
        P["metal"].append(_ext(f"rim{k}", tray.buffer(-0.0003).difference(tray.buffer(-0.0025)), z + 0.0024, z + 0.06, bevel=0.0006))
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.035), sy * (D / 2 - 0.035)
            P["metal"].append(pc.cyl(f"post{sx}{sy}", r, H - 0.18 - 0.07, (x, y, 0.07), 24))
            P["trim"].append(pc.box(f"fork{sx}{sy}", (0.026, 0.026, 0.02), (x, y, 0.059), 0.002))
            w = pc.cyl(f"wheel{sx}{sy}", 0.025, 0.02, (0, 0, 0), 32); _rot([w], "y", 90); _move([w], (x - 0.01, y, 0.025))
            P["trim"].append(w)
    P["metal"].append(_tubeU("handle", [(-W / 2 + 0.035, -D / 2 + 0.035, H - 0.18), (-W / 2 + 0.035, -D / 2 + 0.035, H - 0.01),
                                        (-W / 2 + 0.035, D / 2 - 0.035, H - 0.01), (-W / 2 + 0.035, D / 2 - 0.035, H - 0.18)], r, 0.04))
    return P


# ================================================================== ENTRANCE JOINERY
def wall_panel_fluted(W=1.20, H=2.40, t=0.022, pitch=0.03):
    """Painted MDF wall panel with half-round reeds (3 cm pitch) above a flat 10 cm skirting band.
    Built as a backing board with each reed a separate profile let into it. Wall at +Y."""
    P = {"panel": []}
    n = int(round(W / pitch)); p = W / n; rr = p / 2 - 0.0004; bump = rr * 0.55
    bd = t - bump                                                # backing board depth
    P["panel"].append(pc.box("board", (W, bd, H), (0, -bd / 2, H / 2), 0.001))
    for k in range(n):
        cx = -W / 2 + p * (k + 0.5)
        pts = [(cx + rr * math.cos(a), -bd - bump * math.sin(a)) for a in np.linspace(math.pi, 0, 13)]
        pts = [(pts[0][0], -bd + 0.0006)] + pts + [(pts[-1][0], -bd + 0.0006)]
        P["panel"].append(pc.extrude(f"reed{k}", Polygon(pts), H - 0.10, "XY", 0.10 + (H - 0.10) / 2))
    return P


def skirting_shadow(L=2.40, H=0.08, d=0.015):
    """Flush aluminium skirting profile: a 15 mm face set in line with the plaster, with a 10 mm
    shadow reveal above it. Wall at +Y."""
    P = {"metal": [], "trim": []}
    prof = Polygon([(0, 0), (0, H), (-0.004, H), (-0.004, H - 0.01), (-d, H - 0.01), (-d, 0.0)])
    o = pc.extrude("profile", prof, L, "YZ", 0.0); P["metal"].append(o)
    P["trim"].append(pc.box("reveal", (L, 0.002, 0.01), (0, -0.001, H - 0.005 + 0.0004), 0.0))   # dark shadow strip
    return P


# ================================================================== ROLL HOLDERS
def roll_holder_shelf(W=0.18, Dp=0.11):
    """Roll holder with a phone shelf: a flat plate shelf on a concealed bracket, with an open arm
    beneath it. Wall at +Y."""
    P = {"metal": [], "paper": []}
    z = 0.065
    P["metal"].append(_boxY("bracket", 0.03, 0.006, 0.09, -W / 2 + 0.02, -0.006, z - 0.03, 0.002))
    P["metal"].append(_boxY("shelf", W, Dp, 0.006, 0, -Dp, z + 0.065, 0.0015))
    P["metal"].append(_tubeU("arm", [(-W / 2 + 0.02, -0.0062, z), (-W / 2 + 0.02, -0.075, z), (W / 2 - 0.035, -0.075, z)], 0.006, 0.012, 20))
    P["paper"].append(_roll("roll", -W / 2 + 0.03 + 0.049 + 0.006, -0.075, z))
    return P


def roll_stand(H=0.70, Rb=0.11):
    """Freestanding roll stand: weighted round base, a pole that stores two spare rolls, and an
    open arm at the top for the roll in use."""
    P = {"metal": [], "paper": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (Rb - 0.004, 0), (Rb, 0.004), (Rb - 0.01, 0.014), (0, 0.016)], segs=96))
    P["metal"].append(pc.cyl("pole", 0.009, H - 0.016 - 0.02, (0, 0, 0.016), 32))
    P["metal"].append(pc.sphere("knob", 0.014, (0, 0, H - 0.014), 24))
    P["metal"].append(_tubeU("arm", [(0, 0, H - 0.12), (0.0, -0.075, H - 0.12), (0.12, -0.075, H - 0.12)], 0.006, 0.02, 16))
    P["paper"].append(_roll("top", 0.055, -0.075, H - 0.12))
    for k in range(2):
        P["paper"].append(_roll(f"spare{k}", 0, 0, 0.0165 + 0.049 + k * 0.0985, axis="z"))
    return P


def roll_holder_double(W=0.17, gap=0.135):
    """Double roll holder: one tall slim wall plate with two open arms one above the other, the
    lower for the roll in use and the upper for a spare. Wall at +Y."""
    P = {"metal": [], "paper": []}
    z0 = 0.065; x0 = -W / 2 + 0.015
    P["metal"].append(_boxY("plate", 0.03, 0.008, gap + 0.05, x0, -0.008, z0 - 0.025, 0.003))
    for k, z in enumerate((z0, z0 + gap)):
        P["metal"].append(_tubeU(f"arm{k}", [(x0, -0.0082, z), (x0, -0.08, z), (W / 2 - 0.01, -0.08, z)], 0.006, 0.012, 20))
        P["paper"].append(_roll(f"roll{k}", x0 + 0.012 + 0.049, -0.08, z))
    return P


# ================================================================== ROBE HOOKS
def hooks_knob_pair(spacing=0.15):
    """Pair of turned solid-oak peg hooks with a mushroom head. Wall at +Y."""
    P = {"wood": []}
    for k, x in enumerate((-spacing / 2, spacing / 2)):
        o = pc.lathe(f"peg{k}", [(0, 0), (0.016, 0), (0.016, 0.004), (0.009, 0.012), (0.008, 0.045), (0.018, 0.052), (0.02, 0.06),
                                 (0.016, 0.068), (0, 0.07)], segs=64)
        _rot([o], "x", 90); _move([o], (x, 0.0, 0.02))
        P["wood"].append(o)
    return P


def hooks_disc_pair(spacing=0.15):
    """Pair of disc hooks: a round rose, a short pin and a flat 4 cm front disc. Wall at +Y."""
    P = {"metal": []}
    for k, x in enumerate((-spacing / 2, spacing / 2)):
        P["metal"].append(_diskY(f"rose{k}", 0.02, 0.008, -0.008, x, 0.02))
        P["metal"].append(pc.tube(f"pin{k}", [(x, -0.0085, 0.02), (x, -0.045, 0.02)], [0.0055, 0.0055], 20))
        P["metal"].append(_diskY(f"disc{k}", 0.02, 0.005, -0.05, x, 0.02))
    return P


def hook_double(L=0.10):
    """Double robe hook: a square rose and one bent rod forming a short upper hook and a longer
    lower hook. Wall at +Y."""
    P = {"metal": []}
    P["metal"].append(_boxY("rose", 0.03, 0.008, 0.05, 0, -0.008, 0.03, 0.003))
    P["metal"].append(_tubeU("upper", [(0, -0.0085, 0.065), (0, -0.045, 0.065), (0, -0.045, 0.085)], 0.0045, 0.01, 16))
    P["metal"].append(_tubeU("lower", [(0, -0.0085, 0.045), (0, -L, 0.045), (0, -L, 0.07)], 0.0045, 0.012, 16))
    return P
