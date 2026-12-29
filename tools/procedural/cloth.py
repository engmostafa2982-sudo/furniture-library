"""Cloth pass for upholstered parts, made the way the covers are sewn.

Each closed cushion in the chosen slots is measured (principal axes, extents) and replaced
by a fabric skin solved with Blender's cloth solver (gravity off, air pressure inside):
  * knife-edge pillow: two flat panels sewn round the edge, inflated. The corners pull in
    and wrinkle on their own, as a filled pillow cover does.
  * box cushion: top, bottom and a side gusset on a regular grid, lightly inflated with
    self-collision, so the gusset rounds and creases at the corners instead of folding
    through itself.
The seam ring is known by vertex index, so piping is re-drawn as a tube along the
settled seam (the builder's own '<name>_welt...' tubes are dropped).
The result is scaled back to the builder's thickness, so dimensions stay as designed.

apply(parts, slots, ...) edits parts in place and returns a log list."""
import bpy, bmesh, math
import numpy as np
import proc_common as pc


def _co(o):
    n = len(o.data.vertices); a = np.empty(n * 3); o.data.vertices.foreach_get("co", a); return a.reshape(n, 3)


def _closed(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    ok = len(bm.verts) > 0 and all(e.is_manifold for e in bm.edges)
    bm.free(); return ok


def _frame(o):
    """Centre, axes (columns: longest, middle, thickness) and full extents."""
    co = _co(o); c = (co.max(0) + co.min(0)) / 2
    w, v = np.linalg.eigh(np.cov((co - co.mean(0)).T))
    R = v[:, np.argsort(w)[::-1]]
    # snap near-world axes to world axes (avoids a few-degree skew from uneven crowns)
    for k in range(3):
        j = np.argmax(np.abs(R[:, k]))
        if abs(R[j, k]) > 0.985: R[:, k] = 0; R[j, k] = 1.0
    if np.linalg.det(R) < 0: R[:, 2] *= -1
    loc = (co - c) @ R
    ext = loc.max(0) - loc.min(0)
    c = c + R @ ((loc.max(0) + loc.min(0)) / 2)
    return c, R, ext


def _mesh(name, verts, faces):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    return pc.link(name, me)


def _pillow_mesh(name, w, d, step):
    """Two flat panels sharing their border ring. Returns (obj, ring indices in order)."""
    nx, ny = max(8, int(round(w / step))), max(8, int(round(d / step)))
    xs, ys = np.linspace(-w / 2, w / 2, nx + 1), np.linspace(-d / 2, d / 2, ny + 1)
    idx = {}; verts = []
    def vid(i, j, side):
        border = i in (0, nx) or j in (0, ny)
        key = (i, j, 0 if border else side)
        if key not in idx:
            idx[key] = len(verts); verts.append((xs[i], ys[j], 0.0 if border else side * 0.002))
        return idx[key]
    faces = []
    for side in (1, -1):
        for i in range(nx):
            for j in range(ny):
                q = [vid(i, j, side), vid(i + 1, j, side), vid(i + 1, j + 1, side), vid(i, j + 1, side)]
                faces.append(q if side > 0 else q[::-1])
    ring = [idx[(i, 0, 0)] for i in range(nx)] + [idx[(nx, j, 0)] for j in range(ny)] + \
           [idx[(i, ny, 0)] for i in range(nx, 0, -1)] + [idx[(0, j, 0)] for j in range(ny, 0, -1)]
    return _mesh(name, verts, faces), ring


def _box_mesh(name, w, d, h, step, r):
    """Box cover on a regular grid, edges pre-rounded by r. Returns (obj, top ring, bottom ring)."""
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    o = bpy.context.active_object; o.name = name; o.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    for ax, L in ((0, w), (1, d), (2, h)):
        n = max(2, int(round(L / step)))
        for k in range(1, n):
            p = [0, 0, 0]; p[ax] = -L / 2 + L * k / n; no = [0, 0, 0]; no[ax] = 1
            g = bm.verts[:] + bm.edges[:] + bm.faces[:]
            bmesh.ops.bisect_plane(bm, geom=g, plane_co=p, plane_no=no)
    bm.to_mesh(o.data); bm.free()
    co = _co(o)
    # seam rings: where the gusset meets the top and bottom panels (picked on the sharp box)
    per = (np.abs(np.abs(co[:, 0]) - w / 2) < 1e-5) | (np.abs(np.abs(co[:, 1]) - d / 2) < 1e-5)
    def ring(sel):
        ids = np.where(sel)[0]; a = np.arctan2(co[ids, 1] / d, co[ids, 0] / w)
        return list(ids[np.argsort(a)])
    top = ring(per & (np.abs(co[:, 2] - h / 2) < 1e-5))
    bot = ring(per & (np.abs(co[:, 2] + h / 2) < 1e-5))
    # round the edges: pull points toward an inner box of half-size (L/2 - r), then push out r
    inner = np.array([w / 2 - r, d / 2 - r, h / 2 - r])
    q = np.clip(co, -inner, inner); dv = co - q; nrm = np.linalg.norm(dv, axis=1, keepdims=True)
    co = q + dv / np.maximum(nrm, 1e-9) * r
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    return o, top, bot


def _nearest(a, v):
    u = np.unique(np.round(a, 6)); return u[np.argmin(np.abs(u - v))]


def _solve(o, frames, pressure, shrink, bend, tension, self_col):
    sc = bpy.context.scene
    cl = o.modifiers.new("cloth", "CLOTH"); s = cl.settings
    s.quality = 8; s.mass = 0.2; s.air_damping = 3.0
    s.tension_stiffness = s.compression_stiffness = tension; s.shear_stiffness = tension * 0.3
    s.bending_stiffness = bend
    s.use_pressure = True; s.uniform_pressure_force = pressure
    s.shrink_min = shrink
    s.effector_weights.gravity = 0.0
    c = cl.collision_settings; c.use_collision = False
    c.use_self_collision = self_col; c.self_distance_min = 0.0015; c.self_friction = 5.0
    cl.point_cache.frame_start = 1; cl.point_cache.frame_end = frames
    for f in range(1, frames + 1): sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old)
    sc.frame_set(1)


