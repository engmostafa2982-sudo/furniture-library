# Batch 08: Master bedroom, modern (40 items)

![thumbnails](thumbnails_batch08.png)

Sample modern master bedroom, 5.4 x 4.8 m (items appended unchanged from their .blend files; floor, walls and ceiling are scene props). Layout: `room_bedroom_modern.json`.

![room](room_bedroom_modern_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch08.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). One item failed the first run and was fixed before release:
  * Flush door: the lever's sharp 90-degree bend made its tube cut through itself, so some faces pointed inward. The bend is now a 20 mm radius arc.
* **Code clash found and fixed:** 8 codes first chosen for this batch already belonged to items from batches 03, 04 and 06, and the first build overwrote those items in the working library. They were rebuilt from their own specs (dimensions, triangle counts, slots and plans identical to the published versions), the batch 08 pieces got new codes, and `tools/build_item.py` now refuses any code that another batch already owns. The files already in Supabase were never replaced (uploads do not overwrite).
* Spec dimensions were set to the modelled sizes before the full build. Two codes changed with them: the barrel chair is 880 mm wide (ARM-BRL-CRV-088), and the arc lamp reaches 1650 mm and stands 1860 mm high (FLP-ARC-CRV-165).
* Status: **37 approved, 3 needs review, 0 rejected**.
* Sections: architectural 2, decor 7, furniture 20, lighting 6, textiles 5.
* Sources: all 40 procedural (owned geometry; 18 new builders in `tools/procedural/modern_bed.py`, the rest reused). Poly Haven was searched, but nothing fitted a modern bedroom (an industrial 2.35 m rack and aged cookware were rejected).
* Style: **modern**. Smoked oak, greige and charcoal matt lacquer, stone-grey linen-look fabric, bronze glass, black metal, travertine and black marble.
* New materials (8), all owned or derived from CC0. The catalogue now has 65 materials.
  * Derived from ambientCG (CC0): smoked oak (Wood068) and stone-grey fabric (Fabric066).
  * Owned: charcoal and greige lacquer, bronze glass, the modern arcs rug, and the line-art and tonal-blocks artworks.
* New type code: NSW (wall-hung bedside or media unit). The bed width range now goes to 3.20 m, for beds with built-in ledges. See `docs/CONVENTIONS.md`.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Installation notes (design intent)

* **Floating bedside and media units, shelf and slat panels:** fix into solid wall or blocking; not to plain gypsum board.
* **Wardrobes and dressers:** anti-tip wall fixing.
* **Pendants beside the bed:** hang with the bottom about 0.5 to 0.6 m above the ledge or nightstand.
* **Flush door:** the concealed frame needs a 150 mm finished wall and is set before the plaster.

## Photoreal shortfalls (stated plainly)

* **WSC-LIN-STR-060 linear wall light (needs review):** the black aluminium profile renders mottled, like galvanised steel, and reads as a raw channel rather than a finished fitting. The diffuser is not lit.
* **WSC-SWG-STR-011 swing-arm reading light (needs review):** the shade and backplate look hammered and blotchy instead of smooth matt powder coat.
* **MIR-FLR-STR-060 floor mirror (needs review):** the slim black frame has a coarse hammered texture.
* All three come from the shared black-metal material (ambientCG Metal046A), which is too rough at close range. A smooth satin black material would fix them and also tidy the slightly mottled metal on the arc lamp, the ceiling light and the bench frame.
* Approved, with minor notes:
  * Beds: the shared duvet has an evenly scalloped drop, slightly tidier than real linen.
  * LED mirror and linear light: the light is not switched on in renders.
  * Bronze-glass wardrobe: the interior is not modelled, so open doors or very clear glass would show an empty box.
  * Sheer curtain: not translucent.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| BED-FLT-STR-180 | Floating king bed with wide channel headboard and bedside ledges, 180 x 200 | 2.98 x 2.32 x 1.22 | 0.81 MB | 8,900 (est.) | approved | Procedural (owned geometry). Floating plinth, channel headboard and cantilevered ledges read correctly. Bedding is the shared library duvet with an evenly scalloped drop, slightly tidier than real linen. |
