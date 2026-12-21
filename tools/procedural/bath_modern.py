"""Procedural modern bathroom pieces (batch 16). Every function returns {slot: [objects]} in
metres, Z up, front -Y; wall-mounted pieces have the wall at +Y, ceiling pieces the ceiling
at the top. Wall-hung pieces are modelled at their own size (z = 0 at their underside); the
mounting height is given in the spec text and set by the room layout.
Sanitaryware bodies are lofts of superellipse rings (sloft), the way such pieces are drawn
in CAD: a ring per height, outside going up, over the rim, inside coming down.
Designs are original to this library; sizes follow common European/GCC sanitaryware
(EN 997 / EN 14688 installation dimensions)."""
import bpy, bmesh, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from warm_living import _soft, _ext
from classic_living import _rot, _move


# ---------------------------------------------------------------- helpers
def _ring_pts(a, b, z, n, segs, egg, dy):
    t = np.linspace(0, 2 * np.pi, segs, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    x = a * np.sign(c) * np.abs(c) ** (2.0 / n)
    y = b * np.sign(s) * np.abs(s) ** (2.0 / n)
    if egg and b > 0: x = x * (1 - egg * np.clip(-y / b, 0, 1) ** 1.5)   # front half narrows by `egg`; back half full width
    return np.stack([x, y + dy, np.full(segs, z)], 1)


def _pole_rings(prof, k=6):
    """Insert rings between a pole and its neighbour ring (linear in a, b, z, dy), so the
    cap is quads with even normals instead of one fan of long thin triangles (which
    shades as a pinwheel on a glossy surface)."""
    def full(p): return (p[0], p[1], p[2], p[3] if len(p) > 3 else 0.0) + ((p[4],) if len(p) > 4 else ())
    P = [full(p) for p in prof]; out = []
    for i, p in enumerate(P):
        out.append(p)
        if i + 1 < len(P):
            q = P[i + 1]
            if (p[0] < 1e-7) != (q[0] < 1e-7):                      # pole -> ring or ring -> pole
                ring, pole = (q, p) if p[0] < 1e-7 else (p, q)
                fr = [j / k for j in range(1, k)] if p[0] < 1e-7 else [1 - j / k for j in range(1, k)]
                for f in fr:                                         # f = share of the ring
                    out.append(tuple(pole[m] + (ring[m] - pole[m]) * f for m in range(4)) + ring[4:])
    return out


def sloft(name, prof, segs=96, n=2.0, egg=0.0, smooth_angle=50):
    """Loft of superellipse rings. prof: [(a, b, z[, dy[, n]]), ...]; a = half-width (x),
    b = half-depth (y). a = 0 is a pole. Like pc.lathe: outside going up, inside going
    down; a profile from pole to pole (or ending where it starts) gives a closed solid."""
    verts, faces, rings = [], [], []
    prof = _pole_rings(prof)
    for p in prof:
        a, b, z = p[0], p[1], p[2]
        dy = p[3] if len(p) > 3 else 0.0
        nn = p[4] if len(p) > 4 else n
        if a < 1e-7:
            rings.append([len(verts)]); verts.append((0.0, dy, z))
        else:
            ids = list(range(len(verts), len(verts) + segs))
            verts += [tuple(v) for v in _ring_pts(a, b, z, nn, segs, egg, dy)]
            rings.append(ids)
    for A, B in zip(rings[:-1], rings[1:]):
        if len(A) == 1 and len(B) == 1: continue
        for k in range(segs):
            k1 = (k + 1) % segs
            if len(A) == 1: faces.append((B[k1], B[k], A[0]))
            elif len(B) == 1: faces.append((A[k], A[k1], B[0]))
            else: faces.append((A[k], A[k1], B[k1], B[k]))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = pc.link(name, me)
    closed = (len(rings[0]) == 1 and len(rings[-1]) == 1) or tuple(prof[0]) == tuple(prof[-1])
    pc.clean(o, recalc=closed)
    return pc.smooth(o, smooth_angle)


def _rod(name, p0, p1, r, ring=24):
    return pc.tube(name, [p0, p1], [r, r], ring=ring)


def _rbox(name, W, D, H, loc, r=0.004, segs=3):
    """Rounded box with its base at loc[2]."""
    o = pc.box(name, (W, D, H), (loc[0], loc[1], loc[2] + H / 2), min(r, W / 2.2, D / 2.2, H / 2.2), segs)
    pc.apply_tf(o)
    return pc.smooth(o, 20)          # bevel steps of 30 deg stay sharp: big faces shade perfectly flat (glass!)


def _diskY(name, r, t, y0, x=0.0, z=0.0, verts=64, bevel=0.0015):
    """Disc facing -Y: front face at y0, back at y0 + t."""
    o = pc.cyl(name, r, t, (0, 0, 0), verts, bevel)
    _rot([o], "x", 90); _move([o], (x, y0 + t / 2 + 0.0, z))
    # cyl spans z 0..t before rotation; rotated +90 about X it spans y -t..0 -> shift
    _move([o], (0, t / 2, 0))
    return o


def _plate(name, W, H, t, y0, z0, x=0.0, r=0.004):
    """Upright plate on the wall plane: front face y0, back y0 + t, base z0."""
    return _rbox(name, W, t, H, (x, y0 + t / 2, z0), r)


def _ext_xz(name, geom, y0, y1, bevel=0.0):
    """Extrude an XZ shape between y0 (front) and y1."""
    return pc.extrude(name, geom, y1 - y0, "XZ", (y0 + y1) / 2, bevel=bevel)


def _arc(c, r, a0, a1, n=12, plane="yz"):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        if plane == "yz": pts.append((c[0], c[1] + r * math.cos(a), c[2] + r * math.sin(a)))
        else: pts.append((c[0] + r * math.cos(a), c[1], c[2] + r * math.sin(a)))
    return pts


def _waste(P, name, z, r=0.032, x=0.0, y=0.0, slot="metal"):
    """Click-clack basin / bath waste cap (domed disc)."""
    P[slot].append(pc.lathe(name, [(0, z), (r, z), (r, z + 0.003), (r * 0.8, z + 0.006), (0, z + 0.0075)], 48))
    if x or y: _move([P[slot][-1]], (x, y, 0))


def _hose(name, pts, r=0.0075):
    """Smooth hose through control points (Catmull-Rom)."""
    P = [np.array(p, float) for p in pts]
    out = []
    for i in range(len(P) - 1):
        p0 = P[max(i - 1, 0)]; p1 = P[i]; p2 = P[i + 1]; p3 = P[min(i + 2, len(P) - 1)]
        for t in np.linspace(0, 1, 12, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-1])
    return pc.tube(name, [tuple(p) for p in out], [r] * len(out), ring=16)


