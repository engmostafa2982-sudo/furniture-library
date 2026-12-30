"""Batch 64: futuristic, sixteenth set. Visor forms cut by horizontal glowing slots, gyroscope nested
rings and leaning planes. Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts
from fut_b52 import _ground


def _visor(o, zc, h, depth, width, P, key="light", y=None, inset=0.012):
    """Cut a horizontal visor slot of height h across the front of o and put a glowing strip at its
    back."""
    yy = y if y is not None else 0.0
    _cut(o, pc.box("vslot", (width, depth * 2, h), (0, yy - depth, zc), 0.004))
    P[key].append(pc.box("vglow", (width - 0.01, 0.006, h - 0.004), (0, yy - depth + inset, zc), 0.0))


def _gyro(name, R, r, n, tilt, zc, P, key):
    """n rings of decreasing radius nested like a gyroscope, each turned about a different axis."""
    for k in range(n):
        Rk = R - k * (r * 2 + 0.012)
        o = _ring(f"{name}{k}", Rk, r, 0.0, 128, 12)
        _rot([o], "x", 90); _rot([o], "z", tilt * k); _rot([o], "y", 25 * k * (1 if k % 2 else -1))
        _move([o], (0, 0, zc)); P[key].append(o)


# ================================================================== LIVING
def sofa_visor_back(W=2.30, D=0.95, H=0.74, seat_h=0.42):
    """Sofa: a gloss shell wraps the back and arms with a glowing visor slot along the back, white
    upholstered seat and back cushions set inside, on a recessed plinth."""
    P = {"shell": [], "light": [], "fabric": [], "base": []}
    zb = 0.06
    o = _ext("shell", _rrect(W, D, 0.06), zb, H, 0.02)
    _cut(o, pc.box("in", (W - 0.24, D, H), (0, -0.14, seat_h + H / 2 - 0.10), 0.03))
    P["shell"].append(o)
    sl = pc.box("vs", (W - 0.30, 0.10, 0.04), (0, D / 2, H - 0.12), 0.008); _cut(o, sl)
    P["light"].append(pc.box("vg", (W - 0.32, 0.006, 0.034), (0, D / 2 - 0.045, H - 0.12), 0.0))
    P["fabric"].append(_ext("seat", _rrect(W - 0.26, D - 0.30, 0.05, 0, -0.10), seat_h - 0.20, seat_h, 0.04))
    b, _ = pc.soft_box("back", (W - 0.26, 0.16, H - seat_h - 0.06), (0, D / 2 - 0.30, seat_h + (H - seat_h - 0.06) / 2), 0.05, 8, 0.012, 0.004, False)
    P["fabric"].append(b)
    P["base"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.04), 0.0, zb + 0.002, 0.003))
    return P


def chair_visor_pod(W=0.82, D=0.84, H=0.92, seat_h=0.40):
    """Lounge chair: a tall gloss pod open at the front with a glowing visor slot round the back at
    head height and a white upholstered seat and back inside."""
    P = {"shell": [], "light": [], "fabric": [], "base": []}
    zb = 0.06
    o = _ext("pod", _rrect(W, D, 0.22), zb, H, 0.05)
    _cut(o, pc.box("in", (W - 0.12, D, H - zb - 0.12), (0, -0.07, zb + 0.06 + (H - zb - 0.12) / 2 + 0.04), 0.08))
    _cut(o, pc.box("vs", (W - 0.20, 0.10, 0.04), (0, D / 2, H - 0.20), 0.008))
    P["shell"].append(o)
    P["light"].append(pc.box("vg", (W - 0.22, 0.006, 0.034), (0, D / 2 - 0.045, H - 0.20), 0.0))
    P["fabric"].append(_ext("seat", _rrect(W - 0.14, D - 0.20, 0.06, 0, -0.06), zb + 0.059, seat_h, 0.04))
    b, _ = pc.soft_box("back", (W - 0.16, 0.12, H - seat_h - 0.16), (0, D / 2 - 0.12, seat_h + (H - seat_h - 0.16) / 2), 0.05, 8, 0.012, 0.004, False)
    P["fabric"].append(b)
    P["base"].append(_ext("plinth", _rrect(W - 0.24, D - 0.24, 0.06), 0.0, zb + 0.002, 0.003))
    return P


def coffee_visor_block(W=1.10, D=0.65, H=0.34):
    """Coffee table: a gloss block with soft edges cut all the way round by one deep glowing visor slot
    so the top seems to hover over the base."""
    P = {"shell": [], "light": []}
    zc = H * 0.55; h = 0.035
    P["shell"].append(_ext("lo", _rrect(W, D, 0.06), 0.0, zc - h / 2, 0.006))
    P["shell"].append(_ext("hi", _rrect(W, D, 0.06), zc + h / 2, H, 0.006))
    P["shell"].append(_ext("core", _rrect(W - 0.14, D - 0.14, 0.04), zc - h / 2 - 0.001, zc + h / 2 + 0.001, 0.0))
    P["light"].append(_ext("glow", _rrect(W - 0.13, D - 0.13, 0.04).difference(_rrect(W - 0.14, D - 0.14, 0.04)), zc - h / 2 + 0.002, zc + h / 2 - 0.002, 0.0))
    return P


def side_gyro(Dm=0.44, H=0.50):
    """Side table: a gloss disc top on two polished rings set at right angles like a gyroscope, on a
    small disc foot."""
    P = {"shell": [], "metal": []}
    r = Dm / 2; R = (H - 0.04) / 2
    P["shell"].append(pc.lathe("top", [(0, H - 0.02), (r, H - 0.02), (r, H - 0.004), (r - 0.004, H), (0, H)], 96))
    P["shell"].append(pc.cyl("foot", 0.10, 0.014, (0, 0, 0), 64, 0.003))
    for k in range(2):
        o = _ring(f"g{k}", R - 0.01, 0.010, 0.0, 128, 12); _rot([o], "x", 90); _rot([o], "z", 90 * k); _move([o], (0, 0, 0.014 + R - 0.01 + 0.0)); P["metal"].append(o)
    return P


def console_lean(W=1.20, D=0.34, H=0.86):
    """Console: a gloss plane leaning back against the wall at a slight angle, with a level top shelf
    slotted through it."""
    P = {"shell": []}
    lean = 6
    o = pc.box("plane", (W, 0.024, H / math.cos(math.radians(lean))), (0, 0, H / 2), 0.004)
    _rot([o], "x", lean, about=(0, 0, 0)); _move([o], (0, D / 2 - 0.02 - H * math.tan(math.radians(lean)) + 0.012, 0))
    P["shell"].append(o)
    P["shell"].append(_ext("top", _rrect(W, D - 0.02, 0.01, 0, -0.01), H - 0.06, H - 0.036, 0.003))
    P["shell"].append(pc.box("foot", (W, 0.12, 0.016), (0, D / 2 - 0.08 - H * math.tan(math.radians(lean)) + 0.02, 0.008), 0.003))
    return _ground(P)


def bookcase_lean(W=0.80, D=0.40, H=1.90, n=5):
    """Bookcase: a leaning ladder of gloss side planes and level gloss shelves, resting on the wall at the
    top."""
    P = {"shell": []}
    lean = 8; t = math.tan(math.radians(lean))
    for s in (-1, 1):
        prof = Polygon([(-D / 2, 0), (-D / 2 + 0.05, 0), (D / 2 - 0.02, H), (D / 2 - 0.07, H)])
        P["shell"].append(pc.extrude(f"side{s}", prof, 0.024, "YZ", s * (W / 2 - 0.012), 0.004))
    for k in range(n):
        z = 0.20 + (H - 0.40) * k / (n - 1)
        yf = -D / 2 + (D - 0.04) * z / H
        d = D - (D - 0.04) * z / H - 0.03
        P["shell"].append(pc.box(f"s{k}", (W - 0.05, max(d, 0.10), 0.018), (0, yf + max(d, 0.10) / 2 + 0.03, z), 0.003))
    return P


def tv_unit_visor(W=2.00, D=0.42, H=0.44):
    """Media unit: a gloss low unit with soft ends, cut along its full length by a glowing visor slot
    above the push-open fronts."""
    P = {"shell": [], "door": [], "light": [], "base": []}
    zb = 0.06
    P["base"].append(_ext("plinth", _rrect(W - 0.24, D - 0.14, 0.02), 0.0, zb + 0.002, 0.003))
    o = _ext("body", _rrect(W, D, 0.12), zb, H, 0.008)
    _cut(o, pc.box("vs", (W - 0.10, 0.08, 0.03), (0, -D / 2, H - 0.06), 0.006)); P["shell"].append(o)
    P["light"].append(pc.box("vg", (W - 0.12, 0.006, 0.026), (0, -D / 2 + 0.036, H - 0.06), 0.0))
    n = 4; dw = (W - 0.20) / n
    for k in range(n):
        x = -(W - 0.20) / 2 + dw * (k + 0.5)
        P["door"].append(pc.box(f"d{k}", (dw - 0.006, 0.010, H - zb - 0.12), (x, -D / 2 - 0.003, zb + 0.01 + (H - zb - 0.12) / 2), 0.002))
    return P


# ================================================================== DINING / MAJLIS
def dining_gyro_base(W=1.80, D=0.95, H=0.75):
    """Dining table: a gloss top on two polished gyroscope bases, each two rings crossed at right
    angles."""
    P = {"top": [], "base": []}
    P["top"].append(_ext("top", _rrect(W, D, 0.05), H - 0.04, H, 0.008))
    R = (H - 0.04) / 2
    for s in (-1, 1):
        for k in range(2):
            o = _ring(f"g{s}{k}", R - 0.014, 0.014, 0.0, 128, 12); _rot([o], "x", 90); _rot([o], "z", 45 + 90 * k)
            _move([o], (s * W * 0.28, 0, R)); P["base"].append(o)
    return P


def dining_chair_visor(W=0.50, D=0.54, H=0.84, seat_h=0.46):
    """Dining chair: a gloss shell chair whose back is cut by a glowing visor slot, a white seat pad, on a
    polished sled base."""
    P = {"shell": [], "light": [], "fabric": [], "metal": []}
    zs = seat_h - 0.03
    P["shell"].append(_ext("seat", _rrect(W, D - 0.04, 0.10, 0, -0.02), zs - 0.016, zs, 0.004))
    b = pc.extrude("back", _rrect(W, H - zs + 0.02, 0.10, 0, (zs + H) / 2), 0.03, "XZ", D / 2 - 0.04, 0.008)
    _cut(b, pc.box("vs", (W - 0.12, 0.10, 0.024), (0, D / 2 - 0.04, H - 0.12), 0.006))
    P["light"].append(pc.box("vg", (W - 0.14, 0.004, 0.020), (0, D / 2 - 0.04 + 0.010, H - 0.12), 0.0))
    _rot([b] + P["light"], "x", -8, about=(0, D / 2 - 0.04, zs)); P["shell"].append(b)
    P["fabric"].append(_ext("pad", _rrect(W - 0.03, D - 0.08, 0.09, 0, -0.03), zs - 0.001, seat_h, 0.02))
    for s in (-1, 1):
        pts = [(s * (W / 2 - 0.05), -D / 2 + 0.06, zs - 0.016), (s * (W / 2 - 0.05), -D / 2 + 0.06, 0.012), (s * (W / 2 - 0.05), D / 2 - 0.08, 0.012), (s * (W / 2 - 0.05), D / 2 - 0.08, zs - 0.016)]
        P["metal"].append(pc.tube(f"sled{s}", _smooth_pts(pts, 2), [0.010] * len(_smooth_pts(pts, 2)), 12))
    return _ground(P)


def majlis_seat_visor(W=2.00, D=0.82, H=0.62, seat_h=0.30):
    """Majlis seating: a low gloss platform with a glowing visor slot along its front plinth, white
    upholstered seat and back cushions, seat 30 cm."""
    P = {"shell": [], "light": [], "fabric": []}
    zb = 0.14
    o = _ext("plat", _rrect(W, D, 0.05), 0.0, zb, 0.006)
    _cut(o, pc.box("vs", (W - 0.10, 0.08, 0.03), (0, -D / 2, 0.06), 0.006)); P["shell"].append(o)
    P["light"].append(pc.box("vg", (W - 0.12, 0.006, 0.026), (0, -D / 2 + 0.036, 0.06), 0.0))
    P["fabric"].append(_ext("seat", _rrect(W - 0.02, D - 0.04, 0.05, 0, -0.01), zb, seat_h, 0.04))
    n = max(2, int(round(W / 0.65))); cw = (W - 0.04) / n
    for k in range(n):
        x = -(W - 0.04) / 2 + cw * (k + 0.5)
        b, _ = pc.soft_box(f"bk{k}", (cw - 0.02, 0.16, H - seat_h), (x, D / 2 - 0.10, seat_h + (H - seat_h) / 2 - 0.01), 0.05, 8, 0.012, 0.004, False)
        _rot([b], "x", -8, about=(x, D / 2 - 0.10, seat_h)); P["fabric"].append(b)
    return P


# ================================================================== BEDROOM
def bed_visor_headboard(mw=1.80, ml=2.00, H=1.05):
    """Bed: a gloss base and wraparound headboard with a long glowing visor slot at reading height and
    an upholstered pad below it, on a recessed plinth."""
    P = {"shell": [], "light": [], "fabric": [], "base": []}
    zp = 0.10; Wt = mw + 0.16
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.08), 0.0, zp + 0.002, 0.003))
    P["shell"].append(_ext("base", _rrect(Wt, ml + 0.08, 0.06, 0, -0.04), zp, zp + 0.24, 0.006))
    yb = ml / 2 + 0.06
    hb = pc.box("hb", (Wt, 0.12, H - zp), (0, yb, zp + (H - zp) / 2), 0.02)
    _cut(hb, pc.box("vs", (Wt - 0.20, 0.12, 0.04), (0, yb - 0.06, H - 0.16), 0.006)); P["shell"].append(hb)
    P["light"].append(pc.box("vg", (Wt - 0.22, 0.006, 0.036), (0, yb - 0.06 + 0.055, H - 0.16), 0.0))
    P["fabric"].append(pc.extrude("pad", _rrect(Wt - 0.24, H - zp - 0.44, 0.05, 0, zp + 0.24 + (H - zp - 0.44) / 2 + 0.01), 0.05, "XZ", yb - 0.08, 0.02))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.24 - 0.04, P)


def nightstand_visor(W=0.46, D=0.40, H=0.48):
    """Bedside table: a soft-cornered gloss block cut by a glowing visor slot under the top, a push-open
    drawer below."""
    P = {"shell": [], "light": [], "door": []}
    o = _ext("body", _rrect(W, D, 0.06), 0.0, H, 0.006)
    _cut(o, pc.box("vs", (W - 0.08, 0.10, 0.03), (0, -D / 2, H - 0.07), 0.006)); P["shell"].append(o)
    P["light"].append(pc.box("vg", (W - 0.10, 0.006, 0.026), (0, -D / 2 + 0.046, H - 0.07), 0.0))
    P["door"].append(pc.box("drw", (W - 0.10, 0.008, H * 0.42), (0, -D / 2 - 0.002, H * 0.36), 0.002))
    return P


# ================================================================== LIGHTING
def pendant_gyro(Dm=0.60, drop=0.9):
    """Pendant: three polished rings nested like a gyroscope, each turned on a different axis, around a
    small opal glass orb, on one cable."""
    P = {"glass": [], "metal": []}
    R = Dm / 2
    _gyro("g", R - 0.008, 0.008, 3, 60, R, P, "metal")
    P["glass"].append(pc.lathe("orb", [(0, R - 0.08), (0.05, R - 0.07), (0.08, R), (0.05, R + 0.07), (0, R + 0.08)], 48))
    P["metal"].append(_cable("c", 0, 0, R + 0.075, 2 * R + drop, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.05, 0.02, (0, 0, 2 * R + drop), 48, 0.003))
    return _ground(P)


def floor_lamp_lean_bar(H=1.70):
    """Floor lamp: a slim gloss LED bar leaning against the wall at a slight angle, on a small weighted
    foot."""
    P = {"shell": [], "glass": []}
    lean = 10
    o = _ext("bar", _rrect(0.06, 0.04, 0.012), 0.0, H, 0.004); g = pc.box("led", (0.044, 0.006, H - 0.08), (0, -0.021, H / 2), 0.0)
    _rot([o, g], "x", lean, about=(0, 0, 0)); P["shell"].append(o); P["glass"].append(g)
    P["shell"].append(pc.box("foot", (0.16, 0.12, 0.014), (0, 0.02, 0.007), 0.003))
    return _ground(P)


def table_lamp_visor(H=0.36):
    """Table lamp: a gloss capsule cut by a glowing visor slot that wraps its front, the light washing
    out of the slot."""
    P = {"shell": [], "light": []}
    r = 0.07
    o = pc.lathe("cap", [(0, 0), (r * 0.9, 0), (r, 0.02), (r, H - r), (r * 0.7, H - 0.02), (0, H)], 64)
    _cut(o, pc.box("vs", (r * 3, r * 1.6, 0.03), (0, -r * 0.8, H * 0.60), 0.006)); P["shell"].append(o)
    P["light"].append(pc.cyl("vg", r - 0.012, 0.026, (0, 0, H * 0.60 - 0.013), 48, 0.0))
    return P


def wall_light_visor(W=0.40, H=0.12):
    """Wall light: a soft gloss wall block cut by a glowing visor slot; underside at z = 0."""
    P = {"shell": [], "light": []}
    o = pc.extrude("b", _rrect(W, H, 0.03, 0, H / 2), 0.08, "XZ", -0.04, 0.008)
    _cut(o, pc.box("vs", (W - 0.06, 0.08, 0.022), (0, -0.08, H / 2), 0.004)); P["shell"].append(o)
    P["light"].append(pc.box("vg", (W - 0.08, 0.004, 0.018), (0, -0.038, H / 2), 0.0))
    return _ground(P)


# ================================================================== DECOR / RUGS
def sculpture_gyro(Dm=0.36):
    """Sculpture: three polished rings nested like a gyroscope on a gloss disc base."""
    P = {"metal": [], "shell": []}
    R = Dm / 2
    P["shell"].append(pc.cyl("base", 0.08, 0.03, (0, 0, 0), 48, 0.006))
    P["metal"].append(pc.cyl("stem", 0.006, 0.03, (0, 0, 0.03), 12, 0.0))
    _gyro("g", R - 0.006, 0.006, 3, 60, R + 0.06, P, "metal")
    return P


def mirror_lean_visor(W=0.70, H=1.80):
    """Floor mirror: a tall gloss-framed mirror leaning against the wall, with a glowing visor slot across
    the frame top."""
    P = {"glass": [], "shell": [], "light": []}
    lean = 6
    fr = pc.extrude("frame", _rrect(W, H, 0.10, 0, H / 2), 0.03, "XZ", 0.0, 0.006)
    _cut(fr, pc.box("vs", (W - 0.20, 0.10, 0.018), (0, -0.015, H - 0.04), 0.004))
    m = pc.extrude("mirror", _rrect(W - 0.08, H - 0.12, 0.07, 0, H / 2 - 0.02), 0.006, "XZ", -0.018)
    l = pc.box("vg", (W - 0.22, 0.004, 0.014), (0, 0.006, H - 0.04), 0.0)
    _rot([fr, m, l], "x", lean, about=(0, 0, 0)); P["shell"].append(fr); P["glass"].append(m); P["light"].append(l)
    return _ground(P)


def rug_visor_bands(W=2.00, D=1.40):
    """Rug: a rounded field with three long slim horizontal bands in a second tone."""
    o = _rrect(W, D, 0.25)
    bands = [sbox(-W * f / 2, y - 0.03, W * f / 2, y + 0.03) for f, y in ((0.80, -D * 0.22), (0.60, 0.0), (0.80, D * 0.22))]
    return _quad(_rug(o, [("accent", unary_union(bands), True)]), W, D)
