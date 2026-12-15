"""Procedural warm-contemporary bedroom pieces (batch 03, master bedroom). Every function
returns {slot: [objects]} in metres, Z up, front -Y (beds: foot end at -Y, headboard at +Y);
build_item.py assigns materials and normalises. Designs are original to this library;
sizes follow Saudi retail products (king mattress 180 x 200, queen 160 x 200)."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from shapely.geometry import Polygon, Point, box as sbox
from shapely import affinity
import proc_common as pc


# ---------------------------------------------------------------- shared parts
def _rrect(w, d, r, cx=0.0, cy=0.0):
    """Rounded rectangle (plan) centred on (cx, cy)."""
    return sbox(cx - w / 2 + r, cy - d / 2 + r, cx + w / 2 - r, cy + d / 2 - r).buffer(r, quad_segs=10)


def _leg(name, x, y, h, r_top=0.020, r_bot=0.013, z0=0.0):
    o = pc.lathe(name, [(0, z0), (r_bot, z0), (r_bot + 0.001, z0 + 0.003), (r_top, z0 + h), (0, z0 + h)], segs=24)
    o.location = (x, y, 0); pc.apply_tf(o); return o


def _sq_leg(name, x, y, h, top=0.04, bot=0.028, z0=0.0):
    """Square tapered leg."""
    bm = bmesh.new()
    vs = [bm.verts.new((x + sx * s / 2, y + sy * s / 2, z)) for z, s in ((z0, bot), (z0 + h, top))
          for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = pc.link(name, me)
    m = o.modifiers.new("bev", "BEVEL"); m.width = 0.002; m.segments = 2; m.limit_method = "NONE"
    pc.apply_mods(o); return pc.smooth(pc.clean(o))


def _knob(name, x, y, z, r=0.014):
    o = pc.lathe(name, [(0, 0), (0.006, 0), (0.006, 0.012), (r, 0.016), (r * 0.95, 0.024), (0, 0.025)], segs=32)
    o.rotation_euler = (math.radians(90), 0, 0); o.location = (x, y, z); pc.apply_tf(o); return o


def _bar_pull(name, x, y, z0, z1, r=0.006, stand=0.03):
    """Vertical bar pull on two posts; front face of the door at y."""
    b = 2.2 * r                                           # bend radius > tube radius: no self-overlap
    pts = [(x, y + 0.002, z0)]
    for zc, sg in ((z0 + b, 1), (z1 - b, -1)):
        arc = [(x, y - stand + b - b * math.sin(a), zc - sg * b * math.cos(a)) for a in np.linspace(0, math.pi / 2, 6)]
        pts += arc if sg == 1 else arc[::-1]
    pts.append((x, y + 0.002, z1))
    return pc.tube(name, pts, [r] * len(pts), 16)


def _fronts(P, W, H, z0, rows, cols, y_front, gap=0.003, t=0.018, slot="drawer", fluted=False, knob=True):
    """Grid of drawer fronts (W x H area starting at z0) on a case whose front face is y_front."""
    fw = (W - gap * (cols + 1)) / cols; fh = (H - gap * (rows + 1)) / rows
    for r in range(rows):
        for c in range(cols):
            cx = -W / 2 + gap + fw / 2 + c * (fw + gap); cz = z0 + gap + fh / 2 + r * (fh + gap)
            if fluted:
                P[slot].append(_fluted_panel(f"{slot}{r}{c}", fw, fh, t, cx, y_front, cz - fh / 2))
            else:
                P[slot].append(pc.box(f"{slot}{r}{c}", (fw, t, fh), (cx, y_front - t / 2 + 0.002, cz), 0.0015))
            if knob:
                P["handle"].append(_knob(f"knob{r}{c}", cx, y_front - t + 0.002 - (0.004 if fluted else 0), cz))


def _fluted_panel(name, w, h, t, cx, y_front, z0, pitch=0.022, depth=0.005):
    """Panel w x h whose front face carries vertical half-round flutes; front face at y_front - t."""
    n = max(3, int(round(w / pitch))); p = w / n
    pts = [(cx - w / 2, y_front + 0.002)]
    for i in range(n):
        x0 = cx - w / 2 + i * p
        for k in range(0 if i == 0 else 1, 9):          # shared flute end-points only once
            a = math.pi * k / 8
            pts.append((x0 + p / 2 - p / 2 * math.cos(a), y_front - t + depth - depth * math.sin(a) + 0.002))
    pts.append((cx + w / 2, y_front + 0.002))
    if Polygon(pts).exterior.is_ccw is False: pts = pts[::-1]   # counter-clockwise -> caps face outwards
    bm = bmesh.new(); n_ = len(pts)
    lo = [bm.verts.new((x, y, z0)) for x, y in pts]; hi = [bm.verts.new((x, y, z0 + h)) for x, y in pts]
    bm.faces.new(hi); bm.faces.new(lo[::-1])
    for i in range(n_):
        j = (i + 1) % n_; bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    pc.smooth(o, 30)
    return o


def _case(P, W, D, H, z0, slot="body", r=0.0):
    """Carcass: solid box (or rounded-corner plan if r) from z0 to z0 + H, front face at -D/2."""
    if r:
        o = pc.extrude("case", _rrect(W, D, r), H, "XY", z0 + H / 2, bevel=0.002)
    else:
        o = pc.box("case", (W, D, H), (0, 0, z0 + H / 2), 0.003)
    P[slot].append(o); return o


# ---------------------------------------------------------------- bedding
def _duvet(W, L, z_top, drop_side, drop_foot, head_y, t=0.04, seed=1, r=0.06, n=(150, 170)):
    """Duvet lying on a mattress top (z_top) and hanging over both sides and the foot end.
    The sheet is shaped analytically (wrap round the mattress edge with radius r, then hang),
    with soft quilt puffs on top and folds that deepen towards the hem; then thickened."""
    rng = np.random.default_rng(seed)
    nx, ny = n
    sw = W / 2 + math.pi * r / 2 + drop_side           # surface half-width
    sl = L + math.pi * r / 2 + drop_foot                 # surface length from head
    S = np.linspace(-sw, sw, nx); T = np.linspace(0, sl, ny)
    Sx, Ty = np.meshgrid(S, T)

    def wrap(s, half):
        a = np.abs(s) - half                              # overhang distance along the surface
        pos = np.where(a <= 0, np.abs(s), half + r * np.sin(np.clip(a, 0, math.pi * r / 2) / r))
        pos = np.where(a > math.pi * r / 2, half + r + 0.012 * (a - math.pi * r / 2) / max(drop_side, 1e-3), pos)
        dz = np.where(a <= 0, 0, r * (1 - np.cos(np.clip(a, 0, math.pi * r / 2) / r)))
        dz = np.where(a > math.pi * r / 2, r + (a - math.pi * r / 2), dz)
        return np.sign(s) * pos, dz, np.clip(a, 0, None)

    X, dzx, ax = wrap(Sx, W / 2)
    Yrel, dzy, ay = wrap(Ty - L / 2, L / 2)              # only the foot end matters (head is under pillows)
    Yrel = np.where(Ty - L / 2 < 0, Ty - L / 2, Yrel)
    dzy = np.where(Ty - L / 2 < 0, 0, dzy); ay = np.where(Ty - L / 2 < 0, 0, ay)
    Y = head_y - L / 2 - Yrel
    Z = z_top - np.maximum(dzx, dzy) - 0.35 * np.minimum(dzx, dzy)
    hang = np.clip(np.maximum(ax, ay) - math.pi * r / 2, 0, None)
    # top: gentle quilt puffing and a couple of long soft creases
    top = (ax <= 0) & (ay <= 0)
    puff = 0.010 * np.cos(np.pi * Sx / (W / 2) / 2) ** 2 + 0.004 * np.sin(Sx * 9 + 0.6) * np.sin(Ty * 7)
    crease = 0.006 * np.exp(-((Sx * 0.8 - (Ty - L * 0.55) * 0.5) ** 2) / 0.004) - 0.004 * np.exp(-((Sx + 0.3 + 0.2 * Ty) ** 2) / 0.003)
    Z = Z + np.where(top, puff + crease, 0)
    # hanging parts: vertical folds, amplitude growing to the hem, varied per fold
    ph = rng.uniform(0, 6, 4)
    fold_side = (0.010 + 0.035 * (hang / max(drop_side, 1e-3)) ** 1.3) * np.sin(Ty * 11 + ph[0] + 0.6 * np.sin(Ty * 3 + ph[1]))
    fold_foot = (0.010 + 0.035 * (hang / max(drop_foot, 1e-3)) ** 1.3) * np.sin(Sx * 10 + ph[2] + 0.6 * np.sin(Sx * 2.7 + ph[3]))
    side = (ax > math.pi * r / 2) & (ax >= ay)
    foot = (ay > math.pi * r / 2) & (ay > ax)
    X = X + np.where(side, np.sign(Sx) * np.abs(fold_side), 0)
    Y = Y - np.where(foot, np.abs(fold_foot), 0)
    # corners: pull the hanging corner flaps inward so they fall rather than flare
    corner = (ax > 0) & (ay > 0)
    k = np.clip(np.minimum(ax, ay) / 0.25, 0, 1)
    X = X - np.where(corner, np.sign(Sx) * 0.05 * k, 0); Y = Y + np.where(corner, 0.05 * k, 0)
    verts = np.dstack([X, Y, Z]).reshape(-1, 3)
    faces = [(j * nx + i, (j + 1) * nx + i, (j + 1) * nx + i + 1, j * nx + i + 1) for j in range(ny - 1) for i in range(nx - 1)]
    me = bpy.data.meshes.new("duvet"); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    o = pc.link("duvet", me)
    so = o.modifiers.new("sol", "SOLIDIFY"); so.thickness = t; so.offset = 1; so.use_even_offset = False; so.use_rim = True   # even offset spikes at the folded corner flaps
    sm = o.modifiers.new("sm", "SMOOTH"); sm.factor = 0.5; sm.iterations = 2
    pc.apply_mods(o); pc.clean(o)
    for p in o.data.polygons: p.use_smooth = True
    return o


def _pillow(name, w, d, h, loc, tilt=0.0, yaw=0.0, crown=0.05):
    """Sleeping pillow / cushion: knife-edge pillow (no welt) with a full crown, optionally
    leaned back by `tilt` degrees (about X) and turned by `yaw`."""
    c, _ = pc.soft_box(name, (w, d, h * 0.5), (0, 0, 0), bevel=min(0.03, h * 0.24), cuts=12, crown=crown, side=0.012, welts=False)
    co = np.array([v.co[:] for v in c.data.vertices])
    u = co[:, 0] / (w / 2); v = co[:, 1] / (d / 2)
    co[:, 2] *= 1 + 0.25 * (1 - np.clip(u ** 2, 0, 1)) * (1 - np.clip(v ** 2, 0, 1))      # fuller in the middle
    co[:, 2] += 0.004 * np.sin(u * 5.1 + 0.4) * np.sin(v * 4.3)                          # slight unevenness
    c.data.vertices.foreach_set("co", co.ravel()); c.data.update()
    c.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); c.location = loc; pc.apply_tf(c)
    return c


def _bedding(P, mw, ml, z_mat, mat_h, head_y, seed=1, lumbar=True, r=0.09, drop=0.24):
    """Mattress, duvet, two sleeping pillows, two euro shams and a lumbar cushion."""
    m, ws = pc.soft_box("mattress", (mw, ml, mat_h), (0, head_y - ml / 2, z_mat + mat_h / 2), 0.035, 8, 0.008, 0.006, welts=True, welt_r=0.004)
    P["bedding"] += [m] + ws
    z_top = z_mat + mat_h + 0.008
    P["bedding"].append(_duvet(mw, ml * 0.80, z_top, drop, drop + 0.02, head_y - ml * 0.20, seed=seed, r=r))
    # sleeping pillows flat at the head, euro shams leaning on the headboard, lumbar in front
    pw = min(0.75, (mw - 0.10) / 2)
    for s in (-1, 1):
        P["bedding"].append(_pillow(f"euro{s}", 0.65, 0.65, 0.17, (s * min(0.36, mw / 4 + 0.02), head_y - 0.20, z_top + 0.345), tilt=72, yaw=s * 2))
        P["bedding"].append(_pillow(f"pillow{s}", pw, 0.50, 0.15, (s * (mw / 4 + 0.005), head_y - 0.52, z_top + 0.14), tilt=22, yaw=s * 1.5))
    if lumbar:
        P["cushion"].append(_pillow("lumbar", 0.55, 0.32, 0.14, (0, head_y - 0.80, z_top + 0.20), tilt=68))


# ================================================================ FURNITURE
def bed_panel(mw=1.80, ml=2.00, frame=0.06, rail_h=0.30, head_h=1.10, head_t=0.10, leg_h=0.06, mat_h=0.25):
    """King platform bed: fully upholstered frame and tall panel headboard with a softly
    crowned face, on a recessed solid-oak plinth; made up with bedding."""
    P = {"fabric": [], "bedding": [], "cushion": [], "legs": []}
    W = mw + 2 * frame; L = ml + frame + head_t; yh = L / 2               # headboard back at +L/2
    y_head_front = yh - head_t
    P["legs"].append(pc.box("plinth", (W - 0.16, L - 0.20, leg_h), (0, -0.0, leg_h / 2), 0.004))
    rail, _ = pc.soft_box("rail", (W, L - head_t + 0.02, rail_h), (0, -head_t / 2 + 0.01, leg_h + rail_h / 2), 0.03, 8, 0.004, 0.004, welts=True, welt_r=0.004)
    P["fabric"] += [rail] + _
    hb, wl = pc.soft_box("headboard", (W, head_h - leg_h, head_t), (0, 0, 0), 0.03, 10, 0.022, 0.004, welts=True, welt_r=0.004)
    for o in [hb] + wl:
        o.rotation_euler = (math.radians(90), 0, 0); o.location = (0, yh - head_t / 2, leg_h + (head_h - leg_h) / 2); pc.apply_tf(o)
    P["fabric"] += [hb] + wl
    _bedding(P, mw, ml, leg_h + rail_h - 0.06, mat_h, y_head_front - 0.005, seed=2, r=0.11, drop=0.22)
    return P


def bed_channel(mw=1.60, ml=2.00, head_h=1.20, head_t=0.12, ch=0.145, rail_h=0.22, leg_h=0.16, mat_h=0.25):
    """Queen bed: curved-corner headboard with vertical channel tufting, solid-walnut
    rail frame on tapered legs; made up with bedding."""
    P = {"fabric": [], "bedding": [], "cushion": [], "wood": []}
    W = mw + 0.10; L = ml + 0.06 + head_t; yh = L / 2
    # headboard: channels whose tops follow a rounded silhouette (corner radius R)
    R = 0.32; n = int(round(W / ch)); cw = W / n
    for i in range(n):
        x = -W / 2 + cw * (i + 0.5)
        dx = max(0.0, abs(x) - (W / 2 - R))
        h = head_h - (R - math.sqrt(max(R * R - dx * dx, 0))) - leg_h
        c, _ = pc.soft_box(f"ch{i}", (cw - 0.004, h, head_t * 0.55), (0, 0, 0), 0.03, 8, 0.016, 0.006, welts=False)
        c.rotation_euler = (math.radians(90), 0, 0); c.location = (x, yh - head_t * 0.42, leg_h + h / 2); pc.apply_tf(c)
        P["fabric"].append(c)
    back = pc.extrude("hb_back", sbox(-W / 2 + 0.01, leg_h, W / 2 - 0.01, head_h - 0.03).buffer(-0.0).intersection(
        sbox(-W / 2, 0, W / 2, head_h - R).union(sbox(-W / 2 + R, 0, W / 2 - R, head_h)).union(
            Point(-W / 2 + R, head_h - R).buffer(R, quad_segs=12)).union(Point(W / 2 - R, head_h - R).buffer(R, quad_segs=12))),
        head_t * 0.45, "XZ", yh - head_t * 0.225, bevel=0.004)
    P["fabric"].append(back)
    # walnut frame: side and foot rails, posts, tapered legs
    rt = 0.035
    for s in (-1, 1):
        P["wood"].append(pc.box(f"side{s}", (rt, L - head_t - rt, rail_h), (s * (W / 2 - rt / 2), -head_t / 2 + rt / 2, leg_h + rail_h / 2), 0.003))   # butts the foot rail
    P["wood"].append(pc.box("foot", (W, rt, rail_h), (0, -L / 2 + rt / 2, leg_h + rail_h / 2), 0.003))
    P["wood"].append(pc.box("slats_deck", (W - 2 * rt, L - head_t - rt, 0.02), (0, -head_t / 2 + rt / 2, leg_h + rail_h - 0.05), 0.002))
    for sx in (-1, 1):
        for sy, yy in ((-1, -L / 2 + 0.05), (1, yh - head_t - 0.04)):
            P["wood"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), yy, leg_h, 0.055, 0.035))
    P["wood"].append(_sq_leg("legmid", 0, 0, leg_h, 0.05, 0.035))
    _bedding(P, mw, ml, leg_h + rail_h - 0.04, mat_h, yh - head_t - 0.01, seed=5, r=0.09, drop=0.25)
    return P


def nightstand_2dr(W=0.50, D=0.40, H=0.56, leg_h=0.16):
    """Two-drawer nightstand, solid oak, tapered square legs, brass knobs."""
    P = {"body": [], "drawer": [], "handle": [], "legs": []}
    _case(P, W, D, H - leg_h - 0.025, leg_h)          # carcass stops under the top (no coplanar faces)
    _fronts(P, W - 0.04, H - leg_h - 0.065, leg_h + 0.02, 2, 1, -D / 2)
    P["body"].append(pc.box("top", (W + 0.01, D + 0.01, 0.025), (0, 0, H - 0.0125), 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.035), sy * (D / 2 - 0.035), leg_h + 0.005, 0.042, 0.028))
    return P


def nightstand_round(W=0.45, D=0.40, H=0.50, plinth=0.05):
    """Rounded-corner walnut nightstand: one drawer over an open niche, recessed plinth,
    honed travertine top."""
    P = {"body": [], "drawer": [], "top": []}
    r = 0.07
    shell = _rrect(W, D, r)
    niche_z0, niche_z1 = plinth + 0.03, H - 0.03 - 0.14
    _case(P, W, D, H - 0.03 - plinth, plinth, r=r)
    P["body"].append(pc.extrude("plinth", _rrect(W - 0.06, D - 0.06, r * 0.6), plinth, "XY", plinth / 2))
    # niche: cut by placing a dark recess box? keep solid geometry: carve with boolean
    cut = pc.box("niche", (W - 0.06, D * 0.8, niche_z1 - niche_z0), (0, -D * 0.12, (niche_z0 + niche_z1) / 2), 0.0)
    m = P["body"][0].modifiers.new("niche", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"
    pc.apply_mods(P["body"][0]); bpy.data.objects.remove(cut, do_unlink=True); pc.clean(P["body"][0]); pc.smooth(P["body"][0], 35)
    # drawer front: follows the rounded front, with a finger-pull groove underneath
    P["drawer"].append(pc.box("drawer", (W - 2 * r + 0.02, 0.016, 0.125), (0, -D / 2 - 0.006, H - 0.03 - 0.075), 0.002))
    P["top"].append(pc.extrude("top", _rrect(W + 0.006, D + 0.006, r + 0.003), 0.03, "XY", H - 0.015, bevel=0.002))
    return P


def dresser_fluted(W=1.60, D=0.48, H=0.80, leg_h=0.14):
    """Six-drawer dresser: oak case, vertically fluted drawer fronts, slim brass knobs,
    tapered legs."""
    P = {"body": [], "drawer": [], "handle": [], "legs": []}
    _case(P, W, D, H - leg_h - 0.025, leg_h)
    P["body"].append(pc.box("top", (W + 0.012, D + 0.012, 0.025), (0, 0, H - 0.0125), 0.003))
    _fronts(P, W - 0.03, H - leg_h - 0.025 - 0.03, leg_h + 0.015, 3, 2, -D / 2, fluted=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), leg_h + 0.005, 0.048, 0.03))
    return P


def wardrobe_hinged(W=1.50, D=0.60, H=2.40, doors=3, plinth=0.08):
    """Three-door hinged wardrobe: oak, full-height doors with long brass bar pulls,
    recessed plinth."""
    P = {"body": [], "door": [], "handle": []}
    _case(P, W, D, H - plinth, plinth)
    P["body"].append(pc.box("plinth", (W - 0.04, D - 0.05, plinth), (0, 0.02, plinth / 2), 0.002))
    gap = 0.003; dw = (W - gap * (doors + 1)) / doors
    for i in range(doors):
        cx = -W / 2 + gap + dw / 2 + i * (dw + gap)
        P["door"].append(pc.box(f"door{i}", (dw, 0.019, H - plinth - 2 * gap), (cx, -D / 2 - 0.0075, plinth + (H - plinth) / 2), 0.0015))
        side = 1 if i % 2 == 0 else -1
        if i == doors - 1 and doors % 2 == 1: side = -1
        px = cx + side * (dw / 2 - 0.05)
        P["handle"].append(_bar_pull(f"pull{i}", px, -D / 2 - 0.016, 0.85, 1.45))
    return P


def wardrobe_sliding(W=2.40, D=0.65, H=2.40, plinth=0.08):
    """Two-door sliding wardrobe: oak carcass, fluted oak sliding doors on a black-metal
    top track, recessed black finger pulls."""
    P = {"body": [], "door": [], "handle": [], "metal": []}
    _case(P, W, D, H - plinth, plinth)
    P["body"].append(pc.box("plinth", (W - 0.04, D - 0.06, plinth), (0, 0.02, plinth / 2), 0.002))
    dw = W / 2 + 0.02; hd = H - plinth - 0.06
    for i, (cx, yo) in enumerate(((-W / 4 + 0.01, -D / 2 - 0.012), (W / 4 - 0.01, -D / 2 - 0.045))):
        P["door"].append(_fluted_panel(f"door{i}", dw, hd, 0.022, cx, yo + 0.011, plinth + 0.01, pitch=0.03, depth=0.006))
        px = cx + (W / 4 - 0.07) * (1 if i == 0 else -1)
        P["handle"].append(pc.box(f"pull{i}", (0.024, 0.012, 0.32), (px, yo - 0.016, 1.05), 0.004))
    P["metal"].append(pc.box("track", (W, 0.075, 0.035), (0, -D / 2 - 0.03, H - 0.0175), 0.002))
    return P


def bench_upholstered(W=1.40, D=0.42, H=0.46, leg_h=0.30):
    """Bed-end bench: solid-oak frame (tapered legs, rails, low stretcher) with a welted
    upholstered seat cushion."""
    P = {"fabric": [], "frame": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.03), sy * (D / 2 - 0.03), leg_h + 0.04, 0.045, 0.032))
    for sy in (-1, 1):
        P["frame"].append(pc.box(f"rail{sy}", (W - 0.06, 0.022, 0.07), (0, sy * (D / 2 - 0.03), leg_h + 0.005), 0.002))
    for sx in (-1, 1):
        P["frame"].append(pc.box(f"end{sx}", (0.022, D - 0.06, 0.07), (sx * (W / 2 - 0.03), 0, leg_h + 0.005), 0.002))
    P["frame"].append(pc.box("stretcher", (W - 0.06, 0.03, 0.022), (0, 0, 0.09), 0.002))
    c, ws = pc.soft_box("seat", (W, D, H - leg_h - 0.04), (0, 0, leg_h + 0.04 + (H - leg_h - 0.04) / 2 - 0.005), 0.03, 10, 0.012, 0.005, welts=True, welt_r=0.004)
    P["fabric"] += [c] + ws
    return P


def dressing_table(W=1.10, D=0.45, H=0.76, leg_h=0.60):
    """Dressing table: oak top over a two-drawer apron, tapered square legs, brass knobs."""
    P = {"body": [], "drawer": [], "handle": [], "legs": []}
    apron = H - 0.025 - leg_h
    P["body"].append(pc.box("apron", (W - 0.04, D - 0.04, apron), (0, 0.01, leg_h + apron / 2), 0.002))
    P["body"].append(pc.box("top", (W, D, 0.025), (0, 0, H - 0.0125), 0.003))
    _fronts(P, W - 0.12, apron - 0.01, leg_h + 0.005, 1, 2, -D / 2 + 0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.045), sy * (D / 2 - 0.045), leg_h + 0.02, 0.045, 0.028))
    return P


def pouf_cube(S=0.45, H=0.42):
    """Cube pouf, welted upholstery."""
    P = {"fabric": []}
    c, ws = pc.soft_box("pouf", (S, S, H - 0.012), (0, 0, H / 2), 0.035, 10, 0.016, 0.01, welts=True, welt_r=0.0045)
    P["fabric"] += [c] + ws
    return P


def shelf_floating(W=0.90, D=0.22, T=0.04):
    """Floating wall shelf, solid oak, hidden bracket. Wall at +Y."""
    return {"wood": [pc.box("shelf", (W, D, T), (0, 0, T / 2), 0.0025)]}


# ================================================================ LIGHTING
def table_lamp_sphere(H=0.56, base_d=0.20, shade_top=0.30, shade_bot=0.38, shade_h=0.24):
    """Bedside lamp: honed-travertine sphere base, aged-brass stem, tapered linen drum shade."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    R = base_d / 2
    P["base"].append(pc.sphere("ball", R, (0, 0, R * 0.96), 48, (1, 1, 0.96)))
    P["metal"].append(pc.cyl("collar", 0.022, 0.012, (0, 0, R * 1.92 - 0.004), 32, 0.001))
    P["metal"].append(pc.cyl("stem", 0.007, H - shade_h * 0.5 - R * 1.92, (0, 0, R * 1.92), 16, 0.0))
    zs0 = H - shade_h - 0.01; rb, rt = shade_bot / 2, shade_top / 2
    sh = [(rb, zs0), (rt, zs0 + shade_h), (rt - 0.0025, zs0 + shade_h), (rb - 0.0025, zs0), (rb, zs0)]
    P["shade"].append(pc.lathe("shade", sh, segs=96))
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.3
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, zs0 + shade_h - 0.004), ((rt - 0.004) * math.cos(a), (rt - 0.004) * math.sin(a), zs0 + shade_h - 0.004)], [0.0016, 0.0016], 8))
    P["metal"].append(pc.lathe("finial", [(0, zs0 + shade_h - 0.004), (0.009, zs0 + shade_h - 0.004), (0.011, zs0 + shade_h + 0.006), (0, zs0 + shade_h + 0.012)], segs=24))
    P["metal"].append(pc.cyl("socket", 0.016, 0.04, (0, 0, zs0 + 0.02), 24, 0.001))
    zb = zs0 + 0.06
    bulb = [(0, zb), (0.012, zb + 0.002), (0.028, zb + 0.022), (0.031, zb + 0.042), (0.026, zb + 0.062), (0.012, zb + 0.072), (0, zb + 0.074)]
    P["bulb"].append(pc.lathe("bulb", bulb, segs=32))
    return P