# ================================================================== SANITARYWARE
def _wc_pan(P, H, floor, W=0.36, D=0.54, rim_z=None):
    """WC pan, back (wall) at +Y. floor=True: pedestal to the floor (back-to-wall);
    False: wall-hung shell. Rimless bowl. Returns the rim height."""
    a, b = W / 2, D / 2
    egg = 0.16                                                          # front narrower
    if floor:
        out = [(0, 0, 0.0, 0.06), (0.105, 0.17, 0.0, 0.06), (0.112, 0.18, 0.012, 0.06), (0.125, 0.20, 0.08, 0.055),
               (0.15, 0.235, 0.20, 0.035), (0.172, 0.26, 0.30, 0.012), (a, b, H - 0.03, 0.0), (a, b, H - 0.008, 0.0)]
    else:
        out = [(0, 0, 0.0, 0.07), (0.095, 0.16, 0.0, 0.07), (0.135, 0.215, 0.025, 0.05), (0.16, 0.245, 0.09, 0.025),
               (0.174, 0.262, 0.18, 0.008), (a, b, H - 0.03, 0.0), (a, b, H - 0.008, 0.0)]
    rim = [(a - 0.003, b - 0.003, H - 0.001, 0.0), (a - 0.012, b - 0.012, H, 0.0), (a - 0.024, b - 0.024, H - 0.002, 0.0)]
    bowl = [(a - 0.032, b - 0.034, H - 0.012, -0.004), (a - 0.045, b - 0.06, H - 0.06, -0.015), (a - 0.07, b - 0.10, H - 0.13, -0.035),
            (0.055, 0.08, H - 0.19, -0.05), (0.036, 0.05, H - 0.22, -0.05), (0, 0, H - 0.23, -0.05)]
    P["ceramic"].append(sloft("pan", out + rim + bowl, 128, 2.6, egg))
    return H


def _seat_lid(P, H, W=0.36, D=0.54):
    """Slim soft-close seat and closed lid (duroplast), hinges at the back."""
    a, b, egg = W / 2 - 0.004, D / 2 - 0.02, 0.16
    z0 = H + 0.0015
    P["seat"].append(sloft("seat", [(a - 0.06, b - 0.08, z0, -0.012), (a, b, z0, -0.012), (a, b, z0 + 0.012, -0.012),
                                    (a - 0.06, b - 0.08, z0 + 0.012, -0.012), (a - 0.06, b - 0.08, z0, -0.012)], 128, 2.6, egg))
    z1 = z0 + 0.0135
    P["seat"].append(sloft("lid", [(0, 0, z1, -0.016), (a + 0.002, b, z1, -0.016), (a + 0.002, b, z1 + 0.014, -0.016),
                                   (a - 0.008, b - 0.008, z1 + 0.026, -0.016), (0, 0, z1 + 0.03, -0.016)], 128, 2.6, egg))
    for sx in (-1, 1):
        P["metal"].append(_rod(f"hinge{sx}", (sx * 0.075 - 0.016, b - 0.006, z1 + 0.004), (sx * 0.075 + 0.016, b - 0.006, z1 + 0.004), 0.0085))


def wc_wall_hung(W=0.36, D=0.54, H=0.35):
    """Rimless wall-hung WC pan with slim soft-close seat and lid."""
    P = {"ceramic": [], "seat": [], "metal": []}
    _wc_pan(P, H, False, W, D); _seat_lid(P, H, W, D)
    return P


def wc_floor_btw(W=0.36, D=0.58, H=0.40):
    """Rimless back-to-wall floor-standing WC pan (concealed cistern) with seat and lid."""
    P = {"ceramic": [], "seat": [], "metal": []}
    _wc_pan(P, H, True, W, D); _seat_lid(P, H, W, D)
    return P


def flush_plate(W=0.246, H=0.165, t=0.012):
    """Dual-flush plate for a concealed cistern, two rectangular buttons."""
    P = {"metal": [], "button": []}
    P["metal"].append(_plate("plate", W, H, t - 0.004, -t / 2 + 0.004, 0, r=0.003))
    for sx, bw in ((-1, 0.10), (1, 0.10)):
        P["button"].append(_rbox(f"btn{sx}", bw, 0.006, H - 0.03, (sx * (bw / 2 + 0.005), -t / 2 + 0.0025, 0.015), 0.0025))
    return P


def shattaf(H=0.30):
    """Hand bidet sprayer (shattaf): wall stop-valve elbow, braided hose, holder and spray head."""
    P = {"metal": []}
    m = P["metal"]
    zv = 0.06                                                           # valve height within the item
    m.append(_diskY("vflange", 0.026, 0.008, 0.0, 0.0, zv))
    m.append(_rod("vbody", (0, 0.0, zv), (0, -0.045, zv), 0.012))
    m.append(_rod("vknob", (0, -0.03, zv), (0, -0.03, zv + 0.028), 0.006))
    m.append(_rbox("vlever", 0.012, 0.03, 0.006, (0, -0.042, zv + 0.026), 0.002))
    m.append(_rod("vout", (0, -0.045, zv), (0, -0.045, zv - 0.03), 0.009))
    # holder at x = 0.09: wall disc + cradle
    xh, zh = 0.09, 0.20
    m.append(_diskY("hflange", 0.022, 0.008, 0.0, xh, zh))
    m.append(_rod("harm", (xh, 0.0, zh), (xh, -0.04, zh), 0.007))
    m.append(_rbox("hcradle", 0.034, 0.02, 0.012, (xh, -0.048, zh - 0.006), 0.004))
    # spray head resting in the cradle, nozzle up and forward
    hs = sloft("head", [(0, 0, zh - 0.06, -0.048), (0.0095, 0.0095, zh - 0.058, -0.048), (0.0105, 0.0105, zh + 0.01, -0.048),
                        (0.0135, 0.011, zh + 0.04, -0.049), (0.016, 0.0115, zh + 0.07, -0.05), (0.0155, 0.011, zh + 0.084, -0.051),
                        (0.012, 0.009, zh + 0.09, -0.052), (0, 0, zh + 0.092, -0.052)], 48, 2.6)
    tr = _rbox("trigger", 0.008, 0.012, 0.03, (0, -0.048 - 0.012, zh + 0.025), 0.003)
    _move([hs, tr], (xh, 0, 0)); m += [hs, tr]
    m.append(_hose("hose", [(0, -0.045, zv - 0.03), (0.0, -0.05, zv - 0.06), (0.03, -0.05, 0.0), (0.075, -0.05, 0.02),
                            (xh, -0.048, zh - 0.065)], 0.0075))
    return P


