"""Procedural classic-family pieces (batch 20): royal (baroque, rococo, empire, Italian classic),
English classic (Victorian, Georgian, Regency, colonial) and art schools (Art Deco, Art Nouveau,
postmodern, De Stijl). Every function returns {slot: [objects]} in metres, Z up, front -Y (seating:
sitter faces -Y, back at +Y; wall pieces: wall at +Y; ceiling pieces: ceiling at the top).
build_item.py assigns materials and normalises.

Designs are original to this library. They follow period types (cabriole leg, bergere, sleigh bed,
gueridon, partners desk, sabre-leg chair, sunburst mirror) that are common, generic forms made by many
makers; none copies a specific designer's piece. Carving is suggested by modelled outlines, scrolls,
beads and rosettes, not sculpted acanthus: that limit is stated in the batch report."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _sq_leg
from entrance import _turned, _turned_leg, _fluted_column_xs
from warm_living import _soft, _ext, _sector, _pill
from classic_bed import _upright, _bun, _marble_top, _bulb, _crystal, _bail, _ring_pull, _shade_drum, _spider
from classic_living import _pleated, _rot, _move
from boho_bed import _ring_tube


# ================================================================ helpers
def _smooth_path(ctrl, n=28):
    """Catmull-Rom through control points (list of 3D tuples) -> n points."""
    P = np.array(ctrl, float); P = np.vstack([P[0], P, P[-1]])
    out = []
    seg = len(P) - 3
    for i in range(seg):
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        for t in np.linspace(0, 1, max(2, n // seg), endpoint=(i == seg - 1)):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    return [tuple(p) for p in out]


def _cabriole(name, x, y, h, r=0.022, knee=0.035, ox=0.0, oy=-1.0, pad=True):
    """Cabriole leg: knee swells outward (direction ox, oy), ankle tucks in, small pad foot.
    Top of the leg at z = h, foot on the floor."""
    d = np.array([ox, oy], float); d /= np.linalg.norm(d)
    prof = [(0.00, 0.0), (0.18, 0.55), (0.34, 1.0), (0.55, 0.35), (0.78, -0.30), (0.92, -0.25), (0.985, 0.15)]
    ctrl = [(x + d[0] * knee * o, y + d[1] * knee * o, h - t * (h - 0.012)) for t, o in prof]
    pts = _smooth_path(ctrl, 30)
    rad = np.interp(np.linspace(0, 1, len(pts)), [0, 0.3, 0.6, 0.85, 1], [r, r * 1.08, r * 0.62, r * 0.48, r * 0.55])
    out = [pc.tube(name, pts, list(rad), 16)]
    if pad:
        fx, fy = pts[-1][0], pts[-1][1]
        out.append(pc.lathe(name + "_pad", [(0, 0), (r * 0.95, 0), (r * 1.05, 0.006), (r * 0.8, 0.014), (0, 0.016)], 24))
        out[-1].location = (fx + d[0] * 0.004, fy + d[1] * 0.004, 0); pc.apply_tf(out[-1])
    return out


def _sabre(name, x, y, h, r=0.016, sweep=0.10, oy=1.0):
    """Regency sabre leg: smooth concave sweep outwards (oy = +1 back, -1 front)."""
    ctrl = [(x, y, h), (x, y + oy * sweep * 0.25, h * 0.6), (x, y + oy * sweep * 0.7, h * 0.25), (x, y + oy * sweep, 0.006)]
    pts = _smooth_path(ctrl, 20)
    return pc.tube(name, pts, list(np.linspace(r, r * 0.7, len(pts))), 14)


def _wave(x0, x1, z_base, amp_fn, n=80):
    """List of (x, z) along x0..x1 with z = z_base + amp_fn(u), u in -1..1."""
    return [(x, z_base + amp_fn(2 * (x - x0) / (x1 - x0) - 1)) for x in np.linspace(x0, x1, n)]


def _apron(name, W, z_top, depth, dip, t, y, scroll=0.0):
    """Carved serpentine apron seen from the front: straight top, scalloped lower edge with a
    central cartouche drop; optional scroll discs at the ends. Extruded along y (thickness t)."""
    low = _wave(-W / 2, W / 2, z_top - depth, lambda u: -dip * (0.6 * math.cos(math.pi * u) ** 2 + 0.4 * math.exp(-(u / 0.12) ** 2)) + depth * 0.25 * abs(u) ** 6)
    sh = Polygon([(-W / 2, z_top)] + low + [(W / 2, z_top)])
    if scroll:
        sh = unary_union([sh] + [Point(s * (W / 2 - scroll), z_top - depth + 0.002).buffer(scroll, quad_segs=12) for s in (-1, 1)])
    sh = unary_union([sh, Point(0, z_top - depth - dip * 0.9).buffer(dip * 0.45, quad_segs=16)])     # cartouche
    return pc.extrude(name, _soft(sh, 0.004), t, "XZ", y, bevel=min(0.006, t * 0.3))


def _rosette(name, x, y, z, r=0.018, axis="y", n=8):
    """Small carved rosette: petalled disc with a domed boss."""
    pet = Point(0, 0).buffer(r * 0.55, quad_segs=12)
    pet = unary_union([pet] + [Point(r * 0.55 * math.cos(2 * math.pi * k / n), r * 0.55 * math.sin(2 * math.pi * k / n)).buffer(r * 0.42, quad_segs=8) for k in range(n)])
    o = pc.extrude(name, pet, 0.006, "XY", 0.003, bevel=0.0015)
    b = pc.sphere(name + "_b", r * 0.3, (0, 0, 0.006), 16, (1, 1, 0.6))
    for q in (o, b):
        if axis == "y":
            q.rotation_euler = (math.radians(90), 0, 0)
        q.location = (x, y, z); pc.apply_tf(q)
    return [o, b]


def _bead_line(name, pts, r=0.004):
    """Applied bead moulding along a polyline (a thin round tube)."""
    return pc.tube(name, pts, [r] * len(pts), 10)


def _frame_ring(name, outer, inner, t, y, bevel=0.006):
    return pc.extrude(name, _soft(outer.difference(inner), 0.003), t, "XZ", y, bevel=bevel)


def _crest(W, z0, h):
    """Carved crest outline for chair backs, mirrors and bed heads: a raised arched centre whose
    top edge is scalloped like a shell, flanked by two C-scrolls with open eyes."""
    xs = np.linspace(-W / 2, W / 2, 120)
    def top(x):
        u = x / (W / 2)
        base = h * (0.30 + 0.70 * math.cos(math.pi * x / W) ** 3)
        scallop = 0.06 * h * abs(math.sin(7 * math.pi * u)) if abs(u) < 0.45 else 0.0
        return z0 + base - scallop
    sh = Polygon([(-W / 2, z0)] + [(x, top(x)) for x in xs] + [(W / 2, z0)])
    scr = []
    for s in (-1, 1):
        cx, cz, r = s * W * 0.36, z0 + h * 0.30, h * 0.26
        scr.append(Point(cx, cz).buffer(r, quad_segs=16).difference(Point(cx + s * r * 0.2, cz + r * 0.1).buffer(r * 0.42, quad_segs=12)))
    return _soft(unary_union([sh] + scr), 0.003)


def _arm_side(name, x, y_back, y_front, zr, arm_h, t=0.05, w=0.05):
    """Carved show-wood arm seen from the side (y, z): the arm rail rises from the back, runs
    level, ends in a scroll over the front, and its support sweeps back down into the seat rail.
    Built as one flat band (width w) extruded across x (thickness t) with rounded edges."""
    rail = _smooth_path([(y_back, arm_h - 0.06, 0), (y_back - 0.10, arm_h, 0), (y_front + 0.10, arm_h - 0.005, 0), (y_front + 0.035, arm_h - 0.03, 0)], 30)
    sup = _smooth_path([(y_front + 0.06, arm_h - 0.03, 0), (y_front + 0.10, arm_h - 0.12, 0), (y_front + 0.085, (arm_h + zr) / 2, 0), (y_front + 0.06, zr - 0.01, 0)], 24)
    band = unary_union([LineString([(p[0], p[1]) for p in rail]).buffer(w / 2, cap_style=1),
                        LineString([(p[0], p[1]) for p in sup]).buffer(w * 0.42, cap_style=1),
                        Point(y_front + 0.035, arm_h - 0.035).buffer(w * 0.62, quad_segs=16)])
    band = band.difference(Point(y_front + 0.03, arm_h - 0.035).buffer(w * 0.18, quad_segs=12))       # scroll eye
    o = pc.extrude(name, _soft(band, 0.004).simplify(0.0008), t, "YZ", 0.0, bevel=0.006)
    o.location = (x, 0, 0); pc.apply_tf(o)
    return o


# ================================================================ ROYAL
def armchair_royal(W=0.68, D=0.70, H=1.02, seat_h=0.46, arm_h=0.66, oval=True):
    """Royal armchair (fauteuil type): carved frame with a serpentine seat rail and central
    cartouche, cabriole legs with knee rosettes, padded arms on scrolled supports, upholstered
    oval (or arched) back in a carved moulded frame with a crest."""
    P = {"frame": [], "fabric": [], "cushion": []}
    yf, yb = -D / 2, D / 2
    zr = seat_h - 0.10                                                     # seat rail top
    leg_h = zr - 0.07
    P["frame"].append(_apron("rail_f", W - 0.02, zr, 0.07, 0.03, 0.03, yf + 0.04))
    for s in (-1, 1):
        sr = _apron(f"rail_s{s}", D - 0.10, zr, 0.06, 0.018, 0.028, 0.0)
        sr.rotation_euler = (0, 0, math.radians(90)); sr.location = (s * (W / 2 - 0.025), -0.01, 0); pc.apply_tf(sr); P["frame"].append(sr)
    P["frame"].append(pc.box("rail_b", (W - 0.10, 0.028, 0.06), (0, yb - 0.06, zr - 0.03), 0.004, 2))
    for sx in (-1, 1):
        P["frame"] += _cabriole(f"legf{sx}", sx * (W / 2 - 0.045), yf + 0.05, leg_h + 0.06, 0.024, 0.03, sx * 0.6, -1.0)
        P["frame"] += _rosette(f"knee{sx}", sx * (W / 2 - 0.045), yf + 0.022, zr - 0.035, 0.016)
        P["frame"] += _cabriole(f"legb{sx}", sx * (W / 2 - 0.05), yb - 0.07, leg_h + 0.06, 0.022, 0.02, sx * 0.3, 1.0, pad=True)
    c, ws = pc.soft_box("seat", (W - 0.06, D - 0.10, 0.11), (0, -0.03, zr + 0.05), 0.03, 10, 0.02, 0.008, welts=True)
    P["cushion"] += [c] + ws
    # back frame
    bz0, bz1 = zr + 0.06, H - 0.05
    bw = W - 0.10; bh = bz1 - bz0; cz = bz0 + bh / 2
    if oval:
        outer = affinity.scale(Point(0, cz).buffer(1, quad_segs=48), bw / 2, bh / 2, origin=(0, cz))
    else:
        outer = unary_union([sbox(-bw / 2, bz0, bw / 2, bz1 - bw / 2), Point(0, bz1 - bw / 2).buffer(bw / 2, quad_segs=32)])
    inner = outer.buffer(-0.035)
    fr = _frame_ring("back_fr", outer, inner.buffer(-0.01), 0.05, 0.0)
    pad = pc.extrude("back_pad", inner.buffer(0.004).simplify(0.001), 0.06, "XZ", 0.0, bevel=0.02)
    cr = pc.extrude("crest", _crest(0.22, 0.0, 0.08), 0.035, "XZ", 0.0, bevel=0.004)
    cr.location = (0, 0, bz1 - 0.035); pc.apply_tf(cr)
    ros = _rosette("back_ros", 0, -0.022, bz0 + 0.02, 0.014)
    grp = [fr, pad, cr] + ros
    _rot(grp, "x", -10, (0, 0, bz0)); _move(grp, (0, yb - 0.07, 0))
    P["frame"] += [fr, cr] + ros; P["fabric"].append(pad)
    for s in (-1, 1):                                                      # arms
        x = s * (W / 2 - 0.035)
        P["frame"].append(_arm_side(f"arm{s}", x, yb - 0.09, yf + 0.02, zr, arm_h))
        P["fabric"].append(pc.soft_box(f"armpad{s}", (0.06, 0.24, 0.035), (x, yb - 0.32, arm_h + 0.036), 0.014, 4, 0.008, 0.002, welts=False)[0])
    return P


def sofa_royal(W=2.10, D=0.82, H=1.05, seat_h=0.46, arm_h=0.66):
    """Royal canape: long carved serpentine crest rail with a central shell, upholstered back,
    padded arms on scrolled supports, serpentine seat rail with three cartouches and six cabriole
    legs with knee rosettes, loose seat cushion."""
    P = {"frame": [], "fabric": [], "cushion": []}
    yf, yb = -D / 2, D / 2
    zr = seat_h - 0.10; leg_h = zr - 0.07
    P["frame"].append(_apron("rail_f", W - 0.02, zr, 0.07, 0.035, 0.03, yf + 0.04, scroll=0.025))
    for s in (-1, 1):
        sr = _apron(f"rail_s{s}", D - 0.10, zr, 0.06, 0.018, 0.028, 0.0)
        sr.rotation_euler = (0, 0, math.radians(90)); sr.location = (s * (W / 2 - 0.025), -0.01, 0); pc.apply_tf(sr); P["frame"].append(sr)
    P["frame"].append(pc.box("rail_b", (W - 0.10, 0.028, 0.06), (0, yb - 0.06, zr - 0.03), 0.004, 2))
    for k, x in enumerate((-(W / 2 - 0.05), 0.0, W / 2 - 0.05)):
        sx = 0 if k == 1 else (1 if x > 0 else -1)
        P["frame"] += _cabriole(f"legf{k}", x, yf + 0.05, leg_h + 0.06, 0.025, 0.03, sx * 0.6, -1.0)
        P["frame"] += _rosette(f"knee{k}", x, yf + 0.022, zr - 0.035, 0.016)
        P["frame"] += _cabriole(f"legb{k}", x * 0.98, yb - 0.07, leg_h + 0.06, 0.022, 0.02, sx * 0.3, 1.0)
    c, ws = pc.soft_box("seat", (W - 0.12, D - 0.12, 0.12), (0, -0.03, zr + 0.055), 0.035, 14, 0.022, 0.008, welts=True)
    P["cushion"] += [c] + ws
    bz0 = zr + 0.06
    xs = np.linspace(-(W / 2 - 0.05), W / 2 - 0.05, 90)
    ztop = lambda x: H - 0.12 + 0.07 * math.cos(math.pi * x / (W - 0.1)) ** 2 + 0.05 * math.exp(-(x / 0.12) ** 2)
    outer = Polygon([(xs[0], bz0)] + [(x, ztop(x)) for x in xs] + [(xs[-1], bz0)])
    fr = _frame_ring("back_fr", outer, outer.buffer(-0.045), 0.05, 0.0)
    pad = pc.extrude("back_pad", outer.buffer(-0.031), 0.08, "XZ", 0.0, bevel=0.035)
    cr = pc.extrude("crest", _crest(0.30, 0.0, 0.10), 0.035, "XZ", 0.0, bevel=0.004)
    cr.location = (0, 0, ztop(0) - 0.05); pc.apply_tf(cr)
    grp = [fr, pad, cr]
    _rot(grp, "x", -9, (0, 0, bz0)); _move(grp, (0, yb - 0.07, 0))
    P["frame"] += [fr, cr]; P["fabric"].append(pad)
    for s in (-1, 1):
        x = s * (W / 2 - 0.035)
        P["frame"].append(_arm_side(f"arm{s}", x, yb - 0.09, yf + 0.02, zr, arm_h))
        P["fabric"].append(pc.soft_box(f"armpad{s}", (0.06, 0.26, 0.035), (x, yb - 0.33, arm_h + 0.036), 0.014, 4, 0.008, 0.002, welts=False)[0])
    return P


def console_gilt(W=1.30, D=0.45, H=0.86, top_t=0.03):
    """Gilded console: marble top on a carved serpentine apron with a central shell cartouche
    and end scrolls, four cabriole legs joined by a curved X-stretcher with a turned urn finial."""
    P = {"top": [], "frame": []}
    zt = H - top_t; ap = 0.13
    P["top"] += _marble_top("top", W, D, zt, top_t, 0.008)
    P["frame"].append(_apron("apron_f", W - 0.06, zt, ap, 0.05, 0.035, -D / 2 + 0.045, scroll=0.03))
    for s in (-1, 1):
        sa = _apron(f"apron_s{s}", D - 0.10, zt, ap * 0.8, 0.025, 0.03, 0.0)
        sa.rotation_euler = (0, 0, math.radians(90)); sa.location = (s * (W / 2 - 0.045), 0.0, 0); pc.apply_tf(sa); P["frame"].append(sa)
    P["frame"].append(pc.box("apron_b", (W - 0.10, 0.025, ap * 0.7), (0, D / 2 - 0.05, zt - ap * 0.35), 0.003, 2))
    P["frame"] += _rosette("shell", 0, -D / 2 + 0.02, zt - ap * 0.62, 0.028, n=10)
    lp = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.07), sy * (D / 2 - 0.07)
            P["frame"] += _cabriole(f"leg{sx}{sy}", x, y, zt - 0.01, 0.03, 0.045, sx * 0.7, sy * 0.7)
            lp.append((x, y))
    zs = 0.14
    for (xa, ya), (xb, yb_) in ((lp[0], lp[3]), (lp[1], lp[2])):
        mid = (0, 0, zs + 0.03)
        P["frame"].append(pc.tube(f"str{xa:.2f}{ya:.2f}", _smooth_path([(xa * 0.93, ya * 0.85, zs), (xa * 0.5, ya * 0.5, zs + 0.025), mid, (xb * 0.5, yb_ * 0.5, zs + 0.025), (xb * 0.93, yb_ * 0.85, zs)], 30), [0.014] * 30, 12))
    P["frame"].append(_turned("urn", [(0, zs + 0.02), (0.035, zs + 0.02), (0.04, zs + 0.04), (0.03, zs + 0.06), (0.042, zs + 0.09), (0.03, zs + 0.12), (0.012, zs + 0.13), (0.016, zs + 0.145), (0, zs + 0.16)], 0, 0, 32))
    return P


def mirror_crested(W=1.10, H=1.40, f=0.09, t=0.06):
    """Gilded overmantel mirror: deep moulded frame (three stepped rings with a bead), carved crest
    with a shell fan and C-scrolls, corner rosettes. Wall at +Y."""
    P = {"frame": [], "glass": []}
    hb = H - 0.18                                                          # body height below the crest
    out = sbox(-W / 2, 0, W / 2, hb); inn = sbox(-W / 2 + f, f, W / 2 - f, hb - f)
    P["frame"].append(_frame_ring("fr_back", out, inn, 0.035, -0.0175, 0.004))                  # wall at y = 0
    P["frame"].append(_frame_ring("fr_mid", out.buffer(-0.015), inn.buffer(0.022), 0.025, -0.0475, 0.008))
    P["frame"].append(_frame_ring("fr_lip", inn.buffer(0.022), inn, 0.017, -0.0435, 0.004))
    bead = list(inn.buffer(0.036, join_style=2).exterior.coords)
    dense = []
    for a_, b_ in zip(bead[:-1], bead[1:]):
        for u in np.linspace(0, 1, 12, endpoint=False): dense.append((a_[0] + (b_[0] - a_[0]) * u, -0.0625, a_[1] + (b_[1] - a_[1]) * u))
    dense.append(dense[0])
    P["frame"].append(pc.tube("bead", dense, [0.0045] * len(dense), 10, cap=False))
    cr = pc.extrude("crest", _crest(W * 0.55, 0.0, 0.22), 0.03, "XZ", 0.0, bevel=0.006)
    cr.location = (0, -0.02, hb - 0.004); pc.apply_tf(cr); P["frame"].append(cr)
    for sx in (-1, 1):
        for zc in (f / 2, hb - f / 2):
            P["frame"] += _rosette(f"ros{sx}{zc:.2f}", sx * (W / 2 - f / 2), -0.060, zc, 0.022)
    P["glass"].append(pc.extrude("glass", inn, 0.006, "XZ", -0.027, bevel=0.0))
    P["frame"].append(pc.extrude("backboard", inn, 0.004, "XZ", -0.002, bevel=0.0))
    return P


def chandelier_crystal(D=0.90, H=0.95, drop=0.40, arms=8, tiers=2):
    """Crystal chandelier: turned gilt baluster column, two tiers of S-scroll arms with candle cups
    and candle bulbs, festoons of crystal beads between the arms, pendant drops, crowning ring and
    ceiling canopy with chain. Ceiling at the top."""
    P = {"metal": [], "crystal": [], "bulb": []}
    Ht = H + drop
    P["metal"].append(_turned("canopy", [(0, Ht - 0.04), (0.08, Ht - 0.04), (0.09, Ht - 0.025), (0.06, Ht - 0.005), (0, Ht)], 0, 0, 48))
    for k in range(int(drop / 0.035)):                                     # chain links
        z = Ht - 0.05 - k * 0.035
        lk = _ring_tube(f"ch{k}", 0.012, 0.0, 0.003, n=16)
        lk.rotation_euler = (math.radians(90), 0, math.radians(90 * (k % 2))); lk.location = (0, 0, z); pc.apply_tf(lk); P["metal"].append(lk)
    z0 = 0.0
    col = [(0, z0), (0.03, z0), (0.045, z0 + 0.03), (0.02, z0 + 0.06), (0.05, z0 + 0.16), (0.07, z0 + 0.24), (0.05, z0 + 0.32), (0.02, z0 + 0.36),
           (0.035, z0 + 0.46), (0.06, z0 + 0.52), (0.03, z0 + 0.60), (0.015, z0 + 0.70), (0.03, z0 + 0.80), (0.012, z0 + H - 0.02), (0.02, H), (0, H)]
    P["metal"].append(_turned("column", col, 0, 0, 48))
    for t in range(tiers):
        R = (D / 2 - 0.05) * (1.0 if t == 0 else 0.62); zt = 0.24 + t * 0.30; n = arms if t == 0 else arms // 2
        P["metal"].append(_ring_tube(f"hub{t}", 0.07, zt, 0.012, n=48))
        cups = []
        for k in range(n):
            a = 2 * math.pi * k / n + (math.pi / n if t else 0)
            c, s_ = math.cos(a), math.sin(a)
            path = _smooth_path([(0.06 * c, 0.06 * s_, zt), (R * 0.35 * c, R * 0.35 * s_, zt - 0.08), (R * 0.75 * c, R * 0.75 * s_, zt - 0.06), (R * c, R * s_, zt + 0.04), (R * c, R * s_, zt + 0.07)], 24)
            P["metal"].append(pc.tube(f"arm{t}{k}", path, [0.009] * len(path), 10))
            cx, cy, cz = R * c, R * s_, zt + 0.07
            P["metal"].append(_turned(f"cup{t}{k}", [(0, cz), (0.014, cz), (0.035, cz + 0.02), (0.038, cz + 0.024), (0.016, cz + 0.026), (0.016, cz + 0.06), (0, cz + 0.06)], cx, cy, 24))
            P["bulb"].append(_bulb(f"bulb{t}{k}", cx, cy, cz + 0.06, 1.0, candle=True))
            P["crystal"].append(_crystal(f"drop{t}{k}", R * 0.75 * c, R * 0.75 * s_, zt - 0.07, 0.10, 0.032))
            cups.append((cx, cy, cz + 0.02))
        for k in range(n):                                                 # bead festoons between cups
            (xa, ya, za), (xb, yb_, zb) = cups[k], cups[(k + 1) % n]
            for j in range(1, 8):
                u = j / 8; sag = 0.07 * math.sin(math.pi * u)
                P["crystal"].append(pc.sphere(f"bead{t}{k}{j}", 0.011, (xa + (xb - xa) * u, ya + (yb_ - ya) * u, za + (zb - za) * u - sag), 8))
    P["metal"].append(_ring_tube("crown", 0.16, H - 0.10, 0.008, n=64))
    for k in range(12):
        a = 2 * math.pi * k / 12
        P["crystal"].append(_crystal(f"crown{k}", 0.16 * math.cos(a), 0.16 * math.sin(a), H - 0.11, 0.075, 0.024))
    P["crystal"].append(_crystal("finial", 0, 0, 0.0, 0.13, 0.055))
    return P


def commode_bombe(W=1.10, D=0.52, H=0.86, top_t=0.03, foot=0.12):
    """Bombe commode: serpentine front and swelling sides (painted), two drawers with gilt bail
    handles and escutcheons, carved apron, short cabriole feet with gilt sabots, shaped marble top."""
    P = {"body": [], "drawer": [], "handle": [], "top": [], "frame": []}
    zt = H - top_t
    def plan(w, d, amp=0.035):
        xs = np.linspace(-w / 2, w / 2, 60)
        front = [(x, -d / 2 - amp * math.cos(math.pi * x / w) ** 2 + amp * 0.5 * math.cos(3 * math.pi * x / w) ** 2 * 0) for x in xs]
        return Polygon(front + [(w / 2, d / 2), (-w / 2, d / 2)])
    def bombe(o, zb, zt_, k=0.05):
        co = np.array([v.co[:] for v in o.data.vertices])
        u = np.clip((co[:, 2] - zb) / (zt_ - zb), 0, 1)
        f = 1 + k * np.sin(math.pi * u ** 0.8) - 0.02
        co[:, 0] *= f; co[:, 1] = np.where(co[:, 1] < 0, co[:, 1] * f, co[:, 1])
        o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    z0 = foot + 0.06
    w, d = W - 0.06, D - 0.06
    body = _ext("case", plan(w, d), foot, zt, 0.006); bombe(body, foot, zt); P["body"].append(body)
    def fy(x, z, pw=w, off=0.0):                                          # front y of a bombe'd plan at (x, z)
        u = min(max((z - foot) / (zt - foot), 0), 1); f = 1 + 0.05 * math.sin(math.pi * u ** 0.8) - 0.02
        return (-d / 2 - 0.035 * math.cos(math.pi * (x / f) / pw) ** 2 + off) * f
    dw = W - 0.12
    ring = plan(dw, d).difference(plan(dw, d).buffer(-0.018)).intersection(sbox(-W, -D, W, -d / 2 + 0.03))
    ring = affinity.translate(ring, 0, -0.007)
    rows = [(z0, z0 + (zt - z0) * 0.5 - 0.003), (z0 + (zt - z0) * 0.5 + 0.003, zt - 0.03)]
    for k, (za, zb) in enumerate(rows):
        dr = _ext(f"dr{k}", ring, za, zb, 0.004); bombe(dr, foot, zt); P["drawer"].append(dr)
        zc = (za + zb) / 2
        for s in (-1, 1):
            x = s * W * 0.28
            P["handle"] += _bail(f"bail{k}{s}", x, fy(x, zc, dw, -0.007) - 0.002, zc - 0.012, 0.09)
        P["handle"] += _rosette(f"esc{k}", 0, fy(0, zc, dw, -0.007) - 0.001, zc + 0.02, 0.016)
    ap = _apron("apron", w - 0.04, z0, 0.06, 0.03, 0.03, 0.0)
    ap.location = (0, fy(0, z0) + 0.012, 0); pc.apply_tf(ap); P["frame"].append(ap)
    tp = _ext("top", _soft(plan(W, D, 0.045), 0.02), zt, H, 0.008); P["top"].append(tp)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"] += _cabriole(f"foot{sx}{sy}", sx * (W / 2 - 0.06), sy * (D / 2 - 0.07), foot + 0.04, 0.03, 0.02, sx * 0.7, sy * 0.7, pad=False)
            P["frame"].append(pc.lathe(f"sabot{sx}{sy}", [(0, 0), (0.022, 0), (0.024, 0.01), (0.018, 0.03), (0, 0.03)], 24))
            P["frame"][-1].location = (sx * (W / 2 - 0.06) + sx * 0.012, sy * (D / 2 - 0.07) + sy * 0.012, 0); pc.apply_tf(P["frame"][-1])
    return P


def bed_sleigh(mw=1.60, ml=2.00, head_h=1.15, foot_h=0.85, rail_h=0.34, mat_h=0.24, gilt=True):
    """Empire sleigh bed: head and foot boards that scroll outward, deep side rails with gilt
    rosette mounts and a laurel-like bead, plinth feet, mattress with a tailored cover and duvet."""
    P = {"wood": [], "metal": [], "bedding": []}
    W, L = mw + 0.12, ml + 0.22
    def board(name, h, x0, out):
        # profile in (y, z): solid board with the top scrolling outward (away from the mattress)
        sh = unary_union([sbox(-0.045, 0.06, 0.045, h - 0.11), Point(out * 0.045, h - 0.11).buffer(0.10, quad_segs=24).difference(Point(out * 0.07, h - 0.11).buffer(0.035, quad_segs=16))])
        sh = sh.intersection(sbox(-0.2, 0.0, 0.2, h))
        o = pc.extrude(name, _soft(sh, 0.006), W, "YZ", 0.0, bevel=0.008)
        o.location = (0, x0, 0); pc.apply_tf(o); return o
    yb, yf = L / 2 - 0.05, -L / 2 + 0.05
    P["wood"].append(board("head", head_h, yb, 1))
    P["wood"].append(board("foot", foot_h, yf, -1))
    for s in (-1, 1):
        P["wood"].append(pc.box(f"rail{s}", (0.05, L - 0.12, 0.22), (s * (W / 2 - 0.025), 0, rail_h - 0.11 + 0.06), 0.008, 3))
        for y in np.linspace(-L / 2 + 0.35, L / 2 - 0.35, 3):
            r = _rosette(f"mount{s}{y:.2f}", 0, 0, 0, 0.024)
            for o in r:
                o.rotation_euler = (0, 0, math.radians(90 * s)); o.location = (s * (W / 2 + 0.0005), y, rail_h - 0.05); pc.apply_tf(o)
            P["metal"] += r
    for sy, yy in ((1, yb), (-1, yf)):
        for s in (-1, 1):
            P["wood"].append(pc.box(f"plinth{s}{sy}", (0.12, 0.16, 0.06), (s * (W / 2 - 0.06), yy, 0.03), 0.006, 2))
        r = _rosette(f"star{sy}", 0, 0, 0, 0.04, n=10)
        for o in r:
            o.location = (0, yy - 0.046, head_h * 0.78 if sy > 0 else foot_h * 0.55); pc.apply_tf(o)
        P["metal"] += r
    P["wood"].append(pc.box("deck", (mw + 0.02, ml + 0.02, 0.03), (0, 0, rail_h - 0.02), 0.002))
    zm = rail_h - 0.005
    c, ws = pc.soft_box("mattress", (mw, ml, mat_h), (0, 0, zm + mat_h / 2), 0.03, 12, 0.012, 0.006, welts=True)
    P["bedding"] += [c] + ws
    duv = pc.soft_box("duvet", (mw + 0.08, ml * 0.72, 0.07), (0, -ml * 0.13, zm + mat_h + 0.03), 0.03, 12, 0.02, 0.01, welts=False)[0]
    P["bedding"].append(duv)
    for s in (-1, 1):
        P["bedding"].append(pc.soft_box(f"pillow{s}", (mw / 2 - 0.08, 0.45, 0.15), (s * mw / 4, ml / 2 - 0.30, zm + mat_h + 0.07), 0.06, 10, 0.05, 0.02, welts=False)[0])
    return P


def gueridon(Dm=0.60, H=0.74, top_t=0.03):
    """Empire gueridon: round marble top on a gilt-banded apron, turned column with gilt capital
    and astragal, triangular plinth on three gilt paw-like ball feet."""
    P = {"top": [], "wood": [], "metal": []}
    zt = H - top_t; R = Dm / 2
    P["top"].append(pc.lathe("top", [(0, zt), (R, zt), (R + 0.004, zt + 0.008), (R, zt + top_t - 0.006), (R - 0.006, zt + top_t), (0, zt + top_t)], 96))
    P["wood"].append(pc.lathe("apron", [(0, zt - 0.07), (R - 0.03, zt - 0.07), (R - 0.03, zt), (0, zt)], 96))
    P["metal"].append(_ring_tube("band", R - 0.029, zt - 0.035, 0.006, n=96))
    cz0 = 0.14
    P["wood"].append(_turned("column", [(0, cz0), (0.06, cz0), (0.065, cz0 + 0.02), (0.05, cz0 + 0.04), (0.045, cz0 + 0.30), (0.04, zt - 0.16), (0.038, zt - 0.10), (0, zt - 0.10)], 0, 0, 48))
    P["metal"].append(_turned("capital", [(0, zt - 0.10), (0.05, zt - 0.10), (0.07, zt - 0.08), (0.09, zt - 0.072), (0.09, zt - 0.07), (0, zt - 0.07)], 0, 0, 48))
    P["metal"].append(_ring_tube("astragal", 0.047, cz0 + 0.05, 0.008, n=48))
    tri = Polygon([(0.24 * math.cos(a), 0.24 * math.sin(a)) for a in np.radians([90, 210, 330])])
    tri = _soft(tri.buffer(-0.03).buffer(0.03), 0.02)
    tri = tri.difference(unary_union([Point(0.30 * math.cos(a), 0.30 * math.sin(a)).buffer(0.12, quad_segs=24) for a in np.radians([30, 150, 270])]))
    P["wood"].append(_ext("plinth", _soft(tri, 0.01), 0.07, cz0, 0.008))
    for k, a in enumerate(np.radians([90, 210, 330])):
        x, y = 0.2 * math.cos(a), 0.2 * math.sin(a)
        P["metal"].append(pc.sphere(f"foot{k}", 0.045, (x, y, 0.045), 24, (1, 1, 0.78)))
        P["metal"].append(pc.cyl(f"neck{k}", 0.03, 0.04, (x, y, 0.06), 24, 0.002))
    return P


def table_pedestal_marble(W=2.40, D=1.10, H=0.76, top_t=0.04):
    """Italian classic dining table: thick marble top with a moulded edge on two carved pedestal
    bases (turned baluster on a stepped plinth with four scroll feet), joined by a moulded beam."""
    P = {"top": [], "wood": [], "metal": []}
    zt = H - top_t
    P["top"].append(pc.box("top", (W, D, top_t * 0.6), (0, 0, zt + top_t * 0.3), 0.012, 4))
    P["top"].append(pc.box("top_u", (W - 0.02, D - 0.02, top_t * 0.45), (0, 0, zt + top_t * 0.6 + top_t * 0.2), 0.01, 4))
    for s in (-1, 1):
        x = s * (W / 2 - 0.45)
        P["wood"].append(_turned(f"bal{s}", [(0, 0.12), (0.16, 0.12), (0.16, 0.16), (0.12, 0.19), (0.10, 0.22), (0.14, 0.33), (0.15, 0.40), (0.11, 0.50), (0.075, 0.58), (0.09, 0.62), (0.075, 0.65), (0.14, zt - 0.05), (0.16, zt - 0.03), (0.16, zt), (0, zt)], x, 0, 64))
        P["metal"].append(_ring_tube(f"ring{s}", 0.085, 0.615, 0.01, n=64)); P["metal"][-1].location = (x, 0, 0); pc.apply_tf(P["metal"][-1])
        P["wood"].append(pc.box(f"plinth{s}", (0.46, 0.46, 0.06), (x, 0, 0.09), 0.01, 3))
        for k in range(4):
            a = math.pi / 4 + k * math.pi / 2
            ft = _smooth_path([(x + 0.12 * math.cos(a), 0.12 * math.sin(a), 0.10), (x + 0.30 * math.cos(a), 0.30 * math.sin(a), 0.07), (x + 0.38 * math.cos(a), 0.38 * math.sin(a), 0.03), (x + 0.36 * math.cos(a), 0.36 * math.sin(a), 0.032)], 18)
            P["wood"].append(pc.tube(f"foot{s}{k}", ft, list(np.linspace(0.045, 0.03, len(ft))), 14))
            P["wood"].append(pc.sphere(f"toe{s}{k}", 0.034, (x + 0.36 * math.cos(a), 0.36 * math.sin(a), 0.034), 16, (1, 1, 1)))
    P["wood"].append(pc.box("beam", (W - 1.0, 0.10, 0.08), (0, 0, 0.16), 0.01, 3))
    return P


def chair_dining_royal(W=0.52, D=0.58, H=1.12, seat_h=0.48):
    """Royal dining chair: high upholstered back in a carved frame with a crest, serpentine seat
    rail with a cartouche, cabriole front legs with knee rosettes, raked back legs."""
    P = {"frame": [], "fabric": [], "cushion": []}
    yf, yb = -D / 2, D / 2
    zr = seat_h - 0.08; leg_h = zr - 0.06
    P["frame"].append(_apron("rail_f", W - 0.02, zr, 0.06, 0.025, 0.028, yf + 0.04))
    for s in (-1, 1):
        sr = pc.box(f"rail_s{s}", (0.026, D - 0.10, 0.06), (s * (W / 2 - 0.03), -0.01, zr - 0.03), 0.004, 2); P["frame"].append(sr)
        P["frame"] += _cabriole(f"legf{s}", s * (W / 2 - 0.04), yf + 0.05, leg_h + 0.06, 0.022, 0.025, s * 0.6, -1.0)
        P["frame"] += _rosette(f"knee{s}", s * (W / 2 - 0.04), yf + 0.025, zr - 0.03, 0.013)
        bl = _smooth_path([(s * (W / 2 - 0.04), yb - 0.06, zr), (s * (W / 2 - 0.04), yb - 0.03, zr * 0.5), (s * (W / 2 - 0.04), yb + 0.02, 0.008)], 12)
        P["frame"].append(pc.tube(f"legb{s}", bl, list(np.linspace(0.02, 0.015, len(bl))), 12))
    P["frame"].append(pc.box("rail_b", (W - 0.08, 0.026, 0.06), (0, yb - 0.06, zr - 0.03), 0.004, 2))
    c, ws = pc.soft_box("seat", (W - 0.04, D - 0.06, 0.08), (0, -0.01, zr + 0.035), 0.025, 8, 0.02, 0.006, welts=True)
    P["cushion"] += [c] + ws
    bz0, bz1 = zr + 0.10, H - 0.06; bw = W - 0.08
    outer = unary_union([sbox(-bw / 2, bz0, bw / 2, bz1 - 0.08), affinity.scale(Point(0, bz1 - 0.08).buffer(1, quad_segs=32), bw / 2, 0.08, origin=(0, bz1 - 0.08))])
    fr = _frame_ring("back_fr", outer, outer.buffer(-0.032), 0.036, 0.0)
    pad = pc.extrude("back_pad", outer.buffer(-0.028), 0.06, "XZ", 0.0, bevel=0.025)
    cr = pc.extrude("crest", _crest(0.18, 0.0, 0.07), 0.03, "XZ", 0.0, bevel=0.004); cr.location = (0, 0, bz1 - 0.02); pc.apply_tf(cr)
    posts = [pc.tube(f"post{s}", [(s * (bw / 2 - 0.012), 0, zr - 0.02), (s * (bw / 2 - 0.012), 0, bz0 + 0.05)], [0.017, 0.017], 12) for s in (-1, 1)]
    grp = [fr, pad, cr] + posts
    _rot(grp, "x", -8, (0, 0, zr)); _move(grp, (0, yb - 0.06, 0))
    P["frame"] += [fr, cr] + posts; P["fabric"].append(pad)
    return P


def candelabra(H=0.55, arms=4):
    """Gilt candelabra: stepped round foot, turned baluster stem, four S-scroll arms and a central
    candle, drip pans and ivory wax candles."""
    P = {"metal": [], "wax": []}
    P["metal"].append(_turned("stem", [(0, 0), (0.075, 0), (0.078, 0.008), (0.06, 0.02), (0.045, 0.03), (0.02, 0.05), (0.03, 0.09), (0.016, 0.13), (0.013, 0.24), (0.022, 0.27), (0.012, 0.30), (0.012, 0.36), (0, 0.36)], 0, 0, 48))
    tops = [(0, 0, 0.36)]
    for k in range(arms):
        a = 2 * math.pi * k / arms + math.pi / 4
        c, s_ = math.cos(a), math.sin(a)
        path = _smooth_path([(0.01 * c, 0.01 * s_, 0.25), (0.08 * c, 0.08 * s_, 0.22), (0.15 * c, 0.15 * s_, 0.25), (0.17 * c, 0.17 * s_, 0.31)], 18)
        P["metal"].append(pc.tube(f"arm{k}", path, [0.007] * len(path), 10))
        tops.append((0.17 * c, 0.17 * s_, 0.31))
    for k, (x, y, z) in enumerate(tops):
        P["metal"].append(_turned(f"pan{k}", [(0, z), (0.01, z), (0.035, z + 0.008), (0.036, z + 0.012), (0.016, z + 0.012), (0.016, z + 0.04), (0, z + 0.04)], x, y, 32))
        hc = 0.17 if k == 0 else 0.14
        P["wax"].append(_turned(f"candle{k}", [(0, z + 0.04), (0.011, z + 0.04), (0.011, z + 0.04 + hc), (0.009, z + 0.042 + hc), (0, z + 0.045 + hc)], x, y, 24))
    return P


def column_pedestal(H=1.10, W=0.34):
    """Display column (pedestal): square stepped marble plinth, fluted round shaft with a gilt
    astragal, square capital slab; for busts, urns and arrangements."""
    P = {"stone": [], "metal": []}
    P["stone"].append(pc.box("plinth", (W, W, 0.10), (0, 0, 0.05), 0.006, 2))
    P["stone"].append(pc.box("plinth2", (W - 0.04, W - 0.04, 0.04), (0, 0, 0.12), 0.006, 2))
    P["stone"].append(_turned("torus", [(0, 0.14), (0.13, 0.14), (0.14, 0.155), (0.13, 0.17), (0, 0.17)], 0, 0, 64))
    shaft = pc.extrude("shaft", _fluted_column_xs(0.11, 20, 0.009), H - 0.32, "XY", 0.17 + (H - 0.32) / 2, bevel=0.0)
    P["stone"].append(shaft)
    P["metal"].append(_ring_tube("astragal", 0.112, H - 0.16, 0.008, n=64))
    P["stone"].append(_turned("echinus", [(0, H - 0.15), (0.11, H - 0.15), (0.15, H - 0.08), (0, H - 0.08)], 0, 0, 64))
    P["stone"].append(pc.box("abacus", (W + 0.02, W + 0.02, 0.08), (0, 0, H - 0.04), 0.006, 2))
    return P


# ================================================================ ENGLISH CLASSIC
def chair_wing(W=0.80, D=0.86, H=1.10, seat_h=0.46, arm_h=0.66, leg_h=0.20):
    """Wingback armchair: tall back, shaped wings sweeping into rolled arms, deep loose seat
    cushion, short cabriole front legs with pad feet and raked back legs."""
    P = {"fabric": [], "cushion": [], "legs": []}
    yf, yb = -D / 2, D / 2
    zb = seat_h - 0.12
    c, ws = pc.soft_box("base", (W - 0.02, D - 0.06, zb - leg_h), (0, -0.02, leg_h + (zb - leg_h) / 2), 0.02, 8, 0.004, 0.004, welts=True)
    P["fabric"] += [c] + ws
    back = pc.extrude("back", _soft(_chapeau_outline(W - 0.06, H - zb, 0.06), 0.04), 0.14, "XZ", 0.0, bevel=0.04)
    back.location = (0, 0, zb); pc.apply_tf(back); _rot([back], "x", -7, (0, 0, zb)); _move([back], (0, yb - 0.09, 0))
    P["fabric"].append(back)
    for s in (-1, 1):
        x = s * (W / 2 - 0.06)
        wing = Polygon([(yb - 0.08, zb), (yb - 0.06, H - 0.07), (yb - 0.16, H - 0.05), (yb - 0.34, H - 0.16), (-0.02, arm_h + 0.08), (yf + 0.14, arm_h), (yf + 0.14, zb)])
        wg = pc.extrude(f"wing{s}", _soft(wing, 0.04), 0.10, "YZ", 0.0, bevel=0.035); wg.location = (x, 0, 0); pc.apply_tf(wg); P["fabric"].append(wg)
        roll = pc.tube(f"roll{s}", [(x + s * 0.025, yf + 0.13, arm_h - 0.005), (x + s * 0.03, -0.05, arm_h + 0.01)], [0.06, 0.055], 20)
        P["fabric"].append(roll)
        P["fabric"].append(pc.extrude(f"rollface{s}", Point(0, 0).buffer(0.062, quad_segs=16).union(sbox(-0.045, -0.28, 0.045, 0)), 0.03, "XZ", 0.0, bevel=0.012))
        P["fabric"][-1].location = (x + s * 0.025, yf + 0.13, arm_h - 0.005); pc.apply_tf(P["fabric"][-1])
    c, ws = pc.soft_box("seat", (W - 0.20, D - 0.22, 0.13), (0, -0.05, zb + 0.065), 0.04, 10, 0.02, 0.008, welts=True)
    P["cushion"] += [c] + ws
    for s in (-1, 1):
        P["legs"] += _cabriole(f"legf{s}", s * (W / 2 - 0.08), yf + 0.08, leg_h + 0.005, 0.024, 0.025, s * 0.5, -1.0)
        bl = _smooth_path([(s * (W / 2 - 0.08), yb - 0.10, leg_h + 0.005), (s * (W / 2 - 0.08), yb - 0.07, leg_h * 0.5), (s * (W / 2 - 0.08), yb - 0.03, 0.008)], 10)
        P["legs"].append(pc.tube(f"legb{s}", bl, list(np.linspace(0.022, 0.016, len(bl))), 12))
    return P


def _chapeau_outline(W, h, rise):
    xs = np.linspace(-W / 2, W / 2, 48)
    return Polygon([(-W / 2, 0)] + [(x, h - rise + rise * math.cos(math.pi * x / W) ** 2) for x in xs] + [(W / 2, 0)])


def desk_pedestal(W=1.50, D=0.75, H=0.76, top_t=0.035):
    """Georgian pedestal (partners-type) desk: moulded top with a tooled leather inset, kneehole
    frieze drawer, two pedestals of three graduated drawers with brass bails, moulded plinths."""
    P = {"wood": [], "drawer": [], "handle": [], "leather": []}
    zt = H - top_t; pw = 0.42
    P["wood"].append(pc.box("top", (W, D, top_t * 0.6), (0, 0, zt + top_t * 0.3), 0.008, 3))
    P["wood"].append(pc.box("top_u", (W - 0.01, D - 0.01, top_t * 0.45), (0, 0, zt + top_t * 0.6 + top_t * 0.2), 0.006, 3))
    P["leather"].append(pc.box("inset", (W - 0.16, D - 0.16, 0.003), (0, 0, zt + top_t * 1.05 + 0.0012), 0.0005, 1))
    for s in (-1, 1):
        x = s * (W / 2 - pw / 2 - 0.01)
        P["wood"].append(pc.box(f"ped{s}", (pw, D - 0.04, zt - 0.08), (x, 0, 0.08 + (zt - 0.08) / 2), 0.004, 2))
        P["wood"].append(pc.box(f"plinth{s}", (pw + 0.02, D - 0.02, 0.08), (x, 0, 0.04), 0.006, 2))
        z = 0.095
        for k, h in enumerate((0.25, 0.19, 0.15)):
            yf = -(D - 0.04) / 2
            P["drawer"].append(pc.box(f"dr{s}{k}", (pw - 0.03, 0.02, h - 0.012), (x, yf - 0.006, z + h / 2), 0.003, 2))
            P["drawer"].append(_bead_ring(f"cock{s}{k}", pw - 0.03, h - 0.012, x, yf - 0.016, z + h / 2))
            P["handle"] += _bail(f"bail{s}{k}", x, yf - 0.016, z + h / 2 - 0.006, 0.09)
            z += h
    P["wood"].append(pc.box("frieze", (W - 2 * pw - 0.02, D - 0.06, 0.12), (0, 0.01, zt - 0.06), 0.003, 2))
    P["drawer"].append(pc.box("dr_k", (W - 2 * pw - 0.06, 0.02, 0.10), (0, -(D - 0.06) / 2 + 0.01 - 0.006, zt - 0.06), 0.003, 2))
    P["handle"] += _bail("bail_k", 0, -(D - 0.06) / 2 + 0.01 - 0.016, zt - 0.066, 0.09)
    P["wood"].append(pc.box("modesty", (W - 2 * pw - 0.02, 0.02, zt - 0.20), (0, D / 2 - 0.08, 0.08 + (zt - 0.20) / 2), 0.003, 2))
    return P


def _bead_ring(name, w, h, cx, y, cz, r=0.003):
    pts = [(cx - w / 2, y, cz - h / 2), (cx + w / 2, y, cz - h / 2), (cx + w / 2, y, cz + h / 2), (cx - w / 2, y, cz + h / 2), (cx - w / 2, y, cz - h / 2)]
    dense = []
    for a, b in zip(pts[:-1], pts[1:]):
        for t in np.linspace(0, 1, 6, endpoint=False): dense.append(tuple(np.array(a) + (np.array(b) - np.array(a)) * t))
    dense.append(pts[-1])
    return pc.tube(name, dense, [r] * len(dense), 8)


def chair_regency(W=0.48, D=0.52, H=0.86, seat_h=0.46):
    """Regency side chair: sabre legs front and back, broad concave curved top rail with a brass
    inlaid line, carved middle bar, drop-in upholstered seat."""
    P = {"wood": [], "fabric": [], "metal": []}
    yf, yb = -D / 2, D / 2
    zr = seat_h - 0.06
    for s in (-1, 1):
        x = s * (W / 2 - 0.03)
        P["wood"].append(_sabre(f"legf{s}", x, yf + 0.05, zr, 0.017, 0.07, -1.0))
        bk = _smooth_path([(x, yb + 0.04, 0.008), (x, yb - 0.01, zr * 0.5), (x, yb - 0.04, zr), (x, yb - 0.02, zr + 0.18), (x, yb + 0.03, H - 0.06)], 26)
        P["wood"].append(pc.tube(f"stile{s}", bk, list(np.linspace(0.016, 0.017, len(bk))), 12))
    P["wood"].append(pc.box("rail_f", (W - 0.02, 0.03, 0.06), (0, yf + 0.05, zr - 0.03), 0.004, 2))
    for s in (-1, 1):
        P["wood"].append(pc.box(f"rail_s{s}", (0.026, D - 0.10, 0.06), (s * (W / 2 - 0.03), 0, zr - 0.03), 0.004, 2))
    P["wood"].append(pc.box("rail_b", (W - 0.06, 0.026, 0.06), (0, yb - 0.04, zr - 0.03), 0.004, 2))
    top = pc.extrude("toprail", _sector(0.80, 0.85, math.radians(90 - 17), math.radians(90 + 17), 48), 0.09, "XY", 0.0, bevel=0.006)
    top.location = (0, yb + 0.03 - 0.85 + 0.025, H - 0.06); pc.apply_tf(top); P["wood"].append(top)
    inlay = pc.extrude("inlay", _sector(0.8, 0.8015, math.radians(90 - 16), math.radians(90 + 16), 48), 0.006, "XY", 0.0)
    inlay.location = (0, yb + 0.03 - 0.85 + 0.025 - 0.0015, H - 0.06); pc.apply_tf(inlay); P["metal"].append(inlay)
    mid = pc.extrude("midbar", _sector(0.80, 0.82, math.radians(90 - 16), math.radians(90 + 16), 48), 0.035, "XY", 0.0, bevel=0.005)
    mid.location = (0, yb + 0.005 - 0.82 + 0.015, zr + 0.20); pc.apply_tf(mid); P["wood"].append(mid)
    P["wood"] += _rosette("midros", 0, yb - 0.035 + 0.008, zr + 0.20, 0.015)
    c, ws = pc.soft_box("seat", (W - 0.05, D - 0.08, 0.05), (0, -0.01, zr + 0.02), 0.02, 8, 0.015, 0.005, welts=True)
    P["fabric"] += [c] + ws
    return P


def chair_planter(W=0.66, D=1.05, H=0.88, seat_h=0.36):
    """Colonial planter's chair: low raked frame in dark hardwood, cane-webbed seat and back,
    long flat arms that extend forward (leg rests), turned front legs and square back legs."""
    P = {"wood": [], "cane": []}
    yf, yb = -0.38, 0.36
    zf, zbk = seat_h, seat_h - 0.06
    for s in (-1, 1):
        x = s * (W / 2 - 0.03)
        P["wood"] += _turned_leg(f"legf{s}", x, yf + 0.04, zf - 0.02, 0.022)
        P["wood"].append(_sq_leg(f"legb{s}", x, yb - 0.03, zbk + 0.25, 0.036, 0.03))
        P["wood"].append(pc.box(f"siderail{s}", (0.03, yb - yf, 0.07), (x, (yf + yb) / 2, (zf + zbk) / 2 - 0.04), 0.004, 2))
        arm = pc.box(f"arm{s}", (0.10, 1.05, 0.025), (x + s * 0.02, -0.18, 0.58), 0.006, 2)
        P["wood"].append(arm)
        P["wood"].append(pc.box(f"armpost{s}", (0.035, 0.035, 0.58 - zf + 0.03), (x, yf + 0.04, zf + (0.58 - zf) / 2 - 0.01), 0.004, 2))
    rail = [(0, yf + 0.02, zf - 0.01), (0, yb - 0.05, zbk - 0.01)]
    seat = pc.box("seat_fr", (W - 0.06, yb - yf - 0.04, 0.03), (0, (yf + yb) / 2, (zf + zbk) / 2), 0.004, 2)
    _rot([seat], "x", -math.degrees(math.atan2(zf - zbk, yb - yf)), (0, (yf + yb) / 2, (zf + zbk) / 2)); P["wood"].append(seat)
    sc = pc.box("seat_cane", (W - 0.14, yb - yf - 0.12, 0.008), (0, (yf + yb) / 2, (zf + zbk) / 2 + 0.012), 0.001, 1)
    _rot([sc], "x", -math.degrees(math.atan2(zf - zbk, yb - yf)), (0, (yf + yb) / 2, (zf + zbk) / 2)); P["cane"].append(sc)
    bL = 0.62
    bf = pc.box("back_fr", (W - 0.06, 0.03, bL), (0, 0, bL / 2), 0.004, 2)
    bfi = pc.box("back_cane", (W - 0.14, 0.008, bL - 0.10), (0, -0.012, bL / 2), 0.001, 1)
    bfr = pc.box("back_top", (W - 0.02, 0.04, 0.07), (0, 0, bL - 0.02), 0.006, 2)
    grp = [bf, bfi, bfr]; _rot(grp, "x", -32, (0, 0, 0)); _move(grp, (0, yb - 0.06, zbk + 0.01))
    P["wood"] += [bf, bfr]; P["cane"].append(bfi)
    return P


def butler_tray(W=0.76, D=0.52, H=0.50):
    """Butler's tray table: tray with four gallery sides (hand-hold cut-outs, brass hinges shown
    as discs) on a folding X stand with two leather straps."""
    P = {"wood": [], "leather": [], "metal": []}
    zt = H - 0.08
    P["wood"].append(pc.box("tray", (W, D, 0.018), (0, 0, zt + 0.009), 0.003, 2))
    for s in (-1, 1):
        side = sbox(-W / 2 + 0.02, 0, W / 2 - 0.02, 0.075).difference(_pill(0.11, 0.03, 0, 0.045))
        o = pc.extrude(f"gal_y{s}", _soft(side, 0.006), 0.012, "XZ", 0.0, bevel=0.003); o.location = (0, s * (D / 2 - 0.006), zt + 0.018); pc.apply_tf(o); P["wood"].append(o)
        side2 = sbox(-D / 2 + 0.02, 0, D / 2 - 0.02, 0.075).difference(_pill(0.10, 0.03, 0, 0.045))
        o = pc.extrude(f"gal_x{s}", _soft(side2, 0.006), 0.012, "YZ", 0.0, bevel=0.003); o.location = (s * (W / 2 - 0.006), 0, zt + 0.018); pc.apply_tf(o); P["wood"].append(o)
        for k in (-1, 1):
            hg = pc.cyl(f"hinge{s}{k}", 0.008, 0.02, (0, 0, 0), 16, 0.001); hg.rotation_euler = (0, math.radians(90), 0)
            hg.location = (k * (W / 2 - 0.05) - 0.01, s * (D / 2 + 0.001), zt + 0.022); pc.apply_tf(hg); P["metal"].append(hg)
    for s in (-1, 1):                                                       # X stand: two pairs of legs crossing on the x axis
        for k in (-1, 1):
            leg = pc.tube(f"leg{s}{k}", [(s * (W / 2 - 0.08), k * (D / 2 - 0.06), 0.006), (s * (W / 2 - 0.08), -k * (D / 2 - 0.06), zt - 0.002)], [0.014, 0.014], 12)
            P["wood"].append(leg)
        P["metal"].append(pc.cyl(f"pivot{s}", 0.008, 0.05, (0, 0, 0), 16, 0.001)); P["metal"][-1].rotation_euler = (0, math.radians(90), 0)
        P["metal"][-1].location = (s * (W / 2 - 0.08) - 0.025, 0, zt / 2); pc.apply_tf(P["metal"][-1])
    for k in (-1, 1):
        P["wood"].append(pc.box(f"stretch{k}", (W - 0.16, 0.022, 0.022), (0, k * (D / 2 - 0.08), 0.06), 0.003, 2))
        P["leather"].append(pc.box(f"strap{k}", (W - 0.14, 0.004, 0.04), (0, k * 0.08, zt - 0.03), 0.001, 1))
    return P


def floor_lamp_library(H=1.55, shade_bot=0.42, shade_top=0.26, shade_h=0.28):
    """Library floor lamp: weighted stepped round base, reeded brass column with a turned collar,
    pleated fabric shade on a brass harp and finial."""
    P = {"metal": [], "shade": [], "bulb": []}
    P["metal"].append(_turned("base", [(0, 0), (0.15, 0), (0.155, 0.01), (0.14, 0.025), (0.10, 0.035), (0.07, 0.05), (0.03, 0.06), (0, 0.06)], 0, 0, 64))
    col = pc.extrude("column", _fluted_column_xs(0.016, 12, 0.0025), H - shade_h - 0.18, "XY", 0.06 + (H - shade_h - 0.18) / 2)
    P["metal"].append(col)
    zc = 0.06 + H - shade_h - 0.18
    P["metal"].append(_turned("collar", [(0, zc - 0.02), (0.024, zc - 0.02), (0.03, zc), (0.024, zc + 0.02), (0.012, zc + 0.04), (0.012, zc + 0.08), (0, zc + 0.08)], 0, 0, 32))
    z0 = H - shade_h - 0.01
    P["shade"].append(_pleated("shade", shade_bot / 2, shade_top / 2, z0, shade_h, 44, 0.003, 0.03))
    for side in (-1, 1):
        P["metal"].append(pc.tube(f"harp{side}", _smooth_path([(0, 0, zc + 0.07), (side * 0.06, 0, zc + 0.12), (side * 0.03, 0, H - 0.02), (0, 0, H - 0.005)], 14), [0.0025] * 14, 8))
    P["metal"].append(pc.sphere("finial", 0.012, (0, 0, H + 0.005), 16))
    P["bulb"].append(_bulb("bulb", 0, 0, zc + 0.09, 1.0))
    return P


def pouf_victorian(D=0.56, H=0.44, leg_h=0.06):
    """Victorian round pouf: deep-buttoned domed top, pleated skirt with a corded edge, turned bun
    feet."""
    P = {"fabric": [], "legs": []}
    R = D / 2; zb = leg_h + 0.005
    body = pc.lathe("body", [(0, zb), (R - 0.01, zb), (R, zb + 0.02), (R, H - 0.10), (R - 0.02, H - 0.05), (R * 0.6, H - 0.012), (0, H)], 96, smooth_angle=60)
    co = np.array([v.co[:] for v in body.data.vertices])
    for k in range(len(co)):
        x, y, z = co[k]; r = math.hypot(x, y)
        if z > H - 0.10:
            a = math.atan2(y, x)
            dim = sum(math.exp(-((r - rr) ** 2 + (rr * (((a - aa + math.pi) % (2 * math.pi)) - math.pi)) ** 2) / 0.0008) for rr, n_ in ((0.0, 1), (R * 0.45, 6), (R * 0.8, 12)) for aa in np.linspace(0, 2 * math.pi, n_, endpoint=False))
            co[k, 2] -= 0.018 * min(dim, 1.0)
    body.data.vertices.foreach_set("co", co.ravel()); body.data.update(); P["fabric"].append(body)
    P["fabric"].append(_pleated("skirt", R + 0.01, R + 0.008, zb, H - 0.14 - zb + 0.06, 60, 0.004, 0.02))
    P["fabric"].append(_ring_tube("cord", R + 0.006, H - 0.085, 0.006, n=96))
    for rr, n_ in ((0.0, 1), (R * 0.45, 6), (R * 0.8, 12)):
        for aa in np.linspace(0, 2 * math.pi, n_, endpoint=False):
            zz = H - 0.018 if rr == 0 else (H - 0.012 - (rr / R) ** 2 * 0.05) - 0.016
            P["fabric"].append(pc.sphere(f"btn{rr:.2f}{aa:.2f}", 0.008, (rr * math.cos(aa), rr * math.sin(aa), zz), 12, (1, 1, 0.6)))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        P["legs"].append(_bun(f"foot{k}", (R - 0.07) * math.cos(a), (R - 0.07) * math.sin(a), leg_h + 0.006, 0.035))
    return P


def bench_royal(W=1.10, D=0.42, H=0.47):
    """Royal window bench (banquette): deep welted upholstered seat on a carved serpentine apron
    front and back with central cartouches, four cabriole legs with knee rosettes."""
    P = {"frame": [], "cushion": []}
    zr = H - 0.12; leg_h = zr - 0.06
    for sy in (-1, 1):
        a = _apron(f"apron{sy}", W - 0.02, zr, 0.07, 0.03, 0.028, sy * (D / 2 - 0.03), scroll=0.022); P["frame"].append(a)
    for s in (-1, 1):
        sa = _apron(f"apron_s{s}", D - 0.08, zr, 0.06, 0.015, 0.028, 0.0)
        sa.rotation_euler = (0, 0, math.radians(90)); sa.location = (s * (W / 2 - 0.025), 0, 0); pc.apply_tf(sa); P["frame"].append(sa)
        for sy in (-1, 1):
            P["frame"] += _cabriole(f"leg{s}{sy}", s * (W / 2 - 0.045), sy * (D / 2 - 0.045), leg_h + 0.06, 0.024, 0.028, s * 0.5, sy * 0.8)
            P["frame"] += _rosette(f"knee{s}{sy}", s * (W / 2 - 0.045), sy * (D / 2 - 0.045) + sy * 0.03, zr - 0.035, 0.014) if sy < 0 else []
    c, ws = pc.soft_box("seat", (W - 0.02, D - 0.02, 0.12), (0, 0, zr + 0.055), 0.035, 12, 0.03, 0.008, welts=True)
    P["cushion"] += [c] + ws
    return P


def bookcase_breakfront(W=1.80, D=0.44, H=2.20, base_h=0.86):
    """Victorian breakfront bookcase: projecting centre section, panelled cupboard base, glazed
    upper doors with astragal glazing bars, adjustable shelves, moulded cornice and plinth."""
    P = {"wood": [], "door": [], "glass": [], "handle": []}
    from entrance import _panel_door
    secs = [(-W / 2, -W / 2 + 0.55, 0.04), (-W / 2 + 0.55, W / 2 - 0.55, 0.0), (W / 2 - 0.55, W / 2, 0.04)]
    for i, (x0, x1, back) in enumerate(secs):
        w = x1 - x0; cx = (x0 + x1) / 2; d = D - back; yf = D / 2 - d
        P["wood"].append(pc.box(f"plinth{i}", (w + 0.002, d + 0.012, 0.09), (cx, yf + d / 2 - 0.006, 0.045), 0.004, 2))
        P["wood"].append(pc.box(f"base{i}", (w, d, base_h - 0.09), (cx, yf + d / 2, 0.09 + (base_h - 0.09) / 2), 0.002))
        P["wood"].append(pc.box(f"waist{i}", (w + 0.002, d + 0.02, 0.035), (cx, yf + d / 2 - 0.01, base_h + 0.0175), 0.006, 3))
        du = D - 0.10 - back; yfu = D / 2 - du
        zu0, zu1 = base_h + 0.035, H - 0.12
        P["wood"].append(pc.box(f"upper{i}", (w, du, zu1 - zu0), (cx, yfu + du / 2, (zu0 + zu1) / 2), 0.002))
        P["wood"].append(pc.box(f"frieze{i}", (w + 0.002, du + 0.02, 0.07), (cx, yfu + du / 2 - 0.01, zu1 + 0.035), 0.004, 2))
        P["wood"].append(pc.box(f"cornice{i}", (w + 0.004, du + 0.05, 0.05), (cx, yfu + du / 2 - 0.025, zu1 + 0.095), 0.01, 3))
        nd = 2 if w > 0.6 else 1
        dw = (w - 0.03) / nd
        for k in range(nd):
            dcx = x0 + 0.015 + dw / 2 + k * dw
            _panel_door(P, dw - 0.004, base_h - 0.13, dcx, 0.105, yf - 0.02, 0.02, "door", rail=0.07)
            kx = dcx + (dw / 2 - 0.04) * (-1 if (nd == 2 and k == 1) else 1)
            P["handle"].append(pc.sphere(f"knob{i}{k}", 0.012, (kx, yf - 0.032, 0.105 + (base_h - 0.13) * 0.75), 16))
            gh = zu1 - zu0 - 0.04; gz0 = zu0 + 0.02
            ring = sbox(-dw / 2 + 0.002, 0, dw / 2 - 0.002, gh).difference(sbox(-dw / 2 + 0.05, 0.05, dw / 2 - 0.05, gh - 0.05))
            fr = pc.extrude(f"gdoor{i}{k}", ring, 0.022, "XZ", 0.0, bevel=0.003); fr.location = (dcx, yfu - 0.011, gz0); pc.apply_tf(fr); P["door"].append(fr)
            iw, ih = dw - 0.10, gh - 0.10
            for j in (1, 2):                                               # astragal bars (3 x 2 lights)
                P["door"].append(pc.box(f"hbar{i}{k}{j}", (iw, 0.016, 0.016), (dcx, yfu - 0.014, gz0 + 0.05 + ih * j / 3), 0.003, 2))
            P["door"].append(pc.box(f"vbar{i}{k}", (0.016, 0.016, ih), (dcx, yfu - 0.014, gz0 + 0.05 + ih / 2), 0.003, 2))
            P["glass"].append(pc.box(f"glass{i}{k}", (iw + 0.012, 0.004, ih + 0.012), (dcx, yfu - 0.006, gz0 + 0.05 + ih / 2), 0.0005, 1))
            P["handle"].append(pc.sphere(f"gknob{i}{k}", 0.01, (dcx + (dw / 2 - 0.025) * (-1 if (nd == 2 and k == 1) else 1), yfu - 0.03, gz0 + gh * 0.45), 16))
        for z in np.linspace(zu0 + 0.30, zu1 - 0.25, 3):
            P["wood"].append(pc.box(f"shelf{i}{z:.2f}", (w - 0.04, du - 0.06, 0.02), (cx, yfu + du / 2 + 0.01, z), 0.002))
    P["wood"].append(pc.box("back", (W - 0.01, 0.012, H - 0.10), (0, D / 2 - 0.006, (H - 0.10) / 2 + 0.05), 0.001))
    return P


# ================================================================ ART SCHOOLS
def chair_shell_deco(W=0.80, D=0.74, H=0.84, seat_h=0.44):
    """Art Deco shell chair: fan-shaped back of padded channels radiating from the seat like a
    scallop, upholstered box base with a welted seat cushion, stepped round brass plinth."""
    P = {"fabric": [], "cushion": [], "metal": []}
    zb = seat_h - 0.11
    P["metal"].append(pc.lathe("plinth", [(0, 0), (0.30, 0), (0.30, 0.02), (0.27, 0.025), (0.27, 0.05), (0.25, 0.055), (0.25, 0.075), (0, 0.075)], 96))
    base = _ext("base", _soft(_pill(W - 0.08, D - 0.14), 0.02).union(sbox(-(W - 0.08) / 2, 0, (W - 0.08) / 2, (D - 0.14) / 2)), 0.07, zb, 0.02)
    _move([base], (0, -0.03, 0)); P["fabric"].append(base)
    n = 9; R = H - zb - 0.02; a0, a1 = math.radians(6), math.radians(174)
    da = (a1 - a0) / n
    back = []
    for k in range(n):                                                     # padded channels: tubes widening outward
        a = a0 + da * (k + 0.5); c, s_ = math.cos(a), math.sin(a)
        r0, r1 = 0.10, R - 0.06
        rr = np.linspace(r0, r1, 14)
        rad = [min(0.075, max(0.02, r * math.sin(da / 2) * 1.05)) for r in rr]
        back.append(pc.tube(f"ch{k}", [(r * c, 0.0, r * s_) for r in rr], rad, 20))
        back.append(pc.sphere(f"chend{k}", rad[-1], (r1 * c, 0.0, r1 * s_), 20))
    shell = pc.extrude("shell", _sector(0.05, R - 0.07, a0, a1, 64), 0.05, "XZ", 0.045, bevel=0.015)
    back.append(shell)
    for o in back:
        o.scale = (1, 0.75, 1); pc.apply_tf(o)
    _rot(back, "x", -12, (0, 0, 0)); _move(back, (0, D / 2 - 0.12, zb - 0.02))
    P["fabric"] += back
    c, ws = pc.soft_box("seat", (W - 0.14, D - 0.26, 0.12), (0, -0.07, zb + 0.06), 0.04, 10, 0.02, 0.008, welts=True)
    P["cushion"] += [c] + ws
    return P


def sideboard_deco(W=1.80, D=0.48, H=0.80, plinth=0.10):
    """Art Deco sideboard: piano-lacquer case with quarter-round ends, four flush doors, brass
    sunray fan inlay across the centre doors, slim vertical brass pulls, stepped brass plinth."""
    P = {"body": [], "door": [], "metal": [], "top": []}
    r = 0.22
    plan = sbox(-W / 2, -D / 2, W / 2, D / 2).difference(sbox(-W / 2, -D / 2, -W / 2 + r, -D / 2 + r)).difference(sbox(W / 2 - r, -D / 2, W / 2, -D / 2 + r))
    plan = plan.union(Point(-W / 2 + r, -D / 2 + r).buffer(r, quad_segs=24).intersection(sbox(-W / 2, -D / 2, -W / 2 + r, -D / 2 + r)))
    plan = plan.union(Point(W / 2 - r, -D / 2 + r).buffer(r, quad_segs=24).intersection(sbox(W / 2 - r, -D / 2, W / 2, -D / 2 + r)))
    plan = plan.buffer(0)
    P["body"].append(_ext("case", plan, plinth, H - 0.03, 0.004))
    P["top"].append(_ext("top", plan.buffer(0.012), H - 0.03, H, 0.006))
    P["metal"].append(_ext("plinth", plan.buffer(-0.04), 0.0, plinth + 0.002, 0.003))
    P["metal"].append(_ext("plinth_step", plan.buffer(-0.025), plinth - 0.02, plinth + 0.001, 0.003))
    xs = np.linspace(-W / 2 + r, W / 2 - r, 5); yf = -D / 2 - 0.006
    zd0, zd1 = plinth + 0.015, H - 0.045
    for k in range(4):
        w = xs[k + 1] - xs[k] - 0.004; cx = (xs[k] + xs[k + 1]) / 2
        P["door"].append(pc.box(f"door{k}", (w, 0.012, zd1 - zd0), (cx, yf + 0.006, (zd0 + zd1) / 2), 0.0015))
        px = xs[k + 1] - 0.03 if k in (0, 2) else xs[k] + 0.03
        if k in (1, 2): px = 0.03 * (1 if k == 2 else -1)
        P["metal"].append(pc.box(f"pull{k}", (0.012, 0.014, 0.22), (px, yf - 0.007, zd0 + (zd1 - zd0) * 0.55), 0.004, 2))
    fc = (0, zd0 + 0.04); Rf = 0.40
    for k in range(13):                                                    # sunray fan, inlaid brass lines
        a = math.radians(15 + 150 * k / 12)
        P["metal"].append(pc.tube(f"ray{k}", [(0.035 * math.cos(a), yf - 0.0005, fc[1] + 0.035 * math.sin(a)), (Rf * math.cos(a), yf - 0.0005, fc[1] + Rf * math.sin(a))], [0.0022, 0.0022], 6))
    for rr in (0.035, 0.22, Rf):
        pts = [(rr * math.cos(a), yf - 0.0005, fc[1] + rr * math.sin(a)) for a in np.linspace(math.radians(15), math.radians(165), 40)]
        P["metal"].append(pc.tube(f"arc{rr:.2f}", pts, [0.0022] * 40, 6))
    return P


def pendant_tiered_deco(D=0.52, drop=0.55):
    """Art Deco tiered pendant: three stepped tiers of opal glass rings held by brass bands and
    a central stem, stepped glass bowl at the base, ceiling canopy. Ceiling at the top."""
    P = {"glass": [], "metal": [], "bulb": []}
    tiers = [(D / 2, 0.10, 0.10), (D / 2 * 0.78, 0.09, 0.20), (D / 2 * 0.56, 0.08, 0.29)]
    for k, (R, h, z0) in enumerate(tiers):
        P["glass"].append(pc.lathe(f"tier{k}", [(R, z0), (R, z0 + h), (R - 0.004, z0 + h), (R - 0.004, z0), (R, z0)], 96))
        P["metal"].append(_ring_tube(f"band_b{k}", R + 0.001, z0 + 0.004, 0.005, n=96))
        P["metal"].append(_ring_tube(f"band_t{k}", R + 0.001, z0 + h - 0.004, 0.005, n=96))
        for j in range(4):
            a = j * math.pi / 2 + math.pi / 4
            P["metal"].append(pc.tube(f"spoke{k}{j}", [(0.012 * math.cos(a), 0.012 * math.sin(a), z0 + h - 0.004), ((R - 0.002) * math.cos(a), (R - 0.002) * math.sin(a), z0 + h - 0.004)], [0.003, 0.003], 8))
    P["glass"].append(pc.lathe("bowl", [(0, 0.0), (0.10, 0.0), (0.10, 0.03), (0.17, 0.035), (0.17, 0.065), (D / 2 - 0.01, 0.07), (D / 2 - 0.01, 0.10), (D / 2 - 0.014, 0.10), (D / 2 - 0.014, 0.074), (0.166, 0.069), (0.166, 0.039), (0.096, 0.034), (0.096, 0.004), (0, 0.004)], 96))
    top = 0.37
    P["metal"].append(pc.cyl("stem", 0.012, top + drop - 0.02, (0, 0, 0.02), 24, 0.001))
    P["metal"].append(_turned("canopy", [(0, top + drop - 0.03), (0.07, top + drop - 0.03), (0.075, top + drop - 0.015), (0.06, top + drop), (0, top + drop)], 0, 0, 48))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["bulb"].append(_bulb(f"bulb{k}", 0.08 * math.cos(a), 0.08 * math.sin(a), 0.12, 0.9))
    return P


def mirror_fan_deco(W=0.90, H=1.15, f=0.07):
    """Art Deco fan mirror: arched mirror (round top) inside a border of bevelled mirror segments
    (sunray segments in the arch, panels on the sides) held by slim brass fillets. Wall at +Y."""
    P = {"mirror": [], "metal": [], "wood": []}
    R = W / 2; zs = H - R
    outer = unary_union([sbox(-R, 0, R, zs), Point(0, zs).buffer(R, quad_segs=48)])
    inner = unary_union([sbox(-R + f, f, R - f, zs), Point(0, zs).buffer(R - f, quad_segs=48)])
    P["wood"].append(pc.extrude("back", outer.buffer(-0.005), 0.018, "XZ", -0.009 + 0.0, bevel=0.002))
    P["mirror"].append(pc.extrude("centre", inner.buffer(-0.004), 0.006, "XZ", -0.021, bevel=0.003))
    segs = []
    n = 9
    for k in range(n):
        a0_, a1_ = math.pi * k / n, math.pi * (k + 1) / n
        sec = _sector(R - f + 0.004, R - 0.004, a0_ + 0.006, a1_ - 0.006, 16, 0, zs)
        segs.append(sec)
    for s in (-1, 1):
        for j in range(3):
            z0, z1 = j * zs / 3 + 0.004, (j + 1) * zs / 3 - 0.004
            segs.append(sbox(min(s * (R - f + 0.004), s * (R - 0.004)), z0, max(s * (R - f + 0.004), s * (R - 0.004)), z1))
    segs.append(sbox(-R + f, 0.004, R - f, f - 0.004))
    for k, sg in enumerate(segs):
        P["mirror"].append(pc.extrude(f"seg{k}", sg, 0.008, "XZ", -0.026, bevel=0.0035))
    fil = outer.difference(outer.buffer(-0.008)).union(inner.buffer(0.004).difference(inner.buffer(-0.004)))
    P["metal"].append(pc.extrude("fillet", fil, 0.034, "XZ", -0.017, bevel=0.0015))
    return P


def coffee_deco(Dm=1.00, H=0.40):
    """Art Deco cocktail table: round piano-lacquer top with a brass edge band, recessed drum
    with vertical brass reeds, stepped round plinth."""
    P = {"top": [], "body": [], "metal": []}
    R = Dm / 2
    P["top"].append(pc.lathe("top", [(0, H - 0.035), (R - 0.004, H - 0.035), (R - 0.004, H), (0, H)], 128))
    P["metal"].append(pc.lathe("edge", [(R - 0.006, H - 0.037), (R + 0.002, H - 0.037), (R + 0.004, H - 0.03), (R + 0.004, H - 0.005), (R + 0.002, H + 0.0015), (R - 0.006, H + 0.0015), (R - 0.006, H - 0.037)], 128))
    Rd = R * 0.62
    P["body"].append(pc.lathe("drum", [(0, 0.10), (Rd, 0.10), (Rd, H - 0.035), (0, H - 0.035)], 128))
    for k in range(36):
        a = 2 * math.pi * k / 36
        P["metal"].append(pc.cyl(f"reed{k}", 0.006, H - 0.035 - 0.12, (Rd * math.cos(a), Rd * math.sin(a), 0.11), 12, 0.001))
    P["body"].append(pc.lathe("step1", [(0, 0.0), (R * 0.80, 0.0), (R * 0.80, 0.05), (0, 0.05)], 128))
    P["metal"].append(pc.lathe("step2", [(0, 0.05), (R * 0.71, 0.05), (R * 0.71, 0.10), (0, 0.10)], 128))
    return P


def console_whiplash(W=1.20, D=0.38, H=0.80, top_t=0.03):
    """Art Nouveau console: top with a gently undulating front edge, two end frames whose legs
    rise as twin whiplash stems that swell into the top, an undulating apron, and a low shelf
    held between the stems."""
    P = {"top": [], "wood": []}
    zt = H - top_t
    xs = np.linspace(-W / 2, W / 2, 80)
    front = [(x, -D / 2 - 0.02 * math.sin(2 * math.pi * x / W) * math.cos(math.pi * x / W) - 0.015 * math.cos(math.pi * x / W) ** 2) for x in xs]
    top = Polygon(front + [(W / 2, D / 2), (-W / 2, D / 2)])
    P["top"].append(_ext("top", _soft(top, 0.03), zt, H, 0.008))
    low = [(x, zt - 0.05 - 0.045 * math.exp(-(x / 0.12) ** 2) - 0.015 * math.cos(3 * math.pi * x / W) ** 2) for x in np.linspace(-W / 2 + 0.08, W / 2 - 0.08, 80)]
    ap = Polygon([(-W / 2 + 0.08, zt)] + low + [(W / 2 - 0.08, zt)])
    P["wood"].append(pc.extrude("apron", _soft(ap, 0.006), 0.022, "XZ", -D / 2 + 0.05, bevel=0.006))
    for s in (-1, 1):
        for sy in (-1, 1):
            x0 = s * (W / 2 - 0.10); y0 = sy * (D / 2 - 0.08)
            path = _smooth_path([(x0 + s * 0.05, y0 + sy * 0.01, 0.006), (x0 - s * 0.01, y0, 0.20), (x0 + s * 0.04, y0, 0.45), (x0 - s * 0.03, y0, 0.65), (x0 + s * 0.02, y0 * 0.9, zt - 0.005)], 40)
            P["wood"].append(pc.tube(f"stem{s}{sy}", path, list(np.interp(np.linspace(0, 1, len(path)), [0, 0.1, 0.5, 0.85, 1], [0.02, 0.016, 0.014, 0.018, 0.034])), 14))
            P["wood"].append(pc.sphere(f"root{s}{sy}", 0.026, (x0 + s * 0.05, y0 + sy * 0.01, 0.014), 16, (1.4, 1, 0.55)))
        P["wood"].append(pc.tube(f"tie{s}", _smooth_path([(s * (W / 2 - 0.10) - s * 0.005, -(D / 2 - 0.08), 0.20), (s * (W / 2 - 0.11), 0, 0.24), (s * (W / 2 - 0.10) - s * 0.005, D / 2 - 0.08, 0.20)], 16), [0.012] * 16, 10))
    sh = _ext("shelf", _soft(_pill(W - 0.26, D - 0.12), 0.01), 0.215, 0.235, 0.004); P["wood"].append(sh)
    return P


def lamp_stained_dome(Dm=0.40, H=0.60):
    """Leaded stained-glass table lamp: dome shade of glass panes divided by lead cames (ribs
    and rings), bronze-finish base with a tapered, gently swelling stem and a domed foot."""
    P = {"shade": [], "metal": [], "bulb": []}
    R = Dm / 2; zs0 = H - 0.20
    prof = [(R * math.cos(t), zs0 + 0.20 * math.sin(t) * 0.95) for t in np.linspace(0, math.pi / 2 * 0.93, 18)]
    shell = prof + [(r - 0.003, z) for r, z in prof[::-1]] + [prof[0]]
    P["shade"].append(pc.lathe("shade", shell, 96, smooth_angle=60))
    for k in range(16):
        a = 2 * math.pi * k / 16
        P["metal"].append(pc.tube(f"rib{k}", [(r * math.cos(a) * 1.006, r * math.sin(a) * 1.006, z) for r, z in prof], [0.0025] * len(prof), 6))
    for t in (0.0, 0.45, 0.85):
        r, z = R * math.cos(t), zs0 + 0.20 * math.sin(t) * 0.95
        P["metal"].append(_ring_tube(f"came{t:.2f}", r * 1.006, z, 0.003, n=96))
    P["metal"].append(_turned("cap", [(0, H - 0.012), (0.045, H - 0.012), (0.03, H), (0.012, H + 0.006), (0, H + 0.012)], 0, 0, 32))
    base = [(0, 0), (0.10, 0), (0.105, 0.008), (0.09, 0.03), (0.05, 0.06), (0.028, 0.08), (0.022, 0.20), (0.028, 0.30), (0.02, zs0 + 0.02), (0.012, H - 0.01), (0, H - 0.01)]
    P["metal"].append(_turned("base", base, 0, 0, 48))
    for k in range(2):
        a = math.pi * k
        P["bulb"].append(_bulb(f"bulb{k}", 0.04 * math.cos(a), 0.04 * math.sin(a), zs0 - 0.03, 0.9))
    return P


def mirror_organic(W=0.70, H=1.10, f=0.065):
    """Art Nouveau mirror: tall organic outline (pointed crown flowing into swelling sides) in a
    softly carved frame; carved leaves lie along the shoulders and at the base as if a vine grew
    round it, and a fine bead runs round the glass. Wall at +Y."""
    P = {"frame": [], "mirror": []}
    pts = []
    for a in np.linspace(0, 2 * math.pi, 200, endpoint=False):
        x = math.sin(a) * W / 2 * 0.86 * (1 - 0.12 * math.cos(2 * a))
        z = H / 2 - math.cos(a) * H / 2 * 0.86 + 0.05 * max(0, -math.cos(a)) ** 6
        pts.append((x, z + 0.02))
    body = Polygon(pts).buffer(0)
    inner = body.buffer(-f)
    P["frame"].append(pc.extrude("frame", _soft(body.difference(inner), 0.004), 0.032, "XZ", -0.016, bevel=0.010))
    ring = inner.buffer(0.006).difference(inner.buffer(-0.004))
    P["frame"].append(pc.extrude("bead", ring, 0.008, "XZ", -0.034, bevel=0.003))
    P["mirror"].append(pc.extrude("glass", inner, 0.005, "XZ", -0.012, bevel=0.0))
    ext = body.exterior
    def leaf(t, L, w, flip):
        p0 = ext.interpolate(t, normalized=True); p1 = ext.interpolate(t + 0.004, normalized=True)
        ang = math.degrees(math.atan2(p1.y - p0.y, p1.x - p0.x)) + (180 if flip else 0)
        hw, hl = w / 2, L / 2                                              # pointed lens leaf, long axis on x
        r = (hl * hl + hw * hw) / (2 * hw); d = r - hw
        e = Point(0, -d).buffer(r, quad_segs=48).intersection(Point(0, d).buffer(r, quad_segs=48))
        e = e.difference(sbox(-hl * 0.85, -0.0015, hl * 0.85, 0.0015))      # carved midrib
        e = affinity.rotate(e, ang + (-12 if flip else 12), origin=(0, 0))
        q = body.boundary.interpolate(body.boundary.project(p0))
        return affinity.translate(e, q.x - f * 0.25 * math.cos(math.radians(ang + 90)), q.y - f * 0.25 * math.sin(math.radians(ang + 90)))
    leaves = [leaf(0.42, 0.20, 0.06, False), leaf(0.58, 0.20, 0.06, True), leaf(0.455, 0.13, 0.045, False), leaf(0.545, 0.13, 0.045, True),
              leaf(0.05, 0.16, 0.05, True), leaf(0.95, 0.16, 0.05, False)]
    for k, lf in enumerate(leaves):
        o = pc.extrude(f"leaf{k}", lf, 0.012 - 0.002 * (k % 4 >= 2), "XZ", -0.036 - 0.004 * (k % 4 >= 2), bevel=0.003)
        P["frame"].append(o)
        c = lf.centroid
    return P


def side_column_pomo(Dm=0.46, H=0.56):
    """Postmodern column side table: square stepped base, fat painted column with a contrasting
    torus band, round stone top; playful classical quotation, not a copy of any piece."""
    P = {"body": [], "accent": [], "top": []}
    P["accent"].append(pc.box("base", (0.36, 0.36, 0.05), (0, 0, 0.025), 0.004, 2))
    P["body"].append(pc.box("base2", (0.30, 0.30, 0.04), (0, 0, 0.07), 0.004, 2))
    P["body"].append(pc.cyl("column", 0.11, H - 0.13, (0, 0, 0.09), 96, 0.003))
    P["accent"].append(_ring_tube("torus", 0.112, 0.09 + (H - 0.13) * 0.62, 0.03, n=96))
    P["accent"].append(pc.lathe("capital", [(0, H - 0.045), (0.11, H - 0.045), (0.16, H - 0.03), (0, H - 0.03)], 96))
    P["top"].append(pc.cyl("top", Dm / 2, 0.03, (0, 0, H - 0.03), 128, 0.004))
    return P


def chair_arch_pomo(W=0.56, D=0.54, H=0.86, seat_h=0.45):
    """Postmodern arch chair: chunky painted frame, flat back panel cut with a big semicircular
    arch, block legs, upholstered seat pad. Bold, graphic, original."""
    P = {"frame": [], "accent": [], "fabric": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"leg{sx}{sy}", (0.06, 0.06, seat_h - 0.06), (sx * (W / 2 - 0.03), sy * (D / 2 - 0.03), (seat_h - 0.06) / 2), 0.004, 2))
    P["frame"].append(pc.box("seatbox", (W, D, 0.04), (0, 0, seat_h - 0.04), 0.004, 2))
    back = sbox(-W / 2, 0, W / 2, H - seat_h + 0.02).difference(unary_union([sbox(-0.13, 0, 0.13, 0.20), Point(0, 0.20).buffer(0.13, quad_segs=32)]))
    bk = pc.extrude("back", back, 0.045, "XZ", 0.0, bevel=0.004); bk.location = (0, D / 2 - 0.0225, seat_h - 0.02); pc.apply_tf(bk); P["accent"].append(bk)
    c, ws = pc.soft_box("seat", (W - 0.04, D - 0.08, 0.05), (0, -0.02, seat_h + 0.024), 0.02, 8, 0.01, 0.005, welts=True)
    P["fabric"] += [c] + ws
    P["frame"].append(pc.sphere("ball_l", 0.035, (-W / 2 + 0.03, D / 2 - 0.0225, H + 0.03), 24))
    P["frame"].append(pc.sphere("ball_r", 0.035, (W / 2 - 0.03, D / 2 - 0.0225, H + 0.03), 24))
    return P


def bookcase_destijl(W=1.20, D=0.34, H=1.60, t=0.025):
    """Primary-colour grid bookcase: an asymmetric grid of black lacquered slabs (verticals and
    horizontals that overshoot slightly, as in neoplastic composition), some cells closed with
    red, yellow, blue or white back panels and one door. Original composition."""
    P = {"frame": [], "red": [], "yellow": [], "blue": [], "white": []}
    vx = [-W / 2 + t / 2, -W / 2 + 0.42, W / 2 - 0.38, W / 2 - t / 2]
    hz = [0.06, 0.48, 0.86, 1.22, H - t / 2]
    for k, x in enumerate(vx):
        P["frame"].append(pc.box(f"v{k}", (t, D, H - 0.02), (x, 0, (H - 0.02) / 2 + 0.02 * (k % 2)), 0.002))
    for k, z in enumerate(hz):
        ext = 0.04 if k in (1, 3) else 0.0
        P["frame"].append(pc.box(f"h{k}", (W - t + 2 * ext, D - 0.004, t), (ext * (1 if k == 1 else -1), 0, z), 0.002))
    P["frame"].append(pc.box("hsplit", (vx[2] - vx[1] - t, D - 0.006, t), ((vx[1] + vx[2]) / 2, 0, 0.67), 0.002))
    P["frame"].append(pc.box("vsplit", (t, D - 0.006, hz[4] - hz[3] - t), (0.0, 0, (hz[3] + hz[4]) / 2), 0.002))
    cells = [("red", vx[0], vx[1], hz[2], hz[3]), ("yellow", vx[2], vx[3], hz[0], hz[1]), ("blue", vx[1], vx[2], hz[3], hz[4]), ("white", vx[2], vx[3], hz[2], hz[4])]
    for slot, x0, x1, z0, z1 in cells:
        P[slot].append(pc.box(f"bp_{slot}", (x1 - x0 - t, 0.012, z1 - z0 - t), ((x0 + x1) / 2, D / 2 - 0.008, (z0 + z1) / 2), 0.001))
    x0, x1, z0, z1 = vx[1], vx[2], hz[0], 0.67
    P["blue"].append(pc.box("door", (x1 - x0 - t - 0.004, 0.018, z1 - z0 - t - 0.004), ((x0 + x1) / 2, -D / 2 + 0.009, (z0 + z1) / 2), 0.0015))
    P["frame"].append(pc.box("pull", (0.012, 0.01, 0.10), (x1 - t / 2 - 0.04, -D / 2 - 0.005, (z0 + z1) / 2), 0.002, 1))
    return P


def side_planes(S=0.45):
    """Primary-plane side table: interlocking slabs (base, two offset uprights, top) each in a
    different lacquer, read as a small neoplastic composition. Original design."""
    P = {"frame": [], "red": [], "yellow": [], "blue": []}
    t = 0.03
    P["frame"].append(pc.box("base", (S, S * 0.7, t), (0.02, -0.03, t / 2), 0.002))
    P["blue"].append(pc.box("up1", (t, S * 0.8, S - 2 * t), (-S / 2 + 0.06, 0.0, t + (S - 2 * t) / 2), 0.002))
    P["yellow"].append(pc.box("up2", (S * 0.6, t, S - 2 * t), (0.06, S * 0.25, t + (S - 2 * t) / 2), 0.002))
    P["red"].append(pc.box("top", (S * 0.95, S, t), (-0.01, 0.02, S - t / 2), 0.002))
    P["frame"].append(pc.box("block", (0.12, 0.12, 0.10), (S / 2 - 0.10, -S / 2 + 0.12, t + 0.05), 0.002))
    return P


def mirror_convex(Dm=0.62, Dg=0.36, n_balls=22):
    """Regency convex mirror: domed mirror glass inside an ebonised reeded slip, a deep gilt
    frame with a moulded outer edge and a concave cove holding a ring of applied balls, and a
    turned finial at the top. Wall at +Y."""
    P = {"frame": [], "slip": [], "mirror": []}
    R = Dm / 2; Rg = Dg / 2; zc = R + 0.03; Rc = (R - 0.035 + Rg + 0.035) / 2
    ring = pc.lathe("ring", [(Rg + 0.018, 0.0), (R, 0.0), (R + 0.004, 0.018), (R - 0.004, 0.042), (R - 0.016, 0.052), (R - 0.028, 0.050),
                             (Rc + 0.03, 0.036), (Rc, 0.030), (Rc - 0.03, 0.036), (Rg + 0.034, 0.050), (Rg + 0.024, 0.054), (Rg + 0.018, 0.046), (Rg + 0.018, 0.0)], 128)
    slip = pc.lathe("slip", [(Rg - 0.004, 0.0), (Rg + 0.018, 0.0), (Rg + 0.018, 0.036), (Rg + 0.008, 0.042), (Rg - 0.004, 0.036), (Rg - 0.004, 0.0)], 128)
    dome = pc.lathe("glass", [(0, 0.06), (Rg * 0.5, 0.054), (Rg * 0.85, 0.04), (Rg - 0.002, 0.024), (Rg - 0.002, 0.0), (0, 0.0)], 128)
    balls = [pc.sphere(f"ball{k}", 0.015, (Rc * math.cos(2 * math.pi * k / n_balls), Rc * math.sin(2 * math.pi * k / n_balls), 0.038), 16) for k in range(n_balls)]
    grp = [ring, slip, dome] + balls
    for o in grp:
        o.rotation_euler = (math.radians(90), 0, 0); o.location = (0, 0, zc); pc.apply_tf(o)
    P["frame"] += [ring] + balls; P["slip"].append(slip); P["mirror"].append(dome)
    fin = _turned("finial", [(0, 0), (0.022, 0), (0.03, 0.012), (0.014, 0.03), (0.024, 0.05), (0.016, 0.07), (0, 0.085)], 0, -0.028, 32)
    _move([fin], (0, 0, 2 * R + 0.028)); P["frame"].append(fin)
    return P
