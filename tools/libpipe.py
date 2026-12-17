"""Shared helpers for the asset pipeline (run inside Blender's Python, `import bpy`).

Conventions enforced here (see docs/CONVENTIONS.md):
  * metres, Z up, front faces -Y, origin = centre of footprint on the floor
  * one mesh object per item, named <CODE>; no parents, no empties, identity transform
  * material names are "<CODE>__<slot>"; slot names come from SLOTS
  * UV0 = source/authoring UVs (textures as delivered); UV1 "uv_world" = box projection
    in metres (1 UV unit = 1 m) so any library material can be applied at true scale
"""
import bpy, bmesh, math, os, re
import numpy as np
from mathutils import Vector, Matrix
from bpy_extras import mesh_utils

SLOTS = ["fabric", "cushion", "leather", "frame", "legs", "top", "body", "door", "drawer",
         "base", "metal", "glass", "marble", "stone", "wood", "panel", "handle", "bin",
         "shade", "bulb", "rattan", "fill", "foliage", "pot", "soil", "bedding",
         "ceramic", "art", "mirror", "candle", "front", "threshold", "cane", "rope"]
SLOT_RE = re.compile(r"^(?P<code>[A-Z0-9\-]+)__(?P<slot>[a-z_]+)$")


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def import_gltf(path):
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.context.scene.objects]