def basin_vessel_round(R=0.21, H=0.14):
    """Round countertop (vessel) basin, thin 6 mm rim, with click-clack waste."""
    P = {"ceramic": [], "metal": []}
    P["ceramic"].append(pc.lathe("bowl", [(0, 0), (0.11, 0), (0.15, 0.008), (0.185, 0.035), (R - 0.004, 0.09), (R, H - 0.01),
                                          (R, H - 0.002), (R - 0.003, H), (R - 0.006, H - 0.002), (R - 0.008, H - 0.012),
                                          (R - 0.016, 0.08), (0.15, 0.035), (0.08, 0.016), (0.038, 0.013), (0, 0.013)], 128))
    _waste(P, "waste", 0.0135)
    return P


def basin_vessel_rect(W=0.55, D=0.38, H=0.12):
    """Rectangular countertop (vessel) basin with soft corners, thin walls, flat bottom."""
    P = {"ceramic": [], "metal": []}
    a, b = W / 2, D / 2
    P["ceramic"].append(sloft("bowl", [(0, 0, 0), (a - 0.05, b - 0.05, 0, 0, 6), (a - 0.01, b - 0.01, 0.008, 0, 7), (a, b, 0.03, 0, 8),
                                        (a, b, H - 0.004), (a - 0.003, b - 0.003, H), (a - 0.007, b - 0.007, H - 0.002),
                                        (a - 0.008, b - 0.008, H - 0.012), (a - 0.009, b - 0.009, 0.04, 0, 8),
                                        (a - 0.03, b - 0.03, 0.016, 0, 6), (a - 0.08, b - 0.08, 0.012, 0, 5), (0, 0, 0.012)], 128, 8))
    _waste(P, "waste", 0.0123)
    return P


def _wallbasin_body(P, W, D, H, z0=0.0, slot="ceramic", back_y=None):
    """Wall-hung / furniture basin: slab block with a soft rectangular bowl and a tap deck
    at the back (one tap hole)."""
    a, b = W / 2, D / 2
    yb = 0.03                                                           # bowl centre pushed forward of the deck
    P[slot].append(sloft("basin", [(0, 0, z0 + 0.004), (a - 0.01, b - 0.01, z0, 0, 10), (a, b, z0 + 0.01, 0, 10),
                                   (a, b, z0 + H - 0.006, 0, 10), (a - 0.004, b - 0.004, z0 + H, 0, 10),
                                   (a - 0.03, b - 0.03, z0 + H, 0, 10),
                                   (a - 0.05, b - 0.07, z0 + H - 0.004, -yb, 6), (a - 0.06, b - 0.08, z0 + H - 0.03, -yb, 5),
                                   (a - 0.09, b - 0.10, z0 + H - 0.10, -yb, 4), (0.08, 0.05, z0 + H - 0.125, -yb, 3),
                                   (0, 0, z0 + H - 0.13, -yb)], 128, 10))
    _waste(P, "waste", z0 + H - 0.1295, 0.032, 0.0, -yb)
    P["metal"].append(pc.cyl("taphole", 0.018, 0.0006, (0, b - 0.06, z0 + H - 0.0002), 32, 0))   # chrome hole cover / escutcheon


def basin_wall_hung(W=0.60, D=0.42, H=0.16):
    """Wall-hung basin (or for furniture), slim 10 mm rim, tap deck with one tap hole."""
    P = {"ceramic": [], "metal": []}
    _wallbasin_body(P, W, D, H)
    return P


def basin_monolith(R=0.20, H=0.85):
    """Freestanding monolith basin: cast stone-resin column with the bowl in its top."""
    P = {"ceramic": [], "metal": []}
    P["ceramic"].append(pc.lathe("col", [(0, 0), (R - 0.03, 0), (R - 0.028, 0.004), (R - 0.03, 0.02), (R - 0.022, 0.40), (R - 0.004, H - 0.06),
                                         (R, H - 0.01), (R - 0.004, H), (R - 0.02, H), (R - 0.03, H - 0.01), (R - 0.05, H - 0.07),
                                         (0.08, H - 0.115), (0, H - 0.12)], 128))
    _waste(P, "waste", H - 0.1195)
    return P


def bath_freestanding(L=1.70, Wd=0.80, H=0.58):
    """Freestanding double-ended oval bath, cast stone resin, 20 mm rim, centre waste."""
    P = {"ceramic": [], "metal": []}
    a, b = L / 2, Wd / 2
    prof = [(0, 0, 0.0), (a - 0.17, b - 0.12, 0.0), (a - 0.15, b - 0.105, 0.008), (a - 0.11, b - 0.08, 0.05),
            (a - 0.05, b - 0.04, 0.20), (a - 0.012, b - 0.01, 0.42), (a, b, H - 0.01), (a - 0.004, b - 0.004, H),
            (a - 0.016, b - 0.016, H), (a - 0.02, b - 0.02, H - 0.006), (a - 0.03, b - 0.03, H - 0.08),
            (a - 0.07, b - 0.065, H - 0.30), (a - 0.14, b - 0.11, H - 0.44), (a - 0.22, b - 0.15, H - 0.48),
            (0.20, 0.12, H - 0.49), (0, 0, H - 0.492)]
    P["ceramic"].append(sloft("tub", prof, 160, 2.25))
    _waste(P, "waste", H - 0.491, 0.035)
    return P


def bath_built_in(L=1.70, Wd=0.75, H=0.56):
    """Built-in acrylic bath for an alcove, with a tiled front apron panel."""
    P = {"ceramic": [], "tile": [], "metal": []}
    a, b = L / 2, Wd / 2
    deck = H
    prof = [(0, 0, 0.09), (a - 0.20, b - 0.16, 0.09, 0, 4), (a - 0.06, b - 0.05, 0.12, 0, 6), (a - 0.03, b - 0.03, deck - 0.03, 0, 10),
            (a - 0.003, b - 0.003, deck - 0.022, 0, 12), (a, b, deck - 0.015, 0, 12), (a, b, deck - 0.003, 0, 12),
            (a - 0.003, b - 0.003, deck, 0, 12), (a - 0.05, b - 0.05, deck, 0, 8), (a - 0.06, b - 0.06, deck - 0.01, 0, 6),
            (a - 0.08, b - 0.07, deck - 0.30, 0, 4.5), (a - 0.14, b - 0.10, deck - 0.43, 0, 4), (0.25, 0.12, deck - 0.445, 0, 3),
            (0, 0, deck - 0.447)]
    P["ceramic"].append(sloft("tub", prof, 160, 10))
    _waste(P, "waste", deck - 0.446, 0.035, -(a - 0.30), 0)
    P["tile"].append(_rbox("apron", L, 0.025, deck - 0.026, (0, -b + 0.0125 - 0.0005, 0), 0.002))
    return P


