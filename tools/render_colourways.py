"""Render one image per upholstery colourway of a built item.
Usage: python3 tools/render_colourways.py <spec.json> <CODE> [--res 512] [--samples 32]
Opens the item's .blend, swaps the material of the `upholstery` slot (or the slot named by the spec's
"colourway_slot") for each code in slots[slot], renders it in the library studio and writes
  colourways/<CODE>_cw_<MATCODE>.jpg   one per colourway
  <CODE>_colourways.jpg                 contact strip (2 rows of 5), each tile captioned with its code
and records them in meta.json as "colourways": [{"material", "name_en", "name_ar", "colour", "image"}].
The default colourway image equals the thumbnail view at a lower resolution."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE]
import bpy
import libpipe as lp, studio
from PIL import Image, ImageDraw, ImageFont

spec_path, CODE = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
RES = int(args[args.index("--res") + 1]) if "--res" in args else 512
SAMPLES = int(args[args.index("--samples") + 1]) if "--samples" in args else 32
S = next(i for i in json.load(open(spec_path))["items"] if i["code"] == CODE)
SLOT = S.get("colourway_slot", "upholstery")
CODES = S["slots"][SLOT]
OUT = os.path.join(os.environ.get("ASSET_OUT_ROOT") or os.path.join(ROOT, "library"), S["section"], CODE.split("-")[0], CODE)
MATLIB = json.load(open(os.path.join(ROOT, "catalogue", "materials_src.json")))
COLMAP = json.load(open(os.path.join(ROOT, "catalogue", "material_colours.json")))
CW = os.path.join(OUT, "colourways"); os.makedirs(CW, exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, f"{CODE}.blend"))
ob = bpy.data.objects[CODE]
idx = next(i for i, s in enumerate(ob.material_slots) if s.material and s.material.name.endswith("__" + SLOT))
TH = S.get("thumb", {})
studio.setup(ob, res=RES, samples=SAMPLES, az_deg=TH.get("az_deg", -30.0), el_deg=TH.get("el_deg", 18.0))
bpy.context.scene.render.image_settings.file_format = "JPEG"

rec = []
for mc in CODES:
    m = MATLIB[mc]
    mat = lp.pbr_material(f"{CODE}__{SLOT}__{mc}", lp.acg_maps(os.path.join(ROOT, m["src_dir"])),
                          repeat_m=m.get("repeat_xy") or m["repeat_m"], uv="uv_world", alpha_clip=m.get("alpha_clip"))
    b = mat.node_tree.nodes["Principled BSDF"]
    for k, v in m.get("bsdf", {}).items(): b.inputs[k].default_value = v
    ob.material_slots[idx].material = mat
    p = os.path.join(CW, f"{CODE}_cw_{mc}.jpg")
    bpy.context.scene.render.filepath = p
    bpy.ops.render.render(write_still=True)
    rec.append({"material": mc, "name_en": m.get("name_en"), "name_ar": m.get("name_ar"), "colour": COLMAP.get(mc),
                "image": os.path.relpath(p, os.path.join(OUT, "..", "..", "..", "..")) if not os.environ.get("ASSET_OUT_ROOT") else p})
    print(CODE, "colourway", mc, flush=True)

# contact strip
t = 256; cols = 5; rows = (len(rec) + cols - 1) // cols
sheet = Image.new("RGB", (cols * t, rows * (t + 22)), "white"); dr = ImageDraw.Draw(sheet)
try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
except Exception: font = ImageFont.load_default()
for k, r in enumerate(rec):
    im = Image.open(os.path.join(CW, f"{CODE}_cw_{r['material']}.jpg")).convert("RGB").resize((t, t))
    x, y = (k % cols) * t, (k // cols) * (t + 22)
    sheet.paste(im, (x, y)); dr.text((x + 6, y + t + 3), r["material"].replace("MAT-", ""), fill=(40, 40, 40), font=font)
sheet.save(os.path.join(OUT, f"{CODE}_colourways.jpg"), quality=88)

mp = os.path.join(OUT, "meta.json"); meta = json.load(open(mp))
meta["colourways"] = rec; meta.setdefault("files", {})["colourways_strip"] = f"library/{S['section']}/{CODE.split('-')[0]}/{CODE}/{CODE}_colourways.jpg"
json.dump(meta, open(mp, "w"), indent=1, ensure_ascii=False)
print(CODE, "colourways done", len(rec))
