"""Shared geometry helpers for procedural items. Metres, Z up, front -Y.
Every builder returns {slot: [objects]}; build_item.py assigns materials, joins, normalises."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector, Matrix
from shapely.geometry import Polygon, MultiPolygon, Point, box as sbox, LineString
from shapely.ops import unary_union
from shapely import affinity


# ---------------------------------------------------------------- object basics
def link(name, me):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o


def select(o):
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o


def apply_mods(o):
    select(o)
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)


def apply_tf(o):
    select(o); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)


def place(o, loc=(0, 0, 0), rot=(0, 0, 0)):
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; apply_tf(o); return o


def clean(o, merge=1e-5, recalc=True):
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=merge)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges[:])
    if recalc: bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(o.data); bm.free(); o.data.update()
    return o


def smooth(o, angle=40):
    """Smooth shading with sharp edges above `angle` (exported as split normals)."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    for f in bm.faces: f.smooth = True
    for e in bm.edges:
        if len(e.link_faces) != 2 or e.calc_face_angle(0) > math.radians(angle): e.smooth = False
    bm.to_mesh(o.data); bm.free(); return o


def box(name, size, loc, bevel=0.002, segs=2):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        m = o.modifiers.new("bev", "BEVEL"); m.width = bevel; m.segments = segs; m.limit_method = "NONE"
        apply_mods(o)
        tri_nonplanar(o)
    return smooth(o)


def tri_nonplanar(o, tol=1e-7):
    """Split the non-planar quads a bevel leaves at box corners into triangles: same shape, but each
    face is flat, so its normal is exact (QA ray tests otherwise read them as inward-facing)."""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data)
    bad = [f for f in bm.faces if len(f.verts) > 3 and max(abs(f.normal.dot(v.co - f.calc_center_median())) for v in f.verts) > tol]
    if bad:
        bmesh.ops.triangulate(bm, faces=bad); bm.to_mesh(o.data); o.data.update()
    bm.free()
    return o


def cyl(name, r, h, loc, verts=48, bevel=0.0015):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=(loc[0], loc[1], loc[2] + h / 2))
    o = bpy.context.active_object; o.name = name
    if bevel:
        m = o.modifiers.new("bev", "BEVEL"); m.width = bevel; m.segments = 2; m.limit_method = "ANGLE"
        apply_mods(o)
    return smooth(o)


