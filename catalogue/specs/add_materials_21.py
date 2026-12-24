"""Registers batch 21's materials in catalogue/materials_src.json (idempotent).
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
own("MAT-PNT-QAT-001", "AlQatt001", "paint", "hand-painted mineral paint bands on lime plaster or primed timber (Al-Qatt Al-Asiri style)", "Al-Qatt Asiri hand-painted bands, red, yellow, green and blue", "نقش القط العسيري، رسم يدوي بألوان أحمر وأصفر وأخضر وأزرق", 0.6, LAQ + ["wall", "plinth"], 650)
own("MAT-TIL-ZLG-001", "ZelligeStar001", "tile", "hand-cut glazed terracotta mosaic (zellige)", "Zellige, emerald and cobalt stars on white", "زليج مقطوع يدوي، نجوم زمردي وكوبالت على أبيض", 0.2, ["top", "panel", "tile", "body", "frame"], 1400, {"Roughness": 0.12})
own("MAT-PLS-TDL-001", "Tadelakt001", "plaster", "tadelakt (burnished lime plaster, sealed with black soap)", "Tadelakt, warm blush", "تدلاكت (جير ملمّع)، وردي ترابي", 0.8, ["body", "shell", "panel", "wall", "top", "base"], 420)
own("MAT-INL-MOP-001", "MotherOfPearlInlay001", "wood", "dark walnut with mother-of-pearl and bone inlay, French polished", "Mother-of-pearl and bone inlay on dark walnut", "تطعيم صدف وعظم على خشب جوز غامق", 0.16, WOOD + ["inlay"], 3800, {"Coat Weight": 0.4, "Coat Roughness": 0.12})
own("MAT-TIL-IZN-001", "IznikTile001", "tile", "glazed fritware tile, hand-painted (Iznik style)", "Iznik-style tile, cobalt, turquoise and coral red on white", "بلاط على طراز إزنيك، كوبالت وفيروزي وأحمر مرجاني على أبيض", 0.25, ["tile", "panel", "top", "body"], 1600)
own("MAT-FAB-OTV-001", "OttomanVelvet001", "fabric", "voided silk-look velvet, jacquard", "Ottoman-style velvet, crimson and gold", "قماش قطيفة على الطراز العثماني، أحمر قرمزي ودهبي", 0.45, UPH + ["panel"], 340, {"Sheen Weight": 0.25})
own("MAT-FAB-SDU-001", "SaduFabric001", "fabric", "warp-faced wool weave (Sadu style)", "Sadu-style wool upholstery, red, black and white", "قماش صوف على طريقة السدو، أحمر وأسود وأبيض", 0.4, UPH + ["panel", "throw"], 280)
own("MAT-STN-SND-001", "SandstoneRed001", "stone", "desert sandstone, honed and sealed", "Red desert sandstone, honed", "حجر رملي أحمر صحراوي، مصقول مطفي", 0.6, ["top", "base", "body", "stone"], 900)
own("MAT-PLM-WVN-001", "PalmWeave001", "fibre", "plaited date-palm leaf (khoos / sa'af)", "Plaited palm leaf (khoos), natural with dyed bands", "خوص سعف نخيل مضفور، طبيعي بشرايط ملونة", 0.3, ["body", "basket", "panel", "seat", "shade", "lid"], 180)
own("MAT-CER-TRQ-001", "TurquoiseGlaze001", "ceramic", "fritware with alkaline turquoise glaze", "Persian turquoise glaze", "خزف بطلاء فيروزي فارسي لامع", 0.5, ["body", "base", "top", "shell"], 450)
own("MAT-PNT-HJG-001", "PaintHijaziGreen001", "paint", "oil-based enamel on hardwood", "Hijazi deep green enamel", "طلاء زيتي أخضر حجازي غامق", 0.5, LAQ + ["lattice"], 210)
own("MAT-MET-SLV-001", "SilverEngraved001", "metal", "sterling silver (or silver-plated brass), lightly polished", "Silver, soft polish", "فضة، تلميع خفيف", 0.2, ["metal", "body", "frame", "handle", "lid"], 0, {"Metallic": 1.0})
own("MAT-TEX-PRS-001", "PersianRug001", "textile", "hand-knotted wool carpet, cut pile", "Persian-style medallion carpet design, red, navy and ivory (2.5 x 3.5 m)", "تصميم سجادة فارسية بميدالية، أحمر وكحلي وعاجي (2.5 × 3.5 م)", 3.5, ["fabric"], 0, xy=[2.5, 3.5])
json.dump(S, open(p, "w"), indent=1, ensure_ascii=False); print(len(S), "materials")
