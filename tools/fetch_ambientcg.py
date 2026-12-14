"""Download an ambientCG material (CC0) as a JPG map set at a given resolution.
Usage: python3 -I fetch_ambientcg.py <assetId> <1K|2K|4K> <dest_dir>
Licence: CC0 1.0 (https://docs.ambientcg.com/license/)."""
import json, os, sys, subprocess, zipfile
aid, res, dest = sys.argv[1], sys.argv[2], sys.argv[3]
def get(url, out=None):
    cmd = ["curl", "-sfL", "-m", "300", "-A", "asset-library-fetch/1.0", url]
    if out: subprocess.check_call(cmd + ["-o", out]); return None
    return subprocess.check_output(cmd)
d = json.loads(get(f"https://ambientcg.com/api/v2/full_json?id={aid}&include=downloadData,dimensionsData,tagData"))
a = d["foundAssets"][0]
want = f"{res}-JPG"
dl = [f for c in a["downloadFolders"]["default"]["downloadFiletypeCategories"].values()
      for f in c["downloads"] if f["attribute"] == want][0]
root = os.path.join(dest, aid); os.makedirs(root, exist_ok=True)
z = os.path.join(root, f"{aid}_{want}.zip"); get(dl["fullDownloadPath"], z)
with zipfile.ZipFile(z) as zf:
    for n in zf.namelist():
        if ".." in n or n.startswith("/"): raise SystemExit("unsafe zip entry " + n)
    zf.extractall(os.path.join(root, res))
os.remove(z)
json.dump({"id": aid, "res": res, "license": "CC0 1.0", "license_url": "https://docs.ambientcg.com/license/",
           "source_url": f"https://ambientcg.com/view?id={aid}",
           "dimensionX_cm": a.get("dimensionX"), "dimensionY_cm": a.get("dimensionY"), "tags": a.get("tags")},
          open(os.path.join(root, "source.json"), "w"), indent=1)
print("ok", aid, res, a.get("dimensionX"), a.get("dimensionY"))
