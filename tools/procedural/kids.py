"""Procedural children's-bedroom pieces (batch 05, Scandinavian). Every function returns
{slot: [objects]} in metres, Z up, front -Y (beds: foot at -Y, head at +Y; wall items: wall
at +Y); build_item.py assigns materials and normalises. Designs are original to this library.
Child-safety intent is reflected in the geometry (rounded corners and edges, guard rails,
cot slat gaps 45-65 mm), but certification (EN 716 cots, EN 747 bunk beds) is the
manufacturer's responsibility and is stated as such in the specs."""
import bpy, bmesh, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from bedroom import _rrect, _leg, _sq_leg, _knob, _pillow, _duvet, rug_plain  # noqa: F401
from dining_office import _slab, _tub_shell, _sector_wall, _cable, _canopy, _bend  # noqa: F401
from arabic import curtain  # noqa: F401


# ---------------------------------------------------------------- shared parts
def _panel_xz(name, shape, t, y, bevel=0.003):
    """Upright panel: plan-less shapely outline in (x, z), thickness t centred on y."""
    return pc.extrude(name, shape, t, "XZ", y, bevel=bevel)


def _union(objs, name):
    """Exact boolean union of overlapping solid parts into one clean shell (removes the
    buried faces that overlapping joinery leaves inside the solid)."""
    base = objs[0]; base.name = name
    for o in objs[1:]:
        m = base.modifiers.new("u", "BOOLEAN"); m.object = o; m.operation = "UNION"; m.solver = "EXACT"
        pc.apply_mods(base)
        bpy.data.objects.remove(o, do_unlink=True)
    pc.clean(base)
    return pc.smooth(base, 30)


def _open_cyl(name, r, h, loc, verts=16):
    """Cylinder without end caps (slats whose ends are buried in rails)."""
    o = pc.cyl(name, r, h, loc, verts, 0.0)
    bm = bmesh.new(); bm.from_mesh(o.data)
    caps = [f for f in bm.faces if abs(f.normal.z) > 0.9]
    bmesh.ops.delete(bm, geom=caps, context="FACES_ONLY"); bm.to_mesh(o.data); bm.free()
    return o


def _rr2(x0, z0, x1, z1, r):
    """Rounded rectangle in a 2D plane."""
    r = min(r, (x1 - x0) / 2 - 1e-4, (z1 - z0) / 2 - 1e-4)
    return sbox(x0 + r, z0 + r, x1 - r, z1 - r).buffer(r, quad_segs=10)


def _kid_bedding(P, mw, ml, z_mat, mat_h, head_y, seed=3, drop=0.18, duvet=True, pillow=True):
    """Mattress, a draped duvet (or none) and one pillow, sized for single / cot mattresses."""
    m, ws = pc.soft_box("mattress", (mw, ml, mat_h), (0, head_y - ml / 2, z_mat + mat_h / 2), 0.03, 8, 0.006, 0.005, welts=True, welt_r=0.0035)
    P["bedding"] += [m] + ws
    z_top = z_mat + mat_h + 0.006
    if duvet:
        P["bedding"].append(_duvet(mw, ml * 0.78, z_top, drop, drop + 0.02, head_y - ml * 0.22, seed=seed, r=0.07, n=(110, 150)))
    if pillow:
        P["bedding"].append(_pillow("pillow", min(0.60, mw - 0.16), 0.40, 0.12, (0, head_y - 0.26, z_top + 0.10), tilt=18))


def _flat_duvet(P, mw, ml, z, head_y, t=0.05):
    """Folded-back duvet lying flat on a bunk mattress (no drape, it sits inside guard rails)."""
    d, _ = pc.soft_box("duvet", (mw - 0.02, ml * 0.70, t), (0, head_y - ml * 0.30 - ml * 0.35, z + t / 2), 0.02, 8, 0.012, 0.006, welts=False)
    P["bedding"].append(d)
    f, _ = pc.soft_box("fold", (mw - 0.03, 0.22, t * 0.9), (0, head_y - ml * 0.30 + 0.06, z + t + t * 0.45 - 0.01), 0.02, 6, 0.01, 0.005, welts=False)
    P["bedding"].append(f)


def _cloud(w, h, cx=0.0, cz=0.0):
    """Cloud outline (2D): flat base, three bumps."""
    b = h * 0.42
    parts = [_rr2(cx - w / 2, cz, cx + w / 2, cz + b * 1.4, b * 0.7),
             Point(cx - w * 0.22, cz + h * 0.48).buffer(h * 0.36, quad_segs=16),
             Point(cx + w * 0.10, cz + h * 0.56).buffer(h * 0.44, quad_segs=16),
             Point(cx + w * 0.33, cz + h * 0.42).buffer(h * 0.30, quad_segs=16)]
    s = unary_union(parts).intersection(sbox(cx - w, cz, cx + w, cz + h * 2))
    return s.buffer(0.03, quad_segs=12).buffer(-0.03, quad_segs=12)


def _star(R, r, cx=0.0, cz=0.0, round_=0.02):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = R if k % 2 == 0 else r
        pts.append((cx + rr * math.cos(a), cz + rr * math.sin(a)))
    return Polygon(pts).buffer(-round_).buffer(round_ * 1.0, quad_segs=8)


def _plush(name, shape, thick, crown=0.35):
    """Soft cushion from a 2D outline (x, z), front -Y: curve-extruded with a fully rounded
    rim, voxel-remeshed, then the faces are crowned (fuller away from the edge) and smoothed."""
    import shapely
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    r = thick * 0.42
    cu.extrude = thick / 2 - r; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.offset = -r
    for p in (list(shape.geoms) if hasattr(shape, "geoms") else [shape]):
        c = list(p.exterior.coords)[:-1]
        sp = cu.splines.new("POLY"); sp.points.add(len(c) - 1)
        for i, (x, y) in enumerate(c): sp.points[i].co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    pc.select(o); bpy.ops.object.convert(target="MESH"); o = bpy.context.active_object
    m = o.modifiers.new("rm", "REMESH"); m.mode = "VOXEL"; m.voxel_size = 0.005; pc.apply_mods(o)
    co = np.array([v.co[:] for v in o.data.vertices])              # still in (u, v, depth) = (x, z, y)
    d = shapely.distance(shapely.points(co[:, 0], co[:, 1]), shape.exterior)
    inside = shapely.contains_xy(shape, co[:, 0], co[:, 1])
    dmax = max(d[inside].max() if inside.any() else 0.02, 0.02)
    f = np.where(inside, np.sqrt(np.clip(d / dmax, 0, 1)), 0.0)
    co[:, 2] *= 1 + crown * f
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    s = o.modifiers.new("sm", "SMOOTH"); s.factor = 0.7; s.iterations = 6; pc.apply_mods(o)
    pc.place(o, (0, 0, 0), (90, 0, 0)); pc.clean(o)
    for p in o.data.polygons: p.use_smooth = True
    return o


