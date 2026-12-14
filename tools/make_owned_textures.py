"""Generate the library's own (non-downloaded) texture sets. Everything here is drawn by
this script, so the result is owned outright (no third-party licence).
Usage: python3 -I tools/make_owned_textures.py <asset-library root>
Writes _sources/owned/<Name>/2K/<Name>_2K-JPG_{Color,NormalGL,Roughness}.jpg + source.json,
using the ambientCG file naming so libpipe.acg_maps() reads them unchanged.

Sets:
  GlassClear001  clear glass (colour/roughness only; transmission is set on the material)
  GlassOpal001   opal (frosted white) glass
  BulbWarm001    warm-white lamp surface (emission is set on the material)
  SaduRug001     original flat-weave rug design in the Sadu tradition (geometric bands,
                 triangles and diamonds in black, madder red, natural white and camel),
                 2000 x 3000 px = 2.0 x 3.0 m at 1 mm per pixel, with woven-thread normal
                 and roughness maps. Not tiling: mapped once over the rug.
"""
import os, sys, json
import numpy as np
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."


def save(name, maps, info):
    d = os.path.join(ROOT, "_sources", "owned", name, "2K"); os.makedirs(d, exist_ok=True)
    for k, a in maps.items():
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(d, f"{name}_2K-JPG_{k}.jpg"), quality=95)
    json.dump({"id": name, "res": "2K", "license": "Owned (made for this library)", "license_url": None,
               "source_url": None, "dimensionX_cm": info["dimX_cm"], "dimensionY_cm": info["dimY_cm"],
               "generator": "tools/make_owned_textures.py", "description": info["desc"]},
              open(os.path.join(ROOT, "_sources", "owned", name, "source.json"), "w"), indent=1)
    print("ok", name)


def flat(n, rgb, rough):
    col = np.zeros((n, n, 3)); col[:] = rgb
    nrm = np.zeros((n, n, 3)); nrm[:] = (128, 128, 255)
    r = np.full((n, n), rough * 255.0)
    return {"Color": col, "NormalGL": nrm, "Roughness": r}


save("GlassClear001", flat(256, (242, 244, 244), 0.03), {"dimX_cm": 50, "dimY_cm": 50, "desc": "clear float glass"})
save("GlassOpal001", flat(256, (236, 234, 228), 0.35), {"dimX_cm": 50, "dimY_cm": 50, "desc": "opal (frosted white) glass"})
save("BulbWarm001", flat(256, (255, 226, 178), 0.25), {"dimX_cm": 50, "dimY_cm": 50, "desc": "warm-white lamp glass"})

# ---------------------------------------------------------------- Sadu rug
rng = np.random.default_rng(7)
W, H = 2000, 3000                       # px, 1 px = 1 mm; rows = y (length), cols = x (width)
BLACK, RED, WHITE, CAMEL, BROWN, ORANGE = (28, 24, 22), (148, 38, 32), (226, 217, 198), (176, 132, 86), (82, 52, 36), (196, 104, 48)
img = np.zeros((H, W, 3)); img[:] = CAMEL
yy, xx = np.mgrid[0:H, 0:W]


def band(y0, y1, c): img[y0:y1, :] = c


def triangles(y0, h, period, c, bg, up=True):
    img[y0:y0 + h, :] = bg
    ry = (yy[y0:y0 + h] - y0) / h
    ph = (xx[y0:y0 + h] % period) / period
    tri = np.abs(ph - 0.5) * 2 < (ry if up else 1 - ry)
    img[y0:y0 + h][tri] = c


def diamonds(y0, h, period, c, bg, inner=None):
    img[y0:y0 + h, :] = bg
    cy = y0 + h / 2
    ry = np.abs(yy[y0:y0 + h] - cy) / (h / 2)
    ph = np.abs((xx[y0:y0 + h] % period) / period - 0.5) * 2
    m = ry + ph < 1.0
    img[y0:y0 + h][m] = c
    if inner is not None:
        img[y0:y0 + h][ry + ph < 0.45] = inner


