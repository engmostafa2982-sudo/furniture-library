"""Procedural modern-classic bathroom pieces (batch 18). Same conventions as bath_modern:
{slot: [objects]} in metres, Z up, front -Y; wall-mounted pieces have the wall at +Y;
wall-hung pieces are modelled at their own size (z = 0 at their underside) and the mounting
height is given in the spec text and set by the room layout.
Designs are original to this library; sizes follow common European/GCC sanitaryware and the
traditional-style ranges sold in Saudi Arabia."""
import math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from warm_living import _ext
from classic_living import _rot, _move
from entrance import _turned, _turned_leg, _panel_door
from bedroom import _knob
from bath_modern import sloft, _rod, _rbox, _diskY, _plate, _ext_xz, _waste, _hose, _seat_lid


# ================================================================== helpers
def _cross(m, name, x, y, z, R=0.03, r=0.0045, ball=0.006, axis="z"):
    """Cross handle: two through-bars with ball ends and a hub, in the plane normal to `axis`
    (z: handle on top of a deck valve; y: handle facing -Y on a wall valve)."""
    for k in range(2):
        a = math.radians(45 + 90 * k)
        if axis == "z":
            t0 = (x - R * math.cos(a), y - R * math.sin(a), z); t1 = (x + R * math.cos(a), y + R * math.sin(a), z)
        else:
            t0 = (x - R * math.cos(a), y, z - R * math.sin(a)); t1 = (x + R * math.cos(a), y, z + R * math.sin(a))
        m.append(_rod(f"{name}bar{k}", t0, t1, r))
        for j, tp in enumerate((t0, t1)):
            m.append(pc.sphere(f"{name}ball{k}{j}", ball, tp, 16))


def _lever_classic(m, name, x, y, z, L=0.075):
    """Lever handle with a ball end, rising from a deck valve toward -Y."""
    m.append(pc.tube(f"{name}", [(x, y, z), (x, y - L * 0.4, z + 0.012), (x, y - L, z + 0.02)], [0.0055, 0.0045, 0.004], ring=20))
    m.append(pc.sphere(f"{name}b", 0.0075, (x, y - L, z + 0.02), 16))


def _deck_valve(m, name, x, y, H=0.065):
    """Turned deck valve body (shroud) for a three-hole or bridge mixer."""
    m.append(pc.lathe(name, [(0, 0), (0.026, 0), (0.026, 0.004), (0.022, 0.008), (0.019, 0.012), (0.018, H - 0.012),
                             (0.021, H - 0.008), (0.021, H - 0.003), (0.012, H), (0, H)], 48))
    _move([m[-1]], (x, y, 0))


def _gooseneck(m, name, x, y, z0, H, reach, r=0.011):
    """Turned spout base and a swan-neck spout, outlet pointing down at reach (-Y)."""
    m.append(pc.lathe(name + "b", [(0, z0), (0.028, z0), (0.028, z0 + 0.004), (0.022, z0 + 0.01), (0.017, z0 + 0.02),
                                   (0.015, z0 + 0.05), (0.018, z0 + 0.058), (0.0, z0 + 0.06)], 48))
    _move([m[-1]], (x, y, 0))
    pts = [(x, y, z0 + 0.055), (x, y, z0 + H * 0.65)]
    R_ = reach / 2
    for a in np.linspace(0, math.pi, 33)[1:]:                       # dense arc: an even tube section all round the bend
        pts.append((x, y - R_ + R_ * math.cos(a), z0 + H * 0.65 + R_ * 0.9 * math.sin(a)))
    pts.append((x, y - reach, z0 + H * 0.65 - 0.02))
    m.append(pc.tube(name, pts, [r] * len(pts), ring=24))
    m.append(_rod(name + "o", (x, y - reach, z0 + H * 0.65 - 0.015), (x, y - reach, z0 + H * 0.65 - 0.035), r + 0.0015))


def _telephone_handset(m, name, x, y, z, L=0.21):
    """Classic telephone-style hand shower lying in a cradle along X: handle, cup head."""
    hl = L - 0.05
    m.append(pc.lathe(name, [(0, 0), (0.011, 0), (0.0125, 0.012), (0.0105, hl * 0.5), (0.0115, hl * 0.9), (0.009, hl), (0, hl)], 48))
    _rot([m[-1]], "y", 90); _move([m[-1]], (x - L / 2, y, z))
    cup = pc.lathe(name + "h", [(0, 0), (0.012, 0.0), (0.026, 0.012), (0.031, 0.03), (0.032, 0.036), (0.029, 0.04), (0, 0.04)], 64)
    _rot([cup], "y", 120); _move([cup], (x - L / 2 + hl - 0.012, y, z - 0.004))
    m.append(cup)


def _moulded_frame(outline, f, t, bead=True):
    """Ring of a mirror frame with a raised inner bead (two extrusions)."""
    ring = outline.difference(outline.buffer(-f, 64))
    parts = [(ring, t, 0.0)]
    if bead:
        inner = outline.buffer(-f, 64)
        parts.append((inner.buffer(0.006, 64).difference(inner.buffer(-0.002, 64)), t * 0.55, -t * 0.45))
    return parts


def _top_cut(name, W, D, z0, z1, holes, r=0.004):
    """Stone top W x D from z0 to z1 with oval cut-outs [(cx, cy, a, b)] for undermount bowls."""
    g = sbox(-W / 2, -D / 2, W / 2, D / 2).buffer(-r, join_style=2).buffer(r, quad_segs=4)
    for (cx, cy, a, b) in holes:
        g = g.difference(affinity.translate(affinity.scale(Point(0, 0).buffer(1.0, quad_segs=48), a, b), cx, cy))
    return _ext(name, g, z0, z1, bevel=0.0025)


def _under_bowl(P, name, cx, cy, z_top, a=0.24, b=0.18, h=0.17):
    """Undermount bowl hung with its flange against the underside of a top at z_top."""
    bP = basin_undermount(2 * a, 2 * b, h)
    _move(bP["ceramic"] + bP["metal"], (cx, cy, z_top - h - 0.0005))
    P["ceramic"] += bP["ceramic"]; P["metal"] += bP["metal"]


