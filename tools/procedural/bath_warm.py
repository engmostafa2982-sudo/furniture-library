"""Procedural warm contemporary bathroom pieces (batch 17). Same conventions as bath_modern:
{slot: [objects]} in metres, Z up, front -Y; wall-mounted pieces have the wall at +Y;
wall-hung pieces are modelled at their own size (z = 0 at their underside) and the mounting
height is given in the spec text and set by the room layout.
Designs are original to this library; sizes follow common European/GCC sanitaryware."""
import math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from warm_living import _ext
from classic_living import _rot, _move
from bath_modern import sloft, _rod, _rbox, _diskY, _plate, _ext_xz, _waste, _hose


# ================================================================== helpers
def _flute_poly(x0, x1, yb, yf, pitch=0.025, dep=0.006, gap=0.0):
    """Plan polygon of a fluted front: straight back at yb, front at yf with half-round
    flutes bulging forward (toward -Y) by `dep`, `pitch` wide."""
    n = max(1, int(round((x1 - x0) / pitch))); p = (x1 - x0) / n
    xs = np.linspace(x0, x1, n * 16 + 1)
    t = ((xs - x0) % p) / p
    t[-1] = 1.0
    ys = yf - dep * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1))
    ys = ys - 8e-5 * np.random.default_rng(len(xs)).random(len(xs))   # <0.08 mm jitter: no collinear cap triangles
    pts = [(x0, yb)] + [(float(x), float(y)) for x, y in zip(xs, ys)] + [(x1, yb)]
    return Polygon(pts).simplify(2e-5).buffer(0)


def _fluted_front(name, x0, x1, z0, z1, yf, t=0.019, pitch=0.025, dep=0.006):
    return _ext(name, _flute_poly(x0, x1, yf + t, yf + dep, pitch, dep), z0, z1, bevel=0.0008)


def _arch(W, H):
    """Round-headed arch outline, base on z = 0 (in the XZ plane as (x, z))."""
    return unary_union([sbox(-W / 2, 0, W / 2, H - W / 2), Point(0, H - W / 2).buffer(W / 2, 64)])


def _pill(W, H):
    return LineString([(0, W / 2), (0, H - W / 2)]).buffer(W / 2, 64)


# ================================================================== SANITARYWARE
def wc_wall_soft(W=0.37, D=0.52, H=0.35):
    """Rimless wall-hung WC pan, soft-square form (superellipse n = 3.4), slim seat and lid."""
    P = {"ceramic": [], "seat": [], "metal": []}
    a, b, n, egg = W / 2, D / 2, 3.4, 0.08
    out = [(0, 0, 0.0, 0.06), (0.10, 0.16, 0.0, 0.06), (0.14, 0.21, 0.02, 0.045), (0.168, 0.24, 0.09, 0.022),
           (a - 0.004, b - 0.008, 0.20, 0.006), (a, b, H - 0.03, 0.0), (a, b, H - 0.008, 0.0)]
    rim = [(a - 0.003, b - 0.003, H - 0.001, 0.0), (a - 0.012, b - 0.012, H, 0.0), (a - 0.024, b - 0.024, H - 0.002, 0.0)]
    bowl = [(a - 0.034, b - 0.036, H - 0.012, -0.004), (a - 0.05, b - 0.062, H - 0.06, -0.015), (a - 0.08, b - 0.10, H - 0.13, -0.035),
            (0.055, 0.08, H - 0.19, -0.05), (0.036, 0.05, H - 0.22, -0.05), (0, 0, H - 0.23, -0.05)]
    P["ceramic"].append(sloft("pan", out + rim + bowl, 128, n, egg))
    aa, bb = a - 0.004, b - 0.02; z0 = H + 0.0015
    P["seat"].append(sloft("seat", [(aa - 0.06, bb - 0.08, z0, -0.012), (aa, bb, z0, -0.012), (aa, bb, z0 + 0.012, -0.012),
                                    (aa - 0.06, bb - 0.08, z0 + 0.012, -0.012), (aa - 0.06, bb - 0.08, z0, -0.012)], 128, n, egg))
    z1 = z0 + 0.0135
    P["seat"].append(sloft("lid", [(0, 0, z1, -0.016), (aa + 0.002, bb, z1, -0.016), (aa + 0.002, bb, z1 + 0.014, -0.016),
                                   (aa - 0.008, bb - 0.008, z1 + 0.026, -0.016), (0, 0, z1 + 0.03, -0.016)], 128, n, egg))
    for sx in (-1, 1):
        P["metal"].append(_rod(f"hinge{sx}", (sx * 0.075 - 0.016, bb - 0.006, z1 + 0.004), (sx * 0.075 + 0.016, bb - 0.006, z1 + 0.004), 0.0085))
    return P


