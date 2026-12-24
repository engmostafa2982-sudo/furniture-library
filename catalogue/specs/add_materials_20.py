"""Registers batch 20's materials in catalogue/materials_src.json (idempotent).
Owned textures are drawn by tools/make_owned_textures.py; derived sets (CC0 ambientCG re-toned) by
tools/derive_textures.py. Prices per m2 are estimates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, "catalogue", "materials_src.json"); S = json.load(open(p))
def own(code, oid, typ, sub, en, ar, rep, applies, price, bsdf=None, xy=None):
    d = {"type": typ, "subtype": sub, "name_en": en, "name_ar": ar, "src_dir": f"_sources/owned/{oid}/2K", "acg_id": None,
         "owned_id": oid, "res": "2K", "repeat_m": rep, "tintable": False, "bsdf": bsdf or {}, "applies_to": applies,
         "price_sar_m2": price, "price_est": True}
    if xy: d["repeat_xy"] = xy
    S[code] = d
def der(code, did, acg, typ, sub, en, ar, rep, applies, price, bsdf=None):
    S[code] = {"type": typ, "subtype": sub, "name_en": en, "name_ar": ar, "src_dir": f"_sources/derived/{did}/2K", "acg_id": acg,
               "res": "2K", "repeat_m": rep, "tintable": True, "bsdf": bsdf or {}, "applies_to": applies,
               "price_sar_m2": price, "price_est": True, "derived": did}
WOOD = ["legs", "frame", "body", "door", "drawer", "top", "wood", "panel", "base"]
UPH = ["fabric", "cushion", "seat"]
LAQ = ["body", "door", "drawer", "frame", "legs", "top", "panel", "wood", "shell"]
der("MAT-WOD-MAH-066", "Wood066Mahogany", "Wood066", "wood", "mahogany veneer and solid, French polish satin", "Mahogany, French polish satin", "خشب ماهوجني، تلميع فرنساوي ساتان", 0.8, WOOD, 650, {"Coat Weight": 0.5, "Coat Roughness": 0.15})
der("MAT-FAB-BRG-084", "Fabric084Burgundy", "Fabric084", "fabric", "short-pile microfibre (velvet look)", "Velvet-look microfibre upholstery, burgundy", "قماش تنجيد مخمل، عنابي", 0.4, UPH, 150, {"Sheen Weight": 0.25})
der("MAT-FAB-PWB-084", "Fabric084PowderBlue", "Fabric084", "fabric", "short-pile microfibre (velvet look)", "Velvet-look microfibre upholstery, powder blue", "قماش تنجيد مخمل، أزرق بودري", 0.4, UPH, 150, {"Sheen Weight": 0.25})
der("MAT-LEA-OXB-029", "Leather029Oxblood", "Leather029", "leather", "full-grain aniline-dyed leather", "Full-grain leather, oxblood", "جلد طبيعي، أحمر دموي غامق (أوكسبلود)", 0.5, ["leather", "seat", "cushion", "fabric", "top"], 780)
own("MAT-MET-GLF-001", "GoldLeaf001", "metal", "water-gilded gold leaf on gesso, burnished", "Gilded gold leaf, burnished", "تذهيب بورق الدهب، ملمّع", 0.32, ["frame", "legs", "metal", "wood", "body", "base", "carving"], 2400, {"Metallic": 1.0})
own("MAT-FAB-DMS-001", "DamaskBurgundy001", "fabric", "silk-look damask, jacquard woven", "Damask upholstery, burgundy tone-on-tone", "قماش دمسكو، عنابي على عنابي", 0.45, UPH + ["panel"], 260)
own("MAT-FAB-BRC-001", "BrocadeIvoryGold001", "fabric", "brocade, jacquard woven with gold-look thread", "Brocade upholstery, ivory and gold", "قماش بروكار، عاجي ودهبي", 0.45, UPH + ["panel"], 320, {"Sheen Weight": 0.15})
own("MAT-FAB-TRT-001", "Tartan001", "fabric", "woven wool 2/2 twill, original sett", "Tartan wool, forest green and navy", "قماش صوف كاروهات تارتان، أخضر غامق وكحلي", 0.18, UPH + ["throw"], 220)
own("MAT-PNT-RED-001", "PaintRed001", "paint", "satin lacquer", "Signal red satin lacquer", "طلاء لاكيه أحمر ساتان", 0.5, LAQ, 190)
own("MAT-PNT-YEL-001", "PaintYellow001", "paint", "satin lacquer", "Primary yellow satin lacquer", "طلاء لاكيه أصفر ساتان", 0.5, LAQ, 190)
own("MAT-PNT-BLU-001", "PaintBlue001", "paint", "satin lacquer", "Primary blue satin lacquer", "طلاء لاكيه أزرق ساتان", 0.5, LAQ, 190)
own("MAT-PNT-DEG-001", "PaintDuckEgg001", "paint", "chalky satin paint on beech", "Duck-egg blue painted finish", "طلاء أزرق فاتح (داك إيج) مطفي", 0.5, LAQ, 170)
own("MAT-GLS-STN-001", "StainedGlass001", "glass", "leaded stained glass, cathedral and opalescent", "Leaded stained glass, amber and green", "زجاج معشق بالرصاص، كهرماني وأخضر", 0.3, ["glass", "shade"], 1800, {"Transmission Weight": 0.35, "Roughness": 0.15})
own("MAT-GLS-CRY-001", "GlassClear001", "glass", "cut crystal (K9 lead-free), faceted", "Cut crystal, clear", "كريستال مقطوع، شفاف", 0.5, ["glass", "crystal"], 0, {"Transmission Weight": 1.0, "IOR": 1.56, "Roughness": 0.01})
own("MAT-WPP-FLR-001", "WallpaperFloral001", "wallcovering", "non-woven printed wallpaper", "Floral wallpaper, ivory flowers on sage", "ورق حائط ورد، ورد عاجي على أخضر سيج", 0.53, ["wall", "panel"], 120)
own("MAT-TEX-AUB-001", "AubussonRug001", "textile", "flat-weave wool rug", "Aubusson-style flat-weave rug design, cream and dusty rose (2.5 x 3.5 m)", "تصميم سجادة منسوجة على طريقة أوبيسون، كريمي ووردي (2.5 × 3.5 م)", 3.5, ["fabric"], 0, xy=[2.5, 3.5])
own("MAT-TEX-DCO-001", "DecoRug001", "textile", "hand-tufted wool rug, cut pile", "Art Deco rug design, navy and gold (2.0 x 3.0 m)", "تصميم سجادة آرت ديكو، كحلي ودهبي (2.0 × 3.0 م)", 3.0, ["fabric"], 0, xy=[2.0, 3.0])
json.dump(S, open(p, "w"), indent=1, ensure_ascii=False); print(len(S), "materials")