# ================================================================ BEDS
def bed_single(mw=0.90, ml=1.90, head_h=0.80, foot_h=0.50, leg_h=0.16, rail_h=0.16, mat_h=0.16, t=0.025):
    """Single bed (90 x 190): solid-oak frame, rounded headboard and footboard panels with
    a round cut-out, side rails; made up with a single duvet and pillow."""
    P = {"wood": [], "bedding": []}
    W = mw + 2 * t + 0.01; L = ml + 2 * t + 0.01
    for name, y, h, hole in (("head", L / 2 - t / 2, head_h, True), ("foot", -L / 2 + t / 2, foot_h, False)):
        shp = _rr2(-W / 2, 0, W / 2, h, 0.10)
        if hole: shp = shp.difference(Point(0, h - 0.17).buffer(0.07, quad_segs=16))
        P["wood"].append(_panel_xz(name, shp, t, y))
    for s in (-1, 1):
        P["wood"].append(pc.box(f"rail{s}", (t, L - 2 * t, rail_h), (s * (W / 2 - t / 2), 0, leg_h + rail_h / 2), 0.004))
    P["wood"].append(pc.box("deck", (W - 2 * t, L - 2 * t, 0.018), (0, 0, leg_h + 0.05), 0.002))
    _kid_bedding(P, mw, ml, leg_h + 0.06, mat_h, L / 2 - t - 0.003, seed=7, drop=0.16)
    return P


def bed_house(mw=0.90, ml=2.00, wall_h=1.20, roof_h=0.42, frame_h=0.10, mat_h=0.14, s=0.045):
    """House-frame floor bed (Montessori style, 90 x 200): low solid-oak base frame, four
    corner posts, gable rafters at both ends and a ridge beam; made up."""
    P = {"wood": [], "bedding": []}
    W = mw + 2 * s; L = ml + 2 * s
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"end{sy}", (W, s, frame_h), (0, sy * (L / 2 - s / 2), frame_h / 2), 0.004))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"side{sx}", (s, L - 2 * s, frame_h), (sx * (W / 2 - s / 2), 0, frame_h / 2), 0.004))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.box(f"post{sx}{sy}", (s, s, wall_h - frame_h), (sx * (W / 2 - s / 2), sy * (L / 2 - s / 2), frame_h + (wall_h - frame_h) / 2), 0.004))
    half = W / 2 - s / 2
    raf_len = math.hypot(half, roof_h); ang = math.atan2(roof_h, half)
    for sy in (-1, 1):
        for sx in (-1, 1):
            r = pc.box(f"raf{sx}{sy}", (raf_len + s * 0.6, s, s), (0, 0, 0), 0.004)
            r.rotation_euler = (0, sx * ang, 0)
            r.location = (sx * half / 2, sy * (L / 2 - s / 2), wall_h + roof_h / 2 - s * 0.2)
            pc.apply_tf(r); P["wood"].append(r)
    P["wood"].append(pc.box("ridge", (s, L, s), (0, 0, wall_h + roof_h - s * 0.15), 0.004))
    for sy in (-1, 1):
        P["wood"].append(pc.box(f"beam{sy}", (W - 2 * s, s, s), (0, sy * (L / 2 - s / 2), wall_h - s / 2), 0.004))
    ridge = [o for o in P["wood"] if o.name.startswith("ridge")]
    P["wood"] = [_union([o for o in P["wood"] if o not in ridge], "frame")] + ridge
    P["wood"].append(pc.box("deck", (W - 2 * s, L - 2 * s, 0.018), (0, 0, frame_h - 0.04), 0.002))
    _kid_bedding(P, mw, ml, frame_h - 0.03, mat_h, L / 2 - s - 0.003, seed=12, drop=0.05)
    return P


def bed_bunk(mw=0.90, ml=1.90, H=1.60, z_low=0.22, z_up=1.08, rail=0.30, mat_h=0.12, s=0.055):
    """Bunk bed (two 90 x 190 mattresses): white-lacquered posts and rails, upper guard rails
    on all sides (rail top 300 mm above the deck, opening for the ladder), oak ladder with
    flat treads on the front long side; both berths made up."""
    P = {"frame": [], "wood": [], "bedding": []}
    W = mw + 2 * s; L = ml + 2 * s
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"post{sx}{sy}", (s, s, H), (sx * (W / 2 - s / 2), sy * (L / 2 - s / 2), H / 2), 0.006))
    for z in (z_low, z_up):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"er{z}{sy}", (W - 2 * s, 0.03, 0.12), (0, sy * (L / 2 - s / 2), z), 0.004))
        for sx in (-1, 1):
            P["frame"].append(pc.box(f"sr{z}{sx}", (0.03, L - 2 * s, 0.12), (sx * (W / 2 - s / 2), 0, z), 0.004))
        P["wood"].append(pc.box(f"deck{z}", (W - 2 * s, L - 2 * s, 0.018), (0, 0, z - 0.04), 0.002))
    zr = z_up - 0.04 + rail
    # ends: solid panels above the upper deck (head and foot)
    for sy in (-1, 1):
        P["frame"].append(_panel_xz(f"gp{sy}", _rr2(-W / 2 + s, z_up + 0.06, W / 2 - s, zr, 0.03), 0.02, sy * (L / 2 - s / 2)))
    # long-side guard rails: back full length, front with a ladder opening at the foot end
    lad_w = 0.42; yl = -L / 2 + s + 0.06 + lad_w / 2                       # ladder centre (foot end, front side)
    P["frame"].append(pc.box("grB", (0.03, L - 2 * s, 0.08), (W / 2 - s / 2, 0, zr - 0.04), 0.006))
    P["frame"].append(pc.box("grF", (0.03, L - 2 * s - lad_w - 0.06, 0.08), (-W / 2 + s / 2, (yl + lad_w / 2 + L / 2 - s) / 2, zr - 0.04), 0.006))
    P["frame"].append(pc.box("grFpost", (0.04, 0.04, zr - z_up), (-W / 2 + s / 2, yl + lad_w / 2 + 0.02, z_up + (zr - z_up) / 2), 0.004))
    # ladder: two stiles just outside the front rail, four flat treads
    xl = -W / 2 - 0.02
    for k, y in enumerate((yl - lad_w / 2, yl + lad_w / 2)):
        P["wood"].append(pc.box(f"stile{k}", (0.03, 0.05, zr + 0.05), (xl, y, (zr + 0.05) / 2), 0.004))
    for k in range(4):
        z = 0.30 + k * (z_up - 0.30) / 3.2
        P["wood"].append(pc.box(f"tread{k}", (0.07, lad_w - 0.05, 0.025), (xl - 0.01, yl, z), 0.004))
    for z, sd in ((z_low, 9), (z_up, 10)):
        m, ws = pc.soft_box(f"mat{z}", (mw, ml, mat_h), (0, 0, z - 0.03 + mat_h / 2), 0.03, 8, 0.006, 0.005, welts=True, welt_r=0.0035)
        P["bedding"] += [m] + ws
        _flat_duvet(P, mw, ml, z - 0.03 + mat_h + 0.004, ml / 2)
        P["bedding"].append(_pillow(f"pil{z}", 0.55, 0.38, 0.11, (0, ml / 2 - 0.24, z - 0.03 + mat_h + 0.08), tilt=15))
    # pivot the berth bedding so the head end is at +Y (already) - nothing to do
    return P


