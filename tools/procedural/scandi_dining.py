"""Procedural Scandinavian dining pieces (batch 14). Every function returns {slot: [objects]}
in metres, Z up, front -Y (chairs: sitter faces -Y, back at +Y; wall pieces: wall at +Y;
ceiling pieces: ceiling at the top). build_item.py assigns materials and normalises. Designs
are original to this library; sizes follow dining furniture sold in Saudi Arabia (table
height 750 mm, seat height 450-470 mm, 600 mm per place setting)."""
import bpy, bmesh, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from bedroom import _sq_leg
from warm_living import _soft, _ext, _sector
from scandi_office import (_cylw, _rr, _slab, _rleg, _plate, _rot_x, _finger_front, _grid_shell,
                           _cone_shade, _bulb, _canopy)


# ================================================================ helpers
def _superellipse(a, b, n=2.6, k=160):
    pts = []
    for i in range(k):
        t = 2 * math.pi * i / k
        c, s = math.cos(t), math.sin(t)
        pts.append((a * math.copysign(abs(c) ** (2 / n), c), b * math.copysign(abs(s) ** (2 / n), s)))
    return Polygon(pts)


def _cord_seat(name, W0, W1, D, z, t=0.022, y0=None, pitch=0.0042, r=0.0021):
    """Woven Danish paper-cord seat in the envelope pattern: cords run front-to-back in the
    front and back triangles and side-to-side in the two side triangles, meeting on the
    diagonals; a cord under-layer fills the gaps. Trapezoid: front width W0, back width W1,
    depth D, centred on y0, top surface near z (slightly domed)."""
    y0 = 0.0 if y0 is None else y0
    FL, FR, BR, BL = (-W0 / 2, y0 - D / 2), (W0 / 2, y0 - D / 2), (W1 / 2, y0 + D / 2), (-W1 / 2, y0 + D / 2)
    C = (0.0, y0 + D * 0.04)
    quad = Polygon([FL, FR, BR, BL])
    tris = {"y": [Polygon([FL, FR, C]), Polygon([BR, BL, C])], "x": [Polygon([BL, FL, C]), Polygon([FR, BR, C])]}
    def zf(x, yy):
        wx = np.interp(yy, [y0 - D / 2, y0 + D / 2], [W0 / 2, W1 / 2])
        u = min(abs(x) / wx, 1.0); v = min(abs((yy - y0) / (D / 2)), 1.0)
        return z + 0.007 * (1 - u * u) * (1 - v * v) - 0.003 * ((yy - y0) / (D / 2) + 1) * 0.5
    objs = []
    under = _ext(name + "_base", _soft(quad.buffer(-0.002), 0.01), z - t, z - 2 * r + 0.0005, 0.002)
    objs.append(under)
    k = 0
    for axis, polys in tris.items():
        lo, hi = (-W1 / 2, W1 / 2) if axis == "y" else (y0 - D / 2, y0 + D / 2)
        n = int((hi - lo) / pitch)
        for i in range(n + 1):
            c = lo + (i + 0.5) * (hi - lo) / (n + 1)
            ln = LineString([(c, y0 - D) , (c, y0 + D)]) if axis == "y" else LineString([(-W1, c), (W1, c)])
            for tri in polys:
                seg = ln.intersection(tri.buffer(-0.0004))
                if seg.is_empty or seg.length < 0.004: continue
                segs = list(seg.geoms) if hasattr(seg, "geoms") else [seg]
                for sg in segs:
                    (xa, ya), (xb, yb) = sg.coords[0], sg.coords[-1]
                    m = max(2, int(sg.length / 0.03) + 1)
                    pts = [(xa + (xb - xa) * j / m, ya + (yb - ya) * j / m) for j in range(m + 1)]
                    objs.append(pc.tube(f"{name}{k}", [(x, yy, zf(x, yy) - r) for x, yy in pts], [r] * len(pts), 6, cap=True))
                    k += 1
    return objs

def _cable(name, z0, z1, x=0.0, y=0.0, r=0.0025):
    return _cylw(name, r, z1 - z0, (x, y, z0), 12, 0.0)


def _carcass(P, slot, W, D, H, z0, t=0.018, back=0.008):
    """Open-front cabinet carcass (top, bottom, sides, back) from z0 to z0 + H."""
    P[slot].append(pc.box("ctop", (W, D, t), (0, 0, z0 + H - t / 2), 0.0015))
    P[slot].append(pc.box("cbot", (W - 2 * t, D - back - 0.002, t), (0, -back / 2 - 0.001, z0 + t / 2), 0.0))
    for sx in (-1, 1):
        P[slot].append(pc.box(f"cside{sx}", (t, D - 0.001, H - t), (sx * (W / 2 - t / 2), -0.0005, z0 + (H - t) / 2), 0.0015))
    P[slot].append(pc.box("cback", (W - 2 * t - 0.002, back, H - 2 * t - 0.002), (0, D / 2 - back / 2, z0 + H / 2 - t / 2 + 0.0), 0.0))


def _legs4(P, slot, x, y, h, r_top=0.022, r_bot=0.016, splay=0.0, sy_f=1.0):
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = sx * x, sy * y
            P[slot].append(_rleg(f"leg{sx}{sy}", (tx, ty, h), (tx + sx * splay, ty + sy * splay * sy_f, 0.0), r_top, r_bot))


