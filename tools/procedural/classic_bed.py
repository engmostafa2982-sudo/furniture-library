"""Procedural modern-classic master-bedroom pieces (batch 12). Every function returns
{slot: [objects]} in metres, Z up, front -Y (beds: foot end at -Y, headboard at +Y; wall
pieces: wall at +Y; ceiling pieces: ceiling at the top). build_item.py assigns materials and
normalises. Designs are original to this library; sizes follow lacquered, upholstered and
marble-topped bedroom furniture sold in Saudi Arabia (king 180 x 200, super king 200 x 200)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _sq_leg, _knob, _bar_pull, _fluted_panel, _bedding, _pillow
from entrance import _turned, _turned_leg, _panel_door, _plinth_moulding, _top_moulding, _fluted_column_xs, _tufted_top
from warm_living import _soft, _ext, _ribs
from boho import _shell
from boho_bed import _xz, _arch_outline, _ring_tube


# ================================================================ helpers
def _upright(objs, x, y_back, zc):
    """Stand a horizontally built cushion (top face up, centred on x = y = 0, z from 0) on
    its edge: its top face turns to -Y, its back lies on the plane y = y_back."""
    for o in objs:
        o.rotation_euler = (math.radians(90), 0, 0); o.location = (x, y_back, zc); pc.apply_tf(o)
    return objs


def _tufted_panel(name, W, H, T, x, y_back, z0, nx, ny, dimple=0.028):
    """Upright diamond-tufted panel W x H x T, buttons on a diamond grid, back on y_back."""
    cuts = int(min(160, max(26, max(W, H) / 0.013)))     # ~13 mm mesh so the dimples and pleats resolve, then decimated
    return _upright(_tufted_top(name, W, H, T, 0.0, nx, ny, dimple, cuts=cuts, max_faces=int(110000 * min(1.0, W * H / 2.5))), x, y_back, z0 + H / 2)


def _bun(name, x, y, h, r=0.04):
    """Turned bun foot."""
    p = [(0, 0), (r * 0.70, 0), (r * 0.95, h * 0.25), (r, h * 0.5), (r * 0.9, h * 0.78), (r * 0.62, h * 0.92), (r * 0.66, h), (0, h)]
    return _turned(name, p, x, y, 32)


def _sabot_leg(P, name, x, y, h, top=0.045, bot=0.026, sab=0.05, lslot="legs", mslot="metal"):
    """Tapered square leg ending in an aged-brass sabot (shoe)."""
    P[mslot].append(_sq_leg(name + "_sab", x, y, sab, bot + 0.004, bot + 0.002))
    P[lslot].append(_sq_leg(name, x, y, h - sab + 0.0005, top, bot + 0.0015, z0=sab - 0.0005))


def _bail(name, cx, y, z, w=0.085, slot_list=None):
    """Bail pull: two round brass rosettes and a hanging D-shaped bail. y = drawer face."""
    out = []
    for s in (-1, 1):
        r = pc.cyl(f"{name}_ros{s}", 0.011, 0.006, (0, 0, 0), 24, 0.001)
        r.rotation_euler = (math.radians(90), 0, 0); r.location = (cx + s * w / 2, y - 0.003, z + 0.012); pc.apply_tf(r); out.append(r)
    pts = [(cx - w / 2, y - 0.009, z + 0.012)]
    for a in np.linspace(math.pi, 2 * math.pi, 13):
        pts.append((cx + w / 2 * math.cos(a), y - 0.012 - 0.004 * math.sin(a + math.pi), z + 0.012 + 0.034 * math.sin(a)))
    pts.append((cx + w / 2, y - 0.009, z + 0.012))
    out.append(pc.tube(f"{name}_bail", pts, [0.0035] * len(pts), 12))
    return out


def _ring_pull(name, cx, y, z, R=0.022):
    """Ring pull: brass rosette and a hanging ring (in the plane of the drawer face)."""
    r = pc.cyl(f"{name}_ros", 0.012, 0.008, (0, 0, 0), 24, 0.001)
    r.rotation_euler = (math.radians(90), 0, 0); r.location = (cx, y - 0.004, z); pc.apply_tf(r)
    ring = _ring_tube(f"{name}_ring", R, 0.0, 0.0035, n=48)
    ring.rotation_euler = (math.radians(90), 0, 0); ring.location = (cx, y - 0.011, z - R + 0.004); pc.apply_tf(ring)
    return [r, ring]


def _marble_top(name, W, D, z, t=0.025, edge=0.006):
    """Stone top with a softened ogee-like edge (two bevelled slabs)."""
    return [pc.box(name, (W, D, t * 0.6), (0, 0, z + t * 0.3), edge, 3),
            pc.box(name + "_up", (W - 0.008, D - 0.008, t * 0.45), (0, 0, z + t * 0.6 + t * 0.2), edge * 0.8, 3)]


def _moulded_drawers(P, W, z0, heights, y_case, cols=1, gap=0.004, rail=0.032, pull="bail"):
    """Stack of raised-panel drawer fronts on a case whose front face is y_case, bottom up.
    heights: list of row heights; cols: columns per row (int or list)."""
    z = z0
    for r, h in enumerate(heights):
        nc = cols[r] if isinstance(cols, (list, tuple)) else cols
        fw = (W - gap * (nc + 1)) / nc
        for c in range(nc):
            cx = -W / 2 + gap + fw / 2 + c * (fw + gap)
            _panel_door(P, fw, h - gap, cx, z + gap / 2, y_case - 0.018 + 0.002, 0.018, "drawer", rail=rail, field_t=0.005)
            yf = y_case - 0.018 + 0.002 - 0.004
            if pull == "bail":
                P["handle"] += _bail(f"pull{r}{c}", cx, yf, z + h / 2 + 0.004, min(0.09, fw * 0.3))
            elif pull == "ring":
                P["handle"] += _ring_pull(f"pull{r}{c}", cx, yf, z + h / 2 + 0.01)
            else:
                P["handle"].append(_knob(f"pull{r}{c}", cx, yf + 0.002, z + h / 2))
        z += h


def _door_two_panel(P, w, h, cx, z0, y_front, t=0.022, slot="door", rail=0.075, split=0.62):
    """Tall door with two raised moulded panels (upper tall, lower short)."""
    P[slot].append(pc.box(f"{slot}_{cx:.3f}", (w, t, h), (cx, y_front + t / 2, z0 + h / 2), 0.0015))
    zs = z0 + rail + (h - 3 * rail) * (1 - split)
    for k, (za, zb) in enumerate(((z0 + rail, zs), (zs + rail, z0 + h - rail))):
        ow, oh = w - 2 * rail, zb - za
        ring = sbox(-ow / 2, 0, ow / 2, oh).difference(sbox(-ow / 2 + 0.014, 0.014, ow / 2 - 0.014, oh - 0.014))
        m = pc.extrude(f"{slot}_m{k}_{cx:.3f}", ring, 0.009, "XZ", 0.0, bevel=0.004)
        m.location = (cx, y_front - 0.0045 + 0.0005, za); pc.apply_tf(m); P[slot].append(m)
        f = pc.box(f"{slot}_f{k}_{cx:.3f}", (ow - 0.06, 0.006, oh - 0.06), (cx, y_front - 0.003 + 0.0005, za + oh / 2), 0.005, 1)
        P[slot].append(f)


def _chapeau(W, z_side, rise, z0=0.0, n=64):
    """Outline with a gentle raised centre on top (chapeau de gendarme), straight sides."""
    xs = np.linspace(-W / 2, W / 2, n)
    top = [(x, z_side + rise * math.cos(math.pi * x / W) ** 2) for x in xs]
    return Polygon([(-W / 2, z0)] + top + [(W / 2, z0)])


def _shade_drum(name, rb, rt, z0, h, t=0.0025):
    """Tapered fabric shade (open shell)."""
    return pc.lathe(name, [(rb, z0), (rt, z0 + h), (rt - t, z0 + h), (rb - t, z0), (rb, z0)], segs=96)


def _bulb(name, x, y, z, s=1.0, candle=False):
    if candle:
        prof = [(0, 0), (0.008, 0.002), (0.013, 0.02), (0.012, 0.04), (0.006, 0.058), (0, 0.065)]
    else:
        prof = [(0, 0), (0.012, 0.002), (0.028, 0.022), (0.031, 0.042), (0.026, 0.062), (0.012, 0.072), (0, 0.074)]
    o = pc.lathe(name, [(r * s, z_ * s) for r, z_ in prof], segs=32); o.location = (x, y, z); pc.apply_tf(o); return o


def _spider(P, name, rt, z, slot="metal"):
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.3
        P[slot].append(pc.tube(f"{name}{k}", [(0, 0, z), ((rt - 0.004) * math.cos(a), (rt - 0.004) * math.sin(a), z)], [0.0016] * 2, 8))


def _crystal(name, x, y, z, L=0.04, W=0.016):
    """Faceted crystal drop (octagonal bipyramid, sharp facets) hanging from z."""
    o = pc.lathe(name, [(0, z), (W / 2, z - L * 0.35), (W * 0.3, z - L * 0.8), (0, z - L)], segs=8, smooth_angle=5)
    o.location = (x, y, 0); pc.apply_tf(o); return o


# ================================================================ BEDS
def bed_tufted_wing(mw=1.80, ml=2.00, head_h=1.60, ht=0.14, wing=0.24, rail_h=0.30, foot_h=0.07, mat_h=0.25):
    """King bed: tall diamond-tufted velvet headboard with angled side wings, upholstered
    side and foot rails, turned bun feet; made up with bedding."""
    P = {"fabric": [], "legs": [], "bedding": [], "cushion": []}
    W = mw + 0.12; L = ml + 0.10 + ht; yh = L / 2; rt = 0.09
    P["fabric"] += _tufted_panel("hb", W, head_h - foot_h, ht, 0.0, yh, foot_h, 8, 5, 0.03)
    for s in (-1, 1):
        c, ws = pc.soft_box(f"wing{s}", (wing, ht * 0.8, head_h - foot_h - 0.04), (s * wing / 2, -ht * 0.4, foot_h + (head_h - foot_h - 0.04) / 2), 0.03, 10, 0.012, 0.006, welts=True, welt_r=0.0045)
        for o in [c] + ws:
            o.rotation_euler = (0, 0, math.radians(-s * 22)); o.location = (s * (W / 2 - 0.004), yh - 0.002, 0); pc.apply_tf(o)
        P["fabric"] += [c] + ws
    y_foot = -L / 2 + rt / 2
    c, ws = pc.soft_box("foot", (W, rt, rail_h), (0, y_foot, foot_h + rail_h / 2), 0.025, 8, 0.008, 0.004, welts=True)
    P["fabric"] += [c] + ws
    side_len = (yh - ht) - (-L / 2 + rt) + 0.01; yc = ((yh - ht) + (-L / 2 + rt)) / 2
    for s in (-1, 1):
        c, ws = pc.soft_box(f"side{s}", (rt, side_len, rail_h), (s * (W / 2 - rt / 2), yc, foot_h + rail_h / 2), 0.025, 8, 0.008, 0.004, welts=True)
        P["fabric"] += [c] + ws
    P["legs"].append(pc.box("deck", (W - 2 * rt, side_len, 0.02), (0, yc, foot_h + rail_h - 0.07), 0.002))
    for sx in (-1, 1):
        for y in (-L / 2 + 0.06, 0.0, yh - ht - 0.05):
            P["legs"].append(_bun(f"foot{sx}{y:.2f}", sx * (W / 2 - 0.05), y, foot_h + 0.002, 0.04))
    _bedding(P, mw, ml, foot_h + rail_h - 0.06, mat_h, yh - ht - 0.012, seed=21, r=0.10, drop=0.26)
    return P


def bed_panel_moulded(mw=2.00, ml=2.00, head_h=1.42, rise=0.10, ht=0.09, rail_h=0.26, leg_h=0.17, mat_h=0.25):
    """Super-king bed: lacquered headboard with a raised-centre (chapeau) top and projecting
    cap moulding, bolection-moulded frame round an upholstered inset panel, lacquered rails
    with an applied bead, tapered legs in brass sabots; made up with bedding."""
    P = {"frame": [], "fabric": [], "metal": [], "legs": [], "bedding": [], "cushion": []}
    W = mw + 0.10; L = ml + 0.06 + ht; yh = L / 2; rt = 0.05
    out = _chapeau(W, head_h - rise, rise)
    P["frame"].append(_xz("hb", out, ht, yh - ht / 2, bevel=0.005))
    cap = out.difference(affinity.translate(out, 0, -0.05)).intersection(sbox(-W, head_h - rise - 0.06, W, 3))
    P["frame"].append(_xz("hb_cap", cap.buffer(0.012, join_style=2), ht + 0.03, yh - ht / 2 - 0.005, bevel=0.008))
    z_in = leg_h + rail_h + 0.06
    inner = _soft(out.buffer(-0.13, join_style=2).intersection(sbox(-W, z_in, W, 3)), 0.035)
    ring = inner.buffer(0.035, join_style=1).difference(inner)
    P["frame"].append(_xz("hb_mould", ring, 0.022, yh - ht - 0.011 + 0.002, bevel=0.008))
    P["fabric"].append(_xz("hb_pad", inner.buffer(0.004), 0.05, yh - ht - 0.025 + 0.004, bevel=0.022))
    for s in (-1, 1):
        P["frame"].append(pc.box(f"side{s}", (rt, L - ht - rt, rail_h), (s * (W / 2 - rt / 2), -ht / 2 + rt / 2, leg_h + rail_h / 2), 0.004))
        P["frame"].append(pc.tube(f"bead{s}", [(s * (W / 2 + 0.002), -L / 2 + rt + 0.01, leg_h + rail_h * 0.62), (s * (W / 2 + 0.002), yh - ht - 0.01, leg_h + rail_h * 0.62)], [0.006, 0.006], 12))
    P["frame"].append(pc.box("foot", (W, rt, rail_h), (0, -L / 2 + rt / 2, leg_h + rail_h / 2), 0.004))
    P["frame"].append(pc.tube("bead_f", [(-W / 2 + 0.01, -L / 2 - 0.002, leg_h + rail_h * 0.62), (W / 2 - 0.01, -L / 2 - 0.002, leg_h + rail_h * 0.62)], [0.006, 0.006], 12))
    P["frame"].append(pc.box("deck", (W - 2 * rt, L - ht - rt, 0.02), (0, -ht / 2 + rt / 2, leg_h + rail_h - 0.06), 0.002))
    for sx in (-1, 1):
        _sabot_leg(P, f"leg{sx}", sx * (W / 2 - 0.03), -L / 2 + 0.03, leg_h + 0.002, 0.05, 0.03, 0.05)
    _sabot_leg(P, "legm", 0.0, 0.0, leg_h + 0.002, 0.05, 0.03, 0.05)
    _bedding(P, mw, ml, leg_h + rail_h - 0.05, mat_h, yh - ht - 0.012, seed=22, r=0.10, drop=0.24)
    return P


def bed_arch_channel(mw=1.80, ml=2.00, head_h=1.50, rise=0.36, ht=0.13, ch=0.11, base_h=0.34, plinth=0.07, mat_h=0.25):
    """King bed: arched headboard in vertical channel-tufted velvet, fully upholstered base
    on a recessed polished-brass plinth; made up with bedding."""
    P = {"fabric": [], "metal": [], "bedding": [], "cushion": []}
    W = mw + 0.14; L = ml + 0.08 + ht; yh = L / 2
    R = (W * W / 4 + rise * rise) / (2 * rise); zc = head_h - R
    n = int(round(W / ch)); cw = W / n
    for i in range(n):
        x = -W / 2 + cw * (i + 0.5)
        h = zc + math.sqrt(max(R * R - x * x, 0)) - 0.01
        c, _ = pc.soft_box(f"ch{i}", (cw - 0.004, h, ht * 0.55), (0, 0, 0), 0.028, 8, 0.016, 0.006, welts=False)
        c.rotation_euler = (math.radians(90), 0, 0); c.location = (x, yh - ht * 0.42, h / 2 + 0.004); pc.apply_tf(c)
        P["fabric"].append(c)
    P["fabric"].append(_xz("hb_back", _arch_outline(W - 0.01, 0.002, head_h - 0.02, rise), ht * 0.45, yh - ht * 0.225, bevel=0.006))
    c, ws = pc.soft_box("base", (W, L - ht, base_h - plinth), (0, -ht / 2, plinth + (base_h - plinth) / 2), 0.035, 10, 0.006, 0.006, welts=True, welt_r=0.005)
    P["fabric"] += [c] + ws
    P["metal"].append(pc.box("plinth", (W - 0.12, L - ht - 0.12, plinth), (0, -ht / 2, plinth / 2 + 0.0005), 0.002))
    _bedding(P, mw, ml, base_h - 0.02, mat_h, yh - ht - 0.012, seed=23, r=0.10, drop=0.24)
    return P


def headboard_wall_panels(W=2.00, H=1.30, n=3, t=0.08, gap=0.014):
    """Wall-mounted headboard: three upright diamond-tufted velvet panels under a lacquered
    moulded capping shelf. Wall at +Y; panels hung on French cleats."""
    P = {"fabric": [], "frame": []}
    pw = (W - (n - 1) * gap) / n
    for k in range(n):
        x = -W / 2 + pw / 2 + k * (pw + gap)
        P["fabric"] += _tufted_panel(f"p{k}", pw, H - 0.06, t, x, 0.0, 0.0, 2, 5, 0.026)
    P["frame"].append(pc.box("cap", (W + 0.04, t + 0.05, 0.03), (0, -(t + 0.05) / 2 + 0.001, H - 0.06 + 0.015 + 0.002), 0.006, 3))
    P["frame"].append(pc.box("cap_up", (W + 0.07, t + 0.075, 0.022), (0, -(t + 0.075) / 2 + 0.001, H - 0.06 + 0.03 + 0.011), 0.006, 3))
    P["frame"].append(pc.box("cleat", (W - 0.1, 0.02, 0.06), (0, -0.01 + 0.0005, H - 0.15), 0.002))
    return P


# ================================================================ NIGHTSTANDS
def nightstand_classic(W=0.55, D=0.42, H=0.66, leg_h=0.12, top_t=0.025):
    """Three-drawer nightstand: lacquered case on turned legs, raised-panel drawer fronts with
    brass bail pulls, polished marble top with a moulded edge."""
    P = {"body": [], "drawer": [], "handle": [], "legs": [], "top": []}
    zt = H - top_t
    P["body"].append(pc.box("case", (W, D, zt - leg_h), (0, 0, leg_h + (zt - leg_h) / 2), 0.003))
    P["body"].append(pc.box("base_mould", (W + 0.014, D + 0.007, 0.02), (0, -0.0035, leg_h + 0.01), 0.004, 2))
    hs = [(zt - leg_h - 0.03) / 3] * 3
    _moulded_drawers(P, W - 0.02, leg_h + 0.02, hs, -D / 2, 1, 0.004, 0.03, "bail")
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"] += _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.03), sy * (D / 2 - 0.03), leg_h + 0.002, 0.024)
    P["top"] += _marble_top("top", W + 0.02, D + 0.015, zt, top_t)
    return P


def nightstand_fluted(W=0.50, D=0.40, H=0.60, leg_h=0.20):
    """Two-drawer walnut nightstand: vertically fluted drawer fronts, brass ring pulls,
    tapered legs in brass sabots."""
    P = {"body": [], "drawer": [], "handle": [], "legs": [], "metal": []}
    zt = H - 0.025
    P["body"].append(pc.box("case", (W, D, zt - leg_h), (0, 0, leg_h + (zt - leg_h) / 2), 0.003))
    P["body"].append(pc.box("top", (W + 0.012, D + 0.012, 0.025), (0, 0, H - 0.0125), 0.004, 3))
    fh = (zt - leg_h - 0.012) / 2
    for k in range(2):
        z0 = leg_h + 0.004 + k * (fh + 0.004)
        P["drawer"].append(_fluted_panel(f"dr{k}", W - 0.02, fh, 0.018, 0, -D / 2 - 0.016, z0, pitch=0.02, depth=0.005))
        P["handle"] += _ring_pull(f"ring{k}", 0, -D / 2 - 0.016 - 0.005, z0 + fh / 2 + 0.012)
    for sx in (-1, 1):
        for sy in (-1, 1):
            _sabot_leg(P, f"leg{sx}{sy}", sx * (W / 2 - 0.03), sy * (D / 2 - 0.03), leg_h + 0.002, 0.042, 0.024, 0.045)
    return P


def nightstand_pedestal(Dm=0.45, H=0.58, top_t=0.03):
    """Round pedestal bedside table: marble top, fluted lacquered column with a brass collar,
    stepped round plinth."""
    P = {"top": [], "body": [], "metal": []}
    R = Dm / 2
    P["body"].append(_turned("plinth", [(0, 0), (0.17, 0), (0.17, 0.035), (0.155, 0.04), (0.14, 0.055), (0.125, 0.06), (0, 0.06)], 0, 0, 96))
    z1 = H - top_t - 0.05
    P["body"].append(pc.extrude("column", _fluted_column_xs(0.085, 20, 0.008), z1 - 0.06, "XY", (0.06 + z1) / 2))
    P["metal"].append(_turned("collar", [(0, z1 - 0.004), (0.098, z1 - 0.004), (0.1, z1 + 0.012), (0.094, z1 + 0.02), (0, z1 + 0.02)], 0, 0, 96))
    P["body"].append(_turned("capital", [(0, z1 + 0.02), (0.09, z1 + 0.02), (0.13, z1 + 0.042), (0.14, z1 + 0.05), (0, z1 + 0.05)], 0, 0, 96))
    zt = H - top_t
    P["top"].append(_turned("top", [(0, zt), (R - 0.008, zt), (R, zt + 0.007), (R, zt + top_t - 0.01), (R - 0.01, zt + top_t), (0, zt + top_t)], 0, 0, 128))
    return P


# ================================================================ STORAGE
def dresser_classic(W=1.60, D=0.50, H=0.82, foot_h=0.05, top_t=0.025):
    """Six-drawer dresser: lacquered case on a moulded plinth and turned bun feet, raised-panel
    drawers with brass bail pulls, polished marble top."""
    P = {"body": [], "drawer": [], "handle": [], "legs": [], "top": []}
    pl = 0.05; z0 = foot_h + pl; zt = H - top_t
    _plinth_moulding(P, "body", W, D, foot_h, pl - 0.012)
    P["body"].append(pc.box("case", (W, D, zt - z0), (0, 0, z0 + (zt - z0) / 2), 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_bun(f"foot{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), foot_h + 0.002, 0.035))
    hs = [0.2, 0.2, 0.185]
    k = (zt - z0 - 0.02) / sum(hs); hs = [h * k for h in hs]
    _moulded_drawers(P, W - 0.03, z0 + 0.01, hs, -D / 2, 2, 0.004, 0.035, "bail")
    P["top"] += _marble_top("top", W + 0.03, D + 0.02, zt, top_t)
    return P


def chest_tall(W=0.90, D=0.48, H=1.25, foot_h=0.05):
    """Tall chest of five drawer rows (two small over four full width): lacquered case,
    moulded plinth and cornice, raised-panel drawers, brass bail pulls, bun feet."""
    P = {"body": [], "drawer": [], "handle": [], "legs": []}
    pl = 0.05; z0 = foot_h + pl; zt = H - 0.035
    _plinth_moulding(P, "body", W, D, foot_h, pl - 0.012)
    P["body"].append(pc.box("case", (W, D, zt - z0), (0, 0, z0 + (zt - z0) / 2), 0.003))
    _top_moulding(P, "body", W, D, zt, 0.035, 0.022)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_bun(f"foot{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), foot_h + 0.002, 0.035))
    hs = [0.24, 0.22, 0.2, 0.18, 0.16]
    k = (zt - z0 - 0.02) / sum(hs); hs = [h * k for h in hs]
    _moulded_drawers(P, W - 0.03, z0 + 0.01, hs, -D / 2, [1, 1, 1, 1, 2], 0.004, 0.032, "bail")
    return P


def _wardrobe_case(P, W, D, H, plinth=0.09, cornice=0.07):
    _plinth_moulding(P, "body", W, D - 0.02, 0.0, plinth - 0.012)
    P["body"].append(pc.box("case", (W, D - 0.03, H - plinth - cornice), (0, 0.005, plinth + (H - plinth - cornice) / 2), 0.003))
    zc = H - cornice
    P["body"].append(pc.box("frieze", (W + 0.01, D - 0.02, cornice * 0.45), (0, 0.0, zc + cornice * 0.225), 0.003))
    P["body"].append(pc.box("cornice_lo", (W + 0.04, D + 0.005, cornice * 0.25), (0, -0.0125, zc + cornice * 0.45 + cornice * 0.125), 0.008, 3))
    P["body"].append(pc.box("cornice_hi", (W + 0.07, D + 0.02, cornice * 0.3), (0, -0.02, zc + cornice * 0.7 + cornice * 0.15), 0.005, 3))
    return zc


def wardrobe_classic(W=2.00, D=0.62, H=2.40, doors=4, plinth=0.09):
    """Four-door wardrobe: lacquered case on a moulded plinth with frieze and stepped cornice,
    doors with two raised moulded panels, pairs of brass bar pulls at the meeting stiles;
    inside hanging rails and shelves (not modelled)."""
    P = {"body": [], "door": [], "handle": []}
    zc = _wardrobe_case(P, W, D, H, plinth)
    yf = -(D - 0.03) / 2 + 0.005 - 0.022
    gap = 0.004; dw = (W - gap * (doors + 1)) / doors; dh = zc - plinth - 2 * gap
    for i in range(doors):
        cx = -W / 2 + gap + dw / 2 + i * (dw + gap)
        _door_two_panel(P, dw, dh, cx, plinth + gap, yf)
        side = 1 if i % 2 == 0 else -1
        P["handle"].append(_bar_pull(f"pull{i}", cx + side * (dw / 2 - 0.04), yf - 0.0045, 0.95, 1.35, 0.0065, 0.032))
    return P


def wardrobe_mirror(W=1.50, D=0.62, H=2.30, plinth=0.09):
    """Three-door wardrobe: lacquered case, plinth and cornice as the four-door model; outer
    doors with two raised panels, centre door with a bevelled mirror in a moulded frame."""
    P = {"body": [], "door": [], "handle": [], "glass": []}
    zc = _wardrobe_case(P, W, D, H, plinth)
    yf = -(D - 0.03) / 2 + 0.005 - 0.022
    gap = 0.004; dw = (W - gap * 4) / 3; dh = zc - plinth - 2 * gap
    for i in range(3):
        cx = -W / 2 + gap + dw / 2 + i * (dw + gap)
        if i == 1:
            P["door"].append(pc.box("door_m", (dw, 0.022, dh), (cx, yf + 0.011, plinth + gap + dh / 2), 0.0015))
            rail = 0.07; ow, oh = dw - 2 * rail, dh - 2 * rail
            ring = sbox(-ow / 2 - 0.018, -0.018, ow / 2 + 0.018, oh + 0.018).difference(sbox(-ow / 2, 0, ow / 2, oh))
            m = pc.extrude("door_m_frame", ring, 0.014, "XZ", 0.0, bevel=0.006)
            m.location = (cx, yf - 0.007 + 0.0005, plinth + gap + rail); pc.apply_tf(m); P["door"].append(m)
            g = pc.box("mirror", (ow + 0.004, 0.006, oh + 0.004), (cx, yf - 0.002, plinth + gap + rail + oh / 2), 0.004, 2)
            P["glass"].append(g)
        else:
            _door_two_panel(P, dw, dh, cx, plinth + gap, yf)
        if i != 1:
            side = 1 if i == 0 else -1
            P["handle"].append(_bar_pull(f"pull{i}", cx + side * (dw / 2 - 0.04), yf - 0.0045, 0.95, 1.35, 0.0065, 0.032))
        else:
            P["handle"].append(_bar_pull("pull1", cx - (dw / 2 - 0.04), yf - 0.0045, 0.95, 1.35, 0.0065, 0.032))
    return P


def tv_unit_classic(W=1.60, D=0.45, H=0.62, leg_h=0.12, top_t=0.025):
    """Low media cabinet: lacquered case on turned legs, two vertically fluted doors flanking
    two raised-panel drawers, brass ring pulls, marble top; cable outlet in the back."""
    P = {"body": [], "door": [], "drawer": [], "handle": [], "legs": [], "top": []}
    zt = H - top_t
    P["body"].append(pc.box("case", (W, D, zt - leg_h), (0, 0, leg_h + (zt - leg_h) / 2), 0.003))
    P["body"].append(pc.box("base_mould", (W + 0.014, D + 0.007, 0.02), (0, -0.0035, leg_h + 0.01), 0.004, 2))
    dw = W * 0.30; ch = zt - leg_h - 0.03
    for s in (-1, 1):
        cx = s * (W / 2 - 0.01 - dw / 2)
        P["door"].append(_fluted_panel(f"door{s}", dw, ch, 0.018, cx, -D / 2 - 0.016, leg_h + 0.022, pitch=0.022, depth=0.005))
        P["handle"] += _ring_pull(f"ring{s}", cx - s * (dw / 2 - 0.045), -D / 2 - 0.021, leg_h + 0.022 + ch * 0.55)
    mw = W - 2 * dw - 0.04
    P2 = {"drawer": P["drawer"], "handle": P["handle"]}
    _moulded_drawers(P2, mw, leg_h + 0.02, [ch / 2 + 0.002] * 2, -D / 2, 1, 0.004, 0.03, "ring")
    for sx in (-1, 0, 1):
        for sy in (-1, 1):
            if sx == 0 and sy == 1: continue
            P["legs"] += _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.035), sy * (D / 2 - 0.035), leg_h + 0.002, 0.024)
    P["top"] += _marble_top("top", W + 0.02, D + 0.015, zt, top_t)
    return P


# ================================================================ SEATING
def chair_wingback(W=0.80, D=0.86, H=1.10, seat_h=0.46, leg_h=0.12, arm_h=0.66):
    """Wingback armchair: shaped wings sweeping into rolled arms, tall back with a slight
    rake, loose welted seat cushion, turned front legs and splayed square back legs."""
    P = {"fabric": [], "cushion": [], "legs": []}
    wt = 0.11; yb = D / 2; yf = -D / 2 + 0.03
    # sides (wing + arm) drawn in the side elevation (u = y, v = z)
    prof = [(yf, leg_h), (yb - 0.02, leg_h), (yb - 0.02, H - 0.05), (yb - 0.10, H), (yb - 0.24, H - 0.03), (yb - 0.32, H - 0.12),
            (yb - 0.36, arm_h + 0.20), (yb - 0.40, arm_h + 0.04), (yf + 0.12, arm_h), (yf + 0.02, arm_h - 0.02), (yf, arm_h - 0.08)]
    side = _soft(Polygon(prof), 0.03)
    for s in (-1, 1):
        P["fabric"].append(pc.extrude(f"side{s}", side, wt, "YZ", s * (W / 2 - wt / 2), bevel=0.03))
        P["fabric"].append(pc.tube(f"roll{s}", [(s * (W / 2 - wt / 2), yf - 0.01, arm_h - 0.01), (s * (W / 2 - wt / 2), yb - 0.42, arm_h + 0.02)], [0.062, 0.062], 24))
    # back: tall panel between the wings, raked back 8 degrees about its foot
    bw = W - 2 * wt + 0.02
    back = _soft(sbox(-bw / 2, 0, bw / 2, H - 0.04 - seat_h + 0.06), 0.05)
    b = pc.extrude("back", back, 0.14, "XZ", 0.0, bevel=0.035)
    b.rotation_euler = (math.radians(-8), 0, 0); b.location = (0, yb - 0.09, seat_h - 0.08); pc.apply_tf(b); P["fabric"].append(b)
    # base box and seat cushion
    c, ws = pc.soft_box("base", (W - 2 * wt + 0.02, D - 0.06, seat_h - 0.10 - leg_h), (0, -0.01, leg_h + (seat_h - 0.10 - leg_h) / 2), 0.02, 8, 0.004, 0.004, welts=True)
    P["fabric"] += [c] + ws
    c, ws = pc.soft_box("seat", (W - 2 * wt - 0.004, D - 0.20, 0.12), (0, -0.07, seat_h - 0.06), 0.035, 10, 0.016, 0.008, welts=True, welt_r=0.0045)
    P["cushion"] += [c] + ws
    for s in (-1, 1):
        P["legs"] += _turned_leg(f"legf{s}", s * (W / 2 - 0.06), yf + 0.04, leg_h + 0.002, 0.022)
        bl = _sq_leg(f"legb{s}", 0, 0, leg_h + 0.006, 0.04, 0.026)
        bl.rotation_euler = (math.radians(-10), 0, 0); bl.location = (s * (W / 2 - 0.06), yb - 0.06, 0.0); pc.apply_tf(bl); P["legs"].append(bl)
    return P


def chair_bergere(W=0.66, D=0.70, H=0.95, seat_h=0.46, arm_h=0.66):
    """Bergere-style armchair: carved lacquered frame with an oval medallion back, open arms
    with padded rests on curved supports, turned and fluted front legs, upholstered seat."""
    P = {"frame": [], "fabric": []}
    yb = D / 2 - 0.04; yf = -D / 2 + 0.04; sz = seat_h - 0.07
    # legs
    for s in (-1, 1):
        P["frame"] += _turned_leg(f"legf{s}", s * (W / 2 - 0.04), yf, sz + 0.002, 0.026)
        bl = _sq_leg(f"legb{s}", 0, 0, sz + 0.03, 0.036, 0.024)
        bl.rotation_euler = (math.radians(-9), 0, 0); bl.location = (s * (W / 2 - 0.05), yb, 0.0); pc.apply_tf(bl); P["frame"].append(bl)
    # seat rails and seat
    ring = sbox(-W / 2 + 0.015, yf - 0.025, W / 2 - 0.015, yb + 0.02).difference(sbox(-W / 2 + 0.05, yf + 0.01, W / 2 - 0.05, yb - 0.015))
    P["frame"].append(_ext("rails", _soft(ring, 0.006), sz - 0.07, sz, 0.004))
    c, ws = pc.soft_box("seat", (W - 0.05, D - 0.08, 0.10), (0, 0.0, sz + 0.04), 0.03, 10, 0.02, 0.008, welts=True, welt_r=0.004)
    P["fabric"] += [c] + ws
    # oval medallion back on its own frame, raked back
    bh = H - sz - 0.05; ew, eh = W - 0.14, bh
    ell = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=48), ew / 2, eh / 2)
    fr = ell.difference(ell.buffer(-0.035))
    zb = sz + 0.05 + eh / 2
    frm = pc.extrude("back_frame", fr, 0.035, "XZ", 0.0, bevel=0.008)
    pad = pc.extrude("back_pad", ell.buffer(-0.03), 0.05, "XZ", 0.004, bevel=0.02)
    crest = pc.lathe("crest", [(0, 0), (0.016, 0.0), (0.02, 0.014), (0.012, 0.03), (0.016, 0.04), (0, 0.05)], segs=24)
    crest.rotation_euler = (math.radians(90), 0, 0); crest.location = (0, -0.0, eh / 2 - 0.006); pc.apply_tf(crest)
    for o in (frm, pad, crest):
        o.location = (0, 0, zb); pc.apply_tf(o)
        o.rotation_euler = (math.radians(-10), 0, 0); pc.apply_tf(o); o.location = (0, yb + 0.02 + (zb - sz) * math.tan(math.radians(10)) * 0.0, 0); pc.apply_tf(o)
    P["frame"] += [frm, crest]; P["fabric"].append(pad)
    for s in (-1, 1):   # posts joining the oval to the back legs
        P["frame"].append(pc.tube(f"post{s}", [(s * (W / 2 - 0.05), yb, sz - 0.02), (s * (ew / 2 - 0.01), yb + 0.03, sz + 0.12)], [0.016, 0.014], 12))
    # open arms: rail from back to front with padded rest, curved support down to the front leg
    for s in (-1, 1):
        x = s * (W / 2 - 0.035)
        P["frame"].append(pc.tube(f"arm{s}", [(s * (ew / 2 - 0.02), yb + 0.04, arm_h + 0.04), (x, yb - 0.12, arm_h + 0.005), (x, yf + 0.06, arm_h), (x, yf - 0.005, arm_h - 0.02)], [0.016, 0.017, 0.017, 0.02], 16))
        c, _ = pc.soft_box(f"armpad{s}", (0.05, 0.26, 0.03), (x, yf + 0.17, arm_h + 0.02), 0.012, 6, 0.008, 0.003, welts=False)
        P["fabric"].append(c)
        P["frame"].append(pc.tube(f"sup{s}", [(x, yf - 0.005, arm_h - 0.03), (x, yf + 0.01, arm_h - 0.12), (x, yf + 0.0, sz - 0.02)], [0.018, 0.016, 0.02], 16))
    return P


def chaise_longue(L=1.70, D=0.72, H=0.86, seat_h=0.44, leg_h=0.15):
    """Chaise longue: scroll arm at the left end, shaped half-back sloping down along the
    seat, welted seat cushion and bolster, turned legs with brass ferrules."""
    P = {"fabric": [], "cushion": [], "legs": [], "metal": []}
    c, ws = pc.soft_box("base", (L, D, seat_h - 0.10 - leg_h), (0, 0, leg_h + (seat_h - 0.10 - leg_h) / 2), 0.02, 10, 0.004, 0.004, welts=True)
    P["fabric"] += [c] + ws
    c, ws = pc.soft_box("seat", (L - 0.16, D - 0.14, 0.12), (0.06, -0.04, seat_h - 0.06), 0.035, 12, 0.016, 0.008, welts=True, welt_r=0.0045)
    P["cushion"] += [c] + ws
    # scroll arm: side panel plus a big horizontal roll
    xa = -L / 2 + 0.08
    P["fabric"].append(pc.box("arm", (0.16, D, H - 0.13 - (seat_h - 0.12)), (xa, 0, (seat_h - 0.12) + (H - 0.13 - (seat_h - 0.12)) / 2), 0.03, 3))
    P["fabric"].append(pc.tube("scroll", [(xa - 0.005, -D / 2 + 0.005, H - 0.13), (xa - 0.005, D / 2 - 0.005, H - 0.13)], [0.12, 0.12], 32))
    # half back: high at the arm end, sweeping down to the seat about 2/3 along
    xs = np.linspace(-L / 2 + 0.05, L / 2 - 0.45, 40)
    top = [(x, seat_h + 0.10 + (H - 0.06 - seat_h - 0.10) * (0.5 + 0.5 * math.cos(math.pi * (x - xs[0]) / (xs[-1] - xs[0])))) for x in xs]
    back = _soft(Polygon([(xs[0], seat_h - 0.14)] + top + [(xs[-1], seat_h - 0.14)]), 0.04)
    P["fabric"].append(pc.extrude("back", back, 0.13, "XZ", D / 2 - 0.065, bevel=0.035))
    # bolster on the seat against the arm
    P["cushion"].append(pc.tube("bolster", [(-L / 2 + 0.25, -D / 2 + 0.07, seat_h + 0.07), (-L / 2 + 0.25, D / 2 - 0.16, seat_h + 0.07)], [0.07, 0.07], 32))
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts = _turned_leg(f"leg{sx}{sy}", sx * (L / 2 - 0.06), sy * (D / 2 - 0.06), leg_h + 0.002, 0.026, 0.0, ferrule=0.028)
            P["legs"].append(parts[0]); P["metal"].append(parts[1])
    return P


def stool_tufted(Dm=0.45, H=0.47, T=0.12, leg_h=None):
    """Round vanity stool: button-tufted top (centre button and a ring of six), turned legs
    with an aged-brass ring stretcher."""
    P = {"fabric": [], "legs": [], "metal": []}
    R = Dm / 2; leg_h = H - T if leg_h is None else leg_h
    prof = [(0, leg_h)] + [(R * k / 28, leg_h) for k in range(1, 29)]
    prof += [(R + 0.012 * math.sin(a), leg_h + T * 0.5 - T * 0.5 * math.cos(a)) for a in np.linspace(0.15, math.pi - 0.15, 14)]
    prof += [(R * (1 - k / 30) * 0.985, leg_h + T) for k in range(0, 30)] + [(0, leg_h + T)]
    o = pc.lathe("top", prof, segs=96)
    co = np.array([v.co[:] for v in o.data.vertices]); ztop = co[:, 2].max()
    btn = [(0.0, 0.0)] + [(0.105 * math.cos(k * math.pi / 3), 0.105 * math.sin(k * math.pi / 3)) for k in range(6)]
    top = np.clip((co[:, 2] - (ztop - T * 0.4)) / (T * 0.4), 0, 1)
    d = np.zeros(len(co))
    for bx, by in btn:
        d -= 0.016 * np.exp(-((co[:, 0] - bx) ** 2 + (co[:, 1] - by) ** 2) / 0.024 ** 2)
    rr = np.hypot(co[:, 0], co[:, 1])
    d += 0.012 * np.clip(1 - rr / R, 0, 1) ** 0.5                                      # crown
    co[:, 2] += d * top
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update(); P["fabric"].append(o)
    for k, (bx, by) in enumerate(btn):
        dz = 0.012 * (1 - math.hypot(bx, by) / R) ** 0.5
        P["fabric"].append(pc.sphere(f"btn{k}", 0.011, (bx, by, ztop - 0.016 + dz + 0.003), 16, (1, 1, 0.55)))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        P["legs"] += _turned_leg(f"leg{k}", (R - 0.05) * math.cos(a), (R - 0.05) * math.sin(a), leg_h + 0.002, 0.022)
    P["metal"].append(_ring_tube("stretcher", R - 0.05, leg_h * 0.33, 0.007))
    return P


def ottoman_tufted(S=0.80, H=0.42, T=0.15, foot_h=0.07):
    """Square ottoman: diamond button-tufted top over a welted upholstered base, turned bun
    feet."""
    P = {"fabric": [], "legs": []}
    zb = foot_h; base_h = H - T - foot_h + 0.01
    c, ws = pc.soft_box("base", (S, S, base_h), (0, 0, zb + base_h / 2), 0.02, 8, 0.004, 0.004, welts=True)
    P["fabric"] += [c] + ws
    P["fabric"] += _tufted_top("top", S, S, T, zb + base_h - 0.01, 4, 4, 0.024, cuts=60, max_faces=60000)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_bun(f"foot{sx}{sy}", sx * (S / 2 - 0.06), sy * (S / 2 - 0.06), foot_h + 0.002, 0.035))
    return P


def vanity_classic(W=1.20, D=0.48, H=0.77, leg_h=0.60, top_t=0.025):
    """Dressing table: marble top over a lacquered apron with three raised-panel drawers
    (wide centre) and brass bail pulls, four turned legs."""
    P = {"body": [], "drawer": [], "handle": [], "legs": [], "top": []}
    zt = H - top_t; ap = zt - leg_h
    P["body"].append(pc.box("apron", (W - 0.04, D - 0.04, ap), (0, 0.0, leg_h + ap / 2), 0.003))
    widths = [0.27, 0.46, 0.27]; aw = W - 0.10
    x = -aw / 2
    for k, f in enumerate(widths):
        w = aw * f
        P2 = {"drawer": P["drawer"], "handle": P["handle"]}
        dP = {"drawer": [], "handle": []}
        _moulded_drawers(dP, w, leg_h + 0.008, [ap - 0.016], -(D - 0.04) / 2, 1, 0.004, 0.026, "bail")
        for o in dP["drawer"] + dP["handle"]:
            o.location = (x + w / 2, 0, 0); pc.apply_tf(o)
        P["drawer"] += dP["drawer"]; P["handle"] += dP["handle"]
        x += w
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"] += _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.045), sy * (D / 2 - 0.045), leg_h + ap * 0.5, 0.026)
    P["top"] += _marble_top("top", W + 0.01, D + 0.01, zt, top_t)
    return P


# ================================================================ LIGHTING
def chandelier_arms(D=0.72, H=0.62, drop=0.45, n=6):
    """Six-arm chandelier: turned aged-brass stem and bowl, S-scroll arms to candle cups with
    candle sleeves and E14 candle bulbs under small tapered linen shades, a crystal drop under
    each cup and a crystal finial."""
    P = {"metal": [], "shade": [], "bulb": [], "glass": [], "candle": []}
    T = H + drop; Rr = D / 2 - 0.07
    P["metal"].append(_turned("canopy", [(0, T), (0.065, T), (0.065, T - 0.02), (0.03, T - 0.05), (0, T - 0.05)], 0, 0, 48))
    zt = H
    for k in range(int(drop / 0.035)):                   # chain: alternating oval links
        z = T - 0.05 - 0.035 * (k + 0.5)
        lk = _ring_tube(f"link{k}", 0.012, 0.0, 0.003, n=16)
        lk.scale = (1.0, 1.5, 1.0); pc.apply_tf(lk)                      # oval link (long axis turns to Z below)
        lk.rotation_euler = (math.radians(90), 0, math.radians(90 * (k % 2))); lk.location = (0, 0, z); pc.apply_tf(lk)
        P["metal"].append(lk)
    stem = [(0, 0.04), (0.012, 0.04), (0.03, 0.07), (0.075, 0.12), (0.085, 0.15), (0.05, 0.17), (0.02, 0.19), (0.016, 0.24), (0.03, 0.27),
            (0.016, 0.30), (0.014, 0.40), (0.026, 0.43), (0.014, 0.46), (0.012, zt - 0.03), (0.022, zt - 0.015), (0.008, zt), (0, zt)]
    P["metal"].append(pc.lathe("stem", stem, segs=48))
    P["glass"].append(_crystal("finial", 0, 0, 0.045, 0.045, 0.024))
    zc = 0.30
    for k in range(n):
        a = 2 * math.pi * k / n; ca, sa = math.cos(a), math.sin(a)
        pts = []
        for t in np.linspace(0, 1, 22):                    # S-scroll: dips, then rises to the cup
            r = 0.03 + (Rr - 0.03) * t
            z = 0.15 + 0.06 * math.sin(math.pi * t * 1.25 + 0.5) - 0.05 * t + 0.08 * t ** 3
            pts.append((r * ca, r * sa, z))
        P["metal"].append(pc.tube(f"arm{k}", pts, [0.008] * len(pts), 12))
        x, y, z = pts[-1]
        P["metal"].append(_turned(f"cup{k}", [(0, z - 0.012), (0.012, z - 0.012), (0.03, z + 0.004), (0.028, z + 0.01), (0, z + 0.01)], x, y, 32))
        P["candle"].append(_turned(f"sleeve{k}", [(0, z + 0.01), (0.0125, z + 0.01), (0.0125, z + 0.10), (0, z + 0.10)], x, y, 24))
        P["bulb"].append(_bulb(f"bulb{k}", x, y, z + 0.10, 1.0, candle=True))
        sh = _shade_drum(f"shade{k}", 0.075, 0.045, z + 0.105, 0.11); sh.location = (x, y, 0); pc.apply_tf(sh); P["shade"].append(sh)
        P["metal"].append(pc.tube(f"clip{k}", [(x, y, z + 0.168), (x, y, z + 0.215)], [0.0015, 0.0015], 6))
        P["glass"].append(_crystal(f"drop{k}", x, y, z - 0.012, 0.05, 0.02))
    return P


def pendant_drum_crystal(D=0.60, H=0.32, drop=0.60, n_drops=40):
    """Drum pendant: tapered linen drum shade with a fabric diffuser, a ring of faceted
    crystal drops hanging round the bottom rim, aged-brass rods and canopy."""
    P = {"shade": [], "glass": [], "metal": [], "bulb": []}
    R = D / 2; zs = 0.07; T = zs + H + drop
    P["shade"].append(_shade_drum("drum", R, R - 0.02, zs, H, 0.003))
    P["shade"].append(pc.cyl("diffuser", R - 0.006, 0.003, (0, 0, zs + 0.02), 96, 0.0))
    P["metal"].append(_ring_tube("rim_b", R - 0.004, zs + 0.003, 0.0035))
    P["metal"].append(_ring_tube("rim_t", R - 0.024, zs + H - 0.003, 0.0035))
    for k in range(n_drops):
        a = 2 * math.pi * k / n_drops
        x, y = (R - 0.004) * math.cos(a), (R - 0.004) * math.sin(a)
        P["metal"].append(pc.tube(f"w{k}", [(x, y, zs), (x, y, zs - 0.012)], [0.0008] * 2, 6))
        P["glass"].append(_crystal(f"c{k}", x, y, zs - 0.012, 0.055 if k % 2 == 0 else 0.04, 0.016))
    P["bulb"].append(_bulb("bulb", 0, 0, zs + H * 0.35))
    P["metal"].append(pc.cyl("socket", 0.018, 0.05, (0, 0, zs + H * 0.35 - 0.025), 24, 0.001))
    _spider(P, "spider", R - 0.02, zs + H - 0.004)
    P["metal"].append(pc.cyl("rod", 0.005, T - (zs + H * 0.35), (0, 0, zs + H * 0.35), 16, 0.0))
    P["metal"].append(_turned("canopy", [(0, T), (0.065, T), (0.065, T - 0.02), (0.03, T - 0.045), (0, T - 0.045)], 0, 0, 48))
    return P


def lamp_crystal_column(H=0.68, shade_top=0.28, shade_bot=0.40, shade_h=0.27):
    """Table lamp: faceted crystal baluster column on a square aged-brass plinth, brass neck,
    tapered linen drum shade."""
    P = {"glass": [], "metal": [], "shade": [], "bulb": []}
    P["metal"].append(pc.box("plinth", (0.14, 0.14, 0.03), (0, 0, 0.015), 0.003, 2))
    P["metal"].append(pc.box("plinth2", (0.12, 0.12, 0.01), (0, 0, 0.035), 0.002, 2))
    col = [(0, 0.04), (0.05, 0.04), (0.055, 0.05), (0.045, 0.07), (0.07, 0.13), (0.075, 0.17), (0.06, 0.21), (0.035, 0.25), (0.03, 0.28),
           (0.045, 0.30), (0.03, 0.32), (0, 0.32)]
    P["glass"].append(pc.lathe("column", col, segs=12, smooth_angle=5))
    zs0 = H - shade_h - 0.005
    P["metal"].append(_turned("neck", [(0, 0.318), (0.022, 0.318), (0.016, 0.34), (0.008, 0.35), (0, 0.35)], 0, 0, 32))
    P["metal"].append(pc.cyl("stem", 0.006, zs0 + 0.03 - 0.35, (0, 0, 0.35), 16, 0.0))
    P["shade"].append(_shade_drum("shade", shade_bot / 2, shade_top / 2, zs0, shade_h))
    P["metal"].append(pc.cyl("socket", 0.016, 0.045, (0, 0, zs0 + 0.02), 24, 0.001))
    P["bulb"].append(_bulb("bulb", 0, 0, zs0 + 0.065))
    _spider(P, "spider", shade_top / 2, zs0 + shade_h - 0.004)
    P["metal"].append(_turned("finial", [(0, zs0 + shade_h - 0.004), (0.009, zs0 + shade_h - 0.004), (0.012, zs0 + shade_h + 0.008), (0, zs0 + shade_h + 0.016)], 0, 0, 24))
    return P


def lamp_brass_baluster(H=0.64, shade_top=0.22, shade_bot=0.40, shade_h=0.26):
    """Table lamp: turned aged-brass baluster on a round marble foot, pleated linen empire
    shade."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    P["base"].append(_turned("foot", [(0, 0), (0.085, 0), (0.09, 0.006), (0.09, 0.03), (0.082, 0.036), (0, 0.036)], 0, 0, 96))
    bal = [(0, 0.036), (0.05, 0.036), (0.05, 0.046), (0.03, 0.06), (0.026, 0.08), (0.05, 0.13), (0.056, 0.16), (0.045, 0.2), (0.02, 0.25),
           (0.016, 0.3), (0.028, 0.315), (0.016, 0.33), (0, 0.33)]
    P["metal"].append(pc.lathe("baluster", bal, segs=64))
    zs0 = H - shade_h - 0.005
    P["metal"].append(pc.cyl("stem", 0.006, zs0 + 0.03 - 0.33, (0, 0, 0.33), 16, 0.0))
    rb, rt = shade_bot / 2, shade_top / 2
    prof = [(rb + (rt - rb) * k / 24, zs0 + shade_h * k / 24) for k in range(25)] + [(rt - 0.003, zs0 + shade_h), (rb - 0.003, zs0), (rb, zs0)]
    sh = pc.lathe("shade", prof, segs=192)
    _ribs(sh, 48, 0.03); P["shade"].append(sh)
    P["metal"].append(pc.cyl("socket", 0.016, 0.045, (0, 0, zs0 + 0.02), 24, 0.001))
    P["bulb"].append(_bulb("bulb", 0, 0, zs0 + 0.065))
    _spider(P, "spider", rt - 0.006, zs0 + shade_h - 0.004)
    P["metal"].append(_turned("finial", [(0, zs0 + shade_h - 0.004), (0.009, zs0 + shade_h - 0.004), (0.014, zs0 + shade_h + 0.01), (0.006, zs0 + shade_h + 0.024), (0, zs0 + shade_h + 0.028)], 0, 0, 24))
    return P


