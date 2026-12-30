"""Upload library files to Supabase Storage and write a manifest for the files table.
Usage: SUPABASE_URL=... SUPABASE_KEY=... python3 -I tools/upload_supabase.py <asset-library root> <version> <manifest.json> [<batch spec.json>]
With a batch spec, only that batch's item folders and reports/<version>/ scenes are uploaded (plus any
material maps not yet in storage), so unreviewed work from another batch is never published.
  library-web  (public):  *_web.glb, *_thumb.png, *_plan.svg, colourway images (colourways/*.jpg, *_colourways.jpg)
  library-full (private): *.blend, full *.glb, *.ifc, meta.json, textures/*, material maps, room scenes
Object keys equal the repo-relative paths, so catalogue `files` paths resolve in both buckets.
Existing objects are skipped (reported as 'exists'), so re-running is safe. A changed file under an
existing key is NOT replaced: delete the old object first. Verify sizes afterwards (see README)."""
import os, sys, json, hashlib, subprocess, glob, mimetypes

URL, KEY = os.environ["SUPABASE_URL"].rstrip("/"), os.environ["SUPABASE_KEY"]
root, version, manifest_path = sys.argv[1], sys.argv[2], sys.argv[3]
ONLY = {i["code"] for i in json.load(open(sys.argv[4]))["items"]} if len(sys.argv) > 4 else None
CT = {".glb": "model/gltf-binary", ".png": "image/png", ".svg": "image/svg+xml", ".jpg": "image/jpeg",
      ".ifc": "application/x-step", ".blend": "application/x-blender", ".json": "application/json"}
MAT_MAPS = ("_Color.jpg", "_NormalGL.jpg", "_Roughness.jpg", "_AmbientOcclusion.jpg", "_Displacement.jpg", "_Metalness.jpg", "_Opacity.jpg")


def plan():
    out = []
    for d in sorted(glob.glob(os.path.join(root, "library", "*", "*", "*"))):
        code = os.path.basename(d)
        if ONLY is not None and code not in ONLY: continue
        for f in sorted(glob.glob(os.path.join(d, "**", "*"), recursive=True)):
            if os.path.isdir(f) or f.endswith(".blend1"): continue
            rel = os.path.relpath(f, root)
            web = f.endswith(("_web.glb", "_thumb.png", "_plan.svg", "_colourways.jpg")) or "/colourways/" in f
            out.append(("library-web" if web else "library-full", rel, f, code))
    mats = json.load(open(os.path.join(root, "catalogue", "materials_src.json")))
    for code, m in mats.items():
        for f in sorted(f for d_ in [m["src_dir"], *m.get("extra_res_dirs", [])]
                        for f in glob.glob(os.path.join(root, d_, "*.jpg"))):
            if f.endswith(MAT_MAPS):
                out.append(("library-full", f"materials/{code}/{os.path.basename(f)}", f, code))
    for f in sorted(glob.glob(os.path.join(root, "reports", version if ONLY is not None else "*", "*.blend"))):
        out.append(("library-full", os.path.relpath(f, root), f, None))
    return out


rows, failed = [], []
for bucket, key, path, code in plan():
    ext = os.path.splitext(path)[1].lower()
    ct = CT.get(ext) or mimetypes.guess_type(path)[0] or "application/octet-stream"
    r = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", "-X", "POST",
                        f"{URL}/storage/v1/object/{bucket}/{key}",
                        "-H", f"apikey: {KEY}", *([] if KEY.startswith("sb_secret_") else ["-H", f"Authorization: Bearer {KEY}"]),
                        "-H", f"Content-Type: {ct}", "-H", "x-upsert: false",
                        "--data-binary", f"@{path}"], capture_output=True, text=True)
    body, _, status = r.stdout.strip().rpartition("\n")
    # Supabase answers an existing object with HTTP 400 and {"statusCode":"409","error":"Duplicate"}
    if status in ("400", "409") and "Duplicate" in body: status = "exists"
    ok = status in ("200", "exists")
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if ok:
        rows.append({"library_version": version, "relative_path": key, "bucket_id": bucket,
                     "object_key": f"{bucket}/{key}", "sha256": h, "bytes": os.path.getsize(path),
                     "content_type": ct, "model_id": code})
    else:
        failed.append((bucket, key, status))
    print(status, bucket, key, flush=True)
json.dump(rows, open(manifest_path, "w"), indent=1)
print(f"uploaded/verified {len(rows)}, failed {len(failed)}", failed[:10])