def flush_plate_round(W=0.22, H=0.15, t=0.01):
    """Dual-flush plate with two round buttons (large full flush, small part flush)."""
    P = {"metal": [], "button": []}
    P["metal"].append(_plate("plate", W, H, t - 0.004, -t / 2 + 0.004, 0, r=0.006))
    P["button"].append(_diskY("big", 0.042, 0.006, -t / 2 - 0.0015, -0.03, H / 2, 64, 0.0012))
    P["button"].append(_diskY("small", 0.028, 0.006, -t / 2 - 0.0015, 0.056, H / 2, 64, 0.0012))
    return P


def basin_stone_block(W=0.45, D=0.35, H=0.15):
    """Countertop basin carved from a block of stone: square outside, soft bowl inside."""
    P = {"stone": [], "metal": []}
    a, b = W / 2, D / 2
    P["stone"].append(sloft("block", [(0, 0, 0), (a - 0.012, b - 0.012, 0, 0, 14), (a, b, 0.008, 0, 14), (a, b, H - 0.004, 0, 14),
                                      (a - 0.004, b - 0.004, H, 0, 14), (a - 0.028, b - 0.028, H, 0, 10),
                                      (a - 0.034, b - 0.034, H - 0.008, 0, 5), (a - 0.06, b - 0.06, H - 0.055, 0, 3.4),
                                      (a - 0.11, b - 0.095, H - 0.10, 0, 2.6), (0.05, 0.04, H - 0.115, 0, 2.2), (0, 0, H - 0.117)], 128, 10))
    _waste(P, "waste", H - 0.1165, 0.032)
    return P


def basin_vessel_oval(W=0.50, D=0.36, H=0.14):
    """Oval countertop (vessel) basin, cast stone resin, 8 mm walls."""
    P = {"ceramic": [], "metal": []}
    a, b = W / 2, D / 2
    P["ceramic"].append(sloft("bowl", [(0, 0, 0), (a * 0.52, b * 0.52, 0), (a * 0.74, b * 0.74, 0.01), (a * 0.93, b * 0.93, 0.05),
                                       (a, b, H - 0.012), (a, b, H - 0.003), (a - 0.003, b - 0.003, H), (a - 0.007, b - 0.007, H - 0.003),
                                       (a - 0.009, b - 0.009, H - 0.014), (a * 0.88, b * 0.88, 0.055), (a * 0.62, b * 0.62, 0.02),
                                       (0.04, 0.04, 0.0135), (0, 0, 0.0135)], 128, 2.0))
    _waste(P, "waste", 0.0138)
    return P


