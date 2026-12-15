"""Procedural modern straight sofa (form family STR).
Upholstered box frame, separate seat and back cushions inflated with a short cloth
pressure simulation (gives real bulge and corner wrinkles), welt piping on cushion
seams, tapered solid-wood legs. All dimensions in metres.
"""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector, Matrix


def _box(name, size, loc, bevel=0.02, segs=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        m = o.modifiers.new("bev", "BEVEL"); m.width = bevel; m.segments = segs
        m.limit_method = "NONE"; m.harden_normals = False
    return o


def _apply_all(o):
    bpy.context.view_layer.objects.active = o
    for m in list(o.modifiers):
        bpy.ops.object.modifier_apply(modifier=m.name)


def _remesh_quads(o, cuts):
    bpy.context.view_layer.objects.active = o
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    bm.to_mesh(o.data); bm.free()


def _inflate(o, pressure=6.0, frames=14, shrink=0.0):
    """Short cloth pressure sim: no gravity, pins nothing; bakes final frame into mesh."""
    sc = bpy.context.scene
    cl = o.modifiers.new("cloth", "CLOTH"); s = cl.settings
    s.quality = 6; s.mass = 0.3; s.use_pressure = True; s.uniform_pressure_force = pressure
    s.tension_stiffness = 25; s.compression_stiffness = 25; s.shear_stiffness = 8
    s.bending_stiffness = 0.4; s.effector_weights.gravity = 0.0; s.shrink_min = shrink
    s.use_internal_springs = False
    cl.collision_settings.use_self_collision = False
    cl.point_cache.frame_start = 1; cl.point_cache.frame_end = frames
    for f in range(1, frames + 1): sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old)
    sc.frame_set(1)


def _bulge(o, crown=0.018, side=0.006, sag=0.0):
    """Deterministic box-cushion shape: crowned top/bottom panels and slightly swollen
    sides, falling to zero at the welted seams. Optional centre sag (seat in use).
    No simulation, so no folds or inverted faces."""
    me = o.data
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    mn, mx = co.min(0), co.max(0); c = (mn + mx) / 2; h = (mx - mn) / 2
    u = (co - c) / h                                   # -1..1 in each axis
    fx = np.clip(1 - np.abs(u[:, 0]) ** 4, 0, 1); fy = np.clip(1 - np.abs(u[:, 1]) ** 4, 0, 1)
    fz = np.clip(1 - np.abs(u[:, 2]) ** 4, 0, 1)
    top = np.clip((np.abs(u[:, 2]) - 0.5) / 0.5, 0, 1) * np.sign(u[:, 2])
    co[:, 2] += crown * fx * fy * top
    if sag:
        co[:, 2] -= sag * fx * fy * np.clip(u[:, 2], 0, 1) * np.exp(-((u[:, 0] * 1.4) ** 2 + (u[:, 1] * 1.4) ** 2))
    co[:, 0] += side * fz * fy * np.sign(u[:, 0]) * np.clip((np.abs(u[:, 0]) - 0.6) / 0.4, 0, 1)
    co[:, 1] += side * fz * fx * np.sign(u[:, 1]) * np.clip((np.abs(u[:, 1]) - 0.6) / 0.4, 0, 1)
    me.vertices.foreach_set("co", co.ravel()); me.update()
    sm = o.modifiers.new("sm", "CORRECTIVE_SMOOTH"); sm.iterations = 4; sm.factor = 0.3
    _apply_all(o)


