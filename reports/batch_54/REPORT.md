# Batch 54: Batch 54: futuristic F (40 items)

![thumbnails](thumbnails_batch54.jpg)

## Result

* Status: **39 approved, 1 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 3, children_bedroom 5, dining 10, entrance 9, home_office 9, living 21, majlis 10, master_bedroom 15.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 211,420 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

# Batch 54 review notes (futuristic F)

- 40 items built; 39 passed QA first time.
- WRD-RBG-FUT-160 failed `normals_consistent` (3.32%, 24/722 sampled faces). The 24 faces are the tiny corner faces of the bevelled carcass box from `pc.box`; every one points outward when checked against the centroid, so this is a false positive in the ray test (grazing rays from corner faces hit neighbouring corner faces). The same 24 faces appear in WRD-RBG-FUT-240, which passed only because it has more sampled faces (2.33%). Carcass bevel reduced from 10 mm to 6 mm, which does not trigger it; rebuilt. QA itself was not changed.
- Note for later: `pc.box` with bevels around 8-20 mm on large boxes triggers the same false positive; it is harmless geometry but can push small items over the 3% threshold.
- DTB-LNS-FUT-140: 1.40 m round table; range warning only. Approved.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| SOF-LNB-FUT-240 | Lens back sofa, white | modern | living, majlis | 2.40 x 0.93 x 0.74 | 0.90 MB | 12,900 (est.) | approved | loft, industrial, modern, monochrome, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SOF-LNB-FUT-300 | Long lens back sofa, grey boucle | modern | living, majlis | 3.00 x 0.93 x 0.74 | 0.32 MB | 15,400 (est.) | approved | modern, futuristic, monochrome | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| ARM-SPS-FUT-078 | Split shell swivel-look armchair | modern | living, master_bedroom, home_office | 0.78 x 0.80 x 0.82 | 0.74 MB | 5,200 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| ARM-SPS-FUT-084 | Wide split shell armchair, black | modern | living, home_office | 0.84 x 0.80 x 0.82 | 0.74 MB | 5,600 (est.) | approved | monochrome, futuristic, modern, art_deco | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CTB-SPL-FUT-120 | Split slab coffee table, two heights | modern | living, majlis | 1.20 x 0.65 x 0.34 | 0.31 MB | 3,900 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CTB-SPL-FUT-140 | Large split slab coffee table, black | modern | living, majlis | 1.40 x 0.75 x 0.34 | 0.31 MB | 4,500 (est.) | approved | monochrome, modern, futuristic, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| STB-LNG-FUT-045 | Lens top glass side table | modern | living, master_bedroom | 0.45 x 0.45 x 0.50 | 0.25 MB | 1,500 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| TVU-RBD-FUT-200 | Ribbed gloss media unit with LED plinth | modern | living, master_bedroom | 2.00 x 0.43 x 0.46 | 0.38 MB | 5,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| TVU-RBD-FUT-240 | Long ribbed media unit, black | modern | living, majlis | 2.40 x 0.43 x 0.46 | 0.39 MB | 6,800 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SCR-RNG-FUT-120 | Interlocking rings room divider | modern | living, majlis, entrance, home_office | 1.22 x 0.36 x 1.81 | 0.23 MB | 4,800 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SCR-RNG-FUT-160 | Wide rings room divider, black | modern | living, majlis, dining | 1.62 x 0.36 x 1.81 | 0.37 MB | 6,100 (est.) | approved | monochrome, modern, gothic, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| ART-LNM-FUT-090 | Convex chrome lens wall art | modern | living, entrance, dining | 0.90 x 0.10 x 0.90 | 0.41 MB | 2,200 (est.) | approved | modern, futuristic, monochrome | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| ART-LNM-FUT-060 | Small chrome lens wall art, white ring | modern | entrance, master_bedroom, home_office | 0.60 x 0.10 x 0.60 | 0.29 MB | 1,500 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DTB-LNS-FUT-140 | Round lens edge dining table on glass drum | modern | dining | 1.40 x 1.40 x 0.75 | 0.22 MB | 8,900 (est.) | needs_review | futuristic, monochrome, modern | Round 1.40 m dining table for eight; QA warns that depth is outside the 0.8-1.3 m range, which is written for rectangular tables. Size is correct. Approved. |
| DTB-LNS-FUT-120 | Round lens dining table 120, black | modern | dining, majlis | 1.20 x 1.20 x 0.75 | 0.22 MB | 7,600 (est.) | approved | futuristic, monochrome, modern, art_deco | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DCH-RBS-FUT-050 | Ribbed shell dining chair on sled | modern | dining, home_office | 0.50 x 0.54 x 0.82 | 0.82 MB | 1,650 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DCH-RBS-FUT-051 | Ribbed shell dining chair, black | modern | dining | 0.50 x 0.54 x 0.82 | 0.31 MB | 1,650 (est.) | approved | monochrome, modern, futuristic, gothic, art_deco | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BEN-LNS-FUT-160 | Lens section dining bench | modern | dining, entrance | 1.60 x 0.38 x 0.46 | 0.24 MB | 2,600 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BED-SPH-FUT-180 | Split leaf headboard bed with LED gap, king | modern | master_bedroom | 2.88 x 2.16 x 1.10 | 0.58 MB | 15,400 (est.) | approved | futuristic, monochrome, industrial, loft, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BED-SPH-FUT-160 | Split leaf headboard bed, queen, black | modern | master_bedroom | 2.68 x 2.16 x 1.10 | 0.61 MB | 13,900 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| WRD-RBG-FUT-160 | Ribbed gloss wardrobe with LED reveal | modern | master_bedroom | 1.60 x 0.61 x 2.20 | 0.34 MB | 12,800 (est.) | approved | futuristic, monochrome, modern | First build failed normals_consistent at 3.32% (24/722 sampled). The 24 faces are bevel-corner faces of the carcass box; all face outward (checked against the centroid), so this was a ray-test false positive. Carcass bevel changed from 10 mm to 6 mm, which avoids it; rebuilt. |
| WRD-RBG-FUT-240 | Wide ribbed wardrobe, six doors | modern | master_bedroom | 2.40 x 0.61 x 2.20 | 0.38 MB | 17,600 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DRS-LNS-FUT-100 | Lens recess chest of drawers | modern | master_bedroom, children_bedroom | 1.00 x 0.49 x 0.90 | 0.45 MB | 4,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| DRS-LNS-FUT-140 | Wide lens recess dresser, black | modern | master_bedroom, living | 1.40 x 0.49 x 0.76 | 0.40 MB | 5,600 (est.) | approved | monochrome, modern, gothic, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BEN-LBE-FUT-140 | Lens plan bed-end bench | modern | master_bedroom, entrance | 1.40 x 0.42 x 0.45 | 0.82 MB | 2,700 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BED-RKT-FUT-090 | Capsule pod bed with portholes, single | modern | children_bedroom | 1.00 x 2.02 x 1.00 | 0.77 MB | 6,400 (est.) | approved | futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| BED-RKT-FUT-120 | Capsule pod bed, three-quarter, slate | modern | children_bedroom | 1.30 x 2.12 x 1.00 | 0.42 MB | 7,200 (est.) | approved | modern, futuristic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| PTB-RPD-FUT-070 | Children's round gloss play table | modern | children_bedroom | 0.70 x 0.70 x 0.52 | 0.18 MB | 1,300 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| PND-LND-FUT-050 | Lens disc pendant | modern | dining, living, home_office | 0.50 x 0.50 x 0.96 | 0.25 MB | 1,800 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| PND-LND-FUT-080 | Large lens disc pendant, black | modern | dining, majlis | 0.80 x 0.80 x 0.96 | 0.36 MB | 2,600 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| WSC-SPD-FUT-028 | Split disc LED wall light | modern | master_bedroom, entrance, living | 0.28 x 0.05 x 0.28 | 0.14 MB | 690 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| FLP-RBL-FUT-160 | Twisting ribbon LED floor lamp | modern | living, master_bedroom | 0.37 x 0.37 x 1.59 | 0.22 MB | 2,300 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| TLP-LNH-FUT-042 | Lens halo table lamp | modern | master_bedroom, living, home_office | 0.41 x 0.22 x 0.43 | 0.31 MB | 880 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| VAN-RBW-FUT-120 | Ribbed wall-hung vanity with integrated basin | modern | bathroom | 1.21 x 0.49 x 0.50 | 0.26 MB | 6,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| VAN-RBW-FUT-080 | Compact ribbed vanity, black | modern | bathroom | 0.81 x 0.49 x 0.50 | 0.24 MB | 5,100 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| NIC-SHL-FUT-060 | LED shower niche insert with glass shelf | modern | bathroom | 0.60 x 0.12 x 0.36 | 0.11 MB | 1,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| SCU-SPR-FUT-036 | Split ring sculpture | modern | living, entrance, home_office | 0.36 x 0.12 x 0.39 | 0.27 MB | 950 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CLK-LNS-FUT-040 | Lens LED wall clock | modern | living, home_office, children_bedroom, dining | 0.40 x 0.05 x 0.40 | 0.29 MB | 650 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| STB-LNG-FUT-038 | Small lens top side table, black | modern | living, master_bedroom, entrance | 0.38 x 0.38 x 0.52 | 0.25 MB | 1,300 (est.) | approved | futuristic, monochrome, modern, art_deco | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
| CLK-LNS-FUT-060 | Large lens LED wall clock, black | modern | living, majlis, entrance | 0.60 x 0.05 x 0.60 | 0.29 MB | 850 (est.) | approved | futuristic, monochrome, art_deco, modern | Visual review: clean futuristic gloss/chrome/opal form, reads as intended. |
