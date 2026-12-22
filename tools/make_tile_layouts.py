"""Lay real stone into tile patterns: cut tiles from CC0 ambientCG marble scans and arrange
them (checkerboard, herringbone), each tile from a different random part of the scan and
a random 90/180-degree turn, with grout and arrises. Output keeps ambientCG naming:
_sources/derived/<Name>/2K/<Name>_2K-JPG_<Map>.jpg + source.json (CC0 permits modification).
Usage: python3 -I tools/make_tile_layouts.py <asset-library root>"""
import os, sys, json
import numpy as np
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SRC_M = 1.2                                     # the scans cover 1.2 m (as catalogued)


def load(acg):
    d = os.path.join(ROOT, "_sources", "ambientcg", acg, "2K")
    return {k: np.asarray(Image.open(os.path.join(d, f"{acg}_2K-JPG_{k}.jpg")).convert("RGB"), dtype=np.float64)
            for k in ("Color", "NormalGL", "Roughness")}


def cut(S, r_, w_mm, h_mm, px_mm):
    """Random w x h mm piece of scan S, random turn, resampled to px_mm."""
    n = S["Color"].shape[0]; spm = n / (SRC_M * 1000)            # scan px per mm
    turn = r_.integers(0, 2) * 2                                  # 0 or 180 degrees keeps the vein direction family
    sw, sh = int(w_mm * spm), int(h_mm * spm)
    x0, y0 = r_.integers(0, n - sw), r_.integers(0, n - sh)
    out = {}
    for k, a in S.items():
        piece = a[y0:y0 + sh, x0:x0 + sw]
        piece = np.rot90(piece, turn // 90 * 1)
        if turn and k == "NormalGL":                              # 180-degree turn flips both tangent axes
            piece = piece.copy(); piece[..., 0] = 255 - piece[..., 0]; piece[..., 1] = 255 - piece[..., 1]
        im = Image.fromarray(np.clip(piece, 0, 255).astype(np.uint8)).resize((int(round(w_mm / px_mm)), int(round(h_mm / px_mm))), Image.LANCZOS)
        out[k] = np.asarray(im, dtype=np.float64)
    return out


def rotate90(t):
    o = {}
    for k, a in t.items():
        b = np.rot90(a, 1).copy()
        if k == "NormalGL":                                       # 90-degree turn: (x, y) -> (-y, x)
            x, y = b[..., 0].copy(), b[..., 1].copy(); b[..., 0] = 255 - y; b[..., 1] = x
        o[k] = b
    return o


def finish(M, grout_mask, edge, grout_rgb, grout_w):
    col, nrm, ro = M["Color"], M["NormalGL"], M["Roughness"]
    col[grout_mask] = grout_rgb
    ro[grout_mask] = 0.9 * 255
    bev = np.clip(edge / (grout_w * 1.2 + 1e-6), 0, 1)
    gy, gx = np.gradient(bev - 1.0 * grout_mask)
    s = 1.5
    n2 = np.dstack([-gx * s, gy * s, np.ones_like(bev)]); n2 /= np.linalg.norm(n2, axis=2, keepdims=True)
    base = nrm / 127.5 - 1.0
    comb = base + np.dstack([n2[..., 0], n2[..., 1], np.zeros_like(bev)])
    comb[..., 2] = np.maximum(comb[..., 2], 0.2); comb /= np.linalg.norm(comb, axis=2, keepdims=True)
    comb[grout_mask] = (0, 0, 1)
    return {"Color": col, "NormalGL": (comb * 0.5 + 0.5) * 255, "Roughness": ro}


def save(name, maps, srcs, dim_cm, note):
    d = os.path.join(ROOT, "_sources", "derived", name, "2K"); os.makedirs(d, exist_ok=True)
    for k, a in maps.items():
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(d, f"{name}_2K-JPG_{k}.jpg"), quality=95)
    json.dump({"id": name, "res": "2K", "license": "CC0 1.0", "license_url": "https://docs.ambientcg.com/license/",
               "source_url": " + ".join(f"https://ambientcg.com/view?id={s}" for s in srcs),
               "dimensionX_cm": dim_cm, "dimensionY_cm": dim_cm, "derived_from": " + ".join(srcs),
               "adjustment": note, "generator": "tools/make_tile_layouts.py"},
              open(os.path.join(ROOT, "_sources", "derived", name, "source.json"), "w"), indent=1)
    print("ok", name)