def _slack(o, rng, axis=2, sign=1, sag=0.0, sag_y=-0.25, n_crease=6, amp=0.004):
    """Used-upholstery pass on one cushion panel (the face whose normal is sign*axis):
    a seat-compression dent, soft creases running in from the seams and corners, and a
    low ripple of fabric slack. Displacement fades to zero at the welted seams so the
    piping stays attached. Deterministic per rng."""
    me = o.data
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    mn, mx = co.min(0), co.max(0); c = (mn + mx) / 2; h = (mx - mn) / 2
    u = (co - c) / h
    a_ax, b_ax = [k for k in range(3) if k != axis]
    a, b = u[:, a_ax], u[:, b_ax]
    face = np.clip((sign * u[:, axis] - 0.35) / 0.65, 0, 1)            # 1 on the panel, 0 down the sides
    edge = np.clip(1 - np.abs(a) ** 6, 0, 1) * np.clip(1 - np.abs(b) ** 6, 0, 1)
    A, B = a * h[a_ax], b * h[b_ax]                                    # metres on the panel
    d = np.zeros(len(co))
    if sag:
        d -= sag * np.exp(-((a / 0.62) ** 2 + ((b - sag_y) / 0.55) ** 2))
    for _ in range(n_crease):
        # start on a random seam point, run inward with a slight bend
        side = rng.integers(4); s0 = rng.uniform(-0.85, 0.85)
        p0 = {0: (-1, s0), 1: (1, s0), 2: (s0, -1), 3: (s0, 1)}[side]
        p0 = np.array([p0[0] * h[a_ax], p0[1] * h[b_ax]])
        inward = -np.sign(p0) * (np.abs(p0) == np.abs(p0).max())
        ang = math.atan2(inward[1], inward[0]) + rng.uniform(-0.7, 0.7)
        L = rng.uniform(0.15, 0.38); wdt = rng.uniform(0.025, 0.045); dep = amp * rng.uniform(0.5, 1.0)
        dvec = np.array([math.cos(ang), math.sin(ang)]); nvec = np.array([-dvec[1], dvec[0]])
        rel = np.stack([A - p0[0], B - p0[1]], 1)
        along = rel @ dvec; across = rel @ nvec + 0.15 * along ** 2 / L * rng.uniform(-1, 1)
        fade = np.clip(along / 0.02, 0, 1) * np.clip(1 - along / L, 0, 1) ** 1.5
        r2 = (across / wdt) ** 2
        d -= dep * fade * (1 - 0.6 * r2) * np.exp(-r2)                 # valley with soft shoulders
    for _ in range(14):     # uneven filling under the cover: soft random lumps, no periodic pattern
        ca, cb = rng.uniform(-0.8, 0.8) * h[a_ax], rng.uniform(-0.8, 0.8) * h[b_ax]
        sg = rng.uniform(0.05, 0.10)
        d += amp * rng.uniform(-0.35, 0.35) * np.exp(-((A - ca) ** 2 + (B - cb) ** 2) / sg ** 2)
    co[:, axis] += sign * d * face * edge
    me.vertices.foreach_set("co", co.ravel()); me.update()


def _slump(o, drop):
    """Top edge of a leaning back cushion settles: it sinks and rolls forward a little."""
    me = o.data
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    mn, mx = co.min(0), co.max(0)
    t = np.clip((co[:, 2] - mn[2]) / (mx[2] - mn[2]), 0, 1) ** 2
    x = (co[:, 0] - (mn[0] + mx[0]) / 2) / ((mx[0] - mn[0]) / 2)
    co[:, 2] -= drop * t * (1 - 0.5 * x ** 2); co[:, 1] -= 0.6 * drop * t
    me.vertices.foreach_set("co", co.ravel()); me.update()


def _welt(name, cushion, z_level, radius=0.0045, inset=0.0):
    """Piping tube following the cushion's horizontal outline at height z_level."""
    v = np.array([o.co[:] for o in cushion.data.vertices]) @ np.eye(3)
    mw = cushion.matrix_world
    pts = np.array([(mw @ Vector(p))[:] for p in v])
    band = pts[np.abs(pts[:, 2] - z_level) < 0.006]
    c = band[:, :2].mean(0)
    ang = np.arctan2(band[:, 1] - c[1], band[:, 0] - c[0])
    bins = np.linspace(-math.pi, math.pi, 97)
    ring = []
    for a0, a1 in zip(bins[:-1], bins[1:]):
        s = (ang >= a0) & (ang < a1)
        if s.any():
            r = np.hypot(band[s, 0] - c[0], band[s, 1] - c[1])
            p = band[s][r.argmax()]
            ring.append((p[0], p[1], z_level))
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"
    sp = cu.splines.new("POLY"); sp.points.add(len(ring) - 1)
    for i, p in enumerate(ring): sp.points[i].co = (*p, 1)
    sp.use_cyclic_u = True
    cu.bevel_depth = radius; cu.bevel_resolution = 2; cu.resolution_u = 1
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True)
    bpy.ops.object.convert(target="MESH")
    sm = o.modifiers.new("sm", "SMOOTH"); sm.iterations = 6; sm.factor = 0.5
    _apply_all(o)
    return o


def _leg(name, x, y, h, r_top=0.022, r_bot=0.015):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r_bot, radius2=r_top, depth=h,
                                    location=(x, y, h / 2))
    o = bpy.context.active_object; o.name = name
    m = o.modifiers.new("bev", "BEVEL"); m.width = 0.003; m.segments = 2
    _apply_all(o)
    return o