def wall_reading_lamp(plate_d=0.11, arm=0.38, H=0.30):
    """Swing-arm wall reading lamp: round brass wall plate, horizontal arm with elbow,
    brass dome shade with opal diffuser. Wall at +Y."""
    P = {"metal": [], "glass": []}
    yw = 0.0
    o = pc.cyl("plate", plate_d / 2, 0.012, (0, 0, 0), 48, 0.002); o.rotation_euler = (math.radians(-90), 0, 0)
    o.location = (0, yw, H * 0.55); pc.apply_tf(o); P["metal"].append(o)
    za = H * 0.55
    pts = [(0, yw - 0.012, za), (0, yw - 0.05, za), (0, yw - 0.07, za + 0.01), (0, yw - arm, za + 0.01)]
    P["metal"].append(pc.tube("arm", pts, [0.006] * 4, 16))
    P["metal"].append(pc.sphere("elbow", 0.011, (0, yw - 0.06, za + 0.005), 16))
    yc = yw - arm; zc = za + 0.01
    P["metal"].append(pc.tube("drop", [(0, yc, zc), (0, yc - 0.01, zc - 0.03), (0, yc - 0.01, zc - 0.06)], [0.005] * 3, 12))
    dome = [(0.012, zc - 0.06), (0.05, zc - 0.075), (0.075, zc - 0.11), (0.085, zc - 0.15), (0.0825, zc - 0.15), (0.072, zc - 0.11), (0.047, zc - 0.078), (0.012, zc - 0.063), (0.012, zc - 0.06)]
    o = pc.lathe("dome", dome, segs=64); o.location = (0, yc - 0.01, 0); pc.apply_tf(o); P["metal"].append(o)
    o = pc.lathe("diffuser", [(0, zc - 0.142), (0.079, zc - 0.142), (0.079, zc - 0.138), (0, zc - 0.138)], segs=64)
    o.location = (0, yc - 0.01, 0); pc.apply_tf(o); P["glass"].append(o)
    # cable to the floor side is not modelled (hard-wired)
    return P