def bath_soft_rect(L=1.65, Wd=0.75, H=0.56):
    """Freestanding soft-rectangular bath, cast stone resin, 25 mm flat rim, centre waste."""
    P = {"ceramic": [], "metal": []}
    a, b = L / 2, Wd / 2
    prof = [(0, 0, 0.0), (a - 0.12, b - 0.10, 0.0, 0, 3.6), (a - 0.10, b - 0.085, 0.008, 0, 3.6), (a - 0.06, b - 0.05, 0.06, 0, 3.6),
            (a - 0.02, b - 0.018, 0.25, 0, 3.6), (a, b, H - 0.012, 0, 3.6), (a - 0.004, b - 0.004, H, 0, 3.6),
            (a - 0.021, b - 0.021, H, 0, 3.4), (a - 0.026, b - 0.026, H - 0.006, 0, 3.3), (a - 0.04, b - 0.035, H - 0.12, 0, 3.0),
            (a - 0.09, b - 0.07, H - 0.33, 0, 2.6), (a - 0.17, b - 0.12, H - 0.46, 0, 2.4), (0.22, 0.12, H - 0.48, 0, 2.2), (0, 0, H - 0.482)]
    P["ceramic"].append(sloft("tub", prof, 160, 3.6))
    _waste(P, "waste", H - 0.481, 0.035)
    return P


def shower_pivot_door(W=0.90, H=2.00, t=0.008, f=0.022):
    """Pivot shower door for an alcove: glass in a slim metal frame with one transom bar,
    wall profiles both sides, top and bottom pivots, vertical bar handle."""
    P = {"glass": [], "metal": []}
    wp = 0.02                                                            # wall profiles
    dw = W - 2 * wp - 0.008
    for sx in (-1, 1):
        P["metal"].append(_rbox(f"wprof{sx}", wp, 0.03, H, (sx * (W / 2 - wp / 2), 0, 0), 0.0015))
    x0, z0 = -dw / 2, 0.012
    outer = sbox(x0, z0, x0 + dw, H - 0.01)
    inner = sbox(x0 + f, z0 + f, x0 + dw - f, H - 0.01 - f)
    zt = 0.95
    frame = outer.difference(inner).union(sbox(x0 + f - 0.001, zt - f / 2, x0 + dw - f + 0.001, zt + f / 2))
    P["metal"].append(_ext_xz("frame", frame, -0.012, 0.012, bevel=0.0008))
    for zz0, zz1 in ((z0 + f, zt - f / 2), (zt + f / 2, H - 0.01 - f)):
        P["glass"].append(_rbox(f"pane{zz0:.2f}", dw - 2 * f + 0.006, t, zz1 - zz0 + 0.006, (0, 0, zz0 - 0.003), 0.001))
    xp = x0 + dw * 0.22                                                  # pivot set in from the hinge side
    P["metal"].append(pc.cyl("pivb", 0.012, 0.012, (xp, 0, 0.0), 32, 0.001))
    P["metal"].append(pc.cyl("pivt", 0.012, 0.012, (xp, 0, H - 0.012), 32, 0.001))
    xh = x0 + dw - 0.08
    P["metal"].append(_rod("handle", (xh, -0.06, 0.80), (xh, -0.06, 1.25), 0.01))
    for z in (0.85, 1.20):
        P["metal"].append(_rod(f"hs{z}", (xh, -0.06, z), (xh, -0.012, z), 0.006))
    return P


def mixer_wall_cross(spread=0.20, reach=0.19):
    """Wall-mounted three-hole basin mixer: centre spout, two cross-handle valves on round
    plates (concealed bodies)."""
    P = {"metal": []}
    m = P["metal"]
    z = 0.06
    m.append(_diskY("sfl", 0.028, 0.008, -0.008, 0, z))
    pts = [(0, -0.008, z), (0, -reach * 0.7, z), (0, -reach * 0.92, z - 0.012), (0, -reach, z - 0.04)]
    m.append(pc.tube("spout", [(0, -0.008, z), (0, -reach * 0.65, z), (0, -reach * 0.85, z - 0.004), (0, -reach * 0.97, z - 0.022), (0, -reach, z - 0.045)],
                     [0.0095] * 5, ring=24))
    m.append(_rod("aer", (0, -reach, z - 0.04), (0, -reach, z - 0.055), 0.0105))
    for sx in (-1, 1):
        x = sx * spread / 2
        m.append(_diskY(f"fl{sx}", 0.026, 0.008, -0.008, x, z))
        m.append(_rod(f"hub{sx}", (x, -0.008, z), (x, -0.047, z), 0.011))
        for k in range(2):                                              # two through-bars make the cross
            a = math.radians(45 + 90 * k)
            t0 = (x - 0.032 * math.cos(a), -0.045, z - 0.032 * math.sin(a))
            t1 = (x + 0.032 * math.cos(a), -0.045, z + 0.032 * math.sin(a))
            m.append(_rod(f"arm{sx}{k}", t0, t1, 0.0042))
            for j, tip in enumerate((t0, t1)):
                m.append(pc.sphere(f"ball{sx}{k}{j}", 0.0062, tip, 16))
        m.append(pc.cyl(f"cap{sx}", 0.008, 0.004, (0, 0, 0), 24, 0.0005))
        _rot([m[-1]], "x", 90); _move([m[-1]], (x, -0.05, z))
    return P


