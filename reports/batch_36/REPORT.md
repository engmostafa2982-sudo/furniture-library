# Batch 36: Modern bedroom and decor (40 items)

![thumbnails](thumbnails_batch36.jpg)

## Result

* Status: **37 approved, 3 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 1, dining 5, entrance 8, home_office 6, living 16, master_bedroom 31.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 103,350 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

## About this batch

21 new builders in `tools/procedural/modern_b36.py` (beds, nightstands, a glass-door wardrobe,
dressing tables, bed-end benches, pendants, a glass-dome lamp, swing-arm wall lights, line arc
floor lamps, mirrors, wire and plaster art, sculptures, a book stack, tube lanterns) and 19 second
sizes or finishes of them.

## Fixes before publishing

* BED-CNP canopy beds (2) failed the orientation check as symmetric four-posters; redesigned as half-testers with the top frame over the head end only, then rebuilt and passed.
* ART-WIR wire art (2) failed the normals check where the wire crossed itself and turned sharply; redrawn as a smooth wave, rebuilt and passed.

## Photoreal shortfalls (plainly)

* MIR-ORG frameless organic mirrors (2): faceted outline and almost invisible glass edge. Marked needs_review.
* BKS-STK decor books: read as stone slabs, with no page block or spine. Marked needs_review.
* Bedding is the library's simple soft-box set: no cloth folds.

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| BED-PLN-MDR-180 | Floating platform bed, charcoal, 180 x 200 | modern | master_bedroom | 1.91 x 2.21 x 1.01 | 0.97 MB | 6,900 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| BED-PLN-MDR-160 | Floating platform bed, greige, 160 x 200 | modern | master_bedroom | 1.71 x 2.21 x 1.01 | 0.60 MB | 5,900 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| BED-PLN-MDR-200 | Floating platform bed, ivory boucle, king 200 x 200 | modern | master_bedroom | 2.11 x 2.21 x 1.11 | 0.61 MB | 8,200 (est.) | approved | futuristic, modern | New modern design; reads correctly in the studio thumbnail. |
| BED-CNP-MDR-180 | Steel canopy bed, black, 180 x 200 | modern | master_bedroom | 1.89 x 2.09 x 2.10 | 0.63 MB | 7,400 (est.) | approved | mid_century, modern | Redesigned as a half-tester (frame over the head end only) after the first build failed the orientation check; reads correctly. |
| BED-CNP-MDR-160 | Steel canopy bed, brass, 160 x 200 | modern | master_bedroom | 1.69 x 2.09 x 2.10 | 0.64 MB | 6,900 (est.) | approved | modern_luxury, hotel_luxe, modern | Redesigned as a half-tester (frame over the head end only) after the first build failed the orientation check; reads correctly. |
| BED-WNG-MDR-180 | Wing-headboard bed, slate velvet, 180 x 200 | modern | master_bedroom | 2.20 x 2.13 x 1.15 | 0.52 MB | 7,600 (est.) | approved | modern, hotel_luxe, modern_luxury | New modern design; reads correctly in the studio thumbnail. |
| BED-WNG-MDR-160 | Wing-headboard bed, oat boucle, 160 x 200 | modern | master_bedroom | 2.00 x 2.13 x 1.10 | 0.61 MB | 6,700 (est.) | approved | modern_luxury, hotel_luxe, modern | New modern design; reads correctly in the studio thumbnail. |
| NST-DRM-MDR-045 | Drum bedside table, black oak | modern | master_bedroom | 0.45 x 0.45 x 0.55 | 0.26 MB | 1,150 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| NST-DRM-MDR-040 | Small drum bedside table, white | modern | master_bedroom | 0.40 x 0.40 x 0.50 | 0.33 MB | 980 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| NSW-DRW-MDR-045 | Floating bedside drawer, walnut | modern | master_bedroom | 0.48 x 0.33 x 0.16 | 0.30 MB | 690 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| NSW-DRW-MDR-055 | Wide floating bedside drawer, black and marble | modern | master_bedroom | 0.58 x 0.36 x 0.16 | 0.36 MB | 950 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| NST-FRT-MDR-045 | Steel frame bedside table with tray top, black and walnut | modern | master_bedroom, living | 0.45 x 0.38 x 0.55 | 0.58 MB | 790 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| NST-FRT-MDR-040 | Steel frame bedside table, white | modern | master_bedroom | 0.40 x 0.35 x 0.52 | 0.29 MB | 690 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| WRD-GLS-MDR-120 | Smoked-glass wardrobe, two doors, black | modern | master_bedroom | 1.20 x 0.65 x 2.20 | 0.49 MB | 6,900 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| WRD-GLS-MDR-180 | Smoked-glass wardrobe, three doors, walnut inside | modern | master_bedroom | 1.80 x 0.65 x 2.20 | 0.54 MB | 9,800 (est.) | approved | hotel_luxe, modern | New modern design; reads correctly in the studio thumbnail. |
| DTM-RND-MDR-100 | Dressing table with round mirror, walnut and brass | modern | master_bedroom | 1.00 x 0.42 x 1.57 | 0.61 MB | 3,200 (est.) | approved | hotel_luxe, modern_luxury, mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| DTM-RND-MDR-090 | Dressing table with round mirror, white and black | modern | master_bedroom | 0.90 x 0.42 x 1.47 | 0.63 MB | 2,800 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| BEN-BED-MDR-140 | Channel-stitched bed-end bench, charcoal | modern | master_bedroom | 1.40 x 0.42 x 0.47 | 0.85 MB | 2,100 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| BEN-BED-MDR-160 | Bed-end bench, ivory boucle, 160 cm | modern | master_bedroom | 1.60 x 0.42 x 0.47 | 0.87 MB | 2,500 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| PND-STK-MDR-045 | Stacked-disc pendant, matt black | modern | dining, living | 0.45 x 0.45 x 1.09 | 0.40 MB | 1,250 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| PND-STK-MDR-060 | Large stacked-disc pendant, brass | modern | dining | 0.60 x 0.60 x 1.09 | 0.35 MB | 1,650 (est.) | approved | hotel_luxe, modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| TLP-DOM-MDR-026 | Glass dome table lamp, black base | modern | living, master_bedroom | 0.28 x 0.28 x 0.36 | 0.37 MB | 690 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| WLT-SWG-MDR-055 | Swing-arm disc wall light, black | modern | master_bedroom, living, home_office | 0.14 x 0.61 x 0.10 | 0.32 MB | 690 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| WLT-SWG-MDR-040 | Short swing-arm disc wall light, brass | modern | master_bedroom | 0.14 x 0.46 x 0.10 | 0.27 MB | 720 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| FLP-LAR-MDR-190 | Line arc LED floor lamp, black | modern | living | 1.26 x 0.30 x 1.76 | 0.31 MB | 1,650 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| FLP-LAR-MDR-170 | Shorter line arc floor lamp, white | modern | living, master_bedroom | 1.06 x 0.30 x 1.56 | 0.47 MB | 1,550 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| MIR-ORG-MDR-070 | Organic pebble wall mirror, frameless | modern | entrance, master_bedroom, bathroom | 0.70 x 0.02 x 1.00 | 0.21 MB | 980 (est.) | needs_review | organic_modern, modern | Frameless organic mirror: the outline is too coarsely sampled and reads as a faceted polygon, and with no frame or bevel the glass edge barely shows. |
| MIR-ORG-MDR-090 | Large organic pebble mirror | modern | entrance, living | 0.90 x 0.02 x 1.30 | 0.21 MB | 1,450 (est.) | needs_review | organic_modern, modern | Frameless organic mirror: the outline is too coarsely sampled and reads as a faceted polygon, and with no frame or bevel the glass edge barely shows. |
| MIR-RCT-MDR-060 | Full-length thin-frame mirror, black | modern | master_bedroom, entrance | 0.60 x 0.02 x 1.70 | 0.30 MB | 1,150 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| MIR-RCT-MDR-080 | Wide full-length mirror, brass | modern | master_bedroom, entrance | 0.80 x 0.02 x 1.80 | 0.24 MB | 1,450 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| ART-WIR-MDR-070 | Wire line drawing in a box frame | modern | living, master_bedroom, home_office | 0.70 x 0.05 x 0.90 | 0.61 MB | 890 (est.) | approved | modern | Wire line redrawn as a smooth wave after the first build failed the normals check; reads as bent wire. |
| ART-WIR-MDR-050 | Small wire line drawing, black frame | modern | master_bedroom, home_office | 0.50 x 0.05 x 0.65 | 0.48 MB | 650 (est.) | approved | modern_luxury, modern | Wire line redrawn as a smooth wave after the first build failed the normals check; reads as bent wire. |
| ART-PLS-MDR-080 | Raked plaster relief panel, white | modern | living, master_bedroom, dining | 0.80 x 0.04 x 1.00 | 0.49 MB | 1,350 (est.) | approved | minimalist, warm_minimalism, modern, scandinavian, modern_farmhouse | New modern design; reads correctly in the studio thumbnail. |
| ART-PLS-MDR-120 | Large raked plaster relief, greige | modern | living, dining | 1.20 x 0.04 x 0.90 | 0.45 MB | 1,850 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SCU-SPH-MDR-034 | Stacked spheres sculpture, travertine | modern | living, home_office, entrance | 0.16 x 0.16 x 0.34 | 0.56 MB | 690 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SCU-TWS-MDR-050 | Twisted column sculpture, black marble | modern | living, entrance | 0.22 x 0.22 x 0.50 | 0.78 MB | 890 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SCU-TWS-MDR-035 | Small twisted column, white | modern | living, master_bedroom, home_office | 0.16 x 0.16 x 0.35 | 0.61 MB | 590 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
| BKS-STK-MDR-024 | Styling book stack, grey and black covers | modern | living, home_office, master_bedroom | 0.25 x 0.19 x 0.12 | 0.26 MB | 260 (est.) | needs_review | modern | Decor book stack reads as stacked stone slabs: no page block, spine or cover edge is modelled. |
| LNT-TUB-MDR-018 | Glass tube hurricane lantern, black base | modern | living, dining, entrance | 0.21 x 0.21 x 0.45 | 0.42 MB | 350 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| LNT-TUB-MDR-024 | Tall glass tube lantern, brass base | modern | living, entrance | 0.27 x 0.27 x 0.60 | 0.36 MB | 450 (est.) | approved | modern_luxury, modern | New modern design; reads correctly in the studio thumbnail. |
