# Batch 53: Batch 53: futuristic E (40 items)

![thumbnails](thumbnails_batch53.jpg)

## Result

* Status: **40 approved, 0 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 3, children_bedroom 7, dining 10, entrance 9, home_office 6, living 23, majlis 12, master_bedroom 18.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 207,540 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

# Batch 53 review notes (futuristic E)

- 40 items built. 38 passed QA on the first build; DTB-CPD x2 failed `normals_consistent`.
- DTB-CPD x2 (offset-pedestal dining table): the 10 mm bevel on the swept pedestal profile self-intersected at the concave corner where the floor plate meets the sweep, flipping 48 faces. Bevel reduced to 4 mm (inverted faces 0 in smoke test). The pedestal was also extruded from y = 0 rather than centred under the top; now centred. Rebuilt.
- PND-HTR x2 (tilted-halo chandelier): the hub was placed at the top of the rings' bounding sphere, about 25 cm above the real tops of the tilted rings, and the three hanger wires stopped short, so the rings floated unsupported. The hub now sits 12 cm above the highest ring and one wire runs to the top point of each ring. Canopy reduced to 130 mm. Rebuilt.
- NST-ORB x2: sphere nightstand; a statement piece. Approved.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| SOF-CSH-FUT-260 | Corner shell sofa, gloss white and white leather | modern | living, majlis | 2.60 x 1.80 x 0.72 | 0.83 MB | 21,500 (est.) | approved | monochrome, loft, futuristic, industrial, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SOF-CSH-FUT-300 | Large corner shell sofa, black and grey | modern | living, majlis | 3.00 x 1.80 x 0.72 | 0.42 MB | 24,800 (est.) | approved | monochrome, modern, futuristic, gothic, art_deco | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| ARM-HOP-FUT-105 | Hoop lounge chair, chrome and white | modern | living, master_bedroom | 1.09 x 0.72 x 1.18 | 0.72 MB | 6,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| ARM-HOP-FUT-095 | Compact hoop lounge chair, black | modern | living, master_bedroom, home_office | 0.99 x 0.67 x 1.07 | 0.89 MB | 6,200 (est.) | approved | monochrome, modern, futuristic, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| POF-RST-FUT-055 | Stacked rings pouf, white | modern | living, master_bedroom, children_bedroom | 0.55 x 0.55 x 0.42 | 0.83 MB | 1,300 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| POF-RST-FUT-045 | Small stacked rings pouf, grey | modern | living, children_bedroom, master_bedroom | 0.45 x 0.45 x 0.40 | 0.34 MB | 1,100 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CTB-GBX-FUT-100 | Clear glass box coffee table with LED | modern | living | 1.00 x 0.60 x 0.36 | 0.12 MB | 4,200 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CTB-GBX-FUT-120 | Long glass box coffee table, black tray | modern | living, majlis | 1.20 x 0.65 x 0.36 | 0.23 MB | 4,900 (est.) | approved | futuristic, modern, monochrome | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| STB-MRD-FUT-042 | Mirror chrome drum side table | modern | living, master_bedroom | 0.42 x 0.42 x 0.48 | 0.19 MB | 1,600 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| STB-MRD-FUT-034 | Small mirror drum side table, black top | modern | living, master_bedroom, entrance | 0.34 x 0.34 x 0.52 | 0.19 MB | 1,350 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CNS-HRG-FUT-120 | Half-ring gloss console | modern | entrance, living | 1.20 x 0.40 x 0.82 | 0.24 MB | 2,600 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SBD-MRF-FUT-180 | Mirror chrome front sideboard | modern | dining, living | 1.80 x 0.46 x 0.74 | 0.34 MB | 7,800 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SBD-MRF-FUT-220 | Long mirror front sideboard, black | modern | dining, living, majlis | 2.20 x 0.46 x 0.74 | 0.35 MB | 9,200 (est.) | approved | monochrome, modern, futuristic, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DTB-CPD-FUT-180 | Offset pedestal gloss dining table | modern | dining | 1.80 x 0.95 x 0.75 | 0.11 MB | 9,800 (est.) | approved | futuristic, monochrome, modern | First build failed QA (normals): the 10 mm bevel on the sculpted pedestal self-intersected at the concave corner. Bevel cut to 4 mm and the pedestal centred under the top (it had been extruded from y=0); rebuilt. |
| DTB-CPD-FUT-220 | Long offset pedestal dining table, black | modern | dining | 2.20 x 1.00 x 0.75 | 0.11 MB | 11,800 (est.) | approved | monochrome, modern, futuristic | First build failed QA (normals): the 10 mm bevel on the sculpted pedestal self-intersected at the concave corner. Bevel cut to 4 mm and the pedestal centred under the top (it had been extruded from y=0); rebuilt. |
| DCH-RGB-FUT-048 | Ring back dining chair, chrome and white | modern | dining, home_office | 0.48 x 0.52 x 0.83 | 0.68 MB | 1,450 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DCH-RGB-FUT-049 | Ring back dining chair, black and grey | modern | dining | 0.48 x 0.52 x 0.83 | 0.74 MB | 1,450 (est.) | approved | modern, monochrome, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| TRL-CPS-FUT-070 | Capsule serving trolley | modern | dining, majlis, living | 0.71 x 0.40 x 0.82 | 0.33 MB | 2,100 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BED-WCN-FUT-180 | Wave canopy headboard bed, king | modern | master_bedroom | 1.95 x 2.14 x 1.59 | 0.57 MB | 16,800 (est.) | approved | futuristic, monochrome, industrial, loft, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BED-WCN-FUT-160 | Wave canopy bed, queen, black | modern | master_bedroom | 1.75 x 2.14 x 1.59 | 0.60 MB | 15,200 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| NST-ORB-FUT-046 | Orb bedside table, gloss white | modern | master_bedroom, children_bedroom | 0.46 x 0.46 x 0.50 | 0.35 MB | 1,900 (est.) | approved | futuristic, monochrome, modern | Sphere nightstand with a drawer slot on a chrome ring; reads as a statement piece rather than a conventional nightstand. Approved. |
| NST-ORB-FUT-040 | Small orb bedside table, black | modern | master_bedroom | 0.40 x 0.40 x 0.46 | 0.35 MB | 1,700 (est.) | approved | monochrome, futuristic, modern | Sphere nightstand with a drawer slot on a chrome ring; reads as a statement piece rather than a conventional nightstand. Approved. |
| MIR-FCP-FUT-180 | Floor capsule mirror with LED halo | modern | master_bedroom, entrance | 0.70 x 0.50 x 1.79 | 0.19 MB | 3,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BKC-WVS-FUT-120 | Wave shelf gloss bookcase | modern | home_office, living | 1.20 x 0.34 x 1.80 | 0.25 MB | 4,600 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BKC-WVS-FUT-090 | Narrow wave shelf bookcase, black | modern | home_office, children_bedroom, master_bedroom | 0.90 x 0.34 x 1.60 | 0.23 MB | 3,800 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DSK-RLG-FUT-140 | Hoop leg gloss desk | modern | home_office, master_bedroom | 1.40 x 0.70 x 0.75 | 0.24 MB | 3,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DSK-RLG-FUT-120 | Compact hoop leg desk, black | modern | home_office, master_bedroom, children_bedroom | 1.20 x 0.60 x 0.75 | 0.24 MB | 2,900 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| PND-HTR-FUT-080 | Tilted halo rings chandelier | modern | living, dining, entrance, majlis | 0.82 x 0.77 x 1.25 | 0.47 MB | 5,600 (est.) | approved | futuristic, monochrome, modern | First build: the hub sat about 25 cm above the tilted rings and the hanger wires ended short, so the rings floated. Hub moved to just above the rings with one wire to the highest point of each ring; rebuilt. |
| PND-HTR-FUT-120 | Large tilted halo chandelier | modern | living, majlis, entrance | 1.22 x 1.15 x 1.40 | 0.58 MB | 7,900 (est.) | approved | modern, monochrome, futuristic | First build: the hub sat about 25 cm above the tilted rings and the hanger wires ended short, so the rings floated. Hub moved to just above the rings with one wire to the highest point of each ring; rebuilt. |
| PND-CPC-FUT-035 | Capsule cluster pendant, three lights | modern | dining, master_bedroom, entrance | 0.35 x 0.27 x 1.30 | 0.27 MB | 2,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| FLP-ORC-FUT-140 | Orb column floor lamp | modern | living, master_bedroom, entrance | 0.34 x 0.34 x 1.40 | 0.17 MB | 1,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| FLP-ORC-FUT-170 | Tall orb column floor lamp, black | modern | living, majlis | 0.34 x 0.34 x 1.70 | 0.29 MB | 2,200 (est.) | approved | modern, monochrome, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| TLP-CPG-FUT-036 | Capsule glow table lamp | modern | master_bedroom, living, children_bedroom | 0.20 x 0.20 x 0.36 | 0.17 MB | 690 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BSN-PDC-FUT-045 | Cone pedestal gloss basin | modern | bathroom | 0.45 x 0.45 x 0.88 | 0.13 MB | 3,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BSN-PDC-FUT-040 | Small cone pedestal basin, black | modern | bathroom | 0.40 x 0.40 x 0.86 | 0.12 MB | 3,600 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| MRC-CPL-FUT-080 | LED halo mirror cabinet | modern | bathroom | 0.82 x 0.14 x 0.72 | 0.12 MB | 2,800 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DEC-MBK-FUT-026 | Capsule mabkhara, gloss white and chrome | modern | majlis, entrance, living | 0.12 x 0.12 x 0.26 | 0.24 MB | 450 (est.) | approved | futuristic, monochrome | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DEC-MBK-FUT-032 | Tall capsule mabkhara, black | modern | majlis, entrance | 0.12 x 0.12 x 0.32 | 0.24 MB | 520 (est.) | approved | monochrome, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CDL-LOR-FUT-020 | LED orb candles, set of three | modern | living, majlis, master_bedroom, dining | 0.36 x 0.22 x 0.18 | 0.27 MB | 380 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CUS-PDH-FUT-065 | Majlis floor pod with gloss handle | modern | majlis, living, children_bedroom | 0.65 x 0.65 x 0.43 | 0.73 MB | 950 (est.) | approved | monochrome, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
