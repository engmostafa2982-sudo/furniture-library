"""Make adjusted copies of CC0 texture sets (colour / roughness corrections that must survive
glTF export, where shader tints are lost). Output keeps ambientCG file naming:
_sources/derived/<Name>/2K/<Name>_2K-JPG_<Map>.jpg + source.json (licence of the original,
CC0 permits modification; the adjustment is recorded).
Usage: python3 -I tools/derive_textures.py <asset-library root>"""
import os, sys, json, glob, shutil
import numpy as np
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SETS = {
    # aged brass: warm, lower-saturation brass colour; satin (not mirror) finish
    "Metal007Aged": {"src": "Metal007", "color_target": (186, 146, 88), "color_contrast": 0.8,
                     "rough_target": 0.34, "rough_contrast": 1.0,
                     "note": "colour re-centred to aged brass sRGB (186,146,88), contrast x0.8; roughness mean 0.34"},
    # honed (matt) travertine instead of polished
    "Travertine009Honed": {"src": "Travertine009", "rough_target": 0.46, "rough_contrast": 2.5,
                           "note": "roughness mean raised from 0.04 (polished) to 0.46 (honed)"},
    # tan / cognac leather: remove the pink cast
    "Leather029Cognac": {"src": "Leather029", "color_mul": (1.02, 1.0, 0.66),
                         "note": "colour multiplied (1.02, 1.0, 0.66) to remove the pink cast (cognac tan)"},
    # terracotta: browner, less salmon
    "Fabric085Terracotta": {"src": "Fabric085", "color_mul": (0.86, 0.90, 0.76),
                            "note": "colour multiplied (0.86, 0.90, 0.76): browner, less saturated terracotta"},
    # warm oat upholstery linen (bedroom headboards, benches)
    "Fabric066Oat": {"src": "Fabric066", "color_target": (196, 180, 152), "color_contrast": 0.8,
                     "note": "colour re-centred to warm oat sRGB (196,180,152), contrast x0.8"},
    # white cotton-linen bedding
    "Wood068Teak": {"src": "Wood068", "color_target": (146, 100, 62), "color_contrast": 1.35, "luma_only": True, "note": "re-toned from luminance to oiled teak sRGB (146,100,62), grain contrast x1.35 (batch 17: bath stool, ladder, caddy, duckboard)"},
    "Wood068Oak": {"src": "Wood068", "color_target": (178, 146, 112), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to natural light oak sRGB (178,146,112), grain contrast x1.3 (smooth veneer grain for casegoods)"},
    "Fabric066White": {"src": "Fabric066", "color_target": (230, 226, 216), "color_contrast": 0.45,
                       "note": "colour re-centred to off-white sRGB (230,226,216), contrast x0.45 (bedding)"},
    # batch 04: charcoal wool-look upholstery (office/dining chairs), black leather (executive chair)
    "Fabric066Charcoal": {"src": "Fabric066", "color_target": (74, 72, 70), "color_contrast": 0.9,
                          "note": "colour re-centred to charcoal sRGB (74,72,70), contrast x0.9"},
    "Leather029Black": {"src": "Leather029", "color_target": (40, 37, 35), "color_contrast": 1.4, "luma_only": True,
                        "note": "re-toned from luminance to near-black sRGB (40,37,35), grain contrast x1.4"},
    # batch 05: children's room pastels (wool-look upholstery / bedding weave)
    "Fabric066Sage": {"src": "Fabric066", "color_target": (152, 164, 136), "color_contrast": 0.8,
                      "note": "colour re-centred to sage green sRGB (152,164,136), contrast x0.8"},
    "Fabric066Blush": {"src": "Fabric066", "color_target": (214, 178, 166), "color_contrast": 0.8,
                       "note": "colour re-centred to dusty blush sRGB (214,178,166), contrast x0.8"},
    "Fabric066Sky": {"src": "Fabric066", "color_target": (160, 180, 196), "color_contrast": 0.8,
                     "note": "colour re-centred to soft sky blue sRGB (160,180,196), contrast x0.8"},
    "Fabric066Mustard": {"src": "Fabric066", "color_target": (204, 160, 82), "color_contrast": 0.8,
                         "note": "colour re-centred to mustard sRGB (204,160,82), contrast x0.8"},
    # batch 06: modern classic entrance, velvet-look microfibre (Fabric084 is a soft short-pile microfibre)
    "Fabric084Navy": {"src": "Fabric084", "color_target": (26, 33, 56), "color_contrast": 0.9,
                      "normal_keep": 0.3, "note": "colour re-centred to deep navy sRGB (26,33,56), contrast x0.9; normal map flattened to 30% (smooth velvet pile)"},
    # batch 08: master bedroom, modern
    "Wood068Smoked": {"src": "Wood068", "color_target": (96, 72, 54), "color_contrast": 1.2, "luma_only": True,
                      "note": "re-toned from luminance to smoked (fumed) oak sRGB (96,72,54), grain contrast x1.2"},
    "Fabric066Stone": {"src": "Fabric066", "color_target": (150, 146, 138), "color_contrast": 0.7,
                       "note": "colour re-centred to stone grey sRGB (150,146,138), contrast x0.7"},
    # batch 10: warm contemporary living
    "Fabric066Camel": {"src": "Fabric066", "color_target": (146, 112, 80), "color_contrast": 0.75,
                       "note": "colour re-centred to camel sRGB (146,112,80), contrast x0.75"},
    # batch 07: bohemian living
    "Rope002Jute": {"src": "Rope002", "color_target": (168, 132, 86), "color_contrast": 1.1, "luma_only": True, "drop": ["Metalness"],
                    "note": "re-toned from luminance to natural jute sRGB (168,132,86), contrast x1.1; metalness map dropped (natural fibre)"},
    "Rope002Cotton": {"src": "Rope002", "color_target": (222, 214, 196), "color_contrast": 0.6, "luma_only": True, "drop": ["Metalness"],
                      "note": "re-toned from luminance to undyed cotton cord sRGB (222,214,196), contrast x0.6; metalness map dropped"},
    "Clay006Terracotta": {"src": "Clay006", "color_target": (172, 96, 64), "color_contrast": 0.8,
                          "note": "colour re-centred to unglazed terracotta sRGB (172,96,64), contrast x0.8"},
    "Fabric066Rust": {"src": "Fabric066", "color_target": (160, 80, 50), "color_contrast": 0.8,
                      "note": "colour re-centred to rust sRGB (160,80,50), contrast x0.8"},
    "Fabric084Emerald": {"src": "Fabric084", "color_target": (34, 82, 66), "color_contrast": 0.9,
                         "normal_keep": 0.3, "note": "colour re-centred to emerald sRGB (34,82,66), contrast x0.9; normal map flattened to 30% (smooth velvet pile)"},
    # batch 12: modern classic bedroom, velvet-look microfibre
    "Fabric084Champagne": {"src": "Fabric084", "color_target": (196, 176, 142), "color_contrast": 0.8,
                           "normal_keep": 0.3, "note": "colour re-centred to champagne sRGB (196,176,142), contrast x0.8; normal map flattened to 30% (smooth velvet pile)"},
    "Fabric084Taupe": {"src": "Fabric084", "color_target": (124, 110, 100), "color_contrast": 0.85,
                       "normal_keep": 0.3, "note": "colour re-centred to warm taupe sRGB (124,110,100), contrast x0.85; normal map flattened to 30% (smooth velvet pile)"},
    # batch 13: home office, Scandinavian
    "Wood068WhiteOiled": {"src": "Wood068", "color_target": (206, 184, 152), "color_contrast": 1.1, "luma_only": True,
                          "note": "re-toned from luminance to white-oiled oak sRGB (206,184,152), grain contrast x1.1 (Nordic white-oil finish)"},
    "Fabric066Fog": {"src": "Fabric066", "color_target": (190, 190, 186), "color_contrast": 0.7,
                     "note": "colour re-centred to light fog grey sRGB (190,190,186), contrast x0.7"},
    # batch 15: living, modern classic, velvet-look microfibre
    # batch 20 (classic family): royal / English classic / art schools
    "Wood066Mahogany": {"src": "Wood066", "color_target": (92, 44, 30), "color_contrast": 1.15, "luma_only": True,
                        "note": "walnut scan re-toned from luminance to French-polished mahogany sRGB (112,52,36), grain contrast x1.25"},
    "Fabric084Burgundy": {"src": "Fabric084", "color_target": (104, 30, 40), "color_contrast": 0.9,
                          "note": "colour re-centred to burgundy sRGB (104,30,40), contrast x0.9 (royal and Victorian velvet)"},
    "Fabric084PowderBlue": {"src": "Fabric084", "color_target": (164, 186, 198), "color_contrast": 0.8,
                            "note": "colour re-centred to powder blue sRGB (164,186,198), contrast x0.8 (rococo velvet)"},
    "Leather029Oxblood": {"src": "Leather029", "color_target": (92, 36, 30), "color_contrast": 1.3, "luma_only": True,
                          "note": "re-toned from luminance to oxblood sRGB (92,36,30), grain contrast x1.3 (Chesterfield, desk inset)"},
    "Fabric084Ivory": {"src": "Fabric084", "color_target": (214, 204, 186), "color_contrast": 0.75,
                       "normal_keep": 0.3, "note": "colour re-centred to ivory sRGB (214,204,186), contrast x0.75; normal map flattened to 30% (smooth velvet pile)"},
    "Fabric084Slate": {"src": "Fabric084", "color_target": (92, 104, 114), "color_contrast": 0.85,
                       "normal_keep": 0.3, "note": "colour re-centred to slate blue-grey sRGB (92,104,114), contrast x0.85; normal map flattened to 30% (smooth velvet pile)"},
    "Fabric066Olive": {"src": "Fabric066", "color_target": (118, 116, 72), "color_contrast": 0.8, "note": "colour re-centred to sRGB (118, 116, 72), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Indigo": {"src": "Fabric066", "color_target": (46, 58, 94), "color_contrast": 0.8, "note": "colour re-centred to sRGB (46, 58, 94), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Teal": {"src": "Fabric066", "color_target": (42, 98, 102), "color_contrast": 0.8, "note": "colour re-centred to sRGB (42, 98, 102), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Ochre": {"src": "Fabric066", "color_target": (186, 134, 60), "color_contrast": 0.8, "note": "colour re-centred to sRGB (186, 134, 60), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066DustyRose": {"src": "Fabric066", "color_target": (190, 142, 128), "color_contrast": 0.8, "note": "colour re-centred to sRGB (190, 142, 128), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Lavender": {"src": "Fabric066", "color_target": (168, 160, 192), "color_contrast": 0.8, "note": "colour re-centred to sRGB (168, 160, 192), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Mint": {"src": "Fabric066", "color_target": (172, 200, 182), "color_contrast": 0.8, "note": "colour re-centred to sRGB (172, 200, 182), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Coral": {"src": "Fabric066", "color_target": (214, 118, 94), "color_contrast": 0.8, "note": "colour re-centred to sRGB (214, 118, 94), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Cocoa": {"src": "Fabric066", "color_target": (98, 72, 58), "color_contrast": 0.8, "note": "colour re-centred to sRGB (98, 72, 58), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Sand": {"src": "Fabric066", "color_target": (206, 188, 160), "color_contrast": 0.8, "note": "colour re-centred to sRGB (206, 188, 160), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Greige": {"src": "Fabric066", "color_target": (166, 158, 146), "color_contrast": 0.8, "note": "colour re-centred to sRGB (166, 158, 146), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Denim": {"src": "Fabric066", "color_target": (86, 110, 142), "color_contrast": 0.8, "note": "colour re-centred to sRGB (86, 110, 142), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Moss": {"src": "Fabric066", "color_target": (92, 104, 68), "color_contrast": 0.8, "note": "colour re-centred to sRGB (92, 104, 68), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Petrol": {"src": "Fabric066", "color_target": (36, 72, 84), "color_contrast": 0.8, "note": "colour re-centred to sRGB (36, 72, 84), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Turquoise": {"src": "Fabric066", "color_target": (64, 158, 160), "color_contrast": 0.8, "note": "colour re-centred to sRGB (64, 158, 160), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Yellow": {"src": "Fabric066", "color_target": (226, 186, 52), "color_contrast": 0.8, "note": "colour re-centred to sRGB (226, 186, 52), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Red": {"src": "Fabric066", "color_target": (176, 42, 40), "color_contrast": 0.8, "note": "colour re-centred to sRGB (176, 42, 40), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Pink": {"src": "Fabric066", "color_target": (214, 96, 150), "color_contrast": 0.8, "note": "colour re-centred to sRGB (214, 96, 150), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Black": {"src": "Fabric066", "color_target": (36, 35, 34), "color_contrast": 0.8, "note": "colour re-centred to sRGB (36, 35, 34), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric066Cobalt": {"src": "Fabric066", "color_target": (42, 72, 168), "color_contrast": 0.8, "note": "colour re-centred to sRGB (42, 72, 168), contrast x0.8 (batch 22-24 sofa colourways)"},
    "Fabric084Teal": {"src": "Fabric084", "color_target": (24, 82, 88), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (24, 82, 88), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Mustard": {"src": "Fabric084", "color_target": (196, 150, 52), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (196, 150, 52), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Blush": {"src": "Fabric084", "color_target": (206, 152, 148), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (206, 152, 148), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Plum": {"src": "Fabric084", "color_target": (86, 38, 66), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (86, 38, 66), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Rust": {"src": "Fabric084", "color_target": (150, 68, 40), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (150, 68, 40), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Olive": {"src": "Fabric084", "color_target": (98, 98, 52), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (98, 98, 52), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Black": {"src": "Fabric084", "color_target": (26, 26, 28), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (26, 26, 28), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Sapphire": {"src": "Fabric084", "color_target": (32, 54, 122), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (32, 54, 122), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Copper": {"src": "Fabric084", "color_target": (160, 92, 52), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (160, 92, 52), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Grey": {"src": "Fabric084", "color_target": (120, 120, 122), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (120, 120, 122), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Lilac": {"src": "Fabric084", "color_target": (170, 152, 190), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (170, 152, 190), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Pink": {"src": "Fabric084", "color_target": (208, 92, 140), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (208, 92, 140), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Bottle": {"src": "Fabric084", "color_target": (26, 62, 42), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (26, 62, 42), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084OldGold": {"src": "Fabric084", "color_target": (176, 140, 72), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (176, 140, 72), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Fabric084Cognac": {"src": "Fabric084", "color_target": (132, 72, 38), "color_contrast": 0.85, "normal_keep": 0.3, "note": "colour re-centred to sRGB (132, 72, 38), contrast x0.85; normal map flattened to 30% (smooth velvet pile) (sofa colourways)"},
    "Leather029Chocolate": {"src": "Leather029", "color_target": (70, 46, 32), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (70, 46, 32), grain contrast x1.3 (sofa colourways)"},
    "Leather029Saddle": {"src": "Leather029", "color_target": (150, 92, 50), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (150, 92, 50), grain contrast x1.3 (sofa colourways)"},
    "Leather029Cream": {"src": "Leather029", "color_target": (222, 208, 182), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (222, 208, 182), grain contrast x1.3 (sofa colourways)"},
    "Leather029Grey": {"src": "Leather029", "color_target": (112, 110, 106), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (112, 110, 106), grain contrast x1.3 (sofa colourways)"},
    "Leather029Navy": {"src": "Leather029", "color_target": (36, 42, 62), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (36, 42, 62), grain contrast x1.3 (sofa colourways)"},
    "Leather029Olive": {"src": "Leather029", "color_target": (92, 90, 52), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (92, 90, 52), grain contrast x1.3 (sofa colourways)"},
    "Leather029Caramel": {"src": "Leather029", "color_target": (180, 122, 66), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (180, 122, 66), grain contrast x1.3 (sofa colourways)"},
    "Leather029White": {"src": "Leather029", "color_target": (232, 228, 220), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (232, 228, 220), grain contrast x1.3 (sofa colourways)"},
    "Leather029Red": {"src": "Leather029", "color_target": (150, 38, 34), "color_contrast": 1.3, "luma_only": True, "note": "re-toned from luminance to sRGB (150, 38, 34), grain contrast x1.3 (sofa colourways)"},
    "Boucle001Oat": {"src": "Boucle001", "src_root": "owned", "color_target": (206, 192, 170), "color_contrast": 0.8, "note": "owned boucle re-centred to sRGB (206, 192, 170), contrast x0.8 (sofa colourways)"},
    "Boucle001Grey": {"src": "Boucle001", "src_root": "owned", "color_target": (160, 156, 150), "color_contrast": 0.8, "note": "owned boucle re-centred to sRGB (160, 156, 150), contrast x0.8 (sofa colourways)"},
    "Boucle001Teddy": {"src": "Boucle001", "src_root": "owned", "color_target": (150, 116, 84), "color_contrast": 0.8, "note": "owned boucle re-centred to sRGB (150, 116, 84), contrast x0.8 (sofa colourways)"},
    "Boucle001Sage": {"src": "Boucle001", "src_root": "owned", "color_target": (160, 170, 146), "color_contrast": 0.8, "note": "owned boucle re-centred to sRGB (160, 170, 146), contrast x0.8 (sofa colourways)"},
    "Boucle001Blush": {"src": "Boucle001", "src_root": "owned", "color_target": (210, 180, 170), "color_contrast": 0.8, "note": "owned boucle re-centred to sRGB (210, 180, 170), contrast x0.8 (sofa colourways)"},
    "Boucle001Charcoal": {"src": "Boucle001", "src_root": "owned", "color_target": (84, 82, 80), "color_contrast": 0.8, "note": "owned boucle re-centred to sRGB (84, 82, 80), contrast x0.8 (sofa colourways)"},
}


def load(p): return np.asarray(Image.open(p).convert("RGB"), dtype=np.float64)


def save(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p, quality=95)


ONLY = set(os.environ.get("ONLY", "").split(",")) - {""}          # optional: re-derive only these sets
for name, cfg in SETS.items():
    if ONLY and name not in ONLY: continue
    base = os.path.join(ROOT, "_sources", cfg.get("src_root", "ambientcg"), cfg["src"])   # owned sets can be re-toned too
    sdir = os.path.join(base, "2K")
    odir = os.path.join(ROOT, "_sources", "derived", name, "2K"); os.makedirs(odir, exist_ok=True)
    for f in glob.glob(os.path.join(sdir, f"{cfg['src']}_2K-JPG_*.jpg")):
        mapname = f.rsplit("_", 1)[1][:-4]
        if mapname == "NormalDX" or mapname in cfg.get("drop", ()): continue
        out = os.path.join(odir, f"{name}_2K-JPG_{mapname}.jpg")
        if mapname == "Color" and ("color_target" in cfg or "color_mul" in cfg):
            a = load(f)
            if "color_mul" in cfg:
                a = a * np.array(cfg["color_mul"])
            else:
                m = a.reshape(-1, 3).mean(0)
                if cfg.get("luma_only"):   # keep the grain's light/dark detail, take hue from the target
                    l = a @ np.array([0.299, 0.587, 0.114]); l = (l - l.mean())[..., None]
                    t = np.array(cfg["color_target"], dtype=np.float64)
                    a = t + l * cfg.get("color_contrast", 1.0) * (t / t.mean())
                else:
                    a = (a - m) * cfg.get("color_contrast", 1.0) + np.array(cfg["color_target"])
            save(a, out)
        elif mapname == "Roughness" and "rough_target" in cfg:
            a = load(f); m = a.mean()
            a = (a - m) * cfg.get("rough_contrast", 1.0) + cfg["rough_target"] * 255
            save(a, out)
        elif mapname == "NormalGL" and "normal_keep" in cfg:
            a = load(f); k = cfg["normal_keep"]
            a[..., :2] = 128 + (a[..., :2] - 128) * k
            v = (a / 255.0) * 2 - 1; v[..., 2] = np.sqrt(np.clip(1 - v[..., 0] ** 2 - v[..., 1] ** 2, 0, 1))
            save((v + 1) / 2 * 255, out)
        else:
            shutil.copyfile(f, out)
    src = json.load(open(os.path.join(base, "source.json")))
    src.update({"id": name, "derived_from": cfg["src"], "adjustment": cfg["note"], "generator": "tools/derive_textures.py"})
    json.dump(src, open(os.path.join(ROOT, "_sources", "derived", name, "source.json"), "w"), indent=1)
    print("ok", name)