| BED-WRP-CRV-200 | Super-king bed with wraparound headboard, 200 x 200 | 2.38 x 2.32 x 1.23 | 0.74 MB | 9,800 (est.) | approved | Procedural (owned geometry). Wrap-around curved headboard reads well; bedding as for the other beds. |
| BED-PNL-STR-160 | Upholstered panel bed, stone grey, 160 x 200 | 2.00 x 2.33 x 1.23 | 0.75 MB | 5,200 (est.) | approved | Procedural (owned geometry). Crowned panel headboard and plinth read well. |
| BED-CHN-CRV-180 | Channel-tufted bed, charcoal, smoked oak frame, 180 x 200 | 2.16 x 2.31 x 1.27 | 0.80 MB | 7,400 (est.) | approved | Procedural (owned geometry). Rounded channel headboard and tapered legs read well. |
| NSW-FLT-STR-050 | Wall-hung bedside drawer, smoked oak, 50 cm | 0.50 x 0.34 x 0.17 | 0.22 MB | 690 (est.) | approved | Procedural (owned geometry). Veneer grain and shadow-gap drawer read correctly. |
| TVU-FLT-STR-180 | Floating media unit with push-open flap, smoked oak, 180 cm | 1.80 x 0.40 x 0.36 | 0.22 MB | 2,400 (est.) | approved | Procedural (owned geometry). Clean wall-hung box with flap; reads correctly. |
| NST-CHR-STR-050 | Two-drawer nightstand, charcoal lacquer, black legs | 0.51 x 0.45 x 0.56 | 0.42 MB | 980 (est.) | approved | Procedural (owned geometry). Charcoal lacquer, knobs and tapered legs read well. |
| NST-MRB-CRV-045 | Rounded nightstand, smoked oak, black marble top | 0.46 x 0.42 x 0.50 | 0.53 MB | 1,450 (est.) | approved | Procedural (owned geometry). Rounded oak case and black marble top read well. |
| DRS-GRV-STR-160 | Handle-less six-drawer dresser on steel sled base, 160 cm | 1.60 x 0.50 x 0.80 | 0.47 MB | 3,600 (est.) | approved | Procedural (owned geometry). Shadow-gap fronts and sled base read well. |
| DRS-FLT-STR-160 | Fluted six-drawer dresser, smoked oak, black knobs, 160 cm | 1.61 x 0.53 x 0.80 | 0.84 MB | 4,200 (est.) | approved | Procedural (owned geometry). Fluted fronts read as real reeding (geometry). |
| WRD-GRV-STR-200 | Floor-to-ceiling handle-less wardrobe, four doors, 200 cm | 2.00 x 0.62 x 2.60 | 0.47 MB | 9,600 (est.) | approved | Procedural (owned geometry). J-groove pulls and greige lacquer read well. |
| WRD-GLS-STR-180 | Bronze glass-door wardrobe with lit interior, 180 cm | 1.80 x 0.64 x 2.40 | 0.51 MB | 12,500 (est.) | approved | Procedural (owned geometry). Bronze glass doors with reflections read well; the interior is not modelled (glass is tinted enough to hide it). |
| WRD-FLT-STR-240 | Sliding-door wardrobe, fluted greige doors, 240 cm | 2.40 x 0.72 x 2.40 | 0.77 MB | 8,800 (est.) | approved | Procedural (owned geometry). Fluted sliding doors and charcoal carcass read well. |
| VNT-MTL-STR-120 | Dressing table, smoked oak and black steel, 120 cm | 1.20 x 0.45 x 0.76 | 0.42 MB | 2,300 (est.) | approved | Procedural (owned geometry). Oak top and steel U-frame read well. |
| BEN-SLT-STR-130 | Slatted smoked-oak bed-end bench, 130 cm | 1.30 x 0.40 x 0.45 | 0.26 MB | 1,650 (est.) | approved | Procedural (owned geometry). Waterfall ends and slats read well. |
| BEN-WLT-STR-140 | Upholstered bed-end bench, stone grey, black frame, 140 cm | 1.41 x 0.43 x 0.47 | 0.80 MB | 1,750 (est.) | approved | Procedural (owned geometry). Welted cushion and frame read well; metal finish slightly mottled. |
| SHF-FLT-STR-120 | Floating wall shelf, smoked oak, 120 cm | 1.20 x 0.24 x 0.04 | 0.20 MB | 380 (est.) | approved | Procedural (owned geometry). Simple solid shelf; reads correctly. |
| ARM-BRL-CRV-088 | Swivel barrel lounge chair, oat, black disc base | 0.88 x 0.85 x 0.72 | 0.94 MB | 2,900 (est.) | approved | Procedural (owned geometry). Barrel shell, loose cushion and swivel base read well. |
| POF-STN-CRV-045 | Drum ottoman, stone grey, black base ring, 45 cm | 0.45 x 0.45 x 0.43 | 0.89 MB | 690 (est.) | approved | Procedural (owned geometry). Upholstered drum with piping reads well. |
| STB-TRV-CRV-040 | Travertine drum side table, 40 cm | 0.40 x 0.40 x 0.48 | 0.21 MB | 1,250 (est.) | approved | Procedural (owned geometry). Travertine vein texture reads convincingly. |
| PND-GLB-CRV-025 | Opal glass globe bedside pendant, 25 cm | 0.25 x 0.25 x 0.90 | 0.27 MB | 480 (est.) | approved | Procedural (owned geometry). Opal globe with visible lamp glow reads well. |
| TLP-CYL-CRV-016 | Opal cylinder table lamp, black base, 45 cm | 0.16 x 0.16 x 0.45 | 0.27 MB | 420 (est.) | approved | Procedural (owned geometry). Opal sleeve and steel base read well. |
| WSC-LIN-STR-060 | Linear LED wall light, black, 60 cm | 0.60 x 0.07 x 0.06 | 0.19 MB | 520 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The black aluminium profile renders with a mottled, galvanised-looking texture and reads as a raw channel rather than a finished extruded fitting; the opal diffuser is not lit in the render. |
| WSC-SWG-STR-011 | Swing-arm reading wall light, black | 0.17 x 0.48 x 0.20 | 0.27 MB | 450 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The dome shade and backplate render as hammered, blotchy metal instead of smooth matt black powder coat. |
| FLP-ARC-CRV-165 | Arc floor lamp, black, marble base, 186 cm | 0.40 x 1.65 x 1.86 | 0.63 MB | 1,650 (est.) | approved | Procedural (owned geometry). Arc, dome and marble block read well; the shade metal is a little mottled. |
| CLG-OPL-CRV-045 | Flush ceiling light, opal glass, black rim, 45 cm | 0.45 x 0.45 x 0.15 | 0.38 MB | 550 (est.) | approved | Procedural (owned geometry). Opal dome and ring read well; ring metal slightly mottled. |
| RUG-MOD-STR-340 | Modern abstract wool rug, ivory and greige, 240 x 340 | 2.40 x 3.40 x 0.01 | 0.59 MB | 4,600 (est.) | approved | Procedural (owned geometry). Owned design reads crisply; pile is a normal map (fine for a 12 mm low pile). |
| RUG-CHR-STR-240 | Low-pile charcoal wool rug with ivory line, 170 x 240 | 1.70 x 2.40 x 0.01 | 0.44 MB | 2,100 (est.) | approved | Procedural (owned geometry). Plain low-pile rug; reads correctly. |
| CUR-BKO-STR-140 | Charcoal blackout ripple-fold curtain, 140 x 280 | 1.40 x 0.19 x 2.77 | 0.79 MB | 790 (est.) | approved | Procedural (owned geometry). Ripple-fold drape reads well. |
| CUR-WHT-STR-140 | Off-white linen ripple-fold curtain, 140 x 280 | 1.41 x 0.23 x 2.77 | 0.67 MB | 620 (est.) | approved | Procedural (owned geometry). Ripple-fold sheer reads well (not translucent). |
| CUS-SET-STR-055 | Bed cushion set, stone and charcoal | 1.36 x 0.48 x 0.67 | 0.93 MB | 380 (est.) | approved | Procedural (owned geometry). Cushions read correctly; seams are simplified. |
| MIR-LED-CRV-080 | Round backlit LED mirror, 80 cm | 0.80 x 0.05 x 0.80 | 0.35 MB | 950 (est.) | approved | Procedural (owned geometry). Mirror reads well; the LED halo is not lit in the render. |
| MIR-FLR-STR-060 | Black-framed floor leaner mirror, 60 x 180 | 0.60 x 0.28 x 1.79 | 0.25 MB | 890 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The slim black frame renders with a coarse hammered texture, which a real slim steel mirror frame would not have. |
| ART-LIN-STR-060 | Single-line abstract print, black frame, 60 x 80 | 0.67 x 0.04 x 0.87 | 0.36 MB | 450 (est.) | approved | Procedural (owned geometry). Owned artwork and floater frame read well. |
| ART-TON-STR-060 | Tonal blocks painting, smoked oak frame, 60 x 80 | 0.67 x 0.04 x 0.87 | 0.37 MB | 480 (est.) | approved | Procedural (owned geometry). Owned artwork in oak floater reads well. |
| VAS-MOD-CRV-055 | Set of three matt white ceramic vessels | 0.59 x 0.26 x 0.41 | 0.46 MB | 360 (est.) | approved | Procedural (owned geometry). Glazed stoneware forms read well; the glaze is slightly glossier than 'matt'. |
| SCU-LOP-CRV-016 | Abstract steel loop sculpture on travertine, 42 cm | 0.23 x 0.16 x 0.41 | 0.45 MB | 520 (est.) | approved | Procedural (owned geometry). Steel loop and travertine block read well. |
| CLK-MIN-CRV-040 | Minimal wall clock, smoked oak, 40 cm | 0.40 x 0.05 x 0.40 | 0.73 MB | 260 (est.) | approved | Procedural (owned geometry). Oak rim, face and brass hands read well. |
| WPN-SLT-STR-060 | Acoustic slat wall panel, smoked oak on black felt, 60 x 260 | 0.60 x 0.03 x 2.60 | 0.43 MB | 520 (est.) | approved | Procedural (owned geometry). Slats and dark felt gaps read well. |
| DOR-FLS-STR-090 | Flush frameless interior door set, greige lacquer, 90 x 240 | 0.94 x 0.21 x 2.42 | 0.65 MB | 3,400 (est.) | approved | Procedural (owned geometry). Flush leaf, concealed frame and lever read correctly. |