# ================================================================== SANITARYWARE
def wc_close_coupled(W=0.37, D=0.66, H=0.40, cist_h=0.40):
    """Close-coupled floor WC in a traditional form: pedestal pan with a moulded foot, cistern
    with a stepped lid and a lever, slim seat and lid."""
    P = {"ceramic": [], "seat": [], "metal": []}
    a, b = W / 2, 0.27
    yp = -D / 2 + b                                                     # pan centre
    out = [(0, 0, 0.0, 0.07), (0.13, 0.20, 0.0, 0.07), (0.135, 0.205, 0.012, 0.07), (0.118, 0.185, 0.03, 0.065),
           (0.12, 0.19, 0.10, 0.05), (0.15, 0.225, 0.22, 0.03), (0.172, 0.255, 0.31, 0.01), (a, b, H - 0.03, 0.0), (a, b, H - 0.008, 0.0)]
    rim = [(a - 0.003, b - 0.003, H - 0.001, 0.0), (a - 0.012, b - 0.012, H, 0.0), (a - 0.024, b - 0.024, H - 0.002, 0.0)]
    bowl = [(a - 0.032, b - 0.034, H - 0.012, -0.004), (a - 0.045, b - 0.06, H - 0.06, -0.015), (a - 0.07, b - 0.10, H - 0.13, -0.035),
            (0.055, 0.08, H - 0.19, -0.05), (0.036, 0.05, H - 0.22, -0.05), (0, 0, H - 0.23, -0.05)]
    pan = sloft("pan", out + rim + bowl, 128, 2.4, 0.16)
    _move([pan], (0, yp, 0)); P["ceramic"].append(pan)
    sP = {"seat": [], "metal": []}
    _seat_lid(sP, H, W, 2 * b)
    _move(sP["seat"] + sP["metal"], (0, yp, 0)); P["seat"] += sP["seat"]; P["metal"] += sP["metal"]
    # cistern behind the pan, on a ceramic platform at the back of the pan
    cw, cd = 0.40, 0.17
    yc = D / 2 - cd / 2
    P["ceramic"].append(_rbox("plat", 0.20, 0.13, 0.02, (0, D / 2 - 0.065, H - 0.025), 0.006))
    P["ceramic"].append(_rbox("cist", cw, cd, cist_h, (0, yc, H - 0.01), 0.012))
    zt = H - 0.01 + cist_h
    P["ceramic"].append(_rbox("lid", cw + 0.016, cd + 0.016, 0.022, (0, yc, zt), 0.006))
    P["ceramic"].append(_rbox("lid2", cw - 0.02, cd - 0.02, 0.014, (0, yc, zt + 0.021), 0.005))
    xl = -cw / 2 + 0.045; zl = zt - 0.06
    P["metal"].append(_diskY("lrose", 0.018, 0.006, yc - cd / 2 - 0.006, xl, zl, 32, 0.001))
    P["metal"].append(pc.tube("lever", [(xl, yc - cd / 2 - 0.012, zl), (xl + 0.03, yc - cd / 2 - 0.016, zl), (xl + 0.075, yc - cd / 2 - 0.02, zl - 0.004)],
                              [0.0055, 0.005, 0.0045], ring=16))
    P["metal"].append(pc.sphere("lball", 0.007, (xl + 0.075, yc - cd / 2 - 0.02, zl - 0.004), 16))
    return P


def basin_pedestal(W=0.60, D=0.48, H=0.85, bh=0.20):
    """Traditional basin on a full pedestal: wide basin with a rolled front rim, tap deck with
    three holes, overflow, and a waisted pedestal to the floor."""
    P = {"ceramic": [], "metal": []}
    a, b = W / 2, D / 2
    z0 = H - bh
    P["ceramic"].append(sloft("basin", [(0, 0, z0 + 0.02, -0.02), (a - 0.12, b - 0.10, z0, -0.02, 3), (a - 0.04, b - 0.04, z0 + 0.05, 0, 3.6),
                                        (a - 0.01, b - 0.012, z0 + bh - 0.05, 0, 4), (a, b, z0 + bh - 0.025, 0, 4),
                                        (a + 0.004, b + 0.004, z0 + bh - 0.012, 0, 4), (a, b, z0 + bh, 0, 4),
                                        (a - 0.025, b - 0.025, z0 + bh, 0, 4), (a - 0.04, b - 0.08, z0 + bh - 0.006, -0.035, 2.6),
                                        (a - 0.06, b - 0.10, z0 + bh - 0.05, -0.04, 2.3), (a - 0.11, b - 0.13, z0 + bh - 0.12, -0.045, 2.1),
                                        (0.05, 0.04, z0 + bh - 0.15, -0.045), (0, 0, z0 + bh - 0.152, -0.045)], 128, 4))
    _waste(P, "waste", z0 + bh - 0.1515, 0.032, 0.0, -0.045)
    for sx in (-1, 0, 1):
        P["metal"].append(pc.cyl(f"hole{sx}", 0.018, 0.0006, (sx * 0.10, b - 0.06, z0 + bh - 0.0002), 32, 0))
    ped = [(0, 0), (0.12, 0), (0.125, 0.008), (0.12, 0.02), (0.095, 0.06), (0.08, 0.20), (0.076, 0.40),
           (0.085, z0 - 0.09), (0.12, z0 - 0.02), (0.14, z0 + 0.01), (0, z0 + 0.01)]
    pd = pc.lathe("ped", ped, 96)
    co = np.array([v.co[:] for v in pd.data.vertices]); co[:, 1] *= 0.82
    for v, c in zip(pd.data.vertices, co): v.co = c
    _move([pd], (0, 0.03, 0)); P["ceramic"].append(pd)
    return P


def basin_undermount(W=0.50, D=0.38, H=0.19):
    """Oval undermount basin with a mounting flange and overflow (fixed under a stone top)."""
    P = {"ceramic": [], "metal": []}
    a, b = W / 2, D / 2
    P["ceramic"].append(sloft("bowl", [(0, 0, 0.0), (0.06, 0.05, 0.0), (a * 0.55, b * 0.55, 0.012), (a * 0.85, b * 0.85, 0.06),
                                       (a - 0.012, b - 0.012, H - 0.03), (a, b, H - 0.012), (a + 0.02, b + 0.02, H - 0.012),
                                       (a + 0.02, b + 0.02, H), (a - 0.006, b - 0.006, H), (a - 0.018, b - 0.018, H - 0.03),
                                       (a * 0.82, b * 0.82, 0.068), (a * 0.52, b * 0.52, 0.02), (0.04, 0.04, 0.0135), (0, 0, 0.0135)], 128, 2.0))
    _waste(P, "waste", 0.0138)
    return P


