"""Registers the sofa-colourway palette (batches 22-24: one sofa per site style, 10 colourways each)
in catalogue/materials_src.json (idempotent). All are CC0 ambientCG sets (Fabric066 linen-look,
Fabric084 velvet-look, Leather029) or the library's own boucle, re-toned by tools/derive_textures.py.
Prices per m2 are estimates (Saudi upholstery retail)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, "catalogue", "materials_src.json"); S = json.load(open(p))
UPH = ["fabric", "cushion", "seat", "upholstery", "accent"]
def der(code, did, acg, typ, sub, en, ar, rep, price, bsdf=None, owned=False):
    d = {"type": typ, "subtype": sub, "name_en": en, "name_ar": ar, "src_dir": f"_sources/derived/{did}/2K", "acg_id": None if owned else acg,
         "res": "2K", "repeat_m": rep, "tintable": True, "bsdf": bsdf or {}, "applies_to": UPH,
         "price_sar_m2": price, "price_est": True, "derived": did}
    if owned: d["owned_id"] = acg
    S[code] = d
LIN = [("OLV", "Olive", "olive green", "زيتوني"), ("IND", "Indigo", "indigo blue", "نيلي"), ("TEA", "Teal", "teal", "تيل"),
       ("OCH", "Ochre", "ochre", "أصفر أوكر"), ("ROS", "DustyRose", "dusty rose pink", "وردي باهت"), ("LAV", "Lavender", "lavender", "لافندر"),
       ("MNT", "Mint", "mint green", "أخضر نعناعي"), ("CRL", "Coral", "coral", "مرجاني"), ("COC", "Cocoa", "cocoa brown", "بني كاكاو"),
       ("SND", "Sand", "sand", "رملي"), ("GRG", "Greige", "greige", "جريج (رمادي بيج)"), ("DNM", "Denim", "denim blue", "أزرق جينز"),
       ("MOS", "Moss", "moss green", "أخضر طحلبي"), ("PTL", "Petrol", "petrol blue", "أزرق بترولي"), ("TRQ", "Turquoise", "turquoise", "فيروزي"),
       ("YEL", "Yellow", "sunflower yellow", "أصفر عباد الشمس"), ("RED", "Red", "red", "أحمر"), ("PNK", "Pink", "hot pink", "فوشيا"),
       ("BLK", "Black", "black", "أسود"), ("CBT", "Cobalt", "cobalt blue", "أزرق كوبالت")]
for c, n, en, ar in LIN:
    der(f"MAT-FAB-{c}-066", f"Fabric066{n}", "Fabric066", "fabric", "linen-look plain weave upholstery",
        f"Linen-look upholstery fabric, {en}", f"قماش تنجيد بمظهر الكتان، {ar}", 0.5, 150)
VEL = [("TEA", "Teal", "teal", "تيل"), ("MUS", "Mustard", "mustard", "مستردة"), ("BLS", "Blush", "blush pink", "وردي بلاش"),
       ("PLM", "Plum", "plum", "برقوقي"), ("RST", "Rust", "rust", "صدئي"), ("OLV", "Olive", "olive green", "زيتوني"),
       ("BLK", "Black", "black", "أسود"), ("SAP", "Sapphire", "sapphire blue", "أزرق ياقوتي"), ("CPR", "Copper", "copper", "نحاسي"),
       ("GRY", "Grey", "grey", "رمادي"), ("LIL", "Lilac", "lilac", "ليلكي"), ("PNK", "Pink", "pink", "بينك"),
       ("BTL", "Bottle", "bottle green", "أخضر زجاجي"), ("OGD", "OldGold", "old gold", "دهبي قديم"), ("CGN", "Cognac", "cognac brown", "بني كونياك")]
for c, n, en, ar in VEL:
    der(f"MAT-FAB-{c}-084", f"Fabric084{n}", "Fabric084", "fabric", "velvet-look microfibre upholstery",
        f"Velvet-look microfibre upholstery, {en}", f"قماش تنجيد قطيفة مايكروفايبر، {ar}", 0.4, 210, {"Sheen Weight": 0.3})
LEA = [("CHC", "Chocolate", "chocolate brown", "بني شوكولاتة"), ("SDL", "Saddle", "saddle brown", "بني سرج"), ("CRM", "Cream", "cream", "كريمي"),
       ("GRY", "Grey", "grey", "رمادي"), ("NVY", "Navy", "navy", "كحلي"), ("OLV", "Olive", "olive green", "زيتوني"),
       ("CAR", "Caramel", "caramel", "كراميل"), ("WHT", "White", "white", "أبيض"), ("RED", "Red", "red", "أحمر")]
for c, n, en, ar in LEA:
    der(f"MAT-LEA-{c}-029", f"Leather029{n}", "Leather029", "leather", "full-grain leather, semi-aniline",
        f"Full-grain leather, {en}", f"جلد طبيعي فل جرين، {ar}", 0.6, 620, {"Coat Weight": 0.15})
BCL = [("OAT", "Oat", "oatmeal", "شوفاني"), ("GRY", "Grey", "grey", "رمادي"), ("TDY", "Teddy", "teddy brown", "بني تيدي"),
       ("SGE", "Sage", "sage green", "أخضر مريمية"), ("BLS", "Blush", "blush pink", "وردي بلاش"), ("CHR", "Charcoal", "charcoal", "فحمي")]
for c, n, en, ar in BCL:
    der(f"MAT-BCL-{c}-001", f"Boucle001{n}", "Boucle001", "fabric", "looped boucle upholstery",
        f"Boucle upholstery fabric, {en}", f"قماش بوكليه، {ar}", 0.3, 260, owned=True)
json.dump(S, open(p, "w"), indent=1, ensure_ascii=False); print(len(S), "materials")