def shower_wall_arm(head=0.15, arm=0.40, drop=1.05):
    """Concealed thermostatic shower set: round trim plate with two knobs (valve body in the
    wall), wall arm and round 300 mm rain head `drop` above the plate."""
    P = {"metal": [], "head": []}
    m = P["metal"]
    m.append(_diskY("plate", 0.085, 0.008, -0.008, 0, 0.085, 96, 0.0015))
    for sx in (-1, 1):
        m.append(pc.cyl(f"knob{sx}", 0.022, 0.034, (0, 0, 0), 48, 0.002))
        _rot([m[-1]], "x", 90); _move([m[-1]], (sx * 0.04, -0.008, 0.085))
    zt = 0.085 + drop
    m.append(_diskY("afl", 0.032, 0.01, -0.01, 0, zt))
    m.append(_rod("arm", (0, -0.01, zt), (0, -arm + 0.02, zt), 0.011))
    m.append(_rod("drop", (0, -arm + 0.02, zt + 0.0), (0, -arm + 0.02, zt - 0.03), 0.011))
    hz = zt - 0.045
    P["head"].append(pc.lathe("head", [(0, hz - 0.004), (head - 0.004, hz - 0.004), (head, hz - 0.001), (head, hz + 0.006),
                                       (head - 0.012, hz + 0.01), (0.03, hz + 0.014), (0, hz + 0.016)], 96))
    _move([P["head"][-1]], (0, -arm + 0.02, 0))
    return P


def hand_shower_set(H=0.32):
    """Wall outlet elbow with integrated hand-shower holder, 1.5 m hose, round hand shower."""
    P = {"metal": []}
    m = P["metal"]
    m.append(_rbox("plate", 0.05, 0.012, 0.11, (0, -0.006, 0.0), 0.006))
    m.append(_rod("outlet", (0, -0.012, 0.02), (0, -0.04, 0.02), 0.0085))
    m.append(_rbox("cradle", 0.04, 0.035, 0.03, (0, -0.03, 0.075), 0.008))
    zs = 0.09
    hs = sloft("hand", [(0, 0, zs - 0.16, -0.05), (0.0115, 0.0115, zs - 0.158, -0.05), (0.0125, 0.0125, zs + 0.0, -0.05),
                        (0.036, 0.036, zs + 0.06, -0.05), (0.037, 0.037, zs + 0.078, -0.05), (0, 0, zs + 0.08, -0.05)], 64, 2.0)
    m.append(hs)
    m.append(_hose("hose", [(0, -0.04, 0.02), (0.0, -0.06, -0.005), (0.06, -0.07, -0.18), (0.03, -0.065, -0.30),
                            (-0.04, -0.06, -0.20), (0, -0.05, zs - 0.16)], 0.0085))
    _move(m, (0, 0, 0.31))
    return P


def drain_square(S=0.15, t=0.004):
    """Square tile-insert shower drain: brushed frame with a recessed tray that takes the
    floor tile, so only a thin perimeter slot shows."""
    P = {"metal": [], "tile": []}
    ring = sbox(-S / 2, -S / 2, S / 2, S / 2).difference(sbox(-S / 2 + 0.006, -S / 2 + 0.006, S / 2 - 0.006, S / 2 - 0.006))
    P["metal"].append(_ext("frame", ring, 0.0, t, bevel=0.0004))
    P["tile"].append(_rbox("insert", S - 0.02, S - 0.02, t - 0.0008, (0, 0, 0.0), 0.0006))
    return P


