# Batch 09: Doors (40 door sets)

![thumbnails](thumbnails_batch09.png)

Sample door showroom, 7.0 x 4.0 m, with four door sets fitted into a 150 mm back wall (openings cut to each set's structural size; items appended unchanged from their .blend files; walls, floor and the corridor behind are scene props). Layout: `room_doors.json`.

![room](room_doors_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch09.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Two items failed the first run and were fixed before release:
  * Reeded-glass door (DOR-RED-STR-090): the reeded pane's end faces had zero-area triangles.
  * Fluted walnut door (DOR-FLT-STR-090): the same fault on the flutes, plus some inward-facing faces.
  * Cause: the shared extrude helper fans its end caps across points in a straight line. Both are now built as strips of quads (`_strip_prism` in `tools/procedural/doors.py`). The double pocket door with reeded glass was built after the fix and passed first time.
* Status: **39 approved, 1 needs review, 0 rejected**.
* Sections: architectural 40.
* Sources: all 40 procedural (owned geometry) from one new parametric builder, `tools/procedural/doors.py`.
  * Its settings are in each spec's `source.params`; defaults and slot rules are in `tools/procedural/door_cfg.py`.
  * It covers hinged, double, pocket, barn and pivot doors; rectangular, round, pointed and rounded heads; and flush, grooved, plank, fluted, panelled, glazed, reeded, louvred, cane, lattice, relief, chalkboard and porthole leaves.
* Designed in groups of modern 7, warm contemporary 7, modern classic 7, modern Arabic 8, bohemian 5, Scandinavian 4 and children's 2. Many sets are tagged for more than one style, so the viewer's style filters show more.
* New materials (5), all owned. The catalogue now has 70 materials.
  * Paints: sky blue, teal and terracotta.
  * Matt chalkboard paint.
  * Smooth matt black powder coat (MAT-PNT-BLK-001): used for the steel and aluminium doors instead of the shared black metal, which looks mottled close up.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`) for the door set with the hardware shown; no supplier quotes yet.

## How door sets are modelled (see `docs/CONVENTIONS.md`)

* One mesh per set: leaf or leaves, lining, architraves (none on concealed frames, front only on barn doors), hardware, and where used a glass, insert, track or threshold slot.
* The origin is the centre of the opening on the finished floor, and the wall's centre plane is y = 0. Place the set in a wall of the stated thickness (150 mm unless the spec says 200 or 250 mm).
* Each spec text gives the leaf size and the **structural opening** to leave in the wall.
* Leaves are drawn closed. Hinges, locks, pivots and seals follow the joiner's schedule and are not modelled. Pocket doors show the opening only, not the wall cavity.

## Installation notes (design intent)

* **Pivot and main entrance doors (DOR-PVT, DOR-ENT):** a 200 to 250 mm wall, floor pivots or security hinges and a multipoint lock from the supplier; the stone threshold is set level with the finished floor.
* **Barn doors:** fix the track into solid wall or a timber header, not plain gypsum board; leave clear wall beside the opening for the leaf to slide.
* **Pocket doors:** need a pocket cassette built into a stud wall at least as wide as the leaf.
* **Glass doors:** use toughened or laminated safety glass. **Children's doors:** fit finger guards on the hinge side.

## Photoreal shortfalls (stated plainly)

* **DOR-CAN-STR-090 cane-panel door (needs review):** from normal viewing distance the cane panels read as flat beige boards. The weave shows only close up, and real cane is see-through, which this is not. A cut-out (alpha) cane texture would fix it.
* Approved, with minor notes:
  * Oak grain on DOR-SHK-STR-090, DOR-ARC-CRV-090 and DOR-FRN-STR-140 is bolder than typical oak veneer.
  * The brass studs on the main entrance door are small and subtle at full-door distance.
  * Star reliefs and mashrabiya are CNC-cut patterns, crisper than hand carving or turned-spindle work.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| DOR-GRH-STR-090 | Flush door with horizontal V-grooves, charcoal, concealed frame, 90 x 240 | 0.95 x 0.18 x 2.43 | 0.45 MB | 3,400 (est.) | approved | Procedural (owned geometry). Charcoal matt lacquer and crisp horizontal V-grooves read as a real flush door; the concealed frame shows only a shadow line. Hinges are not modelled (leaf shown closed). |
| DOR-GRV-STR-090 | Flush door with vertical V-grooves, greige, concealed frame, 90 x 240 | 0.95 x 0.18 x 2.43 | 0.51 MB | 3,400 (est.) | approved | Procedural (owned geometry). Vertical grooves and greige satin finish read correctly. |
| DOR-PVT-STR-120 | Oversized pivot door, smoked oak, long black pull, 120 x 270 | 1.24 x 0.21 x 2.73 | 0.60 MB | 16,500 (est.) | approved | Procedural (owned geometry). Oversized smoked-oak leaf, black frame and long pull read as a pivot door. The pivot hardware itself is hidden, as in reality. |
| DOR-STL-STR-090 | Black steel-framed glass door, 8 panes, 90 x 240 | 0.99 x 0.18 x 2.45 | 0.45 MB | 7,800 (est.) | approved | Procedural (owned geometry). Slim black steel sections and clear panes read correctly; the new smooth matt powder-coat material avoids the mottled look of the shared black metal. |
| DOR-STL-STR-160 | Black steel-framed glass double doors, 160 x 240 | 1.69 x 0.18 x 2.45 | 0.52 MB | 13,900 (est.) | approved | Procedural (owned geometry). Pair of steel-framed glass leaves with matching bars; reads correctly. |
| DOR-PKT-STR-090 | Flush pocket sliding door, white, 90 x 240 | 1.09 x 0.18 x 2.50 | 0.46 MB | 3,900 (est.) | approved | Procedural (owned geometry). White flush pocket leaf with a recessed finger pull; the pocket (the cavity in the wall) is not modelled, only the opening. |
| DOR-RED-STR-090 | Reeded-glass door in a black aluminium frame, 90 x 240 | 0.95 x 0.18 x 2.43 | 0.54 MB | 5,600 (est.) | approved | Procedural (owned geometry). Reeded glass shows clear vertical flutes and distortion; black aluminium frame is smooth. The glass was rebuilt after the first QA run (zero-area faces). |
| DOR-SHK-STR-090 | Oak shaker door, one panel, 90 x 220 | 1.11 x 0.20 x 2.31 | 0.72 MB | 2,700 (est.) | approved | Procedural (owned geometry). Oak shaker leaf and architraves read correctly. The oak grain is bold at this scale, a little stronger than typical rift-sawn veneer. |
| DOR-FLT-STR-090 | Fluted walnut door, 90 x 240 | 1.11 x 0.20 x 2.51 | 0.89 MB | 4,600 (est.) | approved | Procedural (owned geometry). Fine walnut flutes catch the light well. The flutes were rebuilt after the first QA run (zero-area faces, some inward normals). |
| DOR-CHN-STR-100 | Smoked oak door with brass pull channel, 100 x 240 | 1.05 x 0.15 x 2.43 | 0.42 MB | 4,900 (est.) | approved | Procedural (owned geometry). Smoked oak leaf with a full-height brass channel pull reads correctly. |
| DOR-BRN-STR-100 | Oak plank barn door on a black steel track, 100 x 220 | 2.25 x 0.29 x 2.42 | 0.78 MB | 4,200 (est.) | approved | Procedural (owned geometry). Plank leaf, black flat-bar track, hangers and wheels read as a real barn door set. The track is shown at the length needed for the leaf to open fully. |
| DOR-FRN-STR-140 | Oak French doors, three panes each, 140 x 240 | 1.61 x 0.20 x 2.51 | 0.81 MB | 7,200 (est.) | approved | Procedural (owned geometry). Oak French doors with beaded panes read correctly; oak grain is slightly bold. |
| DOR-PKT-STR-160 | Double pocket doors with reeded glass, smoked oak, 160 x 240 | 1.81 x 0.18 x 2.51 | 0.64 MB | 9,800 (est.) | approved | Procedural (owned geometry). Double pocket leaves with reeded glass read correctly; the wall pockets are not modelled. |
| DOR-ARC-CRV-090 | Arched oak door with arched panel, 90 x 240 | 1.11 x 0.20 x 2.51 | 0.86 MB | 3,900 (est.) | approved | Procedural (owned geometry). Round-headed oak leaf, matching arched panel and arched architraves read correctly; grain slightly bold. |
| DOR-2PN-CLS-090 | Two-panel raised-moulded door, white, 90 x 220 | 1.17 x 0.23 x 2.36 | 0.60 MB | 2,900 (est.) | approved | Procedural (owned geometry). Raised and moulded panels, moulded architraves and cap read as a real classic door. |
| DOR-4PN-CLS-090 | Four-panel raised-moulded door, white, 90 x 220 | 1.17 x 0.23 x 2.36 | 0.63 MB | 3,100 (est.) | approved | Procedural (owned geometry). Four raised-moulded panels read correctly. |
| DOR-5PN-CLS-090 | Five-panel door, greige, 90 x 220 | 1.11 x 0.22 x 2.31 | 0.55 MB | 2,800 (est.) | approved | Procedural (owned geometry). Five flat panels in greige read correctly. |
| DOR-FRN-CLS-140 | Classic French doors with glazing bars and raised base panels, 140 x 240 | 1.67 x 0.23 x 2.56 | 0.92 MB | 8,400 (est.) | approved | Procedural (owned geometry). Glazing bars, raised base panels and moulded casings read correctly. |
| DOR-DBL-CLS-140 | Double interior raised-panel doors, white, 140 x 260 | 1.69 x 0.23 x 2.77 | 0.67 MB | 9,500 (est.) | approved | Procedural (owned geometry). Tall double raised-panel doors with cap read correctly. |
| DOR-ARP-CLS-090 | Door with arched-top raised panels, white, 90 x 240 | 1.17 x 0.23 x 2.56 | 0.85 MB | 3,400 (est.) | approved | Procedural (owned geometry). Arched-top raised panels read correctly. |
| DOR-BOI-CLS-100 | Tall boiserie-style door, greige, 100 x 260 | 1.29 x 0.23 x 2.77 | 0.58 MB | 3,900 (est.) | approved | Procedural (owned geometry). Tall boiserie-style door with moulded panels reads correctly. |
| DOR-MJL-CRV-180 | Arched majlis double doors with geometric star relief, walnut, 180 x 270 | 2.15 x 0.26 x 2.88 | 0.90 MB | 26,000 (est.) | approved | Procedural (owned geometry). Arched walnut majlis doors with star relief and ring pulls read correctly; the relief is CNC-style, crisper than hand carving. |
| DOR-GEO-STR-090 | Door with geometric star relief panel, oak and walnut, 90 x 240 | 1.17 x 0.21 x 2.54 | 0.57 MB | 5,400 (est.) | approved | Procedural (owned geometry). Geometric star relief in walnut on an oak leaf reads correctly. |
| DOR-MSH-STR-090 | Mashrabiya lattice door with opal glass, walnut, 90 x 240 | 1.17 x 0.22 x 2.54 | 0.60 MB | 6,200 (est.) | approved | Procedural (owned geometry). Mashrabiya lattice over opal glass reads correctly; the lattice is CNC-cut, not turned-spindle mashrabiya. |
| DOR-MSH-CRV-160 | Arched double mashrabiya doors, walnut, 160 x 260 | 1.91 x 0.21 x 2.76 | 0.66 MB | 16,500 (est.) | approved | Procedural (owned geometry). Arched double mashrabiya doors with wide arched architraves read correctly. |
| DOR-ENT-CRV-200 | Arched main entrance double door with brass studs, walnut, 200 x 290 | 2.35 x 0.31 x 3.10 | 0.89 MB | 38,000 (est.) | approved | Procedural (owned geometry). Arched walnut entrance doors, ring knockers, marble threshold read correctly. The brass studs are small and read subtly at full-door distance. |
| DOR-NJD-STR-090 | Najdi-inspired painted door with triangle relief, teal, 90 x 220 | 1.11 x 0.18 x 2.31 | 0.70 MB | 4,800 (est.) | approved | Procedural (owned geometry). Teal painted leaf with white triangle relief, inspired by Najdi doors, reads correctly; it is a modern interpretation, not a reproduction. |
| DOR-PNT-CRV-100 | Pointed-arch door with geometric relief, smoked oak, 100 x 250 | 1.29 x 0.22 x 2.66 | 0.82 MB | 6,900 (est.) | approved | Procedural (owned geometry). Pointed-arch leaf with brass lattice relief reads correctly. |
| DOR-PVT-STR-140 | Pivot entrance door with brass mashrabiya strip, 140 x 300 | 1.48 x 0.28 x 3.03 | 0.93 MB | 42,000 (est.) | approved | Procedural (owned geometry). 3 m pivot entrance door with brass mashrabiya strip, black frame and marble threshold reads correctly. |
| DOR-CAN-STR-090 | Cane-panel door, oak, 90 x 220 | 1.11 x 0.20 x 2.31 | 0.82 MB | 3,600 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The cane panels read as flat beige panels from normal viewing distance: the woven texture shows only close up, and real cane is see-through, which this is not. A cut-out (alpha) cane texture would fix it. |
| DOR-LVR-STR-080 | Louvred door, sage, 80 x 220 | 1.01 x 0.20 x 2.31 | 0.74 MB | 2,900 (est.) | approved | Procedural (owned geometry). Sage louvred leaf with angled slats reads correctly. |
| DOR-BRC-STR-100 | Ledged and braced plank barn door, oak, 100 x 220 | 2.25 x 0.29 x 2.42 | 0.79 MB | 4,500 (est.) | approved | Procedural (owned geometry). Ledged and braced plank leaf on a black track reads correctly. |
| DOR-TER-CRV-090 | Arched plank door with strap hinges, terracotta, 90 x 230 | 1.11 x 0.18 x 2.41 | 0.71 MB | 4,300 (est.) | approved | Procedural (owned geometry). Terracotta arched plank leaf with black strap hinges and ring pull reads correctly. |
| DOR-FRN-CRV-140 | Arched glazed double doors, teal, 140 x 250 | 1.61 x 0.21 x 2.61 | 0.84 MB | 8,900 (est.) | approved | Procedural (owned geometry). Teal arched glazed doors with glazing bars read correctly. |
| DOR-OAK-STR-080 | Light oak flush door, 80 x 220 | 1.01 x 0.20 x 2.31 | 0.69 MB | 2,300 (est.) | approved | Procedural (owned geometry). Light oak flush leaf with white lining reads correctly. |
| DOR-PLK-STR-090 | Vertical plank door, light oak, 90 x 220 | 1.11 x 0.20 x 2.31 | 0.73 MB | 2,900 (est.) | approved | Procedural (owned geometry). Vertical light-oak planks read correctly. |
| DOR-GLZ-STR-090 | White door with three frosted glass slots, 90 x 220 | 1.11 x 0.20 x 2.31 | 0.52 MB | 3,200 (est.) | approved | Procedural (owned geometry). White leaf with three frosted glass slots reads correctly. |
| DOR-SHK-STR-080 | White two-panel shaker door, 80 x 220 | 1.01 x 0.20 x 2.31 | 0.50 MB | 2,500 (est.) | approved | Procedural (owned geometry). White two-panel shaker leaf reads correctly. |
| DOR-KID-CRV-090 | Children's door with rounded top corners and porthole, sky blue, 90 x 220 | 1.11 x 0.20 x 2.31 | 0.77 MB | 3,100 (est.) | approved | Procedural (owned geometry). Sky-blue leaf with rounded top corners and brass-trimmed porthole reads correctly. |
| DOR-CHK-STR-090 | Children's door with chalkboard panel, blush, 90 x 220 | 1.11 x 0.20 x 2.31 | 0.88 MB | 2,900 (est.) | approved | Procedural (owned geometry). Blush leaf with a matt chalkboard panel reads correctly. |
