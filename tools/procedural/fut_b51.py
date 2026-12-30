"""Batch 51: futuristic, third set. Islands, rings, glass slabs, capsules and halo lights.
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
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts


def _disc_xz(name, r, t, y, zc, verts=96, bevel=0.0):
    """Disc facing -Y (axis along Y), centred at (0, y, zc)."""
    o = pc.cyl(name, r, t, (0, 0, -t / 2), verts, bevel); _rot([o], "x", 90); _move([o], (0, y, zc))
    return o


# ================================================================== LIVING
def sofa_island_low(W=2.60, D=1.10, H=0.66, seat_h=0.38):
    """Island sofa: a deep low armless upholstered seat on a recessed LED-lit plinth, with one
    long round bolster back resting on a slim gloss backrest blade."""
    P = {"fabric": [], "shell": [], "base": [], "light": []}
    zb = 0.08
    P["base"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.12), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(W - 0.32, D - 0.32, 0.12).difference(_rrect(W - 0.36, D - 0.36, 0.11)), 0.0, 0.004, 0.0))
    P["fabric"].append(_ext("seat", _rrect(W, D, 0.16), zb, seat_h, 0.05))
    P["shell"].append(pc.extrude("blade", _rrect(W - 0.10, H - seat_h + 0.02, 0.05, 0, seat_h - 0.01 + (H - seat_h + 0.02) / 2), 0.04, "XZ", D / 2 - 0.05, 0.01))
    r = 0.11
    bol = pc.cyl("bolster", r, W - 0.30, (0, 0, -(W - 0.30) / 2), 48, 0.03); _rot([bol], "y", 90); _move([bol], (0, D / 2 - 0.07 - 0.02 - r, seat_h + r - 0.01))
    P["fabric"].append(bol)
    return P


def armchair_shell_swivel(W=0.80, D=0.78, H=0.74, seat_h=0.40):
    """Swivel lounge chair: a gloss C-shaped outer shell wrapping an upholstered inner seat and back,
    on a polished disc swivel base."""
    P = {"shell": [], "fabric": [], "metal": []}
    R = W / 2; zb = 0.10
    c = Point(0, 0).buffer(R, quad_segs=48); ci = Point(0, 0.02).buffer(R - 0.05, quad_segs=48)
    cshell = c.difference(ci).difference(sbox(-R * 0.62, -R - 0.1, R * 0.62, -R * 0.30))
    cshell = affinity.scale(cshell, 1, D / W, origin=(0, 0))
    P["shell"].append(_ext("shell", _soft(cshell, 0.012), zb, H, 0.01))
    inner = affinity.scale(Point(0, 0.02).buffer(R - 0.052, quad_segs=48), 1, D / W, origin=(0, 0))
    P["fabric"].append(_ext("seat", inner, zb, seat_h, 0.04))
    back = affinity.scale(Point(0, 0.02).buffer(R - 0.052, quad_segs=48).difference(Point(0, 0.02).buffer(R - 0.17, quad_segs=48)).difference(sbox(-R, -R, R, -0.05)), 1, D / W, origin=(0, 0))
    P["fabric"].append(_ext("back", _soft(back, 0.02), seat_h - 0.002, H - 0.04, 0.03))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.26, 0), (0.265, 0.006), (0.25, 0.016), (0.06, 0.03), (0.05, zb), (0, zb)], 64))
    return P


def ottoman_disc_float(Dm=0.70, H=0.40):
    """Ottoman: a thick round upholstered disc on a smaller polished disc base, so it hovers."""
    P = {"fabric": [], "metal": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (Dm * 0.34, 0), (Dm * 0.345, 0.006), (Dm * 0.34, 0.10), (0, 0.10)], 64))
    P["fabric"].append(_ext("disc", Point(0, 0).buffer(Dm / 2, quad_segs=48), 0.10, H, 0.05))
    return P


def side_cone_glass(Dm=0.45, H=0.52):
    """Side table: a clear glass disc top on a slender inverted polished cone."""
    P = {"glass": [], "metal": []}
    P["metal"].append(pc.lathe("cone", [(0, 0), (0.05, 0), (0.05, 0.006), (0.16, H - 0.012), (0, H - 0.012)], 64))
    P["glass"].append(pc.cyl("top", Dm / 2, 0.012, (0, 0, H - 0.012), 96, 0.002))
    return P


def console_glass_waterfall(W=1.20, D=0.38, H=0.78):
    """Console: a waterfall of clear glass, top and two legs in one bent line, with a polished
    floating shelf held between the legs."""
    P = {"glass": [], "metal": []}
    t = 0.012; r = 0.04
    line = _smooth_pts([(-W / 2 + t, 0.0), (-W / 2 + t, H - r), (-W / 2 + r, H - t), (W / 2 - r, H - t), (W / 2 - t, H - r), (W / 2 - t, 0.0)], 2)
    P["glass"].append(pc.extrude("glass", _band(line, t).intersection(sbox(-W, 0, W, H)), D, "XZ", 0.0, 0.0))
    P["metal"].append(pc.box("shelf", (W - 4 * t - 0.002, D - 0.06, 0.012), (0, 0.0, 0.25), 0.002))
    return P


def media_wall_panel(W=2.40, H=1.60, D=0.40):
    """Media wall: a full gloss wall panel with a soft-cornered floating media drawer and a
    recessed LED niche line above it."""
    P = {"shell": [], "light": [], "panel": []}
    pan = _rrect(W, H, 0.04, 0, H / 2 + 0.25)
    P["panel"].append(pc.extrude("panel", pan, 0.03, "XZ", D / 2 - 0.015, 0.004))
    b = _ext("drawer", _rrect(W - 0.40, D - 0.03, 0.08, 0, -0.015), 0.35, 0.60, 0.01)
    _cut(b, pc.box("grip", (W * 0.4, 0.03, 0.012), (0, -D / 2 + 0.008, 0.57), 0.0))
    P["shell"].append(b)
    P["light"].append(pc.box("led", (W - 0.30, 0.006, 0.010), (0, D / 2 - 0.033, 1.40), 0.0))
    return P


# ================================================================== DINING
def dining_ring_base(Dm=1.30, H=0.75):
    """Round dining table: a clear glass top on two vertical polished rings crossing at right angles."""
    P = {"glass": [], "metal": []}
    t = 0.015; R = (H - t) / 2 - 0.005
    for k, deg in enumerate((0, 90)):
        o = _ring(f"r{k}", R, 0.012, 0.0, 128, 14); _rot([o], "x", 90); _rot([o], "z", deg + 45); _move([o], (0, 0, R + 0.012)); P["metal"].append(o)
    P["glass"].append(pc.cyl("top", Dm / 2, t, (0, 0, H - t), 128, 0.003))
    return P


def bench_capsule_dining(W=1.60, D=0.38, H=0.46):
    """Dining bench: a gloss capsule seat slab on two polished hoop legs."""
    P = {"shell": [], "metal": []}
    P["shell"].append(_ext("seat", _pill(W, D), H - 0.06, H, 0.02))
    for s in (-1, 1):
        o = _loop(f"hoop{s}", _rrect(D - 0.10, H - 0.06 - 0.02, 0.05, 0, 0.01 + (H - 0.08) / 2), 0.009, "YZ", s * (W / 2 - 0.25), 12)
        P["metal"].append(o)
    return P


# ================================================================== BEDROOM
def dresser_capsule(W=1.40, D=0.50, H=0.80, rows=3):
    """Dresser: a soft-cornered gloss chest with full-width push-open drawers marked by fine
    grooves, on a recessed polished plinth."""
    P = {"shell": [], "base": []}
    zb = 0.08
    b = _ext("body", _rrect(W, D, 0.12), zb, H, 0.012)
    for k in range(1, rows):
        _cut(b, pc.box(f"g{k}", (W - 0.20, 0.03, 0.005), (0, -D / 2 + 0.005, zb + (H - zb) * k / rows), 0.0))
    P["shell"].append(b)
    P["base"].append(_ext("plinth", _rrect(W - 0.20, D - 0.12, 0.08), 0.0, zb + 0.002, 0.003))
    return P


def dressing_halo_mirror(W=1.00, D=0.42, H=0.76):
    """Dressing table: a slim gloss capsule top with a drawer on polished rod legs, and a round
    LED halo mirror standing on its back edge."""
    P = {"shell": [], "metal": [], "glass": [], "light": []}
    t = 0.12
    b = _ext("top", _pill(W, D), H - t, H, 0.012)
    _cut(b, pc.box("grip", (W * 0.35, 0.03, 0.012), (0, -D / 2 + 0.008, H - t + 0.03), 0.0)); P["shell"].append(b)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"l{sx}{sy}", 0.012, H - t + 0.002, (sx * (W / 2 - D / 2), sy * (D / 2 - 0.08), 0.0), 24, 0.0))
    R = 0.28; zc = H + 0.05 + R; y = D / 2 - 0.05
    P["metal"].append(_disc_xz("bezel", R, 0.02, y, zc, 96, 0.003))
    P["glass"].append(_disc_xz("mirror", R - 0.03, 0.004, y - 0.011, zc, 96))
    o = _ring("halo", R - 0.015, 0.006, 0.0, 128, 10); _rot([o], "x", 90); _move([o], (0, y - 0.011, zc)); P["light"].append(o)
    P["metal"].append(pc.box("stem", (0.04, 0.02, 0.06), (0, y, H + 0.03), 0.002))
    return P


def bench_float_capsule(W=1.40, D=0.42, H=0.45):
    """Bed-end bench: an upholstered capsule cushion on a gloss capsule shell that hovers over a
    recessed polished plinth."""
    P = {"fabric": [], "shell": [], "base": []}
    zb = 0.08
    P["base"].append(_ext("plinth", _pill(W - 0.20, D - 0.14), 0.0, zb + 0.002, 0.003))
    P["shell"].append(_ext("shell", _pill(W, D), zb, H - 0.10, 0.012))
    P["fabric"].append(_ext("cushion", _pill(W - 0.02, D - 0.02), H - 0.10 - 0.002, H, 0.035))
    return P


# ================================================================== ENTRANCE
def shoe_cabinet_capsule_wall(W=1.00, D=0.30, H=0.50):
    """Shoe cabinet: a wall-hung soft-cornered gloss capsule with two push-open tilt flaps and an
    LED glow below; underside 20 cm above the floor."""
    P = {"shell": [], "light": []}
    z0 = 0.20
    b = _ext("body", _rrect(W, D, 0.10), z0, z0 + H, 0.012)
    _cut(b, pc.box("j", (W - 0.16, 0.03, 0.005), (0, -D / 2 + 0.005, z0 + H / 2), 0.0)); P["shell"].append(b)
    P["light"].append(_ext("led", _rrect(W - 0.10, D - 0.10, 0.06), z0 - 0.003, z0 + 0.001, 0.0))
    return P


def coat_stand_halo(H=1.75):
    """Coat stand: a polished pole on a heavy disc base with three horizontal ring hooks at
    staggered heights."""
    P = {"metal": [], "base": []}
    P["base"].append(pc.lathe("base", [(0, 0), (0.18, 0), (0.185, 0.008), (0.17, 0.03), (0, 0.03)], 64))
    P["metal"].append(pc.cyl("pole", 0.014, H - 0.03, (0, 0, 0.03), 32, 0.002))
    for k, (z, a) in enumerate([(H - 0.08, 0), (H - 0.22, 120), (H - 0.36, 240)]):
        cx, cy = 0.09 * math.cos(math.radians(a)), 0.09 * math.sin(math.radians(a))
        o = _ring(f"h{k}", 0.075, 0.006, 0.0, 64, 10); _move([o], (cx, cy, z)); P["metal"].append(o)
    P["metal"].append(pc.sphere("cap", 0.02, (0, 0, H), 24))
    return P


# ================================================================== LIGHTING
def pendant_split_globe(Dm=0.40, drop=0.9):
    """Pendant: an opal glass globe split at its equator by a polished band, on a single cable."""
    P = {"glass": [], "metal": []}
    R = Dm / 2; zc = R
    for s, nm in ((-1, "lo"), (1, "hi")):
        prof = [(0, zc - R)] + [(R * math.sin(a), zc - R * math.cos(a)) for a in np.linspace(0.05, math.pi / 2 - 0.03, 24)] + [(0, zc - 0.012)] if s < 0 else \
               [(0, zc + 0.012)] + [(R * math.sin(a), zc + R * math.cos(a)) for a in np.linspace(math.pi / 2 - 0.03, 0.05, 24)] + [(0, zc + R)]
        P["glass"].append(pc.lathe(nm, prof, 96))
    P["metal"].append(pc.lathe("band", [(R * 0.97, zc - 0.013), (R + 0.006, zc - 0.013), (R + 0.006, zc + 0.013), (R * 0.97, zc + 0.013), (R * 0.97, zc - 0.013)], 96))
    top = 2 * R + drop
    P["metal"].append(pc.cyl("cap", 0.03, 0.02, (0, 0, 2 * R - 0.004), 32, 0.002))
    P["metal"].append(_cable("c", 0, 0, 2 * R + 0.016, top - 0.02, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return P


def pendant_wave_ribbon(L=1.20, drop=0.9):
    """Linear pendant: a slim LED tube that rises and falls in one gentle wave, hung on two cables."""
    P = {"glass": [], "metal": []}
    n = 80; xs = np.linspace(-L / 2, L / 2, n); zs = 0.05 + 0.04 * np.sin(2 * math.pi * (xs + L / 2) / L)
    P["glass"].append(pc.tube("wave", [(x, 0, z) for x, z in zip(xs, zs)], [0.012] * n, 14))
    top = 0.10 + drop
    for s in (-1, 1):
        x = s * L * 0.35; z = 0.05 + 0.04 * math.sin(2 * math.pi * (x + L / 2) / L)
        P["metal"].append(_cable(f"c{s}", x, 0, z + 0.011, top - 0.02, 0.0012))
        P["metal"].append(pc.cyl(f"cn{s}", 0.035, 0.02, (x, 0, top - 0.02), 32, 0.003))
    return P


def wall_light_ring_pin(Dm=0.36):
    """Wall light: an opal LED ring held edge-on to the room on a short polished pin; underside
    at z = 0."""
    P = {"glass": [], "metal": []}
    R = Dm / 2; zc = R + 0.012
    o = _ring("ring", R, 0.012, 0.0, 128, 14); _rot([o], "x", 90); _move([o], (0, -0.06, zc)); P["glass"].append(o)
    P["metal"].append(pc.tube("pin", [(0, -0.002, zc + R), (0, -0.06, zc + R)], [0.006] * 2, 12))
    P["metal"].append(_disc_xz("plate", 0.035, 0.006, -0.003, zc + R, 48, 0.0015))
    return P


def floor_lamp_disc_stack(H=1.50):
    """Floor lamp: a polished stem on a round base carrying three opal LED discs of falling size,
    spaced up its top third."""
    P = {"metal": [], "glass": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (0.16, 0), (0.165, 0.007), (0.16, 0.022), (0, 0.022)], 64))
    P["metal"].append(pc.cyl("stem", 0.01, H - 0.022, (0, 0, 0.022), 24, 0.0))
    for k, r in enumerate((0.16, 0.12, 0.08)):
        z = H - 0.38 + k * 0.16
        P["glass"].append(pc.cyl(f"d{k}", r, 0.018, (0, 0, z), 96, 0.006))
    return P


def table_lamp_gloss_dome(H=0.40, Dm=0.32):
    """Table lamp: a gloss dome cap with an opal diffuser underneath on a slim polished stem and
    round base."""
    P = {"shell": [], "glass": [], "metal": []}
    R = Dm / 2; hd = R * 0.62; z0 = H - hd
    P["shell"].append(pc.lathe("dome", [(R - 0.004, z0), (R, z0 + 0.004)] + [(R * math.cos(a), z0 + hd * math.sin(a)) for a in np.linspace(0.08, math.pi / 2, 20)] +
                               [(0, H), (0, H - 0.006)] + [((R - 0.006) * math.cos(a), z0 + (hd - 0.006) * math.sin(a)) for a in np.linspace(math.pi / 2 - 0.01, 0.02, 20)] + [(R - 0.004, z0)], 96))
    P["glass"].append(pc.cyl("diff", R - 0.01, 0.004, (0, 0, z0 + 0.004), 96, 0.0))
    P["metal"].append(pc.cyl("stem", 0.008, z0 - 0.018 + 0.004, (0, 0, 0.018), 24, 0.0))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.08, 0), (0.082, 0.005), (0.076, 0.018), (0, 0.018)], 64))
    return P


# ================================================================== DECOR
def sculpture_drop(H=0.36):
    """Table sculpture: a polished teardrop balanced point-down in a shallow gloss cup."""
    P = {"metal": [], "base": []}
    r = H * 0.28; zc = 0.035 + r
    prof = [(0, 0.03)] + [(r * math.sin(a), zc - r * math.cos(a)) for a in np.linspace(0.15, math.pi / 2, 14)] + \
           [(r * (1 - u) ** 1.3, zc + (H - zc) * u) for u in np.linspace(0.06, 0.999, 20)] + [(0, H)]
    P["metal"].append(pc.lathe("drop", prof, 96))
    P["base"].append(pc.lathe("cup", [(0, 0), (0.07, 0), (0.075, 0.008), (0.07, 0.03), (0.03, 0.03), (0, 0.025)], 64))
    return P


def clock_orbit_wall(Dm=0.45):
    """Wall clock: a gloss disc face ringed by twelve small polished dots, with slim bar hands;
    underside at z = 0."""
    P = {"shell": [], "metal": []}
    R = Dm / 2; zc = R
    P["shell"].append(_disc_xz("face", R, 0.02, -0.01, zc, 128, 0.006))
    for k in range(12):
        a = 2 * math.pi * k / 12; rr = R - 0.035
        P["metal"].append(pc.sphere(f"dot{k}", 0.007 if k % 3 else 0.010, (rr * math.cos(a), -0.021, zc + rr * math.sin(a)), 16))
    h = pc.box("hour", (0.012, 0.003, R * 0.50), (0, -0.0225, zc + R * 0.22), 0.0); _rot([h], "y", -60, about=(0, 0, zc)); P["metal"].append(h)
    m = pc.box("min", (0.008, 0.003, R * 0.75), (0, -0.0265, zc + R * 0.34), 0.0); _rot([m], "y", 40, about=(0, 0, zc)); P["metal"].append(m)
    P["metal"].append(_disc_xz("cap", 0.012, 0.008, -0.026, zc, 32, 0.002))
    return P


def rug_round_halo(Dm=2.00):
    """Round rug: a plain field with one wide soft halo ring and a fine inner ring in a second tone."""
    R = Dm / 2; o = Point(0, 0).buffer(R, quad_segs=64)
    regs = [("accent", Point(0, 0).buffer(R * 0.80, quad_segs=64).difference(Point(0, 0).buffer(R * 0.66, quad_segs=64)), True),
            ("accent", Point(0, 0).buffer(R * 0.44, quad_segs=64).difference(Point(0, 0).buffer(R * 0.42, quad_segs=64)), True)]
    return _quad(_rug(o, regs), Dm, Dm)


# ================================================================== CHILDREN
def kids_desk_pod(W=0.90, D=0.55, H=0.58):
    """Children's desk: a rounded gloss top with a raised soft back lip on a single curved gloss
    side panel and a polished column."""
    P = {"shell": [], "metal": []}
    t = 0.025
    P["shell"].append(_ext("top", _rrect(W, D, 0.14), H - t, H, 0.008))
    P["shell"].append(_ext("lip", _rrect(W - 0.10, 0.04, 0.02, 0, D / 2 - 0.04), H - 0.001, H + 0.05, 0.008))
    P["shell"].append(_ext("side", _rrect(0.035, D - 0.12, 0.015, -W / 2 + 0.10, 0.0), 0.0, H - t + 0.001, 0.005))
    P["metal"].append(pc.cyl("col", 0.025, H - t, (W / 2 - 0.14, 0.05, 0.0), 32, 0.002))
    P["metal"].append(pc.cyl("foot", 0.10, 0.01, (W / 2 - 0.14, 0.05, 0.0), 48, 0.003))
    return P


def kids_chair_pod(W=0.40, D=0.40, H=0.62, seat_h=0.34):
    """Children's chair: a small moulded gloss shell on a polished disc base, no sharp edges."""
    P = {"shell": [], "metal": []}
    zs = seat_h - 0.01
    pts = _smooth_pts([(-D / 2 + 0.02, zs - 0.015), (-D / 2 + 0.05, zs), (D / 2 - 0.11, zs - 0.005), (D / 2 - 0.04, zs + 0.05), (D / 2 - 0.02, H - 0.01)], 3)
    P["shell"].append(pc.extrude("shell", _band(pts, 0.010), W - 0.02, "YZ", 0.0, 0.004))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.17, 0), (0.172, 0.006), (0.16, 0.016), (0.03, 0.03), (0.025, zs - 0.012), (0, zs - 0.012)], 64))
    return P


# ================================================================== BATHROOM
def wc_wall_capsule(W=0.37, D=0.54, H=0.36):
    """Wall-hung WC: a seamless gloss ceramic capsule bowl with a slim flat soft-close seat and lid;
    rim at 40 cm, underside 4 cm above the floor."""
    P = {"ceramic": [], "seat": []}
    z0 = 0.06; z1 = z0 + 0.34
    body = _ext("bowl", _rrect(W, D, 0.17, 0, -0.01), z0, z1, 0.03)
    _cut(body, _ext("in", _oval(W - 0.09, D - 0.16, 0, -0.04), z1 - 0.20, z1 + 0.05, 0.04))
    P["ceramic"].append(body)
    P["seat"].append(_ext("lid", _rrect(W - 0.01, D - 0.04, 0.16, 0, -0.025), z1 + 0.0005, z1 + 0.035, 0.012))
    return P
