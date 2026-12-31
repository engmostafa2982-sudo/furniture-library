"""Batch 53: futuristic, fifth set. Corner shells, hoops, mirror chrome, wave shelves, capsules.
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts
from fut_b51 import _disc_xz
from fut_b52 import _ground


# ================================================================== LIVING
def sofa_corner_shell(A=2.60, B=2.00, D=0.92, H=0.72, seat_h=0.42):
    """Corner sofa: a moulded gloss shell back running along two sides with a large rounded corner
    and rounded ends, loose upholstered seat and back cushions inside, on a recessed plinth."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.09; bk = 0.18; rc = 0.60
    x0, y1 = -A / 2, B / 2
    L = _soft(sbox(x0, y1 - D, A / 2, y1).union(sbox(x0, y1 - B, x0 + D, y1)), 0.12)

    def inner(off, rr):
        bx = sbox(x0 + off, -9, 9, y1 - off)
        sq = sbox(x0 + off, y1 - off - rr, x0 + off + rr, y1 - off)
        return bx.difference(sq).union(Point(x0 + off + rr, y1 - off - rr).buffer(rr, quad_segs=32))
    I0 = inner(bk, rc)
    P["shell"].append(_ext("shell", _soft(L.difference(I0), 0.02), zb, H, 0.012))
    seat_reg = L.intersection(I0).buffer(-0.006)
    P["shell"].append(_ext("deck", seat_reg, zb, seat_h - 0.12, 0.006))
    P["fabric"].append(_ext("seat", _soft(seat_reg.buffer(-0.004), 0.05), seat_h - 0.121, seat_h, 0.035))
    back = L.intersection(I0).difference(inner(bk + 0.16, rc - 0.16)).intersection(sbox(x0, y1 - B + 0.40, A / 2 - 0.40, y1))
    P["fabric"].append(_ext("back", _soft(back, 0.03), seat_h - 0.002, H - 0.01, 0.03))
    P["base"].append(_ext("plinth", _soft(L.buffer(-0.14), 0.05), 0.0, zb + 0.002, 0.003))
    return P


def chair_hoop_lounge(Dm=1.05, H=1.20):
    """Lounge chair: a deep round upholstered seat cushion held inside a large polished floor hoop
    on a weighted disc base, its back rising up the hoop."""
    P = {"metal": [], "fabric": [], "base": []}
    R = Dm / 2; zc = H / 2 + 0.03
    hp = _ring("hoop", R, 0.02, 0.0, 160, 16); _rot([hp], "x", 90); _move([hp], (0, 0.0, zc)); P["metal"].append(hp)
    P["base"].append(pc.lathe("base", [(0, 0), (0.30, 0), (0.305, 0.008), (0.29, 0.03), (0, 0.03)], 64))
    P["metal"].append(pc.cyl("post", 0.03, zc - R - 0.03 + 0.012, (0, 0, 0.028), 32, 0.0))
    seat, _ = pc.soft_box("seat", (R * 1.40, R * 1.20, 0.16), (0, -0.06, zc - R * 0.50), 0.07, 8, 0.02, 0.0, False)
    P["fabric"].append(seat)
    back, _ = pc.soft_box("back", (R * 1.30, 0.16, R * 1.05), (0, 0, 0), 0.07, 8, 0.02, 0.0, False)
    _rot([back], "x", -14); _move([back], (0, R * 0.42, zc + R * 0.02)); P["fabric"].append(back)
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"arm{s}", [(s * R * 0.97, 0, zc - R * 0.25), (s * R * 0.68, 0, zc - R * 0.50 - 0.08)], [0.012] * 2, 12))
    P["metal"].append(pc.tube("bar", [(-R * 0.68, 0, zc - R * 0.58), (R * 0.68, 0, zc - R * 0.58)], [0.012] * 2, 12))
    return P


def pouf_ring_stack(Dm=0.55, H=0.42, n=3):
    """Pouf: n stacked soft upholstered rings of slightly varying size with a gloss top disc."""
    P = {"fabric": [], "shell": []}
    h = (H - 0.03) / n
    for k in range(n):
        r = Dm / 2 * (1 - 0.04 * (k % 2))
        prof = [(0, k * h)] + [(r * 0.85 + r * 0.15 * math.sin(a), k * h + h / 2 - h / 2 * math.cos(a)) for a in np.linspace(0.05, math.pi - 0.05, 16)] + [(0, (k + 1) * h)]
        P["fabric"].append(pc.lathe(f"r{k}", prof, 64))
    P["shell"].append(pc.lathe("top", [(0, n * h - 0.004), (Dm / 2 * 0.86, n * h - 0.004), (Dm / 2 * 0.88, n * h + 0.01), (Dm / 2 * 0.85, H), (0, H)], 64))
    return P


