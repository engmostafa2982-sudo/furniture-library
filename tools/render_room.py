"""Sample-room render: places library items (appended from their .blend files, untouched)
in a simple living room and renders with Cycles.
Usage: python3 tools/render_room.py <layout.json> <out.png> [samples] [res_x]
layout.json: {"room":{"w":5.0,"d":4.2,"h":2.9}, "items":[{"code":..,"blend":..,"x":..,"y":..,"z":0,"rot":deg}],
              "camera":{"loc":[x,y,z],"target":[x,y,z],"lens":24}}"""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from mathutils import Vector
import libpipe as lp

ROOT = os.path.dirname(HERE)
L = json.load(open(sys.argv[1])); out = sys.argv[2]
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 256
resx = int(sys.argv[4]) if len(sys.argv) > 4 else 1920
lp.reset()
sc = bpy.context.scene
W, D, H = L["room"]["w"], L["room"]["d"], L["room"]["h"]
T = 0.2  # wall thickness

def box(name, size, loc, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.active_object
    o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(mat); return o

paint = bpy.data.materials.new("wall_paint"); paint.use_nodes = True
b = paint.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.80, 0.77, 0.72, 1)
b.inputs["Roughness"].default_value = 0.85
ceil = paint.copy(); ceil.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.86, 0.85, 0.83, 1)
MATS = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))
def lib_mat(code, name):   # library material at true scale on a world-UV box projection
    m_ = MATS[code]; return lp.pbr_material(name, lp.acg_maps(os.path.join(ROOT, m_["src_dir"])), repeat_m=m_["repeat_m"], uv="UVMap")
floor_m = lib_mat(L.get("floor_mat", "MAT-WOD-FLR-051"), "floor")   # optional "floor_mat" / "wall_mats" {"back": code, ...}
WM = {k: lib_mat(v, f"wall_{k}") for k, v in L.get("wall_mats", {}).items()}
fl = box("floor", (W, D, 0.02), (0, 0, -0.01), floor_m); lp.add_world_uv(fl, "UVMap")
skirting = bpy.data.materials.new("skirting"); skirting.use_nodes = True
skirting.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.85, 0.84, 0.82, 1)
skirting.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.4
box("ceiling", (W + 2 * T, D + 2 * T, T), (0, 0, H + T / 2), ceil)
BT = L.get("back_t", T)   # back wall thickness (match a door set's wall to show it in its opening)
wb = box("wall_back", (W + 2 * T, BT, H + 0.02), (0, D / 2 + BT / 2, H / 2 + 0.01), WM.get("back", paint))  # 2 cm into the ceiling: no light leak at the joint
box("wall_front", (W + 2 * T, T, H), (0, -D / 2 - T / 2, H / 2), WM.get("front", paint))
box("wall_right", (T, D, H), (W / 2 + T / 2, 0, H / 2), WM.get("right", paint))
# left wall with a window opening (1.8 x 1.7 m, sill 0.6 m)
ww, wh, sill, wy = 1.8, 1.7, 0.6, -0.3
lw = box("wall_left", (T, D, H), (-W / 2 - T / 2, 0, H / 2), WM.get("left", paint))
cut = box("cut", (T * 3, ww, wh), (-W / 2 - T / 2, wy, sill + wh / 2), paint)
m = lw.modifiers.new("win", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"
bpy.context.view_layer.objects.active = lw; bpy.ops.object.modifier_apply(modifier="win")
bpy.data.objects.remove(cut, do_unlink=True)
for o in [o for o in bpy.data.objects if o.name.startswith("wall_")]:
    if any(m_.name.startswith("wall_") for m_ in o.data.materials): lp.add_world_uv(o, "UVMap")
for nm, sz, lc in (("sk_back", (W, 0.012, 0.09), (0, D / 2 - 0.006, 0.045)),
                   ("sk_right", (0.012, D, 0.09), (W / 2 - 0.006, 0, 0.045))):
    if not L.get("no_skirting"): box(nm, sz, lc, skirting)
# openings in the back wall for door sets: {"x", "w", "h", "arch": bool}; an arch is a
# semicircle of diameter w whose top is at h. Cuts the skirting too.
for k, op in enumerate(L.get("back_cuts", [])):
    spring = op["h"] - op["w"] / 2 if op.get("arch") else op["h"]
    cutters = [box(f"bc{k}", (op["w"], BT * 3, spring + 0.01), (op["x"], D / 2 + BT / 2, (spring - 0.01) / 2), paint)]
    if op.get("arch"):
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=op["w"] / 2, depth=BT * 3, location=(op["x"], D / 2 + BT / 2, spring),
                                            rotation=(math.radians(90), 0, 0))
        cutters.append(bpy.context.active_object)
    for target in [wb] + [o for o in bpy.data.objects if o.name == "sk_back"]:
        for cu in cutters:
            m = target.modifiers.new("door", "BOOLEAN"); m.object = cu; m.operation = "DIFFERENCE"
            bpy.context.view_layer.objects.active = target; bpy.ops.object.modifier_apply(modifier="door")
    for cu in cutters: bpy.data.objects.remove(cu, do_unlink=True)