def washstand_brass(W=0.90, D=0.50, H=0.85, top_t=0.03):
    """Washstand: honed marble top with an undermount basin, on a polished brass frame with
    turned legs, a towel rail at the front and a lower glass shelf."""
    P = {"top": [], "metal": [], "ceramic": [], "glass": []}
    zt = H - top_t
    P["top"].append(_top_cut("top", W, D, zt, H, [(0, -0.03, 0.215, 0.15)]))
    P["top"].append(_rbox("splash", W, 0.02, 0.10, (0, D / 2 - 0.01, H), 0.003))
    _under_bowl(P, "bowl", 0, -0.03, zt)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.035), sy * (D / 2 - 0.04)
            P["metal"].append(pc.lathe(f"leg{sx}{sy}", [(0, 0), (0.016, 0), (0.018, 0.01), (0.013, 0.03), (0.012, zt * 0.45),
                                                       (0.016, zt * 0.47), (0.016, zt * 0.49), (0.012, zt * 0.51), (0.012, zt - 0.02),
                                                       (0.015, zt - 0.012), (0.015, zt), (0, zt)], 32))
            _move([P["metal"][-1]], (x, y, 0))
        P["metal"].append(_rod(f"side{sx}", (sx * (W / 2 - 0.035), -D / 2 + 0.04, zt - 0.04), (sx * (W / 2 - 0.035), D / 2 - 0.04, zt - 0.04), 0.008))
        P["metal"].append(_rod(f"lside{sx}", (sx * (W / 2 - 0.035), -D / 2 + 0.04, 0.20), (sx * (W / 2 - 0.035), D / 2 - 0.04, 0.20), 0.008))
    P["metal"].append(_rod("back", (-W / 2 + 0.035, D / 2 - 0.04, zt - 0.04), (W / 2 - 0.035, D / 2 - 0.04, zt - 0.04), 0.008))
    yr = -D / 2 - 0.035
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.035)
        P["metal"].append(_rod(f"rarm{sx}", (x, -D / 2 + 0.04, zt - 0.10), (x, yr, zt - 0.10), 0.007))
    P["metal"].append(_rod("rail", (-W / 2 + 0.02, yr, zt - 0.10), (W / 2 - 0.02, yr, zt - 0.10), 0.0095))
    for sx in (-1, 1):
        P["metal"].append(pc.sphere(f"rend{sx}", 0.012, (sx * (W / 2 - 0.02), yr, zt - 0.10), 16))
    P["glass"].append(_rbox("shelf", W - 0.07 - 0.02, D - 0.08 - 0.004, 0.008, (0, 0, 0.208), 0.0015))
    return P


def bath_roll_top(L=1.70, Wd=0.76, H=0.62, foot_h=0.13):
    """Roll-top slipper bath: gloss white enamel inside and over the rolled rim, painted
    outside (separate slot), raised back at one end, on four turned brass feet."""
    P = {"ceramic": [], "body": [], "metal": []}
    a, b = L / 2, Wd / 2
    zb = foot_h
    def rim_z(x): return H + 0.10 * np.clip((x - 0.2) / (a - 0.2), 0, 1) ** 2      # slipper: back end raised (+X)
    segs = 160
    t = np.linspace(0, 2 * np.pi, segs, endpoint=False)
    def ring(aa, bb, z, n=2.3, lift=0.0):
        c, s = np.cos(t), np.sin(t)
        x = aa * np.sign(c) * np.abs(c) ** (2 / n); y = bb * np.sign(s) * np.abs(s) ** (2 / n)
        zz = z + lift * (rim_z(x) - H)
        return np.stack([x, y, zz], 1)
    prof = [(0.0, 0.0, zb, 0), (a - 0.28, b - 0.15, zb, 0), (a - 0.22, b - 0.12, zb + 0.015, 0), (a - 0.12, b - 0.06, zb + 0.10, 0.1),
            (a - 0.04, b - 0.02, zb + 0.26, 0.4), (a - 0.006, b - 0.004, H - 0.05, 0.9), (a, b, H - 0.025, 1), (a + 0.012, b + 0.012, H - 0.012, 1),
            (a + 0.012, b + 0.012, H + 0.004, 1), (a, b, H + 0.016, 1), (a - 0.022, b - 0.022, H + 0.012, 1), (a - 0.03, b - 0.03, H - 0.006, 1),
            (a - 0.05, b - 0.045, H - 0.12, 0.8), (a - 0.11, b - 0.08, zb + 0.18, 0.3), (a - 0.24, b - 0.14, zb + 0.045, 0), (0.2, 0.1, zb + 0.03, 0), (0.0, 0.0, zb + 0.03, 0)]
    import bpy

    def build(name, sub):
        verts, faces, rings = [], [], []
        for (aa, bb, z, lift) in sub:
            if aa < 1e-7:
                rings.append([len(verts)]); verts.append((0.0, 0.0, z))
            else:
                ids = list(range(len(verts), len(verts) + segs)); verts += [tuple(v) for v in ring(aa, bb, z, 2.3, lift)]; rings.append(ids)
        for A, B in zip(rings[:-1], rings[1:]):
            for k in range(segs):
                k1 = (k + 1) % segs
                if len(A) == 1: faces.append((B[k1], B[k], A[0]))
                elif len(B) == 1: faces.append((A[k], A[k1], B[0]))
                else: faces.append((A[k], A[k1], B[k1], B[k]))
        me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
        o = pc.link(name, me); pc.clean(o, recalc=True); pc.smooth(o, 50); return o
    k_split = 7                                                    # outside up to the underside of the roll: painted
    P["body"].append(build("shell", prof[:k_split + 1]))
    P["ceramic"].append(build("tub", prof[k_split:]))
    _waste(P, "waste", zb + 0.0305, 0.035, -(a - 0.30), 0, slot="metal")
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (a - 0.27), sy * 0.13
            P["metal"].append(pc.lathe(f"foot{sx}{sy}", [(0, 0), (0.034, 0), (0.037, 0.01), (0.028, 0.028), (0.021, 0.05),
                                                         (0.025, 0.08), (0.038, foot_h - 0.01), (0.044, foot_h + 0.025), (0, foot_h + 0.025)], 32))
            _move([P["metal"][-1]], (x, y, 0))
    return P


def shower_grid_screen(L=1.20, H=2.00, reach=0.90, t=0.008, f=0.025, nz=3):
    """Walk-in screen in the steel-window style: clear glass in a slim metal frame divided by
    glazing bars into a grid, wall channel and a stabiliser bar."""
    P = {"glass": [], "metal": []}
    xg = reach / 2
    P["glass"].append(_rbox("panel", t, L - 0.02, H - 0.03, (xg, -0.01, 0.015), 0.001))
    # frame and bars in the YZ plane (both faces of the glass)
    y0, y1 = -L / 2, L / 2 - 0.01
    outer = sbox(y0, 0.0, y1, H)
    grid = outer.difference(sbox(y0 + f, f, y1 - f, H - f))
    for k in range(1, nz):
        z = H * k / nz
        grid = grid.union(sbox(y0 + f - 0.001, z - 0.012, y1 - f + 0.001, z + 0.012))
    grid = grid.union(sbox((y0 + y1) / 2 - 0.012, f - 0.001, (y0 + y1) / 2 + 0.012, H - f + 0.001))
    for sg in (-1, 1):
        o = pc.extrude(f"grid{sg}", grid, 0.008, "YZ", xg + sg * (t / 2 + 0.004), bevel=0.0008)
        P["metal"].append(o)
    P["metal"].append(_rbox("uchan", 0.03, 0.012, H, (xg, L / 2 - 0.006, 0), 0.001))
    zb, yb2 = H - 0.08, -L / 2 + 0.30
    P["metal"].append(_rod("bar", (xg - 0.012, yb2, zb), (-reach / 2 + 0.004, yb2, zb), 0.0095))
    P["metal"].append(_rod("wfl", (-reach / 2, yb2, zb), (-reach / 2 + 0.006, yb2, zb), 0.02))
    return P


