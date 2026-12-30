# Batch 30: Modern new designs (32 builders) (40 items)

![thumbnails](thumbnails_batch30.jpg)

## Result

* Status: **39 approved, 1 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 4, dining 17, entrance 10, home_office 15, living 25, master_bedroom 21.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 77,610 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

## About this batch

32 new modern builders in `tools/procedural/modern_b30.py` (cantilever and plywood-shell chairs,
stools, halo and tube wall lights, flush ceiling rings, ring chandelier, lantern, bowls, sculptures,
candle columns, clocks, trays, plinths, hooks, dressers, a steel vitrine, reeded cabinet, chest,
ottoman, tray table, bookcases, floating shelves, slat screen, channel headboard, floating dressing
table, backlit mirror). 8 of the 40 are second sizes or finishes of those builders.

## Fixes made before publishing

* BKC-GRD-MDR-080 crashed: the builder placed back panels in a third column that the 80 cm size does not have. Fixed and rebuilt.
* VNT-SLD-MDR-100 failed the normals check (11% of faces pointing inward at the bent-tube corners). The sled frame is now square bar. Rebuilt; passes.

## Photoreal shortfalls (plainly)

* **MIR-BKL-MDR-070**: the mirror renders as a flat pale sheet and the LED halo does not show. Marked needs_review. Mirrors in general look weak in the studio thumbnails; the mirror shader needs work across the library.
* **WSC-HLO / WSC-HLB**: the halo wall lights are shown switched off, so they read as plain discs.
* **CLG-SQR-MDR-045**: correct but reads as a plain stepped slab from the thumbnail angle.
* Cantilever chairs: the frame is modelled as round tube, which is correct, but the seat-to-frame join is simplified (no visible fixings).

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| DCH-CNT-MDR-050 | Cantilever dining chair, chrome tube, grey upholstery | modern | dining, home_office | 0.49 x 0.55 x 0.79 | 0.75 MB | 1,450 (est.) | approved | bauhaus, modern | New modern design; reads correctly in the studio thumbnail. |
| DCH-CNL-MDR-050 | Cantilever dining chair, black frame, black leather | modern | dining, home_office | 0.49 x 0.55 x 0.79 | 0.92 MB | 1,750 (est.) | approved | bauhaus, industrial, loft, modern, dark_academia | New modern design; reads correctly in the studio thumbnail. |
| DCH-PLY-MDR-050 | Moulded plywood shell chair, black legs | modern | dining, home_office | 0.48 x 0.49 x 0.80 | 0.61 MB | 1,150 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| DCH-PLW-MDR-050 | Moulded shell chair, white lacquer, chrome legs | modern | dining, home_office | 0.48 x 0.49 x 0.80 | 0.38 MB | 1,150 (est.) | approved | bauhaus, modern | New modern design; reads correctly in the studio thumbnail. |
| STL-TRI-MDR-036 | Three-leg steel stool, leather pad | modern | living, master_bedroom, home_office | 0.36 x 0.36 x 0.46 | 0.97 MB | 650 (est.) | approved | bauhaus, industrial, loft, modern, mid_century | New modern design; reads correctly in the studio thumbnail. |
| STL-ARC-MDR-042 | Arched block stool, black oak | modern | living, master_bedroom, entrance | 0.42 x 0.32 x 0.45 | 0.21 MB | 980 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| POF-BLK-MDR-110 | Tailored ottoman on a recessed plinth, grey | modern | living, master_bedroom | 1.11 x 0.61 x 0.43 | 0.84 MB | 2,400 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| WSC-HLO-MDR-030 | Halo disc wall light, matt black | modern | living, master_bedroom, entrance | 0.30 x 0.06 x 0.30 | 0.38 MB | 690 (est.) | approved | modern | Shape correct; the thumbnail shows the lamp off, so the wall halo it is designed for does not show. |
| WSC-HLB-MDR-022 | Small halo wall light, brushed brass | modern | master_bedroom, entrance, bathroom | 0.22 x 0.05 x 0.22 | 0.32 MB | 520 (est.) | approved | modern_luxury, modern | Shape correct; the thumbnail shows the lamp off, so the wall halo it is designed for does not show. |
| WSC-TUB-MDR-060 | Linear opal tube wall light, chrome | modern | bathroom, master_bedroom, living | 0.60 x 0.09 x 0.08 | 0.13 MB | 780 (est.) | approved | futuristic, modern | New modern design; reads correctly in the studio thumbnail. |
| CLG-RNG-MDR-060 | Slim ring ceiling light, white | modern | living, master_bedroom, home_office | 0.60 x 0.60 x 0.06 | 0.42 MB | 1,150 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| CLG-RNG-MDR-090 | Large ring ceiling light, black | modern | living, dining, dining | 0.90 x 0.90 x 0.06 | 0.42 MB | 1,650 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| CLG-SQR-MDR-045 | Square flush ceiling light, white | modern | home_office, entrance, master_bedroom | 0.45 x 0.45 x 0.08 | 0.30 MB | 750 (est.) | approved | modern | Correct but very plain from this angle: reads as a stepped white slab. |
| PND-RNG-MDR-080 | Two-ring LED chandelier, brushed brass | modern | dining, living | 0.80 x 0.80 x 0.90 | 0.46 MB | 3,400 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| LNT-CUB-MDR-026 | Cube lantern, black steel and glass | modern | living, entrance, dining | 0.26 x 0.26 x 0.47 | 0.40 MB | 420 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| BWL-LOW-MDR-046 | Wide low stone bowl, black marble | modern | living, dining, entrance | 0.46 x 0.46 x 0.11 | 0.36 MB | 890 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| BWL-FTD-MDR-032 | Footed steel bowl, polished stainless | modern | dining, living | 0.32 x 0.32 x 0.15 | 0.69 MB | 380 (est.) | approved | bauhaus, industrial, modern | New modern design; reads correctly in the studio thumbnail. |
| SCU-RNG-MDR-040 | Ring on block sculpture, black steel and white marble | modern | living, home_office, entrance | 0.30 x 0.12 x 0.40 | 0.50 MB | 650 (est.) | approved | brutalist, modern | New modern design; reads correctly in the studio thumbnail. |
| SCU-ARC-MDR-040 | Interlocking arcs sculpture, brass | modern | living, home_office | 0.40 x 0.40 x 0.18 | 0.58 MB | 590 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| CDL-COL-MDR-031 | Three column candle holders, black steel | modern | living, dining, dining | 0.31 x 0.12 x 0.31 | 0.47 MB | 360 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| CLK-BAR-MDR-040 | Minimal bar-index wall clock, white and black | modern | living, home_office, dining | 0.40 x 0.03 x 0.40 | 0.69 MB | 290 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| CLK-BAR-MDR-060 | Large bar-index wall clock, black and brass | modern | living, dining | 0.60 x 0.03 x 0.60 | 0.57 MB | 480 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| TRY-RIM-MDR-050 | Rectangular tray, black steel and marble | modern | living, dining | 0.50 x 0.32 x 0.04 | 0.45 MB | 420 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| HKR-DOT-MDR-060 | Five round wall knobs, matt black | modern | entrance, master_bedroom, bathroom | 0.54 x 0.06 x 0.04 | 0.48 MB | 260 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| PED-CUB-MDR-040 | Display plinth, white with black marble top | modern | living, entrance | 0.41 x 0.41 x 0.90 | 0.55 MB | 1,350 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| DRS-GRV-MDR-140 | Six-drawer dresser, routed finger grooves, white | modern | master_bedroom | 1.40 x 0.48 x 0.82 | 0.49 MB | 4,300 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| DRS-GRV-MDR-180 | Nine-drawer wide dresser, walnut | modern | master_bedroom | 1.80 x 0.48 x 0.82 | 0.53 MB | 5,900 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| DRS-TLL-MDR-080 | Tall five-drawer chest, charcoal | modern | master_bedroom | 0.80 x 0.46 x 1.25 | 0.54 MB | 3,900 (est.) | approved | modern, mid_century | New modern design; reads correctly in the studio thumbnail. |
| CAB-VTR-MDR-090 | Steel and glass vitrine, black | modern | living, dining | 0.90 x 0.40 x 1.80 | 0.63 MB | 6,400 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| CAB-REE-MDR-100 | Reeded two-door cabinet, black | modern | living, dining, master_bedroom | 1.00 x 0.46 x 1.10 | 0.62 MB | 4,600 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| CHT-FLS-MDR-120 | Flush lacquered blanket chest, greige | modern | master_bedroom | 1.20 x 0.45 x 0.46 | 0.26 MB | 2,600 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| STB-TRX-MDR-060 | X-stand tray table, brass tray, black frame | modern | living, master_bedroom | 0.60 x 0.60 x 0.53 | 0.55 MB | 1,350 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| BKC-GRD-MDR-120 | Steel grid bookcase, black and walnut | modern | living, home_office | 1.20 x 0.35 x 2.01 | 0.72 MB | 4,200 (est.) | approved | dark_academia, mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| BKC-GRD-MDR-080 | Narrow steel grid bookcase, black and smoked oak | modern | home_office, master_bedroom | 0.80 x 0.35 x 2.01 | 0.59 MB | 2,900 (est.) | approved | loft, industrial, modern | New design; rebuilt after a builder fix (back panels for two-column size). |
| BKC-STG-MDR-160 | Staggered bookcase, white lacquer and oak | modern | living, home_office | 1.60 x 0.32 x 1.80 | 0.55 MB | 4,400 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SHF-FLT-MDR-120 | Set of three floating shelves, walnut | modern | living, home_office, master_bedroom | 1.20 x 0.24 x 0.69 | 0.30 MB | 950 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| SCR-SLT-MDR-150 | Three-panel slatted screen, black steel and walnut | modern | living, master_bedroom, home_office | 1.50 x 0.30 x 1.80 | 0.72 MB | 3,600 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| HBD-CHN-MDR-190 | Channel-tufted wall headboard, grey and walnut | modern | master_bedroom | 1.90 x 0.08 x 1.20 | 0.92 MB | 3,900 (est.) | approved | hotel_luxe, mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| VNT-SLD-MDR-100 | Sled-leg dressing table, white and black steel | modern | master_bedroom | 1.00 x 0.42 x 0.76 | 0.56 MB | 2,400 (est.) | approved | modern | New design; sled frame changed from bent tube to square bar after a normals failure. |
| MIR-BKL-MDR-070 | Backlit frameless mirror, rounded rectangle | modern | bathroom, master_bedroom, entrance | 0.70 x 0.04 x 1.00 | 0.28 MB | 1,650 (est.) | needs_review | modern | Mirror glass renders as a flat pale sheet in the studio thumbnail (same mirror-shader issue as MIR-RND-MDR-080); the LED halo is not visible. |