# ================================================================== FURNITURE
def vanity_fluted(W=1.20, D=0.48, H=0.50, top_t=0.02):
    """Wall-hung vanity with fluted walnut fronts (two full-width drawers) and a stone top
    for one or two vessel basins."""
    P = {"wood": [], "top": []}
    hb = H - top_t
    P["wood"].append(_rbox("carcass", W - 0.004, D - 0.03, hb - 0.002, (0, 0.015, 0), 0.0015))
    yf = -D / 2 + 0.008
    for i, (z0, z1) in enumerate(((0.0015, hb * 0.5 - 0.0015), (hb * 0.5 + 0.0015, hb - 0.0035))):
        P["wood"].append(_fluted_front(f"front{i}", -W / 2, W / 2, z0, z1, yf, 0.02, 0.026, 0.006))
    P["top"].append(_rbox("top", W, D, top_t, (0, 0, hb), 0.002))
    return P


def vanity_open_shelf(W=0.90, D=0.46, H=0.55, top_t=0.03):
    """Floating vanity: oak drawer box under a thick stone top, open slatted shelf below."""
    P = {"wood": [], "top": []}
    zt = H - top_t
    side = 0.025
    for sx in (-1, 1):
        P["wood"].append(_rbox(f"side{sx}", side, D - 0.02, zt, (sx * (W / 2 - side / 2), 0.01, 0), 0.0015))
    xi = W / 2 - side - 0.001
    P["wood"].append(_rbox("box", 2 * xi, D - 0.05, 0.20, (0, 0.025, zt - 0.20), 0.0015))
    P["wood"].append(_rbox("front", 2 * xi - 0.004, 0.02, 0.195, (0, -D / 2 + 0.01 + 0.01, zt - 0.199), 0.0015))
    P["wood"].append(_rbox("pullcut", 0.18, 0.004, 0.012, (0, -D / 2 + 0.0085, zt - 0.02), 0.002))
    n = 7; gap = 0.012; sw = (D - 0.03 - (n - 1) * gap) / n
    for i in range(n):
        y = -D / 2 + 0.02 + sw / 2 + i * (sw + gap)
        P["wood"].append(_rbox(f"slat{i}", 2 * xi, sw, 0.02, (0, y, 0.0), 0.002))
    P["wood"].append(_rbox("back", 2 * xi, 0.012, zt - 0.20 - 0.02, (0, D / 2 - 0.006 + 0.004, 0.02), 0.0015))
    P["top"].append(_rbox("top", W, D, top_t, (0, 0, zt), 0.003))
    return P


def counter_trough(W=1.20, D=0.48, H=0.16, tw=0.90, td=0.32):
    """Floating stone counter with a carved trough basin (one centre waste)."""
    P = {"stone": [], "metal": []}
    a, b, ta, tb, dy = W / 2, D / 2, tw / 2, td / 2, -0.025
    P["stone"].append(sloft("slab", [(0, 0, 0), (a - 0.01, b - 0.01, 0, 0, 16), (a, b, 0.008, 0, 16), (a, b, H - 0.003, 0, 16),
                                     (a - 0.003, b - 0.003, H, 0, 16), (ta, tb, H, dy, 10), (ta - 0.004, tb - 0.004, H - 0.006, dy, 9),
                                     (ta - 0.008, tb - 0.01, H - 0.085, dy, 7), (ta - 0.03, tb - 0.03, H - 0.105, dy, 5),
                                     (ta - 0.07, tb - 0.06, H - 0.11, dy, 4), (0, 0, H - 0.11, dy)], 192, 12))
    _waste(P, "waste", H - 0.1095, 0.032, 0.0, dy)
    return P