def _relax(o, it=6):
    """The solver leaves face-scale jitter, so sheared quads are no longer planar and
    neighbouring faces overlap by a fraction of a millimetre. Smooth it out (folds and
    wrinkles are ~10x larger than this) and triangulate, as the curtain builder does."""
    m = o.modifiers.new("relax", "SMOOTH"); m.factor = 0.5; m.iterations = it
    o.modifiers.new("tri", "TRIANGULATE"); pc.apply_mods(o)


def _place(o, c, R, sz, thick_axis_target):
    """Scale the settled skin to the builder's thickness, then move it into the part's frame."""
    co = _co(o)
    co -= (co.max(0) + co.min(0)) / 2                     # the solver can drift the skin a little
    t = co[:, 2].max() - co[:, 2].min()
    if t > 1e-4: co[:, 2] *= thick_axis_target / t
    for k in (0, 1):                                    # keep the designed footprint too
        e = co[:, k].max() - co[:, k].min()
        if e > 1e-4: co[:, k] *= sz[k] / e
    co = co @ R.T + c
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    return co


def _piping(name, co, ring, r):
    pts = [tuple(co[i]) for i in ring]; pts.append(pts[0])
    t = pc.tube(name, pts, [r] * len(pts), 8)
    for p in t.data.polygons: p.use_smooth = True
    return t


def apply(parts, slots=("cushion",), kind="auto", step=0.012, frames=30, skip=(), welt_of=None,
          pressure=None, shrink=0.0, bend=None, tension=None, min_verts=150, welt_r=0.005, max_ratio=0.6):
    log = []
    for slot in slots:
        objs = parts.get(slot, [])
        names = {o.name for o in objs}
        for o in list(objs):
            try: o.name
            except ReferenceError: continue             # piping already dropped with its cushion
            if "welt" in o.name or any(k in o.name for k in skip): continue
            if len(o.data.vertices) < min_verts or not _closed(o): continue
            nm = o.name; c, R, ext = _frame(o)
            w, d, h = ext
            if h > max_ratio * d: continue              # round bolsters / tubes: leave as built
            pre = (welt_of or {}).get(o.name, o.name + "_welt")      # builders name piping differently
            welts = [x for sl in parts for x in parts[sl] if x.name.startswith(pre)]
            k = kind if kind != "auto" else ("box" if welts else "pillow")
            st = max(step, max(w, d) / 110)               # keep long mattresses to a sane vertex count
            if k == "pillow":
                sk, ring = _pillow_mesh(o.name + "_cl", w, d, st); rings = [ring]
                _solve(sk, frames, pressure or 1.4, shrink, bend if bend is not None else 0.02, tension or 25.0, False)
            else:
                r = min(0.03, h * 0.3)
                sk, top, bot = _box_mesh(o.name + "_cl", w, d, h, st, r); rings = [top, bot]
                _solve(sk, frames, pressure or 0.6, shrink, bend if bend is not None else 0.3, tension or 30.0, True)
            _relax(sk)
            co = _place(sk, c, R, (w, d), h)
            for p in sk.data.polygons: p.use_smooth = True
            new = [sk]
            if welts or k == "box":
                new += [_piping(f"{o.name}_pipe{i}", co, rg, welt_r) for i, rg in enumerate(rings)] if welts else []
            for x in [o] + welts:
                for sl in parts:
                    if x in parts[sl]: parts[sl].remove(x)
                bpy.data.objects.remove(x)
            parts[slot] += new
            log.append(f"{nm}: {k} {w:.2f}x{d:.2f}x{h:.2f}, {len(sk.data.vertices)} verts, piping {len(new) - 1}")
    return log