def sphere(name, r, loc, seg=24, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.active_object; o.name = name; o.scale = scale; apply_tf(o)
    for p in o.data.polygons: p.use_smooth = True
    return o


def lathe(name, prof, segs=64, rot_deg=0.0, smooth_angle=50):
    """Revolve profile [(r, z), ...] about Z. A profile that starts and ends on the axis
    (r = 0) gives a closed solid; profiles may run up the outside and back down the inside
    (vessels). Face normals follow the profile direction (outside when going up)."""
    verts, faces, rings = [], [], []
    for r, z in prof:
        if r < 1e-7:
            rings.append([len(verts)]); verts.append((0.0, 0.0, z))
        else:
            ids = []
            for k in range(segs):
                a = 2 * math.pi * k / segs + math.radians(rot_deg)
                ids.append(len(verts)); verts.append((r * math.cos(a), r * math.sin(a), z))
            rings.append(ids)
    for A, B in zip(rings[:-1], rings[1:]):
        if len(A) == 1 and len(B) == 1: continue
        for k in range(segs):
            k1 = (k + 1) % segs
            if len(A) == 1: faces.append((B[k1], B[k], A[0]))
            elif len(B) == 1: faces.append((A[k], A[k1], B[0]))
            else: faces.append((A[k], A[k1], B[k1], B[k]))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = link(name, me)
    closed = len(rings[0]) == 1 and len(rings[-1]) == 1 or (prof[0] == prof[-1])
    clean(o, recalc=closed)
    return smooth(o, smooth_angle)


def tube(name, pts, radii, ring=16, cap=True):
    """Swept circular tube along polyline pts (N x 3) with per-point radius."""
    pts = [Vector(p) for p in pts]; n = len(pts)
    tang = [(pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(n)]
    ref = Vector((0, 0, 1)) if abs(tang[0].z) < 0.9 else Vector((1, 0, 0))
    nrm = tang[0].cross(ref).normalized()
    verts, faces = [], []
    for i in range(n):
        if i:
            nrm = (nrm - tang[i] * nrm.dot(tang[i])).normalized()     # parallel transport
        bin_ = tang[i].cross(nrm)
        for k in range(ring):
            a = 2 * math.pi * k / ring
            verts.append(tuple(pts[i] + (nrm * math.cos(a) + bin_ * math.sin(a)) * radii[i]))
    for i in range(n - 1):
        for k in range(ring):
            k1 = (k + 1) % ring
            faces.append((i * ring + k, i * ring + k1, (i + 1) * ring + k1, (i + 1) * ring + k))
    if cap:
        faces.append(tuple(range(ring))[::-1]); faces.append(tuple((n - 1) * ring + k for k in range(ring)))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = link(name, me); clean(o)
    for p in o.data.polygons: p.use_smooth = True
    return o


# ---------------------------------------------------------------- 2D shapes -> solids
def extrude(name, geom, depth, plane="XZ", offset=0.0, bevel=0.0):
    """Extrude a shapely (Multi)Polygon (holes allowed) by `depth`, centred on the plane.
    plane 'XY': shape (u,v)->(x,y), depth along z.  'XZ': (u,v)->(x,z), depth along y
    (faces front/back).  'YZ': (u,v)->(y,z), depth along x.  offset moves along the depth axis."""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    cu.extrude = depth / 2 - bevel
    if bevel: cu.bevel_depth = bevel; cu.bevel_resolution = 0; cu.offset = -bevel
    polys = list(geom.geoms) if hasattr(geom, "geoms") else [geom]
    for p in polys:
        for ring_ in [p.exterior, *p.interiors]:
            c = list(ring_.coords)[:-1]
            sp = cu.splines.new("POLY"); sp.points.add(len(c) - 1)
            for i, (x, y) in enumerate(c): sp.points[i].co = (x, y, 0, 1)
            sp.use_cyclic_u = True
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    select(o); bpy.ops.object.convert(target="MESH")
    o = bpy.context.active_object
    if plane == "XZ": place(o, (0, offset, 0), (90, 0, 0))
    elif plane == "YZ": place(o, (offset, 0, 0), (90, 0, 90))
    else: place(o, (0, 0, offset))
    clean(o)
    return smooth(o, 30)


def arch(x0, x1, y_spring, round_top=True):
    """Round-headed arch: rectangle x0..x1 from y=0 to y_spring, semicircle above."""
    r = (x1 - x0) / 2; c = (x0 + x1) / 2
    shape = sbox(x0, -1e-4, x1, y_spring)
    if round_top: shape = shape.union(Point(c, y_spring).buffer(r, quad_segs=16))
    return shape


def star8(cx, cy, a):
    s = sbox(cx - a, cy - a, cx + a, cy + a)
    return s.union(affinity.rotate(s, 45, origin=(cx, cy)))


def lattice_holes(region, cell, bar, x0=0.0, y0=0.0):
    """Holes of a CNC 'mashrabiya' lattice: 8-point stars on a square grid, touching tip to
    tip; the solid bars follow every star outline (width `bar`). Returns MultiPolygon of
    holes clipped to `region`. Grid is anchored at (x0, y0)."""
    minx, miny, maxx, maxy = region.bounds
    a = cell / (2 * math.sqrt(2))                    # star tips touch the cell edges
    lines = []
    i0, i1 = math.floor((minx - x0) / cell) - 1, math.ceil((maxx - x0) / cell) + 1
    j0, j1 = math.floor((miny - y0) / cell) - 1, math.ceil((maxy - y0) / cell) + 1
    for i in range(i0, i1 + 1):
        for j in range(j0, j1 + 1):
            st = star8(x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell, a)
            lines.append(st.exterior)
    net = unary_union([l.buffer(bar / 2, cap_style=2, join_style=2, mitre_limit=3) for l in lines])
    net = net.union(region.exterior.buffer(bar / 2, join_style=2))
    holes = region.difference(net)
    keep = [g for g in (holes.geoms if hasattr(holes, "geoms") else [holes]) if g.area > (bar * 1.2) ** 2]
    return MultiPolygon([g.simplify(1e-4) for g in keep])


def lattice_panel(name, w, h, t, cell, bar, frame, inner=None, plane="XZ", offset=0.0):
    """Rectangular panel w x h (u = -w/2..w/2, v = 0..h) with a framed lattice opening.
    inner: optional shapely opening (defaults to the rectangle inset by `frame`)."""
    outer = sbox(-w / 2, 0, w / 2, h)
    if inner is None: inner = sbox(-w / 2 + frame, frame, w / 2 - frame, h - frame)
    holes = lattice_holes(inner, cell, bar, x0=0.0, y0=frame)
    return extrude(name, outer.difference(holes), t, plane, offset)


# ---------------------------------------------------------------- upholstery
def soft_box(name, size, loc, bevel=0.025, cuts=6, crown=0.015, side=0.006, welts=True, welt_r=0.0045):
    """Box cushion: bevelled, subdivided, crowned panels, optional welt piping on both seams.
    Returns (cushion, [welts])."""
    from sofa_straight import _box, _apply_all, _remesh_quads, _bulge, _welt
    c = _box(name, size, loc, bevel, 3); _apply_all(c); _remesh_quads(c, cuts)
    ws = []
    if welts:
        zs = [v.co.z for v in c.data.vertices]; zt, zb = max(zs), min(zs)
        for zl in (zt - bevel * 0.28, zb + bevel * 0.28):
            ws.append(_welt(f"{name}_welt{zl:.3f}", c, zl, radius=welt_r))
    _bulge(c, crown=crown, side=side)
    for p in c.data.polygons: p.use_smooth = True
    for w in ws:
        for p in w.data.polygons: p.use_smooth = True
    return c, ws