def shower_tray(W=1.20, D=0.90, t=0.03):
    """Low-profile stone-resin shower tray, slate texture, linear drain along the back."""
    P = {"body": [], "metal": []}
    P["body"].append(_rbox("tray", W, D, t, (0, 0, 0), 0.004))
    g = sbox(-W / 2 + 0.12, -0.03, W / 2 - 0.12, 0.03)
    slots = unary_union([sbox(x - 0.0015, -0.02, x + 0.0015, 0.02) for x in np.arange(-W / 2 + 0.14, W / 2 - 0.13, 0.012)])
    grate = _ext("grate", g.difference(slots), t + 0.0003, t + 0.0033)
    _move([grate], (0, D / 2 - 0.08, 0)); P["metal"].append(grate)
    return P


def shower_walk_in(L=1.20, H=2.00, reach=0.90, t=0.008):
    """Walk-in shower screen: 8 mm toughened glass panel running out from the back wall,
    wall U-channel, and a stabiliser bar to the side wall. Panel at x = +reach/2."""
    P = {"glass": [], "metal": []}
    xg, yb = reach / 2, L / 2
    P["glass"].append(_rbox("panel", t, L - 0.012, H - 0.02, (xg, -0.006, 0.01), 0.0015))
    P["metal"].append(_rbox("uchan", 0.022, 0.012, H, (xg, yb - 0.006, 0), 0.001))
    zb, yb2 = H - 0.06, -L / 2 + 0.30
    P["metal"].append(_rod("bar", (xg - 0.012, yb2, zb), (-reach / 2 + 0.004, yb2, zb), 0.0095))
    P["metal"].append(_rbox("clamp", 0.03, 0.04, 0.03, (xg, yb2, zb - 0.015), 0.003))
    P["metal"].append(_rod("wflange", (-reach / 2, yb2, zb), (-reach / 2 + 0.006, yb2, zb), 0.02))
    P["metal"].append(_rbox("sill", 0.02, L - 0.012, 0.01, (xg, -0.006, 0.0), 0.0015))
    return P


def shower_corner(W=0.90, D=0.90, H=2.00, t=0.008, door=0.60):
    """Corner shower enclosure, walls at +X and +Y: hinged 8 mm glass door with a fixed
    panel on the front, fixed side panel on the left, matte hinges and a bar handle."""
    P = {"glass": [], "metal": []}
    a, b = W / 2, D / 2
    yf, xl = -b + t / 2, -a + t / 2
    fix = W - door - 0.012
    P["glass"].append(_rbox("fixf", fix, t, H - 0.01, (-a + 0.012 + fix / 2, yf, 0.005), 0.0015))
    P["glass"].append(_rbox("door", door - 0.012, t, H - 0.02, (a - door / 2 - 0.004, yf, 0.012), 0.0015))
    P["glass"].append(_rbox("side", t, D - 0.03, H - 0.01, (xl, 0.012, 0.005), 0.0015))
    xh = a - door + 0.004
    for z in (0.25, H - 0.25):
        P["metal"].append(_rbox(f"hinge{z:.2f}", 0.05, 0.022, 0.07, (xh - 0.01, yf, z - 0.035), 0.003))
    P["metal"].append(_rbox("clampc", 0.03, 0.03, 0.05, (-a + 0.012, -b + 0.012, H / 2), 0.003))
    for zz in (0.35, H - 0.35):
        P["metal"].append(_rbox(f"wclamp{zz:.2f}", 0.03, 0.03, 0.05, (xl + 0.002, b - 0.015, zz), 0.003))
        P["metal"].append(_rbox(f"wclampr{zz:.2f}", 0.03, 0.03, 0.05, (a - 0.015, yf - 0.002, zz), 0.003))
    xhd = a - 0.12
    P["metal"].append(_rod("handle", (xhd, yf - 0.05, 0.85), (xhd, yf - 0.05, 1.25), 0.009))
    for z in (0.85, 1.25):
        P["metal"].append(_rod(f"hstand{z}", (xhd, yf - 0.05, z), (xhd, yf + 0.05, z), 0.006))
    return P


# ================================================================== MIXERS / SHOWERS
def _lever(P, name, x, y, z, L=0.07, r=0.0045, ang=-10):
    m = _rod(name, (x, y, z), (x, y + L * math.cos(math.radians(ang)), z + L * math.sin(math.radians(-ang))), r)
    P["metal"].append(m)


def mixer_basin_tall(H=0.30, reach=0.16):
    """Tall single-lever basin mixer for vessel basins, round body, curved spout."""
    P = {"metal": []}
    m = P["metal"]
    m.append(pc.lathe("body", [(0, 0), (0.025, 0), (0.025, 0.006), (0.021, 0.012), (0.019, H - 0.04), (0.019, H - 0.01),
                               (0.016, H), (0, H)], 64))
    pts = [(0, 0.0, H - 0.02), (0, -reach * 0.6, H - 0.02)] + [(0, -reach * 0.6 - 0.04 * math.sin(math.radians(a)), H - 0.06 + 0.04 * math.cos(math.radians(a))) for a in range(15, 91, 15)]
    m.append(pc.tube("spout", pts, [0.0095] * len(pts), ring=24))
    tip = pts[-1]
    m.append(_rod("aerator", (tip[0], tip[1], tip[2] - 0.0), (tip[0], tip[1], tip[2] - 0.018), 0.011))
    m.append(_rod("lever", (0, 0.012, H - 0.03), (0, 0.075, H - 0.012), 0.0045))
    return P


def mixer_basin_short(H=0.16, reach=0.12):
    """Compact single-lever basin mixer, flat-topped round body and straight spout."""
    P = {"metal": []}
    m = P["metal"]
    m.append(pc.lathe("body", [(0, 0), (0.026, 0), (0.026, 0.005), (0.022, 0.01), (0.022, H - 0.004), (0.019, H), (0, H)], 64))
    m.append(_rod("spout", (0, 0.0, H - 0.045), (0, -reach, H - 0.045), 0.0105))
    m.append(_rod("aer", (0, -reach + 0.008, H - 0.045), (0, -reach + 0.008, H - 0.06), 0.0115))
    m.append(_rbox("lever", 0.012, 0.06, 0.008, (0, 0.03, H), 0.003))
    return P


