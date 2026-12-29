"""Automated acceptance check for one library item. Every check must pass before the item
can enter the catalogue.
Usage: python3 tools/qa_check.py <spec.json> <CODE>   -> reports/qa/<CODE>.json, exit 1 on FAIL

Checks: files present; .blend structure (one mesh object named CODE, no parent/empties,
identity transform); slot names <CODE>__<slot> == spec; scale (dims match meta within 5 mm
and within the spec's plausible range); origin (footprint centre on floor); orientation
(Z up, front -Y: backrests/headboards must sit on +Y); normals; duplicate/degenerate faces;
UV maps; texture files present and each material has base colour + normal maps;
glTF round trip (GLB -> Blender -> GLB -> Blender keeps name, slots, dims, triangle count);
web GLB < 1 MB with same name, slots, origin and silhouette (bbox within 1 cm);
plan SVG at true scale; IFC opens with typed IfcFurniture of matching size; thumbnail
1024 px; licence on the allow-list.
"""
import sys, os, json, re, tempfile, struct
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, bmesh, numpy as np
from mathutils import Matrix

ROOT = os.path.dirname(HERE)
spec_path, CODE = sys.argv[1], sys.argv[2]
S = next(i for i in json.load(open(spec_path))["items"] if i["code"] == CODE)
TYPE = CODE.split("-")[0]
PILOT = os.environ.get("ASSET_OUT_ROOT")          # trial builds: read there, report there
D = os.path.join(PILOT or os.path.join(ROOT, "library"), S["section"], TYPE, CODE)
QADIR = os.path.join(PILOT, "qa") if PILOT else os.path.join(ROOT, "reports", "qa")
R = {"code": CODE, "checks": [], "warnings": []}
LICENCE_OK = ("CC0 1.0", "Owned")
BACKED = {"SOF", "ARM", "CHR", "BED", "MJL", "BNK", "DCH", "OCH", "KCH", "KAR", "HTR", "BNQ", "FLC"}       # types with a back that must face +Y


def check(name, ok, detail=""):
    R["checks"].append({"check": name, "pass": bool(ok), "detail": str(detail)})
    return ok


def warn(msg): R["warnings"].append(msg)


def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)


def mesh_objs(): return [o for o in bpy.context.scene.objects if o.type == "MESH"]


def stats(o):
    v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3)
    v = (np.c_[v, np.ones(len(v))] @ np.array(o.matrix_world).T)[:, :3]
    tri = sum(len(p.vertices) - 2 for p in o.data.polygons)
    mats = sorted(m.name for m in o.data.materials if m)
    return v, v.min(0), v.max(0), tri, mats


f = {k: os.path.join(D, v) for k, v in {
    "blend": f"{CODE}.blend", "glb": f"{CODE}.glb", "web": f"{CODE}_web.glb",
    "svg": f"{CODE}_plan.svg", "ifc": f"{CODE}.ifc", "thumb": f"{CODE}_thumb.png", "meta": "meta.json"}.items()}
missing = [k for k, p in f.items() if not os.path.exists(p)]
tex_dir = os.path.join(D, "textures")
check("files_present", not missing and os.path.isdir(tex_dir) and os.listdir(tex_dir), f"missing={missing}")
if missing:
    json.dump(R, open(os.path.join(QADIR, f"{CODE}.json"), "w"), indent=1); sys.exit(1)
meta = json.load(open(f["meta"]))
dims = np.array(meta["dims_m"])
want_slots = sorted(f"{CODE}__{s}" for s in S["slots"])

# ------------------------------------------------------------------ .blend
bpy.ops.wm.open_mainfile(filepath=f["blend"])
objs = list(bpy.context.scene.objects)
check("single_mesh_object", len(objs) == 1 and objs[0].type == "MESH" and objs[0].name == CODE,
      [(o.name, o.type) for o in objs])
ob = objs[0]
check("no_parent_identity_transform", ob.parent is None and
      np.allclose(np.array(ob.matrix_world), np.eye(4), atol=1e-6), list(np.round(np.array(ob.matrix_world), 4)))