def cot(mw=0.60, ml=1.20, H=0.90, z_base=0.30, mat_h=0.10, s=0.045, gap=0.055):
    """Baby cot for a 60 x 120 mattress: white-lacquered posts and rails, round oak slats
    (55 mm gaps) on all four sides, base at 300 mm (adjustable), made up with a fitted
    sheet mattress. Long sides along X; front -Y."""
    P = {"frame": [], "wood": [], "bedding": []}
    W = ml + 2 * s; D = mw + 2 * s
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"post{sx}{sy}", (s, s, H), (sx * (W / 2 - s / 2), sy * (D / 2 - s / 2), H / 2), 0.008))
    rb, rt = 0.20, H - 0.03
    for z in (rb, rt):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"rx{z}{sy}", (W - 2 * s, 0.035, 0.04), (0, sy * (D / 2 - s / 2), z), 0.008))
        for sx in (-1, 1):
            P["frame"].append(pc.box(f"ry{z}{sx}", (0.035, D - 2 * s, 0.04), (sx * (W / 2 - s / 2), 0, z), 0.008))
    sl = 0.018; pitch = gap + sl
    for sy in (-1, 1):
        n = int((W - 2 * s) // pitch)
        x0 = -(n - 1) * pitch / 2
        for k in range(n):
            P["wood"].append(_open_cyl(f"slx{sy}{k}", sl / 2, rt - rb - 0.034, (x0 + k * pitch, sy * (D / 2 - s / 2), rb + 0.017)))
    for sx in (-1, 1):
        n = int((D - 2 * s) // pitch)
        y0 = -(n - 1) * pitch / 2
        for k in range(n):
            P["wood"].append(_open_cyl(f"sly{sx}{k}", sl / 2, rt - rb - 0.034, (sx * (W / 2 - s / 2), y0 + k * pitch, rb + 0.017)))
    P["frame"].append(pc.box("base", (W - 2 * s, D - 2 * s, 0.018), (0, 0, z_base), 0.002))
    m, ws = pc.soft_box("mattress", (ml, mw, mat_h), (0, 0, z_base + 0.009 + mat_h / 2), 0.025, 8, 0.005, 0.004, welts=True, welt_r=0.003)
    P["bedding"] += [m] + ws
    return P


# ================================================================ STORAGE
def nightstand_kid(W=0.40, D=0.35, H=0.46, leg_h=0.12):
    """Kids' nightstand: rounded-corner painted case with one drawer over an open niche,
    oak knob, short oak legs."""
    P = {"body": [], "drawer": [], "handle": [], "legs": []}
    ch = H - leg_h
    dh = ch * 0.42; t = 0.018
    z_n = leg_h + ch - dh - 0.05                                    # niche top (underside of drawer box)
    plan = _rrect(W, D, 0.05)
    P["body"].append(_slab("upper", plan, z_n, leg_h + ch - z_n, 0.004))
    P["body"].append(_slab("bottom", plan, leg_h, t, 0.004))
    u = plan.difference(sbox(-W / 2 + t, -D, W / 2 - t, D / 2 - t))  # open-fronted U walls of the niche
    P["body"].append(_slab("niche", u, leg_h + t - 0.001, z_n - leg_h - t + 0.002, 0.002))
    P["drawer"].append(_panel_xz("front", _rr2(-W / 2 + 0.025, H - 0.025 - dh, W / 2 - 0.025, H - 0.025, 0.02), 0.016, -D / 2 - 0.006, 0.002))
    P["handle"].append(_knob("knob", 0, -D / 2 - 0.013, H - 0.025 - dh / 2, 0.016))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), leg_h + 0.005, 0.018, 0.013))
    return P


def wardrobe_arch(W=1.00, D=0.55, H=1.80, leg_h=0.08):
    """Kids' wardrobe with an arched top: white-lacquered case, two painted doors following
    the arch, oak knobs, oak legs. Hanging rail and shelf inside; wall fixing kit."""
    P = {"body": [], "door": [], "handle": [], "legs": []}
    R = W / 2
    outline = sbox(-W / 2, leg_h, W / 2, H - R).union(Point(0, H - R).buffer(R, quad_segs=24)).intersection(sbox(-W, leg_h, W, H))
    P["body"].append(_panel_xz("case", outline.buffer(-0.002), D - 0.02, 0.01, 0.004))
    inner = outline.buffer(-0.025)
    for s in (-1, 1):
        half = inner.intersection(sbox(0.0015, 0, W, H)) if s == 1 else inner.intersection(sbox(-W, 0, -0.0015, H))
        P["door"].append(_panel_xz(f"door{s}", half, 0.018, -D / 2 - 0.009 + 0.01, 0.002))
        P["handle"].append(_knob(f"knob{s}", s * 0.06, -D / 2 - 0.009 + 0.0, leg_h + (H - leg_h) * 0.5, 0.017))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.06), sy * (D / 2 - 0.07) + 0.01, leg_h + 0.005, 0.02, 0.015))
    return P