def sconce_double(W=0.40, H=0.38, proj=0.22):
    """Two-arm wall sconce: oval aged-brass backplate, scrolled arms to candle cups with E14
    candle bulbs under small tapered linen shades. Wall at +Y."""
    P = {"metal": [], "shade": [], "bulb": [], "candle": []}
    plate = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=32), 0.06, 0.11)
    bp = pc.extrude("plate", plate, 0.014, "XZ", 0.0, bevel=0.004); bp.location = (0, -0.007 + 0.0005, 0.14); pc.apply_tf(bp); P["metal"].append(bp)
    P["metal"].append(_turned("boss", [(0, 0.0), (0.02, 0.0), (0.024, 0.02), (0.014, 0.035), (0, 0.04)], 0, 0, 32))
    P["metal"][-1].rotation_euler = (math.radians(90), 0, 0); P["metal"][-1].location = (0, -0.012, 0.12); pc.apply_tf(P["metal"][-1])
    for s in (-1, 1):
        xe, ye = s * (W / 2 - 0.075), -proj + 0.075
        pts = []
        for t in np.linspace(0, 1, 18):
            pts.append((xe * t, -0.03 + (ye + 0.03) * t, 0.12 - 0.05 * math.sin(math.pi * t) + 0.06 * t ** 2))
        P["metal"].append(pc.tube(f"arm{s}", pts, [0.0075] * len(pts), 12))
        z = pts[-1][2]
        P["metal"].append(_turned(f"cup{s}", [(0, z - 0.01), (0.012, z - 0.01), (0.028, z + 0.004), (0.026, z + 0.01), (0, z + 0.01)], xe, ye, 32))
        P["candle"].append(_turned(f"sleeve{s}", [(0, z + 0.01), (0.0125, z + 0.01), (0.0125, z + 0.085), (0, z + 0.085)], xe, ye, 24))
        P["bulb"].append(_bulb(f"bulb{s}", xe, ye, z + 0.085, 1.0, candle=True))
        sh = _shade_drum(f"shade{s}", 0.075, 0.045, z + 0.09, 0.11); sh.location = (xe, ye, 0); pc.apply_tf(sh); P["shade"].append(sh)
        P["metal"].append(pc.tube(f"clip{s}", [(xe, ye, z + 0.153), (xe, ye, z + 0.20)], [0.0015, 0.0015], 6))
    return P