def mixer_three_hole(spread=0.20, H=0.17, reach=0.13):
    """Three-hole deck basin mixer: swan-neck spout between two lever valves on turned shrouds."""
    P = {"metal": []}
    m = P["metal"]
    _gooseneck(m, "spout", 0, 0, 0, H, reach)
    for sx in (-1, 1):
        _deck_valve(m, f"valve{sx}", sx * spread / 2, 0, 0.06)
        _lever_classic(m, f"lever{sx}", sx * spread / 2, 0, 0.062)
    m.append(_rod("pop", (0, 0.04, 0.0), (0, 0.04, 0.09), 0.004)); m.append(pc.sphere("popk", 0.007, (0, 0.04, 0.092), 16))
    return P


def mixer_bridge(spread=0.20, H=0.20, reach=0.16):
    """Two-hole bridge basin mixer: two cross-handle valves joined by a bridge pipe, swan-neck
    spout rising from the bridge centre."""
    P = {"metal": []}
    m = P["metal"]
    zb = 0.07
    for sx in (-1, 1):
        x = sx * spread / 2
        _deck_valve(m, f"valve{sx}", x, 0, zb + 0.02)
        m.append(pc.lathe(f"cap{sx}", [(0, zb + 0.02), (0.014, zb + 0.02), (0.014, zb + 0.045), (0.008, zb + 0.05), (0, zb + 0.05)], 32))
        _move([m[-1]], (x, 0, 0))
        _cross(m, f"x{sx}", x, 0, zb + 0.048, 0.032)
    m.append(_rod("bridge", (-spread / 2, 0, zb), (spread / 2, 0, zb), 0.012))
    _gooseneck(m, "spout", 0, 0, zb - 0.03, H - zb + 0.03, reach, 0.0105)
    return P


def mixer_bath_telephone(spread=0.18):
    """Deck-mounted bath-shower mixer: two pillar valves with cross handles, low spout, and a
    telephone-style hand shower resting in a cradle on top (hose not shown, it drops through the deck)."""
    P = {"metal": []}
    m = P["metal"]
    H = 0.11
    for sx in (-1, 1):
        x = sx * spread / 2
        m.append(pc.lathe(f"pillar{sx}", [(0, 0), (0.026, 0), (0.026, 0.005), (0.016, 0.012), (0.015, H - 0.02), (0.018, H - 0.015), (0.018, H), (0, H)], 32))
        _move([m[-1]], (x, 0, 0))
        _cross(m, f"x{sx}", x, 0, H + 0.008, 0.032)
        m.append(_rod(f"stem{sx}", (x, 0, H), (x, 0, H + 0.01), 0.008))
    m.append(_rod("body", (-spread / 2, 0, H * 0.55), (spread / 2, 0, H * 0.55), 0.016))
    m.append(pc.tube("spout", [(0, 0, H * 0.55), (0, -0.05, H * 0.55), (0, -0.10, H * 0.45), (0, -0.12, H * 0.32)], [0.013] * 4, ring=24))
    m.append(pc.lathe("cradle", [(0, H * 0.55), (0.012, H * 0.55), (0.012, H + 0.03), (0.02, H + 0.04), (0, H + 0.04)], 24))
    m.append(_rbox("cradle2", 0.05, 0.03, 0.012, (0, 0, H + 0.035), 0.005))
    _telephone_handset(m, "handset", 0, 0, H + 0.064, 0.21)
    return P


def filler_standpipe(H=0.92, spread=0.18):
    """Freestanding bath-shower mixer on twin standpipes: pillar valves with cross handles,
    swan spout and telephone hand shower in a cradle."""
    P = {"metal": []}
    m = P["metal"]
    for sx in (-1, 1):
        x = sx * spread / 2
        m.append(pc.cyl(f"flange{sx}", 0.04, 0.01, (x, 0, 0), 48, 0.002))
        m.append(_rod(f"pipe{sx}", (x, 0, 0.01), (x, 0, H - 0.12), 0.0125))
        m.append(pc.lathe(f"shroud{sx}", [(0, H - 0.12), (0.02, H - 0.12), (0.016, H - 0.10), (0.016, H - 0.06), (0.02, H - 0.05), (0, H - 0.05)], 32))
        _move([m[-1]], (x, 0, 0))
        _cross(m, f"x{sx}", x, 0, H - 0.04, 0.032)
        m.append(_rod(f"stem{sx}", (x, 0, H - 0.05), (x, 0, H - 0.038), 0.008))
    m.append(_rod("stay", (-spread / 2, 0, 0.35), (spread / 2, 0, 0.35), 0.008))
    m.append(_rod("body", (-spread / 2, 0, H - 0.09), (spread / 2, 0, H - 0.09), 0.016))
    pts = [(0, 0, H - 0.09)] + [(0, -0.11 * (1 - math.cos(math.radians(a))), H - 0.09 + 0.10 * math.sin(math.radians(a))) for a in range(15, 181, 15)]
    m.append(pc.tube("spout", pts, [0.013] * len(pts), ring=24))
    m.append(_rod("aer", pts[-1], (pts[-1][0], pts[-1][1], pts[-1][2] - 0.02), 0.015))
    m.append(_rbox("cradle", 0.06, 0.03, 0.014, (0, 0.035, H - 0.075), 0.005))
    m.append(_rod("carm", (0, 0, H - 0.09), (0, 0.035, H - 0.075), 0.007))
    _telephone_handset(m, "handset", 0, 0.035, H - 0.045, 0.21)
    m.append(_hose("hose", [(0.1, 0.035, H - 0.045), (0.15, 0.06, H - 0.2), (0.12, 0.05, 0.45), (spread / 2, 0.012, 0.30)], 0.0075))
    return P