def dresser_changing(W=0.90, D=0.50, H=0.86, leg_h=0.14):
    """Four-drawer dresser with a removable changing-top rail: white-lacquered case, painted
    drawer fronts (2 small + 2 large), oak knobs and legs, oak rail on back and sides."""
    P = {"body": [], "drawer": [], "handle": [], "legs": [], "wood": []}
    ch = H - leg_h - 0.08
    P["body"].append(_slab("case", _rrect(W, D, 0.02), leg_h, ch, 0.004))
    yf = -D / 2 - 0.008; gap = 0.004; inner_w = W - 0.04
    rows = [(2, 0.16), (1, 0.21), (1, 0.21)]
    z = leg_h + ch - 0.02
    for r, (n, h) in enumerate(rows):
        fw = (inner_w - gap * (n - 1)) / n
        for c in range(n):
            cx = -inner_w / 2 + fw / 2 + c * (fw + gap)
            P["drawer"].append(_panel_xz(f"dr{r}{c}", _rr2(cx - fw / 2, z - h, cx + fw / 2, z, 0.015), 0.016, yf, 0.002))
            P["handle"].append(_knob(f"kn{r}{c}", cx, yf - 0.007, z - h / 2, 0.015))
        z -= h + gap
    zt = leg_h + ch
    rail_h = 0.08
    P["wood"].append(pc.box("rb", (W, 0.02, rail_h), (0, D / 2 - 0.01, zt + rail_h / 2), 0.006))
    for s in (-1, 1):
        P["wood"].append(pc.box(f"rs{s}", (0.02, D - 0.02, rail_h), (s * (W / 2 - 0.01), -0.01, zt + rail_h / 2), 0.006))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["legs"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), leg_h + 0.005, 0.02, 0.014))
    return P


def bookcase_ledge(W=0.80, D=0.28, H=1.00, t=0.018):
    """Front-facing book display (Montessori style): oak sides with rounded tops, four sloped
    shelves with front lips so covers face out; wall fixing included."""
    P = {"wood": [], "body": []}
    side = _rr2(-D / 2, 0, D / 2, H, 0.06).union(sbox(-D / 2, 0, D / 2, 0.1))
    for sx in (-1, 1):
        o = pc.extrude(f"side{sx}", side, t, "YZ", sx * (W / 2 - t / 2), bevel=0.003)
        P["wood"].append(o)
    n = 4
    for k in range(n):
        z = 0.08 + k * (H - 0.20) / (n - 1)
        b = pc.box(f"sh{k}", (W - 2 * t, 0.16, 0.014), (0, 0, 0), 0.002)
        b.rotation_euler = (math.radians(-12), 0, 0); b.location = (0, 0.01, z + 0.02); pc.apply_tf(b)
        P["body"].append(b)
        P["wood"].append(pc.box(f"lip{k}", (W - 2 * t, 0.018, 0.05), (0, -0.075, z + 0.012), 0.004))
    P["wood"].append(pc.box("back_rail", (W - 2 * t, 0.018, 0.08), (0, D / 2 - 0.02, H - 0.08), 0.004))
    return P