def mixer_wall_spout(reach=0.20):
    """Wall-mounted basin mixer: spout on a round plate with a separate lever plate
    (concealed body behind the wall)."""
    P = {"metal": []}
    m = P["metal"]
    m.append(_diskY("sflange", 0.03, 0.008, -0.008, 0.0, 0.0))
    m.append(_rbox("spout", 0.03, reach, 0.016, (0, -reach / 2 - 0.008, -0.008), 0.004))
    m.append(_diskY("lflange", 0.03, 0.008, -0.008, 0.0, -0.11))
    m.append(_rod("lknob", (0, -0.008, -0.11), (0, -0.04, -0.11), 0.012))
    m.append(_rod("lever", (0, -0.035, -0.11), (0.0, -0.045, -0.11 + 0.055), 0.004))
    _move(m, (0, 0, 0.14))
    return P


def shower_thermo(H=1.25, bar=0.32, head=0.15, arm=0.38):
    """Exposed thermostatic shower column: bar valve with two knobs, riser, swivel arm,
    round 300 mm overhead shower, hand shower on a slider with hose."""
    P = {"metal": [], "head": []}
    m = P["metal"]
    yb = -0.06; zb = 0.04
    m.append(_rod("bar", (-bar / 2, yb, zb), (bar / 2, yb, zb), 0.03, 48))
    for sx in (-1, 1):
        m.append(_rod(f"knob{sx}", (sx * bar / 2, yb, zb), (sx * (bar / 2 + 0.035), yb, zb), 0.026, 48))
        m.append(_rod(f"wall{sx}", (sx * 0.075, yb, zb), (sx * 0.075, -0.006, zb), 0.012))
        m.append(_diskY(f"wfl{sx}", 0.024, 0.006, -0.006, sx * 0.075, zb))
    m.append(_rod("riser", (0, yb, zb + 0.03), (0, yb, H - 0.04), 0.012))
    m.append(_rod("rbrk", (0, yb, H - 0.25), (0, -0.006, H - 0.25), 0.009))
    m.append(_diskY("rfl", 0.022, 0.006, -0.006, 0, H - 0.25))
    m.append(pc.tube("arm", [(0, yb, H - 0.04), (0, yb, H - 0.015), (0, yb - 0.03, H), (0, -arm + 0.02, H)], [0.011] * 4, ring=24))
    hz = H - 0.021
    P["head"].append(pc.lathe("head", [(0, hz - 0.006), (head - 0.004, hz - 0.006), (head, hz - 0.003), (head, hz + 0.004),
                                       (head - 0.01, hz + 0.008), (0.03, hz + 0.01), (0, hz + 0.012)], 96))
    _move([P["head"][-1]], (0, -arm + 0.02, 0))
    # hand shower on slider
    zs = 0.78
    m.append(_rbox("slider", 0.04, 0.035, 0.05, (0, yb - 0.02, zs - 0.025), 0.006))
    hs = sloft("hand", [(0, 0, zs - 0.17, yb - 0.05), (0.012, 0.012, zs - 0.168, yb - 0.05), (0.013, 0.013, zs - 0.03, yb - 0.05),
                        (0.035, 0.035, zs + 0.03, yb - 0.05), (0.036, 0.036, zs + 0.05, yb - 0.05), (0, 0, zs + 0.052, yb - 0.05)], 64, 2.0)
    m.append(hs)
    m.append(_hose("hose", [(0, yb, zb - 0.03), (0.02, yb - 0.02, zb - 0.06), (0.10, yb - 0.04, zb + 0.10),
                            (0.08, yb - 0.05, zs - 0.35), (0.02, yb - 0.05, zs - 0.22), (0, yb - 0.05, zs - 0.17)], 0.0085))
    _move(list(P["metal"]) + P["head"], (0, 0, 0.03))
    return P


def shower_rain_ceiling(S=0.40, drop=0.15, t=0.008):
    """Square ceiling-mounted rain shower 400 x 400, slim 8 mm head on a 150 mm drop arm."""
    P = {"metal": [], "head": []}
    H = drop + t
    P["metal"].append(pc.cyl("cfl", 0.035, 0.008, (0, 0, H - 0.008), 48))
    P["metal"].append(_rod("drop", (0, 0, t), (0, 0, H - 0.008), 0.011))
    P["head"].append(_rbox("head", S, S, t, (0, 0, 0), 0.003))
    return P


def bath_filler(H=0.90, reach=0.25):
    """Floor-standing bath filler: column, swan spout, lever, hand shower in a cradle."""
    P = {"metal": []}
    m = P["metal"]
    m.append(pc.cyl("floor", 0.04, 0.008, (0, 0, 0), 64))
    m.append(pc.lathe("col", [(0, 0.008), (0.0215, 0.008), (0.0215, H - 0.12), (0.0225, H - 0.11), (0.0225, H - 0.06), (0, H - 0.06)], 64))
    pts = [(0, 0, H - 0.07)] + [(0, -0.09 * (1 - math.cos(math.radians(a))) - 0.0, H - 0.07 + 0.06 * math.sin(math.radians(a))) for a in range(15, 181, 15)]
    m.append(pc.tube("spout", pts, [0.012] * len(pts), ring=24))
    tip = pts[-1]
    m.append(_rod("aer", tip, (tip[0], tip[1], tip[2] - 0.02), 0.013))
    m.append(_rod("lever", (0, 0.02, H - 0.09), (0, 0.075, H - 0.075), 0.005))
    m.append(_rbox("cradle", 0.05, 0.03, 0.03, (0.03, 0.0, H - 0.30), 0.006))
    hs = sloft("hand", [(0, 0, H - 0.46, 0), (0.011, 0.011, H - 0.455, 0), (0.012, 0.012, H - 0.31), (0.02, 0.02, H - 0.27),
                        (0.0205, 0.0205, H - 0.235), (0, 0, H - 0.233)], 48, 2.0)
    _move([hs], (0.055, 0, 0)); m.append(hs)
    _move(m, (0, 0, 0))
    return P


def drain_linear(L=0.80, Wd=0.07, t=0.004):
    """Tile-level linear shower drain grate, slotted pattern, 800 mm."""
    P = {"metal": []}
    outer = sbox(-L / 2, -Wd / 2, L / 2, Wd / 2)
    slots = unary_union([sbox(x - 0.003, -Wd / 2 + 0.012, x + 0.003, Wd / 2 - 0.012) for x in np.arange(-L / 2 + 0.03, L / 2 - 0.025, 0.016)])
    P["metal"].append(_ext("grate", outer.difference(slots), 0.0, t, bevel=0.0005))
    return P


