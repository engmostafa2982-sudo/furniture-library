"""Realism pilot: re-render an item's .blend with (1) material realism - rounded-edge shading
(Bevel normal) and subtle roughness variation, (2) an HDRI-lit studio (CC0 Poly Haven HDRI) with
a warm off-white backdrop. Geometry is untouched.
Usage: python3 tools/realism_pilot.py <item.blend> <CODE> <out.png> [hdri]"""
import sys, os, math, bpy
from mathutils import Vector

blend, CODE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
HDRI = sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(__file__), "..", "_sources", "hdri", "photo_studio_loft_hall_2k.hdr")
bpy.ops.wm.open_mainfile(filepath=blend)
for o in list(bpy.data.objects):
    if o.name != CODE and o.type in ("MESH", "LIGHT", "CAMERA") and (o.name.startswith("_") or o.type != "MESH"):
        bpy.data.objects.remove(o)
ob = bpy.data.objects[CODE]
for o in list(bpy.data.objects):
    if o is not ob and o.type == "MESH" and not o.hide_render: o.hide_render = True


def realism(mat):
    nt = mat.node_tree
    if not nt: return
    b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not b: return
    L = nt.links
    # 1. rounded-edge shading: real edges are never razor sharp, they catch a thin line of light
    bev = nt.nodes.new("ShaderNodeBevel"); bev.samples = 8; bev.inputs["Radius"].default_value = 0.0018
    if b.inputs["Normal"].is_linked:
        src = b.inputs["Normal"].links[0].from_socket; L.new(src, bev.inputs["Normal"])
    L.new(bev.outputs["Normal"], b.inputs["Normal"])
    # 2. roughness variation: +-12 % low-frequency breakup (handling marks, uneven lacquer)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18.0; nz.inputs["Detail"].default_value = 6.0
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.88; mr.inputs["To Max"].default_value = 1.12
    L.new(nz.outputs["Fac"], mr.inputs["Value"])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.use_clamp = True
    ri = b.inputs["Roughness"]
    if ri.is_linked: L.new(ri.links[0].from_socket, mul.inputs[0])
    else: mul.inputs[0].default_value = ri.default_value
    L.new(mr.outputs["Result"], mul.inputs[1]); L.new(mul.outputs["Value"], ri)


for s in ob.material_slots:
    if s.material: realism(s.material)

sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 256; sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = 1024
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
w = bpy.data.worlds.new("hdri"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(os.path.abspath(HDRI))
mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2] = math.radians(200)
nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
bg = nt.nodes["Background"]; bg.inputs[1].default_value = 0.9; nt.links.new(env.outputs["Color"], bg.inputs["Color"])
# camera-only backdrop: the HDRI lights and reflects, the camera sees a warm seamless sweep
pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
ctr = (mn + mx) / 2; rad = (mx - mn).length / 2; s = max(rad, 0.25)
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0)); fl = bpy.context.active_object; fl.name = "_floor"
m = bpy.data.materials.new("_floor"); m.use_nodes = True; fb = m.node_tree.nodes["Principled BSDF"]
fb.inputs["Base Color"].default_value = (0.74, 0.71, 0.67, 1); fb.inputs["Roughness"].default_value = 0.85; fl.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 25 * s + ctr.y + 6 * s, 0)); wall = bpy.context.active_object; wall.rotation_euler[0] = math.radians(90)
wall.data.materials.append(m); wall.visible_diffuse = False; wall.visible_glossy = False; wall.visible_shadow = False
# one soft key from the window side, like a product shoot
L = bpy.data.lights.new("key", "AREA"); L.energy = 220 * s * s; L.size = 3.0 * s; L.color = (1.0, 0.96, 0.9)
k = bpy.data.objects.new("key", L); sc.collection.objects.link(k); k.location = ctr + Vector((-2.8, -2.4, 3.0)) * s
k.rotation_euler = (ctr - k.location).to_track_quat("-Z", "Y").to_euler()
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 70; fov = 2 * math.atan(18 / 70); dist = rad / math.sin(fov / 2) * 1.08
az, el = math.radians(-30), math.radians(18)
cam.location = ctr + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist
cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler(); cam.data.clip_end = 1000
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = dist; cam.data.dof.aperture_fstop = 5.6
sc.render.filepath = OUT; sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print("rendered", OUT)