def column_fluted(W=0.35, D=0.33, H=1.60):
    """Wall-hung tall column with a full-height fluted walnut door (shelves not modelled)."""
    P = {"wood": []}
    P["wood"].append(_rbox("carcass", W - 0.004, D - 0.03, H, (0, 0.015, 0), 0.0015))
    P["wood"].append(_fluted_front("door", -W / 2, W / 2, 0.0015, H - 0.0015, -D / 2 + 0.008, 0.02, 0.025, 0.006))
    return P


def stool_drum(R=0.17, H=0.45):
    """Solid-teak drum stool, turned hourglass profile with two carved grooves, oiled."""
    P = {"wood": []}
    prof = [(0, 0), (R - 0.01, 0), (R, 0.008), (R, 0.04), (R - 0.006, 0.046), (R - 0.006, 0.052), (R - 0.002, 0.058),
            (R * 0.80, 0.16), (R * 0.70, H / 2), (R * 0.80, H - 0.16), (R - 0.002, H - 0.058), (R - 0.006, H - 0.052),
            (R - 0.006, H - 0.046), (R, H - 0.04), (R, H - 0.006), (R - 0.008, H), (0, H)]
    P["wood"].append(pc.lathe("drum", prof, 96))
    return P


def ladder_lean(W=0.45, H=1.70, n=5, lean_deg=10.0):
    """Leaning towel ladder in solid teak: two flat rails, round rungs; top rests on the wall."""
    P = {"wood": []}
    L = H / math.cos(math.radians(lean_deg))
    rw, rt = 0.045, 0.024
    objs = []
    for sx in (-1, 1):
        o = _rbox(f"rail{sx}", rt, rw, L, (sx * (W / 2 - rt / 2), 0, 0), 0.004)
        objs.append(o)
    for i in range(n):
        s = 0.25 + i * (L - 0.40) / (n - 1)
        objs.append(_rod(f"rung{i}", (-W / 2 + rt - 0.004, 0, s), (W / 2 - rt + 0.004, 0, s), 0.013))
    _rot(objs, "x", -lean_deg)                                           # top leans back toward the wall (+Y)
    _move(objs, (0, 0, 0.5 * rw * math.sin(math.radians(lean_deg)) + 0.0005))   # rail toes back on the floor
    P["wood"] += objs
    return P


def basket_lidded(R=0.20, H=0.48):
    """Woven seagrass laundry basket with lid, slight taper, rolled rim."""
    P = {"weave": []}
    t = 0.012
    body = [(0, 0), (R * 0.88 - 0.01, 0), (R * 0.88, 0.012), (R, H - 0.03), (R + 0.006, H - 0.02), (R + 0.006, H - 0.008),
            (R - 0.002, H - 0.004), (R - t, H - 0.02), (R * 0.88 - t, 0.02), (0, 0.02)]
    P["weave"].append(pc.lathe("body", body, 96))
    zl = H - 0.004
    lid = [(0, zl + 0.045), (0.03, zl + 0.045), (0.034, zl + 0.03), (0.06, zl + 0.03), (R * 0.6, zl + 0.022), (R + 0.012, zl + 0.004),
           (R + 0.014, zl - 0.018), (R + 0.006, zl - 0.02), (R + 0.004, zl - 0.002), (R * 0.6, zl + 0.012), (0, zl + 0.016)]
    P["weave"].append(pc.lathe("lid", lid, 96))
    return P


def bath_caddy(L=0.75, Wd=0.22, t=0.018):
    """Teak bath caddy that spans the bath rim: slatted top, two cross battens with
    rubber-tipped stops inside the rim."""
    P = {"wood": []}
    n, gap = 4, 0.01
    sw = (Wd - (n - 1) * gap) / n
    zb = 0.02
    for i in range(n):
        P["wood"].append(_rbox(f"slat{i}", L, sw, t, (0, -Wd / 2 + sw / 2 + i * (sw + gap), zb), 0.003))
    for sx in (-1, 1):
        P["wood"].append(_rbox(f"batten{sx}", 0.04, Wd - 0.01, zb, (sx * 0.20, 0, 0), 0.003))
    P["wood"].append(_rbox("lip", L * 0.42, 0.016, 0.03, (0.12, -Wd / 2 + sw + gap / 2 + 0.002, zb + t - 0.002), 0.003))
    return P


