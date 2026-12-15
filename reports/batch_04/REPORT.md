# Batch 04: Dining room and home office, modern (40 items)

![thumbnails](thumbnails_batch04.png)

Sample rooms (items appended unchanged from their .blend files; floor, walls and skirting are scene props). Layouts: `room_dining_modern.json`, `room_office_modern.json`.

![dining](room_dining_modern_sample.png)

![office](room_office_modern_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch04.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Three failed the first run and were fixed before release: duplicate faces at the trolley handle posts, a self-intersecting profile at the top of the dome pendant, and the table runner hitting the minimum-height check (it is a flat item, so it now gets the same exemption as rugs).
* Status: **36 approved, 4 needs review, 0 rejected**.
* Sections: decor 9, furniture 20, lighting 7, textiles 4. Sources: 33 procedural (owned geometry), 7 Poly Haven (CC0).
* Style: **modern** (oak, walnut, black steel; travertine/marble accents). No kitchen, alcohol or wine items. Poly Haven's brass goblets and branded wall clock were skipped, and an unbranded clock was modelled instead.
* New materials (5): MAT-FAB-CHR-066 charcoal upholstery and MAT-LEA-BLK-029 black leather (derived from ambientCG CC0), MAT-STN-MRB-014 crema marble (ambientCG CC0), and MAT-TEX-HRB-001 / MAT-TEX-WRG-002, two rug designs drawn for this library (owned). Catalogue now has 27 materials.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Photoreal shortfalls (stated plainly)

* **OCH-TSK-CRV-066 task chair** and **OCH-EXE-CRV-068 executive chair**: the size and heights are right, but mechanisms, armrests and stitching are simplified, so close up they read as CG. For client close-ups, buy a scanned or manufacturer model.
* **PND-DOM-CRV-045 dome pendant**: the library's black powder-coat material renders glossy and mottled across a whole shade. The same material shows, less visibly, on legs and frames here and in earlier batches. Fix planned: a new matt black material.
* **CUR-CHR-STR-140 curtain**: folds are too regular (same issue as the batch 02/03 curtains).
* Approved, with minor notes: DCH-TUB (no piping on the shell), DCH-WOD (flat seat), TRL (simplified castors), BKC (shown empty).

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| DTB-REC-STR-200 | Oak dining table on black steel sled frames, 200 x 100 | 2.00 x 1.00 x 0.75 | 0.40 MB | 5,200 (est.) | approved | Procedural (owned geometry). Clean oak top and closed sled frames; proportions match common 200 cm retail tables. Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| DTB-OVL-CRV-240 | Racetrack walnut dining table, twin pedestals, 240 x 110 | 2.40 x 1.10 x 0.75 | 0.42 MB | 9,500 (est.) | approved | Procedural (owned geometry). Racetrack walnut top on two turned pedestals reads well; walnut grain scale is correct. |
| DTB-RND-CRV-120 | Round marble dining table, fluted oak pedestal, 120 cm | 1.20 x 1.20 x 0.75 | 0.59 MB | 6,800 (est.) | approved | Procedural (owned geometry). Crema-marble top and fluted oak column (vertical grain) read convincingly; flutes are shallow (5 mm) and soft at distance. |
| DCH-UPH-STR-048 | Upholstered dining chair, oak legs | 0.49 x 0.59 x 0.87 | 0.89 MB | 950 (est.) | approved | Procedural (owned geometry). Welted seat and padded back with raked rear legs; reads as a real upholstered side chair. |
| DCH-TUB-CRV-058 | Tub dining armchair, curved upholstered back | 0.58 x 0.54 x 0.78 | 0.96 MB | 1,450 (est.) | approved | Procedural (owned geometry). Continuous back-and-arm shell lowering to 660 mm at the arms (clears a 750 mm table), welted seat cushion. Shell has no seam piping; acceptable at room scale. |
| DCH-WOD-CRV-047 | Solid oak dining chair, curved back rail | 0.47 x 0.50 x 0.76 | 0.31 MB | 780 (est.) | approved | Procedural (owned geometry). Solid-oak chair with splayed legs, stretchers and curved back rail. Seat is a flat slab (no saddle carving). |
| BEN-DIN-STR-160 | Solid oak dining bench, 160 cm | 1.60 x 0.38 x 0.45 | 0.22 MB | 1,600 (est.) | approved | Procedural (owned geometry). Simple slab-end oak bench; matches DCH-WOD and DTB-REC. |
| SBD-4DR-STR-200 | Walnut sideboard, four doors, black steel base, 200 cm | 2.00 x 0.48 x 0.78 | 0.52 MB | 5,400 (est.) | approved | Procedural (owned geometry). Walnut case with vertical-grain doors, slim pulls, steel frame base. Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| SBD-FLT-CRV-180 | Rounded oak sideboard, fluted doors, travertine top, 180 cm | 1.81 x 0.48 x 0.80 | 0.53 MB | 6,200 (est.) | approved | Procedural (owned geometry). Half-round ends, fluted oak doors and honed travertine top read well. |
| CAB-DSP-STR-100 | Glass display cabinet, black steel frame, 100 x 190 | 1.00 x 0.44 x 1.90 | 0.48 MB | 3,900 (est.) | approved | Procedural (owned geometry). Black steel frame vitrine with clear glass and oak shelves; glass transmission renders correctly. Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| TRL-SRV-STR-072 | Tea and serving trolley, brass frame, oak trays | 0.78 x 0.40 x 0.79 | 0.56 MB | 1,250 (est.) | approved | Procedural (owned geometry). Brass tube trolley with rimmed oak trays and push handle. Castors are simplified cylinders. |
| DSK-WRT-STR-140 | Oak writing desk, black steel legs, 140 x 70 | 1.40 x 0.70 x 0.75 | 0.41 MB | 2,400 (est.) | approved | Procedural (owned geometry). Oak top on tapered steel legs with a slim drawer apron. Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| DSK-EXE-STR-180 | Walnut executive desk with three-drawer pedestal, 180 x 85 | 1.80 x 0.85 x 0.75 | 0.51 MB | 6,500 (est.) | approved | Procedural (owned geometry). Walnut executive desk, pedestal with three drawers, panel leg, modesty panel. |
| PED-3DR-STR-040 | Mobile drawer pedestal, oak, three drawers | 0.40 x 0.53 x 0.60 | 0.44 MB | 1,100 (est.) | approved | Procedural (owned geometry). Mobile pedestal sized to fit under a 750 mm desk. |
| BKC-OPN-STR-090 | Open oak bookcase, 90 x 200 | 0.90 x 0.35 x 2.00 | 0.42 MB | 1,900 (est.) | approved | Procedural (owned geometry). Oak bookcase with steel back panel; shown empty (books not included). Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| CRD-SLD-STR-160 | Low office credenza, sliding doors, 160 cm | 1.60 x 0.46 x 0.65 | 0.69 MB | 3,600 (est.) | approved | Procedural (owned geometry). Oak credenza with walnut bypass sliding doors and steel plinth. |
| SHF-BRK-STR-120 | Two-tier oak wall shelf on black brackets, 120 cm | 1.20 x 0.25 x 0.50 | 0.41 MB | 650 (est.) | approved | Procedural (owned geometry). Two oak boards on L-brackets; wall at +Y. |
| OCH-TSK-CRV-066 | Ergonomic task chair, charcoal upholstery | 0.61 x 0.68 x 0.91 | 0.90 MB | 1,800 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: shape and size are right, but the mechanism, gas lift and armrests are simplified (no levers, seat-slide, lumbar or mesh detail) and the back is a plain padded panel, so close up it reads as CG. Fine as a placeholder in room views; for client renders replace with a scanned or manufacturer model. |
| OCH-EXE-CRV-068 | High-back executive chair, channel-stitched leather | 0.68 x 0.71 x 1.20 | 0.91 MB | 3,200 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: the channel-stitched back is built from separate stacked rolls, so it reads as cushions rather than one stitched leather back, and the steel loop arms are crude. Correct footprint and heights; needs a better model for close-up renders. |
| PND-LIN-STR-150 | Linear LED pendant, black, 150 cm | 1.50 x 0.08 x 1.06 | 0.22 MB | 1,500 (est.) | approved | Procedural (owned geometry). Black linear profile with opal diffuser on two cables and canopies. Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| PND-DOM-CRV-045 | Dome pendant, black with brass cap, 45 cm | 0.45 x 0.45 x 1.06 | 0.70 MB | 850 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: the shape is right, but the black steel material covers the whole shade and renders glossy and mottled (hammered-looking) instead of an even matt powder-coat. Fix: a dedicated matt black material (planned with the next batch). |
| PND-CLU-CRV-055 | Five-globe opal glass cluster pendant | 0.55 x 0.55 x 1.15 | 0.79 MB | 2,200 (est.) | approved | Procedural (owned geometry). Five opal globes at staggered drops with brass sleeves. |
| CLG-LIN-STR-120 | Linear LED ceiling panel, black frame, 120 cm | 1.20 x 0.30 x 0.05 | 0.19 MB | 700 (est.) | approved | Procedural (owned geometry). Slim surface LED panel; minimal geometry is accurate for this product type. |
| FLP-ARC-CRV-200 | Arc floor lamp, marble base, black dome shade | 0.40 x 1.65 x 1.86 | 0.71 MB | 1,900 (est.) | approved | Procedural (owned geometry). Marble block base, steel arc and black dome shade; overall 1.86 m high, reaching 1.3 m forward of the base. The shade shows the same glossy black material issue as PND-DOM, but it is a small part here. |
| TLP-DSK-STR-045 | Minimal LED desk lamp, black | 0.16 x 0.29 x 0.44 | 0.23 MB | 450 (est.) | approved | Procedural (owned geometry). Minimal desk lamp: upright, arm and flat round head with LED disc. Black steel parts use the library's black powder-coat material, which renders slightly glossy and mottled up close; fine at room scale. |
| RUG-HRB-STR-350 | Flat-weave herringbone wool rug, 250 x 350 | 2.50 x 3.50 x 0.01 | 0.57 MB | 3,800 (est.) | approved | Procedural (owned geometry). Owned texture design (FlatWeaveRug001), mapped once at 2.5 x 3.5 m; the herringbone is visible close up and reads as a plain grey from a distance. |
| RUG-WOL-STR-240 | Low-pile charcoal wool rug, 170 x 240 | 1.70 x 2.40 x 0.01 | 0.44 MB | 2,200 (est.) | approved | Procedural (owned geometry). Owned texture design (WoolRug002), charcoal with an ivory inset line, mapped once. |
| CUR-CHR-STR-140 | Ripple-fold curtain panel, charcoal, 140 x 270 | 1.41 x 0.18 x 2.71 | 0.89 MB | 900 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: same ripple-fold generator as the earlier curtains; the folds are too regular and crisp, so it reads as CG close up. Usable in room views; upgrade with a cloth simulation. |
| TRN-LIN-STR-180 | Linen table runner, 40 x 180 | 1.80 x 0.40 x 0.01 | 0.56 MB | 180 (est.) | approved | Procedural (owned geometry). Flat linen runner with hems; meant to be laid on a table top (QA flat-item exemption, as for rugs). |
| DEC-CLK-CRV-040 | Minimal wall clock, oak rim, 40 cm | 0.40 x 0.05 x 0.40 | 0.57 MB | 320 (est.) | approved | Procedural (owned geometry). Unbranded minimal clock: oak rim, white dial, black batons and hands. |
| BWL-CER-CRV-032 | Footed ceramic serving bowl, 32 cm | 0.32 x 0.32 x 0.12 | 0.25 MB | 220 (est.) | approved | Procedural (owned geometry). Footed white glazed bowl. |
| CDL-GLS-CRV-032 | Glass hurricane on oak base with pillar candle | 0.18 x 0.18 x 0.32 | 0.35 MB | 260 (est.) | approved | Procedural (owned geometry). Clear glass hurricane with candle on a turned oak base; glass and candle read correctly. |
| DEC-PIN-STR-090 | Felt pinboard, oak frame, 90 x 60 | 0.90 x 0.03 x 0.60 | 0.84 MB | 380 (est.) | approved | Procedural (owned geometry). Felt pinboard in an oak frame. |
| TLP-ARM-STR-089 | Spring-balanced architect desk lamp, orange | 0.20 x 0.61 x 0.89 | 0.57 MB | 380 (est.) | approved | Poly Haven CC0 scan/model. Architect lamp with clamp (it clamps to the desk edge, so it has no free-standing base). Sizes are as modelled. |
| CAB-DRW-STR-114 | Steel-frame drawer cabinet, light wood drawers | 1.14 x 0.49 x 1.88 | 0.34 MB | 3,400 (est.) | approved | Poly Haven CC0 scan/model. Steel-frame unit with wood drawers and shelves; real-world scale verified (1.14 x 0.49 x 1.88 m). |
| DEC-CHS-STR-055 | Chess set on marble-look board | 0.55 x 0.55 x 0.11 | 0.56 MB | 450 (est.) | approved | Poly Haven CC0 scan/model. Chess set; the board is a glossy black-and-white checker. |
| DEC-JUG-CRV-021 | Porcelain jug with tulip decoration | 0.28 x 0.17 x 0.21 | 0.35 MB | 120 (est.) | approved | Poly Haven CC0 scan/model. Porcelain jug with a printed tulip motif; suits warm/bohemian more than strict modern. |
| DEC-TEA-CRV-092 | Porcelain tea set for two with tray plates | 0.92 x 0.48 x 0.17 | 0.40 MB | 480 (est.) | approved | Poly Haven CC0 scan/model. Porcelain tea set laid out as a spread (pieces separate); quantity is for two. |
| SCU-HRS-CRV-042 | Bronze-finish horse head bust, 42 cm | 0.21 x 0.33 x 0.42 | 0.72 MB | 950 (est.) | approved | Poly Haven CC0 scan/model. Bronze-finish horse head bust on a block base. |
| BWL-BRS-CRV-037 | Wide brass bowl with handles, 37 cm | 0.37 x 0.30 x 0.11 | 0.34 MB | 320 (est.) | approved | Poly Haven CC0 scan/model. Wide brass bowl with handles; the interior is polished and reads more copper-toned. |
