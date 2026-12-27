"""Owned texture sets added while fixing the style sofas (batch 25 fixes). Drawn by this script,
so owned outright. Usage: python3 -I tools/make_owned_textures_b25.py <asset-library root>
  ConcreteBoard001     board-formed (board-marked) concrete, as used in brutalist work: 150 mm
                       plank impressions with timber grain, joint ridges and form-tie holes, 1.2 m tile
  SandstoneAlUla001    honed AlUla-type sandstone, sand-ochre, granular with quartz glints and faint
                       straight bedding (no wavy streaks, so it does not read as wood), 0.6 m tile
  OttomanVelvet002     catma-type voided velvet: crimson cut pile with a metallic gold-thread ground
                       in the figure (Metalness map), large ogee and carnation repeat, 0.64 m tile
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
               "generator": "tools/make_owned_textures_b25.py", "description": info["desc"]},
              open(os.path.join(ROOT, "_sources", "owned", name, "source.json"), "w"), indent=1)
    print("ok", name)


def _fft_conv(a, k):
    K = np.zeros_like(a); kh, kw = k.shape; K[:kh, :kw] = k
    K = np.roll(K, (-(kh // 2), -(kw // 2)), axis=(0, 1))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * np.fft.fft2(K)))


def _noise(r_, n, sigma, m=None):
    m = m or n
    ky = np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / sigma) ** 2))
    kx = np.exp(-((np.minimum(np.arange(m), m - np.arange(m)) / sigma) ** 2))
    a = _fft_conv(r_.normal(0, 1, (n, m)), np.outer(ky, kx))
    return a / a.std()


def _aniso(r_, n, sy, sx):
    ky = np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / sy) ** 2))
    kx = np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / sx) ** 2))
    a = _fft_conv(r_.normal(0, 1, (n, n)), np.outer(ky, kx))
    return a / a.std()


def normal_from(h, s):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2
    n = np.dstack([-gx * s, gy * s, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return (n * 0.5 + 0.5) * 255


# ---------------------------------------------------------------- board-formed concrete, 1.2 m tile (2048 px, ~0.59 mm/px)
r_ = np.random.default_rng(401); n = 2048; px = 1200 / n
yy, xx = np.mgrid[0:n, 0:n].astype(float)
board = 150 / px                                                   # 150 mm planks, horizontal
bi = (yy // board).astype(int); fy = (yy % board) / board
tone = r_.normal(0, 1, 16)[bi % 16]                                 # each plank pour a little different
grain = _noise(r_, n, 1.5)
wood = 0.5 * _aniso(r_, n, 6, 45) + 0.5 * _aniso(r_, n, 14, 120)               # soft timber figure, no fine streaks
joint = np.exp(-((np.minimum(fy, 1 - fy) * board) / 2.2) ** 2)     # raised fin at each board joint
cloud = _noise(r_, n, 260); mid = _noise(r_, n, 30)
pores = (r_.random((n, n)) < 0.0016).astype(float)
pores = _fft_conv(pores, np.outer(*(2 * [np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / 1.8) ** 2))]))); pores /= pores.max()
ties = np.zeros((n, n))                                             # form-tie cones, 600 mm grid
for ty in (0.5, 1.5):
    for tx in (0.25, 0.75):
        d = np.hypot(((xx - tx * n + n / 2) % n) - n / 2, ((yy - ty * board * 4 + n / 2) % n) - n / 2)
        ties = np.maximum(ties, np.clip(1.4 - d / 30, 0, 1))
agg = (r_.random((n, n)) < 0.02).astype(float); agg = _fft_conv(agg, np.outer(*(2 * [np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / 1.2) ** 2))])))
agg = agg / agg.max() * r_.choice([-1.0, 1.0], (n, n))
blot = _noise(r_, n, 70)
base = np.array((118, 114, 106), float)
shade = 1 + 0.09 * cloud + 0.07 * blot + 0.04 * mid + 0.015 * wood + 0.025 * grain + 0.06 * agg - 0.30 * pores - 0.07 * joint - 0.55 * ties
col = base * (shade + 0.06 * tone)[..., None]
hgt = 0.4 * wood + 0.35 * grain + 0.3 * agg - 2.0 * pores + 1.6 * joint - 4.0 * ties + 0.3 * mid
hgt = 0.15 * wood + 0.6 * agg + 0.3 * mid - 1.5 * pores + 0.8 * joint - 3.0 * ties
save("ConcreteBoard001", {"Color": col, "NormalGL": normal_from(hgt, 0.35),
                          "Roughness": (0.93 + 0.03 * cloud + 0.04 * pores).clip(0, 1) * 255},
     {"dimX_cm": 120, "dimY_cm": 120, "desc": "board-formed concrete: 150 mm timber plank impressions with grain, joint fins, pinholes and form-tie holes on a 600 mm grid, sealed matt, 1.2 m tile"})

# ---------------------------------------------------------------- AlUla-type sandstone, honed, 0.6 m tile
r_ = np.random.default_rng(402); n = 1024
yy, xx = np.mgrid[0:n, 0:n].astype(float)
bed = yy + 3.0 * _noise(r_, n, 200)                                 # almost straight bedding
layers = 0.6 * np.sin(bed * 2 * np.pi / 170) + 0.35 * np.sin(bed * 2 * np.pi / 53 + 1.0) + 0.5 * np.sign(np.sin(bed * 2 * np.pi / 341)) * 0.5
sand = r_.normal(0, 1, (n, n)); sand2 = _noise(r_, n, 1.2)
cl = _noise(r_, n, 90); iron = np.clip(_noise(r_, n, 140) - 0.5, 0, None)
quartz = (r_.random((n, n)) > 0.985).astype(float)
pits = (r_.random((n, n)) > 0.9985).astype(float); pits = np.clip(_fft_conv(pits, np.outer(*(2 * [np.exp(-((np.minimum(np.arange(n), n - np.arange(n)) / 2.5) ** 2))]))), 0, 1)
dark = (r_.random((n, n)) > 0.994).astype(float)
base = np.array((172, 124, 88), float)                              # warm AlUla ochre, less saturated
col = base * (1 + 0.035 * layers[..., None] + 0.07 * cl[..., None] + 0.07 * sand[..., None] + 0.05 * sand2[..., None]
              + 0.25 * quartz[..., None] - 0.35 * dark[..., None] - 0.4 * pits[..., None])
col[..., 1] *= (1 - 0.05 * iron); col[..., 2] *= (1 - 0.09 * iron)   # iron staining, slightly redder
save("SandstoneAlUla001", {"Color": col, "NormalGL": normal_from(0.35 * sand + 0.45 * sand2 + 0.03 * layers - 3.0 * pits, 0.9),
                           "Roughness": (0.88 + 0.03 * sand.clip(-2, 2) - 0.25 * quartz).clip(0, 1) * 255},
     {"dimX_cm": 60, "dimY_cm": 60, "desc": "honed AlUla-type sandstone, sand-ochre with iron staining, granular with quartz glints, faint straight bedding, 0.6 m tile"})

# ---------------------------------------------------------------- catma voided velvet: crimson pile, metallic gold figure
r_ = np.random.default_rng(403); n = 2048
v, u = np.mgrid[0:n, 0:n] / n
m = np.zeros((n, n), bool)
ogee = np.zeros((n, n), bool)
for ox in (0.0, 0.5, 1.0):                                           # ogee lattice of gold bands
    c = ox + 0.20 * np.sin(2 * np.pi * v + (0 if ox != 0.5 else np.pi))
    ogee |= np.abs(u - c) < 0.012
for cx, cy in ((0.25, 0.25), (0.75, 0.75), (0.25, 1.25), (0.75, -0.25), (-0.25, 0.75), (1.25, 0.25)):
    du, dv = u - cx, v - cy
    th = np.arctan2(dv, du); rr = np.hypot(du, dv * 0.85)
    m |= rr < 0.13 * (0.62 + 0.38 * np.abs(np.cos(4 * th)))           # large carnation / pomegranate roundel
    m |= (rr > 0.165) & (rr < 0.182)                                  # ring
    for k in range(6):                                                # tulip spikes on the ring
        a = k * np.pi / 3 + np.pi / 6
        lu, lv = du * np.cos(a) + dv * np.sin(a) - 0.19, -du * np.sin(a) + dv * np.cos(a)
        m |= (lu > 0) & (lu < 0.07) & (np.abs(lv) < 0.022 * (1 - lu / 0.07))
inner = np.zeros((n, n), bool)                                        # crimson pile details back inside the gold
for cx, cy in ((0.25, 0.25), (0.75, 0.75)):
    du, dv = u - cx, v - cy; th = np.arctan2(dv, du); rr = np.hypot(du, dv * 0.85)
    inner |= (rr < 0.085 * (0.6 + 0.4 * np.abs(np.cos(4 * th)))) & (rr > 0.03)
gold = (m | ogee) & ~inner
pile = _noise(r_, n, 0.9); pile2 = _noise(r_, n, 6); crush = _noise(r_, n, 140)
weave = np.sin((np.arange(n)[None, :] + np.arange(n)[:, None]) * 2 * np.pi / 5)
g = gold.astype(float)
CRIM, GOLD = np.array((120, 16, 26), float), np.array((205, 160, 82), float)
col = CRIM * (1 + 0.06 * pile[..., None] + 0.05 * pile2[..., None] + 0.10 * crush[..., None]) * (1 - g[..., None]) \
      + GOLD * (1 + 0.08 * weave[..., None] + 0.05 * pile[..., None]) * g[..., None]
# the pile stands about 2 mm above the flat metal-thread ground: step at the figure edge
hgt = (1 - g) * (1.0 + 0.25 * pile + 0.15 * pile2) + g * 0.2 * weave
save("OttomanVelvet002", {"Color": col, "NormalGL": normal_from(hgt, 2.2),
                          "Roughness": np.where(gold, 0.34 + 0.05 * weave, 0.62 + 0.06 * pile + 0.05 * crush).clip(0, 1) * 255,
                          "Metalness": g * 0.85 * 255},
     {"dimX_cm": 64, "dimY_cm": 64, "desc": "catma-type voided silk velvet: crimson cut pile with the figure left as a flat gold metal-thread ground, large carnation roundels in an ogee lattice, 0.64 m repeat (original arrangement)"})