def shower_classic_exposed(H=1.25, bar=0.30, head=0.15, arm=0.40):
    """Exposed thermostatic shower in the traditional style: bar valve with two cross handles,
    rigid riser with a mid wall stay, gooseneck arm and a 300 mm rose with a domed back, plus a
    telephone hand shower on a hook with hose."""
    P = {"metal": [], "head": []}
    m = P["metal"]
    yb, zb = -0.065, 0.05
    m.append(_rod("bar", (-bar / 2, yb, zb), (bar / 2, yb, zb), 0.03, 48))
    for sx in (-1, 1):
        m.append(_rod(f"cap{sx}", (sx * bar / 2, yb, zb), (sx * (bar / 2 + 0.012), yb, zb), 0.026, 48))
        m.append(pc.tube(f"stem{sx}", [(sx * (bar / 2 + 0.012), yb, zb), (sx * (bar / 2 + 0.025), yb, zb)], [0.008, 0.008], ring=16))
        xc = sx * (bar / 2 + 0.03)
        for k in range(2):
            a = math.radians(45 + 90 * k)
            t0 = (xc, yb - 0.032 * math.cos(a), zb - 0.032 * math.sin(a)); t1 = (xc, yb + 0.032 * math.cos(a), zb + 0.032 * math.sin(a))
            m.append(_rod(f"xb{sx}{k}", t0, t1, 0.0045))
            for j, tp in enumerate((t0, t1)): m.append(pc.sphere(f"xbb{sx}{k}{j}", 0.006, tp, 16))
        m.append(_rod(f"wall{sx}", (sx * 0.075, yb, zb), (sx * 0.075, -0.006, zb), 0.013))
        m.append(_diskY(f"wfl{sx}", 0.026, 0.006, -0.006, sx * 0.075, zb))
    m.append(_rod("riser", (0, yb, zb + 0.03), (0, yb, H - 0.04), 0.0125))
    for zs in (H * 0.55,):
        m.append(_rod("stay", (0, yb, zs), (0, -0.006, zs), 0.009)); m.append(_diskY("sfl", 0.022, 0.006, -0.006, 0, zs))
    pts = [(0, yb, H - 0.04)] + [(0, yb - 0.06 + 0.06 * math.cos(math.radians(a)), H - 0.04 + 0.06 * math.sin(math.radians(a))) for a in range(15, 91, 15)]
    pts += [(0, -arm + 0.06, H + 0.02), (0, -arm + 0.02, H + 0.02)]
    m.append(pc.tube("arm", pts, [0.0115] * len(pts), ring=24))
    m.append(_rod("drop", (0, -arm + 0.02, H + 0.02), (0, -arm + 0.02, H - 0.005), 0.0115))
    hz = H - 0.03
    P["head"].append(pc.lathe("rose", [(0, hz - 0.004), (head - 0.004, hz - 0.004), (head, hz - 0.001), (head, hz + 0.008),
                                       (head - 0.03, hz + 0.03), (0.04, hz + 0.045), (0.016, hz + 0.05), (0, hz + 0.05)], 96))
    _move([P["head"][-1]], (0, -arm + 0.02, 0))
    zh = 0.80
    m.append(_rbox("hook", 0.03, 0.04, 0.03, (0, yb - 0.01, zh - 0.015), 0.006))
    _telephone_handset(m, "handset", 0, yb - 0.045, zh + 0.02, 0.21)
    _rot([m[-1]], "y", -80, about=(0, yb - 0.045, zh + 0.02))
    m.append(_hose("hose", [(0, yb, zb - 0.03), (0.03, yb - 0.02, zb - 0.07), (0.10, yb - 0.04, zb + 0.12), (0.06, yb - 0.045, zh - 0.25),
                            (0.0, yb - 0.045, zh - 0.08)], 0.0085))
    _move(m + P["head"], (0, 0, 0.03))
    return P


# ================================================================== FURNITURE
def vanity_shaker(W=1.50, D=0.55, H=0.85, top_t=0.03, basins=2, leg_h=0.15):
    """Freestanding vanity in the classic style: lacquered case with panelled doors (one pair
    per basin) and a centre bank of drawers on the double, turned legs, marble top with a
    low upstand, two undermount basins (shown as the cut-outs' basins)."""
    P = {"body": [], "door": [], "legs": [], "top": [], "ceramic": [], "metal": []}
    zt = H - top_t; zc = leg_h
    yf = -D / 2 + 0.03
    P["body"].append(_rbox("case", W - 0.04, D - 0.05, zt - zc, (0, 0.01, zc), 0.002))
    P["body"].append(_rbox("plinthrail", W - 0.02, 0.025, 0.04, (0, yf - 0.002, zc), 0.002))
    # front layout
    if basins == 2:
        dw = 0.20
        bays = [(-W / 2 + 0.03, -dw / 2 - 0.004), (dw / 2 + 0.004, W / 2 - 0.03)]
        xd = (-dw / 2, dw / 2)
    else:
        bays = [(-W / 2 + 0.03, W / 2 - 0.03)]; xd = None
    z0, z1 = zc + 0.045, zt - 0.012
    for i, (x0, x1) in enumerate(bays):
        bw = x1 - x0; ww = (bw - 0.004) / 2
        for k in range(2):
            cx = x0 + ww / 2 + k * (ww + 0.004)
            _panel_door(P, ww, z1 - z0, cx, z0, yf - 0.02, 0.02, "door", rail=0.065)
            P["metal"].append(_knob(f"knob{i}{k}", x0 + bw / 2 + (k * 2 - 1) * 0.03, yf - 0.02, z0 + (z1 - z0) * 0.72, 0.013))
    if xd:
        n = 3; h = (z1 - z0 - 0.004 * (n - 1)) / n
        for k in range(n):
            zz = z0 + k * (h + 0.004)
            _panel_door(P, xd[1] - xd[0], h, 0, zz, yf - 0.02, 0.02, "door", rail=0.03)
            P["metal"].append(_knob(f"dknob{k}", 0, yf - 0.02, zz + h / 2, 0.012))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"] += _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.04), sy * (D / 2 - 0.05) + (0.0 if sy > 0 else 0.012), zc + 0.002, 0.03)
        P["body"].append(_rbox(f"pilaster{sx}", 0.04, 0.03, zt - zc, (sx * (W / 2 - 0.02), yf - 0.005, zc), 0.002))
    xs = (-W / 4 - 0.03, W / 4 + 0.03) if basins == 2 else (0.0,)
    P["top"].append(_top_cut("top", W + 0.02, D + 0.02, zt, H, [(x, -0.03, 0.215, 0.15) for x in xs]))
    P["top"].append(_rbox("upstand", W + 0.02, 0.02, 0.08, (0, D / 2, H), 0.003))
    for k, x in enumerate(xs):
        for sx in (-1, 1):
            P["metal"].append(pc.cyl(f"th{k}{sx}", 0.018, 0.0006, (x + sx * 0.10, D / 2 - 0.06, H - 0.0002), 32, 0))
        P["metal"].append(pc.cyl(f"tc{k}", 0.018, 0.0006, (x, D / 2 - 0.06, H - 0.0002), 32, 0))
        _under_bowl(P, f"bowl{k}", x, -0.03, zt)
    return P