# ================================================================ TABLES
def table_extend(W=1.80, D=0.90, H=0.75, top_t=0.03, apron=0.08):
    """Extending dining table: solid-oak top with softened corners split at the centre over a
    stored butterfly leaf (seam visible), recessed apron, four round tapered legs."""
    P = {"top": [], "body": [], "legs": []}
    zt = H - top_t
    g = 0.0015
    for sx in (-1, 1):
        half = _rr(W, D, 0.02).intersection(sbox(0, -D, W, D) if sx > 0 else sbox(-W, -D, 0, D))
        half = half.difference(sbox(-g, -D, g, D))
        P["top"].append(_ext(f"top{sx}", half, zt, H, 0.002))
    ix, iy = W / 2 - 0.09, D / 2 - 0.09
    za = zt - apron
    for sy in (-1, 1):
        P["body"].append(pc.box(f"apl{sy}", (2 * ix - 0.06, 0.022, apron - 0.004), (0, sy * (iy - 0.011), za + apron / 2), 0.001))
    for sx in (-1, 1):
        P["body"].append(pc.box(f"aps{sx}", (0.022, 2 * iy - 0.07, apron - 0.004), (sx * (ix - 0.011), 0, za + apron / 2), 0.001))
    P["body"].append(pc.box("leaf_box", (0.52, 2 * iy - 0.10, 0.06), (0, 0, za + 0.035), 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (ix - 0.006), sy * (iy - 0.006)
            P["legs"].append(_rleg(f"leg{sx}{sy}", (x, y, zt), (x, y, 0.0), 0.030, 0.020))
    return P


def table_round_splay(Dm=1.10, H=0.75, top_t=0.028):
    """Round dining table: solid-oak top with a chamfered underside edge, ring apron, four
    splayed round legs."""
    P = {"top": [], "legs": []}
    R = Dm / 2; zt = H - top_t
    P["top"].append(pc.lathe("top", [(0, zt), (R - 0.03, zt), (R - 0.002, zt + 0.012), (R, zt + 0.014), (R, H - 0.002), (R - 0.002, H), (0, H)], segs=160, smooth_angle=35))
    ra = R * 0.62
    P["top"].append(pc.lathe("ring", [(ra - 0.02, zt - 0.07), (ra, zt - 0.07), (ra, zt - 0.0005), (ra - 0.02, zt - 0.0005), (ra - 0.02, zt - 0.07)], segs=128, smooth_angle=30))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        tx, ty = (ra - 0.01) * math.cos(a), (ra - 0.01) * math.sin(a)
        P["legs"].append(_rleg(f"leg{k}", (tx, ty, zt - 0.001), (tx + 0.07 * math.cos(a), ty + 0.07 * math.sin(a), 0.0), 0.026, 0.017))
    return P


def table_oval(W=2.00, D=1.00, H=0.75, top_t=0.03):
    """Oval (super-ellipse) dining table in solid oak on four splayed round legs set on the
    diagonals, slim apron."""
    P = {"top": [], "legs": []}
    zt = H - top_t
    sh = _superellipse(W / 2, D / 2, 2.6)
    P["top"].append(_ext("top", sh, zt, H, 0.003))
    inner = _superellipse(W / 2 - 0.16, D / 2 - 0.16, 2.6)
    P["top"].append(_ext("apron", inner.difference(_superellipse(W / 2 - 0.18, D / 2 - 0.18, 2.6)), zt - 0.07, zt - 0.0005, 0.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = sx * (W / 2 - 0.32), sy * (D / 2 - 0.22)
            P["legs"].append(_rleg(f"leg{sx}{sy}", (tx, ty, zt - 0.001), (tx + sx * 0.06, ty + sy * 0.05, 0.0), 0.028, 0.018))
    return P


def table_dropleaf(W=1.20, D=0.80, H=0.75, top_t=0.022, centre=0.40):
    """Gateleg drop-leaf table shown open: narrow fixed centre with two drawers-free aprons,
    two rounded-end leaves held up by swing-out gate legs; folds to 400 mm."""
    P = {"top": [], "body": [], "legs": []}
    zt = H - top_t
    g = 0.002
    P["top"].append(_ext("centre", sbox(-centre / 2 + g, -D / 2, centre / 2 - g, D / 2), zt, H, 0.0015))
    for sx in (-1, 1):
        leaf = sbox(min(sx * centre / 2, sx * W / 2), -D / 2, max(sx * centre / 2, sx * W / 2), D / 2).intersection(_rr(W, D, D / 2 - 0.01))
        leaf = leaf.difference(sbox(-centre / 2 - g, -D, centre / 2 + g, D))
        P["top"].append(_ext(f"leaf{sx}", leaf, zt, H, 0.0015))
    ix, iy = centre / 2 - 0.03, D / 2 - 0.05
    for sy in (-1, 1):
        P["body"].append(pc.box(f"apl{sy}", (2 * ix - 0.05, 0.02, 0.08), (0, sy * (iy - 0.01), zt - 0.04), 0.001))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_rleg(f"leg{sx}{sy}", (sx * ix, sy * iy, zt), (sx * ix, sy * iy, 0.0), 0.022, 0.017))
        P["body"].append(pc.box(f"str{sx}", (0.022, 2 * iy - 0.03, 0.04), (sx * ix, 0, 0.12), 0.001))
        # gate: swung out under the leaf, pivoting on the stretcher
        gx = sx * (W / 2 - 0.20)
        P["legs"].append(_rleg(f"gate{sx}", (gx, 0.0, zt), (gx, 0.0, 0.0), 0.020, 0.016))
        P["body"].append(pc.box(f"gt{sx}", ((W / 2 - 0.20 - ix) - 0.02, 0.024, 0.04), (sx * (ix + (W / 2 - 0.20 - ix) / 2), 0.0, zt - 0.03), 0.001))
        P["body"].append(pc.box(f"gb{sx}", ((W / 2 - 0.20 - ix) - 0.02, 0.024, 0.04), (sx * (ix + (W / 2 - 0.20 - ix) / 2), 0.0, 0.12), 0.001))
    return P


# ================================================================ SEATING
def chair_cord(W=0.52, D=0.50, H=0.76, seat_h=0.45):
    """Oak dining chair: round legs, back legs rising into a steam-bent curved crest rail with
    a flat centre splat, woven paper-cord seat on round rails."""
    P = {"wood": [], "legs": [], "seat": []}
    fx, fy = W / 2 - 0.03, -D / 2 + 0.03
    bx, by = W / 2 - 0.05, D / 2 - 0.035
    for sx in (-1, 1):
        P["legs"].append(_rleg(f"fl{sx}", (sx * fx, fy, seat_h - 0.01), (sx * (fx + 0.01), fy - 0.01, 0.0), 0.017, 0.014))
        P["legs"].append(pc.tube(f"bl{sx}", [(sx * bx, by + 0.02, 0.0), (sx * bx, by, seat_h - 0.02), (sx * (bx - 0.01), by + 0.03, H - 0.07)], [0.015, 0.018, 0.016], 20))
        P["wood"].append(pc.tube(f"rs{sx}", [(sx * (fx - 0.004), fy, seat_h - 0.03), (sx * (bx - 0.002), by, seat_h - 0.03)], [0.012, 0.012], 14))
        P["wood"].append(pc.tube(f"ls{sx}", [(sx * (fx + 0.004), fy - 0.004, 0.17), (sx * (bx + 0.002), by + 0.012, 0.17)], [0.0095, 0.0095], 12))
    P["wood"].append(pc.tube("rf", [(-fx, fy - 0.002, seat_h - 0.03), (fx, fy - 0.002, seat_h - 0.03)], [0.012, 0.012], 14))
    P["wood"].append(pc.tube("rb", [(-bx, by + 0.002, seat_h - 0.03), (bx, by + 0.002, seat_h - 0.03)], [0.012, 0.012], 14))
    P["wood"].append(_plate("crest", W - 0.06, 0.075, 0.022, 0.45, by + 0.05, H - 0.085, tilt=8))
    P["legs"].append(_plate("splat", 0.11, H - 0.085 - seat_h - 0.01, 0.016, 0.45, by + 0.035, seat_h + 0.005, tilt=8))
    P["seat"] += _cord_seat("cord", 2 * fx + 0.018, 2 * bx + 0.014, D - 0.045, seat_h - 0.012, 0.026, (fy + by) / 2)
    return P


def chair_bentback(W=0.50, D=0.53, H=0.78, seat_h=0.465):
    """Dining chair: four splayed solid-oak legs on a seat frame, upholstered seat pad, curved
    bent-oak backrest on two rising back posts."""
    P = {"wood": [], "legs": [], "seat": []}
    ix, iy = W / 2 - 0.045, D / 2 - 0.05
    zf = seat_h - 0.06
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"rf{sy}", (2 * ix - 0.03, 0.02, 0.05), (0, sy * iy, zf + 0.0), 0.002))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"rs{sx}", (0.02, 2 * iy - 0.03, 0.05), (sx * ix, 0, zf), 0.002))
        P["legs"].append(_rleg(f"fl{sx}", (sx * ix, -iy, zf + 0.02), (sx * (ix + 0.035), -iy - 0.035, 0.0), 0.019, 0.014))
        P["legs"].append(pc.tube(f"bp{sx}", [(sx * (ix + 0.03), iy + 0.05, 0.0), (sx * ix, iy, zf + 0.02), (sx * (ix - 0.02), iy + 0.045, H - 0.05)], [0.014, 0.019, 0.015], 20))
    P["wood"].append(pc.box("deck", (2 * ix - 0.004, 2 * iy - 0.004, 0.012), (0, 0, zf + 0.019), 0.0))
    pad, _ = pc.soft_box("pad", (W - 0.02, D - 0.04, 0.055), (0, -0.01, seat_h - 0.0275), bevel=0.02, cuts=10, crown=0.008, side=0.004, welts=False)
    P["seat"].append(pad)
    P["wood"].append(_plate("back", W - 0.03, 0.17, 0.014, 0.42, iy + 0.072, H - 0.20, tilt=10))
    return P