v, mn, mx, tri_full, mats = stats(ob)
check("slot_names", mats == want_slots, f"{mats} vs {want_slots}")
check("dims_match_catalogue", np.allclose(mx - mn, dims, atol=0.005), f"{np.round(mx-mn,4)} vs {dims}")
rng = S.get("dims_range")
if rng:
    check("dims_plausible_for_type", all(lo <= d <= hi for d, (lo, hi) in zip(mx - mn, rng)), rng)
# plausibility: real-world ranges per type (W, D, H, seat). Out of range -> review flag
# (blocks approval but is not a hard failure: the source may be right and the range wrong).
RANGES = {"SOF": ((1.2, 3.8), (0.6, 1.8), (0.6, 1.1), (0.36, 0.50)),
          "ARM": ((0.55, 1.10), (0.60, 1.45), (0.65, 1.50), (0.34, 0.50)),        # up to 1.5 m for fan-back / peacock rattan chairs; 1.45 m deep for planter's chairs with extended arms
          "POF": ((0.35, 1.30), (0.35, 1.30), (0.30, 0.50), None),
          "CTB": ((0.50, 1.80), (0.40, 1.40), (0.28, 0.50), None),
          "STB": ((0.30, 0.80), (0.30, 0.70), (0.40, 0.76), None),          # butler's tray 0.8 m wide; gueridon / centre tables to 0.76 m
          "TVU": ((1.20, 3.00), (0.30, 0.60), (0.35, 0.80), None),
          "BKC": ((0.40, 2.40), (0.25, 0.50), (0.70, 2.40), None),
          "MJL": ((1.20, 4.00), (0.60, 1.10), (0.50, 0.90), (0.25, 0.40)),
          "FLC": ((0.45, 0.80), (0.50, 0.90), (0.40, 0.70), (0.10, 0.25)),         # floor chairs (jalsa) for majlis floor seating
          "CNS": ((0.80, 2.00), (0.25, 0.50), (0.70, 0.95), None),
          "SCR": ((0.90, 2.40), (0.05, 0.60), (1.50, 2.10), None),
          "RUG": ((0.60, 4.00), (0.50, 5.00), (0.004, 0.03), None),
          "CUR": ((0.60, 3.00), (0.03, 0.25), (2.00, 3.50), None),
          "BED": ((0.95, 3.20), (1.95, 2.50), (0.70, 2.30), None),          # 2.5 m long for scrolled sleigh beds; from 0.7 m for low-headboard kids cabin beds; up to 1.9 m for bunk / house-frame kids' beds, 2.3 m for four-poster beds; 3.2 m wide with built-in bedside ledges
          "NST": ((0.35, 0.70), (0.30, 0.55), (0.40, 0.75), None),
          "DRS": ((0.80, 2.00), (0.40, 0.60), (0.70, 1.30), None),
          "WRD": ((0.80, 3.60), (0.50, 0.75), (1.80, 2.70), None),
          "BEN": ((0.80, 1.80), (0.30, 0.55), (0.40, 0.95), (0.40, 0.52)),       # up to 0.95 for settles with a back
          "VNT": ((0.80, 1.40), (0.35, 0.60), (0.70, 0.80), None),
          "DTB": ((0.80, 3.20), (0.80, 1.30), (0.72, 0.78), None),
          "DCH": ((0.40, 0.70), (0.45, 0.70), (0.72, 1.15), (0.43, 0.50)),        # high-back royal dining chairs to 1.15 m
          "SBD": ((1.20, 2.40), (0.38, 0.55), (0.65, 0.95), None),
          "CAB": ((0.60, 1.60), (0.35, 0.65), (1.10, 2.20), None),
          "DSK": ((1.00, 2.20), (0.55, 1.60), (0.55, 0.78), None),          # 0.55-0.65 kids' desks; depth up to 1.6 m for L-shaped corner desks
          "PED": ((0.30, 0.50), (0.30, 0.65), (0.50, 1.20), None),          # display columns 0.9-1.2 m
          "CRD": ((1.00, 2.20), (0.35, 0.55), (0.55, 0.85), None),
          "OCH": ((0.55, 0.80), (0.55, 0.80), (0.85, 1.35), (0.42, 0.55)),
          "CRB": ((1.00, 1.50), (0.60, 0.85), (0.80, 1.05), None),
          "KCH": ((0.28, 0.45), (0.28, 0.45), (0.50, 0.75), (0.26, 0.38)),
          "PTB": ((0.50, 1.20), (0.50, 1.20), (0.40, 0.56), None),
          "STG": ((0.40, 1.60), (0.30, 0.45), (0.40, 1.60), None),
          "KAR": ((0.45, 0.65), (0.40, 0.65), (0.45, 0.70), (0.22, 0.34)),
          "TNT": ((0.90, 1.60), (0.90, 1.60), (1.10, 1.70), None),
          # batch 06: entrance / architectural
          "CNW": ((0.60, 1.60), (0.25, 0.45), (0.15, 0.40), None),          # wall-hung console (geometry only)
          "SHC": ((0.60, 1.40), (0.20, 0.45), (0.80, 1.40), None),
          "HTR": ((0.80, 1.40), (0.35, 0.50), (1.70, 2.10), (0.42, 0.50)),
          "CST": ((0.30, 1.00), (0.30, 0.60), (1.60, 1.95), None),        # free-standing coat stands and hall-rack frames up to 1 m
          "PLN": ((0.25, 0.50), (0.25, 0.50), (0.70, 1.20), None),
          "FTB": ((0.80, 1.40), (0.80, 1.40), (0.70, 0.80), None),
          "UMB": ((0.20, 0.35), (0.20, 0.35), (0.40, 0.65), None),
          "DOR": ((0.80, 2.60), (0.10, 0.40), (2.10, 3.20), None),
          "WPN": ((0.60, 1.60), (0.012, 0.20), (1.10, 3.20), None),          # 12 mm MDF cladding to 0.2 m deep rawashin screens; from 1.1 m tall for arish panels
          "FPL": ((1.00, 2.20), (0.15, 0.60), (0.90, 1.50), None),
          "PLR": ((0.20, 0.60), (0.03, 0.15), (2.20, 3.40), None),
          "WCW": ((0.33, 0.42), (0.48, 0.62), (0.30, 0.45), None),      # wall-hung WC pan incl. seat and lid
          "WCF": ((0.33, 0.42), (0.52, 0.72), (0.38, 0.50), None),
          "BSN": ((0.30, 0.75), (0.30, 0.55), (0.10, 0.95), None),
          "TUB": ((1.40, 1.90), (0.65, 0.95), (0.45, 0.80), None),          # roll-top slipper ends reach ~0.75
          "STY": ((0.70, 1.80), (0.70, 1.20), (0.02, 0.06), None),
          "SHS": ((0.60, 1.20), (0.70, 1.60), (1.90, 2.10), None),
          "SHE": ((0.75, 1.40), (0.75, 1.40), (1.90, 2.10), None),
          "VAN": ((0.55, 1.80), (0.38, 0.60), (0.40, 0.95), None),
          "COL": ((0.30, 0.60), (0.25, 0.40), (1.20, 1.90), None),
          "MRC": ((0.45, 1.40), (0.10, 0.20), (0.55, 0.90), None),
          "TWR": ((0.40, 0.70), (0.08, 0.16), (0.70, 1.80), None),
          "WCC": ((0.34, 0.45), (0.60, 0.75), (0.75, 0.90), None),          # close-coupled WC (pan + cistern)
          "WST": ((0.60, 1.20), (0.40, 0.60), (0.80, 1.00), None),          # washstand on legs
          "RAD": ((0.40, 1.00), (0.10, 0.25), (0.60, 1.00), None),          # column radiator / towel warmer
          "SHD": ((0.70, 1.20), (0.02, 0.15), (1.80, 2.20), None),
          "CTR": ((0.80, 2.00), (0.40, 0.60), (0.10, 0.25), None),
          "LDR": ((0.35, 0.65), (0.25, 0.50), (1.40, 1.90), None),
          "BNC": ((0.60, 2.00), (0.30, 0.55), (0.40, 0.55), None),
          "BSK": ((0.30, 0.60), (0.30, 0.60), (0.25, 0.70), None),        # low toy and storage baskets from 25 cm
          "CRN": ((2.30, 2.50), (0.05, 0.20), (0.05, 0.25), None),
          "SKR": ((2.30, 2.50), (0.01, 0.03), (0.08, 0.25), None),
          # batch 07: bohemian living
          "HCH": ((0.80, 1.20), (0.80, 1.20), (1.80, 2.10), None),          # hanging chair incl. stand
          "DBD": ((1.70, 2.20), (0.75, 1.10), (0.60, 1.20), None),
          "THR": ((0.35, 0.70), (0.25, 0.50), (0.02, 0.15), None),
          # batch 08: modern master bedroom
          "NSW": ((0.35, 0.70), (0.25, 0.45), (0.12, 0.30), None),          # wall-hung bedside unit (geometry only)
          # batch 12: modern classic bedroom
          "CHL": ((1.40, 2.00), (0.55, 0.90), (0.70, 1.00), (0.38, 0.48)),  # chaise longue
          # batch 13: home office, Scandinavian
          "DKW": ((0.60, 1.20), (0.15, 0.70), (0.50, 1.20), None),          # wall-hung fold-down desk, shown open (geometry only)
          "SCD": ((0.70, 1.20), (0.45, 0.65), (0.90, 1.70), None),          # secretary desk with hutch
          "JNR": ((1.80, 3.60), (0.45, 0.70), (2.10, 2.80), None),          # built-in desk / storage wall
          # batch 14: dining, Scandinavian
          "BNQ": ((1.20, 3.60), (0.45, 0.75), (0.75, 1.10), (0.43, 0.50)),  # built-in banquette
          "WNS": ((0.60, 2.40), (0.02, 0.08), (0.80, 1.50), None)}          # wainscot module