def cabinet_linen(W=0.55, D=0.38, H=1.90, leg_h=0.12):
    """Tall linen cabinet: lacquered case on turned feet, glazed upper door with glazing bars
    and two glass shelves, panelled lower door, cornice; brass knobs."""
    P = {"body": [], "door": [], "glass": [], "metal": []}
    zc, zt = leg_h, H - 0.05
    yf = -D / 2 + 0.02
    P["body"].append(_rbox("case", W, D - 0.02, zt - zc, (0, 0.01, zc), 0.002))
    P["body"].append(_rbox("cor1", W + 0.03, D + 0.005, 0.03, (0, 0.0025, zt), 0.004))
    P["body"].append(_rbox("cor2", W + 0.06, D + 0.02, 0.02, (0, -0.005, zt + 0.03), 0.004))
    P["body"].append(_rbox("base", W + 0.02, D, 0.06, (0, 0.0, zc), 0.004))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"] += [_turned(f"foot{sx}{sy}", [(0, 0), (0.024, 0), (0.03, 0.03), (0.026, 0.07), (0.03, zc), (0, zc)], sx * (W / 2 - 0.04), sy * (D / 2 - 0.05), 32)]
    zm = zc + 0.06 + (zt - zc - 0.06) * 0.42
    _panel_door(P, W - 0.02, zm - zc - 0.064, 0, zc + 0.062, yf - 0.02, 0.02, "door", rail=0.06)
    dh = zt - zm - 0.006; z0 = zm + 0.003; dw = W - 0.02
    fr = sbox(-dw / 2, 0, dw / 2, dh).difference(sbox(-dw / 2 + 0.05, 0.05, dw / 2 - 0.05, dh - 0.05))
    bars = [sbox(-0.006, 0.05, 0.006, dh - 0.05)] + [sbox(-dw / 2 + 0.05, 0.05 + (dh - 0.10) * j / 3 - 0.006, dw / 2 - 0.05, 0.05 + (dh - 0.10) * j / 3 + 0.006) for j in (1, 2)]
    d = pc.extrude("gdoor", unary_union([fr] + bars), 0.022, "XZ", 0.0, bevel=0.003); d.location = (0, yf - 0.011, z0); pc.apply_tf(d); P["door"].append(d)
    P["glass"].append(pc.box("pane", (dw - 0.09, 0.004, dh - 0.09), (0, yf - 0.006, z0 + dh / 2), 0.0))
    for k in range(2):
        P["glass"].append(_rbox(f"shelf{k}", W - 0.05, D - 0.08, 0.008, (0, 0.0, z0 + dh * (k + 1) / 3), 0.001))
    P["metal"].append(_knob("k1", dw / 2 - 0.04, yf - 0.02, z0 + 0.12, 0.013))
    P["metal"].append(_knob("k2", dw / 2 - 0.04, yf - 0.02, zm - 0.12, 0.013))
    return P


def stool_vanity(W=0.46, D=0.36, H=0.48, leg_h=0.36):
    """Upholstered vanity stool: buttoned seat with piping on four turned legs joined by an
    H-stretcher."""
    P = {"fabric": [], "legs": []}
    seat, welts = pc.soft_box("seat", (W, D, H - leg_h), (0, 0, leg_h + (H - leg_h) / 2), 0.025, 8, 0.012, 0.006, welts=True)
    P["fabric"] += [seat] + welts
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"] += _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), leg_h + 0.002, 0.022)
        P["legs"].append(_rbox(f"st{sx}", 0.018, D - 0.08 - 0.03, 0.022, (sx * (W / 2 - 0.04), 0, 0.12), 0.003))
    P["legs"].append(_rbox("stc", W - 0.08 - 0.03, 0.018, 0.022, (0, 0, 0.12), 0.003))
    return P


def shelf_glass_gallery(W=0.60, D=0.15):
    """Glass shelf on two cast brackets with a gallery rail along the front."""
    P = {"glass": [], "metal": []}
    t = 0.008; zs = 0.06
    P["glass"].append(_rbox("glass", W, D, t, (0, 0, zs), 0.0015))
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.06)
        P["metal"].append(_diskY(f"fl{sx}", 0.024, 0.008, D / 2 - 0.008, x, zs - 0.01))
        P["metal"].append(pc.tube(f"brk{sx}", [(x, D / 2 - 0.008, zs - 0.01), (x, D / 2 - 0.05, zs - 0.012), (x, -D / 2 + 0.02, zs - 0.002)], [0.007] * 3, ring=16))
        P["metal"].append(_rbox(f"clip{sx}", 0.03, 0.03, 0.02, (x, -D / 2 + 0.025, zs - 0.006), 0.004))
        P["metal"].append(_rod(f"post{sx}", (x, -D / 2 + 0.025, zs + t), (x, -D / 2 + 0.025, zs + t + 0.04), 0.004))
    P["metal"].append(_rod("gallery", (-W / 2 + 0.03, -D / 2 + 0.025, zs + t + 0.04), (W / 2 - 0.03, -D / 2 + 0.025, zs + t + 0.04), 0.005))
    for sx in (-1, 1):
        P["metal"].append(pc.sphere(f"gend{sx}", 0.008, (sx * (W / 2 - 0.03), -D / 2 + 0.025, zs + t + 0.04), 16))
    return P


# ================================================================== MIRRORS / DECOR
def mirror_moulded(W=0.70, H=1.00, f=0.06, t=0.04):
    """Rectangular mirror in a moulded frame with an inner bead and a bevelled-edge glass."""
    P = {"glass": [], "frame": []}
    outline = sbox(-W / 2, 0, W / 2, H)
    ring = outline.difference(outline.buffer(-f, join_style=2))
    P["frame"].append(_ext_xz("frame", ring, -t / 2, t / 2, bevel=0.008))
    inner = outline.buffer(-f, join_style=2)
    P["frame"].append(_ext_xz("bead", inner.buffer(0.008, join_style=2).difference(inner.buffer(-0.002, join_style=2)), -t / 2 - 0.004, -t / 2 + 0.012, bevel=0.004))
    P["glass"].append(_ext_xz("mirror", inner.buffer(0.004, join_style=2), -t / 2 + 0.012, -t / 2 + 0.017, bevel=0.003))
    P["frame"].append(_ext_xz("back", inner.buffer(0.004, join_style=2), -t / 2 + 0.017, t / 2 - 0.002))
    return P


def mirror_oval_brass(W=0.60, H=0.85, f=0.025, t=0.03):
    """Oval mirror in a slim moulded brass frame with an inner bead."""
    P = {"glass": [], "frame": []}
    ell = affinity.translate(affinity.scale(Point(0, 0).buffer(1.0, quad_segs=64), W / 2, H / 2), 0, H / 2)
    inner = ell.buffer(-f, 64)
    P["frame"].append(_ext_xz("frame", ell.difference(inner), -t / 2, t / 2, bevel=0.007))
    P["frame"].append(_ext_xz("bead", inner.buffer(0.006, 64).difference(inner.buffer(-0.002, 64)), -t / 2 - 0.003, -t / 2 + 0.01, bevel=0.003))
    P["glass"].append(_ext_xz("mirror", inner.buffer(0.004, 64), -t / 2 + 0.01, -t / 2 + 0.015, bevel=0.002))
    P["frame"].append(_ext_xz("back", inner.buffer(0.004, 64), -t / 2 + 0.015, t / 2 - 0.002))
    return P


