"""Download a Poly Haven model as glTF + textures at a given resolution.
Usage: python3 -I fetch_polyhaven.py <asset_id> <res: 1k|2k|4k> <dest_dir>
Poly Haven assets are CC0 (https://polyhaven.com/license)."""
import json, os, sys, subprocess
aid, res, dest = sys.argv[1], sys.argv[2], sys.argv[3]
def get(url, out=None):
    cmd = ["curl", "-sfL", "-m", "300", "-A", "asset-library-fetch/1.0", url]
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        subprocess.check_call(cmd + ["-o", out]); return None
    return subprocess.check_output(cmd)
files = json.loads(get(f"https://api.polyhaven.com/files/{aid}"))
info = json.loads(get(f"https://api.polyhaven.com/info/{aid}"))
g = files["gltf"][res]["gltf"]
root = os.path.join(dest, aid, res)
get(g["url"], os.path.join(root, os.path.basename(g["url"])))
for rel, f in g["include"].items():
    get(f["url"], os.path.join(root, rel))
json.dump({"id": aid, "info": info, "res": res, "license": "CC0 1.0",
           "license_url": "https://polyhaven.com/license",
           "source_url": f"https://polyhaven.com/a/{aid}"},
          open(os.path.join(dest, aid, "source.json"), "w"), indent=1)
print("ok", aid, res)