def duckboard(W=0.80, D=0.50, t=0.022, bh=0.02):
    """Teak duckboard bath mat: slats on two battens."""
    P = {"wood": []}
    n, gap = 7, 0.01
    sw = (D - (n - 1) * gap) / n
    for i in range(n):
        P["wood"].append(_rbox(f"slat{i}", W, sw, t, (0, -D / 2 + sw / 2 + i * (sw + gap), bh), 0.003))
    for sx in (-1, 1):
        P["wood"].append(_rbox(f"batten{sx}", 0.05, D - 0.04, bh, (sx * (W / 2 - 0.10), 0, 0), 0.003))
    return P


# ================================================================== MIRRORS / DECOR
def _framed_mirror(P, outline, f, t):
    ring = outline.difference(outline.buffer(-f, 64))
    P["frame"].append(_ext_xz("frame", ring, -t / 2, t / 2, bevel=0.0012))
    inner = outline.buffer(-f + 0.0004, 64)
    P["glass"].append(_ext_xz("mirror", inner, -t / 2 + 0.006, -t / 2 + 0.011))
    P["frame"].append(_ext_xz("backer", inner, t / 2 - 0.005, t / 2 - 0.0005))


def mirror_arch(W=0.60, H=1.00, f=0.016, t=0.028):
    """Arched (round-headed) mirror in a slim metal frame."""
    P = {"glass": [], "frame": []}
    _framed_mirror(P, _arch(W, H), f, t)
    return P


def mirror_pill(W=0.50, H=1.00, f=0.016, t=0.028):
    """Capsule (pill-shaped) mirror in a slim metal frame."""
    P = {"glass": [], "frame": []}
    _framed_mirror(P, _pill(W, H), f, t)
    return P


def accessory_stone():
    """Stone bathroom set: soap dispenser with metal pump, tumbler and soap dish."""
    P = {"stone": [], "metal": []}
    P["stone"].append(pc.lathe("disp", [(0, 0), (0.035, 0), (0.037, 0.006), (0.037, 0.13), (0.033, 0.14), (0.012, 0.142), (0, 0.142)], 64))
    _move([P["stone"][-1]], (-0.08, 0, 0))
    P["metal"].append(_rod("stem", (-0.08, 0, 0.142), (-0.08, 0, 0.165), 0.0065))
    P["metal"].append(pc.tube("nozzle", [(-0.08, 0, 0.165), (-0.08, 0, 0.172), (-0.08, -0.01, 0.176), (-0.08, -0.04, 0.176)], [0.006] * 4, ring=16))
    P["stone"].append(pc.lathe("tumbler", [(0, 0), (0.036, 0), (0.038, 0.004), (0.038, 0.105), (0.033, 0.105), (0.031, 0.012), (0, 0.012)], 64))
    P["stone"].append(sloft("dish", [(0, 0, 0), (0.055, 0.038, 0), (0.06, 0.042, 0.006), (0.06, 0.042, 0.022), (0.056, 0.038, 0.024),
                                     (0.048, 0.03, 0.014), (0, 0, 0.012)], 64, 2.6))
    _move([P["stone"][-1]], (0.1, -0.01, 0))
    return P