def floor_lamp_tripod(H=1.62, shade_d=0.50, shade_h=0.32, spread=0.50):
    """Tripod floor lamp: three solid-oak legs, brass hub and stem, linen drum shade."""
    P = {"legs": [], "metal": [], "shade": [], "bulb": []}
    zh = 0.92
    for k in range(3):
        a = k * 2 * math.pi / 3 + math.pi / 2
        foot = (spread / 2 * math.cos(a), spread / 2 * math.sin(a), 0.0)
        top = (0.03 * math.cos(a), 0.03 * math.sin(a), zh)
        P["legs"].append(pc.tube(f"leg{k}", [foot, top], [0.011, 0.016], 16))
    P["metal"].append(pc.cyl("hub", 0.028, 0.06, (0, 0, zh - 0.03), 32, 0.002))
    zs0 = H - shade_h - 0.02
    P["metal"].append(pc.cyl("stem", 0.009, zs0 + shade_h * 0.6 - zh, (0, 0, zh), 16, 0.0))
    R = shade_d / 2
    P["shade"].append(pc.lathe("shade", [(R, zs0), (R, zs0 + shade_h), (R - 0.0025, zs0 + shade_h), (R - 0.0025, zs0), (R, zs0)], segs=96))
    for k in range(3):
        a = k * 2 * math.pi / 3
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, zs0 + shade_h * 0.6), ((R - 0.004) * math.cos(a), (R - 0.004) * math.sin(a), zs0 + shade_h - 0.004)], [0.0018, 0.0018], 8))
    P["metal"].append(pc.cyl("socket", 0.018, 0.045, (0, 0, zs0 + shade_h * 0.6 - 0.04), 24, 0.001))
    zb = zs0 + shade_h * 0.6 + 0.005
    P["bulb"].append(pc.lathe("bulb", [(0, zb), (0.012, zb + 0.002), (0.03, zb + 0.024), (0.033, zb + 0.045), (0.027, zb + 0.067), (0.013, zb + 0.077), (0, zb + 0.079)], segs=32))
    return P


