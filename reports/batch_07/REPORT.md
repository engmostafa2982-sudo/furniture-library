# Batch 07: Living room, bohemian (40 items)

![thumbnails](thumbnails_batch07.png)

Sample bohemian living room, 5.0 x 4.5 m (items appended unchanged from their .blend files; floor, walls and ceiling are scene props). Layout: `room_living_boho.json`.

![room](room_living_boho_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch07.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). One item failed the first run and was fixed before release:
  * Bead garland: the ten strands of each jute tassel started on the same two points, so their first tube segments were identical (duplicate faces). The strands now fan out from the bead.
* Visual review before the full build: the Poly Haven descriptions were corrected to what the models really show (a black-lacquer carved coffee table, a distressed white cabinet, red-painted bench and shelf, a grey-white painted stool, a dark Ming-style stool, a daybed with a woven back), and the dimensions in the specs of the new procedural pieces were set to the modelled sizes.
* Status: **37 approved, 3 needs review, 0 rejected**.
* Sections: decor 10, furniture 16, lighting 7, textiles 7.
* Sources: 30 procedural (owned geometry; 21 new bohemian designs in `tools/procedural/boho.py`, 9 reused builders), 10 Poly Haven (CC0): CoffeeTable_01, treasure_chest, vintage_day_bed, painted_wooden_cabinet, painted_wooden_bench, painted_wooden_stool, painted_wooden_shelves, chinese_stool, wooden_lantern_01 and vintage_suitcase.
* Style: **bohemian**. Rattan, seagrass, Vienna cane, jute and cotton rope, terracotta, rust and mustard linen, mud-cloth print, kilim and Beni Ourain rugs, pierced brass, painted and lacquered vintage wood.
* New materials (12), all owned or CC0. The catalogue now has 57 materials.
  * Natural rattan, seagrass and split bamboo weaves: ambientCG Wicker011A, Wicker007A and Wicker013 (CC0).
  * Jute rope and cotton cord: derived from ambientCG Rope002 (CC0). Terracotta: derived from ambientCG Clay006 (CC0). Rust linen: derived from ambientCG Fabric066 (CC0).
  * Owned designs: Vienna cane webbing (with an opacity map, so the weave is see-through), kilim rug, Beni Ourain-style rug, mud-cloth print and the arches-and-sun art print.
  * The pipeline now supports alpha-clipped (cut-out) materials, exported as glTF MASK.
* New type codes: HCH hanging (egg) chair, DBD daybed, THR throw. QA ranges were added for them; the cabinet depth range now goes to 0.65 m and the bench height range to 0.95 m (benches with a back). See `docs/CONVENTIONS.md`.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Installation notes (design intent)

* **Egg chair:** freestanding on its own stand (no ceiling fixing). Keep 0.3 m clear around it for the swing.
* **Leaning ladder shelf and blanket ladder:** use the anti-tip wall strap.
* **Pendants:** hang with the bottom at least 2.1 m above the floor where people walk, or about 0.75 m above a coffee or dining table.
* **Moroccan lantern:** use a battery LED candle only; the pierced brass gets hot with a real flame.

## Photoreal shortfalls (stated plainly)

* **HCH-EGG-CRV-092 egg chair (needs review):** the rattan weave is a texture on a solid shell, without the see-through gaps of real hand-woven rattan, and the back cushion reads as a ball rather than a soft pillow.
* **RUG-BNO-STR-230 Beni Ourain rug (needs review):** the 25 mm shag is only a normal map, so the rug reads as a flat print. It needs a hair/particle or displaced pile.
* **THR-FRG-STR-050 folded throw (needs review):** the folds read as rigid stacked slabs with square edges; a real folded throw has soft rounded folds and sag.
* Approved, with minor notes:
  * Rattan and seagrass pendants and the sconce: the shades are opaque. A real woven shade lets light through in a dappled pattern, which these do not reproduce when lit. The sconce weave shows some horizontal banding up close.
  * Side table drum: the weave is a texture on a solid drum (fine at room distance).
  * Macramé: knots are simplified; the net reads lighter than real 5 mm cord.
  * Blanket ladder: the throw over the rung is simplified to flat folds.
  * Daybed (Poly Haven): mattress and cushions are baked into one material, so they cannot be re-upholstered separately.
  * Low sofa: tailored, not slouchy; the block feet are mostly hidden.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| SOF-LOW-STR-220 | Low three-seat sofa, rust linen, 220 cm | 2.20 x 0.98 x 0.71 | 0.91 MB | 4,900 (est.) | approved | Procedural (owned geometry). Clean read; the low block feet are mostly hidden by the skirt line, and the cushions are tailored rather than slouchy. |