def candle_trio():
    """Three stone pillar holders of different heights with ivory pillar candles."""
    P = {"stone": [], "wax": []}
    for i, (x, y, h, r) in enumerate(((-0.075, 0.0, 0.08, 0.042), (0.0, 0.03, 0.14, 0.042), (0.075, -0.01, 0.11, 0.042))):
        P["stone"].append(pc.lathe(f"hold{i}", [(0, 0), (r - 0.003, 0), (r, 0.004), (r, h - 0.003), (r - 0.003, h), (r - 0.008, h),
                                                (r - 0.008, h - 0.008), (0, h - 0.008)], 64))
        P["wax"].append(pc.lathe(f"cand{i}", [(0, h - 0.008), (0.032, h - 0.008), (0.032, h + 0.07), (0.029, h + 0.073), (0.006, h + 0.068), (0, h + 0.069)], 48))
        _move([P["stone"][-1], P["wax"][-1]], (x, y, 0))
    return P


def robe_hooks(spacing=0.15):
    """Pair of robe hooks: round rose, upturned arm with a ball end."""
    P = {"metal": []}
    for sx in (-1, 1):
        x = sx * spacing / 2
        P["metal"].append(_diskY(f"rose{sx}", 0.02, 0.008, -0.008, x, 0.03))
        P["metal"].append(pc.tube(f"arm{sx}", [(x, -0.008, 0.03), (x, -0.04, 0.03), (x, -0.055, 0.036), (x, -0.062, 0.05)], [0.0065] * 4, ring=20))
        P["metal"].append(pc.sphere(f"ball{sx}", 0.0095, (x, -0.063, 0.055), 20))
    return P


# ================================================================== LIGHTING
def sconce_globe(R=0.07, reach=0.12):
    """IP44 wall light: round back plate, short arm, opal glass globe in a gallery."""
    P = {"metal": [], "glass": [], "bulb": []}
    zc = 0.06
    P["metal"].append(_diskY("plate", 0.055, 0.012, -0.012, 0, zc, 64, 0.002))
    P["metal"].append(pc.tube("arm", [(0, -0.012, zc), (0, -reach * 0.6, zc), (0, -reach, zc + 0.03)], [0.007] * 3, ring=20))
    zg = zc + 0.03
    P["metal"].append(pc.lathe("gallery", [(0, zg), (0.03, zg), (0.032, zg + 0.012), (0.026, zg + 0.012), (0.022, zg + 0.004), (0, zg + 0.004)], 48))
    _move([P["metal"][-1]], (0, -reach, 0))
    g0 = zg + 0.006
    glob = pc.lathe("globe", [(0.02, g0)] + [(R * math.sin(math.radians(a)), g0 + R - R * math.cos(math.radians(a))) for a in range(20, 181, 10)][:-1]
                    + [(0, g0 + 2 * R)] , 64)
    P["glass"].append(glob); _move([glob], (0, -reach, 0))
    P["bulb"].append(pc.sphere("bulb", 0.022, (0, -reach, g0 + R * 0.9), 24))
    return P


# ================================================================== ARCHITECTURAL
def niche_arch(W=0.40, H=0.60, D=0.10, sill=0.02):
    """Arched recessed shower niche, tiled, with a projecting stone sill."""
    P = {"tile": [], "stone": []}
    inner = _arch(W, H)
    outer = inner.buffer(0.02, 64)
    P["tile"].append(_ext_xz("liner", outer.difference(inner), -D / 2, D / 2 - 0.012))
    P["tile"].append(_ext_xz("back", outer, D / 2 - 0.0115, D / 2))           # 0.5 mm into the liner: no coincident faces
    P["stone"].append(_rbox("sill", W + 0.04, D + sill, 0.022, (0, -sill / 2, -0.02), 0.0015))   # top 2 mm above the liner floor
    _move(P["tile"] + P["stone"], (0, 0, 0.02))                          # sill underside at z = 0
    return P


def bench_built(W=1.20, D=0.40, H=0.45, top_t=0.03):
    """Built-in shower bench: tiled block-work body under a solid stone top with a 20 mm
    front overhang."""
    P = {"tile": [], "stone": []}
    P["tile"].append(_rbox("body", W, D - 0.02, H - top_t, (0, 0.01, 0), 0.002))
    P["stone"].append(_rbox("top", W, D, top_t, (0, 0, H - top_t), 0.003))
    return P