def chair_carver(W=0.58, D=0.55, H=0.78, seat_h=0.465, arm_h=0.66):
    """Dining armchair (carver): solid-oak frame, front legs rising to support flat arms that
    sweep into a curved back rail, upholstered seat pad, three vertical back slats."""
    P = {"wood": [], "legs": [], "seat": []}
    ix, iy = W / 2 - 0.04, D / 2 - 0.05
    zf = seat_h - 0.065
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"rf{sy}", (2 * ix - 0.034, 0.022, 0.055), (0, sy * iy, zf), 0.002))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"rs{sx}", (0.022, 2 * iy - 0.034, 0.055), (sx * ix, 0, zf), 0.002))
        P["legs"].append(pc.tube(f"fl{sx}", [(sx * (ix + 0.02), -iy - 0.02, 0.0), (sx * ix, -iy, zf), (sx * ix, -iy + 0.02, arm_h - 0.02)], [0.015, 0.019, 0.016], 20))
        P["legs"].append(pc.tube(f"bl{sx}", [(sx * (ix + 0.02), iy + 0.04, 0.0), (sx * ix, iy, zf), (sx * (ix - 0.005), iy + 0.03, H - 0.04)], [0.015, 0.019, 0.016], 20))
        arm = pc.box(f"arm{sx}", (0.05, D - 0.02, 0.024), (sx * (ix + 0.004), 0.0, arm_h - 0.012), 0.008, 3)
        P["wood"].append(arm)
    P["wood"].append(pc.box("deck", (2 * ix - 0.004, 2 * iy - 0.004, 0.012), (0, 0, zf + 0.0215), 0.0))
    pad, _ = pc.soft_box("pad", (2 * ix - 0.03, D - 0.06, 0.055), (0, -0.01, seat_h - 0.0275), bevel=0.02, cuts=10, crown=0.008, side=0.004, welts=False)
    P["seat"].append(pad)
    P["wood"].append(_plate("crest", 2 * ix + 0.03, 0.09, 0.024, 0.50, iy + 0.06, H - 0.09, tilt=8))
    for k in (-1, 0, 1):
        hs_ = H - 0.065 - (zf + 0.03)
        sl = pc.box(f"slat{k}", (0.045, 0.014, hs_), (0, 0, 0), 0.003)
        sl.location = (k * 0.11, iy + 0.016 + 0.004 * abs(k), zf + 0.03 + hs_ / 2); pc.apply_tf(sl)
        _rot_x(sl, -6, iy, zf); P["wood"].append(sl)
    return P


def chair_ply_stack(W=0.48, D=0.52, H=0.79, seat_h=0.46):
    """Stacking dining chair: moulded oak-veneer plywood seat and curved back on a black
    powder-coated steel tube frame (front and rear U legs joined by side rails); felt glides."""
    P = {"wood": [], "metal": [], "trim": []}
    hs = seat_h
    def seat_fn(u, v):
        y = -D / 2 + 0.02 + v * (D - 0.10)
        z = hs - 0.010 * math.sin(math.pi * v) + 0.012 * u ** 4 + (0.012 * (1 - v) ** 6)
        return (u * (W / 2 - 0.01) * (1 - 0.06 * v), y, z)
    P["wood"].append(_grid_shell("seat", seat_fn, 32, 30, 0.011))
    lx = W / 2 - 0.035
    r = 0.0105
    for sy, ytop, ybot in ((-1, -D / 2 + 0.07, -D / 2 + 0.035), (1, D / 2 - 0.12, D / 2 - 0.05)):
        pts = [(-lx - 0.012, ybot, 0.0), (-lx, ytop, hs - 0.03), (lx, ytop, hs - 0.03), (lx + 0.012, ybot, 0.0)]
        P["metal"].append(pc.tube(f"u{sy}", [pts[0], pts[1], (-lx + 0.02, ytop, hs - 0.024), (lx - 0.02, ytop, hs - 0.024), pts[2], pts[3]], [r] * 6, 14))
        for sx in (-1, 1):
            P["trim"].append(_cylw(f"g{sy}{sx}", 0.012, 0.006, (sx * (lx + 0.012), ybot, 0.0), 20, 0.001))
    for sx in (-1, 1):
        P["metal"].append(pc.tube(f"side{sx}", [(sx * lx, -D / 2 + 0.07, hs - 0.032), (sx * lx, D / 2 - 0.12, hs - 0.032)], [0.008, 0.008], 12))
        P["metal"].append(pc.tube(f"post{sx}", [(sx * lx, D / 2 - 0.12, hs - 0.03), (sx * (lx - 0.01), D / 2 - 0.07, hs + 0.10), (sx * (lx - 0.03), D / 2 - 0.045, H - 0.12)], [0.0095] * 3, 14))
    P["wood"].append(_plate("back", W - 0.05, 0.20, 0.011, 0.40, D / 2 - 0.03, H - 0.20, tilt=12))
    return P


def chair_ladder(W=0.46, D=0.46, H=0.90, seat_h=0.45):
    """Painted ladder-back dining chair: turned round legs, back posts with three curved
    ladder slats, woven paper-cord seat on round rails, double front stretchers."""
    P = {"wood": [], "legs": [], "seat": []}
    fx, fy = W / 2 - 0.022, -D / 2 + 0.022
    bx, by = W / 2 - 0.05, D / 2 - 0.025
    for sx in (-1, 1):
        P["legs"].append(pc.tube(f"fl{sx}", [(sx * fx, fy, 0.0), (sx * fx, fy, 0.10), (sx * fx, fy, seat_h - 0.02), (sx * fx, fy, seat_h + 0.01)], [0.014, 0.017, 0.016, 0.012], 20))
        P["legs"].append(pc.tube(f"bp{sx}", [(sx * bx, by, 0.0), (sx * bx, by, seat_h - 0.02), (sx * bx, by + 0.035, H - 0.03), (sx * bx, by + 0.037, H)], [0.016, 0.017, 0.014, 0.008], 20))
        P["wood"].append(pc.tube(f"rs{sx}", [(sx * fx, fy, seat_h - 0.028), (sx * bx, by, seat_h - 0.028)], [0.011, 0.011], 14))
        for z in (0.14, 0.26):
            P["wood"].append(pc.tube(f"ls{sx}{z}", [(sx * fx, fy, z), (sx * bx, by, z + 0.01)], [0.008, 0.008], 12))
    P["wood"].append(pc.tube("rf", [(-fx, fy - 0.001, seat_h - 0.028), (fx, fy - 0.001, seat_h - 0.028)], [0.011, 0.011], 14))
    P["wood"].append(pc.tube("rb", [(-bx, by + 0.001, seat_h - 0.028), (bx, by + 0.001, seat_h - 0.028)], [0.011, 0.011], 14))
    for z in (0.14, 0.24):
        P["wood"].append(pc.tube(f"sf{z}", [(-fx, fy, z), (fx, fy, z)], [0.008, 0.008], 12))
    for k, zf in enumerate((0.62, 0.72, 0.82)):
        yb = by + 0.035 * (zf - seat_h + 0.02) / (H - 0.03 - seat_h + 0.02)
        P["wood"].append(_plate(f"slat{k}", 2 * bx - 0.008, 0.055, 0.012, 0.40, yb + 0.022, zf - 0.03, tilt=8))
    P["seat"] += _cord_seat("cord", 2 * fx + 0.012, 2 * bx + 0.012, D - 0.03, seat_h - 0.012, 0.024, (fy + by) / 2)
    return P


def bench_plank(W=1.60, D=0.36, H=0.45, top_t=0.04):
    """Dining bench: 40 mm solid-oak plank seat with eased edges on four splayed round legs
    with a long centre stretcher."""
    P = {"wood": [], "legs": []}
    zt = H - top_t
    P["wood"].append(_slab("seat", W, D, top_t, zt, 0.015, bevel=0.004))
    ix, iy = W / 2 - 0.16, D / 2 - 0.08
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"cleat{sx}", (0.06, D - 0.08, 0.03), (sx * ix, 0, zt - 0.015), 0.002))
        for sy in (-1, 1):
            P["legs"].append(_rleg(f"leg{sx}{sy}", (sx * ix, sy * iy, zt - 0.005), (sx * (ix + 0.045), sy * (iy + 0.04), 0.0), 0.02, 0.015))
        P["wood"].append(pc.tube(f"sx{sx}", [(sx * (ix + 0.02), -iy - 0.018, 0.16), (sx * (ix + 0.02), iy + 0.018, 0.16)], [0.010, 0.010], 12))
    P["wood"].append(pc.tube("stretch", [(-ix - 0.02, 0, 0.16), (ix + 0.02, 0, 0.16)], [0.013, 0.013], 14))
    return P


