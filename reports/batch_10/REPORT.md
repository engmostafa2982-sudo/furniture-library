# Batch 10: Living room, warm contemporary (40 items)

![thumbnails](thumbnails_batch10.png)

Sample living room, 6.0 x 5.0 x 3.0 m, furnished with 16 items from this batch. Items are appended unchanged from their .blend files; walls, floor, window and lighting are scene props. Layout: `room_living_warm.json`.

![room](room_living_warm_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch10.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Two items failed the first run and were fixed before release:
  * Ribbed side table (STB-RIB-CRV-042) and ribbed vase set (VAS-RIB-CRV-042) failed the normals check (6.7% and 11.4% inward hits).
  * Cause: the ribs bent each long face out of plane, so test rays hit their own face. Fixed by fading the ribs out smoothly at top and bottom, using more rings and splitting the ribbed faces into flat triangles (`_ribs` in `tools/procedural/warm_living.py`). The ribbed table lamp base was rebuilt the same way; all three pass.
* Status: **38 approved, 2 need review, 0 rejected**.
* Sections: decor 5, furniture 23, lighting 7, textiles 5.
* Sources: all 40 procedural (owned geometry).
  * 35 from 33 new builders in `tools/procedural/warm_living.py`.
  * 5 reuse earlier builders: the two-seat sofa, bordered rug, folded throw, curtain and framed art.
* Code changes during the batch, made before release so nothing published is affected:
  * The modular sofa became SOF-MOD-STR-330, because its real width is 3.32 m.
  * The shell armchair became ARM-SHL-CRV-092, because it is 0.92 m wide.
* New materials (5), all owned or derived from CC0. The catalogue now has 75 materials.
  * Camel linen (MAT-FAB-CML-066): CC0 Fabric066, recoloured.
  * Ivory boucle (MAT-FAB-BCL-001): owned, generated.
  * Warm ivory rug with sand border (MAT-TEX-WRM-001): owned, generated.
  * Arches artwork (MAT-ART-ARC-001): owned, generated.
  * Rice paper (MAT-PAP-RIC-001): owned, generated, translucent.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet. Dimensions are realistic for products sold in the Saudi market.

## Installation notes (design intent)

* **Pendants and sconces:** hard-wired by a licensed electrician. Fix pendants to a ceiling box rated for the weight. Hang a pendant over a coffee table with its bottom about 0.75 to 0.85 m above the table top.
* **Paper lanterns:** use LED lamps only (low heat) and keep them away from curtains.
* **Candles:** keep live flames away from curtains and textiles. The LED flameless candles named in the spec are the safer choice.
* **Tall storage (arched cabinet, grid shelving):** fix to the wall with anti-tip brackets.
* **Rugs:** use a non-slip underlay on stone or porcelain floors.

## Photoreal shortfalls (stated plainly)

* **WSC-PLS-CRV-030 plaster sconce (needs review):** the shape is right, but the limewash texture reads coarse and stony at normal viewing distance. Real lime plaster is smoother. It needs a finer plaster map.
* **CDL-TRY-STR-040 candle tray (needs review):** the candles use the glossy white ceramic material, so they read as ceramic, not wax. They need a matt wax material with soft subsurface light.
* Approved, with minor notes:
  * Curved sofa: the ends are squared off rather than wrapped into arms.
  * Shell armchair: a slight facet shows where the bevel meets the rounded shell ends.
  * Spool stool: end grain uses the side-grain oak texture.
  * Paper lamps: the small black fittings use the shared black metal, which looks mottled close up. This is the library-wide fix that is still awaiting your decision.
  * Organic mirror: the thumbnail looks empty because it reflects the grey studio. In a room it reflects the room correctly.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| SOF-CRV-CRV-300 | Curved crescent sofa in ivory boucle, oak plinth, 300 cm | 2.94 x 1.26 x 0.76 | 0.65 MB | 14,500 (est.) | approved | Procedural (owned geometry). Curved four-seat sofa in ivory boucle with seat cushions on an upholstered base and an oak plinth reads as a real curved sofa. All plan corners are rounded (fixed after the room render showed creased cushion corners). Minor: the ends are squared off rather than wrapped into arms. |
| SOF-MOD-STR-330 | Low modular three-seat sofa, camel linen, 330 cm | 3.32 x 1.08 x 0.81 | 0.97 MB | 11,900 (est.) | approved | Procedural (owned geometry). Low modular sofa on a recessed oak plinth in camel fabric; cushion welts and soft edges read correctly. |
| SOF-COR-STR-300 | Corner sofa with left chaise, oat linen, 300 x 170 | 3.00 x 1.70 x 0.81 | 0.98 MB | 12,800 (est.) | approved | Procedural (owned geometry). Corner sofa in oatmeal fabric with deep seats and loose back cushions reads correctly; the fabric repeat is even across the corner. |
| SOF-2-STR-180 | Two-seat sofa, rust linen, oak legs, 180 cm | 1.80 x 0.92 x 0.77 | 0.88 MB | 5,900 (est.) | approved | Procedural (owned geometry). Two-seat sofa reuses the proven straight-sofa builder; rust fabric and oak legs read correctly. |
| ARM-SHL-CRV-092 | Boucle tub armchair on an oak ring plinth | 0.92 x 0.88 x 0.70 | 0.53 MB | 3,400 (est.) | approved | Procedural (owned geometry). Rounded boucle tub chair with a loose seat cushion on an oak ring plinth reads as boucle. The cushion corners are rounded (fixed after the room render showed a fold at the cushion front). Minor: the shell ends show a slight facet where the bevel meets the rounded end. |
| ARM-SLG-STR-068 | Oak and saddle-leather sling lounge chair | 0.68 x 0.76 x 0.73 | 0.81 MB | 3,900 (est.) | approved | Procedural (owned geometry). Oak frame and tan saddle-leather sling read correctly; the sling sag is modelled. |
| ARM-DAN-STR-074 | Oak-frame lounge chair with box cushions, oat | 0.76 x 0.78 x 0.80 | 0.87 MB | 3,600 (est.) | approved | Procedural (owned geometry). Danish-style oak box chair with loose oatmeal seat and back cushions reads as a real product. |
| POF-PLT-CRV-100 | Large round boucle ottoman, 100 cm | 1.00 x 1.00 x 0.40 | 0.39 MB | 2,900 (est.) | approved | Procedural (owned geometry). Large round platform pouf in boucle; loop texture and soft edge read correctly. |
| POF-BCL-CRV-045 | Boucle drum pouf, 45 cm | 0.46 x 0.46 x 0.44 | 0.38 MB | 890 (est.) | approved | Procedural (owned geometry). Small boucle pouf reads correctly. |
| CTB-PLN-CRV-100 | Round solid-oak coffee table on a drum base, 100 cm | 1.00 x 1.00 x 0.36 | 0.28 MB | 3,200 (est.) | approved | Procedural (owned geometry). Round oak top on a solid round plinth reads correctly. |
| CTB-NST-CRV-090 | Nesting coffee tables, travertine and oak, set of two | 1.30 x 0.91 x 0.38 | 0.51 MB | 4,300 (est.) | approved | Procedural (owned geometry). Nesting pair (travertine-look top on a plinth, low oak table on legs) reads correctly; the low table slides under the large top. |
| CTB-PBL-CRV-120 | Pebble-shaped solid-oak coffee table, 120 cm | 1.20 x 0.78 x 0.34 | 0.32 MB | 3,600 (est.) | approved | Procedural (owned geometry). Pebble-shaped oak coffee table with a soft edge reads correctly. |
| CTB-SLB-STR-130 | Travertine slab coffee table on block legs, 130 cm | 1.30 x 0.70 x 0.35 | 0.19 MB | 5,400 (est.) | approved | Procedural (owned geometry). Monolithic travertine-look slab table; correct weight and bevelled edges. |
| STB-MUS-CRV-045 | Turned oak mushroom side table, 45 cm | 0.45 x 0.45 x 0.50 | 0.33 MB | 1,150 (est.) | approved | Procedural (owned geometry). Mushroom side table in oak reads correctly. |
| STB-CSH-STR-045 | C-shaped bent oak side table | 0.45 x 0.40 x 0.56 | 0.26 MB | 890 (est.) | approved | Procedural (owned geometry). C-shaped side table slides under a sofa seat; reads correctly. |
| STB-RIB-CRV-042 | Ribbed terracotta ceramic side table, 42 cm | 0.43 x 0.43 x 0.48 | 0.42 MB | 1,250 (est.) | approved | Procedural (owned geometry). Ribbed terracotta ceramic drum side table; ribs fade cleanly top and bottom after the geometry fix. |
| TVU-RND-CRV-220 | Rounded oak media unit with reeded doors, 220 cm | 2.21 x 0.47 x 0.50 | 0.58 MB | 6,400 (est.) | approved | Procedural (owned geometry). Rounded-end oak media unit with flush doors and a recessed plinth reads correctly. |
| BKC-GRD-STR-160 | Open solid-oak grid shelving, 160 x 180 | 1.61 x 0.35 x 1.80 | 0.46 MB | 5,200 (est.) | approved | Procedural (owned geometry). Oak grid shelving with travertine-look shelf inserts reads correctly; shown empty. |
| CNS-PIL-CRV-140 | Solid-oak console with pill-shaped legs, 140 cm | 1.40 x 0.38 x 0.78 | 0.31 MB | 3,300 (est.) | approved | Procedural (owned geometry). Pill-shaped oak console reads correctly. |
| SBD-SLT-STR-190 | Oak sideboard with slatted doors and leather pulls, 190 cm | 1.90 x 0.48 x 0.76 | 0.80 MB | 5,800 (est.) | approved | Procedural (owned geometry). Slatted-front oak sideboard with tan leather tab pulls; slats cast real shadow lines. |
| BEN-CSH-STR-160 | Solid-oak bench with linen cushion, 160 cm | 1.60 x 0.42 x 0.47 | 0.84 MB | 2,600 (est.) | approved | Procedural (owned geometry). Oak bench with stretchers and a loose welted oatmeal cushion reads correctly. |
| CAB-ARC-CRV-090 | Arched oak display cabinet with glass door, 90 x 190 | 0.90 x 0.44 x 1.90 | 0.53 MB | 6,900 (est.) | approved | Procedural (owned geometry). Arched oak display cabinet with glass door; glass reflections and shelves read correctly. Shown empty. |
| STL-SPL-CRV-045 | Turned solid-oak spool stool, 45 cm | 0.40 x 0.40 x 0.45 | 0.34 MB | 750 (est.) | approved | Procedural (owned geometry). Turned spool stool in oak; end-grain is approximated by the side-grain texture, which a close-up would reveal. |
| FLP-PLT-CRV-160 | Floor lamp with pleated linen shade, oak base | 0.47 x 0.47 x 1.60 | 0.66 MB | 1,450 (est.) | approved | Procedural (owned geometry). Pleated oatmeal fabric shade on a brass stem with an oak base reads correctly. |
| TLP-RIB-CRV-058 | Ribbed ceramic table lamp with linen drum shade | 0.38 x 0.38 x 0.58 | 0.99 MB | 980 (est.) | approved | Procedural (owned geometry). White ribbed ceramic base with a linen drum shade reads correctly. |
| PND-DRM-CRV-060 | Large linen drum pendant, 60 cm | 0.60 x 0.60 x 1.30 | 0.87 MB | 1,350 (est.) | approved | Procedural (owned geometry). Linen drum pendant with brass canopy and spider reads correctly. |
| PND-BWL-CRV-045 | Alabaster-look bowl pendant on brass rods, 45 cm | 0.45 x 0.46 x 1.06 | 0.47 MB | 1,750 (est.) | approved | Procedural (owned geometry). Opal glass bowl (alabaster look, stated as not real alabaster) on three brass rods with a globe lamp reads correctly. |
| WSC-PLS-CRV-030 | Half-moon plaster wall sconce, 30 cm | 0.30 x 0.11 x 0.16 | 0.61 MB | 690 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Shape of the curved plaster sconce is right, but the plaster texture reads too coarse and stony at thumbnail scale; real lime plaster is smoother. Needs a finer plaster map. |
| FLP-PPR-CRV-150 | Rice-paper lantern floor lamp on an oak tripod | 0.65 x 0.62 x 1.50 | 0.74 MB | 1,150 (est.) | approved | Procedural (owned geometry). Rice-paper globe on an oak tripod; the paper is translucent when lit. The small black metal fittings use the shared black metal, which looks mottled close up (library-wide issue, still open). |
| TLP-PPR-CRV-045 | Rice-paper globe table lamp on an oak base | 0.32 x 0.32 x 0.45 | 0.74 MB | 520 (est.) | approved | Procedural (owned geometry). Rice-paper globe table lamp on an oak disc base reads correctly. The black stem uses the shared black metal (same open issue). |
| RUG-WRM-STR-300 | Hand-knotted ivory wool rug with sand border, 200 x 300 | 2.00 x 3.00 x 0.01 | 0.09 MB | 5,200 (est.) | approved | Procedural (owned geometry). Ivory rug with sand border and clay line; pile texture and slight abrash read correctly. |
| RUG-ORG-CRV-260 | Organic-shaped ivory loop-pile rug, 200 x 260 | 2.00 x 2.60 x 0.01 | 0.20 MB | 3,900 (est.) | approved | Procedural (owned geometry). Organic-shaped ivory boucle rug reads correctly; edge thickness visible. |
| CUS-WRM-STR-050 | Sofa cushion set of three, rust, oat and camel | 1.07 x 0.43 x 0.51 | 0.93 MB | 420 (est.) | approved | Procedural (owned geometry). Rust and camel cushion trio reads correctly. |
| THR-CML-STR-050 | Folded wool-blend throw with fringe, camel, 130 x 170 | 0.51 x 0.39 x 0.09 | 0.98 MB | 320 (est.) | approved | Procedural (owned geometry). Folded camel throw with jute fringe reads correctly. |
| CUR-CML-STR-140 | Camel linen ripple-fold curtain, 140 x 280 | 1.40 x 0.17 x 2.77 | 0.76 MB | 690 (est.) | approved | Procedural (owned geometry). Camel linen drape with natural folds reads correctly. |
| VAS-RIB-CRV-042 | Ribbed stoneware vases, set of three | 0.61 x 0.38 x 0.42 | 0.87 MB | 480 (est.) | approved | Procedural (owned geometry). Set of three white ribbed vases with satin glaze reads correctly after the rib fix. |
| SCU-PBL-CRV-040 | Stacked travertine pebble sculpture on oak block | 0.20 x 0.16 x 0.25 | 0.50 MB | 390 (est.) | approved | Procedural (owned geometry). Stacked travertine-look pebbles on an oak block read correctly. |
| ART-ARC-STR-090 | Abstract arches painting, oak floater frame, 90 x 120 | 0.97 x 0.04 x 1.27 | 0.39 MB | 1,250 (est.) | approved | Procedural (owned geometry). Framed canvas of arches in warm tones (owned artwork) reads correctly. |
| MIR-ORG-CRV-090 | Organic-shaped wall mirror, oak frame, 90 x 110 | 0.90 x 0.03 x 1.10 | 0.39 MB | 1,650 (est.) | approved | Procedural (owned geometry). Organic oak-framed mirror. The thumbnail looks empty because it reflects the grey studio; in a room it reflects the room correctly. |
| CDL-TRY-STR-040 | Oak tray with three pillar candles | 0.40 x 0.22 x 0.21 | 0.38 MB | 260 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Shapes are right, but the candles use the glossy white ceramic material and read as ceramic, not wax. Needs a matt wax material with subsurface scattering. |
