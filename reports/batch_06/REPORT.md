# Batch 06: Entrance / foyer, modern classic (40 items)

![thumbnails](thumbnails_batch06.png)

Sample foyer (items appended unchanged from their .blend files; floor, walls and ceiling are scene props). Layout: `room_entrance_classic.json`.

![room](room_entrance_classic_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch06.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Six items failed the first run and were fixed before release:
  * Shoe bench and hall tree: the end panels and the seat board shared coincident faces (16 duplicates each). The ends now stop under the board.
  * Tilt-out shoe cabinet: inward-facing faces (3.7%). The leg tops sat exactly on the case bottom, the pulls had self-overlapping sharp bends and landed on the panel moulding, and the fronts touched the case. Fixed with a 0.5 mm leg gap, rounded bar pulls set in the top rail, and a 1 mm reveal.
  * Longcase clock and brass chandelier (Poly Haven): the clock glass and the chandelier bulbs had no PBR textures. They now use the library clear glass and bulb. The chandelier's ivory shades are baked into its frame texture, so they cannot be re-coloured on their own. The crystal chandelier's drops also use the library glass.
  * Coir door mat: 0.8999 m sat just under the rug depth range (0.9 m). The range now starts at 0.5 m to cover door mats.
* Visual fixes made before the full build, found in previews: the floating console's open top, black inner faces on the fluted console pedestals, overlapping architrave corners on both doors, tufting too shallow on the bench, and the navy velvet reading too light (darkened, normal map softened).
* Status: **38 approved, 2 needs review, 0 rejected**.
* Sections: architectural 5, decor 10, furniture 15, lighting 7, textiles 3.
* Sources: 31 procedural (owned geometry), 9 Poly Haven (CC0). The Poly Haven items are ClassicConsole_01, GreenChair_01, round_wooden_table_01, vintage_grandfather_clock_01, Chandelier_01, Chandelier_03, antique_ceramic_vase_01, fancy_picture_frame_02 and mantel_clock_01.
* Style: **modern classic**. Raised and moulded panels, fluting, turned legs, aged brass, white and black marble, walnut, navy and emerald velvet-look upholstery.
* New materials (7), all owned or derived from CC0. The catalogue now has 45 materials.
  * White and black marble: ambientCG Marble021 and Marble016 (CC0).
  * Navy and emerald velvet-look microfibre: derived from ambientCG Fabric084 (CC0).
  * Three owned designs: a classic bordered runner, a round medallion rug and a coir mat.
* New type codes:
  * Furniture: CLK clock, UMB umbrella stand, CNW wall console, SHC shoe cabinet, HTR hall tree, CST coat stand, PLN pedestal, FTB foyer table.
  * Architectural: DOR door set, WPN wall panelling, CRN cornice, SKR skirting.
  * QA ranges were added for each (see `docs/CONVENTIONS.md`).
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Installation notes (design intent)

* **Coat stand, hall tree, longcase clock, shoe cabinets and the floating console:** wall fixing is required (anti-tip kit, or concealed rail for the floating console).
* **Doors:**
  * The door sets include frame and architrave.
  * The double entrance door is specified as solid walnut with a marble threshold.
  * Fire or security rating, locks and the door closer are the supplier's to specify.
* **Chandeliers in double-height foyers:** hang with the bottom at least 2.2 m above the floor. The ceiling fixing must be rated for the weight (crystal chandelier).
* **Boiserie, cornice and skirting** are priced per bay or per 2.4 m length; site measure sets the final quantities.

## Photoreal shortfalls (stated plainly)

* **POF-DRM-CRV-045 velvet ottoman (needs review):** the emerald microfibre reads as an embossed, pebbled leather, not velvet. A true velvet needs a scanned velvet material or a sheen-driven pile shader.
* **CNS-CRV-CLS-154 carved console (needs review):** the Poly Haven scan looks right. It is flagged only because its 589 mm depth is outside the typical console range. Check that it fits the hall before use.
* Approved, with minor notes:
  * Tufted bench: tufts are shallow, and the navy reads closer to soft leather than deep velvet up close.
  * Crystal chandelier: crystal dispersion (rainbow sparkle) is not simulated.
  * Arched mirror: the bevel is too narrow to read.
  * Round mirror: the moulding profile is fairly flat.
  * Candle sconce: the arm is a bent rod rather than a cast scroll.
  * Hall tree: the mirror has no bevel.
  * Cornice and skirting: plain painted profiles, correct for the product.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| CNS-FLT-CLS-140 | Fluted pedestal console, black marble top, 140 cm | 1.40 x 0.40 x 0.80 | 0.91 MB | 3,200 (est.) | approved | Procedural (owned geometry). Fluted lacquer pedestals, black marble top and brass plinths read as a real product. |
| CNW-FLT-CLS-100 | Floating wall console with fluted drawer, walnut, 100 cm | 1.01 x 0.39 x 0.22 | 0.61 MB | 1,350 (est.) | approved | Procedural (owned geometry). Floating walnut console with a fluted drawer front and brass knobs; clean. |
| BEN-TUF-CLS-120 | Diamond-tufted velvet bench, turned walnut legs, 120 cm | 1.21 x 0.46 x 0.49 | 0.99 MB | 2,400 (est.) | approved | Procedural (owned geometry). Diamond-tufted seat on turned walnut legs. The tufts are shallow, and the navy microfibre reads closer to a soft leather than a deep-pile velvet up close. |
| BEN-SHO-CLS-100 | Shoe bench with two slatted shelves and seat pad, 100 cm | 1.00 x 0.38 x 0.49 | 0.65 MB | 1,150 (est.) | approved | Procedural (owned geometry). Shoe bench with slatted shelves and a welted seat pad; good. |
| SHC-PNL-CLS-090 | Shoe cabinet, two raised-panel doors, 90 cm | 0.91 x 0.40 x 1.10 | 0.54 MB | 2,100 (est.) | approved | Procedural (owned geometry). Raised-panel shoe cabinet with plinth and top mouldings; convincing. |
| SHC-TLT-CLS-080 | Slim tilt-out shoe cabinet, three compartments, walnut, 80 cm | 0.82 x 0.29 x 1.20 | 0.61 MB | 1,250 (est.) | approved | Procedural (owned geometry). Slim tilt-out cabinet with moulded fronts and brass bar pulls; good. The tilt mechanism is closed (not modelled open). |
| SBD-PNL-CLS-160 | Hall sideboard, four panelled doors, white marble top, 160 cm | 1.62 x 0.46 x 0.85 | 0.79 MB | 4,600 (est.) | approved | Procedural (owned geometry). Four-door panelled sideboard with white marble top and bun feet; convincing. |
| HTR-BEN-CLS-100 | Hall tree with bench, arched mirror and brass hooks, 100 cm | 1.05 x 0.41 x 1.95 | 0.88 MB | 2,900 (est.) | approved | Procedural (owned geometry). Hall tree with arched mirror, hook rail and cornice; proportions correct. Mirror is a plain flat glass (no bevel). |
| CST-TRN-CLS-045 | Turned walnut coat stand with brass hooks, 180 cm | 0.36 x 0.36 x 1.80 | 0.65 MB | 650 (est.) | approved | Procedural (owned geometry). Turned walnut coat stand with brass hooks; good. |
| POF-DRM-CRV-045 | Velvet drum ottoman on brass base, 45 cm | 0.45 x 0.45 x 0.43 | 0.65 MB | 780 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Shape and brass base are right, but the emerald microfibre texture reads as an embossed or pebbled leather, not velvet. Needs a true velvet material (a scanned velvet or a sheen-driven pile shader). |
| PLN-MRB-CLS-032 | Fluted marble display pedestal, 100 cm | 0.32 x 0.32 x 1.00 | 0.29 MB | 2,800 (est.) | approved | Procedural (owned geometry). Fluted white marble pedestal with stepped base and capital; good. |
| CNS-CRV-CLS-154 | Carved baroque console, ebonised wood, 154 cm | 1.54 x 0.59 x 0.95 | 0.74 MB | 4,800 (est.) | needs_review | Poly Haven CC0 scan/model. Poly Haven scan of a carved baroque console; real carving. Depth 589 mm as modelled (deeper than typical; flagged). |
| ARM-CRV-CLS-067 | Carved classic armchair, sage upholstery | 0.67 x 0.66 x 1.06 | 0.56 MB | 3,200 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven carved armchair; real upholstery and carving detail. |
| FTB-RND-CLS-106 | Round pedestal foyer table, mahogany, 106 cm | 1.06 x 1.06 x 0.76 | 0.56 MB | 2,600 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven pedestal table scaled to 106 cm; clean mahogany finish. |
| CLK-GRF-CLS-063 | Grandfather (longcase) clock, walnut, 219 cm | 0.63 x 0.43 x 2.19 | 0.93 MB | 6,500 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven longcase clock; detailed dial and hood. The glass now uses the library clear glass. |
| PND-CHD-CLS-075 | Eight-arm brass chandelier with pleated shades | 0.75 x 0.82 x 0.80 | 0.47 MB | 2,900 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven brass chandelier; reads well. The ivory shades are baked into the source's frame texture, so they cannot be re-coloured separately (slots: metal, bulb). The bulbs use the library bulb material (the source bulbs had no textures). |
| PND-CRY-CLS-078 | Crystal candle chandelier, brass, 18 lights | 0.78 x 0.79 x 1.04 | 0.55 MB | 4,200 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven crystal chandelier with the library clear glass on the drops; reads well at room scale. Crystal dispersion is not simulated. |
| PND-HAL-CLS-045 | Hall lantern pendant, brass and clear glass, 45 cm | 0.45 x 0.45 x 1.25 | 0.42 MB | 1,650 (est.) | approved | Procedural (owned geometry). Brass hall lantern with clear glass and candle bulbs; good. |
| WSC-SHD-CLS-018 | Brass wall sconce with pleated linen shade | 0.18 x 0.33 x 0.29 | 0.95 MB | 520 (est.) | approved | Procedural (owned geometry). Pleated linen shade and brass backplate read well. |
| WSC-CND-CLS-038 | Two-arm candle wall sconce, aged brass | 0.40 x 0.22 x 0.39 | 0.36 MB | 680 (est.) | approved | Procedural (owned geometry). Two-arm candle sconce; clean. The arm is a simple bent rod rather than a cast scroll. |
| TLP-JAR-CLS-042 | Ceramic ginger-jar table lamp, linen drum shade, 70 cm | 0.42 x 0.42 x 0.71 | 0.94 MB | 980 (est.) | approved | Procedural (owned geometry). Glazed ginger-jar lamp with linen drum shade; convincing. |
| FLP-COL-CLS-046 | Fluted brass column floor lamp, marble base, 163 cm | 0.46 x 0.46 x 1.63 | 0.42 MB | 1,450 (est.) | approved | Procedural (owned geometry). Brass column floor lamp on a black marble disc; good. Fluting is fine and hard to see at thumbnail size. |
| MIR-ARC-CLS-090 | Arched brass wall mirror, bevelled, 90 x 150 | 0.90 x 0.03 x 1.50 | 0.35 MB | 1,500 (est.) | approved | Procedural (owned geometry). Slim arched brass frame; mirror reflects correctly. Bevel is too narrow to read. |
| MIR-RND-CLS-080 | Round mirror with moulded brass frame, 80 cm | 0.80 x 0.04 x 0.80 | 0.41 MB | 1,100 (est.) | approved | Procedural (owned geometry). Round moulded brass frame; correct, though the moulding profile is fairly flat. |
| MIR-FLR-CLS-080 | Moulded-frame leaner mirror, white, 80 x 190 | 0.80 x 0.27 x 1.89 | 0.28 MB | 1,700 (est.) | approved | Procedural (owned geometry). White moulded leaner mirror; good. |
| VAS-AMP-CRV-034 | Tall amphora floor vase, white glaze, 60 cm | 0.34 x 0.34 x 0.60 | 0.18 MB | 420 (est.) | approved | Procedural (owned geometry). Tall white glazed amphora; simple form, clean glaze. |
| VAS-CER-CRV-026 | Blue-and-white ceramic jar, 44 cm | 0.26 x 0.26 x 0.44 | 0.51 MB | 380 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven blue-and-white ceramic jar; real painted pattern. |
| CDL-BRS-CRV-030 | Pair of turned brass candlesticks, 30 / 24 cm | 0.23 x 0.09 x 0.52 | 0.41 MB | 320 (est.) | approved | Procedural (owned geometry). Pair of turned brass candlesticks with candles; good. |
| BWL-BRS-CRV-030 | Footed brass decorative bowl, 30 cm | 0.31 x 0.31 x 0.14 | 0.31 MB | 280 (est.) | approved | Procedural (owned geometry). Footed aged-brass bowl; the patina is blotchy, which suits an aged finish. |
| UMB-BRS-CRV-025 | Brass umbrella stand with reeded bands, 50 cm | 0.26 x 0.26 x 0.50 | 0.43 MB | 450 (est.) | approved | Procedural (owned geometry). Reeded brass umbrella stand; aged patina reads as real metal. |
| ART-FRM-CLS-066 | Townscape oil painting in carved gilt frame, 66 x 77 | 0.66 x 0.09 x 0.77 | 0.73 MB | 1,200 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven oil painting in a carved gilt frame; real frame detail. |
| CLK-MNT-CLS-034 | Walnut mantel clock, 34 cm | 0.34 x 0.13 x 0.16 | 0.63 MB | 450 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven walnut mantel clock; good. |
| RUG-RUN-CLS-250 | Classic bordered wool runner, ivory and navy, 80 x 250 | 0.80 x 2.50 x 0.01 | 0.30 MB | 1,600 (est.) | approved | Procedural (owned geometry). Bordered ivory and navy runner (owned design) with wool pile texture; good. |
| RUG-MED-CRV-200 | Round medallion wool rug, navy and ivory, 200 cm | 2.00 x 2.00 x 0.01 | 0.32 MB | 3,400 (est.) | approved | Procedural (owned geometry). Round navy medallion rug (owned design); good. |
| RUG-COI-STR-090 | Natural coir door mat, 60 x 90 | 0.60 x 0.90 x 0.02 | 0.95 MB | 140 (est.) | approved | Procedural (owned geometry). Coir mat with a bound edge; reads correctly. |
| DOR-PNL-CLS-090 | Six-panel interior door set with architrave, 90 x 220 | 1.13 x 0.21 x 2.32 | 0.58 MB | 2,600 (est.) | approved | Procedural (owned geometry). Six-panel white door with moulded architrave and brass lever; clean. The architrave corner fault is fixed. |
| DOR-DBL-CLS-180 | Solid walnut double entrance door set, 180 x 280 | 2.24 x 0.32 x 3.03 | 0.91 MB | 18,500 (est.) | approved | Procedural (owned geometry). Walnut double entrance door with raised panels, brass pulls, architrave, cornice and marble threshold; convincing. |
| WPN-BOI-CLS-120 | Boiserie wall panelling bay with dado rail, 120 x 260 | 1.20 x 0.05 x 2.60 | 0.28 MB | 780 (est.) | approved | Procedural (owned geometry). Boiserie bay with dado rail and moulded panels; good as an architectural element. |
| CRN-COV-CLS-240 | Classic cove cornice, 120 x 150 mm, 2.4 m length | 2.40 x 0.12 x 0.14 | 0.26 MB | 140 (est.) | approved | Procedural (owned geometry). Cove cornice profile, plain paint; correct for an architectural run. |
| SKR-TOR-CLS-240 | Classic torus skirting, 150 mm, 2.4 m length | 2.40 x 0.02 x 0.15 | 0.26 MB | 95 (est.) | approved | Procedural (owned geometry). Torus skirting profile; correct for an architectural run. |
