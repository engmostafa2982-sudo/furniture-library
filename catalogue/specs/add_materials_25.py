"""Registers the owned materials made while fixing the style sofas (tools/make_owned_textures_b25.py)
in catalogue/materials_src.json (idempotent). Prices per m2 are estimates (Saudi market)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, "catalogue", "materials_src.json"); S = json.load(open(p))
def own(code, oid, typ, sub, en, ar, rep, price, applies, bsdf=None):
    S[code] = {"type": typ, "subtype": sub, "name_en": en, "name_ar": ar, "src_dir": f"_sources/owned/{oid}/2K",
               "acg_id": None, "owned_id": oid, "res": "2K", "repeat_m": rep, "tintable": False, "bsdf": bsdf or {},
               "applies_to": applies, "price_sar_m2": price, "price_est": True}
own("MAT-CON-BRD-001", "ConcreteBoard001", "stone", "board-formed architectural concrete (GFRC), sealed matt",
    "Board-formed concrete, grey, sealed matt", "خرسانة بأثر ألواح الشدة، رمادي، مطفية ومعزولة", 1.2, 520,
    ["base", "body", "stone", "concrete"])
own("MAT-STN-ALU-001", "SandstoneAlUla001", "stone", "AlUla-type sandstone, honed and sealed",
    "AlUla sandstone, sand-ochre, honed", "حجر رملي على طراز العُلا، رملي أوكر، مصقول مطفي", 0.6, 950,
    ["top", "base", "body", "stone"])
own("MAT-FAB-OTV-002", "OttomanVelvet002", "fabric", "voided silk-look velvet with metal-thread ground (catma type)",
    "Catma-type voided velvet, crimson pile on gold", "قطيفة عثماني محفورة (طراز الچاتما)، وبر قرمزي على أرضية خيط دهب", 0.64, 480,
    ["fabric", "cushion", "seat", "upholstery", "accent"], {"Sheen Weight": 0.45, "Sheen Roughness": 0.35})
json.dump(S, open(p, "w"), indent=1, ensure_ascii=False); print(len(S), "materials")