def bench_back(W=1.40, D=0.50, H=0.80, seat_h=0.45):
    """Dining bench with back: solid-oak frame, slatted back leaning 10 degrees, loose seat
    cushion with welted edges."""
    P = {"wood": [], "legs": [], "fabric": []}
    zf = seat_h - 0.11
    lx = W / 2 - 0.025
    for sx in (-1, 1):
        P["legs"].append(_sq_leg(f"fl{sx}", sx * lx, -D / 2 + 0.03, zf + 0.06, 0.04, 0.032))
        bl = pc.box(f"bl{sx}", (0.04, 0.04, H), (0, 0, H / 2), 0.003)
        _rot_x(bl, -8, 0.0, 0.0); bl.location = (sx * lx, D / 2 - 0.09, 0.0); pc.apply_tf(bl)
        P["legs"].append(bl)
        P["wood"].append(pc.box(f"rs{sx}", (0.03, D - 0.10, 0.07), (sx * (lx - 0.002), -0.02, zf), 0.002))
    for y in (-D / 2 + 0.03, D / 2 - 0.10):
        P["wood"].append(pc.box(f"rx{y:.2f}", (2 * lx - 0.05, 0.026, 0.07), (0, y, zf), 0.002))
    P["wood"].append(pc.box("ctr", (0.05, D - 0.14, 0.05), (0, -0.03, zf - 0.005), 0.002))
    for k in range(9):
        y = -D / 2 + 0.07 + k * (D - 0.18) / 8
        P["wood"].append(pc.box(f"deck{k}", (2 * lx - 0.06, 0.03, 0.014), (0, y, zf + 0.042), 0.001))
    c, ws = pc.soft_box("cush", (2 * lx - 0.06, D - 0.12, 0.06), (0, -0.04, zf + 0.08), bevel=0.02, cuts=10, crown=0.008, side=0.004, welts=True)
    P["fabric"] += [c] + ws
    for k in range(7):
        z = seat_h + 0.05 + k * 0.042
        y = D / 2 - 0.09 + math.tan(math.radians(8)) * z - 0.026
        P["wood"].append(pc.box(f"bs{k}", (2 * lx - 0.045, 0.016, 0.03), (0, y, z), 0.001))
    zc = H - 0.03
    P["wood"].append(pc.box("crest", (2 * lx + 0.04, 0.05, 0.026), (0, D / 2 - 0.09 + math.tan(math.radians(8)) * zc - 0.004, zc + 0.013), 0.004, 3))
    return P


# ================================================================ STORAGE
def sideboard_scandi(W=1.80, D=0.45, H=0.78, leg_h=0.20):
    """Sideboard: oak-veneer carcass on a solid-oak leg frame (four round tapered legs), two
    white lacquered doors either side of three oak drawers, handle-less finger-notch fronts."""
    P = {"body": [], "door": [], "drawer": [], "legs": []}
    z0 = leg_h; h = H - leg_h
    _carcass(P, "body", W, D, h, z0)
    dw = (W - 0.04) * 0.30; mw = W - 0.04 - 2 * dw - 0.006
    yf = -D / 2 - 0.0005
    for sx in (-1, 1):
        P["door"].append(_finger_front(f"door{sx}", dw - 0.003, h - 0.024, 0.019, sx * (mw / 2 + 0.003 + dw / 2), yf - 0.019, z0 + 0.012, 0.022, -sx * (dw / 2 - 0.05), top=True))
    for k in range(3):
        hh = (h - 0.024 - 0.006) / 3
        P["drawer"].append(_finger_front(f"dr{k}", mw, hh - 0.003, 0.019, 0, yf - 0.019, z0 + 0.012 + k * (hh + 0.003), 0.02, 0.0, top=True))
    ix, iy = W / 2 - 0.08, D / 2 - 0.07
    P["body"].append(pc.box("frame", (2 * ix + 0.03, 2 * iy + 0.03, 0.03), (0, 0, z0 - 0.0151), 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_rleg(f"leg{sx}{sy}", (sx * ix, sy * iy, z0 - 0.03), (sx * (ix + 0.02), sy * (iy + 0.015), 0.0), 0.02, 0.015))
    return P


def cabinet_highboard(W=1.00, D=0.42, H=1.30, leg_h=0.18):
    """Highboard: oak-veneer cabinet on four round legs, glass-panel doors in slim oak frames
    over two solid lower doors, one glass shelf inside the upper section."""
    P = {"body": [], "door": [], "glass": [], "legs": []}
    z0 = leg_h; h = H - leg_h
    _carcass(P, "body", W, D, h, z0)
    hl = h * 0.42
    P["body"].append(pc.box("mid", (W - 0.038, D - 0.012, 0.018), (0, -0.006, z0 + hl), 0.0))
    P["glass"].append(pc.box("gshelf", (W - 0.04, D - 0.06, 0.006), (0, -0.01, z0 + hl + (h - hl) / 2), 0.0005))
    yf = -D / 2 - 0.0195; dw = (W - 0.006) / 2
    for sx in (-1, 1):
        x = sx * (dw / 2 + 0.0015)
        P["door"].append(_finger_front(f"low{sx}", dw - 0.003, hl - 0.004, 0.019, x, yf, z0 + 0.004, 0.02, -sx * (dw / 2 - 0.04), top=True))
        fr = sbox(-dw / 2 + 0.0015, 0, dw / 2 - 0.0015, h - hl - 0.016).difference(sbox(-dw / 2 + 0.05, 0.05, dw / 2 - 0.05, h - hl - 0.066))
        o = pc.extrude(f"ufr{sx}", fr, 0.022, "XZ", 0.0, bevel=0.0015)
        o.location = (x, yf + 0.011 - 0.0015, z0 + hl + 0.012); pc.apply_tf(o); P["door"].append(o)
        P["glass"].append(pc.box(f"ug{sx}", (dw - 0.10 + 0.012, 0.004, h - hl - 0.116 + 0.012), (x, yf + 0.0095, z0 + hl + 0.012 + (h - hl - 0.016) / 2), 0.0))
    ix, iy = W / 2 - 0.06, D / 2 - 0.06
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_rleg(f"leg{sx}{sy}", (sx * ix, sy * iy, z0), (sx * (ix + 0.015), sy * (iy + 0.012), 0.0), 0.019, 0.014))
    return P


