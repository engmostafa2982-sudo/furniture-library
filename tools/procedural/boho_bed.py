"""Procedural bohemian bedroom pieces (batch 11). Every function returns {slot: [objects]} in
metres, Z up, front -Y (beds: foot end at -Y, headboard at +Y; wall pieces: wall at +Y);
build_item.py assigns materials and normalises. Designs are original to this library; sizes
follow rattan, cane, oak and cotton products sold in Saudi Arabia (queen 160 x 200, king
180 x 200 mattresses)."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _leg, _sq_leg, _knob, _bedding, _pillow
from boho import _shell, _vessel, _cord, _canopy, _tassel
from warm_living import _ribs, _soft, _ext, _sector


# ================================================================ helpers
def _xz(name, geom, t, y, bevel=0.0):
    """Extrude a shape drawn in elevation (u = x, v = z) by t, centred on plane y."""
    return pc.extrude(name, geom, t, "XZ", y, bevel=bevel)


def _arch_outline(W, z0, z_top, rise):
    """Segmental-arch outline: straight sides from z0, arc of the given rise up to z_top."""
    R = (W * W / 4 + rise * rise) / (2 * rise); zc = z_top - R
    a = math.asin(W / 2 / R)
    arc = [(R * math.sin(t), zc + R * math.cos(t)) for t in np.linspace(a, -a, 64)]
    return Polygon([(-W / 2, z0), (W / 2, z0)] + arc)


def _cane_front(P, name, cx, z0, w, h, y_face, border=0.045, t=0.018, fslot="frame", knob=True, kz=None):
    """Drawer or door front: oak frame of width `border` round a Vienna-cane panel set 3 mm
    back, oak knob. y_face is the front face plane."""
    ring = sbox(-w / 2, 0, w / 2, h).difference(sbox(-w / 2 + border, border, w / 2 - border, h - border))
    fr = _xz(f"{name}_fr", ring, t, y_face + t / 2, bevel=0.002); fr.location = (cx, 0, z0); pc.apply_tf(fr)
    P[fslot].append(fr)
    cn = _xz(f"{name}_cane", sbox(-w / 2 + border - 0.001, border - 0.001, w / 2 - border + 0.001, h - border + 0.001), 0.004, y_face + t / 2 + 0.003)
    cn.location = (cx, 0, z0); pc.apply_tf(cn); P["cane"].append(cn)
    back = _xz(f"{name}_bk", sbox(-w / 2 + border - 0.002, border - 0.002, w / 2 - border + 0.002, h - border + 0.002), 0.004, y_face + t - 0.002)
    back.location = (cx, 0, z0); pc.apply_tf(back); P[fslot].append(back)        # drawer box face behind the cane
    if knob:
        P["handle"].append(_knob(f"{name}_kn", cx, y_face + 0.001, z0 + (kz if kz is not None else h / 2)))


def _grid_mesh(name, X, Y, Z):
    """Quad mesh from three (ny, nx) arrays."""
    ny, nx = X.shape
    verts = np.dstack([X, Y, Z]).reshape(-1, 3)
    faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    return pc.link(name, me)


def _thicken(o, t, offset=0.0):
    so = o.modifiers.new("sol", "SOLIDIFY"); so.thickness = t; so.offset = offset; so.use_rim = True
    pc.apply_mods(o); pc.clean(o)
    for p in o.data.polygons: p.use_smooth = True
    return o


def _ring_tube(name, r, z, rt, cx=0.0, cy=0.0, n=96):
    """Closed horizontal ring (torus) of tube radius rt."""
    return pc.lathe(name, [(r + rt * math.cos(a), z + rt * math.sin(a)) for a in np.linspace(-math.pi, math.pi, 17)], segs=n)


# ================================================================ BEDS
def bed_rattan_arch(mw=1.60, ml=2.00, head_h=1.30, rise=0.36, leg_h=0.20, rail_h=0.16, mat_h=0.25, ht=0.045):
    """Queen bed: solid-oak frame on turned legs, arched oak headboard with a Vienna-cane
    infill above a solid lower panel; made up with bedding."""
    P = {"wood": [], "cane": [], "bedding": [], "cushion": []}
    rt = 0.035; W = mw + 2 * rt + 0.01; L = ml + rt + 0.02 + ht; yh = L / 2
    for s in (-1, 1):
        P["wood"].append(pc.box(f"side{s}", (rt, L - ht - rt, rail_h), (s * (W / 2 - rt / 2), -ht / 2 + rt / 2, leg_h + rail_h / 2), 0.003))
    P["wood"].append(pc.box("foot", (W, rt, rail_h), (0, -L / 2 + rt / 2, leg_h + rail_h / 2), 0.003))
    P["wood"].append(pc.box("deck", (W - 2 * rt, L - ht - rt, 0.018), (0, -ht / 2 + rt / 2, leg_h + rail_h - 0.06), 0.002))
    for sx in (-1, 1):
        P["wood"].append(_leg(f"legf{sx}", sx * (W / 2 - 0.035), -L / 2 + 0.035, leg_h, 0.026, 0.018))
        P["wood"].append(_leg(f"legm{sx}", sx * (W / 2 - 0.035), 0.0, leg_h, 0.022, 0.016))
    out = _arch_outline(W, 0.0, head_h, rise)
    zin = leg_h + rail_h + 0.12
    inner = out.buffer(-0.055, join_style=1).intersection(sbox(-W, zin, W, head_h))
    inner = _soft(inner, 0.02)
    P["wood"].append(_xz("hb_frame", out.difference(inner), ht, yh - ht / 2, bevel=0.004))
    P["wood"].append(_xz("hb_rebate", inner.buffer(0.012), 0.008, yh - 0.006))                     # back rebate strip
    P["cane"].append(_xz("hb_cane", inner.buffer(0.006), 0.004, yh - ht / 2 + 0.004))
    _bedding(P, mw, ml, leg_h + rail_h - 0.05, mat_h, yh - ht - 0.006, seed=11, r=0.10, drop=0.24)
    return P


def bed_cane_panel(mw=1.80, ml=2.00, head_h=1.05, plinth=0.08, base_h=0.30, mat_h=0.24, ht=0.05, n=3):
    """King bed: oak platform base on a recessed plinth, wide oak headboard with three framed
    Vienna-cane panels and a rounded top rail; made up with bedding."""
    P = {"wood": [], "cane": [], "bedding": [], "cushion": []}
    W = mw + 0.10; L = ml + 0.08 + ht; yh = L / 2
    P["wood"].append(pc.box("plinth", (W - 0.14, L - ht - 0.14, plinth), (0, -ht / 2, plinth / 2), 0.003))
    P["wood"].append(_ext("base", _soft(sbox(-W / 2, -L / 2, W / 2, yh - ht), 0.03), plinth, base_h, 0.006))
    out = _soft(sbox(-W / 2 - 0.02, 0.0, W / 2 + 0.02, head_h), 0.04)
    bw = 0.07; cw = (W + 0.04 - 2 * bw - (n - 1) * 0.05) / n
    holes = []
    for k in range(n):
        x0 = -W / 2 - 0.02 + bw + k * (cw + 0.05)
        holes.append(_soft(sbox(x0, base_h + 0.16, x0 + cw, head_h - 0.10), 0.012))
    hu = unary_union(holes)
    P["wood"].append(_xz("hb", out.difference(hu), ht, yh - ht / 2, bevel=0.004))
    P["wood"].append(_xz("hb_back", hu.buffer(0.01), 0.008, yh - 0.006))
    P["cane"].append(_xz("hb_cane", hu.buffer(0.006), 0.004, yh - ht / 2 + 0.006))
    P["wood"].append(pc.tube("toprail", [(-W / 2 - 0.02 + 0.03, yh - ht / 2, head_h + 0.012), (W / 2 + 0.02 - 0.03, yh - ht / 2, head_h + 0.012)], [0.03, 0.03], 24))
    _bedding(P, mw, ml, base_h - 0.02, mat_h, yh - ht - 0.006, seed=12, r=0.10, drop=0.22)
    return P


def bed_low_platform(mw=1.60, ml=2.00, base_h=0.20, ledge=0.14, mat_h=0.22, throw_d=0.55):
    """Low floor platform bed in solid walnut with a 140 mm ledge all round, made up with
    bedding and a mud-cloth runner folded across the foot."""
    P = {"wood": [], "bedding": [], "cushion": [], "throw": []}
    W = mw + 2 * ledge; L = ml + 2 * ledge
    P["wood"].append(_ext("platform", _soft(sbox(-W / 2, -L / 2, W / 2, L / 2), 0.06), 0.02, base_h, 0.01))
    P["wood"].append(_ext("toe", _soft(sbox(-W / 2 + 0.06, -L / 2 + 0.06, W / 2 - 0.06, L / 2 - 0.06), 0.04), 0.0, 0.0205, 0.002))
    head_y = L / 2 - ledge
    _bedding(P, mw, ml, base_h, mat_h, head_y, seed=13, r=0.09, drop=0.16)
    z_top = base_h + mat_h + 0.008 + 0.055
    rw = mw - 0.12
    tr, _ = pc.soft_box("runner", (rw, throw_d, 0.028), (0, head_y - ml * 0.80 + throw_d / 2 + 0.06, z_top), 0.008, 6, 0.004, 0.002, welts=False)
    P["throw"].append(tr)
    return P


def _gathered(name, x, y, sx, sy, H, z_tie, w_top, w_tie, w_hem, seed=0):
    """Sheer panel hanging from z=H to the floor, gathered at z_tie (where it is tied back
    against a post). Folds deepen away from the tie. along: direction the panel spans."""
    rng = np.random.default_rng(seed)
    nu, nz = 70, 120
    u = np.linspace(-1, 1, nu); z = np.linspace(0.01, H, nz)
    U, Z = np.meshgrid(u, z)
    t_up = np.clip((Z - z_tie) / (H - z_tie), 0, 1); t_dn = np.clip((z_tie - Z) / z_tie, 0, 1)
    w = np.where(Z >= z_tie, w_tie + (w_top - w_tie) * t_up ** 0.8, w_tie + (w_hem - w_tie) * t_dn ** 0.7)
    folds = 10 + 2 * rng.random()
    depth = 0.008 + 0.06 * (w - w_tie) / max(w_top - w_tie, 1e-3)
    A = (U + 1) / 2 * w                                   # measured from the post along the side
    B = depth * np.sin(U * folds * math.pi / 2 + 0.7 * np.sin(Z * 2.1 + rng.random() * 6))
    X = x + sx * (0.032 + depth + B); Y = y - sy * (0.03 + A)
    o = _grid_mesh(name, X, Y, Z)
    return _thicken(o, 0.0015, 0.0)


def bed_canopy(mw=1.80, ml=2.00, H=2.10, post=0.055, leg_h=0.22, rail_h=0.16, mat_h=0.25):
    """King four-poster in solid oak with a low slatted headboard; sheer cotton gauze panels
    hang from the top rails and are tied back at the four posts; made up with bedding."""
    P = {"wood": [], "sheer": [], "bedding": [], "cushion": []}
    W = mw + 2 * post + 0.01; L = ml + post + 0.03 + post; yh = L / 2
    xs = (-W / 2 + post / 2, W / 2 - post / 2); ys = (-L / 2 + post / 2, L / 2 - post / 2)
    for x in xs:
        for y in ys:
            P["wood"].append(pc.box(f"post{x:.2f}{y:.2f}", (post, post, H), (x, y, H / 2), 0.004, 3))
    for s, x in zip((-1, 1), xs):
        P["wood"].append(pc.box(f"side{s}", (0.03, L - 2 * post - 0.002, rail_h), (x, 0, leg_h + rail_h / 2), 0.003))
        P["wood"].append(pc.box(f"top_s{s}", (0.04, L - 2 * post - 0.002, 0.06), (x, 0, H - 0.04), 0.003))
    for s, y in zip((-1, 1), ys):
        P["wood"].append(pc.box(f"end{s}", (W - 2 * post - 0.002, 0.03, rail_h), (0, y, leg_h + rail_h / 2), 0.003))
        P["wood"].append(pc.box(f"top_e{s}", (W - 2 * post - 0.002, 0.04, 0.06), (0, y, H - 0.04), 0.003))
    P["wood"].append(pc.box("deck", (W - 2 * post, L - 2 * post, 0.018), (0, 0, leg_h + rail_h - 0.06), 0.002))
    # low headboard: top rail and vertical slats between the head posts
    yb = ys[1]; zt = 1.05
    P["wood"].append(pc.box("hb_top", (W - 2 * post - 0.002, 0.035, 0.07), (0, yb, zt - 0.035), 0.004))
    n = 13; sw = 0.045; span = W - 2 * post - 0.002
    for k in range(n):
        x = -span / 2 + (k + 0.5) * span / n
        P["wood"].append(pc.box(f"slat{k}", (sw, 0.022, zt - 0.07 - leg_h - rail_h + 0.002), (x, yb, (leg_h + rail_h + zt - 0.07) / 2), 0.003))
    # sheer gauze: two panels per long side, each tied back to its post
    for sx, x in zip((-1, 1), xs):
        for sy, y in zip((-1, 1), ys):
            pan = _gathered(f"gauze{sx}{sy}", x, y, sx, sy, H - 0.07, 1.05, 0.62, 0.12, 0.30, seed=int(5 + sx + 2 * sy))
            P["sheer"].append(pan)
            ell = [(x + sx * (0.042 + 0.024 * math.cos(a)), y - sy * (0.095 + 0.062 * math.sin(a)), 1.05) for a in np.linspace(0, 2 * math.pi, 33)]
            P["sheer"].append(pc.tube(f"tie{sx}{sy}", ell, [0.007] * 33, 10, cap=False))
    _bedding(P, mw, ml, leg_h + rail_h - 0.05, mat_h, yh - post - 0.02, seed=14, r=0.10, drop=0.24)
    return P


def headboard_rattan_scallop(W=1.80, H=1.25, z0=0.30, t=0.045, band=0.04):
    """Wall-mounted headboard: oak edge band with a three-scallop top round a woven-rattan
    panel; hung on a concealed cleat (bottom edge 300 mm above the floor). Wall at +Y."""
    P = {"wood": [], "rattan": []}
    r = W / 6
    out = sbox(-W / 2, z0, W / 2, H - r).union(unary_union([Point(-W / 2 + r * (2 * k + 1), H - r).buffer(r, quad_segs=32) for k in range(3)]))
    out = _soft(out, 0.03)
    inn = out.buffer(-band, join_style=1)
    P["wood"].append(_xz("band", out.difference(inn), t, -t / 2, bevel=0.004))
    P["rattan"].append(_xz("panel", inn.buffer(0.004), 0.02, -0.014))
    P["wood"].append(_xz("back", inn.buffer(0.006), 0.006, -0.003))
    return P


# ================================================================ NIGHTSTANDS
def nightstand_rattan_drum(D=0.45, H=0.55, plinth=0.06, top_t=0.03):
    """Drum bedside table: woven-rattan wrapped body, solid-oak top and recessed plinth,
    one curved oak drawer front with a turned knob."""
    P = {"wood": [], "rattan": [], "handle": []}
    R = D / 2
    P["wood"].append(pc.lathe("top", [(0, H - top_t), (R - 0.006, H - top_t), (R, H - top_t + 0.006), (R, H - 0.006), (R - 0.006, H), (0, H)], segs=128, smooth_angle=40))
    P["wood"].append(pc.cyl("plinth", R - 0.04, plinth + 0.002, (0, 0, 0), 96, 0.003))
    P["rattan"].append(pc.cyl("body", R - 0.012, H - top_t - plinth, (0, 0, plinth), 128, 0.004))
    a0, a1 = math.radians(-90 - 38), math.radians(-90 + 38)
    zd0, zd1 = H - top_t - 0.17, H - top_t - 0.015
    P["wood"].append(_ext("drawer", _sector(R - 0.03, R - 0.009, a0, a1, 64), zd0, zd1, 0.002))
    P["handle"].append(_knob("knob", 0, -(R - 0.009) + 0.001, (zd0 + zd1) / 2))
    return P


def nightstand_cane_drawer(W=0.50, D=0.40, H=0.58, leg_h=0.18, t=0.02):
    """Bedside table: solid-oak case on splayed turned legs, one drawer with a framed Vienna
    cane front, open shelf below."""
    P = {"wood": [], "frame": [], "cane": [], "handle": []}
    ch = H - leg_h
    P["wood"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.004, 3))
    P["wood"].append(pc.box("bottom", (W - 2 * t, D - 0.02, t), (0, 0.01, leg_h + t / 2), 0.002))
    for s in (-1, 1):
        P["wood"].append(pc.box(f"side{s}", (t, D - 0.02, ch - t), (s * (W / 2 - t / 2), 0.01, leg_h + (ch - t) / 2), 0.002))
    P["wood"].append(pc.box("back", (W - 2 * t, 0.01, ch - t), (0, D / 2 - 0.005, leg_h + (ch - t) / 2), 0.001))
    dh = 0.15; zd = H - t - 0.004 - dh
    P["wood"].append(pc.box("divider", (W - 2 * t, D - 0.04, 0.016), (0, 0.0, zd - 0.006), 0.001))
    _cane_front(P, "dr", 0, zd, W - 2 * t - 0.006, dh, -D / 2 + 0.021, border=0.035)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, y0 = sx * (W / 2 - 0.04), sy * (D / 2 - 0.045)
            P["wood"].append(pc.tube(f"leg{sx}{sy}", [(x0 + sx * 0.03, y0 + sy * 0.025, 0.0), (x0, y0, leg_h + 0.002)], [0.013, 0.019], 20))
    return P


def nightstand_carved(D=0.42, H=0.52, ribs=32):
    """Pedestal side table turned from solid mango wood, carved with vertical flutes on the
    waisted column; round top with a softened edge."""
    P = {"wood": []}
    R = D / 2; zt = H - 0.035; zb = 0.05
    prof = [(0, 0), (0.17, 0), (0.175, 0.006), (0.175, zb - 0.006), (0.168, zb)]
    zs = np.linspace(zb, zt, 70)
    for z in zs[1:-1]:
        s = (z - zb) / (zt - zb)
        prof.append((0.105 + 0.05 * (2 * s - 1) ** 2 + 0.012 * math.sin(s * math.pi), z))
    prof += [(R - 0.006, zt), (R, zt + 0.006), (R, H - 0.006), (R - 0.006, H), (0, H)]
    o = pc.lathe("body", prof, segs=ribs * 6, smooth_angle=60)
    _ribs(o, ribs, 0.07, zb + 0.004, zt - 0.004, margin=0.03)
    P["wood"].append(o)
    return P


# ================================================================ STORAGE
def dresser_cane(W=1.20, D=0.46, H=0.82, leg_h=0.14, rows=3, cols=2):
    """Six-drawer dresser: solid-oak case on tapered legs, drawer fronts with oak frames and
    Vienna-cane panels, turned oak knobs."""
    P = {"body": [], "frame": [], "cane": [], "handle": []}
    ch = H - leg_h
    P["body"].append(pc.box("case", (W, D - 0.02, ch), (0, 0.01, leg_h + ch / 2), 0.004, 3))
    gap = 0.003; m = 0.02
    dw = (W - 2 * m - gap * (cols - 1)) / cols; dh = (ch - 2 * m - gap * (rows - 1)) / rows
    yf = -(D - 0.02) / 2 + 0.01 - 0.001 - 0.018
    for r in range(rows):
        for c in range(cols):
            cx = -W / 2 + m + dw / 2 + c * (dw + gap); z0 = leg_h + m + r * (dh + gap)
            _cane_front(P, f"d{r}{c}", cx, z0, dw, dh, yf)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), leg_h - 0.0005, 0.024, 0.015))
    return P


def wardrobe_cane(W=1.20, D=0.58, H=1.95, leg_h=0.12):
    """Two-door wardrobe: solid-oak case on turned legs, framed doors with a tall Vienna-cane
    upper panel over a solid lower panel, turned oak knobs; hanging rail and one shelf."""
    P = {"body": [], "frame": [], "cane": [], "handle": []}
    ch = H - leg_h
    P["body"].append(pc.box("case", (W, D - 0.02, ch), (0, 0.01, leg_h + ch / 2), 0.004, 3))
    P["body"].append(pc.box("cornice", (W + 0.03, D + 0.0, 0.03), (0, 0.0, H - 0.015), 0.004, 3))
    gap = 0.003; m = 0.02; dw = (W - 2 * m - gap) / 2; dh = ch - 0.03 - 2 * m
    yf = -(D - 0.02) / 2 + 0.01 - 0.001 - 0.018
    for k, sx in enumerate((-1, 1)):
        cx = sx * (gap / 2 + dw / 2); z0 = leg_h + m
        b = 0.06; zs = 0.62                                           # lower panel height
        ring = sbox(-dw / 2, 0, dw / 2, dh).difference(sbox(-dw / 2 + b, zs, dw / 2 - b, dh - b))
        fr = _xz(f"door{k}", ring, 0.02, yf + 0.01, bevel=0.002); fr.location = (cx, 0, z0); pc.apply_tf(fr); P["frame"].append(fr)
        groove = _xz(f"mould{k}", sbox(-dw / 2 + b, b, dw / 2 - b, zs - b).exterior.buffer(0.004), 0.004, yf - 0.001)
        groove.location = (cx, 0, z0); pc.apply_tf(groove); P["frame"].append(groove)
        cn = _xz(f"cane{k}", sbox(-dw / 2 + b - 0.001, zs - 0.001, dw / 2 - b + 0.001, dh - b + 0.001), 0.004, yf + 0.013)
        cn.location = (cx, 0, z0); pc.apply_tf(cn); P["cane"].append(cn)
        bk = _xz(f"back{k}", sbox(-dw / 2 + b - 0.002, zs - 0.002, dw / 2 - b + 0.002, dh - b + 0.002), 0.004, yf + 0.018)
        bk.location = (cx, 0, z0); pc.apply_tf(bk); P["frame"].append(bk)
        P["handle"].append(_knob(f"kn{k}", cx - sx * (dw / 2 - 0.035), yf + 0.001, z0 + 0.95))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.06), leg_h - 0.0005, 0.026, 0.017))
    return P


def chest_rattan(W=1.00, D=0.46, H=0.47, foot=0.05):
    """Blanket chest at the bed foot: woven-rattan panels in a solid-oak frame, rattan-topped
    lid with oak edge, two tan leather straps with brass buckles."""
    P = {"wood": [], "rattan": [], "leather": [], "metal": []}
    p = 0.035; zb = foot; zl = H - 0.06
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"post{sx}{sy}", (p, p, zl - 0.002), (sx * (W / 2 - p / 2), sy * (D / 2 - p / 2), (zl - 0.002) / 2), 0.003))
    for z in (zb, zl - 0.03):
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"rx{z:.2f}{sy}", (W - 2 * p - 0.002, 0.025, 0.03), (0, sy * (D / 2 - 0.0125 - 0.004), z + 0.015), 0.002))
        for sx in (-1, 1):
            P["wood"].append(pc.box(f"ry{z:.2f}{sx}", (0.025, D - 2 * p - 0.002, 0.03), (sx * (W / 2 - 0.0125 - 0.004), 0, z + 0.015), 0.002))
    hp = zl - 0.03 - zb - 0.03
    for sy in (-1, 1):
        P["rattan"].append(pc.box(f"pf{sy}", (W - 2 * p - 0.002, 0.012, hp + 0.004), (0, sy * (D / 2 - 0.016), zb + 0.03 + hp / 2), 0.002))
    for sx in (-1, 1):
        P["rattan"].append(pc.box(f"ps{sx}", (0.012, D - 2 * p - 0.002, hp + 0.004), (sx * (W / 2 - 0.016), 0, zb + 0.03 + hp / 2), 0.002))
    P["wood"].append(pc.box("floor", (W - 2 * p, D - 2 * p, 0.012), (0, 0, zb + 0.006), 0.001))
    # lid: oak frame with a rattan field, 10 mm overhang
    lw, ld = W + 0.02, D + 0.02
    ring = sbox(-lw / 2, -ld / 2, lw / 2, ld / 2).difference(sbox(-lw / 2 + 0.06, -ld / 2 + 0.06, lw / 2 - 0.06, ld / 2 - 0.06))
    P["wood"].append(_ext("lid", ring, zl + 0.001, H - 0.002, 0.004))
    P["rattan"].append(_ext("lid_field", sbox(-lw / 2 + 0.059, -ld / 2 + 0.059, lw / 2 - 0.059, ld / 2 - 0.059), zl + 0.004, H - 0.008, 0.001))
    # straps over the lid and down the front, buckle on the front face
    for sx in (-1, 1):
        x = sx * W * 0.28
        zs_ = H - 0.0002
        path = [(ld / 2 - 0.10, zs_), (-ld / 2 + 0.008, zs_), (-ld / 2 - 0.002, zs_ - 0.01), (-ld / 2 - 0.002, zl - 0.004),
                (-D / 2 - 0.002, zl - 0.014), (-D / 2 - 0.002, H - 0.17)]
        st = pc.extrude(f"strap{sx}", LineString(path).buffer(0.0018, cap_style=2, join_style=2), 0.04, "YZ", x)
        P["leather"].append(st)
        P["metal"].append(pc.box(f"buckle{sx}", (0.05, 0.006, 0.04), (x, -D / 2 - 0.006, H - 0.125), 0.002))
    return P


def clothes_rail(W=1.00, H=1.60, D=0.42, hangers=4):
    """Open clothes rail in solid oak: two uprights on wide feet, round top rail, slatted shelf
    near the floor; black steel hooks on four oak hangers."""
    P = {"wood": [], "metal": []}
    u = 0.035
    for sx in (-1, 1):
        x = sx * (W / 2 - u / 2)
        P["wood"].append(pc.box(f"up{sx}", (u, u, H - 0.03), (x, 0, 0.03 + (H - 0.03) / 2), 0.003))
        P["wood"].append(pc.box(f"foot{sx}", (0.045, D, 0.03), (x, 0, 0.015), 0.004))
        P["wood"].append(pc.box(f"shr{sx}", (0.02, D - 0.06, 0.03), (sx * (W / 2 - u - 0.01), 0, 0.20), 0.002))
    zr = H - 0.03
    P["wood"].append(pc.tube("rail", [(-W / 2 + u - 0.002, 0, zr), (W / 2 - u + 0.002, 0, zr)], [0.016, 0.016], 24))
    for k in range(4):
        P["wood"].append(pc.box(f"slat{k}", (W - 2 * u - 0.004, 0.075, 0.016), (0, -D / 2 + 0.06 + k * 0.10, 0.223), 0.002))
    for k in range(hangers):
        x = -0.24 + k * 0.16
        P["metal"].append(pc.tube(f"hook{k}", [(x, 0.0, zr - 0.075), (x, 0.0, zr - 0.035), (x, 0.022, zr - 0.012)] +
                                  [(x, 0.024 * math.cos(a), zr + 0.024 * math.sin(a)) for a in np.linspace(0.3, math.pi, 10)] + [(x, -0.024, zr - 0.006)],
                                  [0.0022] * 14, 8))
        zh = zr - 0.075
        sh = [(x, -0.21, zh - 0.07), (x, -0.13, zh - 0.035), (x, -0.05, zh - 0.008), (x, 0.0, zh), (x, 0.05, zh - 0.008), (x, 0.13, zh - 0.035), (x, 0.21, zh - 0.07)]
        P["wood"].append(pc.tube(f"hanger{k}", sh, [0.008, 0.011, 0.012, 0.012, 0.012, 0.011, 0.008], 14))
        P["wood"].append(pc.tube(f"bar{k}", [(x, -0.19, zh - 0.07), (x, 0.19, zh - 0.07)], [0.006, 0.006], 10))
    return P


def screen_rattan(Wp=0.50, H=1.75, n=3, yaw=22.0):
    """Three-panel folding screen: arched solid-oak frames with woven-rattan infill, brass
    hinges; shown partly folded in a shallow zigzag."""
    P = {"wood": [], "rattan": [], "metal": []}
    out = sbox(-Wp / 2, 0.0, Wp / 2, H - Wp / 2).union(Point(0, H - Wp / 2).buffer(Wp / 2, quad_segs=24))
    inn = out.buffer(-0.04, join_style=1).intersection(sbox(-Wp, 0.09, Wp, H))
    inn = _soft(inn, 0.01)
    p = Vector((0, 0, 0)); objs = []
    tot = 0.0
    hinge_pts = []
    for k in range(n):
        a = math.radians(yaw if k % 2 == 0 else -yaw)
        d = Vector((math.cos(a), math.sin(a), 0))
        c = p + d * (Wp / 2 + 0.004)
        fr = _xz(f"fr{k}", out.difference(inn), 0.03, 0.0, bevel=0.003)
        rt = _xz(f"rt{k}", inn.buffer(0.004), 0.012, 0.0)
        for o, slot in ((fr, "wood"), (rt, "rattan")):
            o.rotation_euler = (0, 0, a); o.location = c; pc.apply_tf(o); P[slot].append(o)
        p = p + d * (Wp + 0.008)
        if k < n - 1: hinge_pts.append(p - d * 0.004)
    for k, hp in enumerate(hinge_pts):
        for z in (0.25, H * 0.5, H - Wp / 2 - 0.10):
            P["metal"].append(pc.cyl(f"hinge{k}{z:.2f}", 0.0055, 0.06, (hp.x, hp.y, z - 0.03), 16, 0.0005))
    return P


# ================================================================ SEATING
def chair_fan_back(W=0.96, H=1.38, seat_h=0.42, Rs=0.30):
    """Fan-back rattan armchair: woven-rattan fan back that wraps round into the arms, rattan
    pole rims, round woven seat on an hourglass base; loose round seat cushion."""
    P = {"rattan": [], "cushion": []}
    zs = seat_h - 0.06
    # hourglass base (woven) and seat platform
    base = [(0.27, 0.0), (0.24, 0.03), (0.10, zs * 0.45), (0.095, zs * 0.5), (0.10, zs * 0.55), (0.24, zs - 0.03), (0.27, zs)]
    P["rattan"].append(_shell("base", base, 0.012, 96, 60))
    P["rattan"].append(_ring_tube("base_rim", 0.27, 0.012, 0.012))
    P["rattan"].append(pc.cyl("seat", Rs, 0.035, (0, 0, zs - 0.005), 96, 0.006))
    P["rattan"].append(_ring_tube("seat_rim", Rs + 0.004, zs + 0.012, 0.016))
    # fan back: surface over angle a (0 = straight back, +Y) and t (0 = seat, 1 = rim)
    a0 = math.radians(118); na, nt = 120, 40
    A = np.linspace(-a0, a0, na); T = np.linspace(0, 1, nt)
    Aa, Tt = np.meshgrid(A, T)
    top = 0.62 + (H - 0.62) * np.cos(np.clip(Aa / a0, -1, 1) * math.pi / 2) ** 0.55
    r = Rs + 0.005 + (W / 2 - Rs - 0.03) * Tt ** 0.9 * np.cos(Aa / a0 * 0.6)
    Z = zs + 0.02 + Tt * (top - zs - 0.02)
    X = r * np.sin(Aa); Y = r * np.cos(Aa) + 0.10 * Tt ** 1.5 * np.cos(Aa / a0 * math.pi / 2)
    fan = _thicken(_grid_mesh("fan", X, Y, Z), 0.018, 0.0)
    P["rattan"].append(fan)
    rim = [(X[-1, i], Y[-1, i], Z[-1, i]) for i in range(0, na, 3)] + [(X[-1, -1], Y[-1, -1], Z[-1, -1])]
    P["rattan"].append(pc.tube("rim", rim, [0.014] * len(rim), 16))
    for i in (0, -1):                                               # arm ends roll down to the seat rim
        e = [(X[j, i], Y[j, i], Z[j, i]) for j in range(0, nt, 4)] + [(X[-1, i], Y[-1, i], Z[-1, i])]
        P["rattan"].append(pc.tube(f"armend{i}", e, [0.014] * len(e), 16))
    cu = pc.lathe("cushion", [(0, zs + 0.03), (Rs - 0.05, zs + 0.03), (Rs - 0.02, zs + 0.04), (Rs - 0.012, zs + 0.07), (Rs - 0.02, zs + 0.10),
                              (Rs - 0.06, zs + 0.11), (0, zs + 0.115)], segs=96, smooth_angle=70)
    cu.location = (0, -0.02, 0); pc.apply_tf(cu); P["cushion"].append(cu)
    return P


def chair_rocking(W=0.62, D=0.86, H=0.92, seat_h=0.40, arm_h=0.60):
    """Rocking chair in solid oak with bent-oak rockers, Vienna-cane seat and raked cane
    back, open arms."""
    P = {"frame": [], "cane": []}
    xr = W / 2 - 0.03
    def zr(y): return 0.022 + 0.22 * (y / (D / 2)) ** 2 * 0.5
    for sx in (-1, 1):
        x = sx * xr
        P["frame"].append(pc.tube(f"rocker{sx}", [(x, y, zr(y)) for y in np.linspace(-D / 2, D / 2, 24)], [0.018] * 24, 16))
        yf, yb = -0.21, 0.20
        P["frame"].append(pc.tube(f"front{sx}", [(x, yf, zr(yf)), (x, yf + 0.005, arm_h - 0.02)], [0.018, 0.016], 16))
        P["frame"].append(pc.tube(f"back{sx}", [(x, yb, zr(yb)), (x, yb + 0.03, seat_h), (x, yb + 0.12, H - 0.03)], [0.019, 0.019, 0.016], 16))
        P["frame"].append(pc.tube(f"arm{sx}", [(x, yf - 0.03, arm_h), (x + sx * 0.008, yf + 0.15, arm_h + 0.01), (x, yb + 0.075, arm_h - 0.01)], [0.02, 0.022, 0.017], 16))
        P["frame"].append(pc.tube(f"stretch{sx}", [(x, yf, 0.12 + zr(yf) - 0.02), (x, yb + 0.004, 0.12 + zr(yb) - 0.02)], [0.011, 0.011], 12))
    # seat frame and cane
    zt = seat_h; rt = 0.03; SW = 2 * xr - 0.036; SD = 0.44; yc = 0.0
    for nm, sz, loc in (("sf", (SW, rt, 0.04), (0, yc - SD / 2 + rt / 2, zt - 0.02)), ("sb", (SW, rt, 0.04), (0, yc + SD / 2 - rt / 2, zt - 0.02))):
        P["frame"].append(pc.box(nm, sz, loc, 0.005, 3))
    for sx in (-1, 1):
        P["frame"].append(pc.box(f"ss{sx}", (rt, SD - 2 * rt - 0.001, 0.04), (sx * (SW / 2 - rt / 2), yc, zt - 0.02), 0.005, 3))
    P["cane"].append(pc.box("seat_cane", (SW - 2 * rt - 0.002, SD - 2 * rt - 0.002, 0.004), (0, yc, zt - 0.012), 0.0005, 1))
    # back: two rails between the posts and a cane panel on the rake
    span = 2 * xr - 0.04
    yb0, zb0 = 0.20 + 0.03 + 0.015, seat_h + 0.10
    yb1, zb1 = 0.20 + 0.12 - 0.012, H - 0.07
    for nm, y, z in (("blo", yb0, zb0), ("bhi", yb1, zb1)):
        P["frame"].append(pc.tube(nm, [(-span / 2 - 0.002, y, z), (0, y + 0.012, z), (span / 2 + 0.002, y, z)], [0.016] * 3, 16))
    pan = sbox(-span / 2 + 0.004, 0.0, span / 2 - 0.004, math.hypot(yb1 - yb0, zb1 - zb0) - 0.034)
    cp = _xz("back_cane", pan, 0.004, 0.0)
    ang = math.atan2(yb1 - yb0, zb1 - zb0)
    cp.rotation_euler = (-ang, 0, 0); cp.location = (0, yb0 + 0.017 * math.sin(ang) + 0.006, zb0 + 0.017 * math.cos(ang)); pc.apply_tf(cp)
    P["cane"].append(cp)
    return P


def bench_rattan(W=1.20, D=0.40, H=0.46, cush=0.07, leg=0.04):
    """Bed-end bench: solid-oak frame with woven-rattan panels on all four sides, loose
    welted seat cushion."""
    P = {"wood": [], "rattan": [], "cushion": []}
    zt = H - cush
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"leg{sx}{sy}", (leg, leg, zt), (sx * (W / 2 - leg / 2), sy * (D / 2 - leg / 2), zt / 2), 0.003))
    P["wood"].append(_ext("top", _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.012).difference(sbox(-W / 2 + 0.05, -D / 2 + 0.05, W / 2 - 0.05, D / 2 - 0.05)), zt - 0.03, zt, 0.003))
    P["wood"].append(pc.box("deck", (W - 0.10, D - 0.10, 0.012), (0, 0, zt - 0.018), 0.001))
    zb = 0.06
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"lowx{sy}", (W - 2 * leg - 0.002, 0.025, 0.03), (0, sy * (D / 2 - 0.0165), zb + 0.015), 0.002))
        P["rattan"].append(pc.box(f"px{sy}", (W - 2 * leg - 0.002, 0.012, zt - 0.03 - zb - 0.03 + 0.004), (0, sy * (D / 2 - 0.02), (zb + 0.03 + zt - 0.03) / 2), 0.002))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"lowy{sx}", (0.025, D - 2 * leg - 0.002, 0.03), (sx * (W / 2 - 0.0165), 0, zb + 0.015), 0.002))
        P["rattan"].append(pc.box(f"py{sx}", (0.012, D - 2 * leg - 0.002, zt - 0.03 - zb - 0.03 + 0.004), (sx * (W / 2 - 0.02), 0, (zb + 0.03 + zt - 0.03) / 2), 0.002))
    c, ws = pc.soft_box("cushion", (W - 0.01, D - 0.01, cush), (0, 0, zt + cush / 2), 0.025, 8, 0.008, 0.004, welts=True, welt_r=0.004)
    P["cushion"] += [c] + ws
    return P


def pouf_leather(D=0.55, H=0.38, seams=8):
    """Moroccan-style leather pouf: hand-stitched tan leather, piped top and bottom seams,
    embroidered star on the top in cream thread; stuffed (shown filled)."""
    P = {"leather": [], "stitch": []}
    R = D / 2
    prof = [(0, 0.004), (R - 0.05, 0.004), (R - 0.02, 0.012)]
    for z in np.linspace(0.03, H - 0.03, 14):
        s = (z - 0.03) / (H - 0.06)
        prof.append((R - 0.02 + 0.022 * math.sin(s * math.pi), z))
    prof += [(R - 0.02, H - 0.014), (R - 0.05, H - 0.004), (R * 0.5, H + 0.006), (0, H + 0.01)]
    P["leather"].append(pc.lathe("body", prof, segs=128, smooth_angle=60))
    for z, r in ((0.014, R - 0.024), (H - 0.016, R - 0.024)):
        P["leather"].append(_ring_tube(f"pipe{z:.2f}", r, z, 0.007))
    def ztop(rr): return float(np.interp(rr, [0, R * 0.5, R - 0.05], [H + 0.01, H + 0.006, H - 0.004]))
    for k in range(seams):
        a = 2 * math.pi * k / seams
        pts = [(rr * math.cos(a), rr * math.sin(a), ztop(rr) + 0.0012) for rr in np.linspace(0.03, R - 0.07, 10)]
        P["stitch"].append(pc.tube(f"ray{k}", pts, [0.0016] * 10, 6))
        a2 = a + math.pi / seams
        pts = [(rr * math.cos(a2), rr * math.sin(a2), ztop(rr) + 0.0012) for rr in np.linspace(0.06, (R - 0.07) * 0.55, 6)]
        P["stitch"].append(pc.tube(f"ray_s{k}", pts, [0.0014] * 6, 6))
    for rr in (0.05, R - 0.065):
        pts = [(rr * math.cos(a), rr * math.sin(a), ztop(rr) + 0.0012) for a in np.linspace(0, 2 * math.pi, 65)]
        P["stitch"].append(pc.tube(f"circ{rr:.2f}", pts, [0.0014] * 65, 6, cap=False))
    return P


def dressing_table_cane(W=1.00, D=0.45, H=0.76, top_t=0.025):
    """Dressing table: solid-oak top on four tapered splayed legs, apron with two drawers
    with framed Vienna-cane fronts and oak knobs."""
    P = {"wood": [], "frame": [], "cane": [], "handle": []}
    P["wood"].append(_ext("top", _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.02), H - top_t, H, 0.004))
    ah = 0.15; za = H - top_t - ah
    P["wood"].append(pc.box("apron_b", (W - 0.10, 0.02, ah), (0, D / 2 - 0.05, za + ah / 2), 0.002))
    for s in (-1, 1):
        P["wood"].append(pc.box(f"apron_s{s}", (0.02, D - 0.10, ah), (s * (W / 2 - 0.06), 0, za + ah / 2), 0.002))
    P["wood"].append(pc.box("apron_mid", (0.03, 0.02, ah), (0, -D / 2 + 0.06, za + ah / 2), 0.002))
    dw = (W - 0.20 - 0.03) / 2 - 0.004
    for k, sx in enumerate((-1, 1)):
        _cane_front(P, f"dr{k}", sx * (0.015 + 0.002 + dw / 2), za + 0.002, dw, ah - 0.004, -D / 2 + 0.05 - 0.002, border=0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, y0 = sx * (W / 2 - 0.07), sy * (D / 2 - 0.065)
            P["wood"].append(pc.tube(f"leg{sx}{sy}", [(x0 + sx * 0.035, y0 + sy * 0.02, 0.0), (x0, y0, H - top_t + 0.001)], [0.014, 0.022], 20))
    return P


def stool_rattan(D=0.40, H=0.46, cush=0.06):
    """Round vanity stool: tapered woven-rattan drum on a solid-oak foot ring, loose round
    seat cushion."""
    P = {"rattan": [], "wood": [], "cushion": []}
    R = D / 2; zt = H - cush
    P["wood"].append(_ring_tube("foot", R - 0.03, 0.016, 0.016))
    P["wood"].append(pc.cyl("foot_core", R - 0.03, 0.03, (0, 0, 0.0), 96, 0.003))
    P["rattan"].append(pc.lathe("drum", [(0, 0.028), (R - 0.035, 0.028), (R - 0.02, 0.06), (R - 0.004, zt - 0.02), (R, zt - 0.006), (R - 0.01, zt), (0, zt)], segs=128, smooth_angle=50))
    P["rattan"].append(_ring_tube("rim", R - 0.002, zt - 0.012, 0.012))
    P["cushion"].append(pc.lathe("cushion", [(0, zt), (R - 0.03, zt), (R - 0.008, zt + 0.012), (R - 0.004, zt + cush * 0.5), (R - 0.012, zt + cush - 0.008),
                                             (R - 0.04, zt + cush), (0, zt + cush + 0.004)], segs=96, smooth_angle=70))
    return P


# ================================================================ LIGHTING
def pendant_basket(D=0.40, H=0.46, drop=0.80):
    """Pendant: tall woven seagrass basket shade, black canopy and fabric cord, E27 LED."""
    P = {"rattan": [], "metal": [], "bulb": []}
    zt = drop + H
    outer = [(D / 2 * 0.86, drop), (D / 2, drop + H * 0.42), (D / 2 * 0.94, drop + H * 0.72), (D / 2 * 0.55, drop + H * 0.93), (0.045, drop + H)]
    P["rattan"].append(_shell("shade", outer, 0.008, 128, 50))
    P["metal"].append(_canopy("canopy", zt + drop * 0.0 + 0.85, 0.06, 0.03))
    P["metal"].append(_cord("cord", zt - 0.03, zt + 0.82))
    P["metal"].append(pc.cyl("holder", 0.018, 0.06, (0, 0, zt - 0.08), 24, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.04, (0, 0, zt - 0.14), 24, (1, 1, 1.3)))
    return P


def pendant_trio(L=0.70, drops=(0.60, 0.85, 0.72), Ds=(0.30, 0.24, 0.20)):
    """Cluster pendant: three woven-rattan globes on fabric cords from a linear black
    canopy, E27 LED in each."""
    P = {"rattan": [], "metal": [], "bulb": []}
    zc = 1.20
    P["metal"].append(pc.box("canopy", (L, 0.09, 0.03), (0, 0, zc - 0.015), 0.006, 3))
    for k, (dr, Dg) in enumerate(zip(drops, Ds)):
        x = (-L / 2 + 0.11) + k * (L - 0.22) / 2
        R = Dg / 2; zc_g = zc - dr - R
        out = [(0.05, zc_g - R * 0.92)] + [(R * math.sin(a), zc_g - R * math.cos(a)) for a in np.linspace(0.45, math.pi - 0.35, 18)] + [(0.04, zc_g + R * 0.95)]
        o = _shell(f"globe{k}", out, 0.006, 96, 60); o.location = (x, 0, 0); pc.apply_tf(o); P["rattan"].append(o)
        P["metal"].append(pc.cyl(f"cord{k}", 0.0035, zc - 0.03 - (zc_g + R * 0.95 - 0.04), (x, 0, zc_g + R * 0.95 - 0.04), 12, 0.0))
        P["metal"].append(pc.cyl(f"holder{k}", 0.016, 0.05, (x, 0, zc_g + R * 0.95 - 0.07), 24, 0.002))
        P["bulb"].append(pc.sphere(f"bulb{k}", 0.032, (x, 0, zc_g + R * 0.2), 24, (1, 1, 1.3)))
    return P


def lamp_mushroom(H=0.46, Dsh=0.40):
    """Table lamp: woven-rattan mushroom dome shade on a rattan-wrapped stem and round
    base, E14 LED."""
    P = {"rattan": [], "bulb": []}
    R = Dsh / 2; zr = H - 0.16
    P["rattan"].append(pc.lathe("base", [(0, 0), (0.11, 0), (0.115, 0.006), (0.112, 0.022), (0.09, 0.032), (0, 0.034)], segs=96, smooth_angle=40))
    P["rattan"].append(pc.cyl("stem", 0.03, zr - 0.03 + 0.04, (0, 0, 0.03), 48, 0.004))
    dome = [(R, zr), (R * 0.97, zr + 0.04), (R * 0.82, zr + 0.10), (R * 0.5, zr + 0.145), (0.012, H - 0.002)]
    P["rattan"].append(_shell("dome", dome, 0.008, 128, 50))
    P["rattan"].append(_ring_tube("rim", R - 0.002, zr + 0.002, 0.008))
    P["rattan"].append(pc.sphere("finial", 0.016, (0, 0, H - 0.004), 16, (1, 1, 0.7)))
    P["bulb"].append(pc.sphere("bulb", 0.026, (0, 0, zr + 0.08), 24, (1, 1, 1.3)))
    return P


def lamp_gourd_pleated(H=0.56, shade_top=0.22, shade_bot=0.38, shade_h=0.24, pleats=40):
    """Table lamp: terracotta gourd base, aged-brass neck, pleated linen empire shade, E27 LED."""
    P = {"ceramic": [], "metal": [], "shade": [], "bulb": []}
    hb = H - shade_h - 0.06
    prof = [(0, 0), (0.06, 0), (0.065, 0.006)]
    for z in np.linspace(0.02, hb - 0.03, 22):
        s = (z - 0.02) / (hb - 0.05)
        r = 0.065 + 0.065 * math.sin(min(s * 1.25, 1) * math.pi) ** 0.8 - 0.02 * s
        prof.append((max(r, 0.03), z))
    prof += [(0.028, hb - 0.01), (0.026, hb), (0, hb)]
    P["ceramic"].append(pc.lathe("gourd", prof, segs=96, smooth_angle=50))
    zs = H - shade_h
    P["metal"].append(pc.cyl("neck", 0.016, zs + 0.06 - hb, (0, 0, hb - 0.002), 24, 0.002))
    rt, rb = shade_top / 2, shade_bot / 2
    pr = [(rb + (rt - rb) * (z - zs) / shade_h, z) for z in np.linspace(zs, H, 10)]
    pr += [(rb + (rt - rb) * (z - zs) / shade_h - 0.003, z) for z in np.linspace(H, zs, 10)]
    sh = pc.lathe("shade", pr, segs=pleats * 4, smooth_angle=70)
    co = np.array([v.co[:] for v in sh.data.vertices]); a = np.arctan2(co[:, 1], co[:, 0])
    k = 1 + 0.035 * np.abs(np.sin(pleats * a / 2)); co[:, 0] *= k; co[:, 1] *= k
    sh.data.vertices.foreach_set("co", co.ravel()); sh.data.update()
    for p in sh.data.polygons: p.use_smooth = True
    P["shade"].append(sh)
    for z, r in ((zs + 0.004, rb - 0.004), (H - 0.004, rt - 0.004)):
        P["metal"].append(_ring_tube(f"ring{z:.2f}", r - 0.001, z, 0.0018))
    for k_ in range(3):
        a_ = math.radians(90 + 120 * k_)
        P["metal"].append(pc.tube(f"spider{k_}", [(0, 0, H - 0.004), ((rt - 0.006) * math.cos(a_), (rt - 0.006) * math.sin(a_), H - 0.004)], [0.0018, 0.0018], 8))
    P["metal"].append(pc.cyl("rod", 0.004, H - 0.004 - (zs + 0.06), (0, 0, zs + 0.06), 12, 0.0))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.10), 24, (1, 1, 1.3)))
    return P


def floor_lamp_cone(H=1.55, Dsh=0.56, shade_h=0.30):
    """Floor lamp: solid-oak round base and stem, wide woven-rattan cone shade, E27 LED."""
    P = {"wood": [], "rattan": [], "metal": [], "bulb": []}
    P["wood"].append(pc.lathe("base", [(0, 0), (0.16, 0), (0.165, 0.006), (0.165, 0.028), (0.15, 0.04), (0, 0.04)], segs=96, smooth_angle=35))
    zs = H - shade_h
    P["wood"].append(pc.cyl("stem", 0.016, zs + 0.10 - 0.04, (0, 0, 0.04), 32, 0.002))
    P["metal"].append(pc.cyl("holder", 0.02, 0.06, (0, 0, zs + 0.08), 24, 0.002))
    cone = [(Dsh / 2, zs), (Dsh / 2 * 0.62, zs + shade_h * 0.55), (0.06, H)]
    P["rattan"].append(_shell("shade", cone, 0.008, 128, 40))
    P["rattan"].append(_ring_tube("rim", Dsh / 2 - 0.002, zs + 0.002, 0.009))
    r_in = Dsh / 2 + (Dsh / 2 * 0.62 - Dsh / 2) * (0.15 / (shade_h * 0.55)) - 0.006
    for k_ in range(3):
        a_ = math.radians(90 + 120 * k_)
        P["metal"].append(pc.tube(f"spider{k_}", [(0, 0, zs + 0.13), (r_in * math.cos(a_), r_in * math.sin(a_), zs + 0.15)], [0.002, 0.002], 8))
    P["bulb"].append(pc.sphere("bulb", 0.035, (0, 0, zs + 0.19), 24, (1, 1, 1.3)))
    return P


def wall_swing_arm(L=0.55, zp=0.30):
    """Swing-arm wall lamp: solid-oak back plate and arm on a black steel pivot, small
    woven-rattan cone shade, E14 LED; plug-in with fabric cord. Wall at +Y."""
    P = {"wood": [], "metal": [], "rattan": [], "bulb": []}
    P["wood"].append(pc.box("plate", (0.08, 0.02, 0.16), (0, -0.01, zp), 0.004, 3))
    P["metal"].append(pc.cyl("pivot", 0.008, 0.11, (0, -0.032, zp - 0.055), 16, 0.001))
    for z in (zp - 0.05, zp + 0.05):
        P["metal"].append(pc.box(f"lug{z:.2f}", (0.02, 0.03, 0.008), (0, -0.026, z), 0.001))
    P["wood"].append(pc.box("arm", (0.022, L, 0.03), (0, -0.032 - L / 2, zp + 0.02), 0.003, 3))
    ye = -0.032 - L + 0.02
    P["metal"].append(pc.cyl("drop", 0.006, 0.06, (0, ye, zp - 0.035), 16, 0.0))
    cone = [(0.12, zp - 0.20), (0.075, zp - 0.12), (0.022, zp - 0.04)]
    sh = _shell("shade", cone, 0.006, 96, 40); sh.location = (0, ye, 0); pc.apply_tf(sh); P["rattan"].append(sh)
    P["metal"].append(pc.cyl("holder", 0.016, 0.04, (0, ye, zp - 0.09), 24, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.024, (0, ye, zp - 0.12), 24, (1, 1, 1.3)))
    P["metal"].append(pc.tube("cord", [(0, ye, zp + 0.035), (0, ye + 0.15, zp + 0.05), (0, -0.20, zp + 0.045), (0, -0.04, zp + 0.035), (0, -0.026, zp - 0.02),
                                       (0.01, -0.022, zp - 0.20), (0.02, -0.018, zp - 0.30)], [0.0032] * 7, 8))
    return P


# ================================================================ TEXTILES
def rug_fringed(W=1.20, L=1.80, t=0.008, n=36, fl=0.07):
    """Hand-loomed cotton flat-weave rug with knotted fringe on both short ends; positive
    quadrant so the design maps 1:1."""
    P = {"fabric": [pc.box("rug", (W, L, t), (W / 2, L / 2, t / 2), 0.002, 2)], "rope": []}
    for end, y0, sgn in (("a", 0.0, -1), ("b", L, 1)):
        for k in range(n):
            x = 0.02 + k * (W - 0.04) / (n - 1)
            j = 0.004 * math.sin(k * 2.3) + 0.003 * math.sin(k * 5.1)
            P["rope"].append(pc.tube(f"fr{end}{k}", [(x, y0 - sgn * 0.004, t * 0.55), (x + j, y0 + sgn * fl * 0.5, 0.003), (x + 2 * j, y0 + sgn * (fl + 0.01 * math.sin(k)), 0.0026)],
                                     [0.0028, 0.0026, 0.0022], 6))
    return P


def cushions_bed(S=0.50):
    """Styled cushion trio: square mud-cloth cushion, rust lumbar cushion and a
    round bolster with gathered ends and covered buttons."""
    P = {"fabric": [], "cushion": []}
    c = _pillow("square", S, S, 0.16, (0, 0.10, S / 2 * 0.98), tilt=78, yaw=0)
    P["fabric"].append(c)
    lw, lh = 0.60, 0.32
    l = _pillow("lumbar", lw, lh, 0.13, (0.10, -0.06, lh / 2 * 0.97), tilt=74, yaw=-6)
    P["cushion"].append(l)
    rb, Lb = 0.10, 0.50
    prof = [(0, -Lb / 2)] + [(rb * (0.25 + 0.75 * math.sin(a)), -Lb / 2 + 0.06 * (1 - math.cos(a))) for a in np.linspace(0.05, math.pi / 2, 8)]
    prof += [(rb, z) for z in np.linspace(-Lb / 2 + 0.07, Lb / 2 - 0.07, 6)]
    prof += [(rb * (0.25 + 0.75 * math.sin(a)), Lb / 2 - 0.06 * (1 - math.cos(a))) for a in np.linspace(math.pi / 2, 0.05, 8)] + [(0, Lb / 2)]
    b = pc.lathe("bolster", prof, segs=64, smooth_angle=60)
    co = np.array([v.co[:] for v in b.data.vertices]); a = np.arctan2(co[:, 1], co[:, 0]); end = np.clip((np.abs(co[:, 2]) - (Lb / 2 - 0.07)) / 0.06, 0, 1)
    k = 1 - 0.06 * end * (np.abs(np.sin(10 * a)))                      # gathers on the ends
    co[:, 0] *= k; co[:, 1] *= k; b.data.vertices.foreach_set("co", co.ravel()); b.data.update()
    b.rotation_euler = (0, math.radians(90), math.radians(8)); b.location = (-0.12, -0.30, rb); pc.apply_tf(b)
    P["cushion"].append(b)
    for s in (-1, 1):
        d = Vector((math.cos(math.radians(8)), math.sin(math.radians(8)), 0))
        p = Vector((-0.12, -0.30, rb)) + d * s * (Lb / 2 - 0.004)
        bt = pc.sphere(f"btn{s}", 0.016, tuple(p), 16, (1, 1, 1)); P["fabric"].append(bt)
    return P


def tapestry(W=0.60, H=0.90, fl=0.12, n=44):
    """Woven wool wall tapestry on a solid-oak dowel with a cotton hanging cord and a
    cotton fringe; the weave spans x 0..W, z 0..H so the design maps 1:1. Wall at +Y."""
    P = {"panel": [], "wood": [], "rope": []}
    nx, nz = 40, 60
    X, Z = np.meshgrid(np.linspace(0, W, nx), np.linspace(0, H, nz))
    Y = -0.006 - 0.004 * np.sin(X / W * math.pi * 3 + 0.5) * (1 - Z / H) ** 2 - 0.003 * (Z / H) ** 4
    pan = _thicken(_grid_mesh("weave", X, Y, Z), 0.006, 0.0)
    P["panel"].append(pan)
    P["wood"].append(pc.tube("dowel", [(-0.07, -0.012, H + 0.01), (W + 0.07, -0.012, H + 0.01)], [0.012, 0.012], 24))
    for x in (-0.07, W + 0.07):
        P["wood"].append(pc.sphere(f"cap{x:.2f}", 0.016, (x, -0.012, H + 0.01), 16, (0.7, 1, 1)))
    P["rope"].append(pc.tube("cord", [(-0.04, -0.012, H + 0.02), (W * 0.25, -0.010, H + 0.13), (W / 2, -0.008, H + 0.18), (W * 0.75, -0.010, H + 0.13), (W + 0.04, -0.012, H + 0.02)],
                             [0.003] * 5, 8))
    for k in range(n):
        x = 0.008 + k * (W - 0.016) / (n - 1)
        j = 0.004 * math.sin(k * 1.7)
        P["rope"].append(pc.tube(f"fr{k}", [(x, -0.006, 0.012), (x + j, -0.007, -fl * 0.5), (x + 1.6 * j, -0.006, -fl - 0.008 * math.sin(k * 0.9))],
                                 [0.0032, 0.003, 0.0024], 6))
    return P


# ================================================================ DECOR
def mirror_arch_rattan(W=0.70, H=1.70, t=0.035):
    """Floor-standing arched mirror: hand-wrapped rattan frame round 5 mm silver mirror on
    an oak-veneer backing board with a folding rear strut."""
    P = {"rattan": [], "glass": [], "wood": []}
    R = W / 2 - t; zs = H - W / 2
    path = [(-R, 0.0, 0.02), (-R, 0.0, zs)] + [(-R * math.cos(a), 0.0, zs + R * math.sin(a)) for a in np.linspace(0.08, math.pi - 0.08, 30)] + [(R, 0.0, zs), (R, 0.0, 0.02)]
    P["rattan"].append(pc.tube("frame", path, [t] * len(path), 24))
    P["rattan"].append(pc.tube("bottom", [(-R, 0.0, 0.035), (R, 0.0, 0.035)], [0.018, 0.018], 16))
    shp = sbox(-R, 0.035, R, zs).union(Point(0, zs).buffer(R, quad_segs=24))
    P["glass"].append(_xz("glass", shp.buffer(-0.006), 0.005, -0.004))
    P["wood"].append(_xz("back", shp.buffer(-0.002), 0.008, 0.006))
    P["wood"].append(pc.box("strut", (0.05, 0.016, 0.95), (0, 0.0, 0.0), 0.003))
    st = P["wood"][-1]; st.rotation_euler = (math.radians(22), 0, 0); st.location = (0, 0.02 + 0.475 * math.sin(math.radians(22)), 0.475 * math.cos(math.radians(22)) + 0.01); pc.apply_tf(st)
    return P


def mirror_flower(D=0.62, petals=10):
    """Wall mirror: woven-rattan flower (scalloped) frame round a round 5 mm mirror. Wall at +Y."""
    P = {"rattan": [], "glass": [], "wood": []}
    Rm = 0.17; Rp = D / 2 - 0.07
    out = unary_union([Point(0, 0).buffer(Rp, quad_segs=48)] + [Point(Rp * math.cos(2 * math.pi * k / petals), Rp * math.sin(2 * math.pi * k / petals)).buffer(0.07, quad_segs=16) for k in range(petals)])
    out = _soft(out, 0.012)
    P["rattan"].append(_xz("frame", out.difference(Point(0, 0).buffer(Rm, quad_segs=64)), 0.025, -0.0125, bevel=0.006))
    P["rattan"].append(_xz("lip", Point(0, 0).buffer(Rm + 0.012, quad_segs=64).difference(Point(0, 0).buffer(Rm - 0.004, quad_segs=64)), 0.012, -0.03, bevel=0.003))
    P["glass"].append(_xz("glass", Point(0, 0).buffer(Rm + 0.002, quad_segs=64), 0.005, -0.012))
    P["wood"].append(_xz("back", Point(0, 0).buffer(Rp - 0.02, quad_segs=48), 0.006, -0.003))
    return P


def candles_terracotta():
    """Three unglazed terracotta pedestal candle holders (100, 180 and 260 mm) with ivory
    pillar candles."""
    P = {"ceramic": [], "candle": [], "wick": []}
    for k, (x, y, h, rc, hc) in enumerate(((-0.11, 0.02, 0.10, 0.035, 0.12), (0.0, -0.02, 0.18, 0.04, 0.10), (0.11, 0.03, 0.26, 0.03, 0.08))):
        prof = [(0, 0), (0.055, 0), (0.058, 0.006), (0.05, 0.016), (0.02, 0.04), (0.016, h * 0.6), (0.024, h - 0.022), (rc + 0.012, h - 0.008),
                (rc + 0.014, h), (rc + 0.002, h), (rc + 0.002, h - 0.012), (0, h - 0.012)]
        o = pc.lathe(f"holder{k}", prof, segs=64, smooth_angle=45); o.location = (x, y, 0); pc.apply_tf(o); P["ceramic"].append(o)
        z0 = h - 0.012
        c = pc.lathe(f"candle{k}", [(0, z0), (rc, z0), (rc, z0 + hc - 0.006), (rc - 0.004, z0 + hc), (rc * 0.6, z0 + hc - 0.004), (0, z0 + hc - 0.008)], segs=64, smooth_angle=40)
        c.location = (x, y, 0); pc.apply_tf(c); P["candle"].append(c)
        P["wick"].append(pc.tube(f"wick{k}", [(x, y, z0 + hc - 0.010), (x, y, z0 + hc + 0.004), (x + 0.002, y, z0 + hc + 0.009)], [0.0012, 0.0011, 0.001], 6))
    return P


def laundry_basket(D=0.44, H=0.56):
    """Lidded laundry basket in woven seagrass with jute rope handles."""
    P = {"rattan": [], "rope": []}
    hb = H - 0.05
    out = [(D / 2 - 0.04, 0.0), (D / 2 - 0.01, hb * 0.2), (D / 2, hb * 0.7), (D / 2 - 0.004, hb)]
    P["rattan"].append(_vessel("body", out, 0.01, 128, 50))
    lid = [(0, hb + 0.005), (D / 2 + 0.008, hb + 0.005), (D / 2 + 0.012, hb + 0.014), (D / 2 - 0.01, hb + 0.036), (0.06, H - 0.004), (0, H - 0.002)]
    P["rattan"].append(pc.lathe("lid", lid, segs=128, smooth_angle=50))
    P["rope"].append(pc.lathe("knob", [(0, H - 0.006), (0.02, H - 0.006), (0.024, H + 0.008), (0.015, H + 0.02), (0, H + 0.022)], segs=32))
    for s in (-1, 1):
        x = s * (D / 2 - 0.006); zh = hb - 0.10
        P["rope"].append(pc.tube(f"handle{s}", [(x, -0.06, zh), (x + s * 0.028, -0.045, zh + 0.012), (x + s * 0.04, 0, zh + 0.016), (x + s * 0.028, 0.045, zh + 0.012), (x, 0.06, zh)],
                                 [0.008] * 5, 12))
    return P


def peg_rail_hat(W=0.90, pegs=5, z=0.30):
    """Shaker-style solid-oak peg rail with five turned pegs (wall-fixed), styled with a
    woven seagrass sun hat with a jute band hung on one peg. Wall at +Y."""
    P = {"wood": [], "rattan": [], "rope": []}
    P["wood"].append(pc.box("board", (W, 0.02, 0.09), (0, -0.01, z), 0.003, 3))
    for k in range(pegs):
        x = -W / 2 + 0.09 + k * (W - 0.18) / (pegs - 1)
        o = pc.lathe(f"peg{k}", [(0, 0), (0.012, 0), (0.011, 0.03), (0.009, 0.05), (0.014, 0.065), (0.016, 0.075), (0.012, 0.082), (0, 0.083)], segs=32)
        o.rotation_euler = (math.radians(82), 0, 0); o.location = (x, -0.019, z); pc.apply_tf(o); P["wood"].append(o)
    xh = -W / 2 + 0.09 + 3 * (W - 0.18) / (pegs - 1)
    brim = [(0.06, 0.0), (0.19, -0.012), (0.205, -0.016), (0.19, -0.01), (0.06, 0.006)]
    crown = [(0.0, 0.11), (0.05, 0.105), (0.075, 0.085), (0.082, 0.04), (0.084, 0.0), (0.078, 0.004), (0.074, 0.04), (0.068, 0.08), (0.045, 0.098), (0.0, 0.102)]
    hb = pc.lathe("brim", brim + [brim[0]], segs=96, smooth_angle=50)
    hc = pc.lathe("crown", crown, segs=96, smooth_angle=50)
    band = pc.lathe("band", [(0.085, 0.006), (0.0855, 0.02), (0.084, 0.032), (0.082, 0.032), (0.0815, 0.006)], segs=96)
    for o, slot in ((hb, "rattan"), (hc, "rattan"), (band, "rope")):
        o.rotation_euler = (math.radians(90), 0, 0); o.location = (xh, -0.03, z - 0.058); pc.apply_tf(o); P[slot].append(o)
    return P


def wall_fans(spec=((0.62, 0.0, 0.42), (0.46, -0.34, 0.20), (0.36, 0.30, 0.16))):
    """Set of three woven seagrass fans for the wall, pleated, with bound rims and short oak
    handles. Wall at +Y."""
    P = {"rattan": [], "wood": []}
    for k, (D, x, z) in enumerate(spec):
        R = D / 2; na, nr = 60, 12
        A = np.linspace(0.08, math.pi - 0.08, na); Rr = np.linspace(0.04, R, nr)
        Aa, Rg = np.meshgrid(A, Rr)
        pleat = 0.006 * (Rg / R) * np.abs(np.sin(Aa * 18))
        X = x + Rg * np.cos(Aa); Z = z + Rg * np.sin(Aa); Y = -0.01 - pleat - 0.004 * k
        fan = _thicken(_grid_mesh(f"fan{k}", X, Y, Z), 0.004, 0.0); P["rattan"].append(fan)
        rim = [(x + R * math.cos(a), -0.012 - 0.004 * k, z + R * math.sin(a)) for a in np.linspace(0.08, math.pi - 0.08, 30)]
        P["rattan"].append(pc.tube(f"rim{k}", rim, [0.007] * 30, 10))
        P["wood"].append(pc.tube(f"handle{k}", [(x, -0.012 - 0.004 * k, z + 0.05), (x, -0.012 - 0.004 * k, z - 0.10)], [0.011, 0.012], 16))
    return P


def vases_jute(spec=((0.0, 0.0, 0.34, 0.075), (0.15, 0.03, 0.24, 0.065))):
    """Pair of glass bottle vases hand-wrapped in natural jute rope, necks left clear."""
    P = {"rope": [], "glass": []}
    for k, (x, y, h, r) in enumerate(spec):
        hn = h * 0.72
        body = [(r * 0.9, 0.0), (r, 0.03), (r, hn - 0.06), (r * 0.6, hn - 0.01), (0.022, hn + 0.02), (0.02, h - 0.01), (0.024, h)]
        g = _vessel(f"bottle{k}", body, 0.004, 64, 50); g.location = (x, y, 0); pc.apply_tf(g); P["glass"].append(g)
        prof = []
        zs_ = np.linspace(0.008, hn - 0.022, int((hn - 0.03) / 0.0025))
        for z in zs_:
            rr = (r * 0.9 + (r - r * 0.9) * min(z / 0.03, 1)) if z < hn - 0.06 else r - (r - r * 0.62) * min((z - (hn - 0.06)) / 0.05, 1)
            prof.append((rr + 0.0045 + 0.0025 * abs(math.sin(z / 0.005 * math.pi)), z))
        o = _shell(f"jute{k}", prof, 0.004, 64, 70); o.location = (x, y, 0); pc.apply_tf(o); P["rope"].append(o)
    return P
