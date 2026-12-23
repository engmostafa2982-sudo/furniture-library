"""Registers batch 19's owned materials in catalogue/materials_src.json (idempotent).
Textures are drawn by tools/make_owned_textures.py (owned outright). Prices per m2 are estimates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, "catalogue", "materials_src.json"); S = json.load(open(p))
def own(code, oid, typ, sub, en, ar, rep, applies, price, bsdf=None, xy=None):
    d = {"type": typ, "subtype": sub, "name_en": en, "name_ar": ar, "src_dir": f"_sources/owned/{oid}/2K", "acg_id": None,
         "owned_id": oid, "res": "2K", "repeat_m": rep, "tintable": False, "bsdf": bsdf or {}, "applies_to": applies,
         "price_sar_m2": price, "price_est": True}
    if xy: d["repeat_xy"] = xy
    S[code] = d
LAQ = ["body", "door", "drawer", "frame", "legs", "top", "panel", "wood", "shell"]
own("MAT-PNT-GWH-001", "GlossWhite001", "paint", "white high-gloss polyester lacquer, polished", "White high-gloss lacquer", "طلاء لاكيه أبيض لامع جدًا", 0.5, LAQ, 260, {"Coat Weight": 1.0, "Coat Roughness": 0.03})
own("MAT-PNT-GBK-001", "GlossBlack001", "paint", "black high-gloss polyester lacquer (piano finish)", "Black high-gloss lacquer (piano finish)", "طلاء لاكيه أسود لامع جدًا (تشطيب بيانو)", 0.5, LAQ, 280, {"Coat Weight": 1.0, "Coat Roughness": 0.03})
own("MAT-CON-GRY-001", "ConcreteCast001", "stone", "cast architectural concrete (GFRC), sealed matt", "Cast concrete, grey, sealed matt", "خرسانة مصبوبة رمادي، مطفية ومعزولة", 1.0, ["top", "stone", "base", "body", "concrete"], 450)
own("MAT-TEX-MNC-001", "MonoRug001", "textile", "hand-tufted wool rug, cut pile", "Monochrome wool rug design, ivory with black arcs and lines (2.0 x 3.0 m)", "تصميم سجادة صوف أبيض وأسود، عاجي بأقواس وخطوط سودا (2.0 × 3.0 م)", 3.0, ["fabric"], 0, xy=[2.0, 3.0])
own("MAT-ART-MNP-001", "MonoPrint001", "art", "giclée print on paper", "Original print, Circle and block (50 x 70 cm)", "لوحة أصلية مطبوعة، دايرة ومربع (50 × 70 سم)", 0.7, ["panel"], 0, xy=[0.5, 0.7])
own("MAT-ART-MNA-002", "MonoArt002", "art", "acrylic ink on canvas paper, giclée reproduction", "Original painting, Five ink bands (90 x 120 cm)", "لوحة أصلية، خمس ضربات حبر (90 × 120 سم)", 1.2, ["panel"], 0, xy=[0.9, 1.2])
json.dump(S, open(p, "w"), indent=1, ensure_ascii=False); print(len(S), "materials")
