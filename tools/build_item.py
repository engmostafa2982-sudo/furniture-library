"""Build every deliverable for one catalogue item.
Usage: python3 tools/build_item.py <spec.json> <CODE> [--no-thumb]
Writes library/<section>/<TYPE>/<CODE>/:
  <CODE>.blend  <CODE>.glb  <CODE>_web.glb  <CODE>_plan.svg  <CODE>.ifc  <CODE>_thumb.png
  textures/  meta.json
"""
import sys, math, os, json, time, math, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "procedural")]
import bpy, numpy as np
from mathutils import Vector
import libpipe as lp, studio, plan_svg, ifc_export

ROOT = os.path.dirname(HERE)
spec_path, CODE = sys.argv[1], sys.argv[2]
NO_THUMB = "--no-thumb" in sys.argv
batch = json.load(open(spec_path))
S = next(i for i in batch["items"] if i["code"] == CODE)
TYPE = CODE.split("-")[0]
PILOT = os.environ.get("ASSET_OUT_ROOT")          # trial builds go outside the library
OUT = os.path.join(PILOT or os.path.join(ROOT, "library"), S["section"], TYPE, CODE)
TEX = os.path.join(OUT, "textures")
# Codes are unique across the whole library: refuse to overwrite an item that
# another spec file owns (a reused code would silently replace a published item).
import glob as _glob
for _f in ([] if PILOT else _glob.glob(os.path.join(ROOT, "catalogue", "specs", "batch_*.json"))):
    if os.path.abspath(_f) == os.path.abspath(spec_path): continue
    if any(i["code"] == CODE for i in json.load(open(_f))["items"]):
        sys.exit(f"{CODE} already belongs to {os.path.basename(_f)}: choose a new code")
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(TEX)
MATLIB = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))
log = {"code": CODE, "steps": []}
t0 = time.time()


def step(msg): log["steps"].append(f"{time.time()-t0:6.1f}s {msg}"); print(CODE, msg, flush=True)


def lib_material(mcode, slot):
    m = MATLIB[mcode]
    mat = lp.pbr_material(f"{CODE}__{slot}", lp.acg_maps(os.path.join(ROOT, m["src_dir"])),
                          repeat_m=m.get("repeat_xy") or m["repeat_m"], uv="uv_world", alpha_clip=m.get("alpha_clip"))
    b = mat.node_tree.nodes["Principled BSDF"]
    for k, v in m.get("bsdf", {}).items(): b.inputs[k].default_value = v
    return mat


# ------------------------------------------------------------------ geometry + slots
lp.reset()
src = S["source"]
if src["kind"] == "procedural":
    mod_name, _, fn = src["builder"].partition(".")
    mod = __import__(mod_name)
    parts = getattr(mod, fn or "build")(**src["params"])
    if src.get("cloth"):
        import cloth
        for _cfg in (src["cloth"] if isinstance(src["cloth"], list) else [src["cloth"]]):   # one pass per stiffness
            for _l in cloth.apply(parts, **_cfg): step("cloth " + _l)
    if src.get("sit_dent"):
        import realism as _rz
        for _l in _rz.sit_dent(parts, **src["sit_dent"]): step("sit " + _l)
    if src.get("tuft"):
        import realism as _rz
        for _l in _rz.tuft(parts, **src["tuft"]): step(_l)
    vg_slots = set(src.get("vertical_grain", ["legs"]))
    grain_slots = set(src.get("part_grain", []))         # solid wood: grain along each part, board-to-board tone
    if grain_slots:
        import realism, numpy as _np
        _rng = _np.random.default_rng(src.get("seed", 7))
    for slot, objs in parts.items():
        mat = lib_material(S["default_materials"][slot], slot)
        if slot in grain_slots:
            _nt = mat.node_tree; _b = _nt.nodes["Principled BSDF"]
            if _b.inputs["Base Color"].is_linked:
                _at = _nt.nodes.new("ShaderNodeAttribute"); _at.attribute_name = "part_tint"
                _mx = _nt.nodes.new("ShaderNodeMix"); _mx.data_type = "RGBA"; _mx.blend_type = "MULTIPLY"
                _mx.inputs["Factor"].default_value = 1.0
                _nt.links.new(_b.inputs["Base Color"].links[0].from_socket, _mx.inputs[6])     # RGBA A / B / Result
                _nt.links.new(_at.outputs["Color"], _mx.inputs[7]); _nt.links.new(_mx.outputs[2], _b.inputs["Base Color"])
        for o in objs:
            if slot in grain_slots:
                realism.part_uv(o, _rng); realism.part_tint(o, _rng)
            else:
                vg = slot in vg_slots
                lp.add_world_uv(o, "UVMap", vertical_grain=vg); lp.add_world_uv(o, "uv_world", vertical_grain=vg)
            o.data.materials.clear(); o.data.materials.append(mat)
    ob = lp.join_to_single(CODE)
    dims = lp.normalise(ob, 0)
    slots = [s.material.name.split("__")[1] for s in ob.material_slots]
    licence = {"source": "Procedural (this library, tools/procedural/%s.py, %s)" % (mod_name, fn or "build"),
               "licence": "Owned (made for this library); textures CC0 1.0 (ambientCG)",
               "source_url": None, "author": "asset-library pipeline"}