def display_vitrine(W=0.80, D=0.40, H=1.80, leg_h=0.12):
    """Glass vitrine: solid-oak frame (four posts, top and base), clear glass on three sides
    and in the hinged front door, three glass shelves, short legs."""
    P = {"wood": [], "legs": [], "glass": []}
    p = 0.035
    xp, yp = W / 2 - p / 2, D / 2 - p / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(pc.box(f"post{sx}{sy}", (p, p, H - leg_h - 0.04), (sx * xp, sy * yp, leg_h + (H - leg_h - 0.04) / 2 + 0.0), 0.002))
            P["legs"].append(_sq_leg(f"leg{sx}{sy}", sx * xp, sy * yp, leg_h + 0.001, 0.034, 0.026))
    P["wood"].append(pc.box("top", (W + 0.02, D + 0.02, 0.04), (0, 0, H - 0.02), 0.004))
    P["wood"].append(pc.box("base", (W - 0.002, D - 0.002, 0.06), (0, 0, leg_h + 0.031), 0.002))
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"topr{sy}", (W - 2 * p, 0.03, 0.05), (0, sy * yp, H - 0.065), 0.0015))
    gt = 0.005
    for sx in (-1, 1):
        P["glass"].append(pc.box(f"gs{sx}", (gt, D - 2 * p + 0.01, H - leg_h - 0.17), (sx * xp, 0, leg_h + 0.06 + (H - leg_h - 0.17) / 2 + 0.0), 0.0))
    P["glass"].append(pc.box("gb", (W - 2 * p + 0.01, gt, H - leg_h - 0.17), (0, yp, leg_h + 0.06 + (H - leg_h - 0.17) / 2), 0.0))
    hd = H - leg_h - 0.10 - 0.06
    fr = sbox(-W / 2 + p, 0, W / 2 - p, hd).difference(sbox(-W / 2 + p + 0.04, 0.04, W / 2 - p - 0.04, hd - 0.04))
    door = pc.extrude("door", fr, 0.022, "XZ", 0.0, bevel=0.0015)
    door.location = (0, -D / 2 + 0.006, leg_h + 0.062); pc.apply_tf(door); P["wood"].append(door)
    P["glass"].append(pc.box("gd", (W - 2 * p - 0.07, gt, hd - 0.07), (0, -D / 2 + 0.006, leg_h + 0.062 + hd / 2), 0.0))
    P["wood"].append(pc.box("knob", (0.012, 0.02, 0.08), (W / 2 - p - 0.025, -D / 2 - 0.012, leg_h + 0.062 + hd / 2), 0.004))
    for k in range(3):
        z = leg_h + 0.06 + (k + 1) * (H - leg_h - 0.17) / 4
        P["glass"].append(pc.box(f"sh{k}", (W - 2 * p - 0.004, D - 2 * p - 0.004, 0.008), (0, 0, z), 0.0005))
    return P


def plate_rack(W=1.00, H=0.70, D=0.22):
    """Wall-hung oak plate rack: two shaped sides, top shelf, lower shelf with a row of dowels
    holding plates upright, hanging rail. Plates shown for styling. Wall at +Y."""
    P = {"wood": [], "side": [], "ceramic": []}
    t = 0.018
    side = Polygon([(-D / 2, 0), (D / 2, 0), (D / 2, H), (-D / 2 + 0.04, H), (-D / 2, H - 0.06)])
    side = _soft(side, 0.01)
    for sx in (-1, 1):
        o = pc.extrude(f"side{sx}", side, t, "YZ", sx * (W / 2 - t / 2), bevel=0.0015)
        P["side"].append(o)
    P["wood"].append(pc.box("top", (W - 2 * t, D - 0.002, t), (0, 0.0, H - 0.04), 0.001))
    P["wood"].append(pc.box("low", (W - 2 * t, D - 0.002, t), (0, 0.0, 0.03), 0.001))
    P["wood"].append(pc.box("rail", (W - 2 * t, t, 0.07), (0, D / 2 - t / 2, H / 2 + 0.05), 0.001))
    P["wood"].append(pc.box("lip", (W - 2 * t, 0.012, 0.035), (0, -D / 2 + 0.02, 0.03 + t / 2 + 0.0175), 0.001))
    nd = 13
    for k in range(nd):
        x = -W / 2 + t + 0.04 + k * (W - 2 * t - 0.08) / (nd - 1)
        P["wood"].append(_cylw(f"dw{k}", 0.006, 0.16, (x, -0.02, 0.03 + t / 2), 12, 0.0))
        P["wood"].append(_cylw(f"dwb{k}", 0.006, 0.16, (x, 0.07, 0.03 + t / 2), 12, 0.0))
    for k in range(5):
        x = -W / 2 + t + 0.04 + (k * 2 + 1.5) * (W - 2 * t - 0.08) / (nd - 1)
        pl = pc.lathe(f"plate{k}", [(0, 0.0), (0.06, 0.0), (0.10, 0.012), (0.135, 0.02), (0.135, 0.023), (0.10, 0.016), (0.06, 0.006), (0, 0.006)], segs=64, smooth_angle=40)
        pl.rotation_euler = (math.radians(90 - 8), 0, 0); pl.location = (x, 0.03, 0.03 + t / 2 + 0.137); pc.apply_tf(pl)
        P["ceramic"].append(pl)
    for k, (x, r) in enumerate(((-0.25, 0.06), (0.0, 0.05), (0.25, 0.06))):
        P["ceramic"].append(pc.lathe(f"bowl{k}", [(0, H - 0.031), (r * 0.5, H - 0.031), (r, H - 0.031 + r * 0.9), (r - 0.004, H - 0.031 + r * 0.9), (r * 0.5 - 0.004, H - 0.027), (0, H - 0.027)], segs=64))
        P["ceramic"][-1].location = (x, -0.01, 0); pc.apply_tf(P["ceramic"][-1])
    return P