def folded_throw(W=0.50, D=0.34, n=4, t=0.022, fabric_t=0.004,  # fabric_t sets the layer loft; the rendered sheet is 1.6 mm (< 2 mm contact gap)
                 step=0.009, frames=40, fringe=True, seed=4):
    """Folded throw as real cloth: one continuous sheet laid in an accordion of n layers
    (round folds at alternating ends), dropped under gravity onto the floor with
    self-collision, so the layers settle, the fold edges sag and the top creases.
    Then given fabric thickness. Fringe on the front edge of the bottom layer."""
    P = {"fabric": [], "rope": []}
    rng = np.random.default_rng(seed)
    gap = t - fabric_t                                   # layer spacing (loft of the fabric)
    # centre-line of the zigzag in the XZ plane
    pts = []
    for k in range(n):
        z = 0.006 + k * gap
        xs = np.arange(-W / 2 + gap / 2, W / 2 - gap / 2 + 1e-9, step)
        if k % 2: xs = xs[::-1]
        pts += [(x, z) for x in xs]
        if k < n - 1:                                    # half-round fold to the next layer
            xe = W / 2 - gap / 2 if k % 2 == 0 else -W / 2 + gap / 2
            sgn = 1 if k % 2 == 0 else -1
            for a in np.linspace(-math.pi / 2, math.pi / 2, 7)[1:-1]:
                pts.append((xe + sgn * gap / 2 * math.cos(a), z + gap / 2 + gap / 2 * math.sin(a)))
    ys = np.arange(-D / 2, D / 2 + 1e-9, step)
    nu, nv = len(pts), len(ys)
    verts = [(p[0], y, p[1]) for p in pts for y in ys]
    faces = [(i * nv + j, i * nv + j + 1, (i + 1) * nv + j + 1, (i + 1) * nv + j) for i in range(nu - 1) for j in range(nv - 1)]
    o = _mesh("throw", verts, faces)
    # floor
    bpy.ops.mesh.primitive_plane_add(size=3.0, location=(0, 0, 0.0)); fl = bpy.context.active_object
    fl.modifiers.new("col", "COLLISION"); fl.collision.thickness_outer = 0.001
    sc = bpy.context.scene
    cl = o.modifiers.new("cloth", "CLOTH"); s = cl.settings
    s.quality = 15; s.mass = 0.3; s.air_damping = 5.0
    s.tension_stiffness = s.compression_stiffness = 20.0; s.shear_stiffness = 5.0; s.bending_stiffness = 0.4
    c = cl.collision_settings; c.use_collision = True; c.distance_min = 0.002
    c.use_self_collision = True; c.self_distance_min = 0.002; c.self_friction = 5.0; c.collision_quality = 5
    cl.point_cache.frame_start = 1; cl.point_cache.frame_end = frames
    for f in range(1, frames + 1): sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old); sc.frame_set(1)
    bpy.data.objects.remove(fl)
    _relax(o)
    so = o.modifiers.new("sol", "SOLIDIFY"); so.thickness = 0.0016; so.offset = 0; so.use_even_offset = True   # < contact gap
    pc.apply_mods(o); pc.clean(o)
    co = _co(o); co[:, 2] -= co[:, 2].min(); o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    for p in o.data.polygons: p.use_smooth = True
    P["fabric"].append(o)
    if fringe:                                           # knotted into the settled bottom layer's front edge
        bot = co[co[:, 2] < 0.012]
        x0, x1 = bot[:, 0].min() + 0.012, bot[:, 0].max() - 0.012
        for k in range(30):
            x = x0 + k * (x1 - x0) / 29
            near = bot[np.abs(bot[:, 0] - x) < 0.01]
            ye = near[:, 1].min() if len(near) else bot[:, 1].min()
            z = fabric_t / 2
            P["rope"].append(pc.tube(f"fr{k}", [(x, ye + 0.006, z), (x, ye - 0.02, 0.003),
                                               (x + 0.004 * math.sin(k * 1.7), ye - 0.048, 0.0025)], [0.0018, 0.0016, 0.0014], 6))
    return P