elif src["kind"] == "polyhaven":
    sdir = os.path.join(ROOT, "_sources", "polyhaven", src["id"])
    lp.import_gltf(os.path.join(sdir, src["res"], f"{src['id']}_{src['res']}.gltf"))
    seg = src["segment"]
    # tag faces with their source object before joining
    for o in bpy.context.scene.objects:
        if o.type == "MESH":
            a = o.data.attributes.new("srcobj", "INT", "FACE")
            tag = list(seg.get("objects", {})).index(o.name) + 1 if o.name in seg.get("objects", {}) else 0
            a.data.foreach_set("value", [tag] * len(o.data.polygons))
    ob = lp.join_to_single(CODE)
    dims = lp.normalise(ob, src.get("rot_z", 0))
    # clean source: dissolve zero-area faces / zero-length edges only (no visible change)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(ob.data)
    nf0 = len(bm.faces)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges[:])
    # duplicate faces (same corner positions twice, a source-model error that z-fights)
    seen, dupf = set(), []
    for fc in bm.faces:
        k = tuple(sorted(tuple(np.round(v.co[:], 5)) for v in fc.verts))
        if k in seen: dupf.append(fc)
        else: seen.add(k)
    if dupf: bmesh.ops.delete(bm, geom=dupf, context="FACES_ONLY")
    # loose vertices/edges are not exported to glTF but would set the bounding box
    loose = [v for v in bm.verts if not v.link_faces]
    if loose: bmesh.ops.delete(bm, geom=loose, context="VERTS")
    if src.get("recalc_normals"):           # source with flipped patches (checked on the QA normals test)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    if len(ob.data.polygons) != nf0: log["steps"].append(f"cleanup: {nf0 - len(ob.data.polygons)} degenerate/duplicate faces removed ({len(dupf)} duplicates)")
    if loose: log["steps"].append(f"cleanup: {len(loose)} loose vertices removed")
    if src.get("recalc_normals"): log["steps"].append("normals recalculated outward")
    if src.get("scale"):                     # source modelled at the wrong size: uniform rescale to catalogue size
        k = float(src["scale"]); co = np.empty(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get("co", co)
        ob.data.vertices.foreach_set("co", co * k); ob.data.update()
        log["steps"].append(f"source scaled uniformly x{k} (source size corrected to catalogue size)")
    dims = lp.normalise(ob, 0)
    nf = len(ob.data.polygons)
    if seg["method"] == "single":
        names = [seg["slot"]] * nf
    elif seg["method"] == "objects":
        tag = np.empty(nf, dtype=np.int64); ob.data.attributes["srcobj"].data.foreach_get("value", tag)
        objslots = list(seg["objects"].values())
        names = [objslots[t - 1] if t else seg.get("rest_slot", "_drop") for t in tag]
    elif seg["method"] == "materials":
        mi = np.empty(nf, dtype=np.int64); ob.data.polygons.foreach_get("material_index", mi)
        mnames = [s.material.name for s in ob.material_slots]
        names = [seg["map"][mnames[i]] for i in mi]
    elif seg["method"] == "cluster":
        lab = lp.cluster_islands(ob, seg["k"])
        names = [seg["labels"][i] for i in lab]
    elif seg["method"] == "objects_then_cluster":
        tag = np.empty(nf, dtype=np.int64); ob.data.attributes["srcobj"].data.foreach_get("value", tag)
        objslots = list(seg["objects"].values())
        rest = seg["rest"]
        w = (0.2, 0.2, 0.2, 0.2, 4.0) if rest.get("features") == "metal" else (1, 1, 1, 0.6, 1.5)
        f = lp.face_features(ob) * np.array(w)
        ids, n = lp.island_ids(ob); ar = lp.face_areas(ob)
        m = tag == 0
        isf = np.zeros((n, 5)); isa = np.zeros(n)
        np.add.at(isf, ids[m], f[m] * ar[m, None]); np.add.at(isa, ids[m], ar[m])
        keep = isa > 0
        lab_i, c = lp.kmeans(isf[keep] / isa[keep, None], rest["k"], w=isa[keep])
        order = np.argsort(c[:, 4])                     # sort by metallic: 0 = least metal
        remap = np.empty(rest["k"], dtype=np.int64); remap[order] = np.arange(rest["k"])
        full = np.zeros(n, dtype=np.int64); full[np.where(keep)[0]] = remap[lab_i]
        names = [objslots[tag[i] - 1] if tag[i] else rest["labels"][full[ids[i]]] for i in range(nf)]
    # geometric overrides, applied in order on face centres: {"slot", "z_below", "keep": [slots]}
    if seg.get("overrides"):
        cz = np.empty(nf * 3); ob.data.polygons.foreach_get("center", cz); cz = cz.reshape(-1, 3)[:, 2]
        names = list(names)
        for r in seg["overrides"]:
            if "plane" in r:   # faces lying in a plane: {"slot", "plane": [axis, value, sign], "tol"}
                ax, val, sg = r["plane"]; tol = r.get("tol", 5e-4)
                N_ = np.empty(nf * 3); ob.data.polygons.foreach_get("normal", N_); N_ = N_.reshape(-1, 3)
                C_ = np.empty(nf * 3); ob.data.polygons.foreach_get("center", C_); C_ = C_.reshape(-1, 3)
                hit = (N_[:, ax] * sg > 0.995) & (np.abs(C_[:, ax] - val) < tol)
                for i in np.where(hit)[0]: names[i] = r["slot"]
                continue
            for i in range(nf):
                hit = cz[i] < r.get("z_below", 1e9) and cz[i] > r.get("z_above", -1e9)
                if hit and names[i] not in r.get("keep", []): names[i] = r["slot"]
    if "srcobj" in ob.data.attributes: ob.data.attributes.remove(ob.data.attributes["srcobj"])
    names = list(names)
    if "_drop" in names:                     # e.g. candle flames: not part of the product
        import bmesh
        bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
        kill = [bm.faces[i] for i, n_ in enumerate(names) if n_ == "_drop"]
        bmesh.ops.delete(bm, geom=kill, context="FACES")
        bm.to_mesh(ob.data); bm.free(); ob.data.update()
        log["steps"].append(f"dropped {len(kill)} faces (non-product parts)")
        names = [n_ for n_ in names if n_ != "_drop"]
        dims = lp.normalise(ob, 0)
    slots = lp.assign_slots(ob, CODE, names)
    lp.add_world_uv(ob, "uv_world")
    # replace a source material with a library one, e.g. glass that the source glTF leaves opaque
    for slot, mcode in src.get("slot_materials", {}).items():
        for ms in ob.material_slots:
            if ms.material.name == f"{CODE}__{slot}":
                old = ms.material; old.name = old.name + "_src"
                ms.material = lib_material(mcode, slot); bpy.data.materials.remove(old)
        log["steps"].append(f"slot {slot}: library material {mcode}")
    info = json.load(open(os.path.join(sdir, "source.json")))
    licence = {"source": f"Poly Haven: {info['info']['name']} ({src['id']})",
               "licence": "CC0 1.0 Universal (public domain dedication)",
               "licence_url": "https://polyhaven.com/license",
               "source_url": f"https://polyhaven.com/a/{src['id']}",
               "author": ", ".join(info["info"]["authors"].keys())}
if src["kind"] == "procedural":
    import bmesh
    bm = bmesh.new(); bm.from_mesh(ob.data); nf0 = len(bm.faces)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges[:])
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    if len(ob.data.polygons) != nf0: log["steps"].append(f"cleanup: {nf0 - len(ob.data.polygons)} degenerate faces dissolved")
step(f"geometry ok dims={dims} faces={len(ob.data.polygons)} slots={slots}")
for p in ob.data.polygons: pass
expected = sorted(S["slots"].keys())
assert sorted(slots) == expected, f"slots {slots} != spec {expected}"