def ceiling_flush(D=0.45, H=0.16):
    """Flush ceiling light: brass canopy and ring, opal glass dome (dome hangs below)."""
    P = {"metal": [], "glass": []}
    R = D / 2
    P["metal"].append(pc.lathe("canopy", [(0, H), (0.07, H), (0.07, H - 0.035), (0.062, H - 0.04), (0, H - 0.04)], segs=64))
    P["metal"].append(pc.lathe("ring", [(R, H - 0.06), (R, H - 0.05), (R - 0.014, H - 0.05), (R - 0.014, H - 0.06), (R, H - 0.06)], segs=96))
    for k in range(3):
        a = k * 2 * math.pi / 3
        P["metal"].append(pc.tube(f"rod{k}", [(0.05 * math.cos(a), 0.05 * math.sin(a), H - 0.04), ((R - 0.007) * math.cos(a), (R - 0.007) * math.sin(a), H - 0.055)], [0.003, 0.003], 8))
    prof = [(R - 0.006, H - 0.06)]
    for a in np.linspace(0, math.pi / 2, 14)[1:]:
        prof.append(((R - 0.006) * math.cos(a), H - 0.06 - (H - 0.065) * math.sin(a)))
    prof[-1] = (0.0, prof[-1][1])
    prof += [(0, prof[-1][1] + 0.004)] + [((R - 0.01) * math.cos(a), H - 0.06 - (H - 0.069) * math.sin(a)) for a in np.linspace(math.pi / 2, 0, 14)[1:]]
    prof.append((R - 0.006, H - 0.06))
    P["glass"].append(pc.lathe("dome", prof, segs=96))
    return P