def build(W=2.30, D=0.95, H=0.78, seats=3, seat_h=0.43, arm_w=0.17, arm_h=0.60, leg_h=0.13, slack=False, seed=7):
    rng = np.random.default_rng(seed)
    parts = {"fabric": [], "cushion": [], "legs": []}
    y0 = -D / 2
    base_top = seat_h - 0.135                       # cushion sits on deck
    back_d = 0.17                                   # back frame depth
    inner_w = W - 2 * arm_w
    # --- frame (upholstered): base/deck, arms, back
    base = _box("base", (inner_w + 0.01, D - 0.01, base_top - leg_h), (0, 0, (leg_h + base_top) / 2), 0.02)
    parts["fabric"].append(base)
    for sx in (-1, 1):
        a = _box(f"arm{sx}", (arm_w, D, arm_h - leg_h), (sx * (W - arm_w) / 2, 0, (leg_h + arm_h) / 2), 0.045, 6)
        sub = a.modifiers.new("sub", "SUBSURF"); sub.levels = 1; sub.render_levels = 1
        parts["fabric"].append(a)
    back = _box("backframe", (inner_w + 0.02, back_d, H - 0.12 - leg_h),
                (0, D / 2 - back_d / 2, (leg_h + H - 0.12) / 2), 0.04, 6)
    sub = back.modifiers.new("sub", "SUBSURF"); sub.levels = 1
    parts["fabric"].append(back)
    for o in parts["fabric"]: _apply_all(o)

    # --- seat cushions
    cw = inner_w / seats; cd = D - back_d - 0.02; ct = 0.15
    for i in range(seats):
        x = -inner_w / 2 + cw * (i + 0.5)
        c = _box(f"seat{i}", (cw - 0.006, cd, ct - 0.03), (x, y0 + cd / 2 + 0.005, base_top + ct / 2 - 0.005), 0.025, 3)
        _apply_all(c); _remesh_quads(c, 26 if slack else 6)
        zs = [v.co.z for v in c.data.vertices]; ztop, zbot = max(zs), min(zs)
        # welts traced on the seam (inside the bevel band) before the panels are crowned
        for zl in (ztop - 0.007, zbot + 0.007):
            parts["cushion"].append(_welt(f"welt_s{i}_{zl:.3f}", c, zl))
        _bulge(c, crown=0.016, side=0.006)
        if slack:   # the middle seat is used least; outer seats carry most of the wear
            _slack(c, rng, 2, 1, sag=(0.016 if i in (0, seats - 1) else 0.010) * rng.uniform(0.8, 1.2),
                   sag_y=-0.2 + rng.uniform(-0.1, 0.1), n_crease=9, amp=0.010)
        parts["cushion"].append(c)
    # --- back cushions (tilted 12 deg)
    bh = H - seat_h + 0.0; bt = 0.20
    for i in range(seats):
        x = -inner_w / 2 + cw * (i + 0.5)
        c = _box(f"backc{i}", (cw - 0.006, bt - 0.05, bh), (0, 0, bh / 2), 0.03, 3)
        _apply_all(c); _remesh_quads(c, 26 if slack else 6)
        _bulge(c, crown=0.03, side=0.006)
        tilt, yaw = -12, 0
        if slack:   # leaning back cushions slump a little and never sit identically
            _slack(c, rng, 1, -1, sag=0.012, sag_y=-0.1, n_crease=8, amp=0.010)
            _slump(c, rng.uniform(0.015, 0.03))
            tilt += rng.uniform(-2.0, 2.0); yaw = rng.uniform(-1.5, 1.5)
        c.rotation_euler = (math.radians(tilt), 0, math.radians(yaw))
        c.location = (x, D / 2 - back_d - bt / 2 + 0.07, seat_h - 0.025)
        bpy.ops.object.select_all(action="DESELECT"); c.select_set(True)
        bpy.context.view_layer.objects.active = c
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        parts["cushion"].append(c)
    # --- legs: 6 tapered (extra pair centre for 3-seaters)
    xs = [-(W / 2 - 0.07), (W / 2 - 0.07)] + ([0.0] if seats >= 3 else [])
    for x in xs:
        for y in (y0 + 0.07, D / 2 - 0.07):
            parts["legs"].append(_leg(f"leg_{x:.2f}_{y:.2f}", x, y, leg_h + 0.005))
    for k in parts:
        for o in parts[k]:
            for p in o.data.polygons: p.use_smooth = True
    return parts