# ------------------------------------------------------------------ seat height
seat_h = S.get("seat_height")
if S.get("seats") and not seat_h:
    seat_h = lp.seat_height(ob, dims)
step(f"seat height {seat_h}")

# ------------------------------------------------------------------ textures + blend + full glb
res_tag = src.get("res") or max(MATLIB[m]["res"] for m in S["default_materials"].values() if m in MATLIB)
res_tag = res_tag.lower()
tex_files = lp.localise_textures(CODE, TEX, res_tag)
for o in list(bpy.data.objects):
    if o is not ob: bpy.data.objects.remove(o, do_unlink=True)
ob["asset_code"] = CODE; ob["units"] = "m"; ob["front"] = "-Y"
ob.animation_data_clear()                          # source scenes may carry actions that would override placement
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"{CODE}.blend"), relative_remap=True, compress=True)
full_glb = os.path.join(OUT, f"{CODE}.glb")
lp.export_glb(full_glb, ob, image_format="AUTO")
for q in (92, 88, 84):                           # storage limit 50 MiB/file: re-encode maps as JPEG (2K kept)
    if os.path.getsize(full_glb) <= 45_000_000: break
    lp.export_glb(full_glb, ob, image_format="AUTO"); lp.recompress_glb_images(full_glb, q)
    log["steps"].append(f"full glb textures re-encoded JPEG q{q} ({os.path.getsize(full_glb)/1e6:.1f} MB)")