def trolley_serving_oak(W=0.75, D=0.45, H=0.80):
    """Serving trolley: two solid-oak trays with raised rims on four oak legs, two rubber-tyred
    wheels at one end, an oak push bar at the other."""
    P = {"wood": [], "legs": [], "metal": [], "trim": []}
    lx, ly = W / 2 - 0.03, D / 2 - 0.03
    for z in (0.22, H - 0.16):
        P["wood"].append(_slab(f"tray{z:.2f}", W - 0.06, D - 0.02, 0.014, z, 0.02))
        rim = _rr(W - 0.06, D - 0.02, 0.02).difference(_rr(W - 0.084, D - 0.044, 0.008))
        P["wood"].append(_ext(f"rim{z:.2f}", rim, z + 0.0145, z + 0.05, 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            z0 = 0.12 if sx < 0 else 0.03
            P["legs"].append(_cylw(f"leg{sx}{sy}", 0.016, H - 0.10 - z0, (sx * lx, sy * ly, z0), 24, 0.002))
    for sy in (-1, 1):
        w = _cylw(f"tyre{sy}", 0.06, 0.022, (0, 0, -0.011), 48, 0.004)
        w.rotation_euler = (0, math.radians(90), 0); pc.apply_tf(w); w.location = (-lx, sy * (ly + 0.03), 0.06); pc.apply_tf(w)
        P["trim"].append(w)
        hub = _cylw(f"hub{sy}", 0.03, 0.026, (0, 0, -0.013), 32, 0.002)
        hub.rotation_euler = (0, math.radians(90), 0); pc.apply_tf(hub); hub.location = (-lx, sy * (ly + 0.03), 0.06); pc.apply_tf(hub)
        P["wood"].append(hub)
    P["metal"].append(pc.tube("axle", [(-lx, -ly - 0.045, 0.06), (-lx, ly + 0.045, 0.06)], [0.005, 0.005], 12))
    P["metal"].append(pc.box("bracket", (0.034, 2 * ly + 0.02, 0.02), (-lx, 0, 0.11), 0.002))
    P["wood"].append(pc.tube("push", [(lx, -ly, H - 0.10), (lx + 0.01, -ly, H - 0.03), (lx + 0.01, ly, H - 0.03), (lx, ly, H - 0.10)], [0.014] * 4, 20))
    for sy in (-1, 1):
        P["trim"].append(_cylw(f"foot{sy}", 0.016, 0.03, (lx, sy * ly, 0.0), 20, 0.002))
    return P


def console_scandi(W=1.20, D=0.36, H=0.80):
    """Dining console: solid-oak top, slim apron with two handle-less drawers, lower slatted
    shelf, four round tapered legs."""
    P = {"top": [], "body": [], "drawer": [], "legs": []}
    zt = H - 0.025
    P["top"].append(_slab("top", W, D, 0.025, zt, 0.008))
    ix, iy = W / 2 - 0.04, D / 2 - 0.04
    za = zt - 0.12
    P["body"].append(pc.box("box", (2 * ix - 0.03, 2 * iy - 0.012, 0.12 - 0.002), (0, 0.004, za + 0.06), 0.001))
    dw = (2 * ix - 0.04) / 2
    for sx in (-1, 1):
        P["drawer"].append(_finger_front(f"dr{sx}", dw - 0.003, 0.11, 0.018, sx * (dw / 2 + 0.0015), -iy + 0.002 - 0.018, za + 0.004, 0.02, 0.0, top=False))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_rleg(f"leg{sx}{sy}", (sx * ix, sy * iy, zt), (sx * (ix + 0.012), sy * (iy + 0.008), 0.0), 0.021, 0.015))
    for k in range(7):
        y = -iy + 0.04 + k * (2 * iy - 0.08) / 6
        P["body"].append(pc.box(f"sl{k}", (2 * ix - 0.02, 0.028, 0.016), (0, y, 0.18), 0.001))
    for sy in (-1, 1):
        P["body"].append(pc.box(f"sr{sy}", (2 * ix - 0.025, 0.02, 0.03), (0, sy * (iy - 0.002), 0.155), 0.001))
    return P


# ================================================================ LIGHTING
def pendant_opal_oak(Dm=0.40, drop=0.90):
    """Pendant: mouth-blown opal glass globe with a turned solid-oak neck and cap, textile
    cable and white canopy. Ceiling at the top."""
    P = {"glass": [], "wood": [], "metal": [], "trim": [], "bulb": []}
    R = Dm / 2
    zc = R
    prof = [(0.045, 2 * R - 0.02)]
    for a in np.linspace(math.asin(0.045 / R), math.pi, 40):
        prof.append((R * math.sin(a), zc + R * math.cos(a)))
    prof[-1] = (0, 0.0)
    P["glass"].append(pc.lathe("globe", [(0, 0.0)] + prof[::-1][1:], segs=96, smooth_angle=60))
    P["wood"].append(pc.lathe("neck", [(0, 2 * R - 0.025), (0.05, 2 * R - 0.025), (0.052, 2 * R + 0.02), (0.04, 2 * R + 0.07), (0.022, 2 * R + 0.10), (0, 2 * R + 0.10)], segs=64, smooth_angle=50))
    P["bulb"].append(_bulb("bulb", 0, 0, zc, 0.035))
    P["trim"].append(_cable("cable", 2 * R + 0.10, drop - 0.024))
    P["metal"].append(_canopy("canopy", drop, 0.055, 0.025))
    return P


def pendant_cone_white(Dm=0.45, H=0.24, drop=0.90):
    """Pendant: wide spun-aluminium cone shade in matt white (white inside) with a turned
    oak crown, textile cable and canopy. Ceiling at the top."""
    P = {"metal": [], "wood": [], "trim": [], "bulb": []}
    P["metal"].append(_cone_shade("shade", Dm / 2, 0.045, H, 0.0, 0.0015, 128))
    P["wood"].append(pc.lathe("crown", [(0, H - 0.004), (0.047, H - 0.004), (0.047, H + 0.05), (0.03, H + 0.075), (0, H + 0.075)], segs=64, smooth_angle=40))
    P["bulb"].append(_bulb("bulb", 0, 0, H * 0.55, 0.035))
    P["trim"].append(_cable("cable", H + 0.075, drop - 0.024))
    P["metal"].append(_canopy("canopy", drop, 0.055, 0.025))
    return P


def pendant_linear_oak(L=1.20, drop=0.90, w=0.07, h=0.05):
    """Linear pendant over the table: solid-oak bar with an opal diffuser underneath (LED,
    dimmable), two textile cables to slim white canopies. Ceiling at the top."""
    P = {"wood": [], "glass": [], "metal": [], "trim": []}
    P["wood"].append(_ext("bar", _rr(L, w, 0.012), 0.012, 0.012 + h, 0.003))
    P["glass"].append(_ext("diff", _rr(L - 0.04, w - 0.024, 0.006), 0.0, 0.0125, 0.002))
    for sx in (-1, 1):
        x = sx * (L / 2 - 0.12)
        P["trim"].append(_cable(f"c{sx}", 0.012 + h, drop - 0.02, x, 0.0, 0.0018))
        P["metal"].append(_cylw(f"cap{sx}", 0.04, 0.02, (x, 0, drop - 0.02), 48, 0.002))
    return P


def pendant_trio(L=0.90, drop=1.00, Dm=0.20):
    """Cluster pendant: three small opal glass domes on oak cups, hung at staggered drops
    from a white linear canopy. Ceiling at the top."""
    P = {"glass": [], "wood": [], "metal": [], "trim": [], "bulb": []}
    R = Dm / 2
    for k, (x, z0) in enumerate(((-L / 2 + 0.12, 0.10), (0.0, 0.0), (L / 2 - 0.12, 0.16))):
        # opal dome: hemisphere opening downwards (rim at z0, top at z0 + R)
        prof = [(R, z0)] + [(R * math.cos(t), z0 + R * math.sin(t)) for t in np.linspace(0.05, math.pi / 2 - 0.2, 20)]
        top_r = prof[-1][0]
        inner = [(r_ - 0.003, z - 0.002) for r_, z in prof[::-1]]
        o = pc.lathe(f"dome{k}", prof + [(top_r - 0.003, prof[-1][1])] + inner + [(R, z0)], segs=72, smooth_angle=60)
        o.location = (x, 0, 0); pc.apply_tf(o); P["glass"].append(o)
        cz = z0 + R * math.sin(math.pi / 2 - 0.2)
        cup = pc.lathe(f"cup{k}", [(0, cz - 0.01), (top_r + 0.004, cz - 0.01), (top_r + 0.006, cz + 0.02), (0.018, cz + 0.05), (0, cz + 0.05)], segs=48)
        cup.location = (x, 0, 0); pc.apply_tf(cup); P["wood"].append(cup)
        P["bulb"].append(_bulb(f"b{k}", x, 0, z0 + R * 0.5, 0.025))
        P["trim"].append(_cable(f"c{k}", cz + 0.05, drop - 0.025, x, 0.0, 0.0018))
    P["metal"].append(_ext("canopy", _rr(L, 0.08, 0.03), drop - 0.025, drop, 0.003))
    return P


def sconce_oak_opal(W=0.14, H=0.30, proj=0.16):
    """Wall light: solid-oak back plate with an opal glass globe on a short white arm.
    Wall at +Y."""
    P = {"wood": [], "glass": [], "metal": [], "bulb": []}
    bp = pc.extrude("plate", _soft(sbox(-W / 2, 0, W / 2, H), 0.04), 0.022, "XZ", 0.0, bevel=0.002)
    bp.location = (0, 0.011, 0); pc.apply_tf(bp); P["wood"].append(bp)
    zc = H * 0.55
    P["metal"].append(pc.tube("arm", [(0, -0.002, zc), (0, -proj + 0.09, zc)], [0.012, 0.012], 24))
    R = 0.075
    P["glass"].append(pc.sphere("globe", R, (0, -proj + R, zc), 48))
    P["metal"].append(_cylw("coll", 0.026, 0.03, (0, 0, -0.015), 32, 0.002))
    P["metal"][-1].rotation_euler = (math.radians(90), 0, 0); pc.apply_tf(P["metal"][-1])
    P["metal"][-1].location = (0, -proj + 2 * R + 0.012, zc); pc.apply_tf(P["metal"][-1])
    P["bulb"].append(_bulb("bulb", 0, -proj + R, zc, 0.022))
    return P


def lamp_cordless(H=0.28, shade_d=0.17):
    """Cordless table lamp (rechargeable LED, USB-C): white steel dome shade on a slim stem
    and a turned solid-oak base with a touch dimmer."""
    P = {"wood": [], "metal": [], "bulb": []}
    P["wood"].append(pc.lathe("base", [(0, 0), (0.058, 0), (0.06, 0.004), (0.06, 0.032), (0.05, 0.045), (0.012, 0.05), (0, 0.05)], segs=64, smooth_angle=40))
    P["metal"].append(_cylw("stem", 0.007, H - 0.10, (0, 0, 0.049), 20, 0.0))
    R = shade_d / 2; z0 = H - 0.085
    out = [(R, z0)] + [(R * math.cos(t), z0 + 0.085 * math.sin(t)) for t in np.linspace(0.12, math.pi / 2, 20)]
    out[-1] = (0, H)
    inn = [(r_ * 0.985, z - 0.002) for r_, z in out[::-1]][1:]
    P["metal"].append(pc.lathe("shade", out + inn + [(R * 0.985, z0)], segs=72, smooth_angle=60))
    P["bulb"].append(_bulb("led", 0, 0, z0 + 0.02, 0.018))
    return P


# ================================================================ TEXTILES
def roman_blind(W=1.20, H=1.60, lowered=0.95, folds=3):
    """Linen Roman blind shown part-lowered: white headrail, flat drop with soft folds stacked
    at the bottom (each fold a padded tuck), cord-lock. Window head at the top."""
    P = {"fabric": [], "metal": []}
    P["metal"].append(pc.box("rail", (W + 0.01, 0.04, 0.04), (0, 0.0, H - 0.02), 0.003))
    zb = H - 0.04 - lowered
    flat_h = lowered - folds * 0.09
    P["fabric"].append(pc.box("drop", (W, 0.006, flat_h), (0, -0.002, H - 0.04 - flat_h / 2), 0.0015))
    for k in range(folds):
        z = H - 0.04 - flat_h - (k + 0.5) * 0.09
        f = pc.tube(f"fold{k}", [(-W / 2, 0.0, 0.0), (W / 2, 0.0, 0.0)], [0.045, 0.045], 24)
        f.scale = (1, 0.5, 1.0); pc.apply_tf(f)
        f.location = (0, -0.024 - 0.006 * k, z); pc.apply_tf(f)
        P["fabric"].append(f)
    P["metal"].append(pc.box("lock", (0.02, 0.02, 0.05), (W / 2 - 0.03, -0.03, H - 0.05), 0.003))
    P["metal"].append(_cylw("cord", 0.0015, 0.55, (W / 2 - 0.03, -0.03, H - 0.62), 8, 0.0))
    P["metal"].append(pc.sphere("acorn", 0.011, (W / 2 - 0.03, -0.03, H - 0.63), 16, (1, 1, 1.5)))
    return P


def seat_pads(n=2, S=0.40, t=0.035, gap=0.06):
    """Chair seat pads, set of two: 40 x 40 cm (front corners rounded), 35 mm foam, piped
    edge, two fabric ties at the back corners. Shown side by side."""
    P = {"fabric": []}
    for k in range(n):
        x = (k - (n - 1) / 2) * (S + gap)
        c, ws = pc.soft_box(f"pad{k}", (S, S, t), (x, 0, t / 2), bevel=0.012, cuts=10, crown=0.006, side=0.003, welts=True)
        P["fabric"] += [c] + ws
        for sx in (-1, 1):
            P["fabric"].append(pc.tube(f"tie{k}{sx}", [(x + sx * (S / 2 - 0.02), S / 2 - 0.01, t * 0.5), (x + sx * (S / 2 - 0.01), S / 2 + 0.06, 0.006), (x + sx * (S / 2 - 0.03), S / 2 + 0.16, 0.004)], [0.006, 0.006, 0.006], 8))
    return P


def placemats(n=4, W=0.45, D=0.33, t=0.003):
    """Linen placemats with mitred hems, set of four, shown stacked with two folded napkins."""
    P = {"fabric": []}
    for k in range(n):
        P["fabric"].append(pc.box(f"mat{k}", (W, D, t), (0.004 * k, -0.003 * k, t / 2 + k * (t + 0.0004)), 0.001, 2))
    z = n * (t + 0.0004)
    for k in range(2):
        P["fabric"].append(pc.box(f"nap{k}", (0.20 - 0.004 * k, 0.11, 0.008), (0.08 + 0.01 * k, 0.0 - 0.01 * k, z + 0.004 + k * 0.0085), 0.003, 3))
    return P


# ================================================================ DECOR
def bowl_turned(Dm=0.32, H=0.11):
    """Turned solid-oak serving bowl, oiled, with a low foot."""
    R = Dm / 2
    out = [(0, 0.0), (R * 0.28, 0.0), (R * 0.30, 0.008)] + [(R * (0.30 + 0.70 * math.sin(a)), 0.008 + (H - 0.008) * (1 - math.cos(a))) for a in np.linspace(0.1, math.pi / 2, 20)]
    out.append((R - 0.002, H + 0.0015))
    inn = [(R - 0.009, H)] + [((R - 0.009) * (0.08 + 0.92 * math.sin(a)), 0.014 + (H - 0.014) * (1 - math.cos(a))) for a in np.linspace(math.pi / 2, 0.05, 20)] + [(0, 0.014)]
    return {"wood": [pc.lathe("bowl", out + inn, segs=128, smooth_angle=60)]}


def vases_bud():
    """Three stoneware bud vases in matt glaze: tall bottle, round flask, short cylinder."""
    P = {"ceramic": []}
    def vessel(name, prof, x, y):
        out = prof
        neck_r = prof[-1][0]
        inn = [(neck_r - 0.004, prof[-1][1]), (neck_r - 0.004, prof[-1][1] - 0.04), (0, prof[-1][1] - 0.04)]
        o = pc.lathe(name, [(0, 0)] + out + inn, segs=72, smooth_angle=60)
        o.location = (x, y, 0); pc.apply_tf(o); return o
    tall = [(0.035, 0.0)] + [(0.035 + 0.012 * math.sin(math.pi * z / 0.14), z) for z in np.linspace(0.01, 0.14, 10)] + [(0.025, 0.17), (0.011, 0.20), (0.010, 0.25), (0.012, 0.255)]
    P["ceramic"].append(vessel("tall", tall, -0.09, 0.02))
    flask = [(0.03, 0.0)] + [(0.06 * math.sin(a) + 0.002, 0.06 * (1 - math.cos(a))) for a in np.linspace(0.6, math.pi - 0.5, 16)] + [(0.013, 0.13), (0.015, 0.135)]
    P["ceramic"].append(vessel("flask", flask, 0.02, -0.02))
    cyl = [(0.032, 0.0), (0.035, 0.004), (0.035, 0.10), (0.02, 0.112), (0.012, 0.118)]
    P["ceramic"].append(vessel("cyl", cyl, 0.11, 0.03))
    return P


def candle_holders_oak():
    """Three turned solid-oak candle holders of different heights with ivory taper candles."""
    P = {"wood": [], "candle": []}
    for k, (x, y, h) in enumerate(((-0.08, 0.02, 0.10), (0.0, -0.02, 0.16), (0.075, 0.025, 0.07))):
        prof = [(0, 0), (0.035, 0), (0.035, 0.008), (0.02, 0.02), (0.014, h * 0.5), (0.02, h - 0.012), (0.024, h - 0.004), (0.024, h), (0.0115, h), (0.0115, h - 0.02), (0, h - 0.02)]
        o = pc.lathe(f"h{k}", prof, segs=64, smooth_angle=40); o.location = (x, y, 0); pc.apply_tf(o); P["wood"].append(o)
        L = 0.25
        c = pc.lathe(f"c{k}", [(0, h - 0.019), (0.011, h - 0.019), (0.011, h + 0.02), (0.0105, h + L * 0.6), (0.008, h + L - 0.01), (0.004, h + L - 0.002), (0, h + L)], segs=32, smooth_angle=40)
        c.location = (x, y, 0); pc.apply_tf(c); P["candle"].append(c)
    return P


def tableware_set():
    """Stoneware place setting for styling: dinner plate 27 cm, side plate 21 cm and a bowl
    15 cm stacked, with a second dinner plate beside."""
    P = {"ceramic": []}
    def plate(name, R, z0, x=0.0, y=0.0, h=0.022, well=0.55):
        prof = [(0, z0), (R * well, z0), (R * well + 0.01, z0 + 0.004), (R, z0 + h - 0.003), (R, z0 + h), (R - 0.005, z0 + h), (R * well + 0.006, z0 + 0.009), (0, z0 + 0.009)]
        o = pc.lathe(name, prof, segs=96, smooth_angle=40); o.location = (x, y, 0); pc.apply_tf(o); return o
    P["ceramic"].append(plate("dinner", 0.135, 0.0))
    P["ceramic"].append(plate("side", 0.105, 0.0095, h=0.018))
    r = 0.075; z0 = 0.019
    out = [(0, z0), (0.035, z0)] + [(0.035 + (r - 0.035) * math.sin(a), z0 + 0.06 * (1 - math.cos(a))) for a in np.linspace(0.1, math.pi / 2, 14)]
    inn = [((r - 0.004) * math.sin(a) + 0.0, z0 + 0.006 + 0.054 * (1 - math.cos(a))) for a in np.linspace(math.pi / 2, 0.05, 14)] + [(0, z0 + 0.006)]
    P["ceramic"].append(pc.lathe("bowl", out + inn, segs=96, smooth_angle=60))
    P["ceramic"].append(plate("dinner2", 0.135, 0.0, 0.30, 0.0))
    return P


def mirror_round_oak(Dm=0.60, frame=0.045, depth=0.03):
    """Round wall mirror in a solid-oak ring frame with a softened profile. Wall at +Y."""
    P = {"wood": [], "glass": []}
    R = Dm / 2
    ring = Point(0, 0).buffer(R, quad_segs=48).difference(Point(0, 0).buffer(R - frame, quad_segs=48))
    o = pc.extrude("frame", ring, depth, "XZ", 0.0, bevel=0.006)
    o.location = (0, depth / 2, R); pc.apply_tf(o); P["wood"].append(o)
    g = pc.extrude("mirror", Point(0, 0).buffer(R - frame + 0.008, quad_segs=48), 0.004, "XZ", 0.0)
    g.location = (0, depth / 2 + 0.004, R); pc.apply_tf(g); P["glass"].append(g)
    P["wood"].append(pc.box("back", (0.30, 0.006, 0.30), (0, depth - 0.003 + 0.0, R), 0.0))
    return P


def carafe_set():
    """Mouth-blown clear glass water carafe (1 L) with two tumblers."""
    P = {"glass": []}
    t = 0.0025
    out = [(0.045, 0.0)] + [(0.045 + 0.012 * math.sin(math.pi * z / 0.14), z) for z in np.linspace(0.01, 0.14, 10)] + [(0.03, 0.18), (0.022, 0.21), (0.023, 0.24), (0.0245, 0.245)]
    inn = [(r_ - t, z) for r_, z in out[::-1][:-1]] + [(0, 0.006)]
    P["glass"].append(pc.lathe("carafe", [(0, 0)] + out + inn, segs=72, smooth_angle=60))
    for k, (x, y) in enumerate(((0.11, -0.03), (0.17, 0.04))):
        o = pc.lathe(f"tum{k}", [(0, 0), (0.033, 0), (0.036, 0.09), (0.0335, 0.09), (0.0305, 0.006), (0, 0.006)], segs=64, smooth_angle=60)
        o.location = (x, y, 0); pc.apply_tf(o); P["glass"].append(o)
    return P


def board_serving(W=0.50, D=0.20, t=0.022):
    """Solid-oak serving board with a handle and a leather hanging loop through a hole."""
    P = {"wood": [], "leather": []}
    body = _rr(W - 0.12, D, 0.03, -0.06, 0.0)
    handle = sbox(W / 2 - 0.14, -0.02, W / 2 - 0.01, 0.02).buffer(0.0125, quad_segs=10)
    sh = unary_union([body, handle]).difference(Point(W / 2 - 0.03, 0).buffer(0.008, quad_segs=16))
    P["wood"].append(_ext("board", _soft(sh, 0.005), 0.0, t, 0.003))
    loop = pc.tube("loop", [(W / 2 - 0.03, 0, t + 0.002), (W / 2 - 0.012, 0.0, t + 0.004), (W / 2 + 0.03, 0.0, 0.004), (W / 2 + 0.05, 0.0, 0.002)], [0.003] * 4, 8)
    P["leather"].append(loop)
    return P


# ================================================================ ARCHITECTURAL
def wainscot(W=1.20, H=1.10, t=0.012, pitch=0.10):
    """Painted tongue-and-groove (beadboard) wainscot panel with a moulded dado cap rail and a
    skirting board; module 1.2 m wide. Wall at +Y."""
    P = {"panel": [], "trim": []}
    sk = 0.12
    zb, zt = sk, H - 0.05
    n = int(round(W / pitch))
    for k in range(n):
        x = -W / 2 + (k + 0.5) * pitch
        P["panel"].append(pc.box(f"b{k}", (pitch - 0.0035, t, zt - zb), (x, -t / 2 + 0.0, (zb + zt) / 2), 0.0018, 2))
    P["trim"].append(pc.box("skirt", (W, 0.018, sk), (0, -0.009, sk / 2), 0.002))
    P["trim"].append(pc.box("skirt_top", (W, 0.024, 0.012), (0, -0.012 + 0.0, sk - 0.006 + 0.0), 0.004, 3))
    cap = Polygon([(0, 0), (0.045, 0), (0.045, 0.012), (0.03, 0.02), (0.012, 0.045), (0, 0.05)])
    o = pc.extrude("cap", _soft(cap, 0.004), W, "YZ", 0.0, bevel=0.0)
    o.location = (0, -0.045, zt); pc.apply_tf(o)
    co = np.array([v.co[:] for v in o.data.vertices]); co[:, 1] = -co[:, 1] - 0.045 * 0
    P["trim"].append(o)
    P["trim"].append(pc.box("cap_rail", (W, 0.03, 0.022), (0, -0.015, zt - 0.011), 0.002))
    return P


def builtin_banquette(W=2.20, D=0.55, H=0.90, seat_h=0.46):
    """Built-in dining banquette: painted plinth box with two wide oak drawers, oak seat lid,
    loose seat cushion and three loose back cushions against a beadboard back panel. Wall at +Y."""
    P = {"body": [], "drawer": [], "top": [], "fabric": []}
    zb = seat_h - 0.08
    P["body"].append(pc.box("plinth", (W - 0.04, D - 0.08, 0.06), (0, 0.03, 0.03), 0.0))
    P["body"].append(pc.box("box", (W, D - 0.02, zb - 0.06), (0, 0.01, 0.06 + (zb - 0.06) / 2), 0.0015))
    dw = (W - 0.03) / 2
    for sx in (-1, 1):
        P["drawer"].append(_finger_front(f"dr{sx}", dw - 0.003, zb - 0.06 - 0.02, 0.019, sx * (dw / 2 + 0.0015), -D / 2 + 0.02 - 0.019 - 0.0005, 0.07, 0.022, 0.0, top=True))
    P["top"].append(_slab("lid", W, D - 0.02, 0.025, zb, 0.004, 0.0, 0.01))
    yb = D / 2 - 0.02
    for k in range(int(W / 0.1)):
        x = -W / 2 + 0.05 + k * 0.1
        P["body"].append(pc.box(f"bb{k}", (0.0965, 0.012, H - zb - 0.025 - 0.03), (x, yb + 0.006, zb + 0.025 + (H - zb - 0.025 - 0.03) / 2), 0.0018))
    P["top"].append(pc.box("capr", (W + 0.02, 0.05, 0.03), (0, yb, H - 0.015), 0.004, 3))
    c, ws = pc.soft_box("seat", (W - 0.02, D - 0.10, 0.08), (0, -0.04, zb + 0.025 + 0.04), bevel=0.025, cuts=12, crown=0.01, side=0.005, welts=True)
    P["fabric"] += [c] + ws
    bw = (W - 0.06) / 3
    for k in range(3):
        b, wb = pc.soft_box(f"back{k}", (bw, 0.38, 0.10), (0, 0, 0), bevel=0.03, cuts=10, crown=0.012, side=0.006, welts=True)
        for o in [b] + wb:
            o.rotation_euler = (math.radians(90 - 10), 0, 0); o.location = ((k - 1) * (bw + 0.02), yb - 0.06, zb + 0.105 + 0.19); pc.apply_tf(o)
        P["fabric"] += [b] + wb
    return P