# ================================================================== FURNITURE
def _drawer_fronts(P, slot, x0, x1, zs, yf, gap=0.003, t=0.018, groove=True):
    """Flat handle-less fronts between x0..x1 over z ranges zs [(z0, z1), ...]."""
    for i, (z0, z1) in enumerate(zs):
        P[slot].append(_rbox(f"df{x0:.2f}_{i}", x1 - x0 - gap, t, z1 - z0 - gap, ((x0 + x1) / 2, yf + t / 2, z0 + gap / 2), 0.0015))


def vanity_double_oak(W=1.40, D=0.48, H=0.50, top_t=0.012):
    """Wall-hung double vanity in oak veneer, four push-to-open drawers, 12 mm sintered-stone
    / marble top drilled for two vessel basins."""
    P = {"wood": [], "top": []}
    hb = H - top_t
    P["wood"].append(_rbox("carcass", W, D - 0.02, hb - 0.002, (0, 0.01, 0), 0.0015))
    yf = -D / 2 + 0.0
    for x0, x1 in ((-W / 2, 0.0), (0.0, W / 2)):
        _drawer_fronts(P, "wood", x0, x1, [(0.0, hb * 0.48), (hb * 0.48, hb - 0.002)], yf - 0.0 + 0.0, t=0.0195)
    P["top"].append(_rbox("top", W, D, top_t, (0, 0, hb), 0.0015))
    return P


def vanity_single_white(W=0.80, D=0.46, H=0.48, basin_h=0.16):
    """Wall-hung vanity, matte white lacquer, two drawers, integrated ceramic basin top."""
    P = {"body": [], "ceramic": [], "metal": []}
    hb = H - basin_h
    P["body"].append(_rbox("carcass", W - 0.01, D - 0.03, hb - 0.001, (0, 0.01, 0), 0.0015))
    _drawer_fronts(P, "body", -W / 2 + 0.005, W / 2 - 0.005, [(0.0, hb * 0.45), (hb * 0.45, hb - 0.004)], -D / 2 + 0.005, t=0.0195)
    _wallbasin_body(P, W, D, basin_h, hb)
    return P


def vanity_legs_walnut(W=1.00, D=0.50, H=0.85, top_t=0.02, box_h=0.30, tube=0.02):
    """Floor-standing vanity: black steel frame with a lower towel shelf, two walnut drawers,
    20 mm marble top drilled for a vessel basin."""
    P = {"wood": [], "frame": [], "top": [], "metal": []}
    zt = H - top_t
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(_rbox(f"leg{sx}{sy}", tube, tube, zt, (sx * (W / 2 - tube / 2 - 0.01), sy * (D / 2 - tube / 2 - 0.01), 0), 0.002))
        for z in (0.18, zt - tube):
            P["frame"].append(_rbox(f"rs{sx}{z:.2f}", tube, D - 0.02 - 2 * tube - 0.002, tube, (sx * (W / 2 - tube / 2 - 0.01), 0, z), 0.002))
    for sy in (-1, 1):
        P["frame"].append(_rbox(f"rl{sy}", W - 0.02 - 2 * tube - 0.002, tube, tube, (0, sy * (D / 2 - tube / 2 - 0.01), zt - tube), 0.002))
    P["frame"].append(_rbox("shelf", W - 0.02 - 2 * tube - 0.004, D - 0.02 - 2 * tube - 0.004, 0.006, (0, 0, 0.18 + tube - 0.006), 0.002))
    xw = W / 2 - 0.01 - tube - 0.002
    P["wood"].append(_rbox("box", 2 * xw, D - 0.08, box_h, (0, 0.02, zt - tube - box_h - 0.001), 0.0015))
    _drawer_fronts(P, "wood", -xw, xw, [(zt - tube - box_h - 0.001, zt - tube - box_h / 2), (zt - tube - box_h / 2, zt - tube - 0.001)], -D / 2 + 0.03, t=0.0195)
    for i, z in enumerate((zt - tube - box_h * 0.75, zt - tube - box_h * 0.25)):
        P["metal"].append(_rbox(f"pull{i}", 0.16, 0.012, 0.01, (0, -D / 2 + 0.03 - 0.006, z - 0.005), 0.003))
    P["top"].append(_rbox("top", W, D, top_t, (0, 0, zt), 0.002))
    return P


def column_tall(W=0.40, D=0.35, H=1.60):
    """Wall-hung tall bathroom column: one push-to-open door (shelves inside, not modelled)."""
    P = {"wood": []}
    P["wood"].append(_rbox("carcass", W, D - 0.02, H, (0, 0.01, 0), 0.0015))
    P["wood"].append(_rbox("door", W - 0.003, 0.0195, H - 0.003, (0, -D / 2 + 0.01, 0.0015), 0.0015))
    return P


def mirror_cabinet(W=0.80, D=0.15, H=0.70):
    """Mirror cabinet with two mirrored doors and an LED strip along the underside."""
    P = {"body": [], "glass": [], "bulb": []}
    P["body"].append(_rbox("carcass", W, D - 0.006, H, (0, 0.003, 0), 0.002))
    for sx in (-1, 1):
        P["glass"].append(_rbox(f"door{sx}", W / 2 - 0.003, 0.0055, H - 0.004, (sx * W / 4, -D / 2 + 0.0028, 0.002), 0.0008))
    P["bulb"].append(_rbox("led", W - 0.06, 0.012, 0.0006, (0, -D / 2 + 0.02, -0.0004), 0.0002))
    _move(P["bulb"], (0, 0, 0.0))
    return P


def mirror_round_led(R=0.35, t=0.035):
    """Round mirror with backlit LED halo, demister pad, 700 mm."""
    P = {"glass": [], "back": [], "bulb": []}
    P["glass"].append(_diskY("mirror", R, 0.005, -t / 2, 0, R, 96, 0.0008))
    P["back"].append(_diskY("back", R - 0.03, t - 0.0095, -t / 2 + 0.006, 0, R, 96, 0.002))
    ring = pc.lathe("halo", [(R - 0.034, 0), (R - 0.028, 0), (R - 0.028, 0.003), (R - 0.034, 0.003), (R - 0.034, 0)], 96)
    _rot([ring], "x", 90); _move([ring], (0, t / 2 - 0.0002, R)); P["bulb"].append(ring)
    return P