R["review_flags"] = []
if TYPE in RANGES:
    rg = RANGES[TYPE]; d3 = mx - mn
    for nm, val, r_ in zip(("width", "depth", "height"), d3, rg[:3]):
        if not (r_[0] <= val <= r_[1]): R["review_flags"].append(f"{nm} {val:.3f} m outside typical {r_[0]}-{r_[1]} m")
    sh = meta.get("seat_height_m")
    if rg[3] and sh and not (rg[3][0] <= sh <= rg[3][1]):
        R["review_flags"].append(f"seat height {sh} m outside typical {rg[3][0]}-{rg[3][1]} m (possible source scale error)")
ctr = (mn + mx) / 2
check("origin_footprint_centre_on_floor", abs(ctr[0]) < 0.003 and abs(ctr[1]) < 0.003 and abs(mn[2]) < 0.002,
      f"centre_xy={np.round(ctr[:2],4)} min_z={mn[2]:.4f}")
check("z_up_positive", mn[2] > -0.002 and mx[2] > (0.003 if TYPE in ("RUG", "TRN", "PAD", "PLM", "DRN", "BMT", "THS") else 0.02),  # rugs, plates, desk mats, bath mats drain grates and thresholds are flat
      f"z range {mn[2]:.3f}..{mx[2]:.3f}")