# ================================================================ TEXTILES
def rug_plain(W=2.0, L=3.0, t=0.012):
    """Loop-pile wool rug with bound edges (no fringe), positive quadrant for 1:1 mapping."""
    return {"fabric": [pc.box("rug", (W, L, t), (W / 2, L / 2, t / 2), 0.004, 3)]}


def rug_round(Dm=1.50, t=0.012):
    """Round braided jute rug, positive quadrant (centre at Dm/2, Dm/2) for 1:1 mapping."""
    R = Dm / 2
    o = pc.lathe("rug", [(0, 0), (R - 0.006, 0), (R, 0.004), (R, t - 0.004), (R - 0.006, t), (0, t)], segs=128)
    o.location = (R, R, 0); pc.apply_tf(o)
    return {"fabric": [o]}


# ================================================================ DECOR
def mirror_floor(W=0.60, H=1.80, lean=8.0, frame=0.045, depth=0.035):
    """Arched full-length floor mirror, solid-oak frame, leaning back against the wall
    (+Y) at `lean` degrees; small rubber feet."""
    P = {"frame": [], "glass": []}
    outer = pc.arch(-W / 2, W / 2, H - W / 2)
    inner = pc.arch(-W / 2 + frame, W / 2 - frame, H - W / 2).intersection(sbox(-1, frame, 1, 3))
    fr = pc.extrude("frame", outer.difference(inner), depth, "XZ", 0.0, bevel=0.003)
    gl = pc.extrude("glass", inner.buffer(0.004), 0.005, "XZ", depth / 2 - 0.012)
    back = pc.extrude("back", inner.buffer(0.006), 0.006, "XZ", depth / 2 - 0.004)
    for o in (fr, gl, back):
        o.rotation_euler = (math.radians(-lean), 0, 0); pc.apply_tf(o)
    P["frame"] += [fr, back]; P["glass"].append(gl)
    return P