def mirror_framed(W=0.60, H=0.90, f=0.012, t=0.025):
    """Rectangular mirror in a slim matte-black aluminium frame."""
    P = {"glass": [], "frame": []}
    ring = sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + f, f, W / 2 - f, H - f))
    P["frame"].append(_ext_xz("frame", ring, -t / 2, t / 2, bevel=0.001))
    P["glass"].append(_rbox("mirror", W - 2 * f - 0.0008, 0.005, H - 2 * f - 0.0008, (0, -t / 2 + 0.008, f + 0.0004), 0.0005))
    P["frame"].append(_rbox("backer", W - 2 * f - 0.0008, 0.004, H - 2 * f - 0.0008, (0, t / 2 - 0.004, f + 0.0004), 0.0005))
    return P


def shelf_towel(W=0.60, D=0.22, t=0.022):
    """Wall shelf: solid oak board on two black steel brackets with a towel rail below."""
    P = {"wood": [], "metal": []}
    H = 0.20
    P["wood"].append(_rbox("board", W, D, t, (0, 0, H - t), 0.002))
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.08)
        prof = Polygon([(D / 2, 0.0), (D / 2, H - t), (-D / 2 + 0.02, H - t), (-D / 2 + 0.02, H - t - 0.006), (D / 2 - 0.006, H - t - 0.006),
                        (D / 2 - 0.006, 0.0)])
        br = pc.extrude(f"br{sx}", prof, 0.03, "YZ", x)
        P["metal"].append(br)
        P["metal"].append(_rod(f"rarm{sx}", (x, D / 2 - 0.006, 0.03), (x, -D / 2 + 0.03, 0.03), 0.006))
    P["metal"].append(_rod("rail", (-W / 2 + 0.06, -D / 2 + 0.03, 0.03), (W / 2 - 0.06, -D / 2 + 0.03, 0.03), 0.008))
    return P


def stool_bath(W=0.45, D=0.30, H=0.45, n=5):
    """Slatted solid-oak bath stool, oiled for wet areas."""
    P = {"wood": []}
    st = 0.022; leg = 0.035
    g = (D - n * 0.05) / (n - 1) if n > 1 else 0
    sw = (D - (n - 1) * 0.008) / n
    for i in range(n):
        y = -D / 2 + sw / 2 + i * (sw + 0.008)
        P["wood"].append(_rbox(f"slat{i}", W, sw, st, (0, y, H - st), 0.003))
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.05)
        for sy in (-1, 1):
            P["wood"].append(_rbox(f"leg{sx}{sy}", leg, leg, H - st - 0.001, (x, sy * (D / 2 - 0.03), 0), 0.003))
        P["wood"].append(_rbox(f"rail{sx}", leg - 0.008, D - 0.06 - leg - 0.002, 0.04, (x, 0, H - st - 0.05), 0.003))
        P["wood"].append(_rbox(f"lrail{sx}", leg - 0.008, D - 0.06 - leg - 0.002, 0.03, (x, 0, 0.12), 0.003))
    P["wood"].append(_rbox("str", W - 0.1 - leg + 0.006, 0.025, 0.025, (0, 0, 0.1225), 0.003))
    return P


def hamper(W=0.40, D=0.35, H=0.60):
    """Laundry hamper: solid oak frame with a removable linen bag."""
    P = {"wood": [], "fabric": []}
    p = 0.025
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_rbox(f"post{sx}{sy}", p, p, H, (sx * (W / 2 - p / 2), sy * (D / 2 - p / 2), 0), 0.003))
    for z in (0.06, H - 0.03):
        for sy in (-1, 1):
            P["wood"].append(_rbox(f"rx{sy}{z}", W - 2 * p - 0.002, 0.016, 0.022, (0, sy * (D / 2 - p / 2), z), 0.002))
        for sx in (-1, 1):
            P["wood"].append(_rbox(f"ry{sx}{z}", 0.016, D - 2 * p - 0.002, 0.022, (sx * (W / 2 - p / 2), 0, z), 0.002))
    bag, _ = pc.soft_box("bag", (W - 2 * p - 0.02, D - 2 * p - 0.02, H - 0.12), (0, 0, 0.065 + (H - 0.12) / 2), 0.03, 10, 0.0, 0.01, welts=False)
    P["fabric"].append(bag)
    return P


# ================================================================== LIGHTING
def light_bar(L=0.60, h=0.035, d=0.05):
    """IP44 LED bar light for above a mirror, chrome body with opal diffuser."""
    P = {"metal": [], "bulb": []}
    P["metal"].append(_rbox("wall", 0.10, 0.012, 0.06, (0, -0.006, 0), 0.003))
    P["metal"].append(_rbox("arm", 0.03, d, 0.016, (0, -d / 2 - 0.012, 0.022), 0.003))
    P["metal"].append(_rbox("body", L, d * 0.6, h, (0, -d - 0.02, 0.012), 0.004))
    P["bulb"].append(_rbox("diff", L - 0.02, d * 0.6 - 0.008, 0.004, (0, -d - 0.02, 0.0085), 0.0015))
    return P


def downlight(R=0.045):
    """Recessed IP65 LED downlight, white trim, frosted lens (housing in the ceiling void)."""
    P = {"metal": [], "bulb": []}
    P["metal"].append(pc.lathe("trim", [(R - 0.012, 0.0), (R, 0.0), (R, 0.003), (R - 0.004, 0.006), (R - 0.012, 0.006),
                                        (R - 0.016, 0.03), (R - 0.03, 0.03), (R - 0.03, 0.006), (R - 0.012, 0.0)], 64))
    P["bulb"].append(pc.cyl("lens", R - 0.0125, 0.002, (0, 0, 0.004), 64, 0.0005))
    return P


def pendant_opal(R=0.075, drop=0.60):
    """Small IP44 opal-glass globe pendant on a fabric cable, brushed canopy."""
    P = {"metal": [], "glass": [], "bulb": []}
    H = drop + 2 * R + 0.03
    P["metal"].append(pc.lathe("canopy", [(0, H - 0.02), (0.05, H - 0.02), (0.05, H), (0, H)], 64))
    P["metal"].append(_rod("cable", (0, 0, 2 * R + 0.03), (0, 0, H - 0.02), 0.002, 12))
    P["metal"].append(pc.lathe("cap", [(0, 2 * R + 0.03), (0.012, 2 * R + 0.03), (0.018, 2 * R + 0.012), (0.026, 2 * R + 0.001),
                                       (0.0, 2 * R + 0.001)], 48))
    P["glass"].append(pc.lathe("globe", [(0, 0.0)] + [(R * math.sin(math.radians(a)), R - R * math.cos(math.radians(a))) for a in range(10, 151, 10)]
                               + [(0.03, 2 * R - 0.004), (0.024, 2 * R - 0.001), (0.021, 2 * R - 0.003)]
                               + [(R * 0.92 * math.sin(math.radians(a)), R - R * 0.92 * math.cos(math.radians(a))) for a in range(150, 5, -10)]
                               + [(0, 0.006)], 64))
    P["bulb"].append(pc.sphere("bulb", 0.022, (0, 0, R), 24))
    return P


