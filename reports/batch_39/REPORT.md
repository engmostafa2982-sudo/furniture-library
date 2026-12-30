# Batch 39: Contemporary B: living, dining, storage, bathroom, lighting (40 items)

![thumbnails](thumbnails_batch39.jpg)

## Result

* Status: **33 approved, 7 need review, 0 rejected**.
* Automated check: 40/40 passed.
* Rooms covered: bathroom 4, dining 10, entrance 6, home_office 2, living 25, majlis 3, master_bedroom 19.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 149,500 SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

## About this batch

Second contemporary batch: new builders in `tools/procedural/contemp_b39.py` and second sizes or finishes.
Every piece carries the library styles warm_contemporary and modern and is tagged contemporary on the site.

Separately, existing library pieces were reviewed on their thumbnails and given extra site tags
(site_style_overrides.json). They are not new pieces: 103 + 223 tagged contemporary, 300 tagged monochrome
and 33 tagged futuristic.

## Photoreal shortfalls (plainly)

* SOF-SWP sofas (2): small dark seams at the arm tops and ends. Marked needs_review.
* WRD-RND wardrobes (2): diagonal shading streaks across the doors. Marked needs_review.
* CTB-CLD coffee tables (2): read as soft octagons, not cloud outlines. CTB-CLD-CRV-090 failed the normals check on its first build and was rebuilt with a different outline. Marked needs_review.
* SOF-MOD-CRV-430: QA width flag only (4.3 m sectional). Left as needs_review for your decision.
* Upholstery is smooth with no creasing.

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| ARM-CRO-CRV-074 | Curved oak-frame lounge chair, oat | warm_contemporary, modern | living, master_bedroom | 0.74 x 0.79 x 0.78 | 0.88 MB | 3,400 (est.) | approved | warm_minimalism, organic_modern, contemporary, japandi, quiet_luxury | New contemporary design; reads correctly in the studio thumbnail. |
| ARM-CRO-CRV-078 | Wide curved-frame lounge chair, walnut and boucle | warm_contemporary, modern | living | 0.78 x 0.81 x 0.78 | 0.93 MB | 3,900 (est.) | approved | organic_modern, quiet_luxury, warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| SOF-SWP-CRV-220 | Sweep-back sofa, soft squircle plan, sand | warm_contemporary, modern | living | 2.20 x 0.92 x 0.73 | 0.99 MB | 7,400 (est.) | needs_review | contemporary, japandi, zen, ryokan, warm_minimalism | Same arm-end seams as SOF-SWP-CRV-260; does not reach the photoreal bar. |
| SOF-SWP-CRV-260 | Large sweep-back sofa, oat boucle | warm_contemporary, modern | living, majlis | 2.60 x 0.98 x 0.73 | 0.37 MB | 8,800 (est.) | needs_review | organic_modern, contemporary, warm_minimalism, quiet_luxury, modern | Small dark triangles and a grey panel show at the arm tops and arm ends (geometry seams); does not reach the photoreal bar. |
| BEN-PIL-CRV-160 | Pill-shaped dining bench, oak | warm_contemporary, modern | dining, entrance | 1.60 x 0.38 x 0.46 | 0.28 MB | 1,650 (est.) | approved | contemporary, warm_minimalism, modern | New contemporary design; reads correctly in the studio thumbnail. |
| DCH-SHL-CRV-054 | Soft-shell dining chair on oak legs, oat | warm_contemporary, modern | dining, home_office | 0.60 x 0.57 x 0.80 | 0.91 MB | 1,350 (est.) | approved | warm_minimalism, contemporary, minimalist, japandi, quiet_luxury | New contemporary design; reads correctly in the studio thumbnail. |
| DCH-SHL-CRV-056 | Soft-shell dining chair, taupe velvet, walnut legs | warm_contemporary, modern | dining | 0.62 x 0.57 x 0.80 | 0.69 MB | 1,450 (est.) | approved | quiet_luxury, hotel_luxe, modern_luxury, warm_minimalism, contemporary | New contemporary design; reads correctly in the studio thumbnail. |
| STL-SQC-CRV-040 | Soft-cube stool, plaster finish | warm_contemporary, modern | bathroom, master_bedroom | 0.40 x 0.40 x 0.44 | 0.37 MB | 850 (est.) | approved | warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| SOF-CRV-CRV-240 | Curved sofa 2.4 m, oat boucle | warm_contemporary, modern | living | 2.34 x 1.18 x 0.76 | 0.63 MB | 8,600 (est.) | approved | organic_modern, warm_minimalism, contemporary, quiet_luxury, modern | New contemporary design; reads correctly in the studio thumbnail. |
| SOF-CRV-CRV-340 | Large curved sofa 3.4 m, sand | warm_contemporary, modern | living, majlis | 3.34 x 1.32 x 0.76 | 0.85 MB | 11,800 (est.) | approved | organic_modern, contemporary, warm_minimalism, modern | New contemporary design; reads correctly in the studio thumbnail. |
| SOF-MOD-CRV-240 | Low modular sofa, two modules, linen | warm_contemporary, modern | living, master_bedroom | 2.36 x 1.08 x 0.81 | 0.97 MB | 7,200 (est.) | approved | warm_minimalism, japandi, zen, ryokan, minimalist | New contemporary design; reads correctly in the studio thumbnail. |
| SOF-MOD-CRV-430 | Low modular sofa, four modules, stone | warm_contemporary, modern | living, majlis | 4.28 x 1.08 x 0.81 | 0.97 MB | 12,400 (est.) | needs_review | zen, contemporary, japandi, ryokan, modern | Reads correctly; QA width flag only (4.3 m four-module sectional is a normal size). Left as needs_review for your decision. |
| ARM-SHL-CRV-080 | Compact tub shell chair, sage boucle | warm_contemporary, modern | living, master_bedroom | 0.84 x 0.80 x 0.68 | 0.53 MB | 2,900 (est.) | approved | organic_modern, warm_minimalism, contemporary, japandi, zen | New contemporary design; reads correctly in the studio thumbnail. |
| DTB-PIL-CRV-220 | Racetrack dining table on two oval pedestals, oak | warm_contemporary, modern | dining | 2.20 x 1.00 x 0.75 | 0.62 MB | 7,400 (est.) | approved | warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| DTB-PIL-CRV-260 | Long racetrack dining table, travertine-look | warm_contemporary, modern | dining | 2.60 x 1.10 x 0.75 | 0.93 MB | 10,800 (est.) | approved | warm_minimalism, organic_modern, wabi_sabi, desert_modern, contemporary | New contemporary design; reads correctly in the studio thumbnail. |
| CTB-CLD-CRV-120 | Cloud coffee table, plaster finish | warm_contemporary, modern | living | 1.20 x 0.80 x 0.34 | 0.48 MB | 3,300 (est.) | needs_review | warm_minimalism, contemporary, modern | Reads as a soft-cornered octagon rather than a cloud outline; geometry is clean but the form does not match its name. |
| CTB-CLD-CRV-090 | Small cloud coffee table, oak | warm_contemporary, modern | living, master_bedroom | 0.90 x 0.65 x 0.32 | 0.29 MB | 2,600 (est.) | needs_review | warm_minimalism, contemporary, modern | Rebuilt after a normals failure (outline seed changed); reads as a soft octagon rather than a cloud outline. |
| STB-PST-CRV-050 | Stacked pill side table, travertine-look | warm_contemporary, modern | living, master_bedroom | 0.50 x 0.36 x 0.50 | 0.25 MB | 1,450 (est.) | approved | organic_modern, warm_minimalism, zen, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| STB-DRT-CRV-045 | Upholstered drum side table with oak tray | warm_contemporary, modern | living, master_bedroom | 0.45 x 0.45 x 0.52 | 0.26 MB | 980 (est.) | approved | organic_modern, warm_minimalism, minimalist, contemporary, quiet_luxury | New contemporary design; reads correctly in the studio thumbnail. |
| DSK-CRT-CRV-150 | Desk with a curved return, oak | warm_contemporary, modern | home_office | 1.50 x 0.70 x 0.75 | 0.34 MB | 3,100 (est.) | approved | organic_modern, contemporary, warm_minimalism, minimalist, modern | New contemporary design; reads correctly in the studio thumbnail. |
| CTB-PLN-CRV-080 | Small round plinth coffee table, travertine-look | warm_contemporary, modern | living, master_bedroom | 0.80 x 0.80 x 0.34 | 0.26 MB | 2,600 (est.) | approved | organic_modern, warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| STB-MUS-CRV-038 | Small mushroom side table, oak | warm_contemporary, modern | living, master_bedroom | 0.38 x 0.38 x 0.48 | 0.33 MB | 990 (est.) | approved | warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| CAB-ARC-CRV-120 | Wide arch-top glass cabinet, oak | warm_contemporary, modern | living, dining, master_bedroom | 1.20 x 0.44 x 1.80 | 0.53 MB | 4,600 (est.) | approved | contemporary, modern_luxury, warm_minimalism | New contemporary design; reads correctly in the studio thumbnail. |
| CNS-PIL-CRV-120 | Pill console 120, walnut | warm_contemporary, modern | entrance, living | 1.20 x 0.38 x 0.78 | 0.40 MB | 2,400 (est.) | approved | contemporary, warm_minimalism, modern | New contemporary design; reads correctly in the studio thumbnail. |
| WRD-RND-CRV-160 | Rounded-corner wardrobe, three doors, oak | warm_contemporary, modern | master_bedroom | 1.60 x 0.60 x 2.20 | 0.43 MB | 7,800 (est.) | needs_review | contemporary, modern | Diagonal shading streaks across the door faces (smooth-shading artefact); does not reach the photoreal bar. |
| WRD-RND-CRV-220 | Wide rounded-corner wardrobe, plaster white | warm_contemporary, modern | master_bedroom | 2.20 x 0.60 x 2.20 | 0.49 MB | 9,800 (est.) | needs_review | contemporary, modern | Diagonal shading streaks across the door faces (smooth-shading artefact); does not reach the photoreal bar. |
| BEN-SHR-CRV-100 | Rounded shoe bench with pad, oak | warm_contemporary, modern | entrance | 1.00 x 0.36 x 0.48 | 0.88 MB | 1,750 (est.) | approved | warm_minimalism, contemporary, japandi, quiet_luxury, modern | New contemporary design; reads correctly in the studio thumbnail. |
| CST-RND-CRV-175 | Round oak coat stand | warm_contemporary, modern | entrance, master_bedroom | 0.40 x 0.40 x 1.75 | 0.26 MB | 690 (est.) | approved | warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| VAN-PIL-CRV-100 | Wall-hung vanity with rounded corners, oak | warm_contemporary, modern | bathroom | 1.01 x 0.49 x 0.50 | 0.44 MB | 3,600 (est.) | approved | warm_minimalism, organic_modern, contemporary, zen, quiet_luxury | New contemporary design; reads correctly in the studio thumbnail. |
| VAN-PIL-CRV-140 | Wide rounded vanity, plaster white | warm_contemporary, modern | bathroom | 1.41 x 0.49 x 0.50 | 0.48 MB | 4,600 (est.) | approved | contemporary, modern, warm_minimalism | New contemporary design; reads correctly in the studio thumbnail. |
| MIR-SRL-CRV-070 | Soft-rectangle LED halo mirror | warm_contemporary, modern | bathroom | 0.70 x 0.03 x 0.90 | 0.31 MB | 1,450 (est.) | approved | futuristic, contemporary, modern, warm_minimalism | New contemporary design; reads correctly in the studio thumbnail. |
| PND-PLG-CRV-045 | Pleated globe pendant, paper | warm_contemporary, modern | master_bedroom, living, dining | 0.46 x 0.46 x 1.35 | 0.83 MB | 650 (est.) | approved | hotel_luxe, modern_luxury, contemporary, ryokan, warm_minimalism | New contemporary design; reads correctly in the studio thumbnail. |
| PND-PLG-CRV-060 | Large pleated globe pendant, linen | warm_contemporary, modern | living, dining | 0.61 x 0.61 x 1.49 | 0.60 MB | 890 (est.) | approved | hotel_luxe, modern_luxury, contemporary, warm_minimalism, coastal_grandmother | New contemporary design; reads correctly in the studio thumbnail. |
| WSC-HDM-CRV-024 | Half-dome plaster wall light | warm_contemporary, modern | master_bedroom, living, entrance | 0.24 x 0.12 x 0.12 | 0.41 MB | 480 (est.) | approved | warm_minimalism, futuristic, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| FLP-DTR-CRV-150 | Oak tripod floor lamp, pleated dome shade | warm_contemporary, modern | living, master_bedroom | 0.52 x 0.52 x 1.50 | 0.31 MB | 1,250 (est.) | approved | warm_minimalism, contemporary, minimalist, japandi, ryokan | New contemporary design; reads correctly in the studio thumbnail. |
| FLP-PLT-CRV-140 | Pleated-shade floor lamp 140, oak | warm_contemporary, modern | living, master_bedroom | 0.47 x 0.47 x 1.40 | 0.66 MB | 1,150 (est.) | approved | warm_minimalism, minimalist, contemporary, modern_luxury, japandi | New contemporary design; reads correctly in the studio thumbnail. |
| PND-BWL-CRV-060 | Large opal bowl pendant | warm_contemporary, modern | dining, living | 0.60 x 0.61 x 1.10 | 0.47 MB | 990 (est.) | approved | hotel_luxe, modern_luxury, futuristic, contemporary, warm_minimalism | New contemporary design; reads correctly in the studio thumbnail. |
| MIR-ARF-CRV-070 | Soft-frame arch floor mirror, oak | warm_contemporary, modern | master_bedroom, entrance | 0.70 x 0.04 x 1.70 | 0.30 MB | 1,650 (est.) | approved | warm_minimalism, contemporary, ryokan, modern | New contemporary design; reads correctly in the studio thumbnail. |
| BWL-WFT-CRV-042 | Wide footed bowl, travertine-look | warm_contemporary, modern | living, dining | 0.42 x 0.42 x 0.14 | 0.27 MB | 450 (est.) | approved | organic_modern, warm_minimalism, zen, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
| CUS-RND-CRV-044 | Round piped cushions, pair, boucle | warm_contemporary, modern | living, master_bedroom | 0.66 x 0.27 x 0.43 | 0.18 MB | 380 (est.) | approved | organic_modern, warm_minimalism, contemporary, modern | New contemporary design; reads correctly in the studio thumbnail. |