def coffee_glass_box(W=1.00, D=0.60, H=0.36):
    """Coffee table: a clear glass box, top and four sides, with a polished floating tray shelf
    inside and LED light along its lower edges."""
    P = {"glass": [], "metal": [], "light": []}
    t = 0.012
    P["glass"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.002))
    for s in (-1, 1):
        P["glass"].append(pc.box(f"sx{s}", (t, D, H - t), (s * (W / 2 - t / 2), 0, (H - t) / 2), 0.001))
        P["glass"].append(pc.box(f"sy{s}", (W - 2 * t - 0.002, t, H - t), (0, s * (D / 2 - t / 2), (H - t) / 2), 0.001))
    P["metal"].append(pc.box("tray", (W - 2 * t - 0.01, D - 2 * t - 0.01, 0.01), (0, 0, 0.12), 0.002))
    P["light"].append(_ext("led", _rrect(W - 2 * t - 0.01, D - 2 * t - 0.01, 0.002).difference(_rrect(W - 2 * t - 0.03, D - 2 * t - 0.03, 0.002)), 0.0, 0.004, 0.0))
    return P


def side_mirror_drum(Dm=0.42, H=0.48):
    """Side table: a drum clad in polished mirror-chrome with a gloss top disc and a fine shadow gap."""
    P = {"metal": [], "shell": []}
    r = Dm / 2
    P["metal"].append(pc.lathe("drum", [(0, 0), (r - 0.005, 0), (r, 0.006), (r, H - 0.03), (r - 0.006, H - 0.024), (0, H - 0.024)], 96))
    P["shell"].append(pc.lathe("top", [(0, H - 0.0245), (r - 0.04, H - 0.0245), (r - 0.04, H - 0.018), (r, H - 0.016), (r, H - 0.004), (r - 0.004, H), (0, H)], 96))
    return P


def console_half_ring(W=1.20, D=0.40, H=0.82):
    """Wall console: a half-ring gloss shelf in plan, deep at its centre and fading to points at the
    wall, on one slim polished column, fixed to the wall."""
    P = {"shell": [], "metal": []}
    R = W / 2
    shp = affinity.scale(Point(0, 0).buffer(R, quad_segs=64), 1, D / R, origin=(0, 0)).intersection(sbox(-R, -D, R, 0))
    shp = affinity.translate(shp, 0, D / 2)
    P["shell"].append(_ext("top", _soft(shp, 0.01), H - 0.05, H, 0.01))
    P["metal"].append(pc.cyl("col", 0.02, H - 0.05, (0, -D * 0.05, 0.0), 32, 0.0))
    P["metal"].append(pc.cyl("foot", 0.09, 0.008, (0, -D * 0.05, 0.0), 48, 0.002))
    return P


def sideboard_mirror_front(W=1.80, D=0.45, H=0.74, n=3):
    """Sideboard: a soft-cornered gloss carcass with n push-open doors in polished mirror-chrome,
    on a recessed plinth."""
    P = {"shell": [], "metal": [], "base": []}
    zb = 0.08
    P["shell"].append(_ext("body", _rrect(W, D - 0.02, 0.06, 0, 0.01), zb, H, 0.01))
    dw = (W - 0.10) / n
    for k in range(n):
        x = -(W - 0.10) / 2 + dw * (k + 0.5)
        P["metal"].append(pc.box(f"d{k}", (dw - 0.006, 0.016, H - zb - 0.06), (x, -D / 2 + 0.002, zb + 0.03 + (H - zb - 0.06) / 2), 0.003))
    P["base"].append(_ext("plinth", _rrect(W - 0.16, D - 0.12, 0.05), 0.0, zb + 0.002, 0.003))
    return P


