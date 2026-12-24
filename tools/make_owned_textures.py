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
import os, sys, json, math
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


# ================================================================ batch 03 (bedroom)
save("Mirror001", flat(256, (232, 234, 233), 0.02), {"dimX_cm": 50, "dimY_cm": 50, "desc": "silvered mirror glass"})


def normal_from(hgt, s):
    gx = np.zeros_like(hgt); gy = np.zeros_like(hgt)
    gx[:, 1:-1] = (hgt[:, 2:] - hgt[:, :-2]) / 2; gy[1:-1, :] = (hgt[2:, :] - hgt[:-2, :]) / 2
    n = np.dstack([-gx * s, gy * s, np.ones_like(hgt)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return (n * 0.5 + 0.5) * 255


# ---------------------------------------------------------------- wool loop-pile rug, tonal border
rng = np.random.default_rng(11)
W, H = 2000, 3000
yy, xx = np.mgrid[0:H, 0:W]
FIELD, BORDER = np.array((214, 202, 182)), np.array((158, 138, 114))
d_edge = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
border = ((d_edge >= 110) & (d_edge < 150)).astype(float)
col = FIELD * (1 - border[..., None]) + BORDER * border[..., None]
# loops: rows of 4 mm, loops 3.5 mm along the row, offset every other row
row = yy % 4; loop = (xx + 2 * ((yy // 4) % 2)) % 4
hgt = np.sin(np.pi * (row + 0.5) / 4) * np.sin(np.pi * (loop + 0.5) / 4)
yarn = rng.normal(0, 1, (H // 4 + 1, W // 4 + 1))[yy // 4, xx // 4]      # heathered yarn, per loop
fuzz = rng.normal(0, 1, (H, W))
cloud = np.sin(xx / 260.0 + 0.7) * np.sin(yy / 310.0) * 0.5 + np.sin((xx + yy) / 170.0) * 0.3
shade = 1 + 0.05 * yarn + 0.02 * fuzz + 0.02 * cloud + 0.12 * (hgt - 0.5)
save("WoolRug001", {"Color": col * shade[..., None], "NormalGL": normal_from(hgt + 0.15 * fuzz, 1.2),
                    "Roughness": (0.92 + 0.04 * fuzz.clip(-1, 1)) * 255 + 0 * hgt},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "loop-pile wool rug, oatmeal field with tonal taupe border, 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- braided jute round rug
rng = np.random.default_rng(12)
N = 1500
yy, xx = np.mgrid[0:N, 0:N]
r = np.hypot(xx - N / 2, yy - N / 2); th = np.arctan2(yy - N / 2, xx - N / 2)
ring_w = 24.0                                               # mm per braid ring (spiral)
t = (r + ring_w * th / (2 * np.pi)) / ring_w                # spiral coordinate
ring = np.floor(t); u = t - ring                            # across the braid 0..1
# strands: an integer count per coil so the pattern is continuous across the spiral seam
K = np.round(2 * np.pi * np.maximum(ring, 1) * ring_w / 9.0)
phase = K * (th + np.pi) / (2 * np.pi)
strand = (phase + (u > 0.5) * 0.5 + np.where(u > 0.5, -1, 1) * u * 1.2) % 1.0   # chevron strands
hgt = np.sin(np.pi * u) ** 0.7 * (0.6 + 0.4 * np.sin(np.pi * strand))
JUTE = np.array((176, 142, 96))
knots = rng.normal(0, 1, int(r.max() / ring_w) + 3)              # coil-to-coil tone, smooth in radius
tone = np.interp(r / ring_w, np.arange(len(knots)), knots)
fib = rng.normal(0, 1, (N, N))
shade = 1 + 0.05 * tone + 0.06 * fib + 0.22 * (hgt - 0.5)
col = JUTE * shade[..., None]
save("JuteRound001", {"Color": col, "NormalGL": normal_from(hgt + 0.1 * fib, 2.0),
                      "Roughness": (0.88 + 0.05 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 150, "dimY_cm": 150, "desc": "braided jute round rug, spiral braid 24 mm, diameter 1.5 m, mapped once"})

# ---------------------------------------------------------------- abstract canvas (original artwork)
rng = np.random.default_rng(13)
W, H = 800, 1000                                            # mm = px
yy, xx = np.mgrid[0:H, 0:W].astype(float)
col = np.zeros((H, W, 3)); col[:] = (226, 214, 194)         # primed linen ground
paint = np.zeros((H, W))
shapes = [((300, 330), (230, 170), (176, 108, 72), 0.3), ((520, 620), (250, 210), (122, 84, 60), -0.4),
          ((250, 740), (170, 140), (196, 160, 112), 0.1), ((560, 260), (120, 110), (92, 72, 58), 0.6),
          ((420, 470), (330, 60), (210, 186, 150), -0.15)]
for (cx, cy), (ax, ay), c, rot in shapes:
    dx, dy = xx - cx, yy - cy
    X = dx * np.cos(rot) + dy * np.sin(rot); Y = -dx * np.sin(rot) + dy * np.cos(rot)
    ang = np.arctan2(Y, X)
    wob = 1 + 0.06 * np.sin(3 * ang + rng.uniform(0, 6)) + 0.03 * np.sin(7 * ang + rng.uniform(0, 6))
    m = np.clip(((1 - np.hypot(X / ax, Y / ay) / wob) * 25), 0, 1)
    # brush drag: noise stretched along the stroke direction (not periodic)
    nz = rng.normal(0, 1, (30, 260)).astype(np.float32)           # long along x, narrow across
    big = np.asarray(Image.fromarray(nz, mode="F").resize((2400, 2400), Image.BICUBIC))
    drag = big[np.clip(Y + 1200, 0, 2399).astype(int), np.clip(X + 1200, 0, 2399).astype(int)]
    streak = 1 + 0.025 * drag + 0.015 * rng.normal(0, 1, (H, W))
    col = col * (1 - m[..., None]) + np.array(c) * streak[..., None] * m[..., None]
    paint = np.maximum(paint, m * (0.6 + 0.25 * drag))
weave = (np.sin(xx * np.pi / 0.9) * np.sin(yy * np.pi / 0.9)) * 0.5 + 0.5
hgt = paint * 0.8 + weave * 0.25 * (1 - paint)
col = col * (1 + 0.04 * (weave[..., None] - 0.5))
save("Canvas001", {"Color": col, "NormalGL": normal_from(hgt, 1.0), "Roughness": (0.78 - 0.18 * paint) * 255},
     {"dimX_cm": 80, "dimY_cm": 100, "desc": "original abstract painting in warm earth tones on linen canvas, 0.8 x 1.0 m, mapped once"})

# ================================================================ batch 04 (dining, home office)
# ---------------------------------------------------------------- flat-weave herringbone rug, 2.5 x 3.5 m
rng = np.random.default_rng(21)
W, H = 2000, 2800                                   # 1 px = 1.25 mm  -> 2.5 x 3.5 m, mapped once
yy, xx = np.mgrid[0:H, 0:W]
mm_x, mm_y = xx * 1.25, yy * 1.25
# herringbone: 30 mm columns, diagonal twill alternating direction per column
colw = 30.0
cidx = np.floor(mm_x / colw); sgn = np.where(cidx % 2 == 0, 1.0, -1.0)
diag = (mm_y + sgn * (mm_x % colw)) / 6.0           # 6 mm twill pitch
tw = 0.5 + 0.5 * np.sin(2 * np.pi * diag)
IVORY, GREY = np.array((214, 208, 196)), np.array((132, 128, 122))
col = GREY + (IVORY - GREY) * (0.25 + 0.5 * tw[..., None])
d_edge = np.minimum(np.minimum(mm_x, 2500 - mm_x), np.minimum(mm_y, 3500 - mm_y))
band = ((d_edge >= 70) & (d_edge < 85)).astype(float)[..., None]           # 15 mm ivory inset line
edge = (d_edge < 20).astype(float)[..., None]                               # 20 mm charcoal binding
col = col * (1 - band) + IVORY * 1.04 * band
col = col * (1 - edge) + np.array((70, 68, 66)) * edge
pick = (mm_y % 2.0) / 2.0                                                   # weft picks 2 mm
hgt = 0.6 * tw + 0.4 * np.sin(np.pi * pick)
fib = rng.normal(0, 1, (H, W))
yarn = rng.normal(0, 1, (H // 3 + 1, W // 3 + 1))[yy // 3, xx // 3]
shade = 1 + 0.04 * yarn + 0.03 * fib + 0.10 * (hgt - 0.5)
save("FlatWeaveRug001", {"Color": col * shade[..., None], "NormalGL": normal_from(hgt + 0.12 * fib, 1.4),
                         "Roughness": (0.90 + 0.04 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 250, "dimY_cm": 350, "desc": "flat-weave wool rug, grey/ivory herringbone with ivory inset line and charcoal binding, 2.5 x 3.5 m, mapped once"})

# ---------------------------------------------------------------- low-pile charcoal wool rug, 1.7 x 2.4 m
rng = np.random.default_rng(22)
W, H = 1700, 2400                                   # 1 px = 1 mm
yy, xx = np.mgrid[0:H, 0:W]
FIELD, LINE = np.array((84, 82, 80)), np.array((196, 188, 172))
d_edge = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
line = ((d_edge >= 120) & (d_edge < 132)).astype(float)[..., None]
col = FIELD * (1 - line) + LINE * line
tuft = rng.normal(0, 1, (H // 3 + 1, W // 3 + 1))[yy // 3, xx // 3]        # cut-pile tufts 3 mm
fib = rng.normal(0, 1, (H, W))
cloud = np.sin(xx / 210.0 + 1.3) * np.sin(yy / 260.0) * 0.5 + np.sin((xx - yy) / 150.0) * 0.3
hgt = 0.5 + 0.25 * tuft + 0.15 * fib
shade = 1 + 0.05 * tuft + 0.03 * fib + 0.025 * cloud
save("WoolRug002", {"Color": col * shade[..., None], "NormalGL": normal_from(hgt, 0.9),
                    "Roughness": (0.94 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 170, "dimY_cm": 240, "desc": "low cut-pile wool rug, charcoal field with ivory inset line, 1.7 x 2.4 m, mapped once"})

# ================================================================ batch 05 (children's bedroom)
# ---------------------------------------------------------------- satin painted finishes (lacquered MDF / birch)
def paint(name, rgb, seed, desc):
    r_ = np.random.default_rng(seed); n = 1024
    peel = r_.normal(0, 1, (n // 8 + 1, n // 8 + 1))
    peel = np.asarray(Image.fromarray(peel.astype(np.float32), mode="F").resize((n, n), Image.BICUBIC))
    fine = r_.normal(0, 1, (n, n))
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 + 0.006 * peel[..., None] + 0.004 * fine[..., None])
    save(name, {"Color": col, "NormalGL": normal_from(0.3 * peel + 0.02 * fine, 0.12),
                "Roughness": (0.42 + 0.03 * peel.clip(-2, 2)) * 255},
         {"dimX_cm": 50, "dimY_cm": 50, "desc": desc})


paint("PaintWhite001", (236, 233, 226), 51, "white satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintSage001", (160, 172, 146), 52, "sage green satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintBlush001", (222, 190, 178), 53, "dusty blush satin lacquer, slight orange-peel, 0.5 m tile")

# ---------------------------------------------------------------- rainbow arc rug, 1.4 x 2.0 m (low-pile wool)
rng = np.random.default_rng(54)
W, H = 1400, 2000
yy, xx = np.mgrid[0:H, 0:W]
FIELD = np.array((226, 216, 198))
col = np.zeros((H, W, 3)) + FIELD
cx, cy = W / 2, H * 0.66                              # arcs centred, opening towards the near end
r = np.hypot(xx - cx, yy - cy)
bands = [(560, 470, (196, 142, 112)), (470, 380, (214, 176, 120)), (380, 290, (168, 172, 140)), (290, 200, (166, 182, 192)), (200, 110, (214, 186, 176))]
upper = yy <= cy
for ro, ri, c in bands:
    m = (r <= ro) & (r > ri) & upper
    col[m] = c
base = (yy > cy) & (yy < cy + 30) & (np.abs(xx - cx) <= 560)  # flat foot line under the arcs
col[base] = (150, 128, 108)
d_edge = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col[d_edge < 14] = (196, 184, 164)
tuft = rng.normal(0, 1, (H // 3 + 1, W // 3 + 1))[yy // 3, xx // 3]
fib = rng.normal(0, 1, (H, W))
hgt = 0.5 + 0.25 * tuft + 0.15 * fib
shade = 1 + 0.045 * tuft + 0.03 * fib
save("KidsRug001", {"Color": col * shade[..., None], "NormalGL": normal_from(hgt, 0.9),
                    "Roughness": (0.94 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 140, "dimY_cm": 200, "desc": "low-pile wool rug, five muted rainbow arcs on an ivory field, 1.4 x 2.0 m, mapped once"})

# ---------------------------------------------------------------- three children's prints, 300 x 400 mm, 2 px/mm
def paper(H, W, seed):
    r_ = np.random.default_rng(seed); g = r_.normal(0, 1, (H, W))
    return g


def save_print(name, col, g, desc):
    save(name, {"Color": col * (1 + 0.012 * g[..., None]), "NormalGL": normal_from(0.08 * g, 1.0),
                "Roughness": (0.86 + 0.02 * g.clip(-1, 1)) * 255},
         {"dimX_cm": 30, "dimY_cm": 40, "desc": desc})


W, H = 600, 800
yy, xx = np.mgrid[0:H, 0:W]; yy = H - 1 - yy        # y up
PAPER = np.array((240, 234, 222))
# 1: sun over rolling hills
col = np.zeros((H, W, 3)) + PAPER
for k, (amp, base_, c) in enumerate(((40, 300, (196, 186, 150)), (55, 220, (168, 172, 140)), (35, 140, (130, 146, 122)))):
    hill = base_ + amp * np.sin(xx / W * np.pi * (1.4 + 0.5 * k) + k)
    col[yy < hill] = c
sun = np.hypot(xx - W * 0.62, yy - H * 0.62) < 95
col[sun] = (222, 150, 96)
save_print("KidsPrint001", col, paper(H, W, 61), "original print: sun over three rolling hills, muted palette, 300 x 400 mm")
# 2: stacked rainbow
col = np.zeros((H, W, 3)) + PAPER
r = np.hypot(xx - W / 2, yy - 250)
for ro, ri, c in ((240, 195, (196, 142, 112)), (195, 150, (214, 176, 120)), (150, 105, (168, 172, 140)), (105, 60, (166, 182, 192))):
    col[(r <= ro) & (r > ri) & (yy >= 250)] = c
save_print("KidsPrint002", col, paper(H, W, 62), "original print: four-band rainbow, muted palette, 300 x 400 mm")
# 3: mountains and moon
col = np.zeros((H, W, 3)) + np.array((214, 222, 226))
for k, (cxm, hgt_, c) in enumerate(((180, 420, (150, 160, 170)), (420, 360, (120, 132, 146)), (300, 260, (96, 108, 122)))):
    col[(yy < hgt_ - np.abs(xx - cxm) * 1.1) & (yy < 600)] = c
moon = (np.hypot(xx - 430, yy - 640) < 55) & ~(np.hypot(xx - 452, yy - 655) < 50)
col[moon] = (238, 224, 186)
save_print("KidsPrint003", col, paper(H, W, 63), "original print: three mountains under a crescent moon, muted palette, 300 x 400 mm")

# ================================================================ batch 06 (entrance, modern classic)
def _pile(H, W, seed, tuft=3):
    """Cut-pile wool: per-tuft tone + fine fibre noise (not periodic)."""
    r_ = np.random.default_rng(seed)
    tuftn = r_.normal(0, 1, (H // tuft + 1, W // tuft + 1))
    yy_, xx_ = np.mgrid[0:H, 0:W]
    t = tuftn[yy_ // tuft, xx_ // tuft]; f = r_.normal(0, 1, (H, W))
    cl = np.asarray(Image.fromarray(r_.normal(0, 1, (H // 120 + 2, W // 120 + 2)).astype(np.float32), mode="F")
                    .resize((W, H), Image.BICUBIC))
    return t, f, cl


# ---------------------------------------------------------------- classic bordered runner, 0.8 x 2.5 m
W, H = 800, 2500
yy, xx = np.mgrid[0:H, 0:W]
IVORY, NAVY, GOLD, STONE = np.array((222, 212, 190)), np.array((44, 52, 78)), np.array((178, 146, 88)), np.array((204, 192, 168))
d = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col = np.zeros((H, W, 3)) + IVORY
# field trellis: tone-on-tone quatrefoil lattice, 100 mm pitch
u = ((xx - W / 2) % 100) / 100 - 0.5; v = ((yy - H / 2) % 100) / 100 - 0.5
quat = np.minimum(np.hypot(np.abs(u) - 0.25, v), np.hypot(u, np.abs(v) - 0.25))
col[(np.abs(quat - 0.18) < 0.025) & (d > 150)] = STONE
col[(d >= 30) & (d < 130)] = NAVY                           # main border
col[((d >= 42) & (d < 48)) | ((d >= 112) & (d < 118))] = GOLD   # guard lines inside the border
# border motif: small gold diamonds along the border centre line
along = np.where((xx >= 30) & (xx < W - 30) & ((yy < 130) | (yy >= H - 130)), xx, yy)
across = d - 80
dia = (np.abs(((along % 60) - 30)) + np.abs(across) * 1.4) < 16
col[(d >= 55) & (d < 105) & dia] = GOLD
col[(d >= 140) & (d < 146)] = NAVY                          # thin inner frame line
tn, fb, cl = _pile(H, W, 64)
shade = 1 + 0.035 * tn + 0.03 * fb.clip(-2, 2) + 0.010 * cl
save("ClassicRunner001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.25 * tn + 0.2 * fb, 0.8),
                          "Roughness": (0.95 + 0.02 * fb.clip(-1, 1)) * 255},
     {"dimX_cm": 80, "dimY_cm": 250, "desc": "cut-pile wool runner, ivory field with tone-on-tone quatrefoil trellis, navy border with gold guard lines and diamonds, 0.8 x 2.5 m, mapped once"})

# ---------------------------------------------------------------- round medallion rug, diameter 2.0 m
N = 2000
yy, xx = np.mgrid[0:N, 0:N]
r = np.hypot(xx - N / 2, yy - N / 2); th = np.arctan2(yy - N / 2, xx - N / 2)
col = np.zeros((N, N, 3)) + NAVY
rose = 330 * (1 + 0.16 * np.cos(8 * th))                  # eight-lobed central medallion
col[r < rose] = IVORY
col[(r < rose) & (r > rose - 14)] = GOLD
inner = 150 * (1 + 0.22 * np.cos(8 * th + np.pi / 8))
col[r < inner] = NAVY; col[r < inner * 0.55] = GOLD
col[(np.abs(r - 560) < 4)] = GOLD                           # field ring line
for k in range(16):                                         # small ivory leaves around the field ring
    a = k * np.pi / 8
    lx, ly = N / 2 + 560 * np.cos(a), N / 2 + 560 * np.sin(a)
    q = ((xx - lx) * np.cos(a) + (yy - ly) * np.sin(a)) / 46, (-(xx - lx) * np.sin(a) + (yy - ly) * np.cos(a)) / 18
    col[(q[0] ** 2 + q[1] ** 2) < 1] = IVORY
col[(r >= 880) & (r < 975)] = IVORY                         # border band
col[((r >= 892) & (r < 898)) | ((r >= 957) & (r < 963))] = GOLD
lobe = (np.abs(((th / np.pi * 36) % 2) - 1) + np.abs(r - 927.5) / 22) < 0.75
col[(r >= 905) & (r < 950) & lobe] = NAVY
col[r >= 975] = NAVY                                        # binding (outside the rug is trimmed)
tn, fb, cl = _pile(N, N, 65)
shade = 1 + 0.035 * tn + 0.03 * fb.clip(-2, 2) + 0.010 * cl
save("MedallionRound001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.25 * tn + 0.2 * fb, 0.8),
                           "Roughness": (0.95 + 0.02 * fb.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 200, "desc": "cut-pile wool round rug, navy field, ivory eight-lobed medallion with gold outline, leaf ring, ivory border band, diameter 2.0 m, mapped once"})

# ---------------------------------------------------------------- coir door mat, 0.6 x 0.9 m
W, H = 600, 900
rng6 = np.random.default_rng(66)
yy, xx = np.mgrid[0:H, 0:W]
fib = rng6.normal(0, 1, (H, W))
streak = np.asarray(Image.fromarray(rng6.normal(0, 1, (H // 2, W // 18)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
tuftn = rng6.normal(0, 1, (H // 5 + 1, W // 5 + 1))[yy // 5, xx // 5]
hgt = 0.5 * tuftn + 0.35 * streak + 0.35 * fib
COIR = np.array((150, 108, 62))
col = COIR * (1 + 0.10 * tuftn + 0.08 * streak + 0.10 * fib.clip(-2, 2))[..., None]
d = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col[d < 8] = (46, 42, 38)                                   # black PVC backing edge
save("CoirMat001", {"Color": col, "NormalGL": normal_from(hgt, 2.5), "Roughness": (0.97 + 0.02 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 60, "dimY_cm": 90, "desc": "natural coir bristle door mat on black PVC backing, 0.6 x 0.9 m, mapped once"})

# ================================================================ batch 07 (living, bohemian)
def _blur(a, k):
    """Cheap separable box blur (wraps), for soft strand profiles."""
    for ax in (0, 1):
        a = sum(np.roll(a, s, axis=ax) for s in range(-k, k + 1)) / (2 * k + 1)
    return a


# ---------------------------------------------------------------- Vienna cane webbing, tileable 96 mm
# Six-way open weave: vertical and horizontal strand pairs plus two diagonals, leaving octagonal holes.
N = 1024; P = 128                                          # 8 cells per tile -> 12 mm cell, 0.094 mm/px
yy, xx = np.mgrid[0:N, 0:N]
rngc = np.random.default_rng(71)
def strand(c, half):                                       # distance-to-centre profile of periodic strands
    d = np.abs(((c + P / 2) % P) - P / 2)
    return np.clip(1 - (d / half) ** 2, 0, None)
s_v = np.maximum(strand(xx - 50, 9), strand(xx - 78, 9))    # vertical pair
s_h = np.maximum(strand(yy - 50, 9), strand(yy - 78, 9))    # horizontal pair
s_d1 = strand((xx + yy) / np.sqrt(2) * np.sqrt(2), 11)      # diagonals through the cell corners
s_d2 = strand((xx - yy), 11)
hgt = np.maximum.reduce([s_v * 0.9, s_h * 1.0, s_d1 * 0.8, s_d2 * 0.75])
alpha = (hgt > 0.02).astype(np.float64)
fib_x = np.asarray(Image.fromarray(rngc.normal(0, 1, (N, N // 16)).astype(np.float32), mode="F").resize((N, N), Image.BICUBIC))
fib_y = fib_x.T
which = np.argmax(np.stack([s_v * 0.9, s_h, s_d1 * 0.8, s_d2 * 0.75]), axis=0)
fib = np.where(which == 0, fib_y, np.where(which == 1, fib_x, 0.5 * (fib_x + fib_y)))
CANE = np.array((206, 168, 112))
col = CANE * (0.78 + 0.22 * hgt[..., None]) * (1 + 0.05 * fib[..., None])
col[alpha < 0.5] = (60, 48, 36)                            # unseen (clipped), dark to avoid edge halos
save("CaneWebbing001", {"Color": col, "NormalGL": normal_from(hgt * 1.2 + 0.03 * fib, 3.0),
                        "Roughness": (0.62 - 0.12 * hgt + 0.03 * fib) * 255, "Opacity": alpha * 255},
     {"dimX_cm": 9.6, "dimY_cm": 9.6, "desc": "natural rattan cane webbing (Vienna weave), open octagonal holes, tileable 96 mm, with opacity map"})

# ---------------------------------------------------------------- kilim flat-weave rug, 2.0 x 3.0 m
W, H = 2000, 3000
yy, xx = np.mgrid[0:H, 0:W]
RUST, OCHRE, INDIGO, CREAM, BRICK, OLIVE = (np.array(c) for c in ((156, 72, 46), (198, 146, 64), (52, 60, 92), (226, 212, 184), (122, 50, 38), (118, 112, 68)))
col = np.zeros((H, W, 3)) + RUST
d = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
# field: three stacked stepped lozenge medallions along the centre line
for k, cy in enumerate((H * 0.28, H * 0.5, H * 0.72)):
    u = np.abs(xx - W / 2) // 24 * 24; v = np.abs(yy - cy) // 24 * 24      # 24 mm steps (weft stepping)
    q = u / 520 + v / 380
    col[q < 1.0] = CREAM; col[q < 0.86] = INDIGO; col[q < 0.70] = OCHRE; col[q < 0.52] = BRICK; col[q < 0.30] = CREAM
    col[q < 0.14] = INDIGO
    hook = (np.abs(q - 0.93) < 0.035) & (((u + v) // 48) % 2 == 0)
    col[hook] = BRICK
# corner half-lozenges
for cx, cy in ((0, 0), (W, 0), (0, H), (W, H)):
    q = (np.abs(xx - cx) // 24 * 24) / 420 + (np.abs(yy - cy) // 24 * 24) / 420
    col[(q < 1) & (d >= 260)] = OCHRE; col[(q < 0.6) & (d >= 260)] = INDIGO
# borders: cream band with running zigzag, indigo guards
col[(d >= 60) & (d < 250)] = CREAM
along = np.where((yy < 250) | (yy >= H - 250), xx, yy) // 20 * 20
zz = 155 + 55 * (np.abs(((along / 110) % 2) - 1) * 2 - 1)
col[(d >= 60) & (d < 250) & (np.abs(d - zz) < 26)] = RUST
col[(d >= 60) & (d < 250) & (np.abs(d - zz) < 10)] = OLIVE
col[((d >= 60) & (d < 82)) | ((d >= 228) & (d < 250))] = INDIGO
col[d < 60] = BRICK
rngk = np.random.default_rng(72)
abrash = np.asarray(Image.fromarray(rngk.normal(0, 1, (H // 60 + 2, 3)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
weft = np.sin(yy * np.pi / 2.5) * 0.5 + 0.5                 # 5 mm weft picks
warp = np.sin(xx * np.pi / 3.0) * 0.5 + 0.5
fib = rngk.normal(0, 1, (H, W))
shade = 1 + 0.05 * abrash + 0.06 * (weft - 0.5) + 0.025 * fib.clip(-2, 2)
save("KilimRug001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.5 * weft + 0.15 * warp + 0.1 * fib, 1.2),
                     "Roughness": (0.93 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original kilim flat-weave design: rust field, three stepped lozenge medallions in indigo, ochre, brick and cream, zigzag cream border, wool, 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- Beni Ourain-style shag rug, 1.6 x 2.3 m
W, H = 1600, 2300
yy, xx = np.mgrid[0:H, 0:W]
rngb = np.random.default_rng(73)
IV = np.array((226, 218, 200)); INK = np.array((52, 48, 44))
# hand-drawn diamond lattice: lines wobble and vary in width
wob = np.asarray(Image.fromarray(rngb.normal(0, 1, (H // 90 + 2, W // 90 + 2)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
u = (xx + 22 * wob) / 400; v = (yy + 18 * np.roll(wob, 300, 0)) / 560
l1 = np.abs(((u + v) % 1) - 0.5); l2 = np.abs(((u - v) % 1) - 0.5)
width = 0.018 + 0.006 * np.roll(wob, 500, 1)
line = (np.maximum(l1, l2) > 0.5 - width)                # near either diagonal family
d = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
line &= d > 70
tuft = rngb.normal(0, 1, (H // 6 + 1, W // 6 + 1))[yy // 6, xx // 6]
clump = np.asarray(Image.fromarray(rngb.normal(0, 1, (H // 25 + 2, W // 25 + 2)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
fib = rngb.normal(0, 1, (H, W))
col = np.where(line[..., None], INK, IV).astype(np.float64)
shade = 1 + 0.07 * clump + 0.05 * tuft + 0.05 * fib.clip(-2, 2)
save("BeniOurain001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.8 * clump + 0.5 * tuft + 0.3 * fib, 2.2),
                       "Roughness": (0.97 + 0.02 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 160, "dimY_cm": 230, "desc": "original Beni Ourain-style deep-pile wool design: ivory shag with a hand-drawn charcoal diamond lattice, 1.6 x 2.3 m, mapped once"})

# ---------------------------------------------------------------- mud-cloth style cotton, tileable 400 mm
N = 1024; s = N / 400                                       # px per mm
yy, xx = np.mgrid[0:N, 0:N]
rngm = np.random.default_rng(74)
CHAR, CRM = np.array((54, 50, 46)), np.array((214, 202, 178))
col = np.zeros((N, N, 3)) + CHAR
row = (yy // (N // 8)); ly = (yy % (N // 8)) - N // 16      # 8 motif rows of 50 mm
jit = rngm.normal(0, 1, (8, 32))
lx = (xx % (N // 16)) - N // 32
cx = xx // (N // 16)
m = np.zeros((N, N), bool)
for r_ in range(8):
    R = row == r_; j = jit[r_][cx % 32] * 1.2
    kind = r_ % 4
    if kind == 0:   m |= R & (np.abs(ly + j) < 2.2 * s) & (np.abs(lx) < 9 * s)                       # dashes
    elif kind == 1: m |= R & (np.hypot(lx, ly + j) < 3.6 * s)                                          # dots
    elif kind == 2: m |= R & ((np.abs(np.abs(lx) - np.abs(ly + j)) < 1.6 * s) & (np.abs(lx) < 8 * s))  # crosses
    else:           m |= R & (np.abs(ly) < 1.4 * s)                                                   # continuous line
col[m] = CRM
wv = (np.sin(xx * np.pi / 2.0) + np.sin(yy * np.pi / 2.0)) * 0.25 + 0.5
fib = rngm.normal(0, 1, (N, N))
dye = np.asarray(Image.fromarray(rngm.normal(0, 1, (18, 18)).astype(np.float32), mode="F").resize((N, N), Image.BICUBIC))
shade = 1 + 0.06 * (wv - 0.5) + 0.03 * fib.clip(-2, 2) + 0.03 * dye
save("MudCloth001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.4 * wv + 0.1 * fib, 1.2),
                     "Roughness": (0.9 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 40, "dimY_cm": 40, "desc": "original mud-cloth style print on cotton: cream dashes, dots, crosses and lines on charcoal, tileable 400 mm"})

# ---------------------------------------------------------------- boho print, 500 x 700 mm
W, H = 1000, 1400
yy, xx = np.mgrid[0:H, 0:W]; yy = H - 1 - yy
PAPER2 = np.array((236, 226, 206))
col = np.zeros((H, W, 3)) + PAPER2
cxp = W / 2
for k, c in enumerate(((176, 92, 60), (210, 160, 104), (142, 120, 86), (226, 196, 150))):   # nested arches
    rr = 360 - k * 70; base_ = 260
    arch_ = ((np.abs(xx - cxp) < rr) & (yy > base_) & (yy < base_ + 520 - k * 40)) | (np.hypot(xx - cxp, yy - (base_ + 520 - k * 40)) < rr)
    col[arch_ & (yy > base_)] = c
sun = np.hypot(xx - cxp, yy - 1100) < 110
col[sun] = (196, 120, 70)
col[(yy < 260) & (yy > 230)] = (120, 92, 66)               # ground line
g = paper(H, W, 75)
save("BohoPrint001", {"Color": col * (1 + 0.015 * g[..., None]), "NormalGL": normal_from(0.08 * g, 1.0),
                      "Roughness": (0.86 + 0.02 * g.clip(-1, 1)) * 255},
     {"dimX_cm": 50, "dimY_cm": 70, "desc": "original print: nested arches in terracotta, ochre and sand under a low sun, 500 x 700 mm"})

# ================================================================ batch 08 (master bedroom, modern)
paint("PaintCharcoal001", (58, 58, 60), 81, "charcoal matt-satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintGreige001", (196, 189, 178), 82, "greige satin lacquer, slight orange-peel, 0.5 m tile")
save("GlassBronze001", flat(256, (150, 128, 104), 0.04), {"dimX_cm": 50, "dimY_cm": 50, "desc": "bronze-tinted (smoked) float glass"})

# ---------------------------------------------------------------- modern abstract rug, 2.4 x 3.4 m (hand-tufted wool, low cut pile)
rng = np.random.default_rng(84)
W, H = 1200, 1700                                     # 1 px = 2 mm
yy, xx = np.mgrid[0:H, 0:W]
IVORY, GREIGE, CHAR, CARAMEL = np.array((222, 214, 200)), np.array((178, 168, 154)), np.array((70, 68, 66)), np.array((168, 122, 84))
col = np.zeros((H, W, 3)) + IVORY
# two large overlapping soft-edged arcs and a band, slightly hand-drawn
wob = np.sin(yy / 37.0) * 3 + np.sin(xx / 53.0) * 3
r1 = np.hypot(xx - 260, yy - 520) + wob
col[(r1 > 380) & (r1 < 470)] = GREIGE
r2 = np.hypot(xx - 980, yy - 1260) + wob
col[(r2 > 300) & (r2 < 345)] = CHAR
col[(r2 < 220)] = GREIGE
band = (np.abs((xx * 0.55 + yy) - 1150 + wob) < 42)
col[band] = CARAMEL
col[(np.hypot(xx - 300, yy - 1350) + wob) < 90] = CHAR
tuft = rng.normal(0, 1, (H // 2 + 1, W // 2 + 1))[yy // 2, xx // 2]
fib = rng.normal(0, 1, (H, W))
shade = 1 + 0.045 * tuft + 0.03 * fib
save("ModernRug001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.5 + 0.25 * tuft + 0.15 * fib, 0.9),
                      "Roughness": (0.94 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 240, "dimY_cm": 340, "desc": "original modern rug design: ivory field with greige and charcoal arcs and a caramel diagonal band, low cut pile, 2.4 x 3.4 m, mapped once"})

# ---------------------------------------------------------------- continuous line portrait, 600 x 800 mm
W, H = 1200, 1600
yy, xx = np.mgrid[0:H, 0:W]; yy = H - 1 - yy
col = np.zeros((H, W, 3)) + np.array((238, 232, 220))
t = np.linspace(0, 1, 6000)
# one continuous stroke: a profile face and shoulder, drawn as a parametric curve
px = 600 + 260 * np.sin(2 * np.pi * t) * np.cos(3 * np.pi * t) + 90 * np.sin(7 * np.pi * t)
py = 820 + 420 * np.cos(2 * np.pi * t) * (0.7 + 0.3 * np.sin(5 * np.pi * t)) - 120 * t
ink = np.zeros((H, W))
for x_, y_ in zip(px.astype(int), py.astype(int)):
    ink[max(y_ - 4, 0):y_ + 4, max(x_ - 4, 0):x_ + 4] = 1
ink = _blur(ink, 3)
col = col * (1 - ink[..., None] * 0.92) + np.array((24, 22, 22)) * ink[..., None] * 0.92
col[(np.hypot(xx - 820, yy - 1180) < 120)] = (196, 140, 98)          # terracotta sun accent
g = paper(H, W, 85)
save("LineArt001", {"Color": col * (1 + 0.012 * g[..., None]), "NormalGL": normal_from(0.08 * g, 1.0),
                    "Roughness": (0.86 + 0.02 * g.clip(-1, 1)) * 255},
     {"dimX_cm": 60, "dimY_cm": 80, "desc": "original print: single continuous black line on warm white with a terracotta circle, 600 x 800 mm"})

# ---------------------------------------------------------------- tonal blocks abstract, 600 x 800 mm
col = np.zeros((H, W, 3)) + np.array((226, 218, 204))
blocks = (((80, 120, 700, 820), (92, 88, 84)), ((520, 600, 1120, 1380), (176, 162, 142)), ((300, 960, 900, 1500), (206, 192, 172)), ((760, 220, 1110, 560), (150, 112, 82)))
for (x0, y0, x1, y1), c in blocks:
    m_ = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
    col[m_] = col[m_] * 0.15 + np.array(c) * 0.85
g = paper(H, W, 86)
drag = _blur(np.random.default_rng(87).normal(0, 1, (H, W)), 6)
save("ToneBlocks001", {"Color": col * (1 + 0.03 * drag[..., None] + 0.012 * g[..., None]), "NormalGL": normal_from(0.3 * drag + 0.08 * g, 1.0),
                       "Roughness": (0.80 + 0.04 * drag.clip(-1, 1)) * 255},
     {"dimX_cm": 60, "dimY_cm": 80, "desc": "original painting: overlapping tonal blocks in charcoal, greige, sand and caramel, 600 x 800 mm"})

# ================================================================ batch 09 (doors)
paint("PaintSky001", (172, 198, 214), 91, "pale sky-blue satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintTeal001", (44, 88, 92), 92, "deep teal satin enamel, slight orange-peel, 0.5 m tile")
paint("PaintTerracotta001", (178, 98, 70), 93, "terracotta chalky satin paint, slight orange-peel, 0.5 m tile")
# chalkboard paint: near-black green, very matt, faint chalk haze
r_ = np.random.default_rng(94); n = 1024
haze = _blur(r_.normal(0, 1, (n, n)), 18); fine_ = r_.normal(0, 1, (n, n))
col = np.zeros((n, n, 3)) + np.array((44, 50, 48)) * (1 + 0.05 * haze[..., None] + 0.01 * fine_[..., None])
save("PaintChalk001", {"Color": col, "NormalGL": normal_from(0.05 * fine_, 0.1), "Roughness": (0.9 + 0.03 * haze.clip(-1, 1)) * 255},
     {"dimX_cm": 50, "dimY_cm": 50, "desc": "chalkboard paint, matt near-black green, 0.5 m tile"})
paint("PaintBlack001", (30, 30, 32), 95, "black matt powder coat (steel / aluminium), slight orange-peel, 0.5 m tile")

# ================================================================ batch 10 (living, warm contemporary)
def _fft_conv(a, k):
    """Periodic (tiling) convolution of a with kernel k."""
    K = np.zeros_like(a); kh, kw = k.shape; K[:kh, :kw] = k
    K = np.roll(K, (-(kh // 2), -(kw // 2)), axis=(0, 1))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * np.fft.fft2(K)))


# ---------------------------------------------------------------- boucle, ivory, tileable 0.2 m (1 px = 0.2 mm)
r_ = np.random.default_rng(101); n = 1024
yk, xk = np.mgrid[-14:15, -14:15]; rk = np.hypot(xk, yk)
loops = np.zeros((n, n))
for rad, cnt in ((7.5, 5200), (10.5, 3600), (5.0, 4200)):           # three loop sizes, 1.0 to 2.1 mm
    pts = np.zeros((n, n)); idx = r_.integers(0, n, (cnt, 2)); pts[idx[:, 0], idx[:, 1]] = r_.uniform(0.6, 1.0, cnt)
    ring = np.exp(-((rk - rad) / 1.6) ** 2)
    loops += _fft_conv(pts, ring)
loops = (loops - loops.mean()) / loops.std()
base_ = _fft_conv(r_.normal(0, 1, (n, n)), np.ones((9, 9)) / 81)
hgt = np.tanh(0.8 * loops) + 0.3 * base_ / base_.std()
col = np.zeros((n, n, 3)) + np.array((228, 220, 204)) * (1 + 0.06 * hgt[..., None])
save("Boucle001", {"Color": col, "NormalGL": normal_from(hgt, 1.4), "Roughness": (0.93 - 0.03 * np.tanh(hgt)) * 255},
     {"dimX_cm": 20, "dimY_cm": 20, "desc": "boucle upholstery (looped yarn), ivory, tileable 0.2 m"})

# ---------------------------------------------------------------- warm wool rug 2.0 x 3.0 m: ivory field, sand double border, hand-knotted
r_ = np.random.default_rng(102)
W, H = 1000, 1500                                     # 1 px = 2 mm
yy, xx = np.mgrid[0:H, 0:W]
IVORY, SAND, CLAY = np.array((226, 216, 198)), np.array((196, 172, 138)), np.array((170, 120, 90))
wob = np.sin(yy / 41.0) * 1.5 + np.sin(xx / 57.0) * 1.5
dist = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy)) + wob    # px from the edge
col = np.zeros((H, W, 3)) + IVORY
col[(dist > 60) & (dist < 85)] = SAND
col[(dist > 100) & (dist < 106)] = CLAY
abrash = _blur(r_.normal(0, 1, (H // 4 + 1, W // 4 + 1)), 6)[yy // 4, xx // 4]          # gentle colour drift of hand-spun wool
knot = r_.normal(0, 1, (H, W))
col = col * (1 + 0.012 * abrash[..., None] / abrash.std() + 0.02 * knot[..., None])
save("WarmRug001", {"Color": col, "NormalGL": normal_from(0.35 * knot + 0.2 * (dist < 4), 0.9), "Roughness": (0.95 + 0.02 * knot.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original rug design: ivory hand-knotted wool field with a sand band and a fine clay line inside the border, 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- abstract arches painting, 900 x 1200 mm
W, H = 1200, 1600
yy, xx = np.mgrid[0:H, 0:W]; yy = H - 1 - yy                          # y up
col = np.zeros((H, W, 3)) + np.array((234, 226, 212))
drag = _blur(np.random.default_rng(103).normal(0, 1, (H, W)), 5)
for (cx, r0, top, c) in ((420, 300, 1080, (184, 112, 78)), (760, 230, 900, (210, 180, 140)), (560, 160, 700, (120, 98, 80))):
    inside = ((np.abs(xx - cx) < r0) & (yy < top - r0)) | (np.hypot(xx - cx, yy - (top - r0)) < r0)
    inside &= yy > 220
    col[inside] = col[inside] * 0.12 + np.array(c) * 0.88
col[(yy > 180) & (yy < 222)] = (150, 112, 82)                          # ground line
col[np.hypot(xx - 900, yy - 1320) < 90] = (196, 148, 92)              # ochre sun
g = paper(H, W, 104)
save("ArchArt001", {"Color": col * (1 + 0.035 * drag[..., None] + 0.01 * g[..., None]), "NormalGL": normal_from(0.35 * drag + 0.08 * g, 1.0),
                    "Roughness": (0.82 + 0.04 * drag.clip(-1, 1)) * 255},
     {"dimX_cm": 90, "dimY_cm": 120, "desc": "original painting: overlapping arches in terracotta, sand and umber with an ochre sun on warm white, 900 x 1200 mm"})

# ---------------------------------------------------------------- rice paper (lamp shades), tileable 0.3 m
r_ = np.random.default_rng(105); n = 1024
fib = np.zeros((n, n))
for k in range(900):                                                   # long thin fibres
    x0, y0 = r_.integers(0, n, 2); ang = r_.uniform(0, np.pi); L_ = r_.integers(40, 160)
    t_ = np.arange(L_); xs_ = (x0 + t_ * np.cos(ang)).astype(int) % n; ys_ = (y0 + t_ * np.sin(ang)).astype(int) % n
    fib[ys_, xs_] += 1
fib = _blur(fib, 1); cloud = _blur(r_.normal(0, 1, (n, n)), 20)
col = np.zeros((n, n, 3)) + np.array((238, 232, 218)) * (1 + 0.012 * cloud[..., None] / cloud.std() - 0.10 * fib[..., None].clip(0, 1))
save("RicePaper001", {"Color": col, "NormalGL": normal_from(0.3 * fib, 0.6), "Roughness": np.full((n, n), 0.88 * 255)},
     {"dimX_cm": 30, "dimY_cm": 30, "desc": "mulberry (rice) paper with long fibres, warm white, tileable 0.3 m"})

# ================================================================ batch 11 (bedroom, bohemian)
# ---------------------------------------------------------------- vintage-look faded rug 2.0 x 3.0 m (1 px = 2 mm)
r_ = np.random.default_rng(111)
W, H = 1000, 1500
yy, xx = np.mgrid[0:H, 0:W]
ROSE, RUSTV, IND, SANDV, CRM = (np.array(c, float) for c in ((176, 110, 98), (150, 74, 56), (64, 74, 98), (200, 170, 130), (222, 204, 178)))
dist = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col = np.zeros((H, W, 3)) + ROSE
col[dist < 120] = IND; col[(dist >= 120) & (dist < 128)] = CRM; col[dist < 112] = IND
# border: small stepped rosettes on indigo
bu = (np.where(np.minimum(xx, W - 1 - xx) < np.minimum(yy, H - 1 - yy), yy, xx) % 90) - 45
bv = (np.minimum(dist, 112) - 60)
col[(np.abs(bu) + np.abs(bv) < 26) & (dist < 112)] = RUSTV
col[(np.abs(bu) + np.abs(bv) < 12) & (dist < 112)] = CRM
col[(dist > 18) & (dist < 24)] = CRM; col[(dist > 96) & (dist < 102)] = CRM
# central stepped medallion and corner spandrels
u = np.abs(xx - W / 2) // 10 * 10; v = np.abs(yy - H / 2) // 10 * 10
q = u / 300 + v / 420
col[(q < 1.0) & (dist >= 128)] = RUSTV; col[(q < 0.84) & (dist >= 128)] = SANDV; col[(q < 0.66) & (dist >= 128)] = IND
col[(q < 0.46) & (dist >= 128)] = RUSTV; col[(q < 0.22) & (dist >= 128)] = CRM
hooks = (np.abs(q - 1.07) < 0.03) & (((u + v) // 40) % 2 == 0) & (dist >= 128)
col[hooks] = IND
cu = np.minimum(xx - 128, W - 129 - xx); cv = np.minimum(yy - 128, H - 129 - yy)
spand = (cu >= 0) & (cv >= 0) & (cu / 220 + cv / 220 < 1)
col[spand] = SANDV; col[spand & (cu / 220 + cv / 220 < 0.6)] = RUSTV
# vintage wash: faded, warm, low-pile wear patches showing the pale foundation
fade = np.asarray(Image.fromarray(_blur(r_.normal(0, 1, (H // 10, W // 10)), 3).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
fade = fade + 0.35 * _blur(r_.normal(0, 1, (H, W)), 3) * fade.std() / 0.2; fade /= fade.std()
col = col * (0.86 + 0.05 * fade[..., None]) + np.array((236, 214, 190)) * 0.14
wear = (fade > 1.3).astype(float) * _blur(r_.uniform(0, 1, (H, W)), 1)
col = col * (1 - 0.35 * wear[..., None]) + np.array((226, 210, 186)) * 0.35 * wear[..., None]
knot = r_.normal(0, 1, (H, W))
col = col * (1 + 0.03 * knot[..., None])
save("VintageRug001", {"Color": col, "NormalGL": normal_from(0.3 * knot - 0.4 * wear, 0.8), "Roughness": (0.93 + 0.02 * knot.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original rug design: faded rose field, stepped rust and indigo medallion, rosette border, with sun-faded wash and worn low-pile patches; 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- striped cotton flat-weave rug 1.2 x 1.8 m (1 px = 1.5 mm)
r_ = np.random.default_rng(112)
W, H = 800, 1200
yy, xx = np.mgrid[0:H, 0:W]
stripes = [((236, 226, 206), 70), ((178, 92, 58), 14), ((236, 226, 206), 26), ((206, 156, 70), 8), ((236, 226, 206), 26), ((60, 56, 52), 4),
           ((236, 226, 206), 40), ((178, 92, 58), 30), ((236, 226, 206), 22)]
seq = []
for c, h in stripes: seq += [c] * h
seq = seq + seq[::-1]
row = np.array([seq[int(y / H * len(seq)) % len(seq)] for y in range(H)], float)
col = np.repeat(row[:, None, :], W, axis=1)
weave = (np.sin(xx * np.pi / 2.0) * np.sin(yy * np.pi / 2.0))                   # 3 mm plain-weave ridges
slub = _blur(r_.normal(0, 1, (H, W)), 2); slub /= slub.std()
col = col * (1 + 0.04 * weave[..., None] + 0.03 * slub[..., None])
save("StripeRug001", {"Color": col, "NormalGL": normal_from(0.6 * weave + 0.2 * slub, 1.0), "Roughness": (0.9 + 0.03 * slub.clip(-1, 1)) * 255},
     {"dimX_cm": 120, "dimY_cm": 180, "desc": "original design: hand-loomed cotton flat-weave, cream with rust, ochre and charcoal stripes across the width, 1.2 x 1.8 m, mapped once"})

# ---------------------------------------------------------------- woven tapestry 600 x 900 mm (1 px = 0.75 mm)
r_ = np.random.default_rng(113)
W, H = 800, 1200
yy, xx = np.mgrid[0:H, 0:W]; yu = H - 1 - yy
CR, RU, MU, SA, UM = (np.array(c, float) for c in ((230, 216, 192), (168, 82, 52), (206, 150, 60), (196, 168, 128), (104, 76, 58)))
col = np.zeros((H, W, 3)) + CR
col[yu < 300] = SA
hill = 300 + 90 * np.sin(xx / W * np.pi * 1.3 + 0.4)
col[(yu < hill) & (yu >= 300 - 1)] = RU
hill2 = 230 + 60 * np.sin(xx / W * np.pi * 2.1 + 2.0)
col[yu < hill2] = UM
col[np.hypot(xx - 400, yu - 760) < 170] = MU
for k, rr in enumerate((210, 236, 262)):                                       # sun rays as woven rings
    ring = np.abs(np.hypot(xx - 400, yu - 760) - rr) < 6
    col[ring & (yu > hill)] = RU if k % 2 == 0 else MU
loop = (yu > 1060) & (((xx // 10) + (yu // 10)) % 2 == 0)                    # soumak-style band at the top
col[loop] = UM
weft = np.sin(yy * np.pi / 2.2) ** 2                                         # horizontal weft rows
wool = _blur(r_.normal(0, 1, (H, W)), 1)
col = col * (0.9 + 0.12 * weft[..., None] + 0.04 * wool[..., None])
save("Tapestry001", {"Color": col, "NormalGL": normal_from(1.1 * weft + 0.4 * wool + 0.8 * loop, 1.3), "Roughness": np.full((H, W), 0.95 * 255)},
     {"dimX_cm": 60, "dimY_cm": 90, "desc": "original woven wall tapestry: sun over rust and umber hills on cream, wool weft texture with a looped top band, 600 x 900 mm"})

# ---------------------------------------------------------------- art print 'Desert hills', 500 x 700 mm
W, H = 1000, 1400
yy, xx = np.mgrid[0:H, 0:W]; yu = H - 1 - yy
col = np.zeros((H, W, 3)) + np.array((236, 226, 208))
layers = ((0.52, 70, 1.1, 0.3, (214, 176, 138)), (0.42, 60, 1.7, 1.9, (190, 128, 92)), (0.31, 50, 1.3, 3.1, (150, 92, 66)), (0.20, 40, 2.3, 0.8, (98, 74, 60)))
for base_, amp_, fr, ph, c in layers:
    col[yu < H * base_ + amp_ * np.sin(xx / W * np.pi * fr + ph)] = c
col[np.hypot(xx - 640, yu - 1010) < 120] = (206, 148, 84)
col[(yu < 90)] = (236, 226, 208)                                             # white margin at the foot of the print
g = paper(H, W, 114)
grain = _blur(np.random.default_rng(114).normal(0, 1, (H, W)), 1)
save("HillsPrint001", {"Color": col * (1 + 0.02 * g[..., None] + 0.015 * grain[..., None]), "NormalGL": normal_from(0.1 * g, 1.0), "Roughness": np.full((H, W), 0.85 * 255)},
     {"dimX_cm": 50, "dimY_cm": 70, "desc": "original print: layered desert hills in sand, terracotta and umber under an ochre sun, matt giclee paper, 500 x 700 mm"})

# ---------------------------------------------------------------- candle wax, ivory, tileable 0.1 m
r_ = np.random.default_rng(115); n = 512
mott = _blur(r_.normal(0, 1, (n, n)), 12); mott /= mott.std()
col = np.zeros((n, n, 3)) + np.array((236, 226, 202)) * (1 + 0.012 * mott[..., None])
save("CandleWax001", {"Color": col, "NormalGL": normal_from(0.05 * mott, 1.0), "Roughness": (0.55 + 0.04 * mott.clip(-1, 1)) * 255},
     {"dimX_cm": 10, "dimY_cm": 10, "desc": "ivory pillar-candle wax (paraffin / soy), soft satin surface, tileable 0.1 m (subsurface set on the material)"})

# ================================================================ batch 12 (bedroom, modern classic)
# ---------------------------------------------------------------- transitional medallion rug 2.4 x 3.4 m (1 px = 2 mm)
r_ = np.random.default_rng(121)
W, H = 1200, 1700
yy, xx = np.mgrid[0:H, 0:W]
IVT, SLB, CHP, GRY, DSB = (np.array(c, float) for c in ((226, 218, 202), (150, 162, 172), (196, 174, 136), (178, 174, 166), (108, 122, 136)))
dist = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col = np.zeros((H, W, 3)) + IVT
# border: soft slate band with a scrolling vine (sine stem and paired leaves) in champagne
band = (dist >= 40) & (dist < 150)
col[band] = SLB
along = np.where(np.minimum(xx, W - 1 - xx) < np.minimum(yy, H - 1 - yy), yy, xx).astype(float)
acr = dist - 95.0
stem = np.abs(acr - 26 * np.sin(along / 70 * np.pi)) < 3.2
col[band & stem] = CHP
ph = (along % 140) / 140.0
for k, s in ((0.25, 1), (0.75, -1)):
    lu = (along - (np.floor(along / 140) * 140 + k * 140)) / 22.0; lv = (acr - s * 34) / 11.0
    col[band & (lu ** 2 + lv ** 2 < 1)] = CHP
col[((dist >= 30) & (dist < 36)) | ((dist >= 160) & (dist < 166))] = CHP
col[(dist >= 176) & (dist < 180)] = GRY
# field: lobed central medallion (outline drawing only, transitional) and quarter medallions in the corners
u = (xx - W / 2) / 250.0; v = (yy - H / 2) / 330.0
rr = np.hypot(u, v); th = np.arctan2(v, u)
lobe = 1 + 0.07 * np.cos(8 * th) + 0.03 * np.cos(16 * th)
col[(np.abs(rr - lobe) < 0.022) & (dist > 180)] = DSB
col[(np.abs(rr - 0.72 * lobe) < 0.014) & (dist > 180)] = CHP
col[(rr < 0.42 * (1 + 0.15 * np.cos(4 * th))) & (dist > 180)] = SLB
col[(rr < 0.20) & (dist > 180)] = CHP
for cx_, cy_ in ((180, 180), (W - 181, 180), (180, H - 181), (W - 181, H - 181)):
    q = np.hypot((xx - cx_) / 260.0, (yy - cy_) / 260.0); tq = np.arctan2(yy - cy_, xx - cx_)
    m = (np.abs(q - (1 + 0.1 * np.cos(8 * tq))) < 0.03) & (dist > 180)
    col[m] = DSB
    col[(q < 0.45) & (dist > 180)] = GRY
# field trellis: faint tone-on-tone lattice
lat = (np.abs(((xx + yy) % 120) - 60) < 2) | (np.abs(((xx - yy) % 120) - 60) < 2)
col[lat & (dist > 180) & (rr > 1.15 * lobe)] = col[lat & (dist > 180) & (rr > 1.15 * lobe)] * 0.94
# distressed wash: low-contrast abrash bands along the length and a slight overall fade
abr = np.asarray(Image.fromarray(r_.normal(0, 1, (H // 60 + 2, 3)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
tn, fb, cl = _pile(H, W, 122)
col = col * (1 + 0.025 * abr[..., None] + 0.03 * tn[..., None] + 0.025 * fb.clip(-2, 2)[..., None] + 0.012 * cl[..., None])
col = col * 0.93 + np.array((232, 226, 214)) * 0.07
save("TransRug001", {"Color": col, "NormalGL": normal_from(0.25 * tn + 0.2 * fb, 0.8), "Roughness": (0.94 + 0.02 * fb.clip(-1, 1)) * 255},
     {"dimX_cm": 240, "dimY_cm": 340, "desc": "original transitional rug design: ivory field, lobed outline medallion in slate blue and champagne, quarter medallions in the corners, slate border with a scrolling champagne vine, soft abrash wash; hand-tufted wool and viscose, 2.4 x 3.4 m, mapped once"})

# ---------------------------------------------------------------- silk-look abstract rug 2.0 x 3.0 m (1 px = 2 mm)
r_ = np.random.default_rng(122)
W, H = 1000, 1500
yy, xx = np.mgrid[0:H, 0:W]
def _up(n_y, n_x):
    a = np.asarray(Image.fromarray(r_.normal(0, 1, (n_y, n_x)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
    return a / a.std()
base = 0.8 * _up(6, 4) + 0.35 * _up(18, 12)
warp = _up(10, 7)
vein = np.abs(np.sin((xx * 0.008 + yy * 0.004) + 1.6 * warp + 0.8 * base))
veins = _blur(np.exp(-(vein / 0.10) ** 2), 3) * (0.45 + 0.4 * np.clip(warp, -1, 1))
IV2, SIL, TAU = np.array((232, 228, 220)), np.array((176, 178, 180)), np.array((150, 136, 124))
mix = np.clip(0.6 + 0.25 * base, 0, 1)[..., None]
col = IV2 * mix + SIL * (1 - mix)
col = col * (1 - 0.7 * veins[..., None]) + TAU * 0.7 * veins[..., None]
dist = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col[dist < 10] = SIL * 0.9                                                    # bound edge
# viscose pile: sheen streaks along the pile lay (y) and fine fibre noise
sheen = _blur(r_.normal(0, 1, (H // 6 + 1, W)), 2)[np.minimum(yy // 6, H // 6), xx]; sheen /= sheen.std()
fib = r_.normal(0, 1, (H, W))
col = col * (1 + 0.03 * sheen[..., None] + 0.02 * fib.clip(-2, 2)[..., None])
save("SilkRug001", {"Color": col, "NormalGL": normal_from(0.15 * fib + 0.3 * sheen, 0.6), "Roughness": (0.58 - 0.08 * sheen.clip(-1.5, 1.5) + 0.02 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original abstract rug design: ivory and silver-grey cloud ground with soft taupe veining, viscose (art-silk) cut pile with directional sheen; 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- botanical print 400 x 550 mm (1 px = 0.5 mm)
r_ = np.random.default_rng(123)
W, H = 800, 1100
yy, xx = np.mgrid[0:H, 0:W].astype(float)
PAPER, INK, WASH = np.array((236, 228, 210)), np.array((92, 70, 52)), np.array((150, 156, 118))
col = np.zeros((H, W, 3)) + PAPER
ink = np.zeros((H, W)); wash = np.zeros((H, W))
# arching stem from the foot, drawn as a polyline with paired elliptical leaves
t = np.linspace(0, 1, 400)
sx = 400 + 120 * np.sin(t * 2.4) - 60 * t; sy = 980 - 800 * t
for k in range(len(t) - 1):
    d2 = (xx - sx[k]) ** 2 + (yy - sy[k]) ** 2
    if k % 4 == 0: ink[d2 < (4.0 - 2.5 * t[k]) ** 2] = 1
for j, tk in enumerate(np.linspace(0.08, 0.92, 13)):
    i = int(tk * 399); dx, dy = sx[i + 1] - sx[i], sy[i + 1] - sy[i]; a0 = math.atan2(dy, dx)
    for s in (-1, 1):
        a = a0 + s * (0.9 - 0.3 * tk); L = 150 * (1 - 0.55 * tk) + 12 * r_.random(); Wd = L * 0.26
        cx_, cy_ = sx[i] + math.cos(a) * L * 0.55, sy[i] + math.sin(a) * L * 0.55
        lu = ((xx - cx_) * math.cos(a) + (yy - cy_) * math.sin(a)) / (L / 2)
        lv = (-(xx - cx_) * math.sin(a) + (yy - cy_) * math.cos(a)) / Wd
        lv2 = lv / np.clip(1 - lu ** 2, 1e-3, None) ** 0.5
        inside = (lu ** 2 + lv ** 2) < 1
        wash[inside] = np.maximum(wash[inside], 0.55 + 0.25 * lu[inside])
        ink[(np.abs(lu ** 2 + lv ** 2 - 1) < 0.05)] = 1                     # outline
        ink[inside & (np.abs(lv) < 0.035)] = 1                              # midrib
        for vk in np.linspace(-0.6, 0.6, 5):                                 # side veins
            ink[inside & (np.abs(lv - 0.9 * (lu - vk)) < 0.03) & (lv > 0)] = 0.6
            ink[inside & (np.abs(lv + 0.9 * (lu - vk)) < 0.03) & (lv < 0)] = 0.6
# title block: three thin ruled lines and a row of short 'script' marks (no legible text)
for yl in (1030, 1048):
    ink[(np.abs(yy - yl) < 1.0) & (xx > 250) & (xx < 550)] = 0.7
marks = (np.abs(yy - 1039) < 4) & (xx > 300) & (xx < 500) & (((xx // 9) % 3) != 0)
ink[marks] = 0.5
plate = (np.minimum(np.minimum(xx - 40, W - 41 - xx), np.minimum(yy - 40, H - 41 - yy)))
ink[(plate >= 0) & (plate < 1.5)] = 0.35                                   # plate mark
wash = _blur(wash, 3)
g = paper(H, W, 124); fox = _blur(r_.normal(0, 1, (H, W)), 20); fox /= fox.std()
col = col * (1 - 0.35 * wash[..., None]) + WASH * 0.35 * wash[..., None]
col = col * (1 - 0.85 * ink[..., None]) + INK * 0.85 * ink[..., None]
col = col * (1 + 0.015 * g[..., None] - 0.012 * np.clip(fox, 0, None)[..., None])
save("BotanicalPrint001", {"Color": col, "NormalGL": normal_from(0.08 * g, 1.0), "Roughness": np.full((H, W), 0.86 * 255)},
     {"dimX_cm": 40, "dimY_cm": 55, "desc": "original print: botanical study of a leafy branch, sepia ink line with a sage wash on cream etching paper, plate mark, 400 x 550 mm"})

# ================================================================ batch 13 (home office, Scandinavian)
def _tile_noise(r_, n, sigma):
    """Periodic (tiling) smooth noise, unit std, feature size ~sigma px."""
    k = np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / sigma) ** 2))
    a = _fft_conv(r_.normal(0, 1, (n, n)), np.outer(k, k))
    return a / a.std()


def felt(name, rgb, seed, desc):
    """Pressed wool felt: cloudy fibre density, fine hair speckle, fully matt. Tiles at 0.5 m."""
    r_ = np.random.default_rng(seed); n = 1024
    cloud = _tile_noise(r_, n, 18); mid = _tile_noise(r_, n, 4); fine = r_.normal(0, 1, (n, n))
    hair = np.zeros((n, n))
    for _ in range(9000):                                                   # short surface fibres
        x0, y0 = r_.integers(0, n, 2); a = r_.uniform(0, np.pi); L = r_.integers(6, 18)
        for s in range(L):
            hair[int(y0 + s * np.sin(a)) % n, int(x0 + s * np.cos(a)) % n] += 1
    hair = _fft_conv(hair, np.outer(*(2 * [np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / 0.8) ** 2))])))
    hair = (hair - hair.mean()) / hair.std()
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 + 0.035 * cloud[..., None] + 0.025 * mid[..., None] + 0.03 * np.clip(hair, -2, 3)[..., None] + 0.015 * fine[..., None])
    save(name, {"Color": col, "NormalGL": normal_from(0.6 * mid + 0.35 * hair + 0.2 * cloud, 0.5),
                "Roughness": (0.95 + 0.02 * fine.clip(-1, 1)) * 255},
         {"dimX_cm": 50, "dimY_cm": 50, "desc": desc})


felt("FeltGrey001", (150, 150, 148), 131, "pressed wool felt, mid grey melange, 0.5 m tile")
felt("FeltCharcoal001", (70, 70, 72), 132, "pressed wool felt, charcoal, 0.5 m tile")

# ---------------------------------------------------------------- natural cork, 0.3 m tile (1 px = 0.3 mm)
r_ = np.random.default_rng(133); n = 1024
gran = np.zeros((n, n)); tone = np.zeros((n, n))
cy_, cx_ = r_.integers(0, n, (2, 2600)); rad = r_.uniform(5, 16, 2600); tv = r_.normal(0, 1, 2600)
yy, xx = np.mgrid[0:n, 0:n]
for y0, x0, rr, t_ in zip(cy_, cx_, rad, tv):                                # agglomerated granules
    ys = slice(max(y0 - 17, 0), min(y0 + 17, n)); xs = slice(max(x0 - 17, 0), min(x0 + 17, n))
    d = np.hypot(yy[ys, xs] - y0, xx[ys, xs] - x0) / rr
    m = d < 1
    gran[ys, xs][m] = np.maximum(gran[ys, xs][m], 1 - d[m] ** 2); tone[ys, xs][m] = t_
pores = (r_.random((n, n)) < 0.004).astype(float); pores = _fft_conv(pores, np.outer(*(2 * [np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / 1.4) ** 2))])))
pores /= pores.max()
CORK = np.array((176, 128, 84))
col = np.zeros((n, n, 3)) + CORK * (1 + 0.10 * tone[..., None] + 0.08 * (gran[..., None] - 0.5)) * (1 - 0.55 * pores[..., None])
save("Cork001", {"Color": col, "NormalGL": normal_from(0.8 * gran - 1.2 * pores, 0.7), "Roughness": (0.82 + 0.06 * pores) * 255},
     {"dimX_cm": 30, "dimY_cm": 30, "desc": "agglomerated natural cork board, 0.3 m tile"})

# ---------------------------------------------------------------- Scandinavian flat-weave rug 2.0 x 3.0 m (1 px = 2 mm)
r_ = np.random.default_rng(134)
W, H = 1000, 1500
yy, xx = np.mgrid[0:H, 0:W]
IVR, CHA, SGE, SND = (np.array(c, float) for c in ((228, 222, 208), (64, 64, 66), (150, 162, 140), (204, 184, 150)))
col = np.zeros((H, W, 3)) + IVR
dist = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
# woven field: rows of stepped (pixel-stair) diamonds outlined in charcoal, every second row with a sage core
cell = 100; sx, sy = (xx - 50) % cell - cell / 2, (yy - 50) % (cell * 1.3) - cell * 0.65
step = 6
dd = np.abs(np.floor(sx / step)) * step / 50.0 + np.abs(np.floor(sy / step)) * step / 65.0
row = ((yy - 50) // (cell * 1.3)).astype(int)
inner = (dist > 110)
col[inner & (np.abs(dd - 0.80) < 0.06)] = CHA
col[inner & (dd < 0.32) & (row % 2 == 0)] = SGE
col[inner & (dd < 0.32) & (row % 2 == 1)] = SND
# border: plain ivory band framed by two charcoal lines, short weft stripes at both ends
col[((dist >= 60) & (dist < 68)) | ((dist >= 96) & (dist < 102))] = CHA
ends = (np.minimum(yy, H - 1 - yy) < 40) & ((np.minimum(yy, H - 1 - yy) // 8) % 2 == 0)
col[ends] = SND
# weave: weft-faced plain weave, 3 mm picks along y; slight hand-loomed irregularity
pick = np.sin(yy * np.pi / 1.5 + 0.4 * np.sin(xx / 23.0)) * 0.5 + 0.5
warp = np.sin(xx * np.pi / 2.5) * 0.5 + 0.5
irr = np.asarray(Image.fromarray(r_.normal(0, 1, (H // 25 + 2, 8)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
fib = r_.normal(0, 1, (H, W))
col = col * (1 + 0.05 * (pick[..., None] - 0.5) + 0.02 * irr[..., None] + 0.02 * fib.clip(-2, 2)[..., None])
save("ScandiRug001", {"Color": col, "NormalGL": normal_from(0.9 * pick + 0.25 * warp + 0.1 * fib, 0.9), "Roughness": (0.92 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original Scandinavian flat-weave rug design: ivory wool with rows of stepped charcoal-outlined diamonds with alternating sage and sand cores, double-line border and striped ends; hand-loomed wool, 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- cut-paper shapes print 500 x 700 mm (1 px = 0.5 mm)
r_ = np.random.default_rng(135)
W, H = 1000, 1400
yy, xx = np.mgrid[0:H, 0:W].astype(float); yy = H - 1 - yy
col = np.zeros((H, W, 3)) + np.array((236, 230, 218))
shadow = np.zeros((H, W))
def _shape(mask, c):
    global col
    sh = np.roll(np.roll(mask, 6, 0), -4, 1) & ~mask                         # cut-paper drop shadow
    shadow[sh] = 1
    col[mask] = c
arch_ = ((np.abs(xx - 380) < 230) & (yy < 760) & (yy > 180)) | ((np.hypot(xx - 380, yy - 760) < 230) & (yy >= 760))
_shape(arch_, (150, 162, 140))                                              # sage arch
_shape(np.hypot(xx - 650, yy - 1010) < 150, (214, 172, 104))               # ochre sun
leaf_u = (xx - 640) / 150.0; leaf_v = (yy - 470) / 300.0
_shape((leaf_u ** 2 / np.clip(1 - leaf_v ** 2, 1e-3, None) < 0.35) & (np.abs(leaf_v) < 1), (58, 74, 92))   # ink-blue leaf
_shape((np.abs(yy - 175) < 10) & (xx > 140) & (xx < 860), (64, 64, 66))   # charcoal ground line
shadow = _blur(shadow, 3)
g = paper(H, W, 136)
col = col * (1 - 0.18 * shadow[..., None]) * (1 + 0.012 * g[..., None])
save("CutPaperPrint001", {"Color": col, "NormalGL": normal_from(0.08 * g, 1.0), "Roughness": np.full((H, W), 0.85 * 255)},
     {"dimX_cm": 50, "dimY_cm": 70, "desc": "original print: cut-paper shapes, a sage arch, ochre sun and ink-blue leaf over a charcoal ground line on warm white, 500 x 700 mm"})


# ================================================================ batch 14 (dining, Scandinavian)
# ---------------------------------------------------------------- striped flat-weave dining rug 2.4 x 3.4 m (1 px = 2 mm)
r_ = np.random.default_rng(141)
W, H = 1200, 1700
yy, xx = np.mgrid[0:H, 0:W]
IVR, CHA, OAT_, SGE = (np.array(c, float) for c in ((230, 224, 210), (70, 70, 72), (196, 182, 156), (148, 160, 140)))
col = np.zeros((H, W, 3)) + IVR
dist = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
# field: wide oat bands and pairs of fine charcoal pinstripes across the width, a single sage band near each end
v = yy % 170
col[(v >= 20) & (v < 70)] = OAT_
col[((v >= 100) & (v < 104)) | ((v >= 112) & (v < 116))] = CHA
ends = np.minimum(yy, H - 1 - yy)
col[(ends >= 60) & (ends < 90)] = SGE
col[ends < 20] = CHA                                                       # bound charcoal ends
col[(np.minimum(xx, W - 1 - xx) < 10)] = CHA                              # charcoal side binding
pick = np.sin(yy * np.pi / 1.4 + 0.35 * np.sin(xx / 19.0)) * 0.5 + 0.5
warp = np.sin(xx * np.pi / 2.2) * 0.5 + 0.5
irr = np.asarray(Image.fromarray(r_.normal(0, 1, (H // 25 + 2, 8)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
fib = r_.normal(0, 1, (H, W))
mel = _blur(r_.normal(0, 1, (H, W)), 2)
col = col * (1 + 0.05 * (pick[..., None] - 0.5) + 0.02 * irr[..., None] + 0.02 * fib.clip(-2, 2)[..., None] + 0.03 * mel[..., None])
save("StripeRugScandi001", {"Color": col, "NormalGL": normal_from(0.9 * pick + 0.25 * warp + 0.1 * fib, 0.9), "Roughness": (0.92 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 240, "dimY_cm": 340, "desc": "original Scandinavian flat-weave dining rug design: ivory wool with wide oat bands, paired charcoal pinstripes, sage end bands and charcoal binding; 2.4 x 3.4 m, mapped once"})

# ---------------------------------------------------------------- ticking-stripe linen, 0.3 m tile (1 px = 0.3 mm)
r_ = np.random.default_rng(142); n = 1024
yy, xx = np.mgrid[0:n, 0:n]
LINW, INK = np.array((232, 228, 218), float), np.array((60, 66, 78), float)
col = np.zeros((n, n, 3)) + LINW
xp = yy % 256                                                              # 76.8 mm repeat: one 4 mm and one 1.2 mm ink stripe, running along U (lengthwise on runners and cushions)
col[(xp < 13)] = INK
col[(xp >= 30) & (xp < 34)] = INK
weft = np.sin(yy * np.pi / 1.6) * 0.5 + 0.5; warp_ = np.sin(xx * np.pi / 1.6) * 0.5 + 0.5
slub = _tile_noise(r_, n, 3)
sl = np.zeros((n, n))
for _ in range(220):                                                       # linen slubs along the weft
    y0, x0 = r_.integers(0, n, 2); L = r_.integers(20, 90)
    sl[y0, np.arange(x0, x0 + L) % n] += r_.uniform(0.6, 1.2)
sl = _blur(sl, 1)
fine = r_.normal(0, 1, (n, n))
col = col * (1 + 0.04 * ((weft + warp_) / 2 - 0.5)[..., None] + 0.03 * slub[..., None] + 0.05 * sl[..., None] + 0.015 * fine[..., None])
save("TickingLinen001", {"Color": col, "NormalGL": normal_from(0.6 * (weft + warp_) + 0.5 * sl + 0.2 * slub, 0.6), "Roughness": (0.9 + 0.03 * fine.clip(-1, 1)) * 255},
     {"dimX_cm": 30, "dimY_cm": 30, "desc": "washed linen in off-white with an ink-blue ticking stripe (4 mm and 1.2 mm every 77 mm), 0.3 m tile"})

# ---------------------------------------------------------------- woven Danish paper cord seat, 0.1 m tile (1 px = 0.1 mm)
r_ = np.random.default_rng(143); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
P = 64.0                                                                   # 6.4 mm pitch: cords run in pairs, basket weave
cu = (xx % P) / P; cv = (yy % P) / P
over = ((xx // P + yy // (2 * P)) % 2 == 0)
prof_x = np.sin(np.pi * ((xx % (P / 2)) / (P / 2))) ** 0.6               # two cords per pitch
prof_y = np.sin(np.pi * ((yy % (P / 2)) / (P / 2))) ** 0.6
twist_x = 0.5 + 0.5 * np.sin((yy + xx * 0.3) * 2 * np.pi / 9.0)          # paper twist along the cord
twist_y = 0.5 + 0.5 * np.sin((xx + yy * 0.3) * 2 * np.pi / 9.0)
hgt = np.where(over, prof_x * (0.85 + 0.15 * twist_x), prof_y * (0.85 + 0.15 * twist_y))
CORD = np.array((206, 186, 150), float)
tone = _tile_noise(r_, n, 30)
col = np.zeros((n, n, 3)) + CORD * (0.72 + 0.32 * hgt[..., None]) * (1 + 0.03 * tone[..., None])
save("PaperCord001", {"Color": col, "NormalGL": normal_from(1.6 * hgt, 0.8), "Roughness": (0.78 - 0.06 * hgt) * 255},
     {"dimX_cm": 10, "dimY_cm": 10, "desc": "woven natural paper cord (twisted kraft cord in paired basket weave) for chair seats, 0.1 m tile"})

# ---------------------------------------------------------------- Nordic lake print 500 x 700 mm (1 px = 0.5 mm)
r_ = np.random.default_rng(144)
W, H = 1000, 1400
yy, xx = np.mgrid[0:H, 0:W].astype(float); yy = H - 1 - yy
col = np.zeros((H, W, 3)) + np.array((238, 234, 224))
m0, m1 = 140, 860                                                          # print area inside a white margin
inside = (xx > m0 - 40) & (xx < m1 + 40) & (yy > 220) & (yy < 1200)
def ridge(base_, amp, f, ph): return base_ + amp * np.sin(xx / W * np.pi * f + ph) + 0.4 * amp * np.sin(xx / W * np.pi * f * 2.7 + 2 * ph)
sky = inside & (yy >= 760)
col[sky] = (214, 220, 222)
col[inside & (yy < ridge(900, 40, 1.3, 0.4)) & (yy >= 760)] = (150, 164, 160)          # far hills, blue-grey
col[inside & (yy < ridge(840, 55, 2.1, 1.9)) & (yy >= 760)] = (92, 112, 104)           # forest ridge, deep green
col[inside & (yy < 760) & (yy >= 560)] = (176, 190, 192)                                # lake
col[inside & (yy < 760) & (yy >= 560) & (np.abs(((yy - 560) % 26) - 13) < 1.2) & ((xx // 60 + (yy // 26)) % 3 == 0)] = (214, 220, 222)  # light on water
col[inside & (yy < 560)] = (196, 182, 156)                                              # shore, oat
col[inside & (yy < ridge(420, 25, 1.6, 2.7))] = (150, 160, 140)                         # meadow, sage
sun = np.hypot(xx - 650, yy - 1040) < 70
col[sun] = (222, 170, 108)
g = paper(H, W, 145)
grain = _blur(r_.normal(0, 1, (H, W)), 1)
col = col * (1 + 0.012 * g[..., None] + 0.02 * grain[..., None] * inside[..., None])
save("NordicLakePrint001", {"Color": col, "NormalGL": normal_from(0.08 * g, 1.0), "Roughness": np.full((H, W), 0.85 * 255)},
     {"dimX_cm": 50, "dimY_cm": 70, "desc": "original print: Nordic lake, flat screen-print colours (forest ridge, lake, sage meadow, low ochre sun) inside a white margin, 500 x 700 mm"})

# ================================================================ batch 15 (living, modern classic)
# ---------------------------------------------------------------- Greek-key bordered rug 2.5 x 3.5 m (1 px = 2 mm)
r_ = np.random.default_rng(151)
W, H = 1250, 1750
yy, xx = np.mgrid[0:H, 0:W]
GREIGE, IVK, TAUK = np.array((188, 178, 162)), np.array((228, 220, 204)), np.array((126, 112, 98))
dx = np.minimum(xx, W - 1 - xx); dy = np.minimum(yy, H - 1 - yy); d = np.minimum(dx, dy)
col = np.zeros((H, W, 3)) + GREIGE
KEY = ["########", ".......#", ".#####.#", ".#...#.#", ".#.#.#.#", ".#.###.#", ".#.....#", ".#######"]   # y0 at the outer edge
KEY = np.array([[c == "#" for c in row] for row in KEY])
c_px, b0 = 8, 46                                                           # 16 mm cells; key band 128 mm, starting 92 mm in
col[(d >= 20) & (d < b0 + 8 * c_px + 26)] = TAUK                           # taupe outer band holding the key
col[(d >= b0 - 6) & (d < b0 + 8 * c_px + 6)] = IVK
band = (d >= b0) & (d < b0 + 8 * c_px)
row_ = np.clip((d - b0) // c_px, 0, 7)
along = np.where(dy < dx, xx, yy)                                          # run of the border this pixel belongs to
colk = (along // c_px) % 8
corner = (dx < b0 + 8 * c_px + 6) & (dy < b0 + 8 * c_px + 6)
keyon = band & KEY[row_, colk] & ~corner
col[keyon] = TAUK
# corner blocks: concentric squares
cs = np.maximum(np.abs(dx - (b0 + 4 * c_px)), np.abs(dy - (b0 + 4 * c_px)))
col[corner & band & ((cs // c_px) % 2 == 0) & (np.minimum(dx, dy) >= b0)] = TAUK
col[(d >= b0 + 8 * c_px + 40) & (d < b0 + 8 * c_px + 44)] = IVK            # inner ivory line
col[(d >= 330) & (d < 333)] = np.array((172, 162, 146))                    # tone-on-tone panel line in the field
tn, fb, cl = _pile(H, W, 152)
abr = np.asarray(Image.fromarray(r_.normal(0, 1, (H // 200 + 2, 3)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
shade = 1 + 0.03 * tn + 0.03 * fb.clip(-2, 2) + 0.012 * cl + 0.012 * abr
save("GreekKeyRug001", {"Color": col * shade[..., None], "NormalGL": normal_from(0.25 * tn + 0.2 * fb + 0.6 * keyon, 0.8),
                        "Roughness": (0.95 + 0.02 * fb.clip(-1, 1)) * 255},
     {"dimX_cm": 250, "dimY_cm": 350, "desc": "hand-tufted wool and viscose rug, greige field with a tone-on-tone panel line, ivory Greek-key (meander) border in carved taupe on a taupe band, 2.5 x 3.5 m, mapped once"})

# ---------------------------------------------------------------- classical arcade study print 500 x 700 mm (1 px = 0.5 mm)
r_ = np.random.default_rng(153)
W, H = 1000, 1400
yy, xx = np.mgrid[0:H, 0:W].astype(float); yy = H - 1 - yy
col = np.zeros((H, W, 3)) + np.array((236, 229, 214))
SEP, WASH = np.array((96, 74, 56)), np.array((214, 200, 178))
x0, x1, yb, yt = 170, 830, 260, 1180
wash = (xx > x0 - 30) & (xx < x1 + 30) & (yy > yb - 40) & (yy < yt + 20)
col[wash] = WASH * (1 + 0.03 * _blur(r_.normal(0, 1, (H, W)), 6)[wash][:, None])
ink = np.zeros((H, W), bool)
def line_h(y, a, b, t=1.6): return (np.abs(yy - y) < t) & (xx >= a) & (xx <= b)
def line_v(x, a, b, t=1.6): return (np.abs(xx - x) < t) & (yy >= a) & (yy <= b)
ink |= line_h(yb, x0, x1, 2.2) | line_h(yb + 40, x0, x1) | line_h(yb + 46, x0, x1)          # stylobate
cx = (x0 + x1) / 2; R_ = 210; spring = 860
for s in (-1, 1):
    xc = cx + s * (R_ + 55)                                                  # column centre lines
    for k in range(-3, 4):                                                   # fluted shaft
        ink |= line_v(xc + k * 13, yb + 80, spring - 50, 1.1 if k else 1.4)
    ink |= line_h(yb + 80, xc - 52, xc + 52) | line_h(yb + 66, xc - 58, xc + 58) | line_h(yb + 46, xc - 64, xc + 64)   # base
    ink |= line_h(spring - 50, xc - 54, xc + 54) | line_h(spring - 20, xc - 64, xc + 64) | line_h(spring, xc - 70, xc + 70)  # capital
    for v_ in (-1, 1):                                                       # volutes
        ink |= np.abs(np.hypot(xx - (xc + v_ * 52), yy - (spring - 34)) - 13) < 1.3
    ink |= line_v(xc + s * 70, spring, yt - 120)                              # pier edge up to the entablature
r = np.hypot(xx - cx, yy - spring)
ink |= ((np.abs(r - R_) < 1.8) | (np.abs(r - (R_ + 26)) < 1.3) | (np.abs(r - (R_ + 34)) < 1.0)) & (yy >= spring)   # archivolt
for k in range(9):                                                           # voussoir joints
    a = math.pi * (k + 0.5) / 9
    t_ = (xx - cx) * math.sin(a) - (yy - spring) * math.cos(a)
    ink |= (np.abs(t_) < 1.1) & (r > R_) & (r < R_ + 26) & (yy >= spring)
ink |= np.abs(np.hypot(xx - cx, yy - (spring + R_ + 13)) - 15) < 1.4       # keystone roundel
ink |= line_h(yt - 120, x0, x1) | line_h(yt - 80, x0, x1, 2.2) | line_h(yt - 40, x0, x1) | line_h(yt, x0, x1, 2.2)  # entablature
for k in range(int((x1 - x0) / 30)):                                         # dentils
    xa = x0 + 8 + k * 30
    ink |= (yy > yt - 76) & (yy < yt - 46) & ((np.abs(xx - xa) < 1.0) | (np.abs(xx - xa - 16) < 1.0)) & (xx < x1)
ink |= line_v(x0, yb, yt) | line_v(x1, yb, yt)
shadow = (r < R_) & (yy >= spring) | ((np.abs(xx - cx) < R_) & (yy < spring) & (yy > yb + 46))   # soft wash inside the opening
col[shadow & wash] *= 0.93
for k in range(3):                                                           # ruled title lines (no legible text)
    ink |= line_h(150 - 22 * k, cx - 160 + 40 * k, cx + 160 - 40 * k, 0.9)
wob = _blur(r_.normal(0, 1, (H, W)), 2)
col[ink] = SEP * (1 + 0.08 * wob[ink][:, None])
g = paper(H, W, 154)
col = col * (1 + 0.012 * g[..., None])
save("ArcadeStudyPrint001", {"Color": col, "NormalGL": normal_from(0.08 * g, 1.0), "Roughness": np.full((H, W), 0.86 * 255)},
     {"dimX_cm": 50, "dimY_cm": 70, "desc": "original print: classical arcade study, sepia line drawing (fluted Ionic columns, archivolt with keystone, dentil entablature) over a stone wash on cream paper, 500 x 700 mm"})


# ================================================================ batch 16 (bathroom, modern)
def _fine(r_, n, sigma):
    return _tile_noise(r_, n, sigma)


def metal_finish(name, rgb, rough, seed, desc, brushed=0.0, speck=0.0):
    """Smooth tiling metal / coating: very faint polishing cloud; optional brushing along U."""
    r_ = np.random.default_rng(seed); n = 1024
    cloud = _fine(r_, n, 60); fine = r_.normal(0, 1, (n, n))
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 + 0.003 * cloud[..., None])
    hgt = 0.02 * cloud; ro = np.full((n, n), rough) + 0.01 * cloud
    if brushed:                                                     # long streaks along x (periodic)
        st = _fft_conv(r_.normal(0, 1, (n, n)), np.exp(-(np.minimum(np.arange(n), n - np.arange(n))[None, :] / 90.0) ** 2)
                       * np.exp(-(np.minimum(np.arange(n), n - np.arange(n))[:, None] / 0.7) ** 2))
        st /= st.std()
        col *= (1 + 0.02 * brushed * st[..., None]); hgt = hgt + 0.25 * brushed * st; ro = ro + 0.03 * brushed * st
    if speck:                                                       # powder-coat micro texture
        hgt = hgt + speck * _fine(r_, n, 1.5); ro = ro + 0.02 * _fine(r_, n, 2)
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 0.5), "Roughness": ro.clip(0, 1) * 255},
         {"dimX_cm": 20, "dimY_cm": 20, "desc": desc})


metal_finish("ChromePolished001", (226, 228, 231), 0.05, 161, "polished chrome plating on brass, 0.2 m tile")
metal_finish("MatteBlackPVD001", (30, 30, 31), 0.48, 162, "matte black finish (PVD / powder coat) on brass, fine even grain, no mottling, 0.2 m tile", speck=0.06)
metal_finish("SteelBrushed001", (192, 194, 196), 0.26, 163, "brushed stainless steel AISI 304, grain along U, 0.2 m tile", brushed=1.0)


def solid_surface(name, rgb, rough, seed, desc, ripple=0.0, size_cm=50):
    """Cast mineral / stone-resin: faint cloud, fine speckle; optional slate ripple."""
    r_ = np.random.default_rng(seed); n = 1024
    cloud = _fine(r_, n, 80); sp = _fine(r_, n, 1.2); mid = _fine(r_, n, 10)
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 + 0.01 * cloud[..., None] + 0.012 * sp[..., None])
    hgt = 0.03 * sp
    if ripple:
        rip = _fine(r_, n, 26) + 0.5 * mid
        col *= (1 + 0.05 * ripple * rip[..., None]); hgt = hgt + ripple * rip
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 0.6), "Roughness": (np.full((n, n), rough) + 0.03 * cloud).clip(0, 1) * 255},
         {"dimX_cm": size_cm, "dimY_cm": size_cm, "desc": desc})


solid_surface("SolidSurfaceWhite001", (238, 237, 233), 0.32, 164, "matte white cast mineral composite (stone resin / solid surface), 0.5 m tile")
solid_surface("SlateResin001", (66, 66, 68), 0.72, 165, "anthracite stone resin with slate-texture surface, 0.5 m tile", ripple=0.5)


def tiles(name, tw, th, ncol, nrow, grout, rgb, grout_rgb, rough, seed, desc, px_mm=1.0, stack=True, vary=0.03, veil=0.0):
    """Tiled surface tw x th mm tiles, ncol x nrow per texture repeat, grout width in mm."""
    r_ = np.random.default_rng(seed)
    W, H = int(tw * ncol / px_mm), int(th * nrow / px_mm)
    yy_, xx_ = np.mgrid[0:H, 0:W]
    ci, ri = (xx_ * px_mm // tw).astype(int), (yy_ * px_mm // th).astype(int)
    u, v = (xx_ * px_mm) % tw, (yy_ * px_mm) % th
    edge = np.minimum(np.minimum(u, tw - u), np.minimum(v, th - v))
    g = edge < grout / 2
    tone = r_.normal(0, 1, (nrow + 1, ncol + 1))[ri, ci]
    cl = _fine(r_, max(W, H), 40)[:H, :W] if W == H else np.asarray(Image.fromarray(r_.normal(0, 1, (H // 60 + 2, W // 60 + 2)).astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
    fg = _blur(r_.normal(0, 1, (H, W)), 2); fg /= fg.std()
    col = np.zeros((H, W, 3)) + np.array(rgb) * (1 + vary * tone[..., None] + veil * cl[..., None] + 0.6 * veil * fg[..., None])
    col[g] = grout_rgb
    bev = np.clip(edge / (grout * 1.2 + 1e-6), 0, 1)                     # rounded tile arris
    hgt = bev - 1.0 * g + 0.01 * r_.normal(0, 1, (H, W))
    ro = np.where(g, 0.9, rough + 0.02 * cl)
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 1.5), "Roughness": ro.clip(0, 1) * 255},
         {"dimX_cm": tw * ncol / 10, "dimY_cm": th * nrow / 10, "desc": desc})


tiles("TilePorcelainGrey001", 600, 1200, 2, 1, 2.0, (150, 146, 140), (170, 168, 164), 0.62, 166,
      "large-format rectified porcelain tile 600 x 1200 mm, warm grey concrete look, matt, 2 mm grout; texture covers 2 tiles (1.2 x 1.2 m)",
      px_mm=1.0, vary=0.025, veil=0.022)
tiles("TileStackWhite001", 75, 300, 8, 2, 1.5, (240, 240, 236), (214, 212, 206), 0.10, 167,
      "glazed ceramic tile 75 x 300 mm, gloss white, laid vertical stack bond, 1.5 mm grout; texture 0.6 x 0.6 m",
      px_mm=0.5, vary=0.012)


def terry(name, rgb, seed, desc):
    """Cotton terry: dense random loops, soft and fully matt. Tiles at 0.15 m (1 px = 0.15 mm)."""
    r_ = np.random.default_rng(seed); n = 1024
    loops = _fine(r_, n, 5.5); fine = r_.normal(0, 1, (n, n)); cloud = _fine(r_, n, 70)
    rows = np.sin(np.arange(n)[:, None] / n * 2 * np.pi * 75) * 0.25            # woven ground rows (2 mm pitch)
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 + 0.05 * loops[..., None] + 0.02 * fine[..., None] + 0.01 * cloud[..., None])
    save(name, {"Color": col, "NormalGL": normal_from(loops + 0.2 * fine + rows, 0.9),
                "Roughness": (0.96 + 0.02 * fine.clip(-1, 1)) * 255}, {"dimX_cm": 15, "dimY_cm": 15, "desc": desc})


terry("TerryWhite001", (238, 236, 230), 168, "cotton terry towelling (loop pile), white, 0.15 m tile")
terry("TerryStone001", (150, 146, 138), 169, "cotton terry towelling (loop pile), stone grey, 0.15 m tile")


# ================================================================ batch 17 (bathroom, warm contemporary)
metal_finish("BronzeBrushed001", (120, 97, 74), 0.32, 171, "brushed bronze PVD on brass, warm mid-brown, fine grain along U, 0.2 m tile", brushed=0.55)
solid_surface("SolidSurfaceSand001", (222, 212, 196), 0.36, 172, "matte warm-sand cast mineral composite (stone resin / solid surface), 0.5 m tile")
terry("TerryOat001", (204, 190, 166), 173, "cotton terry towelling (loop pile), warm oat, 0.15 m tile")


def travertine_tile(name, tw, th, ncol, nrow, grout, rgb, grout_rgb, rough, seed, desc, px_mm=1.0):
    """Travertine-look porcelain: horizontal sedimentary bands, filled pores (small elongated
    darker flecks), tile-to-tile tone shift; each tile shows a different part of the vein field."""
    r_ = np.random.default_rng(seed)
    W, H = int(tw * ncol / px_mm), int(th * nrow / px_mm)
    yy_, xx_ = np.mgrid[0:H, 0:W]
    ci, ri = (xx_ * px_mm // tw).astype(int), (yy_ * px_mm // th).astype(int)
    u, v = (xx_ * px_mm) % tw, (yy_ * px_mm) % th
    edge = np.minimum(np.minimum(u, tw - u), np.minimum(v, th - v)); g = edge < grout / 2
    n = max(W, H)
    def streak(Lx, Ly):
        k = (np.exp(-(np.minimum(np.arange(n), n - np.arange(n))[None, :] / Lx) ** 2)
             * np.exp(-(np.minimum(np.arange(n), n - np.arange(n))[:, None] / Ly) ** 2))
        s = _fft_conv(r_.normal(0, 1, (n, n)), k)[:H, :W]; return s / s.std()
    bands = streak(260, 6) + 0.6 * streak(120, 2.5)                       # long horizontal veins
    cloud = streak(80, 40)
    pores = streak(6, 1.2); pm = np.clip((pores - 2.3) / 0.8, 0, 1)        # elongated filled pores
    tone = r_.normal(0, 1, (nrow + 1, ncol + 1))[ri, ci]
    col = np.zeros((H, W, 3)) + np.array(rgb) * (1 + 0.025 * tone[..., None] + 0.028 * bands[..., None] + 0.025 * cloud[..., None])
    col = col * (1 - 0.16 * pm[..., None]) + np.array((176, 156, 126)) * 0.16 * pm[..., None]
    col[g] = grout_rgb
    bev = np.clip(edge / (grout * 1.2 + 1e-6), 0, 1)
    hgt = bev - 1.0 * g - 0.08 * pm + 0.01 * r_.normal(0, 1, (H, W))
    ro = np.where(g, 0.9, rough + 0.03 * cloud + 0.08 * pm)
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 1.5), "Roughness": ro.clip(0, 1) * 255},
         {"dimX_cm": tw * ncol / 10, "dimY_cm": th * nrow / 10, "desc": desc})


travertine_tile("TileTravertineLook001", 600, 1200, 2, 1, 2.0, (212, 196, 170), (196, 184, 164), 0.58, 174,
                "rectified porcelain tile 600 x 1200 mm, travertine look (horizontal veins, filled pores), matt, 2 mm grout; texture covers 2 tiles (1.2 x 1.2 m)")


def handmade_tile(name, tw, th, ncol, nrow, grout, rgb, grout_rgb, seed, desc, px_mm=0.5):
    """Handmade-look glazed tile in brick bond: strong tile-to-tile tone shifts, pooled glaze
    (darker at the edges), gently domed and wavy faces, gloss."""
    r_ = np.random.default_rng(seed)
    W, H = int(tw * ncol / px_mm), int(th * nrow / px_mm)
    yy_, xx_ = np.mgrid[0:H, 0:W]
    ri = (yy_ * px_mm // th).astype(int)
    xs = xx_ * px_mm + (ri % 2) * tw / 2                                # brick bond (half offset)
    ci = (xs // tw).astype(int) % ncol
    u, v = xs % tw, (yy_ * px_mm) % th
    edge = np.minimum(np.minimum(u, tw - u), np.minimum(v, th - v)); g = edge < grout / 2
    tone = r_.normal(0, 1, (nrow + 1, ncol + 1))[ri, ci]
    hue = r_.normal(0, 1, (nrow + 1, ncol + 1))[ri, ci]
    n = max(W, H); wav = _fine(r_, n, 18)[:H, :W]; fine = _fine(r_, n, 2)[:H, :W]
    pool = np.exp(-edge / 4.0)                                          # glaze pools darker at the edges
    base = np.array(rgb) * (1 + 0.035 * tone[..., None])
    base = base + np.array((3, 1, -3)) * hue[..., None]
    col = base * (1 - 0.12 * pool[..., None] + 0.02 * wav[..., None]) + 1.5 * fine[..., None]
    col[g] = grout_rgb
    dome = np.sin(np.clip(u / tw, 0, 1) * np.pi) * np.sin(np.clip(v / th, 0, 1) * np.pi)
    hgt = 0.6 * dome + 0.5 * wav + 0.6 * np.clip(edge / (grout * 1.5 + 1e-6), 0, 1) - 1.2 * g
    ro = np.where(g, 0.9, 0.08 + 0.02 * wav)
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 2.2), "Roughness": ro.clip(0, 1) * 255},
         {"dimX_cm": tw * ncol / 10, "dimY_cm": th * nrow / 10, "desc": desc})


handmade_tile("TileHandmadeSand001", 200, 65, 3, 9, 2.0, (214, 196, 168), (206, 196, 180), 175,
              "handmade-look glazed ceramic tile 65 x 200 mm, warm sand, gloss with pooled glaze, brick bond, 2 mm grout; texture 0.6 x 0.585 m")


def fluted_glass(name, pitch_mm, seed, desc):
    """Reeded (fluted) glass: parallel half-round flutes along V, 10 mm pitch; clear tint."""
    n = 1024; mm_px = 200.0 / n                                         # 0.2 m tile
    x = (np.arange(n) * mm_px) % pitch_mm
    prof = np.sqrt(np.clip(1 - ((x - pitch_mm / 2) / (pitch_mm / 2)) ** 2, 0, 1))
    hgt = np.tile(prof[None, :], (n, 1)) * 6.0
    col = np.zeros((n, n, 3)) + (246, 247, 245)
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 4.0), "Roughness": np.full((n, n), 0.04 * 255)},
         {"dimX_cm": 20, "dimY_cm": 20, "desc": desc})


fluted_glass("GlassFluted001", 10.0, 176, "reeded (fluted) toughened glass, 10 mm half-round flutes running along V (vertical), 0.2 m tile")


# ================================================================ batch 18 (bathroom, modern classic)
metal_finish("NickelPolished001", (214, 206, 192), 0.07, 181, "polished nickel plating on brass, warm silver, 0.2 m tile")
paint("PaintNavy001", (30, 38, 58), 182, "deep navy satin lacquer, slight orange-peel, 0.5 m tile")


def waffle(name, rgb, seed, desc):
    """Cotton waffle weave: 4 mm square cells with raised borders, matt."""
    r_ = np.random.default_rng(seed); n = 1024; cell = 1024 / 40           # 0.16 m tile, 40 cells -> 4 mm
    yy_, xx_ = np.mgrid[0:n, 0:n]
    u = (xx_ % cell) / cell; v = (yy_ % cell) / cell
    wall = np.maximum(np.abs(u - 0.5), np.abs(v - 0.5)) * 2           # 0 centre .. 1 border
    hgt = wall ** 3 + 0.12 * _fine(r_, n, 1.2)
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 - 0.05 * (1 - wall)[..., None] + 0.015 * _fine(r_, n, 30)[..., None])
    save(name, {"Color": col, "NormalGL": normal_from(hgt, 3.0), "Roughness": np.full((n, n), 0.95 * 255)},
         {"dimX_cm": 16, "dimY_cm": 16, "desc": desc})


waffle("WaffleWhite001", (240, 238, 232), 185, "cotton waffle weave, white, 4 mm cells, 0.16 m tile")
metal_finish("BrassSatin001", (212, 184, 124), 0.2, 186, "satin aged brass (unlacquered look) on solid brass, fine soft brushing, no hammering, 0.2 m tile", brushed=0.35)


# ================================================================ batch 19 (modern family: futuristic, monochrome, brutalist)
def gloss(name, rgb, seed, desc):
    """High-gloss lacquer (polyester / 2K PU, polished): almost no orange-peel, very low roughness."""
    r_ = np.random.default_rng(seed); n = 1024
    cloud = _fine(r_, n, 70); fine = _fine(r_, n, 2)
    col = np.zeros((n, n, 3)) + np.array(rgb) * (1 + 0.002 * cloud[..., None])
    save(name, {"Color": col, "NormalGL": normal_from(0.05 * cloud + 0.004 * fine, 0.3),
                "Roughness": (0.06 + 0.008 * cloud).clip(0, 1) * 255},
         {"dimX_cm": 50, "dimY_cm": 50, "desc": desc})


gloss("GlossWhite001", (240, 239, 236), 191, "white high-gloss polyester lacquer, polished, 0.5 m tile")
gloss("GlossBlack001", (16, 16, 17), 192, "black high-gloss polyester lacquer (piano finish), polished, 0.5 m tile")

# ---------------------------------------------------------------- cast concrete (smooth, architectural, sealed matt), 1.0 m tile
r_ = np.random.default_rng(193); n = 2048
cloud = _fine(r_, n, 220); mid = _fine(r_, n, 40); grain = _fine(r_, n, 1.3)
pores = (r_.random((n, n)) < 0.0012).astype(float)
pores = _fft_conv(pores, np.outer(*(2 * [np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / 1.6) ** 2))]))); pores /= pores.max()
CONC = np.array((168, 164, 156))
shade = 1 + 0.05 * cloud + 0.025 * mid + 0.02 * grain - 0.35 * pores
col = CONC * shade[..., None]
save("ConcreteCast001", {"Color": col, "NormalGL": normal_from(0.25 * grain + 0.6 * mid * 0.1 - 2.0 * pores, 0.8),
                         "Roughness": (0.78 + 0.05 * cloud + 0.1 * pores).clip(0, 1) * 255},
     {"dimX_cm": 100, "dimY_cm": 100, "desc": "smooth cast architectural concrete, sealed matt, fine aggregate and pinholes, 1.0 m tile"})

# ---------------------------------------------------------------- monochrome rug, 2.0 x 3.0 m: ivory field, offset black arcs and lines (original)
W, H = 2000, 3000
yy, xx = np.mgrid[0:H, 0:W]
IVORY, INKB = np.array((228, 224, 214)), np.array((28, 28, 29))
ink = np.zeros((H, W), bool)
for cx_, cy_, r0_, r1_ in ((520, 900, 300, 380), (1480, 2100, 420, 500), (1480, 2100, 200, 240)):
    rr = np.hypot(xx - cx_, yy - cy_); ink |= (rr > r0_) & (rr < r1_) & (yy < cy_ + 0)
ink |= (np.abs(yy - 1500) < 22) & (xx > 200) & (xx < 1300)
ink |= (np.abs(xx - 1300) < 22) & (yy > 1500) & (yy < 2700)
ink |= (np.abs(yy - 450) < 14) & (xx > 900) & (xx < 1800)
d_edge = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy)); ink |= (d_edge >= 60) & (d_edge < 76)
rng = np.random.default_rng(194)
fib = rng.normal(0, 1, (H, W)); tuft = rng.normal(0, 1, (H // 3 + 1, W // 3 + 1))[yy // 3, xx // 3]
col = np.where(ink[..., None], INKB, IVORY) * (1 + 0.04 * tuft[..., None] + 0.02 * fib[..., None])
save("MonoRug001", {"Color": col, "NormalGL": normal_from(0.5 + 0.25 * tuft + 0.15 * fib, 0.9), "Roughness": (0.94 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original monochrome rug design: ivory field, black arcs and lines, cut-pile wool, 2.0 x 3.0 m, mapped once"})

# ---------------------------------------------------------------- monochrome prints (original)
W, H = 500, 700
yy, xx = np.mgrid[0:H, 0:W]; yy = H - 1 - yy
PAPERW = np.array((242, 240, 235)); BK = np.array((26, 26, 27)); GR = np.array((150, 148, 144))
col = np.zeros((H, W, 3)) + PAPERW
col[np.hypot(xx - 190, yy - 430) < 120] = BK                                  # black circle
col[(xx > 230) & (xx < 400) & (yy > 140) & (yy < 330)] = GR                    # grey block
col[(np.abs(xx - 120 - (yy - 120) * 0.0) < 6) & (yy > 120) & (yy < 330)] = BK  # thin black bar
save("MonoPrint001", {"Color": col * (1 + 0.01 * paper(H, W, 195)[..., None]), "NormalGL": normal_from(0.08 * paper(H, W, 195), 1.0),
                      "Roughness": np.full((H, W), 0.86 * 255)},
     {"dimX_cm": 50, "dimY_cm": 70, "desc": "original print: black circle, grey block and a thin bar on white, 500 x 700 mm"})
W, H = 900, 1200
yy, xx = np.mgrid[0:H, 0:W]; yy = H - 1 - yy
g = paper(H, W, 196)
col = np.zeros((H, W, 3)) + PAPERW
stroke = np.zeros((H, W))
for k in range(5):                                                              # five broad dry-brush ink bands
    y0 = 220 + k * 170; wob = 18 * np.sin(xx / 90.0 + k) + 10 * np.sin(xx / 31.0 + 2 * k)
    band_ = np.abs(yy - y0 - wob) < (38 - 4 * k)
    dry = (g > -0.6 - 0.15 * k)
    stroke = np.maximum(stroke, (band_ & dry & (xx > 90 + 30 * k) & (xx < 820 - 25 * k)).astype(float) * (1 - 0.13 * k))
col = col * (1 - stroke[..., None]) + BK * stroke[..., None]
save("MonoArt002", {"Color": col * (1 + 0.012 * g[..., None]), "NormalGL": normal_from(0.08 * g + 0.4 * stroke, 1.0),
                    "Roughness": (0.86 - 0.2 * stroke) * 255},
     {"dimX_cm": 90, "dimY_cm": 120, "desc": "original painting: five black dry-brush ink bands on white, 900 x 1200 mm"})

# ================================================================ batch 20 (classic family: royal, English classic, art schools)
# ---------------------------------------------------------------- gold leaf (water gilding, burnished), 0.32 m tile: 80 mm leaves in staggered rows
r_ = np.random.default_rng(201); n = 1024
yy, xx = np.mgrid[0:n, 0:n]
leaf = 256                                                                    # 80 mm at 3.2 px/mm
row = yy // leaf; xs = (xx + (row % 2) * leaf // 2) % n
lx, ly = xs % leaf, yy % leaf
seam = ((lx < 5) | (ly < 4)).astype(float)                                    # 1.5 mm overlaps, slightly brighter and raised
tone = r_.normal(0, 1, (n // leaf + 1, n // leaf + 2))[row, xs // leaf]        # each leaf a touch different
cloud = _fine(r_, n, 40); fine = _fine(r_, n, 1.5)
bole = np.clip((_fine(r_, n, 6) - 2.9) * 2, 0, 1) * 0.35                       # very rare, small worn spots showing red bole
GOLD, BOLE = np.array((214, 172, 94)), np.array((150, 74, 52))
col = GOLD * (1 + 0.012 * tone[..., None] + 0.015 * cloud[..., None] + 0.015 * seam[..., None])
col = col * (1 - bole[..., None] * 0.6) + BOLE * bole[..., None] * 0.6
save("GoldLeaf001", {"Color": col, "NormalGL": normal_from(0.15 * cloud + 0.15 * seam + 0.05 * fine, 0.5),
                     "Roughness": (0.24 + 0.04 * cloud - 0.03 * seam + 0.25 * bole).clip(0, 1) * 255},
     {"dimX_cm": 32, "dimY_cm": 32, "desc": "water-gilded 23.5 ct gold leaf on gesso and red bole, burnished, lightly antiqued; 80 mm leaves in staggered rows, 0.32 m tile"})


# ---------------------------------------------------------------- damask / brocade (original ogee and flower motif), 0.64 m repeat, half-drop
def damask(name, ground, figure, seed, desc, figure_rough=0.32, ground_rough=0.78, metallic_fig=False):
    r_ = np.random.default_rng(seed); n = 1024
    yy, xx = np.mgrid[0:n, 0:n] / n                                           # one tile = two motifs (half drop)
    m = np.zeros((n, n), bool)
    for ox, oy in ((0.25, 0.25), (0.75, 0.75)):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                u, v = xx - ox - dx, yy - oy - dy
                th = np.arctan2(v, u); rr = np.hypot(u, v * 0.8)
                m |= rr < 0.11 * (0.55 + 0.45 * np.abs(np.cos(3 * th)))       # six-petal flower
                m |= (rr > 0.138) & (rr < 0.146) & (rr * (0.55 + 0.45 * np.abs(np.cos(9 * th))) > 0.09)   # scalloped ring
                for k in range(8):                                            # eight pointed acanthus leaves, curling
                    a = np.pi / 8 + k * np.pi / 4; L = 0.085 if k % 2 == 0 else 0.06
                    lu, lv = u * np.cos(a) + v * np.sin(a) - 0.155, -u * np.sin(a) + v * np.cos(a)
                    lv = lv - 0.25 * lu ** 2 / L                               # gentle curl
                    m |= (lu > 0) & (lu < L) & (np.abs(lv) < 0.018 * np.sin(np.pi * np.clip(lu / L, 0, 1)) ** 0.8)
    ogee = np.minimum(np.abs(xx - 0.5 - 0.22 * np.sin(2 * np.pi * yy)), np.abs(xx - 0.22 * np.sin(2 * np.pi * yy + np.pi)))
    ogee = np.minimum(ogee, np.abs(xx - 1 - 0.22 * np.sin(2 * np.pi * yy + np.pi)))
    m |= (ogee < 0.008)
    tw = np.sin((np.arange(n)[None, :] + np.arange(n)[:, None]) * 2 * np.pi / 6)   # warp-faced satin twill
    tw2 = np.sin((np.arange(n)[None, :] - np.arange(n)[:, None]) * 2 * np.pi / 6)  # weft-faced figure
    f = m.astype(float); fine = _fine(r_, n, 1.2)
    col = (np.array(ground) * (1 - f[..., None]) + np.array(figure) * f[..., None]) * (1 + 0.03 * fine[..., None] + 0.02 * np.where(m, tw2, tw)[..., None])
    rough = np.where(m, figure_rough, ground_rough) + 0.03 * fine
    save(name, {"Color": col, "NormalGL": normal_from(0.25 * np.where(m, tw2, tw) + 0.3 * f + 0.1 * fine, 0.6),
                "Roughness": rough.clip(0, 1) * 255}, {"dimX_cm": 64, "dimY_cm": 64, "desc": desc})


damask("DamaskBurgundy001", (98, 26, 36), (132, 42, 50), 202,
       "original silk-look damask: tone-on-tone burgundy, satin figure (six-petal flower, leaves and ogee lattice) on a matt twill ground, 0.64 m half-drop repeat")
damask("BrocadeIvoryGold001", (222, 210, 186), (198, 160, 92), 203,
       "original brocade: gold-thread figure (six-petal flower, leaves and ogee lattice) on an ivory satin ground, 0.64 m half-drop repeat", figure_rough=0.35, ground_rough=0.55)

# ---------------------------------------------------------------- tartan (original sett, not a registered tartan), 0.18 m repeat, 2/2 twill wool
r_ = np.random.default_rng(204); n = 1024
G, K, N, R, Y = (34, 70, 50), (22, 22, 24), (30, 38, 64), (132, 32, 38), (198, 152, 62)
half = [(G, 26), (K, 4), (N, 18), (R, 3), (N, 18), (K, 4), (G, 26), (Y, 3)]
sett = half + half[::-1]
tot = sum(c for _, c in sett); px = []
for c, w in sett: px += [c] * int(round(w * n / tot))
px = (px + [px[-1]] * n)[:n]
stripe = np.array(px, float)
yy, xx = np.mgrid[0:n, 0:n]
twill = (((xx + yy) // 3) % 2).astype(bool)                                     # 2/2 twill: warp shows on half the cells
col = np.where(twill[..., None], stripe[xx], stripe[yy])
fuzz = _fine(r_, n, 1.0); cl = _fine(r_, n, 20)
col = col * (1 + 0.06 * fuzz[..., None] + 0.03 * cl[..., None])
save("Tartan001", {"Color": col, "NormalGL": normal_from(0.5 * twill + 0.3 * fuzz, 0.7), "Roughness": (0.9 + 0.03 * fuzz).clip(0, 1) * 255},
     {"dimX_cm": 18, "dimY_cm": 18, "desc": "original tartan sett (forest green, navy and black with burgundy and ochre overchecks), woven wool 2/2 twill, 0.18 m repeat"})

# ---------------------------------------------------------------- satin lacquers: De Stijl primaries and a rococo duck-egg
paint("PaintRed001", (176, 34, 30), 205, "signal red satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintYellow001", (230, 182, 30), 206, "primary yellow satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintBlue001", (28, 62, 138), 207, "primary blue satin lacquer, slight orange-peel, 0.5 m tile")
paint("PaintDuckEgg001", (190, 210, 202), 208, "duck-egg blue chalky satin paint (painted French furniture), 0.5 m tile")

# ---------------------------------------------------------------- leaded stained glass (original cells), 0.30 m tile
r_ = np.random.default_rng(209); n = 1024
pts = r_.random((26, 2)) * n
PAL = np.array([(200, 136, 44), (118, 136, 56), (224, 180, 84), (56, 96, 64), (232, 216, 174), (170, 96, 40)], float)
cc = PAL[r_.integers(0, len(PAL), len(pts))]
yy, xx = np.mgrid[0:n, 0:n].astype(float)
d1 = np.full((n, n), 1e9); d2 = np.full((n, n), 1e9); idx = np.zeros((n, n), int)
for k, (px_, py_) in enumerate(pts):
    for ox in (-n, 0, n):
        for oy in (-n, 0, n):
            d = np.hypot(xx - px_ - ox, yy - py_ - oy)
            closer = d < d1
            d2 = np.where(closer, d1, np.minimum(d2, d)); idx = np.where(closer, k, idx); d1 = np.minimum(d1, d)
lead = (d2 - d1) < 9                                                           # ~2.6 mm came
mott = _fine(r_, n, 14); seed_ = _fine(r_, n, 2)
col = cc[idx] * (1 + 0.08 * mott[..., None] + 0.02 * seed_[..., None])
col[lead] = (44, 42, 38)
save("StainedGlass001", {"Color": col, "NormalGL": normal_from(1.2 * lead + 0.15 * mott, 0.8),
                         "Roughness": np.where(lead, 0.55, 0.12 + 0.03 * mott).clip(0, 1) * 255},
     {"dimX_cm": 30, "dimY_cm": 30, "desc": "original leaded stained glass: amber, honey, olive, deep green and opal cream cells in lead came, 0.30 m tile"})

# ---------------------------------------------------------------- floral wallpaper (original trail), 0.53 m straight repeat
r_ = np.random.default_rng(210); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float); yy = n - 1 - yy
SAGEG, STEM, LEAF, PET, CEN = np.array((188, 196, 172)), np.array((112, 124, 92)), np.array((140, 152, 112)), np.array((236, 226, 210)), np.array((204, 150, 120))
col = np.zeros((n, n, 3)) + SAGEG
for k, x0 in enumerate((180, 690)):
    sx = x0 + 60 * np.sin(yy / n * 2 * np.pi + k * 2)
    col[np.abs(xx - sx) < 3.5] = STEM
    for j in range(6):
        y0 = (j + 0.5) * n / 6 + k * 40; s = 1 if j % 2 else -1
        cx = x0 + 60 * np.sin(y0 / n * 2 * np.pi + k * 2) + s * 46
        lu, lv = xx - cx, yy - y0
        a = np.radians(35 * s); u = lu * np.cos(a) + lv * np.sin(a); v = -lu * np.sin(a) + lv * np.cos(a)
        col[(u / 42) ** 2 + (v / 15) ** 2 < 1] = LEAF
    for y0 in (n * 0.18 + k * 300, n * 0.68 + k * 300):
        y0 %= n; cx = x0 + 60 * np.sin(y0 / n * 2 * np.pi + k * 2)
        for ddx in (-n, 0, n):
            for ddy in (-n, 0, n):
                u, v = xx - cx - ddx, yy - y0 - ddy; th = np.arctan2(v, u); rr = np.hypot(u, v)
                col[rr < 40 * (0.6 + 0.4 * np.abs(np.cos(2.5 * th)))] = PET
                col[rr < 11] = CEN
g = _fine(r_, n, 1.2)
save("WallpaperFloral001", {"Color": col * (1 + 0.012 * g[..., None]), "NormalGL": normal_from(0.06 * g, 1.0),
                            "Roughness": np.full((n, n), 0.72 * 255) + 4 * g},
     {"dimX_cm": 53, "dimY_cm": 53, "desc": "original trailing-flower wallpaper: ivory blooms and sage leaves on a soft sage ground, printed paper, 0.53 m straight repeat"})

# ---------------------------------------------------------------- Aubusson-style flat-weave rug, 2.5 x 3.5 m (original design, 1 px = 2 mm)
r_ = np.random.default_rng(211)
W, H = 1250, 1750
yy, xx = np.mgrid[0:H, 0:W].astype(float)
CRM, ROSE, DROSE, SAGE2, GOLD2, BLU2 = (np.array(c, float) for c in ((222, 208, 186), (196, 140, 128), (150, 88, 82), (138, 152, 112), (204, 164, 98), (126, 142, 152)))
col = np.zeros((H, W, 3)) + CRM
dx = np.minimum(xx, W - 1 - xx); dy = np.minimum(yy, H - 1 - yy); d = np.minimum(dx, dy)
col[(d >= 30) & (d < 140)] = BLU2                                                 # border ground
col[((d >= 22) & (d < 30)) | ((d >= 140) & (d < 148))] = GOLD2
t = np.where(dy < dx, xx, yy)                                                     # border vine with leaves and roses
vine = np.abs(d - 85 - 30 * np.sin(t / 70.0)) < 4
col[vine & (d >= 30) & (d < 140)] = SAGE2
bud = (np.hypot(((t % 140) - 70), d - 85 - 30 * np.sin(np.floor(t / 140) * 140 / 70.0 + 1.0)) < 18) & (d >= 30) & (d < 140)
col[bud] = ROSE
cx, cy = W / 2, H / 2
e = np.hypot((xx - cx) / 300, (yy - cy) / 420)                                     # central oval medallion
col[e < 1.0] = DROSE
col[e < 0.93] = CRM
th = np.arctan2(yy - cy, xx - cx)
wreath = (e > 0.70) & (e < 0.86)
col[wreath & (np.cos(16 * th) > 0.2)] = SAGE2
col[wreath & (np.cos(16 * th) < -0.6)] = ROSE
col[e < 0.32] = GOLD2
col[(e < 0.26) & (np.cos(5 * th) > 0.3)] = ROSE
for sx in (0, 1):                                                                 # corner spandrels: quarter ovals
    for sy in (0, 1):
        ex = np.hypot((xx - sx * (W - 1)) / 260, (yy - sy * (H - 1)) / 260)
        col[(ex < 1.0) & (d >= 148)] = np.where(((ex < 0.9) & (ex > 0.75))[..., None], SAGE2, DROSE)[(ex < 1.0) & (d >= 148)]
weave = np.sin(xx * np.pi / 1.5) * 0.5 + 0.5; fib = r_.normal(0, 1, (H, W)); ab = _blur(r_.normal(0, 1, (H, W)), 30)
col = col * (1 + 0.03 * weave[..., None] + 0.025 * fib[..., None] + 0.03 * ab[..., None])
save("AubussonRug001", {"Color": col, "NormalGL": normal_from(0.4 * weave + 0.2 * fib, 0.6), "Roughness": (0.9 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 250, "dimY_cm": 350, "desc": "original Aubusson-style flat-weave wool rug: cream field, dusty-rose oval medallion with a sage and rose wreath, blue-grey border with a rose vine, 2.5 x 3.5 m, mapped once"})

# ---------------------------------------------------------------- Art Deco rug, 2.0 x 3.0 m (original fans and steps, 1 px = 2 mm)
r_ = np.random.default_rng(212)
W, H = 1000, 1500
yy, xx = np.mgrid[0:H, 0:W].astype(float)
NV, GD, IV = np.array((28, 38, 60), float), np.array((196, 156, 84), float), np.array((214, 204, 184), float)
col = np.zeros((H, W, 3)) + NV
d = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
col[((d >= 40) & (d < 46)) | ((d >= 60) & (d < 64))] = GD
for sx in (0, 1):                                                                 # corner fans
    for sy in (0, 1):
        ox, oy = 70 + sx * (W - 141), 70 + sy * (H - 141)
        u, v = np.abs(xx - ox), np.abs(yy - oy); rr = np.hypot(u, v); th = np.arctan2(v, u)
        inq = ((xx - ox) * (1 - 2 * sx) >= 0) & ((yy - oy) * (1 - 2 * sy) >= 0)
        col[inq & (rr < 230) & (np.cos(th * 18) > 0.6)] = GD
        col[inq & (np.abs(rr - 236) < 4)] = GD
cx, cy = W / 2, H / 2
dm = np.abs(xx - cx) / 300 + np.abs(yy - cy) / 450                                # stepped central diamond
for k, c in enumerate((GD, NV, IV, NV, GD)):
    col[np.floor(dm * 10) == 9 - 2 * k] = c
col[dm < 0.12] = GD
tuft = r_.normal(0, 1, (H // 2 + 1, W // 2 + 1))[(yy // 2).astype(int), (xx // 2).astype(int)]; fib = r_.normal(0, 1, (H, W))
col = col * (1 + 0.035 * tuft[..., None] + 0.02 * fib[..., None])
save("DecoRug001", {"Color": col, "NormalGL": normal_from(0.5 + 0.25 * tuft + 0.15 * fib, 0.9), "Roughness": (0.92 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 200, "dimY_cm": 300, "desc": "original Art Deco cut-pile wool rug: navy field, gold corner fans and double border, stepped gold and ivory central diamond, 2.0 x 3.0 m, mapped once"})

# ================================================================ batch 21 (Arabic family: Saudi heritage, Gulf, Islamic, Levant / Persian / Ottoman)
def _wob(r_, n, sigma, amp):
    return amp * _fine(r_, n, sigma)


# ---------------------------------------------------------------- Asiri Al-Qatt hand-painted bands (original composition), 0.60 m tile
r_ = np.random.default_rng(301); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
yw = yy + _wob(r_, n, 40, 3.0); xw = xx + _wob(r_, n, 40, 2.0)                   # hand-drawn wobble
RD, YL, GN, BL, BK, WH, OR = (np.array(c, float) for c in ((176, 36, 40), (232, 186, 40), (34, 112, 72), (40, 76, 140), (30, 28, 30), (236, 228, 212), (214, 110, 42)))
col = np.zeros((n, n, 3)) + WH
bands = [(0, 18, BK), (18, 120, "tri_r"), (120, 134, BK), (134, 250, "dia_g"), (250, 262, BK), (262, 330, "chk_b"),
         (330, 342, BK), (342, 470, "zig_y"), (470, 482, BK), (482, 560, OR), (560, 572, BK), (572, 700, "tri_g"),
         (700, 712, BK), (712, 830, "dia_r"), (830, 842, BK), (842, 940, "chk_y"), (940, 952, BK), (952, 1024, BL)]
for y0, y1, kind in bands:
    m = (yw >= y0) & (yw < y1)
    if not isinstance(kind, str):
        col[m] = kind; continue
    ry = (yw - y0) / (y1 - y0)
    if kind.startswith("tri"):
        p = 128; ph = (xw % p) / p; tri = np.abs(ph - 0.5) * 2 < ry
        col[m] = YL if kind == "tri_r" else WH; col[m & tri] = RD if kind == "tri_r" else GN
    elif kind.startswith("dia"):
        p = 116; ph = (xw % p) / p; dia = np.abs(ph - 0.5) * 2 + np.abs(ry - 0.5) * 2 < 0.9
        col[m] = GN if kind == "dia_g" else RD; col[m & dia] = YL if kind == "dia_g" else WH
        col[m & (np.abs(ph - 0.5) * 2 + np.abs(ry - 0.5) * 2 < 0.35)] = RD if kind == "dia_g" else BL
    elif kind.startswith("chk"):
        p = 64; c = ((xw // p) + (ry > 0.5)) % 2 == 0
        col[m] = BL if kind == "chk_b" else YL; col[m & c] = WH if kind == "chk_b" else RD
    elif kind == "zig_y":
        p = 128; ph = (xw % p) / p; z = np.abs(np.abs(ph - 0.5) * 2 - ry) < 0.22
        col[m] = RD; col[m & z] = YL
brush = _blur(r_.normal(0, 1, (n, n)), 1) * 0.6 + _wob(r_, n, 6, 0.6)
lime = _fine(r_, n, 25)
col = col * (1 + 0.04 * brush[..., None] + 0.03 * lime[..., None])
save("AlQatt001", {"Color": col, "NormalGL": normal_from(0.25 * lime + 0.12 * brush, 0.6),
                   "Roughness": (0.78 + 0.05 * brush).clip(0, 1) * 255},
     {"dimX_cm": 60, "dimY_cm": 60, "desc": "original Al-Qatt Al-Asiri style hand-painted bands (red triangles, green diamonds, blue checks, yellow zigzags with black rules) in matt mineral paint on lime plaster, 0.60 m tile"})

# ---------------------------------------------------------------- zellige: eight-point stars and crosses, hand-cut glazed terracotta, 0.20 m repeat
r_ = np.random.default_rng(302); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
u, v = (xx % 256) - 128, (yy % 256) - 128                                         # one star per 5 cm cell (cell = 256 px)
sq1 = np.maximum(np.abs(u), np.abs(v)); sq2 = (np.abs(u) + np.abs(v)) / np.sqrt(2)
star = np.minimum(sq1, sq2) < 76                                                 # union of two squares = eight-point star
G1, G2, WHt, CB = np.array((32, 104, 82), float), np.array((44, 124, 98), float), np.array((232, 228, 214), float), np.array((34, 66, 120), float)
cell = (xx // 256 + yy // 256) % 2
tone_s = r_.normal(0, 1, (4, 4))[(yy // 256).astype(int) % 4, (xx // 256).astype(int) % 4]
col = np.where(star[..., None], np.where(cell[..., None] == 0, G1, CB), WHt)
gr = (np.abs(np.minimum(sq1, sq2) - 76) < 4) | (np.abs(np.abs(u) - 128) < 3) & (np.minimum(sq1, sq2) > 120) | (np.abs(np.abs(v) - 128) < 3) & (np.minimum(sq1, sq2) > 120)                                   # grout round each star
col[gr] = (176, 168, 152)
glz = _fine(r_, n, 18); pit = (np.abs(_fine(r_, n, 1.2)) > 2.6)
col = col * (1 + np.where(star, 0.07, 0.025)[..., None] * glz[..., None] + 0.03 * tone_s[..., None])
col[pit & star] *= 0.85
hgt = 0.6 * glz + (~gr) * 1.0 - 0.3 * pit
save("ZelligeStar001", {"Color": col, "NormalGL": normal_from(hgt, 0.9),
                        "Roughness": np.where(gr, 0.85, 0.12 + 0.05 * np.abs(glz)).clip(0, 1) * 255},
     {"dimX_cm": 20, "dimY_cm": 20, "desc": "hand-cut zellige: emerald and cobalt eight-point stars on white, uneven glossy glaze with pitting, sand grout, 0.20 m repeat"})

# ---------------------------------------------------------------- tadelakt (burnished lime plaster), warm blush, 0.8 m tile
r_ = np.random.default_rng(303); n = 1024
cloud = _fine(r_, n, 60); mid = _fine(r_, n, 14)
yy, xx = np.mgrid[0:n, 0:n].astype(float)
trowel = np.zeros((n, n))
for k in range(40):                                                               # burnishing arcs
    cx, cy, rr = r_.random() * n, r_.random() * n, 80 + r_.random() * 160
    d = np.hypot(((xx - cx + n / 2) % n) - n / 2, ((yy - cy + n / 2) % n) - n / 2)
    trowel += np.exp(-((d - rr) / 6) ** 2) * 0.5
col = np.zeros((n, n, 3)) + np.array((198, 164, 140)) * (1 + 0.025 * cloud[..., None] + 0.012 * mid[..., None] - 0.02 * trowel[..., None])
save("Tadelakt001", {"Color": col, "NormalGL": normal_from(0.2 * cloud + 0.15 * trowel, 0.4),
                     "Roughness": (0.30 + 0.06 * cloud - 0.05 * trowel).clip(0, 1) * 255},
     {"dimX_cm": 80, "dimY_cm": 80, "desc": "tadelakt: lime plaster burnished with stone and black soap, warm blush clay tone with soft cloud and trowel arcs, satin sheen, 0.8 m tile"})

# ---------------------------------------------------------------- mother-of-pearl and bone inlay on dark walnut (original star-and-cross field), 0.24 m repeat
r_ = np.random.default_rng(304); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
WAL = np.array((66, 42, 28), float)
grain = _fine(r_, n, 3) + 0.6 * np.sin((yy + 30 * _fine(r_, n, 60)) / 5.0)
col = np.zeros((n, n, 3)) + WAL * (1 + 0.08 * grain[..., None])
u, v = (xx % 256) - 128, (yy % 256) - 128                                         # star every 4 cm (0.16 m repeat)
sq1 = np.maximum(np.abs(u), np.abs(v)); sq2 = (np.abs(u) + np.abs(v)) / np.sqrt(2)
st = np.minimum(sq1, sq2)
u2, v2 = ((xx + 128) % 256) - 128, ((yy + 128) % 256) - 128                        # small crosses between
cross = ((np.abs(u2) < 8) & (np.abs(v2) < 26)) | ((np.abs(v2) < 8) & (np.abs(u2) < 26))
mop = (st < 46) | cross
bone = (np.abs(st - 58) < 3) | (np.abs(sq1 - 125) < 2.5)                             # bone fillets
iri = np.dstack([np.sin(_fine(r_, n, 8) * 2.0 + p) for p in (0, 2.1, 4.2)])        # iridescent shimmer
pearl = 228 + 14 * iri + 6 * _fine(r_, n, 1.5)[..., None]
col[mop] = pearl[mop]
col[bone] = (222, 212, 186)
save("MotherOfPearlInlay001", {"Color": col, "NormalGL": normal_from(0.2 * grain + 0.4 * mop + 0.3 * bone, 0.5),
                               "Roughness": np.where(mop, 0.12, np.where(bone, 0.35, 0.32 + 0.04 * grain)).clip(0, 1) * 255},
     {"dimX_cm": 16, "dimY_cm": 16, "desc": "Damascene-style inlay: small mother-of-pearl eight-point stars and crosses with bone fillets set in dark walnut, French-polished, 0.16 m repeat (original layout)"})

# ---------------------------------------------------------------- Iznik-style tile (original tulip, carnation and saz-leaf composition), 0.25 m tile with grout
r_ = np.random.default_rng(305); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float) / n
W_, CO, TQ, RD2, GR2 = (np.array(c, float) for c in ((240, 238, 230), (28, 62, 150), (40, 150, 160), (176, 44, 40), (52, 120, 72)))
col = np.zeros((n, n, 3)) + W_
cx, cy = xx - 0.5, yy - 0.5
th = np.arctan2(cy, cx); rr = np.hypot(cx, cy)
col[np.abs(rr - 0.20) < 0.010] = TQ                                                # turquoise vine ring
for ox in np.linspace(0.06, 0.94, 6):                                              # small cobalt florets in the ground
    for oy in np.linspace(0.06, 0.94, 6):
        if abs(ox - 0.5) + abs(oy - 0.5) < 0.38 or min(ox, oy, 1 - ox, 1 - oy) < 0.1: continue
        fr = np.hypot(xx - ox, yy - oy); ft = np.arctan2(yy - oy, xx - ox)
        col[fr < 0.022 * (0.6 + 0.4 * np.abs(np.cos(2.5 * ft)))] = CO
        col[fr < 0.007] = RD2
col[(rr < 0.11)] = CO                                                              # central rosette
col[(rr < 0.11) & (np.cos(8 * th) > 0.3) & (rr > 0.05)] = TQ
col[rr < 0.035] = RD2
for k in range(4):                                                                # four saz leaves (serrated, curved) on the diagonals
    a = np.pi / 4 + k * np.pi / 2
    lu = cx * np.cos(a) + cy * np.sin(a) - 0.14; lv = -cx * np.sin(a) + cy * np.cos(a)
    lv2 = lv - 0.6 * lu ** 2
    w = 0.07 * np.sin(np.pi * np.clip(lu / 0.30, 0, 1)) ** 0.8 * (1 + 0.12 * np.sin(lu * 90))
    leaf = (lu > 0) & (lu < 0.30) & (np.abs(lv2) < w)
    col[leaf] = CO; col[leaf & (np.abs(lv2) < w * 0.25)] = TQ
for k in range(4):                                                                # four tulips on the axes
    a = k * np.pi / 2
    lu = cx * np.cos(a) + cy * np.sin(a) - 0.30; lv = -cx * np.sin(a) + cy * np.cos(a)
    cup = (lu > -0.04) & (lu < 0.06) & (np.abs(lv) < 0.045 * (1 - ((lu - 0.01) / 0.06) ** 2) + 0.005)
    col[cup] = RD2
    col[cup & (np.abs(lv) < 0.008) & (lu > 0.0)] = W_
    col[(lu < -0.04) & (lu > -0.16) & (np.abs(lv + 0.01 * np.sin(lu * 40)) < 0.006)] = GR2   # stem
    col[(lu > -0.12) & (lu < -0.05) & (np.abs(np.abs(lv) - 0.03 - 0.3 * (lu + 0.12)) < 0.01)] = GR2
corner = np.minimum(np.minimum(np.hypot(xx, yy), np.hypot(1 - xx, yy)), np.minimum(np.hypot(xx, 1 - yy), np.hypot(1 - xx, 1 - yy)))
col[corner < 0.12] = CO; col[(corner < 0.08)] = W_; col[corner < 0.05] = RD2       # quarter-rosettes meet at tile corners
border = np.minimum(np.minimum(xx, 1 - xx), np.minimum(yy, 1 - yy))
grout = border < 0.006
gl = _fine(r_, n, 20); run = _fine(r_, n, 3)
col = col * (1 + 0.03 * gl[..., None] + 0.02 * run[..., None])
col[grout] = (196, 190, 176)
rl = lambda a: np.roll(a, 819, axis=0)                                            # shift so the tile joint sits 5 cm above the panel base (frame width)
save("IznikTile001", {"Color": rl(col), "NormalGL": rl(normal_from(0.3 * gl + 1.2 * (~grout) + 0.1 * (col[..., 2] < 160), 0.6)),
                      "Roughness": rl(np.where(grout, 0.85, 0.10 + 0.04 * np.abs(gl)).clip(0, 1) * 255)},
     {"dimX_cm": 25, "dimY_cm": 25, "desc": "original Iznik-style fritware tile: cobalt saz leaves, coral-red tulips, turquoise rosette and green stems on white slip under clear glaze, 25 cm tile with 1.5 mm grout"})

# ---------------------------------------------------------------- Ottoman-style crimson and gold silk velvet (catma-like), same ogee/flower generator
damask("OttomanVelvet001", (128, 22, 30), (198, 156, 84), 306,
       "original Ottoman-style voided silk velvet: crimson pile with a gold-thread flower, leaves and ogee lattice, 0.64 m half-drop repeat", figure_rough=0.38, ground_rough=0.72)

# ---------------------------------------------------------------- Sadu upholstery fabric (tileable bands), 0.40 m repeat
r_ = np.random.default_rng(307); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
K2, R3, W3, C3, O3 = (np.array(c, float) for c in ((30, 26, 24), (150, 36, 32), (228, 218, 198), (176, 132, 86), (198, 106, 48)))
col = np.zeros((n, n, 3)) + R3
def rows(y0, y1, c): col[(yy >= y0) & (yy < y1)] = c
rows(0, 60, K2); rows(60, 70, W3); rows(70, 180, R3); rows(180, 190, W3); rows(190, 330, K2); rows(330, 340, W3)
ry = (yy - 70) / 110; ph = (xx % 64) / 64
col[(yy >= 70) & (yy < 180) & (np.abs(ph - 0.5) * 2 < ry)] = W3                      # white triangles
ry = (yy - 190) / 140; ph = (xx % 128) / 128
col[(yy >= 190) & (yy < 330) & ((np.abs(ph - 0.5) * 2 + np.abs(ry - 0.5) * 2) < 0.8)] = R3   # red diamonds on black
col[(yy >= 190) & (yy < 330) & ((np.abs(ph - 0.5) * 2 + np.abs(ry - 0.5) * 2) < 0.3)] = W3
rows(340, 520, C3); rows(520, 530, K2)
col[(yy >= 340) & (yy < 520) & (((xx // 16) + (yy // 16)) % 2 == 0)] = O3                # camel and orange checks (warp-faced)
rows(530, 700, R3); rows(700, 712, W3); rows(712, 840, K2); rows(840, 852, W3); rows(852, 1024, R3)
ph = (xx % 96) / 96; ry = (yy - 712) / 128
col[(yy >= 712) & (yy < 840) & (np.abs(np.abs(ph - 0.5) * 2 - ry) < 0.18)] = W3       # white zigzag on black
warp = np.sin(xx * np.pi / 2.0) * 0.5 + 0.5; fib = r_.normal(0, 1, (n, n)); ab = _blur(r_.normal(0, 1, (n, n)), 12)
col = col * (1 + 0.05 * warp[..., None] + 0.04 * fib[..., None] + 0.05 * ab[..., None])
save("SaduFabric001", {"Color": col, "NormalGL": normal_from(0.6 * warp + 0.3 * fib, 0.7), "Roughness": (0.92 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 40, "dimY_cm": 40, "desc": "Sadu-style warp-faced wool upholstery: black, red, white, camel and orange bands with triangles, diamonds, checks and zigzag, 0.40 m repeat (original arrangement)"})

# ---------------------------------------------------------------- AlUla red sandstone (honed), bedded, 0.6 m tile
r_ = np.random.default_rng(308); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
bed = yy + 25 * _fine(r_, n, 120) + 6 * _fine(r_, n, 30)
layers = np.sin(bed / 18.0) * 0.5 + np.sin(bed / 7.3) * 0.25
grain = r_.normal(0, 1, (n, n)); cl = _fine(r_, n, 50)
base = np.array((158, 102, 68), float)
speck = (r_.random((n, n)) > 0.985) * r_.choice([-1, 1], (n, n))
col = base * (1 + 0.07 * layers[..., None] + 0.015 * cl[..., None] + 0.10 * grain[..., None] + 0.12 * speck[..., None])
col[..., 2] *= (1 - 0.03 * layers)
save("SandstoneRed001", {"Color": col, "NormalGL": normal_from(0.25 * grain + 0.3 * layers, 0.5),
                         "Roughness": (0.86 + 0.03 * grain.clip(-2, 2)) * 255},
     {"dimX_cm": 60, "dimY_cm": 60, "desc": "honed desert sandstone, warm red-ochre with faint cross-bedding, fine grain, sealed, 0.6 m tile"})

# ---------------------------------------------------------------- khoos: plaited palm-leaf strips with dyed bands, 0.30 m repeat
r_ = np.random.default_rng(309); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
w = 68                                                                            # 20 mm strips, herringbone plait
a = ((xx + yy) // w) % 2; b = ((xx - yy) // w) % 2
over = ((xx // w + yy // w) % 2).astype(bool)
s = np.where(over, (xx + yy) % w, (xx - yy) % w) / w
NAT, MAG, GRN = np.array((206, 178, 120), float), np.array((150, 40, 80), float), np.array((50, 110, 70), float)
dye = np.where((yy % 512 > 200) & (yy % 512 < 260), 1, np.where((yy % 512 > 300) & (yy % 512 < 340), 2, 0))
c0 = np.where((dye == 1)[..., None], MAG, np.where((dye == 2)[..., None], GRN, NAT))
vein = np.sin(np.where(over, xx - yy, xx + yy) * np.pi / 3.0) * 0.5 + 0.5
col = c0 * (0.8 + 0.25 * np.sin(np.pi * s)[..., None]) * (1 + 0.05 * vein[..., None] + 0.04 * _fine(r_, n, 10)[..., None])
save("PalmWeave001", {"Color": col, "NormalGL": normal_from(1.2 * np.sin(np.pi * s) + 0.15 * vein + 0.3 * over, 0.8),
                      "Roughness": (0.62 + 0.06 * vein).clip(0, 1) * 255},
     {"dimX_cm": 30, "dimY_cm": 30, "desc": "khoos: plaited date-palm leaf strips, 12 mm, natural straw with magenta and green dyed bands, 0.30 m repeat"})

# ---------------------------------------------------------------- glazes, paints and silver
gloss("TurquoiseGlaze001", (38, 150, 156), 310, "Persian turquoise alkaline glaze on fritware, glossy, faint pooling, 0.5 m tile")
paint("PaintHijaziGreen001", (36, 86, 66), 311, "deep Hijazi green oil-based enamel on hardwood (rawashin), satin, 0.5 m tile")
metal_finish("SilverEngraved001", (206, 204, 198), 0.22, 312, "sterling silver, lightly polished with soft tarnish in the hollows, 0.2 m tile", speck=0.03)

# ---------------------------------------------------------------- Persian-style medallion carpet, 2.5 x 3.5 m (original design, 1 px = 2 mm)
r_ = np.random.default_rng(313)
W, H = 1250, 1750
yy, xx = np.mgrid[0:H, 0:W].astype(float)
RED, NAVY, IVO, GOLDp, GRN, SKY, BRN = (np.array(c, float) for c in ((142, 30, 34), (26, 34, 64), (226, 214, 188), (200, 150, 70), (64, 104, 72), (110, 140, 168), (70, 40, 30)))
col = np.zeros((H, W, 3)) + RED
# field: all-over small-scale diamond lattice with rosettes at nodes and leaves in the cells (herati-like but original)
P = 56
lu, lv = (xx % P) - P / 2, (yy % P) - P / 2
lat = np.abs(np.abs(lu) + np.abs(lv) - P / 2) < 1.6
col[lat] = NAVY
node = np.hypot(((xx + P / 2) % P) - P / 2, ((yy + P / 2) % P) - P / 2)
col[node < 7] = IVO; col[node < 3] = NAVY
ce = np.hypot(lu, lv); cth = np.arctan2(lv, lu)
col[(ce < 9) & (np.cos(4 * cth) > 0.2)] = GOLDp
col[ce < 3] = RED
for a in (0.25, 1.25, 2.25, 3.25):                                             # four tiny curved leaves per cell
    ang = a * np.pi / 2 + np.pi / 4
    pu = lu * np.cos(ang) + lv * np.sin(ang) - 14; pv = -lu * np.sin(ang) + lv * np.cos(ang) - 0.05 * pu ** 2
    col[(np.abs(pu) < 6) & (np.abs(pv) < 2.4 * np.sqrt(np.clip(1 - (pu / 6) ** 2, 0, 1)))] = GRN
# medallion: 16-lobed, navy ground, ivory outline, red core with a star
cx, cy = W / 2, H / 2
dx_, dy_ = (xx - cx) / 300, (yy - cy) / 300
rr = np.hypot(dx_, dy_ * 0.86); th = np.arctan2(dy_, dx_)
lob = 1 + 0.07 * np.abs(np.cos(8 * th))
med = rr < lob
col[med] = NAVY
col[np.abs(rr - lob) < 0.018] = IVO
col[(rr < lob - 0.05) & (np.abs(rr - (lob - 0.12)) < 0.008)] = GOLDp
vine = (rr < 0.86) & (rr > 0.46) & (np.abs(np.sin(6 * th + 10 * rr)) < 0.2)     # spiralling vine in the medallion
col[vine] = SKY
fl = (rr < 0.86) & (rr > 0.46) & (np.hypot(((th * 6 / np.pi) % 1) - 0.5, (rr - 0.66) * 4) < 0.24)
col[fl] = IVO
col[fl & (np.hypot(((th * 6 / np.pi) % 1) - 0.5, (rr - 0.66) * 4) < 0.12)] = RED
fl2 = (np.hypot(((th * 12 / np.pi + 0.5) % 1) - 0.5, (rr - 0.92) * 9) < 0.28) & med
col[fl2] = GOLDp
core = rr < 0.42
col[core] = RED
st = np.minimum(np.maximum(np.abs(dx_), np.abs(dy_)), (np.abs(dx_) + np.abs(dy_)) / np.sqrt(2))
col[st < 0.22] = GOLDp; col[st < 0.15] = NAVY; col[st < 0.07] = IVO
for sgn in (-1, 1):                                                            # pendants
    pdy = (yy - cy - sgn * 395) / 60
    pend = (np.abs(xx - cx) / 80 + np.abs(pdy) < 1)
    col[pend] = NAVY; col[pend & (np.abs(xx - cx) / 80 + np.abs(pdy) > 0.82)] = IVO
    col[(np.abs(xx - cx) / 80 + np.abs(pdy) < 0.35)] = GOLDp
# corners: quarter medallions
for sx in (0, 1):
    for sy in (0, 1):
        ox, oy = 150 + sx * (W - 301), 150 + sy * (H - 301)
        q = np.hypot((xx - ox) / 230, (yy - oy) / 230)
        inq = ((xx - ox) * (1 - 2 * sx) >= 0) & ((yy - oy) * (1 - 2 * sy) >= 0)
        col[inq & (q < 1.0)] = NAVY
        col[inq & (np.abs(q - 1.0) < 0.02)] = IVO
        col[inq & (q < 0.8) & (np.abs(np.sin(5 * np.arctan2(yy - oy, xx - ox) + 8 * q)) < 0.14)] = SKY
        col[inq & (q < 0.3)] = GOLDp
# borders (outside in): outer guard, main border with cartouches and rosettes, inner guard
d = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy))
t = np.where(np.minimum(xx, W - 1 - xx) < np.minimum(yy, H - 1 - yy), yy, xx)
col[d < 150] = NAVY
g1 = (d >= 8) & (d < 30); col[g1] = IVO
col[g1 & ((((t + d) // 8) % 2) == 0) & (((t - d) // 8) % 2 == 0)] = RED          # reciprocal small checks
main = (d >= 38) & (d < 116)
dm = d - 77; tm = (t % 120) - 60
cart = main & (np.abs(tm) / 52 + np.abs(dm) / 34 < 1)                            # cartouches
col[cart] = RED
col[cart & (np.hypot(tm, dm) < 14)] = IVO
col[cart & (np.hypot(tm, dm) < 6)] = GOLDp
ros = main & (np.hypot(((t + 60) % 120) - 60, dm) < 18)
col[ros] = GOLDp; col[ros & (np.hypot(((t + 60) % 120) - 60, dm) < 8)] = RED
col[main & (np.abs(np.abs(dm) - 37) < 2)] = GOLDp
g2 = (d >= 124) & (d < 144); col[g2] = GOLDp
col[g2 & ((t // 14) % 2 == 0) & (np.abs(d - 134) < 4)] = NAVY
col[(d >= 0) & (d < 6)] = BRN                                                   # overcast selvedge
col[((d >= 30) & (d < 38)) | ((d >= 116) & (d < 124)) | (d >= 144) & (d < 150)] = RED
# pile, knots, abrash and wear
knot = (np.sin(xx * np.pi / 1.0) * np.sin(yy * np.pi / 1.0)) * 0.5
ab = (_blur(r_.normal(0, 1, (H // 25 + 1, 1)), 1)[(yy // 25).astype(int), 0]) * 0.035   # horizontal abrash bands
fib = r_.normal(0, 1, (H, W)); cl = _blur(r_.normal(0, 1, (H // 4 + 1, W // 4 + 1)), 6)[(yy // 4).astype(int), (xx // 4).astype(int)]
col = col * (1 + ab[..., None] + 0.03 * fib[..., None] + 0.04 * cl[..., None] + 0.02 * knot[..., None])
save("PersianRug001", {"Color": col, "NormalGL": normal_from(0.5 + 0.3 * fib + 0.15 * knot, 0.8), "Roughness": (0.93 + 0.03 * fib.clip(-1, 1)) * 255},
     {"dimX_cm": 250, "dimY_cm": 350, "desc": "original Persian-style hand-knotted wool carpet: red field with a dense lattice of rosettes and leaves, 16-lobed navy medallion with pendants, quarter-medallion corners, navy main border with cartouches and rosettes, guard stripes, abrash, 2.5 x 3.5 m, mapped once"})