def radiator_column(W=0.60, H=0.80, cols=3, sec=0.046, rail=True):
    """Traditional column radiator with a towel rail above: cast-look sections, top and bottom
    headers, feet, valves, and a rail on two stands."""
    P = {"metal": []}
    m = P["metal"]
    n = int(W / sec)
    D_ = 0.022 * cols * 2 + 0.01
    for i in range(n):
        x = -W / 2 + sec / 2 + i * sec
        for c in range(cols):
            y = -D_ / 2 + 0.015 + c * 0.044
            m.append(pc.lathe(f"c{i}{c}", [(0, 0.10), (0.011, 0.10), (0.014, 0.125), (0.014, H - 0.025), (0.011, H), (0, H)], 20))
            _move([m[-1]], (x, y, 0))
    m.append(_rbox("htop", W, D_, 0.03, (0, 0, H - 0.06), 0.008))
    m.append(_rbox("hbot", W, D_, 0.03, (0, 0, 0.11), 0.008))
    for sx in (-1, 1):
        x = sx * (W / 2 - sec * 1.5)
        m.append(_rbox(f"foot{sx}", 0.05, D_ + 0.02, 0.10, (x, 0, 0.0), 0.006))
        m.append(_rod(f"valve{sx}", (sx * (W / 2 + 0.005), 0, 0.125), (sx * (W / 2 + 0.06), 0, 0.125), 0.012))
        m.append(_rod(f"vstem{sx}", (sx * (W / 2 + 0.045), 0, 0.125), (sx * (W / 2 + 0.045), 0, 0.0), 0.009))
        m.append(pc.cyl(f"vcap{sx}", 0.016, 0.03, (sx * (W / 2 + 0.06), 0, 0.125), 24, 0.002))
        _rot([m[-1]], "y", 90, about=(sx * (W / 2 + 0.06), 0, 0.125))
    if rail:
        for sx in (-1, 1):
            x = sx * (W / 2 - 0.03)
            m.append(_rod(f"rst{sx}", (x, -D_ / 2 - 0.01, H), (x, -D_ / 2 - 0.01, H + 0.10), 0.008))
        m.append(_rod("rail", (-W / 2, -D_ / 2 - 0.01, H + 0.10), (W / 2, -D_ / 2 - 0.01, H + 0.10), 0.012))
        for sx in (-1, 1):
            m.append(pc.sphere(f"rend{sx}", 0.016, (sx * W / 2, -D_ / 2 - 0.01, H + 0.10), 16))
    return P


def towel_ring(R=0.09):
    """Towel ring on a round rose with a short knuckle."""
    P = {"metal": []}
    m = P["metal"]
    zr = 0.0
    m.append(_diskY("rose", 0.028, 0.01, -0.01, 0, 0.0))
    m.append(_rod("arm", (0, -0.01, 0.0), (0, -0.05, 0.0), 0.009))
    m.append(pc.sphere("knuckle", 0.013, (0, -0.055, 0.0), 20))
    ring = pc.lathe("ring", [(R + 0.006 * math.cos(a), 0.006 * math.sin(a)) for a in np.linspace(-math.pi, math.pi, 17)], 96)
    _rot([ring], "x", 90); _move([ring], (0, -0.055, -R - 0.006))
    m.append(ring)
    _move(m, (0, 0, 2 * R + 0.012))
    return P


def towel_bar_double(L=0.60, d=0.11):
    """Double towel bar: two parallel bars on cast posts, round roses."""
    P = {"metal": []}
    m = P["metal"]
    for sx in (-1, 1):
        x = sx * (L / 2 - 0.02)
        m.append(_diskY(f"rose{sx}", 0.028, 0.01, -0.01, x, 0.03))
        m.append(pc.tube(f"post{sx}", [(x, -0.01, 0.03), (x, -0.05, 0.03), (x, -0.085, 0.045), (x, -d, 0.06)], [0.009, 0.008, 0.008, 0.008], ring=20))
        m.append(pc.sphere(f"k{sx}", 0.011, (x, -0.05, 0.03), 16))
    m.append(_rod("bar1", (-L / 2, -0.05, 0.03), (L / 2, -0.05, 0.03), 0.009))
    m.append(_rod("bar2", (-L / 2, -d, 0.06), (L / 2, -d, 0.06), 0.009))
    for sx in (-1, 1):
        for y, z in ((-0.05, 0.03), (-d, 0.06)):
            m.append(pc.sphere(f"end{sx}{y}", 0.011, (sx * L / 2, y, z), 16))
    _move(m, (0, d / 2 + 0.01, 0))
    return P


def roll_holder_cover(W=0.18):
    """Toilet roll holder with a hinged cover plate, on a round rose."""
    P = {"metal": [], "paper": []}
    m = P["metal"]
    m.append(_diskY("rose", 0.028, 0.01, -0.01, -W / 2 + 0.03, 0.05))
    m.append(_rod("arm", (-W / 2 + 0.03, -0.01, 0.05), (-W / 2 + 0.03, -0.075, 0.05), 0.007))
    m.append(_rod("pin", (-W / 2 + 0.03, -0.075, 0.05), (W / 2 - 0.02, -0.075, 0.05), 0.006))
    cov = pc.extrude("cover", Polygon([(a, b) for a, b in [(-0.0, 0.0)] + [(0.065 * math.cos(t_), 0.065 * math.sin(t_)) for t_ in np.linspace(math.pi * 0.05, math.pi * 0.95, 24)]]).buffer(0), W - 0.05, "YZ", 0.0, bevel=0.001)
    _move([cov], (0.0 + 0.005, -0.075, 0.05 + 0.002))
    m.append(cov)
    roll = pc.lathe("roll", [(0.023, 0.0), (0.058, 0.0), (0.058, 0.098), (0.023, 0.098), (0.023, 0.0)], 64)
    _rot([roll], "y", 90); _move([roll], (-W / 2 + 0.035 + 0.003, -0.075, 0.05)); P["paper"].append(roll)
    _move(m + P["paper"], (0, 0, 0.012))
    return P


def tumbler_wall():
    """Wall tumbler holder: rose, arm and ring holding a glass tumbler."""
    P = {"metal": [], "glass": []}
    m = P["metal"]
    m.append(_diskY("rose", 0.028, 0.01, -0.01, 0, 0.06))
    m.append(_rod("arm", (0, -0.01, 0.06), (0, -0.06, 0.06), 0.008))
    ring = pc.lathe("ring", [(0.038 + 0.005 * math.cos(a), 0.06 + 0.005 * math.sin(a)) for a in np.linspace(-math.pi, math.pi, 17)], 64)
    _move([ring], (0, -0.10, 0)); m.append(ring)
    m.append(pc.lathe("tumbler", [(0, 0), (0.03, 0), (0.035, 0.11), (0.032, 0.11), (0.027, 0.006), (0, 0.006)], 64))
    _move([m[-1]], (0, -0.10, 0.0)); P["glass"].append(m.pop())
    return P