# ================================================================== DINING
def dining_cantilever_pedestal(W=1.80, D=0.95, H=0.75):
    """Dining table: a soft-edged gloss slab top balanced on one sculpted offset pedestal that sweeps
    from a wide floor plate up to the underside."""
    P = {"top": [], "base": []}
    t = 0.04
    P["top"].append(_ext("top", _rrect(W, D, 0.30), H - t, H, 0.012))
    prof = Polygon([(-0.40, 0.0), (0.40, 0.0), (0.40, 0.03)] + [(0.40 - 0.28 * math.sin(math.pi / 2 * u) , 0.03 + (H - t - 0.03) * u) for u in np.linspace(0.05, 1, 16)] +
                   [(-0.30 - 0.10 * u, 0.03 + (H - t - 0.03) * (1 - u)) for u in np.linspace(0, 0.95, 16)] + [(-0.40, 0.03)]).buffer(0)
    P["base"].append(pc.extrude("ped", orient(_soft(prof, 0.01), -1), D * 0.45, "XZ", -D * 0.225, 0.004))
    _move(P["base"], (-W * 0.12, 0, 0))
    return P


def dining_chair_ring_back(W=0.48, D=0.52, H=0.82, seat_h=0.46):
    """Dining chair: an upholstered seat on four slim polished legs with a polished ring back that
    holds a round upholstered back pad."""
    P = {"metal": [], "fabric": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"l{sx}{sy}", 0.011, seat_h - 0.06, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), 0.0), 20, 0.0))
    P["metal"].append(pc.box("frame", (W - 0.06, D - 0.08, 0.02), (0, 0, seat_h - 0.07), 0.004))
    c, _ = pc.soft_box("seat", (W, D, 0.07), (0, 0, seat_h - 0.035), 0.03, 8, 0.012, 0.0, False); P["fabric"].append(c)
    R = (H - seat_h - 0.05) / 2; zc = seat_h + 0.05 + R; yb = D / 2 - 0.04
    hp = _ring("ring", R, 0.009, 0.0, 96, 12); _rot([hp], "x", 90); _rot([hp], "x", -8, about=(0, 0, 0)); _move([hp], (0, yb, zc)); P["metal"].append(hp)
    pad = _disc_xz("pad", R - 0.02, 0.05, 0, 0, 64, 0.02); _rot([pad], "x", -8); _move([pad], (0, yb, zc)); P["fabric"].append(pad)
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"st{s}", [(s * (W / 2 - 0.05), D / 2 - 0.06, seat_h - 0.06), (s * R * 0.70, yb, zc - R * 0.72)], [0.008] * 2, 10))
    return P


def trolley_capsule(W=0.70, D=0.42, H=0.82):
    """Serving trolley: two gloss capsule trays on a polished tube frame of two rounded loops, with
    soft castors."""
    P = {"shell": [], "metal": []}
    for s in (-1, 1):
        lp = _rrect(D - 0.04, H - 0.07, 0.08, 0, 0.055 + (H - 0.07) / 2)
        P["metal"].append(_loop(f"fr{s}", lp, 0.011, "YZ", s * (W / 2 - 0.02), 12))
        for y in (-1, 1):
            P["metal"].append(pc.sphere(f"c{s}{y}", 0.025, (s * (W / 2 - 0.02), y * (D / 2 - 0.10), 0.025), 20))
    for z in (0.22, H - 0.03):
        P["shell"].append(_ext(f"t{z:.2f}", _pill(W - 0.04, D - 0.04), z - 0.025, z, 0.008))
    return P


