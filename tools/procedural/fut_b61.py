"""Batch 61: futuristic, thirteenth set. Monolith slabs split by glowing light seams, and tapered cones.
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts
from fut_b52 import _ground


def _seamed(name, outline, z0, z1, cuts, P, key="shell", light="light", gap=0.010):
    """A solid extruded monolith split horizontally at the heights in cuts by recessed glowing seams."""
    zs = [z0] + list(cuts) + [z1]
    for k in range(len(zs) - 1):
        a = zs[k] + (gap / 2 if k else 0.0); b = zs[k + 1] - (gap / 2 if k < len(zs) - 2 else 0.0)
        P[key].append(_ext(f"{name}{k}", outline, a, b, 0.004))
    for k, z in enumerate(cuts):
        P[light].append(_ext(f"{name}s{k}", outline.buffer(-0.012), z - gap / 2 - 0.0005, z + gap / 2 + 0.0005, 0.0))


# ================================================================== LIVING
def sofa_monolith_seam(W=2.40, D=0.96, H=0.70, seat_h=0.42):
    """Sofa: a solid gloss monolith base split from the seat by a glowing light seam, with white
    upholstered seat and back cushions set into it."""
    P = {"shell": [], "light": [], "fabric": []}
    zb = 0.22
    base = _rrect(W, D, 0.06)
    _seamed("b", base, 0.0, zb, [0.03], P)
    back = _rrect(W, 0.16, 0.05, 0, D / 2 - 0.08).union(_rrect(0.16, D, 0.05, -W / 2 + 0.08, 0)).union(_rrect(0.16, D, 0.05, W / 2 - 0.08, 0))
    P["shell"].append(_ext("frame", _soft(back, 0.02), zb + 0.006, H, 0.008))
    P["light"].append(_ext("seam", base.buffer(-0.012), zb - 0.0005, zb + 0.0065, 0.0))
    P["fabric"].append(_ext("seat", _rrect(W - 0.34, D - 0.20, 0.05, 0, -0.03), zb + 0.006, seat_h, 0.035))
    b, _ = pc.soft_box("back", (W - 0.36, 0.16, H - seat_h - 0.02), (0, D / 2 - 0.24, seat_h + (H - seat_h - 0.02) / 2), 0.05, 8, 0.012, 0.0, False)
    P["fabric"].append(b)
    return P


def chair_monolith_seam(W=0.82, D=0.84, H=0.72, seat_h=0.40):
    """Lounge chair: a gloss monolith shell with a glowing seam round the base, a white upholstered
    seat and back set into it."""
    P = {"shell": [], "light": [], "fabric": []}
    zb = 0.20
    base = _rrect(W, D, 0.08)
    _seamed("b", base, 0.0, zb, [0.03], P)
    P["light"].append(_ext("seam", base.buffer(-0.012), zb - 0.0005, zb + 0.0065, 0.0))
    frame = _rrect(W, D, 0.08).difference(_rrect(W - 0.24, D - 0.10, 0.05, 0, -0.06))
    P["shell"].append(_ext("frame", _soft(frame, 0.02), zb + 0.006, H, 0.01))
    P["fabric"].append(_ext("seat", _rrect(W - 0.25, D - 0.27, 0.04, 0, -0.07), zb + 0.006, seat_h, 0.03))
    b, _ = pc.soft_box("back", (W - 0.25, 0.14, H - seat_h - 0.04), (0, D / 2 - 0.19, seat_h + (H - seat_h - 0.04) / 2), 0.04, 8, 0.012, 0.0, False)
    P["fabric"].append(b)
    return P


def coffee_monolith_seam(W=1.20, D=0.70, H=0.34):
    """Coffee table: a solid gloss monolith split into three slabs by two glowing light seams."""
    P = {"shell": [], "light": []}
    _seamed("m", _rrect(W, D, 0.05), 0.0, H, [0.08, H - 0.05], P)
    return P


def side_cone_tapered(Dm=0.42, H=0.50):
    """Side table: a gloss cone tapering to a narrow foot under a flat round top, with a glowing ring
    where top and cone meet."""
    P = {"shell": [], "light": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("cone", [(0, 0), (0.07, 0), (0.072, 0.004), (r * 0.80, H - 0.05), (0, H - 0.05)], 96))
    P["light"].append(pc.cyl("ring", r * 0.80 - 0.004, 0.008, (0, 0, H - 0.05 - 0.0005), 96, 0.0))
    P["shell"].append(pc.lathe("top", [(0, H - 0.042), (r, H - 0.042), (r, H - 0.006), (r - 0.006, H), (0, H)], 96))
    return P


def console_monolith_float(W=1.40, D=0.38, H=0.82):
    """Console: a solid gloss monolith block on a recessed glowing plinth so it looks to float, with a
    glowing seam under the top."""
    P = {"shell": [], "light": []}
    zb = 0.06
    P["shell"].append(_ext("plinth", _rrect(W - 0.30, D - 0.14, 0.03), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("glow", _rrect(W - 0.32, D - 0.16, 0.03).difference(_rrect(W - 0.36, D - 0.20, 0.03)), 0.0, 0.004, 0.0))
    _seamed("m", _rrect(W, D, 0.03), zb, H, [H - 0.05], P)
    return P


def bookcase_seam_stack(W=1.00, D=0.36, H=1.80, n=5):
    """Bookcase: a stack of open gloss box shelves separated by glowing light seams."""
    P = {"shell": [], "light": []}
    h = (H - 0.010 * (n - 1)) / n
    for k in range(n):
        z = k * (h + 0.010)
        o = pc.box(f"c{k}", (W, D, h), (0, 0, z + h / 2), 0.006)
        _cut(o, pc.box(f"cv{k}", (W - 0.04, D, h - 0.04), (0, -0.02, z + h / 2), 0.0))
        P["shell"].append(o)
        if k:
            P["light"].append(pc.box(f"s{k}", (W - 0.03, D - 0.03, 0.011), (0, 0, z - 0.005), 0.0))
    return P


def tv_unit_monolith(W=2.00, D=0.42, H=0.44):
    """Media unit: a solid gloss monolith low unit split by one glowing horizontal seam, push-open
    drawers below it, on a recessed glowing plinth."""
    P = {"shell": [], "door": [], "light": []}
    zb = 0.06
    P["shell"].append(_ext("plinth", _rrect(W - 0.30, D - 0.14, 0.03), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("glow", _rrect(W - 0.32, D - 0.16, 0.03).difference(_rrect(W - 0.36, D - 0.20, 0.03)), 0.0, 0.004, 0.0))
    P["shell"].append(pc.box("body", (W, D - 0.02, H - zb), (0, 0.01, zb + (H - zb) / 2), 0.006))
    n = 4; dw = (W - 0.02) / n
    for k in range(n):
        x = -(W - 0.02) / 2 + dw * (k + 0.5)
        P["door"].append(pc.box(f"d{k}", (dw - 0.006, 0.016, H - zb - 0.12), (x, -D / 2 + 0.008, zb + 0.01 + (H - zb - 0.12) / 2), 0.003))
    P["light"].append(pc.box("seam", (W - 0.02, 0.012, 0.010), (0, -D / 2 + 0.012, H - 0.08), 0.0))
    return P


# ================================================================== MAJLIS
def majlis_monolith_seat(W=2.00, D=0.82, H=0.62, seat_h=0.30):
    """Majlis seating: a low gloss monolith platform with a glowing seam round its base and white
    upholstered seat and back cushions laid on it, seat 30 cm."""
    P = {"shell": [], "light": [], "fabric": []}
    zb = 0.14
    base = _rrect(W, D, 0.05)
    _seamed("b", base, 0.0, zb, [0.03], P)
    P["fabric"].append(_ext("seat", _rrect(W - 0.02, D - 0.04, 0.05, 0, -0.01), zb, seat_h, 0.04))
    n = max(2, int(round(W / 0.65))); cw = (W - 0.04) / n
    for k in range(n):
        x = -(W - 0.04) / 2 + cw * (k + 0.5)
        b, _ = pc.soft_box(f"bk{k}", (cw - 0.02, 0.16, H - seat_h), (x, D / 2 - 0.10, seat_h + (H - seat_h) / 2 - 0.01), 0.05, 8, 0.012, 0.004, False)
        _rot([b], "x", -8, about=(x, D / 2 - 0.10, seat_h)); P["fabric"].append(b)
    return P


# ================================================================== DINING
def dining_monolith_seam(W=2.00, D=1.00, H=0.75):
    """Dining table: a gloss top floating on a glowing seam over a solid gloss monolith pedestal
    block."""
    P = {"top": [], "base": [], "light": []}
    t = 0.05
    P["top"].append(_ext("top", _rrect(W, D, 0.04), H - t, H, 0.008))
    P["base"].append(_ext("ped", _rrect(W * 0.55, D * 0.40, 0.04), 0.0, H - t - 0.012, 0.006))
    P["light"].append(_ext("seam", _rrect(W * 0.55 - 0.02, D * 0.40 - 0.02, 0.03), H - t - 0.0125, H - t + 0.0005, 0.0))
    return P


def dining_chair_cone_leg(W=0.48, D=0.52, H=0.82, seat_h=0.46):
    """Dining chair: a white upholstered seat and back on a gloss shell carried by one central tapered
    cone leg."""
    P = {"shell": [], "fabric": []}
    zs = seat_h - 0.05
    P["shell"].append(pc.lathe("cone", [(0, 0), (0.20, 0), (0.20, 0.006), (0.05, zs - 0.03), (0.06, zs - 0.012), (0, zs - 0.012)], 64))
    P["shell"].append(_ext("pan", _rrect(W, D, 0.10), zs - 0.014, zs, 0.004))
    P["fabric"].append(_ext("pad", _rrect(W - 0.02, D - 0.02, 0.09), zs - 0.001, seat_h, 0.02))
    b = pc.extrude("back", _rrect(W - 0.02, H - seat_h, 0.08, 0, seat_h + (H - seat_h) / 2), 0.04, "XZ", D / 2 - 0.04, 0.012)
    _rot([b], "x", -8, about=(0, D / 2 - 0.04, seat_h)); P["shell"].append(b)
    f = pc.extrude("bpad", _rrect(W - 0.06, H - seat_h - 0.08, 0.06, 0, seat_h + (H - seat_h) / 2), 0.025, "XZ", D / 2 - 0.074, 0.01)
    _rot([f], "x", -8, about=(0, D / 2 - 0.04, seat_h)); P["fabric"].append(f)
    return P


# ================================================================== BEDROOM
def bed_monolith_seam(mw=1.80, ml=2.00, H=1.00):
    """Bed: a solid gloss monolith base floating on a glowing seam over a recessed plinth, with a tall
    gloss monolith headboard split by a glowing horizontal seam."""
    P = {"shell": [], "light": [], "base": []}
    zp = 0.10; Wt = mw + 0.14
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    P["light"].append(_ext("glow", _rrect(mw - 0.22, ml - 0.42, 0.10).difference(_rrect(mw - 0.26, ml - 0.46, 0.10)), 0.0, 0.004, 0.0))
    P["shell"].append(_ext("base", _rrect(Wt, ml + 0.10, 0.04, 0, -0.02), zp, zp + 0.22, 0.006))
    yb = ml / 2 + 0.07
    hb = Polygon([(-Wt / 2, zp), (Wt / 2, zp), (Wt / 2, H), (-Wt / 2, H)])
    zc = zp + (H - zp) * 0.62
    lo = pc.extrude("hb0", hb.intersection(sbox(-Wt, zp, Wt, zc - 0.005)), 0.10, "XZ", yb, 0.006)
    hi = pc.extrude("hb1", hb.intersection(sbox(-Wt, zc + 0.005, Wt, H)), 0.10, "XZ", yb, 0.006)
    P["shell"] += [lo, hi]
    P["light"].append(pc.box("seam", (Wt - 0.02, 0.08, 0.011), (0, yb, zc), 0.0))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.22 - 0.04, P)


def nightstand_monolith(W=0.48, D=0.40, H=0.48):
    """Bedside table: a gloss monolith cube split by a glowing seam into a drawer and a base."""
    P = {"shell": [], "light": []}
    _seamed("m", _rrect(W, D, 0.03), 0.0, H, [H * 0.40], P)
    return P


def dresser_seam_drawers(W=1.40, D=0.48, H=0.84, n=3):
    """Dresser: a gloss monolith chest whose drawers are separated by glowing light seams in place of
    handles, on a recessed plinth."""
    P = {"shell": [], "light": [], "base": []}
    zb = 0.06
    P["base"].append(_ext("plinth", _rrect(W - 0.12, D - 0.12, 0.02), 0.0, zb + 0.002, 0.003))
    cuts = [zb + (H - zb) * k / n for k in range(1, n)]
    _seamed("m", _rrect(W, D, 0.02), zb, H, cuts, P)
    return P


def wardrobe_seam_vertical(W=1.80, D=0.62, H=2.20, n=3):
    """Wardrobe: tall gloss monolith doors separated by vertical glowing light seams in place of
    handles, on a recessed plinth."""
    P = {"shell": [], "door": [], "light": [], "base": []}
    zb = 0.08
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.12, zb), (0, 0.03, zb / 2), 0.002))
    P["shell"].append(pc.box("body", (W, D - 0.04, H - zb), (0, 0.02, zb + (H - zb) / 2), 0.006))
    dw = (W - 0.012 * (n - 1)) / n
    for k in range(n):
        x = -W / 2 + dw / 2 + k * (dw + 0.012)
        P["door"].append(pc.box(f"d{k}", (dw, 0.02, H - zb - 0.004), (x, -D / 2 + 0.01, zb + (H - zb) / 2), 0.003))
        if k:
            P["light"].append(pc.box(f"s{k}", (0.006, 0.006, H - zb - 0.04), (x - dw / 2 - 0.006, -D / 2 + 0.024, zb + (H - zb) / 2), 0.0))
    return P


# ================================================================== LIGHTING
def pendant_cone_glow(Dm=0.36, drop=1.0):
    """Pendant: a slim gloss cone shade with an opal disc glowing in its open base, on one cable."""
    P = {"shell": [], "glass": [], "metal": []}
    r = Dm / 2; h = Dm * 0.9
    P["shell"].append(pc.lathe("cone", [(r - 0.004, 0.004), (r, 0.0), (r + 0.002, 0.004), (0.02, h), (0, h), (0, h - 0.004), (0.016, h - 0.004), (r - 0.006, 0.008)], 96))
    P["glass"].append(pc.cyl("disc", r - 0.012, 0.006, (0, 0, 0.012), 96, 0.0))
    P["metal"].append(_cable("c", 0, 0, h - 0.002, h + drop, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.05, 0.02, (0, 0, h + drop), 48, 0.003))
    return P


def floor_lamp_monolith_seam(H=1.50, W=0.20):
    """Floor lamp: a slender gloss monolith column split by glowing horizontal light seams along its
    height, on a square foot."""
    P = {"shell": [], "light": []}
    _seamed("m", _rrect(W, W, 0.02), 0.0, H, [H * f for f in (0.25, 0.50, 0.75)], P, gap=0.03)
    return P


def table_lamp_cone_tapered(H=0.44):
    """Table lamp: an inverted opal cone glowing on a slim gloss tapered cone base, point to point."""
    P = {"glass": [], "shell": []}
    zc = H * 0.48
    P["shell"].append(pc.lathe("base", [(0, 0), (0.09, 0), (0.09, 0.008), (0.012, zc), (0, zc)], 64))
    P["glass"].append(pc.lathe("shade", [(0, zc - 0.002), (0.014, zc - 0.002), (0.12, H - 0.006), (0.116, H), (0, H)], 64))
    return P


def wall_light_seam_bar(W=0.60, H=0.08):
    """Wall light: a gloss bar split by a glowing horizontal seam along its length; underside at
    z = 0."""
    P = {"shell": [], "light": []}
    for k, (z0, z1) in enumerate(((0.0, H / 2 - 0.005), (H / 2 + 0.005, H))):
        P["shell"].append(pc.extrude(f"b{k}", _rrect(W, z1 - z0, 0.01, 0, (z0 + z1) / 2), 0.06, "XZ", -0.03, 0.004))
    P["light"].append(pc.extrude("seam", _rrect(W - 0.02, 0.011, 0.0, 0, H / 2), 0.05, "XZ", -0.03))
    return _ground(P)


# ================================================================== BATH / DECOR / RUGS
def vanity_monolith_seam(W=1.20, D=0.50, H=0.55):
    """Bathroom vanity: a wall-hung gloss monolith with a glowing seam under a ceramic top and an
    integrated basin; underside at z = 0."""
    P = {"shell": [], "light": [], "ceramic": []}
    t = 0.10
    P["shell"].append(pc.box("body", (W, D, H - t - 0.01), (0, 0, (H - t - 0.01) / 2), 0.006))
    P["light"].append(pc.box("seam", (W - 0.02, D - 0.02, 0.011), (0, 0, H - t - 0.005), 0.0))
    top = pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.006)
    _cut(top, pc.box("bowl", (0.46, 0.32, t), (0, -0.02, H - t / 2 + 0.02), 0.04))
    P["ceramic"].append(top)
    return _ground(P)


def vase_cone_pair(H=0.42):
    """Vases: a tall gloss ceramic cone vase and a shorter inverted cone vase as a pair."""
    P = {"ceramic": []}
    a = pc.lathe("a", [(0, 0), (0.07, 0), (0.07, 0.004), (0.022, H), (0.016, H), (0.016, 0.02), (0, 0.02)], 64); _move([a], (-0.08, 0, 0))
    b = pc.lathe("b", [(0, 0), (0.03, 0), (0.09, H * 0.6), (0.084, H * 0.6), (0.026, 0.02), (0, 0.02)], 64); _move([b], (0.09, 0.02, 0))
    P["ceramic"] += [a, b]
    return P


def sculpture_seam_monolith(H=0.46):
    """Sculpture: a small gloss obelisk monolith split horizontally by two glowing light seams."""
    P = {"shell": [], "light": []}
    _seamed("m", _rrect(0.12, 0.12, 0.01), 0.0, H, [H * 0.33, H * 0.66], P, gap=0.012)
    return P


def rug_seam_lines(W=2.00, D=1.40):
    """Rug: a rounded field crossed by fine straight lines in a second tone, like light seams."""
    o = _rrect(W, D, 0.10)
    lines = [sbox(-W / 2 + 0.10, y - 0.008, W / 2 - 0.10, y + 0.008) for y in np.linspace(-D / 2 + 0.25, D / 2 - 0.25, 4)]
    hz = unary_union(lines)
    vt = unary_union([sbox(x - 0.008, -D / 2 + 0.10, x + 0.008, D / 2 - 0.10) for x in (-W * 0.18, W * 0.27)]).difference(hz.buffer(0.03, join_style=2))
    P = _quad(_rug(o, [("accent", unary_union([hz, vt]), True)]), W, D)
    import bmesh
    for objs in P.values():
        for ob in objs:
            bm = bmesh.new(); bm.from_mesh(ob.data)
            bmesh.ops.dissolve_degenerate(bm, dist=1e-4, edges=bm.edges)
            bad = [f for f in bm.faces if f.calc_area() < 1e-8]
            if bad: bmesh.ops.delete(bm, geom=bad, context="FACES")
            bm.to_mesh(ob.data); ob.data.update(); bm.free()
    return P
