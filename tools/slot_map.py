"""Render a slot map: every material slot in a flat distinct colour, labelled, for review.
Usage: python3 tools/slot_map.py <out.png> <blend> [<blend> ...]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, studio
from PIL import Image, ImageDraw
COLS = [(0.85,0.15,0.12),(0.12,0.55,0.9),(0.95,0.75,0.1),(0.2,0.7,0.25),(0.6,0.25,0.75),(0.95,0.45,0.1)]
out, blends = sys.argv[1], sys.argv[2:]
tiles = []
for b in blends:
    bpy.ops.wm.open_mainfile(filepath=b)
    ob = [o for o in bpy.context.scene.objects if o.type == "MESH"][0]
    names = []
    for i, s in enumerate(ob.material_slots):
        m = bpy.data.materials.new(f"flat{i}"); m.use_nodes = True
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*COLS[i % 6], 1)
        names.append(s.material.name.split("__")[1]); s.material = m
    studio.setup(ob, res=360, samples=12)
    p = f"/tmp/_slot_{len(tiles)}.png"; studio.render(p)
    im = Image.open(p).convert("RGB"); d = ImageDraw.Draw(im)
    d.text((6, 6), ob.name, fill="black")
    for i, n in enumerate(names):
        d.rectangle([6, 24 + i * 16, 18, 36 + i * 16], fill=tuple(int(c * 255) for c in COLS[i % 6])); d.text((24, 24 + i * 16), n, fill="black")
    tiles.append(im)
W = 360; cols = 5; rows = math.ceil(len(tiles) / cols)
sheet = Image.new("RGB", (W * cols, W * rows), "white")
for k, t in enumerate(tiles): sheet.paste(t, ((k % cols) * W, (k // cols) * W))
sheet.save(out)
