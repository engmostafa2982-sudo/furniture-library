"""Measure the finish colour of slots that keep their own scanned textures ('original' in the catalogue,
i.e. Poly Haven models). For each such slot it averages the Base Color texture (or reads the flat colour)
from the item's .blend and writes catalogue/original_finishes.json: {code: {slot: {hex, metallic}}}.
tools/finish_tags.py turns these into finish entries. Re-run when a scanned item is added.
Usage: python3 tools/original_finishes.py"""
import json, os, glob, sys
import bpy, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(ROOT, "catalogue", "items.json")))
out_p = os.path.join(ROOT, "catalogue", "original_finishes.json")
out = json.load(open(out_p)) if os.path.exists(out_p) else {}


def avg_image(img):
    w, h = img.size
    if not w: return None
    px = np.empty(w * h * img.channels, dtype=np.float32); img.pixels.foreach_get(px)
    px = px.reshape(-1, img.channels)[:, :3]
    a = px[px.sum(1) > 0.02] if (px.sum(1) > 0.02).mean() > 0.2 else px   # ignore empty (black) atlas areas
    return a.mean(0)


def base_colour(mat):
    if not mat or not mat.use_nodes: return None, 0.0
    b = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None: return None, 0.0
    met = b.inputs["Metallic"].default_value
    inp = b.inputs["Base Color"]
    if inp.is_linked:
        seen, stack = set(), [inp.links[0].from_node]
        while stack:
            n = stack.pop()
            if n in seen: continue
            seen.add(n)
            if n.type == "TEX_IMAGE" and n.image:
                c = avg_image(n.image)
                if c is not None: return ("srgb", c), met          # 8-bit image pixels are already sRGB
            for i in n.inputs:
                if i.is_linked: stack.append(i.links[0].from_node)
        return None, met
    return ("linear", np.array(inp.default_value[:3])), met


for it in items:
    dm = it.get("default_materials") or {}
    slots = [s for s, v in dm.items() if v == "original"]
    if not slots or it["code"] in out: continue
    blend = os.path.join(ROOT, it["files"]["blend"])
    bpy.ops.wm.open_mainfile(filepath=blend)
    res = {}
    for s in slots:
        m = bpy.data.materials.get(f"{it['code']}__{s}")
        c, met = base_colour(m)
        if c is None: res[s] = None; continue
        space, c = c
        srgb = [float(min(1, max(0, v)) ** (1 / 2.2)) if space == "linear" else float(min(1, max(0, v))) for v in c]
        res[s] = {"shared_texture": False, "hex": "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in srgb), "metallic": round(float(met), 2)}
    hx = [v["hex"] for v in res.values() if v]
    for v in res.values():
        if v and hx.count(v["hex"]) > 1: v["shared_texture"] = True         # one atlas for several slots: colour is the mix
    out[it["code"]] = res
    print(it["code"], res, flush=True)
json.dump(out, open(out_p, "w"), indent=1)
print("original finishes:", len(out))