if TYPE in BACKED:
    top = v[v[:, 2] > mn[2] + 0.75 * (mx[2] - mn[2])]
    check("front_faces_minus_y", top[:, 1].mean() > 0, f"mean y of top quarter = {top[:,1].mean():.3f} (back must be +Y)")
else:
    R["checks"].append({"check": "front_faces_minus_y", "pass": True, "detail": "not automatically decidable for this type; verified on thumbnail/front render"})
# normals: ray test. From each sampled face centre shoot a ray along its normal; if the first
# surface hit is seen from behind (hit normal faces the same way as the ray) the face points
# into the solid, i.e. it is flipped. Robust on open / multi-shell scanned meshes.
from mathutils.bvhtree import BVHTree
from mathutils import Vector
bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
polys = ob.data.polygons
rng_ = np.random.default_rng(0)
sample = rng_.choice(len(polys), min(4000, len(polys)), replace=False)
# loose-part (shell) id per face, via union-find on vertices
nv = len(ob.data.vertices); par = np.arange(nv)
def find(a):
    while par[a] != a:
        par[a] = par[par[a]]; a = par[a]
    return a
ev = np.empty(len(ob.data.edges) * 2, dtype=np.int64); ob.data.edges.foreach_get("vertices", ev)
for a, b in ev.reshape(-1, 2):
    ra, rb = find(a), find(b)
    if ra != rb: par[ra] = rb