step(f"blend + full glb ok, textures={len(tex_files)}")

# ------------------------------------------------------------------ mesh arrays for svg / ifc
def tri_arrays(o):
    dg = bpy.context.evaluated_depsgraph_get(); me = o.evaluated_get(dg).to_mesh()
    me.calc_loop_triangles()
    v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3)
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int64); me.loop_triangles.foreach_get("vertices", t)
    pi = np.empty(len(me.loop_triangles), dtype=np.int64); me.loop_triangles.foreach_get("polygon_index", pi)
    mi = np.empty(len(me.polygons), dtype=np.int64); me.polygons.foreach_get("material_index", mi)
    tm = mi[pi]; t = t.reshape(-1, 3)
    by = {slots[k]: t[tm == k] for k in range(len(slots))}
    o.evaluated_get(dg).to_mesh_clear()
    return v, by

# web mesh: decimated copy (target lowered later if the GLB is still over 1 MB)
tris = sum(len(p.vertices) - 2 for p in ob.data.polygons)


def make_web(target):
    w = ob.copy(); w.data = ob.data.copy(); bpy.context.scene.collection.objects.link(w)
    w.name = CODE + "_web"
    if tris > target:
        dm = w.modifiers.new("dec", "DECIMATE"); dm.ratio = target / tris; dm.use_collapse_triangulate = True
        bpy.context.view_layer.objects.active = w; bpy.ops.object.modifier_apply(modifier="dec")
    return w

web = make_web(24000)
wv, wby = tri_arrays(web)
web_tris = int(sum(len(t) for t in wby.values()))

plan_svg.write(os.path.join(OUT, f"{CODE}_plan.svg"), CODE, wv, wby, dims)
step("plan svg ok")


def slot_colour(slot):
    m = bpy.data.materials.get(f"{CODE}__{slot}")
    img = lp._find_tex(m, "Base Color") if m else None
    if img is None: return (0.7, 0.7, 0.7)
    a = lp._img_array(img)[::16, ::16, :3].reshape(-1, 3).mean(0)
    return tuple(float(x) for x in a)

