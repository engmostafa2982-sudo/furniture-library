"""Realism helpers for solid-wood parts.

part_uv(o, seed): real furniture is cut from separate boards, so grain runs along each part's
own length and no two parts show the same stretch of the texture. The UV is a box projection
in the part's own principal axes (U along its longest axis), with a random offset per part.
part_tint(o, rng): boards from one batch of timber still differ slightly in tone; each part gets
a 'part_tint' colour attribute (about +-5 % value, +-2 % warmth) that the material multiplies in."""
import numpy as np


def _axes(co):
    c = co.mean(0); u, s, vt = np.linalg.svd(co - c, full_matrices=False)
    return c, vt                                             # rows: longest, middle, shortest axis


def part_uv(o, rng, names=("UVMap", "uv_world")):
    me = o.data
    n = len(me.vertices); co = np.empty(n * 3); me.vertices.foreach_get("co", co); co = co.reshape(n, 3)
    c, ax = _axes(co)
    q = (co - c) @ ax.T                                      # coordinates in the part's own axes
    pn = np.empty(len(me.polygons) * 3); me.polygons.foreach_get("normal", pn); pn = pn.reshape(-1, 3) @ ax.T
    lt = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("loop_total", lt)
    lv = np.empty(len(me.loops), dtype=np.int64); me.loops.foreach_get("vertex_index", lv)
    dom = np.repeat(np.abs(pn).argmax(1), lt); p = q[lv]
    # faces whose normal is along the long axis are end grain: map them across (1, 2);
    # all other faces run the grain (U) along the long axis
    uv = np.where(dom[:, None] == 0, p[:, [1, 2]], np.where(dom[:, None] == 1, p[:, [0, 2]], p[:, [0, 1]]))
    uv = uv + rng.uniform(0, 3.0, 2)                          # each part from a different stretch of board
    for nm in names:
        if nm in me.uv_layers: me.uv_layers.remove(me.uv_layers[nm])
        l = me.uv_layers.new(name=nm); l.data.foreach_set("uv", uv.ravel())
    me.uv_layers.active_index = 0
    for i, l in enumerate(me.uv_layers): l.active_render = (i == 0)


def part_tint(o, rng):
    v = 1.0 + rng.uniform(-0.05, 0.05); w = rng.uniform(-0.02, 0.02)
    col = (v * (1 + w), v, v * (1 - w), 1.0)
    a = o.data.color_attributes.new("part_tint", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", list(col) * len(o.data.vertices))


def sit_dent(parts, slot="cushion", prefix="seat", depth=0.012, seed=3):
    """Seat cushions settle where people sit: a soft dip off-centre on the top panel, a little
    different on each cushion. The cushion's own piping moves with it."""
    rng = np.random.default_rng(seed); log = []
    objs = parts.get(slot, [])
    for o in [x for x in objs if x.name.startswith(prefix) and "pipe" not in x.name]:
        base = o.name.split("_")[0]
        group = [o] + [x for x in objs if x is not o and x.name.startswith(base) and "pipe" in x.name]
        co = np.array([v.co[:] for v in o.data.vertices]) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]
        mn, mx = co.min(0), co.max(0); c = (mn + mx) / 2; sx, sy = (mx - mn)[:2]
        cx = c[0] + rng.uniform(-0.08, 0.08) * sx; cy = c[1] + rng.uniform(-0.05, 0.10) * sy
        dd = depth * rng.uniform(0.6, 1.3)
        for g in group:
            M = np.array(g.matrix_world); n = len(g.data.vertices)
            p = np.empty(n * 3); g.data.vertices.foreach_get("co", p); p = p.reshape(n, 3)
            w = p @ M[:3, :3].T + M[:3, 3]
            t = np.clip(((w[:, 2] - mn[2]) / (mx[2] - mn[2]) - 0.35) / 0.65, 0, 1)
            gs = np.exp(-(((w[:, 0] - cx) / (0.32 * sx)) ** 2 + ((w[:, 1] - cy) / (0.36 * sy)) ** 2))
            w[:, 2] -= dd * gs * t
            loc = (w - M[:3, 3]) @ np.linalg.inv(M[:3, :3]).T
            g.data.vertices.foreach_set("co", loc.ravel()); g.data.update()
        log.append(f"{o.name}: dent {dd * 1000:.0f} mm")
    return log


def tuft(parts, panel="backpanel", buttons="btn", depth=0.012, radius=0.045):
    """Buttoned back: each button pulls the cover in, so the fabric dimples round it and the
    button sits in the hollow. Buttons are re-seated on the (cloth-solved) panel surface."""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    allo = [o for sl in parts for o in parts[sl]]
    pan = next((o for o in allo if o.name.startswith(panel)), None)
    btns = [o for o in allo if o.name.startswith(buttons)]
    if not pan or not btns: return ["tuft: nothing to do"]
    M = np.array(pan.matrix_world); n = len(pan.data.vertices)
    p = np.empty(n * 3); pan.data.vertices.foreach_get("co", p); w = p.reshape(n, 3) @ M[:3, :3].T + M[:3, 3]
    nrm = np.empty(n * 3); pan.data.vertices.foreach_get("normal", nrm); nrm = nrm.reshape(n, 3) @ M[:3, :3].T
    bvh = BVHTree.FromPolygons([tuple(v) for v in w], [tuple(f.vertices) for f in pan.data.polygons])
    disp = np.zeros_like(w); moves = []
    for b in btns:
        bm_ = np.array(b.matrix_world); nb = len(b.data.vertices)
        bp = np.empty(nb * 3); b.data.vertices.foreach_get("co", bp); bc = (bp.reshape(nb, 3) @ bm_[:3, :3].T + bm_[:3, 3]).mean(0)
        q, nq, fi, d = bvh.find_nearest(Vector(bc))
        q = np.array(q); nq = np.array(nq)
        if np.dot(nq, bc - q) < 0: nq = -nq                      # outward, towards the button side
        r = np.linalg.norm(w - q, axis=1)
        disp -= nq[None, :] * depth * np.exp(-(r / radius) ** 2)[:, None]
        moves.append((b, q - nq * depth * 0.55 - bc))              # move the button's centre into the hollow
    w2 = w + disp
    pan.data.vertices.foreach_set("co", ((w2 - M[:3, 3]) @ np.linalg.inv(M[:3, :3]).T).ravel()); pan.data.update()
    for b, dv in moves:
        b.matrix_world.translation = b.matrix_world.translation + Vector(dv)
    return [f"tuft: {len(btns)} buttons, {depth * 1000:.0f} mm"]