def checker(y0, h, cell, c1, c2):
    r = ((yy[y0:y0 + h] - y0) // cell + xx[y0:y0 + h] // cell) % 2 == 0
    img[y0:y0 + h][r] = c1; img[y0:y0 + h][~r] = c2


# symmetric layout from both ends towards the centre field
def end_bands(sign):
    seq = [(40, BLACK), (16, WHITE), (24, RED), (16, WHITE), (60, "tri"), (16, WHITE), (36, BLACK),
           (90, "dia"), (36, BLACK), (16, WHITE), (24, "chk"), (16, WHITE), (24, RED)]
    y = 0
    for h, c in seq:
        y0, y1 = (y, y + h) if sign > 0 else (H - y - h, H - y)
        if c == "tri": triangles(y0, h, 60, BLACK, WHITE, up=sign > 0)
        elif c == "dia": diamonds(y0, h, 120, RED, BLACK, inner=WHITE)
        elif c == "chk": checker(y0, h, 12, BLACK, WHITE)
        else: band(y0, y1, c)
        y += h
    return y


e = end_bands(+1); end_bands(-1)
# centre field: alternating plain camel/brown stripes with a central red diamond panel
fy0, fy1 = e, H - e
k = 0
for y in range(fy0, fy1, 110):
    img[y:min(y + 110, fy1), :] = CAMEL if k % 2 == 0 else BROWN
    img[y + 50:min(y + 60, fy1), :] = WHITE if k % 2 == 0 else ORANGE
    k += 1
cy, ch = H // 2, 700
diamonds(cy - ch // 2, ch, W, RED, CAMEL)
d2 = (np.abs(yy - cy) / (ch / 2 * 0.62) + np.abs(xx - W / 2) / (W / 2 * 0.62)) < 1
img[d2] = BLACK
d3 = (np.abs(yy - cy) / (ch / 2 * 0.40) + np.abs(xx - W / 2) / (W / 2 * 0.40)) < 1
img[d3] = WHITE
for dx in (-1, 1):                     # small "eyes" (eyoun) motifs either side
    for dy in (-1, 1):
        ex, ey = W / 2 + dx * 600, cy + dy * 220
        m = (np.abs(yy - ey) / 70 + np.abs(xx - ex) / 70) < 1
        img[m] = WHITE; img[(np.abs(yy - ey) / 30 + np.abs(xx - ex) / 30) < 1] = BLACK
# side selvedge: dark edge binding 15 mm
img[:, :15] = BLACK; img[:, -15:] = BLACK

# --- weave: warp-faced plain weave, warp threads 4 mm along the length, picks 2 mm
warp = 4.0; pick = 2.0
tx = (xx % warp) / warp; ty = (yy % pick) / pick
alt = ((xx // warp + yy // pick) % 2).astype(float)
height = 0.6 * np.sin(np.pi * tx) ** 0.8 * (0.75 + 0.25 * alt) + 0.25 * np.sin(np.pi * ty)
# per-thread tone variation (hand-spun wool), slow abrash along the length
thread = rng.normal(0, 1, W // 4 + 2)[(xx // 4).astype(int)]
abrash = np.sin(yy / 380.0 + 1.3) * 0.5 + np.sin(yy / 97.0) * 0.25
fuzz = rng.normal(0, 1, (H, W))
shade = 1 + 0.045 * thread + 0.035 * abrash + 0.03 * fuzz + 0.10 * (height - 0.5)
col = img * shade[..., None]
# normal map from height (OpenGL, +Y up in texture space)
hgt = height + 0.08 * fuzz
gx = np.zeros_like(hgt); gy = np.zeros_like(hgt)
gx[:, 1:-1] = (hgt[:, 2:] - hgt[:, :-2]) / 2; gy[1:-1, :] = (hgt[2:, :] - hgt[:-2, :]) / 2
s = 1.6
n = np.dstack([-gx * s, gy * s, np.ones_like(hgt)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
nrm = (n * 0.5 + 0.5) * 255
rough = (0.86 + 0.06 * fuzz.clip(-1, 1) - 0.04 * (height - 0.5)) * 255
save("SaduRug001", {"Color": col, "NormalGL": nrm, "Roughness": rough},
     {"dimX_cm": 200, "dimY_cm": 300,
      "desc": "original Sadu-style flat-weave rug design, 2.0 x 3.0 m, mapped once (not tiling)"})