def checker(name, white, black, tile_mm, n, grout, seed, px_mm=0.5):
    r_ = np.random.default_rng(seed); W = load(white); B = load(black)
    tp = int(round(tile_mm / px_mm)); N = tp * n
    M = {k: np.zeros((N, N, 3)) for k in ("Color", "NormalGL", "Roughness")}
    for i in range(n):
        for j in range(n):
            t = cut(B if (i + j) % 2 else W, r_, tile_mm, tile_mm, px_mm)
            if (i + j) % 2 == 0 and r_.random() < 0.5: t = rotate90(t)
            for k in M: M[k][i * tp:(i + 1) * tp, j * tp:(j + 1) * tp] = t[k][:tp, :tp]
    yy, xx = np.mgrid[0:N, 0:N] * px_mm
    u, v = xx % tile_mm, yy % tile_mm
    edge = np.minimum(np.minimum(u, tile_mm - u), np.minimum(v, tile_mm - v))
    maps = finish(M, edge < grout / 2, edge, (196, 194, 188), grout)
    maps["Roughness"] = np.where(edge[..., None] < grout / 2, maps["Roughness"], np.maximum(maps["Roughness"], 0.30 * 255))   # honed
    save(name, maps, [white, black], tile_mm * n / 10,
         f"honed checkerboard: {tile_mm} x {tile_mm} mm tiles cut at random from {white} (white) and {black} (black), {grout} mm grout, roughness raised to at least 0.30 (honed)")


def herringbone(name, src, pw, pl, grout, seed, px_mm=0.25):
    r_ = np.random.default_rng(seed); S = load(src)
    L = int(round(pl / pw)); R = 2 * L; ppu = int(round(pw / px_mm)); N = R * ppu
    M = {k: np.zeros((N, N, 3)) for k in ("Color", "NormalGL", "Roughness")}
    lu = np.zeros((N, N)); lv = np.zeros((N, N))
    for m in range(-2 * L, 2 * L + 1):
        for k in range(-2 * R, 2 * R + 1):
            ox, oy = k + m * L, k - m * L
            for (x0, y0, wx, wy, hor) in ((ox, oy, L, 1, True), (ox, oy + 1, 1, L, False)):
                if not (-L <= x0 < R and -L <= y0 < R): continue
                t = cut(S, r_, pl, pw, px_mm)                         # long side along x
                if not hor: t = rotate90(t)
                for dx in range(wx):
                    for dy in range(wy):
                        cx, cy = (x0 + dx) % R, (y0 + dy) % R
                        ys, xs = slice(cy * ppu, (cy + 1) * ppu), slice(cx * ppu, (cx + 1) * ppu)
                        sy, sx = slice(dy * ppu, (dy + 1) * ppu), slice(dx * ppu, (dx + 1) * ppu)          # lattice y = image rows
                        for kk in M: M[kk][ys, xs] = t[kk][sy, sx]
                        a = np.arange(ppu) * px_mm
                        if hor: lu[ys, xs] = dx * pw + a[None, :]; lv[ys, xs] = a[:, None]
                        else: lu[ys, xs] = dy * pw + a[:, None]; lv[ys, xs] = a[None, :]
    edge = np.minimum(np.minimum(lu, pl - lu), np.minimum(lv, pw - lv))
    maps = finish(M, edge < grout / 2, edge, (206, 204, 198), grout)
    save(name, maps, [src], R * pw / 10,
         f"herringbone mosaic: {pw} x {pl} mm pieces cut at random from {src}, laid 90-degree herringbone, {grout} mm grout")


checker("TileMarbleChecker001", "Marble021", "Marble016", 300, 4, 2.0, 183)
herringbone("MosaicMarbleHerringbone001", "Marble021", 25, 100, 1.5, 184)