# ================================================================== ACCESSORIES
def towel_ladder(W=0.50, H=1.20, n=9, d=0.12):
    """Electric heated towel ladder, round tube, wall brackets."""
    P = {"metal": []}
    m = P["metal"]
    xr = W / 2 - 0.0125
    for sx in (-1, 1):
        m.append(_rod(f"side{sx}", (sx * xr, -d / 2, 0.0), (sx * xr, -d / 2, H), 0.0125, 32))
        for z in (0.15, H - 0.15):
            m.append(_rod(f"brk{sx}{z}", (sx * xr, -d / 2 + 0.01, z), (sx * xr, d / 2 - 0.006, z), 0.007))
            m.append(_diskY(f"bfl{sx}{z}", 0.02, 0.006, d / 2 - 0.006, sx * xr, z))
    for i in range(n):
        z = 0.08 + i * (H - 0.16) / (n - 1)
        m.append(_rod(f"bar{i}", (-xr + 0.01, -d / 2, z), (xr - 0.01, -d / 2, z), 0.0085))
    return P


def towel_bar(L=0.60, d=0.07):
    """Single towel bar on two round wall posts."""
    P = {"metal": []}
    m = P["metal"]
    for sx in (-1, 1):
        x = sx * (L / 2 - 0.02)
        m.append(_diskY(f"fl{sx}", 0.022, 0.008, -0.008, x, 0.025))
        m.append(_rod(f"post{sx}", (x, -0.008, 0.025), (x, -d, 0.025), 0.008))
    m.append(_rod("bar", (-L / 2, -d + 0.006, 0.025), (L / 2, -d + 0.006, 0.025), 0.0095))
    _move(m, (0, d / 2, 0))
    return P


def roll_holder(W=0.16):
    """Toilet roll holder with a roll (wall plate, L-arm)."""
    P = {"metal": [], "paper": []}
    P["metal"].append(_rbox("plate", 0.05, 0.008, 0.05, (-W / 2 + 0.025, -0.004, 0.0), 0.004))
    P["metal"].append(_rod("arm", (-W / 2 + 0.025, -0.008, 0.025), (-W / 2 + 0.025, -0.08, 0.025), 0.006))
    P["metal"].append(_rod("pin", (-W / 2 + 0.025, -0.08, 0.025), (W / 2 - 0.01, -0.08, 0.025), 0.006))
    roll = pc.lathe("roll", [(0.023, 0.0), (0.058, 0.0), (0.058, 0.098), (0.023, 0.098), (0.023, 0.0)], 64)
    _rot([roll], "y", 90); _move([roll], (-W / 2 + 0.03 + 0.003, -0.08, 0.025 - 0.0 - 0.0 + 0.0 + 0.033 - 0.033))
    P["paper"].append(roll)
    _move(P["metal"] + P["paper"], (0, 0.0, 0.035))
    return P


def vanity_set():
    """Vanity set on a marble tray: soap dispenser with pump, tumbler, small dish."""
    P = {"ceramic": [], "metal": [], "stone": []}
    P["stone"].append(_rbox("tray", 0.26, 0.13, 0.012, (0, 0, 0), 0.004))
    z = 0.0125
    P["ceramic"].append(pc.lathe("disp", [(0, z), (0.032, z), (0.034, z + 0.01), (0.034, z + 0.13), (0.03, z + 0.145), (0.014, z + 0.15),
                                          (0, z + 0.15)], 64))
    _move([P["ceramic"][-1]], (-0.07, 0, 0))
    P["metal"].append(_rod("pstem", (-0.07, 0, z + 0.15), (-0.07, 0, z + 0.175), 0.006))
    P["metal"].append(_rbox("phead", 0.016, 0.05, 0.014, (-0.07, -0.012, z + 0.172), 0.004))
    P["ceramic"].append(pc.lathe("tumbler", [(0, z), (0.034, z), (0.036, z + 0.1), (0.032, z + 0.1), (0.03, z + 0.006), (0, z + 0.006)], 64))
    _move([P["ceramic"][-1]], (0.075, 0.0, 0))
    return P


def towels_stack(W=0.36, D=0.26):
    """Folded cotton towels: two bath towels and two hand towels, stacked."""
    P = {"fabric": []}
    z = 0.0
    for i, (w, d, h, dx) in enumerate(((W, D, 0.052, 0.0), (W - 0.004, D - 0.004, 0.05, 0.006), (W * 0.72, D * 0.8, 0.032, -0.01), (W * 0.7, D * 0.78, 0.03, 0.004))):
        n_ = 3 if i < 2 else 2                                    # folded layers show at the edge
        for j in range(n_):
            hl = h / n_ - 0.0006
            o, _ = pc.soft_box(f"t{i}_{j}", (w - 0.004 * j, d - 0.003 * (j % 2), hl), (dx + 0.002 * (j % 2), 0.0015 * j, z + hl / 2),
                               hl * 0.42, 8, 0.0012, 0.0015, welts=False)
            P["fabric"].append(o); z += hl + 0.0006
        z += 0.0008
    return P


def bath_mat(W=0.80, D=0.50, t=0.012):
    """Cotton terry bath mat."""
    P = {"fabric": []}
    o, _ = pc.soft_box("mat", (W, D, t), (0, 0, t / 2), 0.005, 10, 0.0015, 0.001, welts=False)
    P["fabric"].append(o)
    return P


def niche(W=0.60, H=0.30, D=0.10, trim=0.01):
    """Recessed shower niche, tiled, with brushed-steel edge trims and a mid shelf."""
    P = {"tile": [], "metal": []}
    outer = sbox(-W / 2, 0, W / 2, H)
    inner = sbox(-W / 2 + 0.02, 0.02, W / 2 - 0.02, H - 0.02)
    P["tile"].append(_ext_xz("liner", outer.difference(inner), -D / 2, D / 2 - 0.012))
    P["tile"].append(_rbox("backp", W, 0.012, H, (0, D / 2 - 0.006, 0), 0.0005))
    tr = inner.buffer(trim, join_style=2).difference(inner)
    P["metal"].append(_ext_xz("trim", tr, -D / 2 - 0.0015, -D / 2 + 0.01))
    return P