def join_to_single(code):
    """Delete empties, clear parents keeping transforms, join all meshes into one object."""
    sc = bpy.context.scene
    for o in list(sc.objects):
        if o.type == "MESH":
            mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
    for o in list(sc.objects):
        if o.type != "MESH":
            bpy.data.objects.remove(o, do_unlink=True)
    meshes = [o for o in sc.objects if o.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for o in meshes: o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    if len(meshes) > 1: bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = code; ob.data.name = code
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return ob


def bbox(ob):
    v = np.empty(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get("co", v)
    v = v.reshape(-1, 3)
    return v.min(0), v.max(0)


def normalise(ob, rot_z_deg=0.0):
    """Rotate about Z, then put origin at footprint centre on the floor; apply."""
    if rot_z_deg:
        ob.data.transform(Matrix.Rotation(math.radians(rot_z_deg), 4, "Z"))
    mn, mx = bbox(ob)
    off = Vector((-(mn[0] + mx[0]) / 2, -(mn[1] + mx[1]) / 2, -mn[2]))
    ob.data.transform(Matrix.Translation(off))
    ob.matrix_world = Matrix.Identity(4)
    ob.data.update()
    mn, mx = bbox(ob)
    return [round(float(x), 4) for x in (mx - mn)]


# ---------------------------------------------------------------- segmentation
def _img_array(img):
    w, h = img.size
    a = np.empty(w * h * 4, dtype=np.float32); img.pixels.foreach_get(a)
    return a.reshape(h, w, 4)


def _find_tex(mat, socket_name):
    """Image feeding a Principled BSDF input (through any chain of nodes)."""
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    stack = [l.from_node for l in bsdf.inputs[socket_name].links]
    while stack:
        n = stack.pop()
        if n.type == "TEX_IMAGE": return n.image
        for i in n.inputs:
            stack += [l.from_node for l in i.links]
    return None


def face_features(ob):
    """Per-face [r,g,b, roughness, metallic] sampled from the face's material textures."""
    me = ob.data
    uv = np.empty(len(me.loops) * 2); me.uv_layers[0].data.foreach_get("uv", uv); uv = uv.reshape(-1, 2)
    ls = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("loop_start", ls)
    lt = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("loop_total", lt)
    mi = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("material_index", mi)
    idx = np.repeat(np.arange(len(ls)), lt)
    fuv = np.zeros((len(ls), 2)); np.add.at(fuv, idx, uv); fuv /= lt[:, None]
    feats = np.zeros((len(ls), 5))
    for m_i, slot in enumerate(ob.material_slots):
        sel = mi == m_i
        if not sel.any() or slot.material is None: continue
        col = _find_tex(slot.material, "Base Color")
        rough = _find_tex(slot.material, "Roughness")
        u = np.mod(fuv[sel, 0], 1.0); v = np.mod(fuv[sel, 1], 1.0)
        if col is not None:
            a = _img_array(col); h, w = a.shape[:2]
            feats[sel, :3] = a[(v * (h - 1)).astype(int), (u * (w - 1)).astype(int), :3]
        if rough is not None:
            a = _img_array(rough); h, w = a.shape[:2]
            px = a[(v * (h - 1)).astype(int), (u * (w - 1)).astype(int)]
            feats[sel, 3] = px[:, 1]; feats[sel, 4] = px[:, 2]  # glTF ORM: G=rough, B=metal
    return feats


def island_ids(ob):
    isl = mesh_utils.mesh_linked_uv_islands(ob.data)
    ids = np.zeros(len(ob.data.polygons), dtype=np.int64)
    for k, faces in enumerate(isl): ids[faces] = k
    return ids, len(isl)


def face_areas(ob):
    a = np.empty(len(ob.data.polygons)); ob.data.polygons.foreach_get("area", a); return a


def kmeans(x, k, w=None, iters=50, seed=0):
    rng = np.random.default_rng(seed)
    c = x[rng.choice(len(x), k, replace=False)]
    for _ in range(iters):
        lab = np.argmin(((x[:, None, :] - c[None]) ** 2).sum(-1), 1)
        for j in range(k):
            s = lab == j
            if s.any(): c[j] = np.average(x[s], axis=0, weights=None if w is None else w[s])
    return lab, c


def cluster_islands(ob, k, weights=(1, 1, 1, 0.6, 1.5), use_islands=True):
    """Cluster UV islands (or faces) by sampled material features; returns face labels
    sorted so label 0 = darkest cluster."""
    f = face_features(ob) * np.array(weights)
    ar = face_areas(ob)
    if use_islands:
        ids, n = island_ids(ob)
        isf = np.zeros((n, f.shape[1])); isa = np.zeros(n)
        np.add.at(isf, ids, f * ar[:, None]); np.add.at(isa, ids, ar)
        isf /= np.maximum(isa, 1e-12)[:, None]
        lab, c = kmeans(isf, k, w=isa)
        flab = lab[ids]
    else:
        flab, c = kmeans(f, k, w=ar)
    order = np.argsort(c[:, :3].sum(1))
    remap = np.empty(k, dtype=np.int64); remap[order] = np.arange(k)
    return remap[flab]


def assign_slots(ob, code, face_slot_names, src_material_for_face=None):
    """face_slot_names: list/array of slot name per face. Each slot gets a copy of the
    face's source material (same textures), renamed <CODE>__<slot>."""
    me = ob.data
    mi = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("material_index", mi)
    src = [s.material for s in ob.material_slots]
    names = sorted(set(face_slot_names), key=lambda s: SLOTS.index(s))
    new_mats = {}
    for s in names:
        assert s in SLOTS, s
        # source material = the most common source material on faces of this slot
        faces = np.array([n == s for n in face_slot_names])
        m_src = src[np.bincount(mi[faces]).argmax()]
        m = m_src.copy(); m.name = f"{code}__{s}"
        new_mats[s] = m
    me.materials.clear()
    for s in names: me.materials.append(new_mats[s])
    new_idx = np.array([names.index(n) for n in face_slot_names], dtype=np.int64)
    me.polygons.foreach_set("material_index", new_idx)
    me.update()
    for m in src:
        if m and m.users == 0: bpy.data.materials.remove(m)
    return names


# ---------------------------------------------------------------- world-scale UVs
def add_world_uv(ob, name="uv_world", vertical_grain=False):
    """Box projection in metres -> second UV map. Enables any tiling library material
    at true scale via the material's repeat size (KHR_texture_transform / Mapping).
    vertical_grain: on side faces map U to height (wood grain runs vertically, e.g. legs)."""
    me = ob.data
    if name in me.uv_layers: me.uv_layers.remove(me.uv_layers[name])
    uvl = me.uv_layers.new(name=name)
    n = np.empty(len(me.polygons) * 3); me.polygons.foreach_get("normal", n); n = n.reshape(-1, 3)
    lt = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("loop_total", lt)
    lv = np.empty(len(me.loops), dtype=np.int64); me.loops.foreach_get("vertex_index", lv)
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    ax = np.repeat(np.abs(n).argmax(1), lt)
    p = co[lv]
    sx, sy = ([2, 0], [2, 1]) if vertical_grain else ([0, 2], [1, 2])
    uv = np.where(ax[:, None] == 2, p[:, [0, 1]], np.where(ax[:, None] == 1, p[:, sx], p[:, sy]))
    uvl.data.foreach_set("uv", uv.ravel())
    me.uv_layers.active_index = 0
    for i, l in enumerate(me.uv_layers): l.active_render = (i == 0)


# ---------------------------------------------------------------- textures
def localise_textures(code, tex_dir, res_tag):
    """Save every image used by the item into tex_dir as <CODE>_<slot-or-name>_<map>_<res>.<ext>
    and point the images there (relative paths are set when the .blend is saved)."""
    os.makedirs(tex_dir, exist_ok=True)
    done = {}
    for img in bpy.data.images:
        if img.type != "IMAGE" or not img.has_data and not img.filepath: continue
        if img.users == 0: continue
        src = bpy.path.abspath(img.filepath) if img.filepath else None
        base = os.path.splitext(os.path.basename(src or img.name))[0]
        base = re.sub(r"_(1k|2k|4k|8k|1K|2K|4K|8K)(-JPG)?", "", base)
        ext = ".png" if (src or "").lower().endswith(".png") else ".jpg"
        fn = f"{code}_{base}_{res_tag}{ext}".replace(" ", "_")
        out = os.path.join(tex_dir, fn)
        if out in done: continue
        img.filepath_raw = out
        img.file_format = "PNG" if ext == ".png" else "JPEG"
        if src and os.path.exists(src) and os.path.abspath(src) != os.path.abspath(out):
            import shutil; shutil.copyfile(src, out)
        else:
            img.save()
        img.filepath = out; img.reload()
        done[out] = img
    return sorted(os.path.basename(p) for p in done)


# ---------------------------------------------------------------- materials
def pbr_material(name, maps, repeat_m=None, uv="uv_world", tint=None, alpha_clip=None):
    """Build a glTF-exportable Principled material from texture maps dict:
    {'color','normal','rough','metal','ao','alpha'} -> file paths. repeat_m: real-world
    size of one texture tile (m); applied via a Mapping node -> KHR_texture_transform."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N["Principled BSDF"]
    uvn = N.new("ShaderNodeUVMap"); uvn.uv_map = uv
    src = uvn.outputs["UV"]
    if repeat_m:
        mp = N.new("ShaderNodeMapping"); mp.vector_type = "POINT"
        rx, ry = (repeat_m, repeat_m) if not isinstance(repeat_m, (list, tuple)) else repeat_m
        mp.inputs["Scale"].default_value = (1.0 / rx, 1.0 / ry, 1)
        L.new(uvn.outputs["UV"], mp.inputs["Vector"]); src = mp.outputs["Vector"]

    def tex(path, non_color):
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path, check_existing=True)
        if non_color: t.image.colorspace_settings.name = "Non-Color"
        L.new(src, t.inputs["Vector"]); return t
    if "color" in maps:
        t = tex(maps["color"], False)
        if tint:
            mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
            mix.inputs["Factor"].default_value = 1.0
            L.new(t.outputs["Color"], mix.inputs[6]); mix.inputs[7].default_value = (*tint, 1)
            L.new(mix.outputs[2], b.inputs["Base Color"])
        else:
            L.new(t.outputs["Color"], b.inputs["Base Color"])
    if "rough" in maps:
        t = tex(maps["rough"], True); L.new(t.outputs["Color"], b.inputs["Roughness"])
    if "metal" in maps:
        t = tex(maps["metal"], True); L.new(t.outputs["Color"], b.inputs["Metallic"])
    if "normal" in maps:
        t = tex(maps["normal"], True); nm = N.new("ShaderNodeNormalMap"); nm.uv_map = uv
        L.new(t.outputs["Color"], nm.inputs["Color"]); L.new(nm.outputs["Normal"], b.inputs["Normal"])
    if alpha_clip and "alpha" in maps:     # open weaves (cane webbing): glTF alphaMode MASK
        t = tex(maps["alpha"], True); gt = N.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"
        gt.inputs[1].default_value = float(alpha_clip)
        L.new(t.outputs["Color"], gt.inputs[0]); L.new(gt.outputs[0], b.inputs["Alpha"])
    return m


def acg_maps(root):
    """Map files of an extracted ambientCG folder."""
    out = {}
    for f in os.listdir(root):
        p = os.path.join(root, f)
        if f.endswith("_Color.jpg"): out["color"] = p
        elif f.endswith("_NormalGL.jpg"): out["normal"] = p
        elif f.endswith("_Roughness.jpg"): out["rough"] = p
        elif f.endswith("_Metalness.jpg"): out["metal"] = p
        elif f.endswith("_Opacity.jpg"): out["alpha"] = p
    return out


# ---------------------------------------------------------------- export
def export_glb(path, ob, image_format="AUTO", jpeg_quality=90):
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True,
                              export_apply=True, export_yup=True, export_texcoords=True,
                              export_normals=True, export_materials="EXPORT",
                              export_image_format=image_format,
                              export_jpeg_quality=jpeg_quality, export_extras=True,
                              export_animations=False, export_cameras=False, export_lights=False)


def seat_height(ob, dims):
    """Uncompressed seat height: median top-surface height over a grid across the seat
    (x in +-30 % of width, avoiding the centre seam; y 20-45 % of depth from the front)."""
    from mathutils import Vector as V
    W, D = dims[0], dims[1]
    hs = []
    for x in np.linspace(-0.3 * W, 0.3 * W, 6):
        for f in (0.2, 0.3, 0.4, 0.45):
            ok, loc, *_ = ob.ray_cast(V((float(x), -D / 2 + D * f, 5.0)), V((0, 0, -1)))
            if ok: hs.append(loc.z)
    return round(float(np.median(hs)), 3) if hs else None


def recompress_glb_images(path, quality=88):
    """Re-encode every embedded JPEG/PNG image of a .glb as JPEG at `quality` (same pixel size)
    and rewrite the binary chunk. Used only when a full GLB exceeds the storage file limit:
    Blender passes source JPEGs through unchanged, so its own quality setting does not apply."""
    import struct, io, json as _j
    from PIL import Image
    b = open(path, "rb").read()
    jl = struct.unpack_from("<I", b, 12)[0]; g = _j.loads(b[20:20 + jl])
    bo = 20 + jl; bl = struct.unpack_from("<I", b, bo)[0]; binb = b[bo + 8:bo + 8 + bl]
    img_views = {im["bufferView"]: i for i, im in enumerate(g.get("images", [])) if "bufferView" in im}
    out = bytearray(); views = g["bufferViews"]
    for vi, v in enumerate(views):
        data = binb[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]
        if vi in img_views:
            im = Image.open(io.BytesIO(data)); buf = io.BytesIO()
            im.convert("RGB").save(buf, "JPEG", quality=quality, optimize=True); data = buf.getvalue()
            g["images"][img_views[vi]]["mimeType"] = "image/jpeg"
        while len(out) % 4: out.append(0)
        v["byteOffset"] = len(out); v["byteLength"] = len(data); out += data
    while len(out) % 4: out.append(0)
    g["buffers"][0]["byteLength"] = len(out)
    js = _j.dumps(g, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    total = 12 + 8 + len(js) + 8 + len(out)
    with open(path, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total)); f.write(struct.pack("<II", len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II", len(out), 0x004E4942)); f.write(out)