def mirror_round(Dm=0.80, rim=0.018, depth=0.03):
    """Round wall mirror, slim aged-brass frame. Wall at +Y."""
    P = {"metal": [], "glass": []}
    R = Dm / 2
    ring = Point(0, R).buffer(R, quad_segs=32).difference(Point(0, R).buffer(R - rim, quad_segs=32))
    P["metal"].append(pc.extrude("rim", ring, depth, "XZ", 0.0, bevel=0.002))
    P["glass"].append(pc.extrude("glass", Point(0, R).buffer(R - rim + 0.004, quad_segs=32), 0.005, "XZ", depth / 2 - 0.012))
    P["metal"].append(pc.extrude("back", Point(0, R).buffer(R - rim + 0.006, quad_segs=32), 0.006, "XZ", depth / 2 - 0.004))
    return P


def canvas_framed(W=0.80, H=1.00, frame=0.025, depth=0.045, gap=0.008):
    """Painting on a stretched canvas in an oak floater frame. The canvas face spans
    x 0..W, z 0..H so the artwork maps 1:1 through uv_world. Wall at +Y."""
    P = {"panel": [], "wood": []}
    P["panel"].append(pc.box("canvas", (W, 0.03, H), (W / 2, 0.0, H / 2), 0.003))
    outer = sbox(-gap - frame, -gap - frame, W + gap + frame, H + gap + frame)
    ring = outer.difference(sbox(-gap, -gap, W + gap, H + gap))
    P["wood"].append(pc.extrude("frame", ring, depth, "XZ", 0.0075, bevel=0.0015))
    P["wood"].append(pc.extrude("frame_back", sbox(-gap, -gap, W + gap, H + gap), 0.006, "XZ", depth / 2 + 0.0045))
    return P


def cushion_set():
    """Two euro shams standing side by side and a lumbar cushion in front (as placed on a bed)."""
    P = {"cushion": [], "fabric": []}
    for s in (-1, 1):
        P["cushion"].append(_pillow(f"euro{s}", 0.65, 0.65, 0.17, (s * 0.34, 0.08, 0.31), tilt=78, yaw=s * 2))
    P["fabric"].append(_pillow("lumbar", 0.55, 0.32, 0.14, (0, -0.14, 0.15), tilt=72))
    return P


from arabic import curtain  # noqa: E402  (same ripple-fold curtain, bedroom fabrics)