def tray_apothecary():
    """Marble vanity tray with two glass apothecary jars (brass lids) and a soap dispenser."""
    P = {"stone": [], "glass": [], "metal": []}
    P["stone"].append(_rbox("tray", 0.30, 0.15, 0.014, (0, 0, 0), 0.005))
    P["stone"].append(_rbox("lip", 0.30, 0.15, 0.01, (0, 0, 0.012), 0.004))
    z = 0.016
    for i, (x, h) in enumerate(((-0.09, 0.13), (-0.005, 0.10))):
        P["glass"].append(pc.lathe(f"jar{i}", [(0, z), (0.032, z), (0.034, z + 0.006), (0.034, z + h - 0.02), (0.026, z + h - 0.01), (0.024, z + h), (0.021, z + h),
                                               (0.021, z + h - 0.008), (0.029, z + h - 0.02), (0.029, z + 0.008), (0, z + 0.008)], 64))
        _move([P["glass"][-1]], (x, 0.01, 0))
        P["metal"].append(pc.lathe(f"lid{i}", [(0, z + h - 0.006), (0.027, z + h - 0.006), (0.027, z + h + 0.012), (0.012, z + h + 0.016), (0.008, z + h + 0.03),
                                               (0.0, z + h + 0.032)], 48))
        _move([P["metal"][-1]], (x, 0.01, 0))
    P["glass"].append(pc.lathe("disp", [(0, z), (0.03, z), (0.033, z + 0.01), (0.033, z + 0.12), (0.02, z + 0.14), (0.012, z + 0.145), (0, z + 0.145)], 64))
    _move([P["glass"][-1]], (0.09, 0.0, 0))
    P["metal"].append(pc.lathe("collar", [(0, z + 0.14), (0.014, z + 0.14), (0.014, z + 0.152), (0, z + 0.152)], 32)); _move([P["metal"][-1]], (0.09, 0, 0))
    P["metal"].append(_rod("stem", (0.09, 0, z + 0.152), (0.09, 0, z + 0.172), 0.006))
    P["metal"].append(pc.tube("nozzle", [(0.09, 0, z + 0.172), (0.09, 0, z + 0.18), (0.09, -0.01, z + 0.184), (0.09, -0.04, z + 0.184)], [0.006] * 4, ring=16))
    return P


# ================================================================== LIGHTING
def sconce_bell(reach=0.16):
    """IP44 wall light: round brass back plate, swan arm, gallery and a fluted glass bell shade
    open at the bottom."""
    P = {"metal": [], "glass": [], "bulb": []}
    zc = 0.08
    P["metal"].append(_diskY("plate", 0.06, 0.014, -0.014, 0, zc, 64, 0.003))
    pts = [(0, -0.014, zc)] + [(0, -0.014 - reach * 0.5 * (1 - math.cos(math.radians(a))), zc + 0.06 * math.sin(math.radians(a))) for a in range(15, 181, 15)]
    P["metal"].append(pc.tube("arm", pts, [0.0065] * len(pts), ring=20))
    xg, yg, zg = 0, pts[-1][1], pts[-1][2]
    P["metal"].append(pc.lathe("gallery", [(0, zg - 0.03), (0.026, zg - 0.03), (0.028, zg - 0.02), (0.02, zg - 0.006), (0.006, zg), (0, zg)], 48))
    _move([P["metal"][-1]], (0, yg, 0))
    zs = zg - 0.03
    bell = pc.lathe("bell", [(0.024, zs), (0.03, zs - 0.01), (0.05, zs - 0.06), (0.07, zs - 0.12), (0.072, zs - 0.13), (0.068, zs - 0.13),
                             (0.066, zs - 0.12), (0.046, zs - 0.06), (0.026, zs - 0.01), (0.02, zs)], 96)
    _move([bell], (0, yg, 0)); P["glass"].append(bell)
    P["bulb"].append(pc.sphere("bulb", 0.02, (0, yg, zs - 0.04), 20))
    _move(P["metal"] + P["glass"] + P["bulb"], (0, 0, 0.12))
    return P


def ceiling_flush_dome(R=0.15):
    """Flush ceiling light: brass ceiling plate with a turned rim holding an opal glass dome,
    finial at the bottom. IP44."""
    P = {"metal": [], "glass": [], "bulb": []}
    H = 0.16
    P["metal"].append(pc.lathe("plate", [(0, H), (R + 0.015, H), (R + 0.015, H - 0.01), (R + 0.005, H - 0.025), (R - 0.005, H - 0.025), (R - 0.005, H - 0.02), (0, H - 0.02)], 96))
    P["glass"].append(pc.lathe("dome", [(R - 0.006, H - 0.022)] + [(R * math.cos(math.radians(a)) - 0.006 * (a / 90), H - 0.022 - (H - 0.03) * math.sin(math.radians(a))) for a in range(10, 91, 10)][:-1]
                               + [(0, 0.012)], 96))
    P["metal"].append(pc.lathe("finial", [(0, 0), (0.008, 0.002), (0.012, 0.01), (0.006, 0.018), (0.009, 0.024), (0, 0.026)], 32))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, H - 0.06), 20))
    return P


# ================================================================== ARCHITECTURAL
def wainscot_panel(W=1.20, H=1.10, t=0.022, n=2, rail_h=0.06):
    """Paint-grade wall panelling (dado): base board, panels with applied bolection moulding,
    chair rail on top. One section W wide."""
    P = {"body": []}
    b = P["body"]
    b.append(_rbox("board", W, t, H - rail_h, (0, -t / 2, 0), 0.001))
    b.append(_rbox("skirt", W, t + 0.012, 0.14, (0, -t / 2 - 0.006, 0), 0.003))
    b.append(_rbox("rail", W, t + 0.03, rail_h * 0.55, (0, -t / 2 - 0.015, H - rail_h), 0.006))
    b.append(_rbox("rail2", W, t + 0.018, rail_h * 0.45, (0, -t / 2 - 0.009, H - rail_h * 0.45), 0.004))
    pw = (W - 0.10 * (n + 1)) / n
    for i in range(n):
        x0 = -W / 2 + 0.10 + i * (pw + 0.10)
        ring = sbox(x0, 0.22, x0 + pw, H - rail_h - 0.10).difference(sbox(x0 + 0.025, 0.245, x0 + pw - 0.025, H - rail_h - 0.125))
        b.append(_ext_xz(f"mould{i}", ring, -t - 0.012, -t + 0.0005, bevel=0.005))
    return P


def threshold_marble(W=0.90, D=0.15, t=0.02):
    """Marble threshold (saddle) with eased long edges, set between floor finishes."""
    P = {"stone": []}
    P["stone"].append(_rbox("saddle", W, D, t, (0, 0, 0), 0.006))
    return P