def cube_storage(cols=3, rows=2, cell=0.33, D=0.35, t=0.018, bins=3):
    """Cube storage unit (3 x 2): oak frame on low feet, three soft fabric bins in the
    bottom row with front pull loops."""
    P = {"wood": [], "fabric": []}
    W = cols * cell + (cols + 1) * t; H = rows * cell + (rows + 1) * t; z0 = 0.04
    for k in range(cols + 1):                                         # uprights between top and bottom boards
        x = -W / 2 + t / 2 + k * (cell + t)
        P["wood"].append(pc.box(f"v{k}", (t, D, H - 2 * t), (x, 0, z0 + H / 2), 0.002))
    for k in range(rows + 1):
        z = z0 + t / 2 + k * (cell + t)
        full = k in (0, rows)
        P["wood"].append(pc.box(f"h{k}", (W if full else W - 2 * t, D, t), (0, 0, z), 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(pc.cyl(f"foot{sx}{sy}", 0.02, z0, (sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), 0), 24, 0.002))
    for k in range(min(bins, cols)):
        x = -W / 2 + t + cell / 2 + k * (cell + t)
        b, _ = pc.soft_box(f"bin{k}", (cell - 0.02, D - 0.04, cell - 0.03), (x, -0.012, z0 + t + (cell - 0.03) / 2), 0.02, 6, 0.004, 0.008, welts=False)
        P["fabric"].append(b)
        P["fabric"].append(pc.tube(f"loop{k}", [(x - 0.04, -D / 2 + 0.008, z0 + t + cell * 0.70), (x - 0.03, -D / 2 - 0.012, z0 + t + cell * 0.72),
                                                (x + 0.03, -D / 2 - 0.012, z0 + t + cell * 0.72), (x + 0.04, -D / 2 + 0.008, z0 + t + cell * 0.70)], [0.006] * 4, 10))
    return P


def toy_chest_bench(W=0.90, D=0.42, H=0.40, pad=0.06):
    """Toy chest that doubles as a bench: white-lacquered box with rounded edges, oak lid on
    soft-close safety hinges with finger gap, upholstered seat pad."""
    P = {"body": [], "wood": [], "fabric": []}
    P["body"].append(_slab("box", _rrect(W, D, 0.03), 0.02, H - 0.045, 0.006))
    P["wood"].append(_slab("lid", _rrect(W + 0.01, D + 0.01, 0.035), H - 0.025, 0.025, 0.006))
    P["wood"].append(_slab("plinth", _rrect(W - 0.04, D - 0.04, 0.02), 0.0, 0.022, 0.003))
    c, ws = pc.soft_box("pad", (W - 0.06, D - 0.06, pad), (0, 0, H + pad / 2), 0.025, 8, 0.012, 0.005, welts=True, welt_r=0.0035)
    P["fabric"] += [c] + ws
    for s in (-1, 1):
        P["wood"].append(pc.box(f"grip{s}", (0.12, 0.012, 0.03), (s * (W / 2 - 0.0), 0, H * 0.7), 0.005) if False else
                         pc.box(f"grip{s}", (0.012, 0.12, 0.03), (s * (W / 2 + 0.004), 0, H * 0.7), 0.005))
    return P


def pouf_round(Dm=0.50, H=0.38):
    """Round upholstered pouf, welted top and bottom seams."""
    P = {"fabric": []}
    R = Dm / 2; b = 0.04
    prof = [(0, 0)]
    for a in np.linspace(-math.pi / 2, 0, 7): prof.append((R - b + b * math.cos(a), b + b * math.sin(a)))
    for z in np.linspace(b, H - b, 6)[1:-1]: prof.append((R + 0.006 * math.sin(math.pi * (z - b) / (H - 2 * b)), z))
    for a in np.linspace(0, math.pi / 2, 7): prof.append((R - b + b * math.cos(a), H - b + b * math.sin(a)))
    prof.append((0, H + 0.008))
    P["fabric"].append(pc.lathe("body", prof, segs=96, smooth_angle=60))
    for z in (b * 0.35, H - b * 0.35):
        rr = R - b + b * math.cos(math.asin(min(1, abs((z - (b if z < H / 2 else H - b)) / b))))
        pts = [((rr + 0.002) * math.cos(a), (rr + 0.002) * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 97)]
        P["fabric"].append(pc.tube(f"welt{z:.2f}", pts, [0.0045] * len(pts), 10, cap=False))
    return P


def shelf_cloud(W=0.62, H=0.36, D=0.12, t=0.016):
    """Cloud-shaped wall shelf: painted MDF outline frame with a flat inner shelf; wall at +Y."""
    P = {"body": []}
    c = _cloud(W, H)
    ring = c.difference(c.buffer(-t))
    P["body"].append(_panel_xz("ring", ring, D, 0.0, 0.002))
    P["body"].append(_panel_xz("back", c.buffer(-t - 0.0005), 0.008, D / 2 - 0.004, 0.0))
    return P


def shelf_house(W=0.40, H=0.52, D=0.12, t=0.016):
    """House-shaped wall shelf: oak outline (pitched roof) with one middle shelf; wall at +Y."""
    P = {"wood": []}
    roof = 0.16
    house = Polygon([(-W / 2, 0), (W / 2, 0), (W / 2, H - roof), (0, H), (-W / 2, H - roof)])
    ring = house.difference(house.buffer(-t, join_style=2))
    P["wood"].append(_panel_xz("ring", ring, D, 0.0, 0.002))
    P["wood"].append(_panel_xz("shelf", sbox(-W / 2 + t, (H - roof) / 2 - t / 2, W / 2 - t, (H - roof) / 2 + t / 2), D - 0.004, 0.002, 0.0015))
    return P


def peg_rail(W=0.60, pegs=4, H=0.09):
    """Wall peg rail: solid-oak board with turned oak pegs; wall at +Y."""
    P = {"wood": []}
    P["wood"].append(pc.box("board", (W, 0.02, H), (0, 0, H / 2), 0.004))
    for k in range(pegs):
        x = -W / 2 + W / (pegs + 1) * (k + 1)
        p = pc.lathe(f"peg{k}", [(0, 0), (0.011, 0), (0.011, 0.06), (0.015, 0.066), (0.015, 0.078), (0.012, 0.083), (0, 0.084)], segs=32)
        p.rotation_euler = (math.radians(90), 0, 0); p.location = (x, -0.009, H / 2); pc.apply_tf(p)
        P["wood"].append(p)
    return P


# ================================================================ TABLES / SEATING
def desk_kid(W=1.00, D=0.55, H=0.64, top_t=0.025):
    """Kids' desk (ages 6-10): oak top with rounded corners, painted drawer box with one
    drawer, splayed round oak legs."""
    P = {"top": [], "drawer": [], "handle": [], "legs": []}
    P["top"].append(_slab("top", _rrect(W, D, 0.06), H - top_t, top_t, 0.006))
    P["drawer"].append(pc.box("box", (W - 0.16, D - 0.10, 0.08), (0, 0.02, H - top_t - 0.04), 0.004))
    P["handle"].append(_knob("knob", 0, -D / 2 + 0.07 - 0.006, H - top_t - 0.04, 0.014))
    for sx in (-1, 1):
        for sy in (-1, 1):
            lg = _leg(f"leg{sx}{sy}", 0, 0, H - top_t, 0.02, 0.015)
            lg.rotation_euler = (math.radians(4 * sy), math.radians(-4 * sx), 0)
            lg.location = (sx * (W / 2 - 0.08), sy * (D / 2 - 0.07), 0); pc.apply_tf(lg)
            P["legs"].append(lg)
    return P


def chair_kid(W=0.36, D=0.36, H=0.62, seat_h=0.35):
    """Kids' chair: solid-oak seat with rounded corners, four splayed legs with stretchers,
    curved back rail on two spindles."""
    P = {"wood": []}
    st = 0.025
    P["wood"].append(_slab("seat", _rrect(W, D, 0.05), seat_h - st, st, 0.006))
    lx, fy, by = W / 2 - 0.045, -D / 2 + 0.05, D / 2 - 0.06
    for sx in (-1, 1):
        for y, nm, rx in ((fy, "f", -3), (by, "b", 4)):
            lg = _leg(f"{nm}{sx}", 0, 0, seat_h - st, 0.015, 0.011)
            lg.rotation_euler = (math.radians(rx), math.radians(-3 * sx), 0); lg.location = (sx * lx, y, 0); pc.apply_tf(lg)
            P["wood"].append(lg)
        P["wood"].append(pc.tube(f"st{sx}", [(sx * (lx - 0.005), fy + 0.005, 0.12), (sx * (lx - 0.005), by - 0.007, 0.12)], [0.008, 0.008], 12))
        P["wood"].append(pc.tube(f"sp{sx}", [(sx * 0.12, by - 0.01, seat_h - 0.01), (sx * 0.125, D / 2 - 0.03, H - 0.05)], [0.01, 0.009], 12))
    rail = _sector_wall("rail", 0.30, 0.02, 60, 120, H - 0.08, 0.07, 32, 0.008)
    rail.location = (0, D / 2 - 0.02 - 0.30, 0); pc.apply_tf(rail)
    P["wood"].append(rail)
    return P


def play_table_round(Dm=0.60, H=0.46, top_t=0.022):
    """Round play table (ages 2-6): painted top with an oak edge band, four splayed oak legs."""
    P = {"top": [], "legs": []}
    R = Dm / 2
    P["top"].append(pc.lathe("top", [(0, H - top_t), (R - 0.004, H - top_t), (R, H - top_t + 0.004), (R, H - 0.004), (R - 0.004, H), (0, H)], segs=96, smooth_angle=30))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        lg = _leg(f"leg{k}", 0, 0, H - top_t, 0.018, 0.013)
        lg.rotation_euler = (math.radians(5 * -math.sin(a)) * 1, math.radians(5 * math.cos(a)), 0)
        lg.location = ((R - 0.10) * math.cos(a), (R - 0.10) * math.sin(a), 0); pc.apply_tf(lg)
        P["legs"].append(lg)
    return P


def stool_kid(Dm=0.28, H=0.28):
    """Kids' stool: round painted seat with a softened edge on three splayed oak legs."""
    P = {"top": [], "legs": []}
    R = Dm / 2; t = 0.022
    P["top"].append(pc.lathe("seat", [(0, H - t), (R - 0.008, H - t), (R, H - t + 0.008), (R, H - 0.006), (R - 0.006, H), (0, H)], segs=64, smooth_angle=30))
    for k in range(3):
        a = math.pi / 2 + k * 2 * math.pi / 3
        lg = _leg(f"leg{k}", 0, 0, H - t, 0.016, 0.012)
        lg.rotation_euler = (math.radians(-7 * math.sin(a)), math.radians(7 * math.cos(a)), 0)
        lg.location = ((R - 0.06) * math.cos(a), (R - 0.06) * math.sin(a), 0); pc.apply_tf(lg)
        P["legs"].append(lg)
    return P


def step_stool(W=0.40, D=0.36, H=0.40, t=0.018):
    """Two-step stool: birch-ply sides with a hand-hold cut-out, two oak treads."""
    P = {"body": [], "wood": []}
    prof = Polygon([(-D / 2, 0), (D / 2, 0), (D / 2, H), (0.0, H), (0.0, H / 2), (-D / 2, H / 2)]).buffer(-0.01).buffer(0.01, quad_segs=6)
    prof = prof.difference(_rr2(D / 2 - 0.15, H - 0.11, D / 2 - 0.04, H - 0.06, 0.02))
    for sx in (-1, 1):
        P["body"].append(pc.extrude(f"side{sx}", prof, t, "YZ", sx * (W / 2 - t / 2), bevel=0.003))
    P["wood"].append(pc.box("tread1", (W - 2 * t, D / 2 + 0.01, t), (0, -D / 4, H / 2 - t / 2), 0.004))
    P["wood"].append(pc.box("tread2", (W - 2 * t, D / 2 + 0.01, t), (0, D / 4, H - t / 2), 0.004))
    P["wood"].append(pc.box("riser", (W - 2 * t, t, H / 2 - 0.05), (0, 0.0, H * 0.5 + (H / 2 - 0.05) / 2 - 0.0), 0.003))
    return P


def armchair_kid(W=0.50, D=0.46, H=0.56, seat_h=0.27, arm_h=0.42):
    """Kids' tub armchair: continuous curved upholstered back and arms, welted seat cushion,
    short turned oak legs."""
    P = {"fabric": [], "legs": []}
    R = W / 2; cy = -0.015; front = -D / 2 + 0.015
    for k, a in enumerate((-125, -55, 125, 55)):
        x = (R - 0.05) * math.cos(math.radians(a)); y = cy + (R - 0.05) * math.sin(math.radians(a))
        P["legs"].append(_leg(f"leg{k}", x, y, seat_h - 0.09, 0.016, 0.012))
    base = Point(0, cy).buffer(R - 0.004, quad_segs=24).intersection(sbox(-R, front + 0.03, R, R + cy))
    P["fabric"].append(pc.smooth(_slab("base", base, seat_h - 0.10, 0.05, 0.012), 70))
    hf = lambda a: arm_h + (H - arm_h) * max(0.0, math.sin(math.radians(a))) ** 1.5
    shell = _tub_shell("shell", R, 0.055, -20, 200, seat_h - 0.10, hf)
    shell.location = (0, cy, 0); pc.apply_tf(shell)
    P["fabric"].append(shell)
    sw = 2 * (R - 0.06); sd = (R + cy) - (front + 0.005) - 0.025
    c, ws = pc.soft_box("seat", (sw, sd, 0.065), (0, front + 0.005 + sd / 2, seat_h - 0.0325), 0.025, 8, 0.01, 0.005, welts=True, welt_r=0.003)
    P["fabric"] += [c] + ws
    return P


def play_tent(W=1.10, L=1.10, H=1.30, pole_r=0.014):
    """A-frame play tent: cotton-canvas sides and closed back gable on oak poles (two crossed
    pairs and a ridge pole), padded floor mat. Opening at the front (-Y)."""
    P = {"wood": [], "fabric": [], "cushion": []}
    half = W / 2
    for sy in (-1, 1):
        y = sy * L / 2
        for sx in (-1, 1):
            P["wood"].append(pc.tube(f"pole{sx}{sy}", [(sx * (half + 0.02), y, 0.0), (-sx * 0.06, y, H + 0.10)], [pole_r, pole_r], 12))
    P["wood"].append(pc.tube("ridge", [(0, -L / 2 - 0.08, H - 0.01), (0, L / 2 + 0.08, H - 0.01)], [pole_r, pole_r], 12))
    ang = math.atan2(H, half)
    slen = math.hypot(H, half)
    for sx in (-1, 1):
        s = pc.box(f"side{sx}", (slen, L - 0.02, 0.003), (0, 0, 0), 0.0)
        # gentle sag across the panel
        for v in s.data.vertices:
            u = v.co.x / slen + 0.5
            v.co.z -= 0.025 * math.sin(math.pi * u)
        s.rotation_euler = (0, sx * ang, 0)
        s.location = (sx * half / 2, 0, H / 2 - 0.012); pc.apply_tf(s)
        P["fabric"].append(s)
    back = Polygon([(-half + 0.01, 0.005), (half - 0.01, 0.005), (0, H - 0.02)])
    P["fabric"].append(_panel_xz("back", back, 0.003, L / 2 - 0.004, 0.0))
    for sx in (-1, 1):
        flap = Polygon([(sx * 0.04, H - 0.06), (sx * (half - 0.02), 0.01), (sx * (half - 0.22), 0.01)])
        P["fabric"].append(_panel_xz(f"flap{sx}", flap, 0.003, -L / 2 + 0.004, 0.0))
    m, ws = pc.soft_box("mat", (W - 0.12, L - 0.06, 0.04), (0, 0, 0.02), 0.015, 8, 0.004, 0.004, welts=False)
    P["cushion"].append(m)
    return P


# ================================================================ LIGHTING
def pendant_paper(Dm=0.50, drop=0.60, ribs=26):
    """Ribbed fabric-and-wire sphere lantern pendant: off-white cotton shade with horizontal
    wire ribs, white cord and canopy."""
    P = {"shade": [], "metal": [], "bulb": []}
    R = Dm / 2
    o = pc.sphere("shade", R, (0, 0, R), 96, (1, 1, 0.98))
    for v in o.data.vertices:
        z = (v.co.z - R) / R
        lat = math.asin(max(-1, min(1, z)))
        k = 1 - 0.012 * abs(math.sin(lat * ribs / 2))
        v.co.x *= k; v.co.y *= k
    o.data.update()
    bm = bmesh.new(); bm.from_mesh(o.data)
    cut = [f for f in bm.faces if f.calc_center_median().z > 2 * R * 0.97 or f.calc_center_median().z < 2 * R * 0.04]
    bmesh.ops.delete(bm, geom=cut, context="FACES"); bm.to_mesh(o.data); bm.free()
    so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.002; pc.apply_mods(o)
    P["shade"].append(o)
    P["bulb"].append(pc.sphere("bulb", 0.04, (0, 0, R + 0.02), 32))
    P["metal"].append(pc.cyl("holder", 0.02, 0.07, (0, 0, R + 0.06), 24, 0.002))
    P["metal"].append(_cable("cord", 0, 0, R + 0.13, 2 * R + drop - 0.03, 0.003))
    P["metal"].append(_canopy("canopy", 2 * R + drop, 0.055, 0.03))
    return P


def lamp_mushroom(H=0.30, cap_d=0.24):
    """Mushroom table lamp: opal glass dome cap on a painted, slightly flared stem."""
    P = {"glass": [], "base": []}
    R = cap_d / 2; hs = H * 0.55
    P["base"].append(pc.lathe("stem", [(0, 0), (0.07, 0), (0.07, 0.008), (0.058, 0.02), (0.042, hs * 0.5), (0.036, hs), (0, hs)], segs=64, smooth_angle=40))
    prof = [(0, hs - 0.004), (R * 0.98, hs - 0.004), (R, hs + 0.004)]
    for a in np.linspace(0.05, math.pi / 2, 16): prof.append((R * math.cos(a), hs + 0.004 + (H - hs - 0.004) * math.sin(a)))
    prof[-1] = (0, H)
    P["glass"].append(pc.lathe("cap", prof, segs=96, smooth_angle=50))
    return P


def wall_moon(Dm=0.30, depth=0.05):
    """Crescent-moon wall light: opal acrylic crescent on a white plate; warm LED, plug-in
    cord. Wall at +Y."""
    P = {"glass": [], "base": []}
    R = Dm / 2
    cres = Point(0, R).buffer(R, quad_segs=32).difference(Point(R * 0.42, R * 1.12).buffer(R * 0.82, quad_segs=32))
    cres = cres.buffer(-0.004).buffer(0.004)
    P["glass"].append(_panel_xz("moon", cres, depth - 0.01, -0.005, 0.006))
    P["base"].append(_panel_xz("plate", cres.buffer(-0.02), 0.012, depth / 2 - 0.006, 0.002))
    return P


def ceiling_cloud(W=0.56, H=0.30, depth=0.09):
    """Cloud ceiling light: opal acrylic cloud-shaped body (faces down), white base plate;
    ceiling at the top."""
    P = {"glass": [], "base": []}
    c = _cloud(W, H, cz=-H / 2)
    body = pc.extrude("cloud", c, depth - 0.016, "XY", (depth - 0.016) / 2, bevel=0.0)
    pc.select(body); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.quads_convert_to_tris(quad_method="BEAUTY", ngon_method="BEAUTY"); bpy.ops.mesh.tris_convert_to_quads()
    bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT")
    m = body.modifiers.new("bev", "BEVEL"); m.width = 0.008; m.segments = 4; m.limit_method = "ANGLE"; m.harden_normals = False
    pc.apply_mods(body)
    bm = bmesh.new(); bm.from_mesh(body.data)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(body.data); bm.free()
    pc.clean(body); pc.smooth(body, 40)
    P["glass"].append(body)
    P["base"].append(pc.extrude("plate", c.buffer(-0.03), 0.015, "XY", depth - 0.0075, bevel=0.002))
    return P


def night_light(Dm=0.12, base=0.08):
    """Night light: opal glass globe on a turned oak base, warm 1 W LED."""
    P = {"glass": [], "wood": []}
    P["wood"].append(pc.lathe("base", [(0, 0), (base / 2, 0), (base / 2, 0.035), (base / 2 - 0.004, 0.04), (0.03, 0.04), (0.03, 0.045), (0, 0.045)], segs=64))
    P["glass"].append(pc.sphere("globe", Dm / 2, (0, 0, 0.04 + Dm / 2 - 0.006), 64))
    return P


# ================================================================ TEXTILES
def cushion_cloud(W=0.48, H=0.30, thick=0.12):
    """Cloud-shaped cushion, upright (front -Y)."""
    return {"fabric": [_plush("cloud", _cloud(W, H), thick)]}


def cushion_star(R=0.22, thick=0.11):
    """Five-point star cushion, upright (front -Y)."""
    return {"fabric": [_plush("star", _star(R, R * 0.52, 0, R * 0.95, 0.025), thick)]}


def bed_canopy(H=2.20, crown=0.45, Wb=1.50, Db=0.40, seed=4, gap=0.16):
    """Wall-mounted bed canopy: half-round oak crown with off-white cotton voile in two
    panels that hang from the crown, part at the front and spread out to the sides, with
    soft irregular folds deepening towards the floor. Wall at +Y; hangs from z = H."""
    P = {"wood": [], "fabric": []}
    Rc = crown / 2
    nu, nz = 90, 120
    rng = np.random.default_rng(seed)
    for side in (-1, 1):
        ph = rng.uniform(0, 6, 6)
        verts = []
        for j in range(nz):
            t = j / (nz - 1)
            z = H - 0.05 - (H - 0.07) * t
            ease = t ** 0.75
            for i in range(nu):
                u = i / (nu - 1)                          # 0 at the wall, 1 at the front opening
                a = (math.pi / 2 - gap) * u
                xt, yt = side * Rc * math.cos(a), -Rc * math.sin(a)
                xb = side * (Wb / 2 - (Wb / 2 - 0.42) * u ** 1.3)
                yb = -0.04 - Db * math.sin(math.pi / 2 * u)
                x = xt + (xb - xt) * ease; y = yt + (yb - yt) * ease
                amp = 0.004 + 0.045 * ease * (0.6 + 0.4 * math.sin(3.1 * u + ph[0]))
                f = 2 * math.pi * u
                w = amp * (math.sin(f * 7 + ph[1] + 1.5 * t * math.sin(ph[2])) + 0.45 * math.sin(f * 13 + ph[3] + 2 * t) + 0.25 * math.sin(f * 3 + ph[4]))
                # fold displacement roughly normal to the panel's plan curve
                tx, ty = (xb - xt) * 0 + side * -math.sin(a), -math.cos(a)
                nx_, ny_ = -ty, tx
                hem = 0.012 * math.sin(f * 5 + ph[5]) * t ** 4  # uneven hem
                verts.append((x + nx_ * w * side, y + ny_ * w * side, z + hem))
        faces = [(j * nu + i, (j + 1) * nu + i, (j + 1) * nu + i + 1, j * nu + i + 1) for j in range(nz - 1) for i in range(nu - 1)]
        if side < 0: faces = [f_[::-1] for f_ in faces]
        me = bpy.data.meshes.new(f"voile{side}"); me.from_pydata(verts, [], faces); me.update()
        o = pc.link(f"voile{side}", me)
        sm = o.modifiers.new("sm", "SMOOTH"); sm.factor = 0.5; sm.iterations = 2
        so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.0015; so.offset = 0
        pc.apply_mods(o); pc.clean(o)
        for p in o.data.polygons: p.use_smooth = True
        P["fabric"].append(o)
    ring = Point(0, 0).buffer(Rc + 0.02, quad_segs=24).difference(Point(0, 0).buffer(Rc, quad_segs=24)).intersection(sbox(-1, -1, 1, 0))
    P["wood"].append(pc.extrude("crown", ring, 0.05, "XY", H - 0.025, bevel=0.003))
    P["wood"].append(pc.box("plate", (crown + 0.06, 0.015, 0.10), (0, 0.0075, H - 0.04), 0.003))
    return P


def fabric_basket(Dm=0.36, H=0.30, t=0.010):
    """Soft storage basket: quilted cotton, rolled rim, two loop handles."""
    P = {"fabric": []}
    R = Dm / 2
    prof = [(0, 0), (R - 0.03, 0)]
    for a in np.linspace(-math.pi / 2, 0, 6)[1:]: prof.append((R - 0.03 + 0.03 * math.cos(a), 0.03 + 0.03 * math.sin(a)))
    for z in np.linspace(0.05, H - 0.02, 6): prof.append((R + 0.004 * math.sin(z * 30), z))
    prof += [(R + 0.006, H), (R - t / 2, H + 0.008), (R - t, H), (R - t, 0.04), (R - t - 0.03, t), (0, t)]
    P["fabric"].append(pc.lathe("basket", prof, segs=96, smooth_angle=60))
    for s in (-1, 1):
        pts = [(s * (R + 0.002), -0.05, H - 0.05), (s * (R + 0.03), -0.04, H - 0.03), (s * (R + 0.03), 0.04, H - 0.03), (s * (R + 0.002), 0.05, H - 0.05)]
        P["fabric"].append(pc.tube(f"handle{s}", pts, [0.008] * 4, 12))
    return P


# ================================================================ DECOR
def print_framed(W=0.30, H=0.40, mount=0.05, frame=0.02, depth=0.025):
    """Framed children's print: oak frame, off-white mount board, glazed (acrylic). The
    print face spans x 0..W, z 0..H so the artwork maps 1:1 through uv_world. Wall at +Y."""
    P = {"panel": [], "fabric": [], "wood": [], "glass": []}
    P["panel"].append(pc.box("print", (W, 0.002, H), (W / 2, 0.003, H / 2), 0.0))
    m0 = sbox(-mount, -mount, W + mount, H + mount)
    P["fabric"].append(_panel_xz("mount", m0.difference(sbox(0.002, 0.002, W - 0.002, H - 0.002)), 0.004, 0.0, 0.0))
    ring = sbox(-mount - frame, -mount - frame, W + mount + frame, H + mount + frame).difference(m0.buffer(-0.002, join_style=2))
    P["wood"].append(_panel_xz("frame", ring, depth, 0.004, 0.0015))
    P["glass"].append(_panel_xz("glazing", m0.buffer(0.001, join_style=2), 0.002, -0.006, 0.0))
    P["wood"].append(_panel_xz("backing", m0, 0.004, depth / 2, 0.0))
    return P


def growth_chart(W=0.16, H=1.50, t=0.018, z0=0.0):
    """Wooden growth chart: solid-oak board with black engraved-look marks every 10 cm
    (long) and 5 cm (short); mount bottom at 300 mm above the floor. Wall at +Y."""
    P = {"wood": [], "metal": []}
    P["wood"].append(_panel_xz("board", _rr2(-W / 2, z0, W / 2, z0 + H, 0.012), t, 0.0, 0.003))
    for k in range(1, int(H / 0.05)):
        long_ = k % 2 == 0
        L = 0.08 if long_ else 0.04
        P["metal"].append(pc.box(f"m{k}", (L, 0.0012, 0.003), (-W / 2 + L / 2, -t / 2 - 0.0002, z0 + k * 0.05), 0.0))
    return P


def stacking_blocks(n=3, a=0.05):
    """Set of 14 painted and natural wooden blocks (50 mm cubes and half-cubes), stacked."""
    P = {"wood": [], "body": [], "panel": [], "top": []}
    slots = ["wood", "body", "panel", "top"]
    rng = np.random.default_rng(11); k = 0
    layout = [(-0.11, -0.02, 0), (-0.055, -0.02, 0), (0.0, -0.02, 0), (0.055, -0.02, 0), (-0.08, -0.02, 1), (-0.025, -0.02, 1), (0.03, -0.02, 1),
              (-0.05, -0.02, 2), (0.005, -0.02, 2), (-0.022, -0.02, 3), (0.13, 0.05, 0), (0.12, -0.07, 0), (-0.16, 0.06, 0), (0.16, -0.01, 0)]
    for x, y, lvl in layout:
        yaw = rng.normal(0, 4)
        b = pc.box(f"b{k}", (a, a, a), (0, 0, 0), 0.004, 2)
        b.rotation_euler = (0, 0, math.radians(yaw)); b.location = (x, y, a / 2 + lvl * a); pc.apply_tf(b)
        P[slots[k % 4]].append(b); k += 1
    return P


def stacking_rainbow(R=0.17, band=0.022, t=0.035):
    """Wooden stacking rainbow: six nested painted and natural arches, 35 mm thick, standing."""
    P = {"wood": [], "body": [], "panel": [], "top": []}
    slots = ["panel", "body", "wood", "top", "panel", "body"]
    for k in range(6):
        ro = R - k * band; ri = ro - band + 0.0015
        if ri <= 0.01: break
        arc = Point(0, 0).buffer(ro, quad_segs=32).difference(Point(0, 0).buffer(ri, quad_segs=32)).intersection(sbox(-1, 0, 1, 1))
        P[slots[k]].append(_panel_xz(f"arch{k}", arc, t, 0.0, 0.003))
    return {k: v for k, v in P.items() if v}


def mirror_wavy(R=0.25, amp=0.012, waves=12, frame=0.035, depth=0.025):
    """Kids' wall mirror with a scalloped (wavy) painted frame, shatter-resistant acrylic
    mirror. Hangs with the bottom of the frame at z = 0; wall at +Y."""
    P = {"frame": [], "glass": []}
    th = np.linspace(0, 2 * math.pi, 241)[:-1]
    outer = Polygon([((R + frame + amp * math.cos(waves * t)) * math.cos(t), R + frame + amp + (R + frame + amp * math.cos(waves * t)) * math.sin(t)) for t in th])
    inner = Point(0, R + frame + amp).buffer(R, quad_segs=48)
    P["frame"].append(_panel_xz("frame", outer.difference(inner.buffer(-0.002)), depth, 0.0, 0.004))
    P["glass"].append(_panel_xz("mirror", inner, 0.004, -depth / 2 + 0.008, 0.0))
    P["frame"].append(_panel_xz("back", inner, 0.008, depth / 2 - 0.004, 0.0))
    return P