colours = {s: slot_colour(s) for s in slots}
props = {"AssetCode": CODE, "NameEN": S["name_en"], "NameAR": S["name_ar"],
         "WidthM": dims[0], "DepthM": dims[1], "HeightM": dims[2],
         "SeatHeightM": seat_h, "Seats": S.get("seats"), "PriceSAR": float(S["price_sar"]),
         "PriceEstimated": bool(S.get("price_est")), "SpecEN": S["spec_en"], "SpecAR": S["spec_ar"],
         "Source": licence["source"], "Licence": licence["licence"], "Slots": ",".join(slots)}
ifc_export.write(os.path.join(OUT, f"{CODE}.ifc"), CODE, S["name_en"], wv, wby, colours, props)
step("ifc ok")

# ------------------------------------------------------------------ thumbnail
if not NO_THUMB:
    web.hide_render = True
    TH = S.get("thumb", {})                      # optional: {"flip": true} shows a ceiling piece face-up; az_deg / el_deg
    if TH.get("flip"):
        ob.rotation_euler = (math.pi, 0, 0); ob.location = (0, 0, dims[2]); bpy.context.view_layer.update()
    studio.setup(ob, az_deg=TH.get("az_deg", -30.0), el_deg=TH.get("el_deg", 18.0))
    studio.render(os.path.join(OUT, f"{CODE}_thumb.png"))
    if TH.get("flip"):
        ob.rotation_euler = (0, 0, 0); ob.location = (0, 0, 0); bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o not in (ob, web): bpy.data.objects.remove(o, do_unlink=True)
    web.hide_render = False
    step("thumbnail ok")

# ------------------------------------------------------------------ web glb (<1 MB)
ob.name = CODE + "_full"
web.name = CODE  # keep identical object name in the web file
web_path = os.path.join(OUT, f"{CODE}_web.glb")
import subprocess, tempfile
DRACO = [os.path.join(HERE, "node", "gltf_draco.mjs")]
FULL = min(tris, 100000)
# (triangle target, texture px, jpeg q, draco). Plain glTF first; Draco (KHR_draco_mesh_compression)
# only when keeping the geometry would otherwise need heavy decimation (lattices, scans).
stages = ((24000, 1024, 82, False), (24000, 1024, 70, False), (FULL, 1024, 80, True), (24000, 512, 75, False),
          (FULL, 512, 75, True), (24000, 512, 70, True), (12000, 512, 70, True), (7000, 512, 60, True))
cur_target = 24000
web_draco = False
for target, size, q, draco in stages:
    if target != cur_target:
        old = web; web = make_web(target); bpy.data.objects.remove(old, do_unlink=True); web.name = CODE
        cur_target = target
    for img in bpy.data.images:
        if img.type == "IMAGE" and img.size[0] > size:
            img.scale(size, int(size * img.size[1] / img.size[0]))
    if draco:
        tmp = os.path.join(tempfile.mkdtemp(), "web_plain.glb")
        lp.export_glb(tmp, web, image_format="JPEG", jpeg_quality=q)
        subprocess.check_call(["node"] + DRACO + ["compress", tmp, web_path], stdout=subprocess.DEVNULL)
        shutil.rmtree(os.path.dirname(tmp), ignore_errors=True)   # temp dir otherwise fills the disk
    else:
        lp.export_glb(web_path, web, image_format="JPEG", jpeg_quality=q)
    web_draco = draco
    if os.path.getsize(web_path) < 1_000_000: break
web_tris = sum(len(p.vertices) - 2 for p in web.data.polygons)
web_size = os.path.getsize(web_path)
step(f"web glb {web_size/1e6:.2f} MB, tex {size}px q{q}, tris {web_tris}, draco={web_draco}")

meta = {"code": CODE, "dims_m": dims, "seat_height_m": seat_h, "slots": slots,
        "full_tris": tris, "web_tris": web_tris, "web_bytes": web_size, "web_tex_px": size, "web_draco": web_draco,
        "textures": tex_files, "texture_res": res_tag, "licence": licence,
        "files": {k: f"library/{S['section']}/{TYPE}/{CODE}/{v}" for k, v in {
            "blend": f"{CODE}.blend", "glb": f"{CODE}.glb", "web_glb": f"{CODE}_web.glb",
            "plan_svg": f"{CODE}_plan.svg", "ifc": f"{CODE}.ifc", "thumb": f"{CODE}_thumb.png",
            "textures": "textures/"}.items()},
        "build_log": log["steps"]}
json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1, ensure_ascii=False)
step("done")