def floor_lamp_swing(H=1.45, reach=0.50, shade_top=0.24, shade_bot=0.36, shade_h=0.22):
    """Swing-arm reading floor lamp: round marble base, slim aged-brass stem, pivoting arm
    with a knuckle and a short drop to a tapered linen shade."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    P["base"].append(_turned("disc", [(0, 0), (0.14, 0), (0.145, 0.006), (0.145, 0.035), (0.138, 0.04), (0, 0.04)], 0, 0, 96))
    P["metal"].append(_turned("collar", [(0, 0.04), (0.03, 0.04), (0.022, 0.07), (0, 0.07)], 0, 0, 32))
    za = H - 0.03
    P["metal"].append(pc.cyl("stem", 0.009, za - 0.07, (0, 0, 0.07), 24, 0.0))
    P["metal"].append(pc.sphere("knuckle", 0.02, (0, 0, za), 24))
    xr = -reach
    P["metal"].append(pc.tube("arm", [(0, 0, za), (xr * 0.5, 0, za + 0.012), (xr, 0, za)], [0.008] * 3, 16))
    P["metal"].append(pc.sphere("knob", 0.014, (0.035, 0, za), 16))
    zs0 = za - 0.10 - shade_h
    P["metal"].append(pc.tube("drop", [(xr, 0, za), (xr, 0, zs0 + shade_h - 0.01)], [0.006] * 2, 12))
    sh = _shade_drum("shade", shade_bot / 2, shade_top / 2, zs0, shade_h); sh.location = (xr, 0, 0); pc.apply_tf(sh); P["shade"].append(sh)
    P["metal"].append(pc.cyl("socket", 0.016, 0.045, (xr, 0, zs0 + shade_h - 0.04), 24, 0.001))
    P["bulb"].append(_bulb("bulb", xr, 0, zs0 + shade_h - 0.135))
    return P


# ================================================================ TEXTILES
def cushions_classic():
    """Cushion trio: two piped velvet squares (50 x 50) standing and a round bolster with
    gathered ends and covered buttons, as placed on a bed or chaise."""
    P = {"cushion": [], "fabric": []}
    for s in (-1, 1):
        c, ws = pc.soft_box(f"sq{s}", (0.50, 0.50, 0.08), (0, 0, 0.04), 0.03, 12, 0.05, 0.012, welts=True, welt_r=0.005)
        for o in [c] + ws:
            o.rotation_euler = (math.radians(74), 0, math.radians(s * 4)); o.location = (s * 0.26, 0.10, 0.245); pc.apply_tf(o)
        P["cushion"] += [c] + ws
    L = 0.56; R = 0.095
    P["fabric"].append(pc.tube("bolster", [(-L / 2, -0.16, R), (L / 2, -0.16, R)], [R, R], 40))
    for s in (-1, 1):
        g = pc.lathe(f"end{s}", [(0, 0), (R * 0.98, 0), (R * 0.6, 0.012), (0.02, 0.02), (0, 0.021)], segs=40)
        g.rotation_euler = (0, math.radians(90 * s), 0); g.location = (s * L / 2, -0.16, R); pc.apply_tf(g); P["fabric"].append(g)
        P["fabric"].append(pc.sphere(f"btn{s}", 0.016, (s * (L / 2 + 0.019), -0.16, R), 16, (0.5, 1, 1)))
    return P


def throw_quilted(W=0.56, D=0.38, n=4, t=0.018):
    """Folded diamond-quilted velvet throw (130 x 180 cm, folded in eight), stacked folds."""
    P = {"fabric": []}
    rng = np.random.default_rng(12)
    z = 0.0
    for k in range(n):
        dx, dy = rng.uniform(-0.006, 0.006, 2)
        c, _ = pc.soft_box(f"fold{k}", (W - 0.004 * k, D - 0.003 * k, t), (dx, dy, z + t / 2), 0.008, 90 if k == n - 1 else 16, 0.003, 0.004, welts=False)
        if k == n - 1:     # diamond quilting on the visible top fold
            co = np.array([v.co[:] for v in c.data.vertices]); zt = co[:, 2].max()
            u = co[:, 0] + co[:, 1]; v = co[:, 0] - co[:, 1]
            q = np.minimum(np.abs(((u + 0.05) % 0.10) - 0.05), np.abs(((v + 0.05) % 0.10) - 0.05))
            topm = np.clip((co[:, 2] - (zt - t * 0.4)) / (t * 0.4), 0, 1)
            co[:, 2] -= 0.007 * np.exp(-(q / 0.007) ** 2) * topm
            c.data.vertices.foreach_set("co", co.ravel()); c.data.update()
            dm = c.modifiers.new("dec", "DECIMATE"); dm.ratio = 50000 / len(c.data.polygons); pc.apply_mods(c)
            for p_ in c.data.polygons: p_.use_smooth = True
        P["fabric"].append(c); z += t * 0.92
    return P


# ================================================================ DECOR
def mirror_sunburst(Dm=0.90, Dg=0.36):
    """Sunburst wall mirror: round mirror in a beaded aged-brass bezel, 24 tapered rays of
    alternating length ending in small balls. Wall at +Y."""
    P = {"metal": [], "glass": []}
    R = Dm / 2; zc = R
    P["metal"].append(pc.extrude("back", Point(0, zc).buffer(Dg / 2 + 0.03, quad_segs=32), 0.02, "XZ", 0.004))
    bez = Point(0, zc).buffer(Dg / 2 + 0.025, quad_segs=48).difference(Point(0, zc).buffer(Dg / 2, quad_segs=48))
    P["metal"].append(pc.extrude("bezel", bez, 0.022, "XZ", -0.009, bevel=0.006))
    P["glass"].append(pc.extrude("glass", Point(0, zc).buffer(Dg / 2 + 0.004, quad_segs=48), 0.005, "XZ", -0.004))
    for k in range(48):
        a = 2 * math.pi * k / 48; rb = Dg / 2 + 0.032
        P["metal"].append(pc.sphere(f"bead{k}", 0.006, (rb * math.cos(a), -0.012, zc + rb * math.sin(a)), 10))
    for k in range(24):
        a = 2 * math.pi * k / 24 + math.pi / 24
        L = (R - 0.012) if k % 2 == 0 else (R - 0.012) * 0.78
        r0 = Dg / 2 + 0.03
        p0 = (r0 * math.cos(a), 0.0, zc + r0 * math.sin(a)); p1 = (L * math.cos(a), 0.0, zc + L * math.sin(a))
        P["metal"].append(pc.tube(f"ray{k}", [p0, p1], [0.006, 0.0025], 10))
        P["metal"].append(pc.sphere(f"ball{k}", 0.008 if k % 2 == 0 else 0.006, p1, 12))
    return P


def mirror_moulded(W=0.80, H=1.05, rise=0.08, frame=0.065):
    """Wall mirror: bevelled glass in a moulded lacquered frame with a raised-centre crest
    and an inner bead. Wall at +Y."""
    P = {"frame": [], "glass": []}
    out = _chapeau(W, H - rise, rise)
    inner = _soft(out.buffer(-frame, join_style=2), 0.008)
    P["frame"].append(pc.extrude("frame", out.difference(inner), 0.04, "XZ", 0.0, bevel=0.012))
    bead = inner.buffer(0.008).difference(inner.buffer(-0.002))
    P["frame"].append(pc.extrude("bead", bead, 0.012, "XZ", -0.022, bevel=0.004))
    P["glass"].append(pc.extrude("glass", inner.buffer(0.006), 0.006, "XZ", 0.004, bevel=0.003))
    P["frame"].append(pc.extrude("back", inner.buffer(0.008), 0.006, "XZ", 0.014))
    return P


def mirror_cheval(W=0.62, H=1.72, mw=0.50, mh=1.30, tilt=6.0):
    """Cheval floor mirror: moulded lacquered frame pivoting on brass knobs between two
    turned uprights on splayed feet."""
    P = {"frame": [], "glass": [], "metal": []}
    zp = 0.30 + mh / 2; fd = 0.42
    for s in (-1, 1):
        x = s * (W / 2 - 0.025)
        P["frame"].append(_turned(f"post{s}", [(0, 0.05), (0.024, 0.05), (0.02, 0.1), (0.016, zp - 0.08), (0.02, zp - 0.05), (0.02, zp + 0.05),
                                               (0.015, zp + 0.08), (0.014, H - 0.05), (0.024, H - 0.035), (0.01, H - 0.012), (0, H)], x, 0, 32))
        prof = [(-fd / 2, 0.0), (fd / 2, 0.0), (fd / 2 - 0.02, 0.025), (0.06, 0.05), (-0.06, 0.05), (-fd / 2 + 0.02, 0.025)]
        P["frame"].append(pc.extrude(f"foot{s}", _soft(Polygon(prof), 0.01), 0.05, "YZ", x, bevel=0.006))
        P["metal"].append(_turned(f"pivot{s}", [(0, 0), (0.018, 0), (0.02, 0.008), (0.012, 0.016), (0, 0.02)], 0, 0, 24))
        o = P["metal"][-1]; o.rotation_euler = (0, math.radians(90 * s), 0); o.location = (x + s * 0.02, 0, zp); pc.apply_tf(o)
    P["frame"].append(pc.tube("stretcher", [(-W / 2 + 0.02, 0, 0.12), (W / 2 - 0.02, 0, 0.12)], [0.014, 0.014], 16))
    out = _soft(sbox(-mw / 2, -mh / 2, mw / 2, mh / 2), 0.02); inner = out.buffer(-0.05, join_style=2)
    objs = [pc.extrude("mframe", out.difference(inner), 0.035, "XZ", 0.0, bevel=0.01),
            pc.extrude("mbead", inner.buffer(0.007).difference(inner.buffer(-0.002)), 0.01, "XZ", -0.019, bevel=0.003),
            pc.extrude("mback", inner.buffer(0.008), 0.006, "XZ", 0.012)]
    gl = pc.extrude("mglass", inner.buffer(0.005), 0.005, "XZ", 0.004, bevel=0.002)
    for o in objs + [gl]:
        o.rotation_euler = (math.radians(-tilt), 0, 0); o.location = (0, 0, zp); pc.apply_tf(o)
    P["frame"] += objs; P["glass"].append(gl)
    return P


def vases_ginger(h1=0.46, h2=0.34, gap=0.07):
    """Pair of lidded ginger jars, gloss-glazed porcelain, on aged-brass stands."""
    P = {"ceramic": [], "metal": []}
    for k, (h, x) in enumerate(((h1, -0.12), (h2, 0.13))):
        s = h / 0.46; R = 0.15 * s
        P["metal"].append(_turned(f"stand{k}", [(0, 0), (R * 0.7, 0), (R * 0.74, 0.01 * s), (R * 0.62, 0.035 * s), (0, 0.035 * s)], x, 0, 64))
        z0 = 0.035 * s
        jar = [(0, z0), (R * 0.55, z0), (R * 0.85, z0 + 0.05 * s), (R, z0 + 0.14 * s), (R * 0.97, z0 + 0.21 * s), (R * 0.75, z0 + 0.29 * s),
               (R * 0.45, z0 + 0.325 * s), (R * 0.44, z0 + 0.34 * s), (0, z0 + 0.34 * s)]
        P["ceramic"].append(_turned(f"jar{k}", jar, x, 0, 96))
        zl = z0 + 0.34 * s
        lid = [(0, zl), (R * 0.5, zl), (R * 0.52, zl + 0.012 * s), (R * 0.42, zl + 0.045 * s), (R * 0.2, zl + 0.06 * s), (0, zl + 0.062 * s)]
        P["ceramic"].append(_turned(f"lid{k}", lid, x, 0, 96))
        P["metal"].append(_turned(f"knob{k}", [(0, zl + 0.06 * s), (0.018 * s, zl + 0.06 * s), (0.022 * s, zl + 0.075 * s), (0.008 * s, zl + 0.09 * s), (0, zl + 0.092 * s)], x, 0, 32))
    return P


def art_gilded(W=0.40, H=0.55, mat=0.08, frame=0.055, depth=0.04):
    """Print behind a white mount in a moulded gilt (aged-brass leaf) frame. The print spans
    x 0..W, z 0..H so the artwork maps 1:1 through uv_world. Wall at +Y."""
    P = {"panel": [], "body": [], "frame": []}
    P["panel"].append(pc.box("print", (W, 0.004, H), (W / 2, 0.004, H / 2), 0.0005, 1))
    mo = sbox(-mat, -mat, W + mat, H + mat).difference(sbox(0.004, 0.004, W - 0.004, H - 0.004))
    P["body"].append(pc.extrude("mount", mo, 0.003, "XZ", 0.0005))
    outer = sbox(-mat - frame, -mat - frame, W + mat + frame, H + mat + frame)
    P["frame"].append(pc.extrude("frame", outer.difference(sbox(-mat, -mat, W + mat, H + mat)), depth, "XZ", -depth / 2 + 0.008, bevel=0.012))
    lip = sbox(-mat - 0.012, -mat - 0.012, W + mat + 0.012, H + mat + 0.012).difference(sbox(-mat, -mat, W + mat, H + mat))
    P["frame"].append(pc.extrude("lip", lip, 0.012, "XZ", -0.005, bevel=0.003))
    P["frame"].append(pc.extrude("backboard", sbox(-mat, -mat, W + mat, H + mat), 0.004, "XZ", 0.008))
    return P


def tray_vanity(W=0.40, D=0.26):
    """Vanity tray: oval marble tray with an aged-brass gallery rim and handles, three
    perfume bottles with faceted stoppers and a lidded round brass box."""
    P = {"stone": [], "metal": [], "glass": []}
    ell = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=48), W / 2, D / 2)
    P["stone"].append(_ext("tray", ell, 0.0, 0.018, 0.004))
    rim = ell.buffer(0.004).difference(ell.buffer(-0.003))
    P["metal"].append(_ext("rim", rim, 0.0, 0.03, 0.0015))
    for s in (-1, 1):
        P["metal"].append(pc.tube(f"handle{s}", [(s * (W / 2 - 0.005), -0.035, 0.024), (s * (W / 2 + 0.022), -0.03, 0.034), (s * (W / 2 + 0.022), 0.03, 0.034), (s * (W / 2 - 0.005), 0.035, 0.024)], [0.0045] * 4, 12))
    bottles = [(-0.10, 0.02, 0.15, 0.035), (-0.02, 0.05, 0.12, 0.03), (0.06, -0.01, 0.09, 0.04)]
    for k, (x, y, h, r) in enumerate(bottles):
        z0 = 0.018
        # thick-walled glass bottle (hollow, so it reads clear rather than as solid black-refracting glass)
        outer = [(r * 0.98, z0), (r, z0 + 0.004), (r, z0 + h * 0.62), (r * 0.6, z0 + h * 0.7), (r * 0.3, z0 + h * 0.72), (r * 0.3, z0 + h * 0.78)]
        inner = [(r * 0.26 - 0.004, z0 + h * 0.78), (r * 0.26 - 0.004, z0 + h * 0.71), (r * 0.6 - 0.006, z0 + h * 0.68), (r - 0.006, z0 + h * 0.6), (r - 0.006, z0 + 0.012), (0, z0 + 0.012)]
        b = pc.lathe(f"bottle{k}", [(0, z0)] + outer + inner, segs=8 if k == 2 else 32, smooth_angle=5 if k == 2 else 50)
        b.location = (x, y, 0); pc.apply_tf(b); P["glass"].append(b)
        P["metal"].append(_turned(f"collar{k}", [(0, z0 + h * 0.76), (r * 0.36, z0 + h * 0.76), (r * 0.36, z0 + h * 0.8), (0, z0 + h * 0.8)], x, y, 24))
        P["glass"].append(_crystal(f"stop{k}", x, y, z0 + h * 0.8 + r * 1.1, r * 1.0, r * 0.9))
    P["metal"].append(_turned("box", [(0, 0.018), (0.035, 0.018), (0.036, 0.055), (0.038, 0.058), (0.034, 0.066), (0.01, 0.07), (0.012, 0.078), (0, 0.08)], 0.13, 0.03, 48))
    return P


def jewellery_box(W=0.30, D=0.20, H=0.13):
    """Jewellery box: lacquered case with a velvet-panelled lid, aged-brass corner caps, ball
    feet and a front clasp."""
    P = {"body": [], "fabric": [], "metal": []}
    fz = 0.015
    P["body"].append(pc.box("case", (W, D, H * 0.62), (0, 0, fz + H * 0.31), 0.003))
    P["body"].append(pc.box("lid", (W + 0.006, D + 0.006, H - fz - H * 0.62 - 0.003), (0, 0, fz + H * 0.62 + 0.0015 + (H - fz - H * 0.62 - 0.003) / 2), 0.006, 3))
    c, _ = pc.soft_box("pad", (W - 0.05, D - 0.05, 0.012), (0, 0, H - 0.001), 0.005, 6, 0.004, 0.002, welts=False)
    P["fabric"].append(c)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.sphere(f"foot{sx}{sy}", fz * 0.75, (sx * (W / 2 - 0.02), sy * (D / 2 - 0.02), fz * 0.75), 16))
            P["metal"].append(pc.box(f"cap{sx}{sy}", (0.022, 0.022, H * 0.62 + 0.004), (sx * (W / 2 - 0.01 + 0.0015), sy * (D / 2 - 0.01 + 0.0015), fz + H * 0.31), 0.002))
    P["metal"].append(pc.box("clasp", (0.03, 0.006, 0.035), (0, -D / 2 - 0.004, fz + H * 0.62 - 0.004), 0.002))
    return P


# ================================================================ ARCHITECTURAL
def ceiling_rosette(Dm=0.60, H=0.045, petals=16):
    """Plaster ceiling medallion (rosette): concentric stepped rings and a ring of raised
    leaf petals round a central boss with a hole for a pendant drop. The flat back sits on
    the ceiling at z = H; the decorated face looks down."""
    P = {"panel": []}
    R = Dm / 2
    prof = [(0.03, H), (R, H), (R, H - 0.006), (R - 0.01, H - 0.012), (R - 0.022, H - 0.012), (R - 0.03, H - 0.02), (R * 0.72, H - 0.022),
            (R * 0.68, H - 0.03), (R * 0.40, H - 0.03), (R * 0.36, H - 0.036), (0.06, H - 0.04), (0.045, H - 0.045), (0.03, H - 0.045), (0.03, H)]
    o = pc.lathe("rose", prof, segs=128); P["panel"].append(o)
    for k in range(petals):
        a = 2 * math.pi * k / petals
        leaf = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=12), 0.075, 0.025)
        lf = _ext(f"leaf{k}", leaf, H - 0.034, H - 0.022, 0.004)
        lf.location = (0.165 * math.cos(a), 0.165 * math.sin(a), 0); lf.rotation_euler = (0, 0, a); pc.apply_tf(lf)
        P["panel"].append(lf)
    return P


def cornice_led_cove(L=2.40, D=0.18, H=0.20, drop=0.18):
    """Gypsum LED cove: soffit tray off the wall, front fascia with a small bead moulding
    stopping 60 mm short of the ceiling, LED strip on the tray behind the fascia washing the
    ceiling. One 2.4 m run. Wall at +Y; the top of the run sits at the ceiling (z = H)."""
    P = {"panel": [], "bulb": []}
    yw = D / 2; yf = yw - D; zb = H - drop; t = 0.0125
    body = unary_union([sbox(yf, zb, yw, zb + t), sbox(yf, zb, yf + t, H - 0.06), sbox(yw - t, zb, yw, H),
                        Point(yf + 0.004, zb + 0.004).buffer(0.012, quad_segs=8).intersection(sbox(yf - 0.02, zb - 0.001, yf + t, zb + 0.03)),
                        sbox(yf - 0.006, H - 0.072, yf + t, H - 0.06)]).buffer(0)
    P["panel"].append(pc.extrude("cove", body, L, "YZ", 0.0))
    P["bulb"].append(pc.box("led", (L - 0.02, 0.012, 0.004), (0, yf + t + 0.025, zb + t + 0.002), 0.001))
    return P
