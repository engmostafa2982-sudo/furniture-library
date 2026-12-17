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
