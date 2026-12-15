"""Cloth-simulated textiles. The panel starts as an irregular ripple-fold sheet pinned
along its heading tape; Blender's cloth solver lets it hang under gravity so folds
fan out, some collapse and the hem rolls unevenly, as a real hung curtain does.
The final simulated frame is baked into plain mesh. Returns {slot: [objects]}."""
import bpy, math
import numpy as np
import proc_common as pc


def _fold_phase(xs, W, wave, rng, jitter):
    """Phase that advances 2*pi per fold, with fold widths varying by +-jitter."""
    n = int(math.ceil(W / wave)) + 2
    widths = wave * (1 + rng.uniform(-jitter, jitter, n))
    edges = np.concatenate([[0], np.cumsum(widths)])
    edges *= (W / edges[int(round(W / wave))])           # whole number of folds across W
    return 2 * math.pi * np.interp(xs + W / 2, edges, np.arange(len(edges)))


def _sim_bake(o, frames, setup):
    sc = bpy.context.scene
    cl = o.modifiers.new("cloth", "CLOTH"); setup(cl.settings, cl.collision_settings)
    cl.point_cache.frame_start = 1; cl.point_cache.frame_end = frames
    for f in range(1, frames + 1): sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old)
    sc.frame_set(1)


def curtain(W=1.40, H=2.60, wave=0.20, depth=0.12, seed=5, nx=130, nz=110, frames=40,
            thickness=0.0025, hem_clear=0.006):
    """Ripple-fold linen panel, finished width W, drop H (top of tape at z=H)."""
    P = {"fabric": []}
    rng = np.random.default_rng(seed)
    # fabric is ~2x the finished width (100% fullness): lay it out along the folds
    xs = np.linspace(-W / 2, W / 2, nx); zs = np.linspace(hem_clear, H, nz)
    X, Z = np.meshgrid(xs, zs)
    t = (H - Z) / H                                        # 0 at tape, 1 at hem
    ph = _fold_phase(xs, W, wave, rng, 0.28)[None, :] + 0 * Z
    amp = depth / 2 * (1 + 0.35 * rng.standard_normal(int(W / wave) + 3)[np.floor(ph / (2 * math.pi)).astype(int)] * t)
    # low-frequency disturbance so the solver has something to settle out of
    Y = amp * np.sin(ph) + 0.03 * t ** 2 * np.sin(1.7 * X + rng.uniform(0, 6)) * np.sin(2.1 * Z + rng.uniform(0, 6))
    verts = np.dstack([X, Y, Z]).reshape(-1, 3)
    faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)
             for j in range(nz - 1) for i in range(nx - 1)]
    me = bpy.data.meshes.new("curtain"); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    o = pc.link("curtain", me)
    vg = o.vertex_groups.new(name="pin")
    vg.add([(nz - 1) * nx + i for i in range(nx)], 1.0, "REPLACE")
    vg.add([(nz - 2) * nx + i for i in range(nx)], 1.0, "REPLACE")

    def setup(s, c):
        s.quality = 10; s.mass = 0.12; s.air_damping = 2.0
        s.tension_stiffness = 80; s.compression_stiffness = 80; s.shear_stiffness = 30
        s.bending_stiffness = 8.0; s.bending_damping = 2.0
        s.vertex_group_mass = "pin"; s.pin_stiffness = 1.0
        c.use_collision = False; c.use_self_collision = False  # self-collision at this density buckles the linen into crepe
        c.self_distance_min = 0.006; c.self_friction = 5
    _sim_bake(o, frames, setup)

    # the solver leaves face-scale jitter that folds neighbouring faces over each other once
    # the sheet is given thickness: relax it (fold shapes are ~10x larger than this smoothing)
    sm = o.modifiers.new("relax", "SMOOTH"); sm.factor = 0.5; sm.iterations = 6
    tr = o.modifiers.new("tri", "TRIANGULATE")      # sheared quads are no longer planar
    pc.apply_mods(o)
    co = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", co); co = co.reshape(nz, nx, 3)
    so = o.modifiers.new("sol", "SOLIDIFY"); so.thickness = thickness; so.offset = 0; so.use_even_offset = True
    pc.apply_mods(o); pc.clean(o)
    for p in o.data.polygons: p.use_smooth = True
    P["fabric"].append(o)
    # weighted hem (rolled band) and heading tape, traced on the settled cloth
    hem = co[1]; hem[:, 2] = np.maximum(hem[:, 2], 0.012)
    P["fabric"].append(pc.tube("hem", [tuple(p) for p in hem], [0.006] * nx, 8))
    head = co[-3].copy(); head[:, 2] = H - 0.04
    P["fabric"].append(pc.tube("header", [tuple(p) for p in head], [0.004] * nx, 8))
    return P
