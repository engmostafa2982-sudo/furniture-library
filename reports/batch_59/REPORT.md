# Batch 59: Batch 59: futuristic K (40 items)

![thumbnails](thumbnails_batch59.jpg)

## Result

* Status: **40 approved, 0 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 2, children_bedroom 13, dining 5, entrance 6, home_office 6, living 22, majlis 8, master_bedroom 20.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 176,540 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

# Batch 59 review notes (futuristic K)

- 40 items built; 38 passed QA first time.
- POF-PRG x2 (puffy ring pouf): a design error in the builder. With Dm 0.60 and H 0.40 the torus tube radius (H/2 = 0.20 m) was larger than the ring radius (0.10 m), so the ring self-intersected, and the centre disc radius (R - 2r + 0.02) came out at -0.08 m, so the gloss slot vanished and the GLB did not match the .blend. Rebuilt as a lathed ring (inner radius 38% of R, 90 mm rounded section) around a gloss centre disc.
- TLP-PUF x2 and VAS-PUF-FUT-030: the `_puff` bevelled-box builder leaves faint facets in its crowned faces. Fabric hides them; opal glass and gloss ceramic show them. Rebuilt from a smooth superellipsoid. The puffy upholstered pieces (sofas, armchairs, beds, bath mat) keep `_puff`, since their fabric texture hides the facets.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| SOF-PUF-FUT-230 | Puffy inflated-look sofa, white boucle | modern | living, master_bedroom | 2.30 x 0.98 x 0.74 | 0.83 MB | 11,400 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| SOF-PUF-FUT-290 | Long puffy sofa, grey boucle | modern | living, majlis | 2.90 x 0.98 x 0.74 | 0.85 MB | 13,900 (est.) | approved | modern, monochrome, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| ARM-PUF-FUT-090 | Puffy inflated-look armchair | modern | living, master_bedroom, children_bedroom | 0.90 x 0.88 x 0.76 | 0.85 MB | 5,200 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| ARM-PUF-FUT-100 | Wide puffy armchair, charcoal leather | modern | living, home_office | 1.00 x 0.88 x 0.76 | 0.92 MB | 5,900 (est.) | approved | moody_modern, industrial, loft, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| POF-PRG-FUT-060 | Puffy ring pouf with gloss centre | modern | living, master_bedroom, children_bedroom, majlis | 0.60 x 0.60 x 0.40 | 0.84 MB | 1,300 (est.) | approved | futuristic, modern | First build failed QA: at these sizes the torus tube radius (0.20 m) was larger than its ring radius (0.10 m), so the ring cut through itself, and the centre disc radius came out negative, so the gloss slot was lost. Rebuilt as a lathed ring with a 90 mm rounded section around a gloss centre disc. |
| POF-PRG-FUT-075 | Large puffy ring pouf, grey and black | modern | living, majlis | 0.75 x 0.75 x 0.42 | 0.41 MB | 1,600 (est.) | approved | monochrome, modern, futuristic | First build failed QA: at these sizes the torus tube radius (0.20 m) was larger than its ring radius (0.10 m), so the ring cut through itself, and the centre disc radius came out negative, so the gloss slot was lost. Rebuilt as a lathed ring with a 90 mm rounded section around a gloss centre disc. |
| CTB-FLZ-FUT-110 | Folded Z plane coffee table | modern | living, home_office | 1.13 x 0.60 x 0.38 | 0.10 MB | 2,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| CTB-FLZ-FUT-090 | Small folded Z coffee table, black | modern | living, master_bedroom | 0.93 x 0.55 x 0.38 | 0.10 MB | 2,400 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| STB-FLC-FUT-045 | Folded C slip-under side table | modern | living, master_bedroom, home_office | 0.45 x 0.42 x 0.54 | 0.10 MB | 1,100 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| CNS-FLW-FUT-120 | Folded wall plane console | modern | entrance, living | 1.20 x 0.38 x 0.87 | 0.11 MB | 2,600 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| CNS-FLW-FUT-160 | Long folded wall console, black | modern | entrance, living, dining | 1.60 x 0.38 x 0.87 | 0.11 MB | 3,200 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| BKC-FZZ-FUT-100 | Folded zigzag gloss bookcase | modern | living, home_office, children_bedroom | 1.00 x 0.32 x 1.70 | 0.18 MB | 4,100 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| TVU-PUF-FUT-190 | Puffy front media unit | modern | living, master_bedroom | 1.90 x 0.44 x 0.47 | 0.86 MB | 5,800 (est.) | approved | futuristic, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| TVU-PUF-FUT-240 | Long puffy front media unit, black and grey | modern | living, majlis | 2.40 x 0.44 x 0.47 | 0.88 MB | 6,900 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| MJL-PUF-FUT-200 | Puffy majlis floor seating | modern | majlis | 2.00 x 0.81 x 0.66 | 0.92 MB | 7,400 (est.) | approved | futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| MJL-PUF-FUT-320 | Long puffy majlis seating, grey | modern | majlis | 3.20 x 0.81 x 0.66 | 0.95 MB | 11,200 (est.) | approved | monochrome, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| CTB-TPF-FUT-070 | Majlis tea table with puffy skirt | modern | majlis, living | 0.77 x 0.77 x 0.30 | 0.75 MB | 1,900 (est.) | approved | futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| DTB-FLV-FUT-180 | Folded V leg dining table | modern | dining | 1.80 x 0.90 x 0.76 | 0.13 MB | 8,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| DTB-FLV-FUT-220 | Long folded V leg dining table, black | modern | dining | 2.20 x 1.00 x 0.76 | 0.13 MB | 10,200 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| DCH-PUF-FUT-052 | Puffy seat dining chair on folded frame | modern | dining, home_office | 0.52 x 0.57 x 0.82 | 0.66 MB | 1,650 (est.) | approved | futuristic, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| DCH-PUF-FUT-053 | Puffy seat dining chair, grey and black | modern | dining | 0.52 x 0.57 x 0.82 | 0.84 MB | 1,650 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| BED-PUF-FUT-180 | Puffy inflated-look bed, king | modern | master_bedroom | 2.00 x 2.28 x 1.12 | 0.97 MB | 14,200 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| BED-PUF-FUT-160 | Puffy bed, queen, grey | modern | master_bedroom | 1.80 x 2.28 x 1.12 | 0.66 MB | 12,900 (est.) | approved | modern, monochrome, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| NST-FLD-FUT-046 | Folded spiral plane bedside table | modern | master_bedroom, children_bedroom | 0.48 x 0.38 x 0.52 | 0.10 MB | 1,200 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| NST-FLD-FUT-040 | Small folded bedside table, black | modern | master_bedroom | 0.42 x 0.34 x 0.48 | 0.10 MB | 1,050 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| WRD-PUF-FUT-180 | Puffy door wardrobe | modern | master_bedroom | 1.80 x 0.62 x 2.21 | 0.85 MB | 13,600 (est.) | approved | futuristic, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| KSF-PUF-FUT-100 | Children's puffy sofa | modern | children_bedroom | 1.00 x 0.55 x 0.54 | 0.67 MB | 2,400 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| KSF-PUF-FUT-080 | Children's puffy armchair-sofa, grey | modern | children_bedroom | 0.80 x 0.55 x 0.54 | 0.80 MB | 1,900 (est.) | approved | modern, futuristic, monochrome | Visual review: clean futuristic puffy/folded form, reads as intended. |
| KDS-FLD-FUT-100 | Children's folded plane desk with puffy pinboard | modern | children_bedroom | 1.02 x 0.55 x 0.97 | 0.61 MB | 2,600 (est.) | approved | futuristic, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| PND-PCL-FUT-070 | Puffy cushion opal pendant | modern | master_bedroom, living, children_bedroom | 0.70 x 0.70 x 1.10 | 0.74 MB | 2,200 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| PND-PCL-FUT-050 | Small puffy cushion pendant | modern | master_bedroom, children_bedroom, entrance | 0.50 x 0.50 x 1.10 | 0.84 MB | 1,700 (est.) | approved | modern, monochrome, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| TLP-PUF-FUT-036 | Puffy opal cube table lamp | modern | master_bedroom, children_bedroom, living | 0.33 x 0.33 x 0.36 | 0.33 MB | 720 (est.) | approved | futuristic, monochrome, modern | First build showed visible facets on the opal 'puffy cube' (the bevelled-box builder's crowned faces show through glass and gloss). Rebuilt as a smooth superellipsoid. |
| FLP-FLB-FUT-155 | Folded blade floor lamp | modern | living, master_bedroom, home_office | 0.45 x 0.33 x 1.57 | 0.12 MB | 1,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| WSC-FLV-FUT-030 | Folded V wall washer light | modern | master_bedroom, entrance, living, bathroom | 0.30 x 0.08 x 0.23 | 0.09 MB | 690 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| BMT-PUF-FUT-080 | Quilted square bath mat | modern | bathroom | 0.79 x 0.49 x 0.02 | 0.76 MB | 280 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| VAS-PUF-FUT-030 | Puffy cushion gloss vase | modern | living, master_bedroom, entrance | 0.21 x 0.12 x 0.30 | 0.32 MB | 480 (est.) | approved | futuristic, monochrome, modern | First build showed visible facets on the gloss surface (same cause as TLP-PUF). Rebuilt as a smooth superellipsoid. |
| MIR-PUF-FUT-090 | Puffy upholstered frame mirror | modern | master_bedroom, entrance, children_bedroom | 0.70 x 0.07 x 0.94 | 0.68 MB | 1,600 (est.) | approved | futuristic, modern | Visual review: clean futuristic puffy/folded form, reads as intended. |
| RUG-PTF-FUT-200 | Raised tuft dot rug | modern | living, master_bedroom, children_bedroom | 2.00 x 1.40 x 0.01 | 0.39 MB | 2,200 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| RUG-PTF-FUT-280 | Large raised tuft rug, charcoal | modern | living, majlis | 2.80 x 2.00 x 0.01 | 0.68 MB | 3,600 (est.) | approved | modern, futuristic | Visual review: clean futuristic puffy/folded form, reads as intended. |
| TLP-PUF-FUT-028 | Small puffy opal cube lamp, black base | modern | children_bedroom, master_bedroom | 0.25 x 0.25 x 0.28 | 0.44 MB | 620 (est.) | approved | modern, monochrome, futuristic | First build showed visible facets on the opal 'puffy cube' (the bevelled-box builder's crowned faces show through glass and gloss). Rebuilt as a smooth superellipsoid. |