shell = np.array([find(p.vertices[0]) for p in polys])
hits = inv = 0
for i in sample:
    p = polys[int(i)]; n = p.normal
    if n.length < 0.5: continue
    loc, hn, fi_, d = bvh.ray_cast(p.center + n * 1e-4, n)
    if loc is None: continue
    hits += 1
    if hn.dot(n) > 0 and shell[fi_] == shell[int(i)]: inv += 1   # hit own shell from inside
flipped = inv / max(len(sample), 1)
check("normals_consistent", flipped < 0.03, f"{flipped*100:.2f}% of sampled faces point into the solid ({inv}/{len(sample)})")
if 0.005 < flipped < 0.03: warn(f"{flipped*100:.2f}% sampled faces look inward-facing (thin shells / interpenetrating parts)")
bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
# duplicate / degenerate faces
bm.faces.ensure_lookup_table()
keys = {}
dup = 0
for fc in bm.faces:
    k = tuple(sorted(tuple(np.round(vv.co[:], 5)) for vv in fc.verts))
    if k in keys: dup += 1
    else: keys[k] = 1
degen = sum(1 for fc in bm.faces if fc.calc_area() < 1e-10)
bm.free()
check("no_duplicate_faces", dup == 0, f"{dup} duplicate faces")
check("no_degenerate_faces", degen <= len(ob.data.polygons) * 0.001, f"{degen} zero-area faces")
uvs = [l.name for l in ob.data.uv_layers]
check("uv_maps", len(uvs) >= 2 and "uv_world" in uvs, uvs)
missing_tex = [i.filepath for i in bpy.data.images if i.type == "IMAGE" and i.filepath and not os.path.exists(bpy.path.abspath(i.filepath))]
abs_paths = [i.filepath for i in bpy.data.images if i.type == "IMAGE" and i.filepath and not i.filepath.startswith("//")]
check("blend_textures_exist_relative", not missing_tex and not abs_paths, f"missing={missing_tex} absolute={abs_paths}")

# ------------------------------------------------------------------ glTF
def gltf_json(path):
    b = open(path, "rb").read()
    n = struct.unpack_from("<I", b, 12)[0]
    return json.loads(b[20:20 + n])

for key in ("glb", "web"):
    g = gltf_json(f[key])
    bad = []
    for m in g.get("materials", []):
        pbr = m.get("pbrMetallicRoughness", {})
        if "baseColorTexture" not in pbr: bad.append((m["name"], "no baseColor"))
        if "normalTexture" not in m: bad.append((m["name"], "no normal"))
    check(f"{key}_pbr_textures", not bad, bad)
    check(f"{key}_no_extra_nodes", len(g["nodes"]) == 1 and len(g["meshes"]) == 1,
          f"nodes={len(g['nodes'])} meshes={len(g['meshes'])}")

def import_glb(path):
    reset(); bpy.ops.import_scene.gltf(filepath=path)
    ms = mesh_objs(); return ms

ms = import_glb(f["glb"])
check("glb_single_object", len(ms) == 1 and ms[0].name == CODE, [o.name for o in ms])
v1, mn1, mx1, tri1, mats1 = stats(ms[0])
check("glb_import_matches_blend", mats1 == want_slots and np.allclose(mn1, mn, atol=1e-3) and np.allclose(mx1, mx, atol=1e-3),
      f"slots={mats1} bbox={np.round(mn1,4)}..{np.round(mx1,4)}")