# ================================================================== BEDROOM
def bed_wave_canopy(mw=1.80, ml=2.00, H=1.60):
    """Bed: a gloss headboard that rises and curls forward over the pillows as a half canopy with an
    LED line under its lip, on a floating upholstered base."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zp = 0.12; Wt = mw + 0.14
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    c, ws = pc.soft_box("base", (Wt, ml + 0.06, 0.20), (0, -0.03, zp + 0.10), 0.04, 8, 0.012, 0.004, False); P["fabric"].append(c)
    yb = ml / 2 + 0.06
    pts = _smooth_pts([(yb, zp), (yb, H - 0.25), (yb - 0.08, H - 0.05), (yb - 0.30, H - 0.02), (yb - 0.48, H - 0.12)], 3)
    P["shell"].append(pc.extrude("canopy", _band(pts, 0.02), Wt, "YZ", 0.0, 0.008))
    P["light"].append(pc.box("led", (Wt - 0.20, 0.012, 0.004), (0, yb - 0.44, H - 0.15), 0.0))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.20 - 0.04, P)


def nightstand_orb(Dm=0.46, H=0.50):
    """Bedside table: a gloss sphere flattened top and bottom with a curved drawer front cut into it,
    on a recessed polished disc."""
    P = {"shell": [], "base": []}
    R = Dm / 2; zc = H / 2 + 0.02; zt = H; zb = 0.04
    prof = [(0, zb)] + [(math.sqrt(max(R * R - (z - zc) ** 2, 0)), z) for z in np.linspace(zb, zt, 40)] + [(0, zt)]
    prof[1] = (prof[1][0], zb); prof[-2] = (prof[-2][0], zt)
    b = pc.lathe("orb", prof, 96)
    _cut(b, pc.box("grip", (0.16, 0.06, 0.014), (0, -R + 0.01, zc + 0.05), 0.0)); P["shell"].append(b)
    P["base"].append(pc.cyl("disc", R * 0.55, zb + 0.001, (0, 0, 0), 64, 0.002))
    return P


def mirror_floor_capsule(W=0.70, H=1.80):
    """Floor mirror: a tall capsule mirror in a slim polished frame on a weighted disc stand, with
    an LED halo behind it."""
    P = {"glass": [], "metal": [], "light": [], "base": []}
    z0 = 0.05
    cap = affinity.translate(affinity.rotate(_pill(H - z0 - 0.02, W), 90, origin=(0, 0)), 0, z0 + (H - z0) / 2)
    P["metal"].append(pc.extrude("frame", cap.difference(cap.buffer(-0.012)), 0.025, "XZ", 0.0))
    P["glass"].append(pc.extrude("mirror", cap.buffer(-0.0115), 0.006, "XZ", -0.004))
    P["light"].append(pc.extrude("halo", cap.buffer(-0.05), 0.004, "XZ", 0.016))
    P["metal"].append(pc.extrude("back", cap.buffer(-0.012), 0.008, "XZ", 0.0045))
    P["base"].append(pc.cyl("stand", 0.25, z0 + 0.012, (0, 0.06, 0.0), 64, 0.004))
    return P


# ================================================================== OFFICE
def bookcase_wave_shelves(W=1.20, D=0.34, H=1.80, n=5):
    """Bookcase: two soft gloss side panels with n shelves that dip in a gentle wave between them,
    and a back panel."""
    P = {"shell": [], "back": []}
    t = 0.03
    for s in (-1, 1):
        P["shell"].append(pc.extrude(f"side{s}", _rrect(D, H, 0.06, 0, H / 2), t, "YZ", s * (W / 2 - t / 2), 0.006))
    xs = np.linspace(-W / 2 + t - 0.002, W / 2 - t + 0.002, 50)
    for k in range(n):
        z = 0.06 + (H - 0.12) * k / (n - 1)
        top = [(x, z + 0.025 - 0.035 * math.sin(math.pi * (x + W / 2 - t) / (W - 2 * t)) * (1 if k % 2 else -0.6)) for x in xs]
        shp = Polygon(top + [(x, zz - 0.025) for x, zz in top[::-1]])
        P["shell"].append(pc.extrude(f"sh{k}", shp, D - 0.02, "XZ", -0.01, 0.0))
    P["back"].append(pc.box("back", (W - 2 * t, 0.012, H - 0.04), (0, D / 2 - 0.006, H / 2), 0.0))
    return P


def desk_ring_legs(W=1.40, D=0.70, H=0.75):
    """Desk: a soft-cornered gloss top on two polished rectangular hoop legs with round corners."""
    P = {"shell": [], "metal": []}
    t = 0.03
    P["shell"].append(_ext("top", _rrect(W, D, 0.10), H - t, H, 0.008))
    for s in (-1, 1):
        lp = _rrect(D - 0.10, H - t - 0.02, 0.10, 0, 0.011 + (H - t - 0.022) / 2)
        P["metal"].append(_loop(f"hoop{s}", lp, 0.011, "YZ", s * (W / 2 - 0.12), 14))
    return P


# ================================================================== LIGHTING
def chandelier_halo_tiers(Dm=0.80, drop=0.8):
    """Chandelier: three opal LED rings tilted at different angles around one centre, each hung by
    a fine wire from a small hub on a single cable to the canopy."""
    P = {"glass": [], "metal": []}
    zc = Dm / 2 + 0.02
    tops = []
    for k, (r, ax, deg) in enumerate([(Dm / 2, "x", 20), (Dm / 2 * 0.84, "y", -25), (Dm / 2 * 0.68, "x", -35)]):
        o = _ring(f"r{k}", r, 0.011, 0.0, 128, 14); _rot([o], ax, deg); _move([o], (0, 0, zc)); P["glass"].append(o)
        ws = [o.matrix_world @ v.co for v in o.data.vertices]
        t = max(ws, key=lambda w: w.z)
        tops.append((t.x, t.y, t.z - 0.006))
    hz = max(t[2] for t in tops) + 0.12
    top = hz + drop
    P["metal"].append(pc.sphere("hub", 0.022, (0, 0, hz), 24))
    P["metal"].append(_cable("c", 0, 0, hz + 0.02, top - 0.02, 0.0015))
    for k, t in enumerate(tops):
        P["metal"].append(pc.tube(f"w{k}", [(0, 0, hz), t], [0.0012] * 2, 6))
    P["metal"].append(pc.cyl("canopy", 0.065, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return _ground(P)


def floor_lamp_orb_column(H=1.40):
    """Floor lamp: a slim polished column on a round base carrying a large opal orb at its top."""
    P = {"metal": [], "glass": []}
    R = 0.17
    P["metal"].append(pc.lathe("base", [(0, 0), (0.16, 0), (0.165, 0.007), (0.16, 0.022), (0, 0.022)], 64))
    P["metal"].append(pc.cyl("col", 0.018, H - 2 * R - 0.02 + 0.03, (0, 0, 0.022), 32, 0.0))
    P["metal"].append(pc.cyl("cup", 0.05, 0.03, (0, 0, H - 2 * R - 0.02), 48, 0.004))
    P["glass"].append(pc.sphere("orb", R, (0, 0, H - R), 48))
    return P


def pendant_capsule_cluster(drop=0.9):
    """Pendant cluster: three vertical opal capsules of different lengths on fine cables from one
    round canopy."""
    P = {"glass": [], "metal": []}
    spec = [(0.0, 0.10, 0.40), (0.14, -0.06, 0.30), (-0.12, -0.08, 0.22)]
    top = 0.45 + drop
    for k, (x, y, L) in enumerate(spec):
        z0 = 0.45 - L
        P["glass"].append(pc.lathe(f"cp{k}", [(0, z0)] + [(0.045 * math.sin(a), z0 + 0.045 - 0.045 * math.cos(a)) for a in np.linspace(0.1, math.pi / 2, 8)] +
                                   [(0.045 * math.sin(a), z0 + L - 0.045 + 0.045 * math.cos(math.pi - a)) for a in np.linspace(math.pi / 2, math.pi - 0.1, 8)] + [(0, z0 + L)], 48))
        P["metal"].append(pc.cyl(f"cap{k}", 0.02, 0.02, (x * 0, 0, z0 + L - 0.006), 24, 0.002))
        _move(P["glass"][-1:] + P["metal"][-1:], (x, y, 0))
        P["metal"].append(_cable(f"c{k}", x, y, z0 + L + 0.012, top - 0.02, 0.0012))
    P["metal"].append(pc.cyl("canopy", 0.12, 0.02, (0, 0, top - 0.02), 64, 0.003))
    return _ground(P)


def table_lamp_capsule_glow(H=0.36):
    """Table lamp: a vertical opal glass capsule standing in a low polished cup base."""
    P = {"glass": [], "metal": []}
    r = H * 0.22; z0 = 0.025
    P["glass"].append(pc.lathe("cap", [(0, z0)] + [(r * math.sin(a), z0 + r - r * math.cos(a)) for a in np.linspace(0.1, math.pi / 2, 10)] +
                               [(r * math.sin(a), H - r + r * math.cos(math.pi - a)) for a in np.linspace(math.pi / 2, math.pi - 0.1, 10)] + [(0, H)], 64))
    P["metal"].append(pc.lathe("cup", [(0, 0), (r + 0.02, 0), (r + 0.022, 0.006), (r + 0.01, 0.05), (r + 0.002, 0.05), (r + 0.002, 0.012), (0, 0.012)], 64))
    return P


# ================================================================== BATHROOM
def basin_pedestal_cone(Dm=0.45, H=0.88):
    """Freestanding basin: a gloss bowl on a single slender cone pedestal in one seamless piece."""
    P = {"ceramic": []}
    r = Dm / 2; zb = H - 0.16
    prof = [(0, 0), (0.12, 0), (0.12, 0.01), (0.07, zb - 0.06), (r * 0.6, zb), (r, H - 0.02), (r - 0.01, H), (r - 0.025, H - 0.01), (r * 0.55, zb + 0.04), (0, zb + 0.02)]
    P["ceramic"].append(pc.lathe("basin", prof, 96))
    return P


def mirror_cabinet_capsule_led(W=0.80, H=0.70, D=0.13):
    """Bathroom mirror cabinet: a wall-hung soft-cornered cabinet with a single mirrored door framed
    by an LED halo glow; z = 0 at its underside (fix the underside about 1.20 m above the floor)."""
    P = {"shell": [], "glass": [], "light": []}
    z0 = 0.0
    P["shell"].append(pc.extrude("box", _rrect(W, H, 0.10, 0, z0 + H / 2), D, "XZ", 0.0, 0.008))
    P["glass"].append(pc.extrude("door", _rrect(W - 0.04, H - 0.04, 0.08, 0, z0 + H / 2), 0.006, "XZ", -D / 2 - 0.0029))
    P["light"].append(pc.extrude("halo", _rrect(W + 0.02, H + 0.02, 0.11, 0, z0 + H / 2).difference(_rrect(W - 0.02, H - 0.02, 0.09, 0, z0 + H / 2)), 0.006, "XZ", D / 2 - 0.006))
    return _ground(P)


# ================================================================== DECOR / MAJLIS
def mabkhara_capsule(H=0.26):
    """Incense burner (mabkhara): a gloss capsule body with a polished perforated dome lid and a
    small pedestal foot."""
    P = {"shell": [], "metal": []}
    r = 0.06; zl = H * 0.60
    P["shell"].append(pc.lathe("body", [(0, 0), (0.05, 0), (0.05, 0.012), (0.03, 0.03), (r, 0.06), (r, zl - 0.004), (0, zl - 0.004)], 64))
    lid = pc.lathe("lid", [(0, zl)] + [(r * math.cos(a), zl + (H - zl - 0.02) * math.sin(a)) for a in np.linspace(0.0, math.pi / 2 - 0.01, 14)] + [(0, H - 0.02)], 64)
    for k in range(8):
        a = 2 * math.pi * k / 8
        _cut(lid, pc.cyl(f"h{k}", 0.006, 0.1, (r * 0.75 * math.cos(a), r * 0.75 * math.sin(a), zl - 0.02), 12, 0.0))
    P["metal"].append(lid)
    P["metal"].append(pc.sphere("knob", 0.012, (0, 0, H - 0.012), 16))
    return P


def candle_led_orbs(H=0.20):
    """LED candles: three opal glass orbs of falling size, each sitting in a small polished ring."""
    P = {"glass": [], "metal": []}
    for k, (r, x, y) in enumerate([(H * 0.45, -0.08, 0.02), (H * 0.35, 0.07, -0.03), (H * 0.25, 0.14, 0.07)]):
        P["metal"].append(_ring(f"rg{k}", r * 0.55, 0.005, 0.005, 64, 8)); _move(P["metal"][-1:], (x, y, 0))
        zc = 0.005 + math.sqrt(r * r - (r * 0.55) ** 2)
        P["glass"].append(pc.sphere(f"o{k}", r, (x, y, zc), 32))
    return _ground(P)


def majlis_cushion_pod(W=0.65, D=0.65, H=0.42):
    """Majlis floor pod: a soft rounded-square upholstered floor cushion with a gloss capsule
    handle ring set into its top edge."""
    P = {"fabric": [], "shell": []}
    P["fabric"].append(_ext("pod", _rrect(W, D, 0.20), 0.0, H, 0.08))
    hd = affinity.translate(affinity.rotate(_pill(0.18, 0.05), 0, origin=(0, 0)), 0, H - 0.01)
    P["shell"].append(pc.extrude("handle", hd.difference(affinity.translate(_pill(0.13, 0.018), 0, H - 0.01)), 0.03, "XZ", D / 2 - 0.07, 0.006))
    return P