| ARM-CAN-STR-064 | Oak and Vienna cane lounge armchair | 0.60 x 0.70 x 0.78 | 0.71 MB | 1,850 (est.) | approved | Procedural (owned geometry). Cane webbing reads as real open weave (alpha-clipped). The back panel is fairly small for a lounge chair. |
| HCH-EGG-CRV-092 | Rattan egg chair on steel stand with cushions | 0.92 x 0.83 x 1.96 | 0.80 MB | 2,400 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Shell weave is a texture on a solid shell (no see-through gaps as in real hand-woven rattan); the back cushion reads as a ball rather than a soft pillow. |
| POF-BRD-CRV-050 | Hand-braided jute pouf, 50 cm | 0.50 x 0.50 x 0.38 | 0.43 MB | 420 (est.) | approved | Procedural (owned geometry). Coiled rope geometry with fibre texture; convincing. |
| POF-MUD-STR-045 | Mud-cloth print cube pouf, 45 cm | 0.47 x 0.47 x 0.42 | 0.97 MB | 380 (est.) | approved | Procedural (owned geometry). Good; print scale correct. |
| CUS-FLR-STR-060 | Tufted floor cushion, rust linen, 60 cm | 0.62 x 0.62 x 0.20 | 0.66 MB | 260 (est.) | approved | Procedural (owned geometry). Good. |
| STB-RTN-CRV-042 | Woven seagrass drum side table, oak top, 42 cm | 0.46 x 0.46 x 0.50 | 0.70 MB | 480 (est.) | approved | Procedural (owned geometry). Weave is texture-only on a solid drum; reads correctly at room distance. |
| BKC-LDR-STR-062 | Leaning ladder shelf, solid oak, 4 shelves, 180 cm | 0.62 x 0.41 x 1.81 | 0.25 MB | 950 (est.) | approved | Procedural (owned geometry). Good. |
| TVU-CAN-STR-160 | Oak media console with cane doors, 160 cm | 1.60 x 0.44 x 0.60 | 0.74 MB | 2,900 (est.) | approved | Procedural (owned geometry). Cane panels read as real open weave. |
| DEC-LDR-STR-046 | Leaning blanket ladder with mud-cloth throw, 165 cm | 0.46 x 0.26 x 1.65 | 0.29 MB | 520 (est.) | approved | Procedural (owned geometry). Throw drape over the rung is simplified (flat folds). |
| PND-RTN-CRV-050 | Woven rattan dome pendant, 50 cm | 0.50 x 0.50 x 1.10 | 0.85 MB | 620 (est.) | approved | Procedural (owned geometry). Shade is opaque: a real woven dome lets light through in a dappled pattern, which this does not reproduce when lit. |
| PND-SEA-CRV-070 | Wide seagrass hat pendant, jute-bound rim, 70 cm | 0.72 x 0.72 x 0.97 | 0.93 MB | 690 (est.) | approved | Procedural (owned geometry). Same as the dome: opaque shade, no light through the weave. |
| TLP-TER-CRV-040 | Terracotta gourd table lamp, rattan shade, 62 cm | 0.40 x 0.40 x 0.62 | 0.56 MB | 560 (est.) | approved | Procedural (owned geometry). Good; terracotta reads as hand-made. |
| FLP-TRI-STR-050 | Oak tripod floor lamp, woven rattan shade, 162 cm | 0.50 x 0.51 x 1.60 | 0.89 MB | 890 (est.) | approved | Procedural (owned geometry). Good. |
| WSC-RTN-CRV-030 | Rattan cone wall sconce, brass arm | 0.30 x 0.36 x 0.24 | 0.96 MB | 390 (est.) | approved | Procedural (owned geometry). Weave texture shows visible horizontal banding up close. |
| LNT-MRC-CRV-030 | Pierced brass Moroccan floor lantern, 70 cm | 0.36 x 0.41 x 0.70 | 0.43 MB | 540 (est.) | approved | Procedural (owned geometry). Piercing is real geometry, so it will cast patterned light. |
| RUG-KLM-STR-300 | Flatweave wool kilim rug, rust and indigo, 200 x 300 | 2.00 x 3.00 x 0.01 | 0.44 MB | 2,600 (est.) | approved | Procedural (owned geometry). Flatweave correctly reads flat; owned design. |
| RUG-BNO-STR-230 | Beni Ourain-style shaggy wool rug, 160 x 230 | 1.60 x 2.30 x 0.03 | 0.85 MB | 2,200 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The 25 mm shag pile is only a normal map: the rug reads as a flat print, not a deep Beni Ourain pile. Needs a fur/hair or displaced pile. |
| RUG-JUT-CRV-120 | Round braided jute rug, 120 cm | 1.20 x 1.20 x 0.01 | 0.45 MB | 420 (est.) | approved | Procedural (owned geometry). Good. |
| CUR-LIN-STR-140 | Rust linen ripple-fold curtain panel, 140 x 260 | 1.40 x 0.19 x 2.58 | 0.77 MB | 680 (est.) | approved | Procedural (owned geometry). Good. |
| CUS-TSL-STR-048 | Mud-cloth cushion with corner tassels, 48 cm | 0.51 x 0.17 x 0.59 | 0.86 MB | 140 (est.) | approved | Procedural (owned geometry). Tassels are slim; fine at room distance. |
| THR-FRG-STR-050 | Folded cotton throw with fringe, mustard, 130 x 170 | 0.51 x 0.39 x 0.09 | 0.94 MB | 220 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Folds read as rigid stacked slabs with square edges; a folded throw needs soft rounded folds and cloth sag. |
| ART-MCR-STR-060 | Macramé wall hanging on oak dowel, 72 x 78 | 0.72 x 0.04 x 0.77 | 0.84 MB | 260 (est.) | approved | Procedural (owned geometry). Knots are simplified (thickened cord) and the net reads lighter than real 5 mm cord macrame. |
| ART-BSK-CRV-080 | Set of three woven seagrass wall baskets | 0.79 x 0.05 x 0.72 | 0.77 MB | 340 (est.) | approved | Procedural (owned geometry). Good. |
| ART-BOH-STR-050 | Abstract arches and sun print, oak floater frame, 50 x 70 | 0.57 x 0.04 x 0.77 | 0.09 MB | 380 (est.) | approved | Procedural (owned geometry). Owned artwork; good. |
| MIR-SUN-CRV-090 | Rattan sunburst wall mirror, 90 cm | 0.89 x 0.04 x 0.87 | 0.88 MB | 590 (est.) | approved | Procedural (owned geometry). Good. |
| BSK-BLY-CRV-044 | Pair of seagrass belly baskets with handles | 0.88 x 0.46 x 0.42 | 0.75 MB | 290 (est.) | approved | Procedural (owned geometry). Good. |
| VAS-TER-CRV-045 | Set of three terracotta vessels | 0.59 x 0.28 x 0.45 | 0.63 MB | 320 (est.) | approved | Procedural (owned geometry). Good. |
| DEC-BED-STR-095 | Wooden bead garland with jute tassels, 95 cm | 0.90 x 0.22 x 0.02 | 0.99 MB | 85 (est.) | approved | Procedural (owned geometry). Good. |
| BWL-MNG-CRV-040 | Hand-turned mango-wood bowl, 40 cm | 0.40 x 0.40 x 0.14 | 0.52 MB | 240 (est.) | approved | Procedural (owned geometry). Good. |
| CTB-PNT-STR-123 | Carved black-lacquer coffee table with drawer, 123 cm | 1.23 x 0.78 x 0.42 | 0.46 MB | 1,900 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven model; good. |
| CTB-TRK-CLS-077 | Iron-banded wooden trunk coffee table, 77 cm | 0.77 x 0.42 x 0.50 | 0.65 MB | 1,600 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven scan; very good. The iron bands are part of the wood texture (only the lock and side handles are a separate metal slot). |
| DBD-VIN-CLS-197 | Vintage wooden daybed with woven back, mattress and cushions, 197 cm | 1.97 x 0.85 x 1.13 | 0.60 MB | 5,200 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven model; mattress and cushions are baked into one material, so they cannot be re-upholstered separately. |
| CAB-PNT-CLS-120 | Distressed white painted cabinet, two doors and drawers, 120 cm | 1.19 x 0.62 x 1.18 | 0.47 MB | 3,800 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven scan; very good. |
| BEN-PNT-CLS-117 | Red-painted primitive bench with back and shelf, 117 cm | 1.16 x 0.50 x 0.89 | 0.36 MB | 1,700 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven scan; good. |
| STL-PNT-CLS-038 | Distressed painted wooden stool, 58 cm | 0.38 x 0.41 x 0.58 | 0.38 MB | 450 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven scan; very good. |
| SHF-PNT-CLS-051 | Red-painted primitive wall shelf, 51 cm | 0.51 x 0.37 x 1.13 | 0.38 MB | 650 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven scan; good. |
| STB-LAC-CRV-060 | Ming-style dark wood stool / side table, 60 cm | 0.60 x 0.51 x 0.63 | 0.31 MB | 980 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven model; good. |
| LNT-WOD-CRV-022 | Wooden candle lantern with glass panes, 52 cm | 0.22 x 0.23 x 0.53 | 0.82 MB | 280 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven model; glass replaced with library clear glass. |
| DEC-SUI-CLS-080 | Pair of vintage green leather suitcases | 1.61 x 0.24 x 0.57 | 0.42 MB | 650 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven model; good. |