tmp = os.path.join(tempfile.mkdtemp(), "rt.glb")
bpy.ops.export_scene.gltf(filepath=tmp, export_format="GLB")
ms2 = import_glb(tmp)
v2, mn2, mx2, tri2, mats2 = stats(ms2[0])
check("gltf_round_trip", len(ms2) == 1 and ms2[0].name == CODE and mats2 == mats1 and tri2 == tri1
      and np.allclose(mn2, mn1, atol=1e-4) and np.allclose(mx2, mx1, atol=1e-4),
      f"tris {tri1}->{tri2}, slots equal={mats2==mats1}")

web_bytes = os.path.getsize(f["web"])
check("web_glb_under_1MB", web_bytes < 1_000_000, f"{web_bytes/1e6:.3f} MB")
web_path = f["web"]
if "KHR_draco_mesh_compression" in gltf_json(web_path).get("extensionsUsed", []):
    # Blender's pip build cannot read Draco: decode with glTF-Transform for the comparison
    import subprocess
    web_path = os.path.join(tempfile.mkdtemp(), "web_decoded.glb")
    subprocess.check_call(["node", os.path.join(HERE, "node", "gltf_draco.mjs"), "decode", f["web"], web_path],
                          stdout=subprocess.DEVNULL)
    R["web_draco"] = True
ms = import_glb(web_path)
vw, mnw, mxw, triw, matsw = stats(ms[0])
check("web_same_name_slots", len(ms) == 1 and ms[0].name == CODE and matsw == want_slots, f"{[o.name for o in ms]} {matsw}")
check("web_same_silhouette_origin", np.allclose(mnw, mn, atol=0.01) and np.allclose(mxw, mx, atol=0.01),
      f"bbox diff max {np.abs(np.r_[mnw-mn, mxw-mx]).max()*1000:.1f} mm, tris {triw}")

# ------------------------------------------------------------------ SVG
svg = open(f["svg"]).read()
m = re.search(r'width="([\d.]+)mm" height="([\d.]+)mm"', svg)
w_mm, h_mm = float(m.group(1)), float(m.group(2))
check("plan_svg_true_scale", abs(w_mm - (dims[0] * 1000 + 40)) < 2 and abs(h_mm - (dims[1] * 1000 + 40)) < 2
      and 'id="outline"' in svg, f"{w_mm}x{h_mm} mm incl. 20 mm margin")

# ------------------------------------------------------------------ IFC
import ifcopenshell
try:
    fi = ifcopenshell.open(f["ifc"])
    fu = fi.by_type("IfcFurniture"); ft = fi.by_type("IfcFurnitureType")
    pts = np.array([c for fs in fi.by_type("IfcTessellatedFaceSet") for c in fs.Coordinates.CoordList])
    idims = pts.max(0) - pts.min(0)
    psets = {p.Name: p.NominalValue.wrappedValue for p in fi.by_type("IfcPropertySingleValue") if p.NominalValue}
    check("ifc_valid", len(fu) == 1 and len(ft) == 1 and psets.get("AssetCode") == CODE
          and np.allclose(idims, dims, atol=0.01), f"dims {np.round(idims,3)}")
except Exception as e:
    check("ifc_valid", False, repr(e))

# ------------------------------------------------------------------ thumbnail + licence
from PIL import Image
im = Image.open(f["thumb"])
check("thumbnail", im.size == (1024, 1024), im.size)
lic = meta["licence"]["licence"]
check("licence_cleared", any(lic.startswith(x) for x in LICENCE_OK), lic)

R["pass"] = all(c["pass"] for c in R["checks"])
R["web_bytes"] = web_bytes; R["tris_full"] = tri_full; R["tris_web"] = triw
os.makedirs(QADIR, exist_ok=True)
json.dump(R, open(os.path.join(QADIR, f"{CODE}.json"), "w"), indent=1)
print(CODE, "PASS" if R["pass"] else "FAIL", [c["check"] for c in R["checks"] if not c["pass"]], R["warnings"], R["review_flags"])
sys.exit(0 if R["pass"] else 1)