if L.get("back_cuts"):   # a corridor behind the openings, so glass and lattice show a room, not the sky
    yc = D / 2 + BT
    cf = box("corr_floor", (W, 1.6 + BT, 0.02), (0, D / 2 + (1.6 + BT) / 2, -0.01), floor_m); lp.add_world_uv(cf, "UVMap")
    box("corr_wall", (W + 2 * T, T, H), (0, yc + 1.6 + T / 2, H / 2), paint)
    box("corr_ceil", (W + 2 * T, 1.6 + BT + T, T), (0, D / 2 + (1.6 + BT + T) / 2, H + T / 2 - 0.002), ceil)
    corr = bpy.data.lights.new("corr", "AREA"); corr.energy = 150; corr.shape = "RECTANGLE"; corr.size = 3.0; corr.size_y = 1.0
    lo = bpy.data.objects.new("corr", corr); bpy.context.collection.objects.link(lo); lo.location = (0, yc + 0.8, H - 0.05)
# sheer-free glass pane for the window (thin, transmissive)
glass = bpy.data.materials.new("glass"); glass.use_nodes = True
g = glass.node_tree.nodes["Principled BSDF"]; g.inputs["Transmission Weight"].default_value = 1.0
g.inputs["Roughness"].default_value = 0.0; g.inputs["IOR"].default_value = 1.45
frame = bpy.data.materials.new("window_frame"); frame.use_nodes = True
frame.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.05, 0.05, 1)
frame.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.6
frame.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.35
for nm, sz, lc in (("wf_t", (0.06, ww, 0.05), (-W / 2 - 0.1, wy, sill + wh - 0.025)),
                   ("wf_b", (0.06, ww, 0.05), (-W / 2 - 0.1, wy, sill + 0.025)),
                   ("wf_l", (0.06, 0.05, wh), (-W / 2 - 0.1, wy - ww / 2 + 0.025, sill + wh / 2)),
                   ("wf_r", (0.06, 0.05, wh), (-W / 2 - 0.1, wy + ww / 2 - 0.025, sill + wh / 2)),
                   ("wf_m", (0.06, 0.04, wh), (-W / 2 - 0.1, wy, sill + wh / 2))):
    box(nm, sz, lc, frame)

# world: sky HDRI (Poly Haven, CC0) + sun
w = bpy.data.worlds.new("sky"); sc.world = w; w.use_nodes = True
nt = w.node_tree; env = nt.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(ROOT, "_sources/polyhaven/hdri/kloofendal_48d_partly_cloudy_puresky_2k.hdr"))
nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = 1.0
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = L.get("sun_energy", 4.0); sun.data.angle = math.radians(1.5)
sd = Vector(L.get("sun_dir", [0.78, 0.35, -0.52])).normalized()
sun.rotation_euler = sd.to_track_quat("-Z", "Y").to_euler()
# soft fill from a ceiling area light (simulates bounce from a cove)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); sc.collection.objects.link(fill)
fill.data.energy = 120; fill.data.size = 2.5; fill.location = (0.5, 0, H - 0.05)

# library items
for it in L["items"]:
    path = os.path.join(ROOT, it["blend"])
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if n == it["code"]]
    o = dst.objects[0]; sc.collection.objects.link(o)
    o.location = (it["x"], it["y"], it.get("z", 0)); o.rotation_euler = (0, 0, math.radians(it.get("rot", 0)))

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
c = L["camera"]; cam.location = c["loc"]; cam.data.lens = c.get("lens", 24)
cam.rotation_euler = (Vector(c["target"]) - Vector(c["loc"])).to_track_quat("-Z", "Y").to_euler()
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 8
sc.render.resolution_x = resx; sc.render.resolution_y = int(resx * 9 / 16)
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = c.get("exposure", 0.0)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(out)[0] + ".blend", relative_remap=True, compress=True)
print("saved", out)
