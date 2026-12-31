# Batch 58: Batch 58: futuristic J (40 items)

![thumbnails](thumbnails_batch58.jpg)

## Result

* Status: **40 approved, 0 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 4, children_bedroom 8, dining 9, entrance 6, home_office 16, living 26, majlis 4, master_bedroom 13.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 185,680 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

# Batch 58 review notes (futuristic J)

- 40 items built; 5 failed first time.
- BED-AEW x2 (aero-wing bed): declared an empty 'fabric' slot, so the build stopped. The bedside shelves also sat 5 cm in front of the headboard wings with nothing joining them; they now tie into the wings.
- TUB-AER-FUT-165 (aero bathtub): the hollowing boolean returned an empty mesh at 1.65 x 0.76 m, so only the 52 mm plinth exported (QA caught it: GLB did not match the .blend). Booleans with an 80 mm or 50 mm inner bevel failed; 40 mm works at both sizes. TUB-AER-FUT-175 rebuilt with the same value.
- RUG-PXF x2 (pixel-field rug): pixel squares clipped by the stepped edge left degenerate sliver faces. The pixel field is now kept 30 mm inside the edge and simplified, and a mesh cleanup removes the sliver triangles left by triangulating a field with many square holes (QA now 1-2 zero-area faces, under the 0.1% limit).
- WSC-AER x2: horizontal wall lights shown at mounting height zero. Approved.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| SOF-AER-FUT-240 | Aero wing arm sofa | modern | living, home_office | 2.40 x 0.92 x 0.73 | 0.84 MB | 11,900 (est.) | approved | monochrome, loft, futuristic, industrial, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| SOF-AER-FUT-300 | Long aero wing sofa, black and grey | modern | living, majlis | 3.00 x 0.92 x 0.73 | 0.69 MB | 14,600 (est.) | approved | monochrome, modern, futuristic, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| ARM-PXL-FUT-080 | Pixel step block armchair | modern | living, home_office, children_bedroom | 0.80 x 0.80 x 0.74 | 0.66 MB | 4,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| ARM-PXL-FUT-090 | Wide pixel step armchair, black | modern | living, home_office | 0.90 x 0.80 x 0.74 | 0.18 MB | 5,400 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| CTB-PXS-FUT-110 | Pixel corner coffee table | modern | living, home_office | 1.10 x 0.70 x 0.36 | 0.14 MB | 3,200 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| CTB-PXS-FUT-080 | Small pixel corner coffee table, black | modern | living, master_bedroom, children_bedroom | 0.80 x 0.80 x 0.36 | 0.14 MB | 2,600 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| STB-AED-FUT-050 | Teardrop aero side table | modern | living, master_bedroom | 0.50 x 0.32 x 0.50 | 0.19 MB | 1,300 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| STB-AED-FUT-060 | Long teardrop side table, black | modern | living, home_office | 0.60 x 0.36 x 0.50 | 0.19 MB | 1,450 (est.) | approved | monochrome, futuristic, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| SHF-PXW-FUT-120 | Pixel skyline wall shelving | modern | living, home_office, children_bedroom | 1.20 x 0.28 x 1.60 | 0.10 MB | 3,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| SHF-PXW-FUT-160 | Wide pixel skyline shelving, black | modern | living, home_office | 1.60 x 0.28 x 1.60 | 0.12 MB | 4,400 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| TVU-AER-FUT-200 | Streamlined media unit with LED plinth | modern | living, master_bedroom | 2.00 x 0.42 x 0.42 | 0.50 MB | 5,600 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| TVU-AER-FUT-240 | Long streamlined media unit, black | modern | living, majlis | 2.40 x 0.42 x 0.42 | 0.47 MB | 6,500 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| POF-PXC-FUT-050 | Pixel step cube ottoman | modern | living, master_bedroom, children_bedroom | 0.50 x 0.50 x 0.42 | 0.76 MB | 1,200 (est.) | approved | loft, industrial, modern, monochrome, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| POF-PXC-FUT-040 | Small pixel cube ottoman, grey | modern | children_bedroom, living | 0.40 x 0.40 x 0.38 | 0.18 MB | 980 (est.) | approved | modern, monochrome, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| DTB-AEB-FUT-200 | Aero blade leg dining table | modern | dining | 2.00 x 0.95 x 0.75 | 0.11 MB | 9,400 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| DTB-AEB-FUT-240 | Long aero blade dining table, black | modern | dining | 2.40 x 1.00 x 0.75 | 0.11 MB | 11,400 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| DCH-AER-FUT-048 | Aero fin dining chair | modern | dining, home_office | 0.48 x 0.56 x 0.81 | 0.79 MB | 1,550 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| DCH-AER-FUT-049 | Aero fin dining chair, black | modern | dining | 0.48 x 0.56 x 0.81 | 0.29 MB | 1,550 (est.) | approved | monochrome, modern, futuristic, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| STL-PXL-FUT-075 | Pixel step counter stool | modern | dining, home_office | 0.40 x 0.40 x 0.87 | 0.79 MB | 1,450 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| STL-PXL-FUT-065 | Low pixel step counter stool, black | modern | dining, home_office | 0.40 x 0.40 x 0.77 | 0.29 MB | 1,400 (est.) | approved | monochrome, modern, futuristic, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| BED-AEW-FUT-180 | Aero wing headboard bed, king | modern | master_bedroom | 2.92 x 2.18 x 1.05 | 0.44 MB | 15,900 (est.) | approved | futuristic, monochrome, modern | First build failed: an empty 'fabric' slot was declared. Also the bedside shelves sat 5 cm in front of the swept headboard wings and floated; they now tie into the wings. Rebuilt. |
| BED-AEW-FUT-160 | Aero wing bed, queen, black | modern | master_bedroom | 2.72 x 2.18 x 1.05 | 0.44 MB | 14,400 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | First build failed: an empty 'fabric' slot was declared. Also the bedside shelves sat 5 cm in front of the swept headboard wings and floated; they now tie into the wings. Rebuilt. |
| DRS-PXF-FUT-120 | Pixel offset drawer dresser | modern | master_bedroom, living | 1.20 x 0.51 x 0.84 | 0.27 MB | 5,200 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| DRS-PXF-FUT-160 | Wide pixel drawer dresser, black and white | modern | master_bedroom | 1.60 x 0.51 x 0.84 | 0.32 MB | 6,400 (est.) | approved | monochrome, futuristic, modern, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| PND-AEP-FUT-080 | Streamline pod linear pendant | modern | dining, home_office | 0.80 x 0.12 x 0.98 | 0.17 MB | 2,900 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| PND-AEP-FUT-120 | Long streamline pod pendant, black | modern | dining, majlis | 1.20 x 0.12 x 0.98 | 0.28 MB | 3,600 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| PND-PXC-FUT-030 | Pixel corner opal cube pendant | modern | master_bedroom, children_bedroom, entrance | 0.30 x 0.30 x 1.20 | 0.10 MB | 1,200 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| FLP-AEB-FUT-160 | Aero blade LED floor lamp | modern | living, master_bedroom, home_office | 0.36 x 0.26 x 1.60 | 0.17 MB | 2,100 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| FLP-AEB-FUT-180 | Tall aero blade floor lamp, black | modern | living, entrance | 0.36 x 0.26 x 1.80 | 0.29 MB | 2,300 (est.) | approved | monochrome, modern, futuristic, art_deco, gothic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| TLP-PXT-FUT-044 | Pixel tower opal table lamp | modern | master_bedroom, living, children_bedroom | 0.20 x 0.20 x 0.44 | 0.09 MB | 790 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| WSC-AER-FUT-036 | Streamline pod wall light, up and down | modern | bathroom, master_bedroom, entrance, living | 0.36 x 0.07 x 0.09 | 0.11 MB | 820 (est.) | approved | futuristic, monochrome, modern | Horizontal aero wall light, shown at mounting height zero (wall-light convention). Approved. |
| WSC-AER-FUT-060 | Long streamline pod wall light, black | modern | bathroom, living, dining | 0.60 x 0.07 x 0.09 | 0.11 MB | 990 (est.) | approved | monochrome, art_deco, futuristic, modern | Horizontal aero wall light, shown at mounting height zero (wall-light convention). Approved. |
| TUB-AER-FUT-175 | Streamline freestanding bathtub | modern | bathroom | 1.75 x 0.80 x 0.60 | 0.31 MB | 12,900 (est.) | approved | modern, monochrome, futuristic | Passed first time; rebuilt with the same 40 mm inner bevel as TUB-AER-FUT-165 so both sizes share one geometry. |
| TUB-AER-FUT-165 | Compact streamline bathtub, black | modern | bathroom | 1.65 x 0.76 x 0.60 | 0.30 MB | 11,800 (est.) | approved | monochrome, modern, gothic, futuristic | First build failed: the boolean that hollows the tub returned an empty mesh at 1.65 x 0.76 m, so only the plinth exported. The inner cutter bevel was cut from 80 mm to 40 mm, which works at both sizes. Rebuilt. |
| VAS-PXL-FUT-034 | Pixel step vase | modern | living, entrance, home_office | 0.16 x 0.16 x 0.34 | 0.08 MB | 520 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| SCU-AEW-FUT-060 | Aero wing sculpture on pin | modern | living, home_office, entrance | 0.57 x 0.12 x 0.43 | 0.17 MB | 890 (est.) | approved | futuristic, monochrome, modern | Visual review: clean futuristic aero/pixel form, reads as intended. |
| RUG-PXF-FUT-200 | Pixel fade rug | modern | living, children_bedroom, home_office | 2.00 x 1.40 x 0.01 | 0.44 MB | 2,100 (est.) | approved | modern, futuristic | First build failed no_degenerate_faces: pixel squares clipped by the stepped rug edge left sliver faces. The pixel field is now kept 30 mm inside the edge and simplified; rebuilt. |
| RUG-PXF-FUT-280 | Large pixel fade rug, charcoal | modern | living, home_office | 2.80 x 2.00 x 0.01 | 0.54 MB | 3,600 (est.) | approved | modern, futuristic | First build failed no_degenerate_faces: pixel squares clipped by the stepped rug edge left sliver faces. The pixel field is now kept 30 mm inside the edge and simplified; rebuilt. |
| RUG-AES-FUT-240 | Streamline bands rug | modern | living, master_bedroom | 2.40 x 1.60 x 0.01 | 0.40 MB | 2,400 (est.) | approved | modern, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
| VAS-PXL-FUT-048 | Tall pixel step vase, black | modern | living, entrance, majlis | 0.20 x 0.20 x 0.48 | 0.09 MB | 690 (est.) | approved | monochrome, modern, futuristic | Visual review: clean futuristic aero/pixel form, reads as intended. |
