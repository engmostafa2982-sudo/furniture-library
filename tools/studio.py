"""Library-wide thumbnail studio. Identical for every item: neutral grey seamless backdrop,
3-point area-light rig, camera 30 deg left of front, 18 deg elevation, 70 mm lens; only the
camera distance changes so the item fills the frame. Cycles, 1024 x 1024, denoised."""
import bpy, math
from mathutils import Vector

BG = (0.62, 0.62, 0.62)


def setup(ob, res=1024, samples=160, az_deg=-30.0, el_deg=18.0, lens=70.0):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.cycles.samples = samples; sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = res
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Base Contrast"
    sc.render.film_transparent = False
    w = bpy.data.worlds.new("studio_world"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (*BG, 1); bg.inputs[1].default_value = 0.35
    # seamless floor
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    fl = bpy.context.active_object; fl.name = "_studio_floor"
    m = bpy.data.materials.new("_studio_floor"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*BG, 1)
    b.inputs["Roughness"].default_value = 0.9; fl.data.materials.append(m)
    # bounds
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
    ctr = (mn + mx) / 2; rad = (mx - mn).length / 2
    # lights scale with item size so the look stays constant
    s = max(rad, 0.25)
    def area(name, loc, energy, size):
        L = bpy.data.lights.new(name, "AREA"); L.energy = energy * s * s; L.size = size * s
        o = bpy.data.objects.new(name, L); sc.collection.objects.link(o)
        o.location = ctr + Vector(loc) * s
        o.rotation_euler = (ctr - o.location).to_track_quat("-Z", "Y").to_euler()
    area("key", (-2.6, -2.8, 3.2), 300, 2.4)
    area("fill", (3.2, -2.0, 1.6), 80, 3.0)
    area("rim", (0.8, 3.4, 2.8), 180, 2.0)
    cam = bpy.data.objects.new("_thumb_cam", bpy.data.cameras.new("_thumb_cam"))
    sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = lens
    fov = 2 * math.atan(18 / lens)
    dist = rad / math.sin(fov / 2) * 1.08
    az, el = math.radians(az_deg), math.radians(el_deg)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = ctr + d * dist
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 1000
    return cam


def render(path):
    bpy.context.scene.render.filepath = path
    bpy.context.scene.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)
