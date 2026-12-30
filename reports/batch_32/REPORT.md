# Batch 32: Modern core furniture and sofas (40 items)

![thumbnails](thumbnails_batch32.jpg)

## Result

* Status: **38 approved, 2 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: dining 7, entrance 2, home_office 14, living 26, majlis 1, master_bedroom 20.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 210,790 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

## About this batch

The modern core pieces: 26 new builders in `tools/procedural/modern_b32.py` (three beds, four dining
tables, three sideboards, three TV units, two wardrobes, two consoles, two desks, two bedside tables,
four floor lamps and a task chair) and 14 new sofa and armchair recipes on the library's sofa kit
(same kit as earlier sofas, new arm, back, base and cushion combinations).

## Photoreal shortfalls (plainly)

* **SOF-PAD-MDR-240 / ARM-PAD-MDR-080**: the X-frame base splays beyond the body at floor level and looks awkward. Marked needs_review.
* Sofas and armchairs use the library's tailored-upholstery method (crisp boxes with welts); no wrinkles or seat sag, so they read cleaner than real upholstery.
* Bed duvets are shaped covers, not cloth-simulated; the folds are simplified.
* Sofa-kit recipes share parts with each other, so the sofas look related (same cushion and welt style across shapes).

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| SOF-CHN-MDR-240 | Channel-back sofa on a plinth, grey | modern | living | 2.40 x 0.95 x 0.78 | 0.89 MB | 7,600 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SOF-SLP-MDR-220 | Sloped-arm sofa on steel sled legs | modern | living | 2.20 x 0.93 x 0.80 | 0.91 MB | 6,900 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SOF-LOW-MDR-260 | Low block-arm sofa, bench seat, boucle | modern | living | 2.60 x 1.01 x 0.68 | 0.87 MB | 8,400 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SOF-ARL-MDR-200 | Armless sofa on square legs, charcoal | modern | living, home_office, master_bedroom | 2.01 x 0.91 x 0.78 | 0.96 MB | 5,400 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SOF-RND-MDR-230 | Round-arm sofa on block feet, stone | modern | living | 2.30 x 0.96 x 0.76 | 0.98 MB | 7,200 (est.) | approved | modern, brutalist | New modern design; reads correctly in the studio thumbnail. |
| SOF-PAD-MDR-240 | Pad-arm sofa on X-frame legs, grey velvet | modern | living | 2.48 x 0.93 x 0.80 | 0.78 MB | 7,900 (est.) | needs_review | modern_luxury, modern | The X-frame base splays out beyond the body at floor level and reads awkward; the base proportions need rework. |
| SOF-TRK-MDR-300 | Large track-arm sofa, contrast welts, metal legs | modern | living, majlis | 3.00 x 0.99 x 0.80 | 0.49 MB | 9,600 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SOF-SHL-MDR-220 | Shelter-arm sofa on a plinth, black leather | modern | living, home_office | 2.20 x 0.93 x 0.76 | 0.89 MB | 11,500 (est.) | approved | modern, dark_academia | New modern design; reads correctly in the studio thumbnail. |
| ARM-TRK-MDR-082 | Track-arm armchair on metal legs, grey | modern | living, master_bedroom, home_office | 0.82 x 0.89 x 0.80 | 0.99 MB | 3,200 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| ARM-SLP-MDR-085 | Sloped-arm armchair on sled legs, charcoal | modern | living, master_bedroom, home_office | 0.85 x 0.89 x 0.80 | 0.90 MB | 3,400 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| ARM-BLK-MDR-090 | Block-arm armchair on a plinth, boucle | modern | living, master_bedroom, home_office | 0.90 x 0.89 x 0.70 | 0.89 MB | 3,900 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| ARM-RND-MDR-088 | Round-arm armchair on block feet, stone | modern | living, master_bedroom, home_office | 0.88 x 0.89 x 0.80 | 0.90 MB | 3,600 (est.) | approved | modern, brutalist | New modern design; reads correctly in the studio thumbnail. |
| ARM-PAD-MDR-080 | Pad-arm armchair on X-frame legs, velvet | modern | living, master_bedroom, home_office | 0.88 x 0.89 x 0.80 | 0.65 MB | 3,500 (est.) | needs_review | modern_luxury, modern | The X-frame base splays out beyond the body at floor level and reads awkward; the base proportions need rework. |
| ARM-SHL-MDR-084 | Shelter-arm armchair, black leather | modern | living, master_bedroom, home_office | 0.84 x 0.89 x 0.76 | 0.91 MB | 4,900 (est.) | approved | modern, dark_academia | New modern design; reads correctly in the studio thumbnail. |
| BED-PNL-MDR-180 | Low platform bed, walnut frame, upholstered panel | modern | master_bedroom | 2.16 x 2.29 x 1.18 | 0.67 MB | 8,900 (est.) | approved | hotel_luxe, modern, mid_century | New modern bed; the duvet is a simple shaped cover, its folds are not cloth-simulated. |
| BED-HLO-MDR-180 | Rounded-top upholstered bed with metal outline | modern | master_bedroom | 2.16 x 2.29 x 1.27 | 0.77 MB | 9,800 (est.) | approved | hotel_luxe, modern | New modern bed; the duvet is a simple shaped cover, its folds are not cloth-simulated. |
| BED-STL-MDR-160 | Black steel frame bed with cushion headboard | modern | master_bedroom | 1.96 x 2.30 x 1.25 | 0.66 MB | 6,400 (est.) | approved | loft, modern, industrial | New modern bed; the duvet is a simple shaped cover, its folds are not cloth-simulated. |
| DTB-CRS-MDR-110 | Round dining table on a cross slab base | modern | dining | 1.10 x 1.10 x 0.75 | 0.41 MB | 5,400 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| DTB-STL-MDR-200 | Dining table on a slim black steel frame | modern | dining | 2.00 x 0.95 x 0.75 | 0.50 MB | 5,200 (est.) | approved | loft, industrial, modern | New modern design; reads correctly in the studio thumbnail. |
| DTB-OVP-MDR-220 | Racetrack dining table on two pedestals | modern | dining | 2.20 x 1.05 x 0.75 | 0.62 MB | 9,400 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| DTB-TRV-MDR-220 | Dining table on V steel trestles | modern | dining | 2.20 x 0.95 x 0.75 | 0.49 MB | 8,200 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SBD-FLS-MDR-220 | Long low sideboard, routed doors, steel base | modern | dining, living | 2.20 x 0.45 x 0.70 | 0.55 MB | 6,200 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| SBD-TMB-MDR-180 | Tambour sideboard, black reeds | modern | dining, living | 1.80 x 0.46 x 0.76 | 0.69 MB | 7,400 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| SBD-BAY-MDR-180 | Sideboard with a lined open bay, white and terracotta | modern | dining, living | 1.80 x 0.46 x 0.72 | 0.82 MB | 5,600 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| TVU-FLT-MDR-240 | Wall-hung TV unit with flaps, white | modern | living, master_bedroom | 2.40 x 0.42 x 0.36 | 0.27 MB | 4,200 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| TVU-STN-MDR-220 | TV unit with a stone top, charcoal drawers | modern | living | 2.20 x 0.46 x 0.48 | 0.39 MB | 6,100 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| TVU-FRM-MDR-200 | Steel frame TV unit with a walnut box | modern | living, home_office | 2.00 x 0.42 x 0.55 | 0.62 MB | 3,900 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| WRD-FRM-MDR-160 | Two-door wardrobe with thin frame doors, greige | modern | master_bedroom | 1.60 x 0.63 x 2.40 | 0.53 MB | 6,800 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| WRD-OPN-MDR-200 | Wardrobe with open hanging section, white and walnut | modern | master_bedroom | 2.00 x 0.63 x 2.30 | 0.86 MB | 7,900 (est.) | approved | modern, mid_century | New modern design; reads correctly in the studio thumbnail. |
| CNS-CNT-MDR-130 | Cantilever console, black and walnut | modern | entrance, living | 1.30 x 0.36 x 0.80 | 0.50 MB | 2,900 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| CNS-FRS-MDR-140 | Steel frame console, glass top, walnut shelf | modern | entrance, living | 1.40 x 0.38 x 0.82 | 0.60 MB | 2,600 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| DSK-FLT-MDR-140 | Slab-end desk with a hung drawer, white | modern | home_office, master_bedroom | 1.40 x 0.65 x 0.75 | 0.57 MB | 2,900 (est.) | approved | modern, mid_century | New modern design; reads correctly in the studio thumbnail. |
| DSK-HRL-MDR-120 | Fine steel rod desk, walnut top | modern | home_office, master_bedroom | 1.20 x 0.60 x 0.78 | 0.58 MB | 2,200 (est.) | approved | dark_academia, mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| NST-CUB-MDR-045 | Cube bedside with drawer and niche, black | modern | master_bedroom | 0.45 x 0.41 x 0.50 | 0.21 MB | 1,350 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| NST-PED-MDR-044 | Round pedestal bedside, walnut and black | modern | master_bedroom | 0.44 x 0.44 x 0.52 | 0.66 MB | 1,450 (est.) | approved | mid_century, modern | New modern design; reads correctly in the studio thumbnail. |
| FLP-ARC-MDR-190 | Thin arc floor lamp on a marble block | modern | living | 1.82 x 0.32 x 1.81 | 0.55 MB | 2,400 (est.) | approved | brutalist, modern | New modern design; reads correctly in the studio thumbnail. |
| FLP-COL-MDR-160 | LED column floor lamp, black | modern | living, master_bedroom, home_office | 0.34 x 0.34 x 1.60 | 0.34 MB | 1,450 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| FLP-GLB-MDR-155 | Opal globe floor lamp on a marble base | modern | living, master_bedroom | 0.38 x 0.38 x 1.55 | 0.67 MB | 1,650 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| FLP-RDG-MDR-140 | Pivot-arm reading floor lamp, black | modern | living, home_office, master_bedroom | 0.28 x 0.68 x 1.54 | 0.36 MB | 890 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
| OCH-TSK-MDR-062 | Task chair, black and grey | modern | home_office | 0.63 x 0.60 x 0.95 | 0.95 MB | 2,600 (est.) | approved | modern | New modern design; reads correctly in the studio thumbnail. |
