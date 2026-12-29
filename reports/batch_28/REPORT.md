# Batch 28: Saudi and Gulf heritage (40 items)

The heritage styles closest to the Saudi market were the thinnest on the website's style filter: Najdi (4 core pieces), Asiri (4), AlUla (4), Bedouin Sadu (8) and Emirati (3). This batch adds 10 Najdi, 8 Asiri (Al-Qatt), 9 AlUla, 7 Bedouin Sadu and 6 Emirati pieces for the majlis, living room, dining room, bedroom, office and entrance.

Every piece carries the library style `modern_arabic`, and its materials and colours (finish), so selecting by colour works.

![thumbnails](thumbnails_batch28.jpg)

## Result

* Status: **40 approved, 0 need review, 0 rejected**.
* Rooms covered: dining 7, entrance 17, home_office 2, living 23, majlis 37, master_bedroom 13.
* Core pieces per site style, before and after: Najdi 4 to **17**, Asiri 4 to **12**, AlUla 4 to **13**, Bedouin Sadu 8 to **16**, Emirati 3 to **11**.
* Automated check: 40/40 passed. A new plausibility range was added for floor chairs (code FLC, seat 10 to 25 cm), because the armchair range does not fit majlis floor seating.
* Sources: all 40 procedural (owned geometry). Thirty come from 29 new builders in `tools/procedural/saudi_b28.py` (the palm-weave lamp builder makes both the AlUla and the Emirati lamp); ten reuse earlier builders at a new size and finish. Materials are all existing library materials (Al-Qatt bands, Sadu weave, plaited palm, sandstones, lime plaster); nothing bought or licensed.
* Designs follow generic regional types (triangle merlons and vents, Al-Qatt bands, wind-tower louvres, arish palm ribs, the camel-saddle stool, the zir water jar, the tabla); none copies a specific designer's product.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 118,650 SAR.

## Photoreal shortfalls (stated plainly)

* **The Najdi wall panel's** triangle relief is white on white and reads faintly; it shows properly only under raking light.
* **The camel-saddle stool's** seat reads small, so it looks more like an X-frame stool than a saddle.
* **The Emirati arish coffee table's** palm ribs barely show through the glass reflection at thumbnail size.
* **The sandstone rock sculpture** reads as rounded stones rather than wind-cut rock.
* **The terracotta jar** shows faint facets on its profile.
* **Upholstery** is the usual tight procedural build (no cloth simulation).
* **No sample room render** and **no colourways** for this batch.

## Items

| Code | Name | Library styles | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core, first 5) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| CTB-TRI-NJD-120 | Najdi coffee table, walnut top on a plaster base pierced with triangles | modern_arabic | majlis, living | 1.20 x 0.70 x 0.38 | 0.64 MB | 3,400 (est.) | approved | najdi_modern, arab_contemporary | Walnut top on a white plaster base pierced by a row of triangles; reads Najdi. |
| STB-NCH-NJD-042 | Najdi side table, plaster cube with a triangle-headed niche | modern_arabic | majlis, living, master_bedroom | 0.44 x 0.44 x 0.52 | 0.63 MB | 1,450 (est.) | approved | najdi_modern, arab_contemporary | Plaster cube with a triangle-headed niche under a walnut top; convincing. |
| SBD-TRI-NJD-180 | Najdi sideboard, walnut doors carved with triangles | modern_arabic | dining, majlis, living | 1.82 x 0.49 x 0.80 | 0.92 MB | 6,900 (est.) | approved | najdi_modern, arab_contemporary | Walnut four-door sideboard with brass-inlaid triangle columns and a merlon band; convincing. |
| MIR-TRI-NJD-080 | Najdi wall mirror, plaster frame with triangle crest | modern_arabic | entrance, majlis, master_bedroom | 0.80 x 0.04 x 1.22 | 0.38 MB | 1,650 (est.) | approved | najdi_modern, arab_contemporary | White plaster frame with triangle crest and pierced side triangles; convincing. |
| TVU-TRI-NJD-220 | Najdi low TV unit, plaster body, walnut doors with triangle vents | modern_arabic | majlis, living | 2.20 x 0.45 x 0.56 | 0.67 MB | 5,800 (est.) | approved | najdi_modern, arab_contemporary | Plaster low unit with open bay, walnut doors with triangle vents, merlon upstand; convincing. |
| WPN-TRI-NJD-120 | Najdi plaster wall panel with triangle bands, 120 x 240 | modern_arabic | majlis, living, entrance | 1.20 x 0.04 x 2.40 | 0.47 MB | 1,950 (est.) | approved | najdi_modern, arab_contemporary | Plaster panel with merlon crest; the triangle relief bands are white on white and read faintly. |
| BKC-NCH-NJD-100 | Najdi plaster bookcase with triangle-headed niches | modern_arabic | majlis, living, home_office | 1.00 x 0.36 x 2.08 | 0.69 MB | 4,200 (est.) | approved | najdi_modern, arab_contemporary | Nine triangle-headed niches with walnut shelves and a merlon crest; convincing. |
| TLP-TRI-NJD-046 | Najdi plaster lantern, pierced triangles | modern_arabic | majlis, living, master_bedroom, entrance | 0.22 x 0.22 x 0.46 | 0.40 MB | 780 (est.) | approved | najdi_modern, arab_contemporary | Square plaster lantern with stacked pierced triangles; convincing. |
| BEN-TRI-NJD-140 | Najdi bench, walnut seat on plaster ends pierced with triangles | modern_arabic | entrance, majlis, dining | 1.40 x 0.40 x 0.46 | 0.64 MB | 2,900 (est.) | approved | najdi_modern, arab_contemporary | Walnut seat on pierced plaster ends with a stretcher; convincing. |
| MJL-ERT-NJD-300 | Najdi floor majlis, camel on a plaster plinth, Sadu cushions | modern_arabic | majlis | 3.01 x 0.84 x 0.74 | 0.99 MB | 6,800 (est.) | approved | najdi_modern, bedouin_sadu, arab_contemporary | Floor majlis in camel with Sadu back cushions on a plaster plinth; convincing. |
| CTB-QAT-ASR-090 | Asiri round coffee table, Al-Qatt painted band | modern_arabic | majlis, living | 0.90 x 0.90 x 0.40 | 0.30 MB | 3,200 (est.) | approved | asiri | Whitewashed drum with a bold Al-Qatt band under a teak top; convincing. |
| STB-QAT-ASR-040 | Asiri side table, Al-Qatt panels on four faces | modern_arabic | majlis, living, master_bedroom | 0.42 x 0.42 x 0.50 | 0.21 MB | 1,350 (est.) | approved | asiri | Plaster cube with Al-Qatt panels on four faces; convincing. |
| CNS-QAT-ASR-130 | Asiri console, Al-Qatt painted apron and triangle crest | modern_arabic | entrance, majlis | 1.30 x 0.38 x 0.87 | 0.25 MB | 3,800 (est.) | approved | asiri, najdi_modern | Whitewashed console with Al-Qatt apron and triangle crest; the crest is tall and reads strongly. |
| MIR-QAT-ASR-070 | Asiri wall mirror, Al-Qatt painted frame | modern_arabic | entrance, majlis, master_bedroom | 0.70 x 0.04 x 1.03 | 0.93 MB | 1,550 (est.) | approved | asiri, najdi_modern | Al-Qatt painted frame with white fillet and triangle crest; convincing. |
| HBD-QAT-ASR-190 | Asiri wall headboard, Al-Qatt band and triangle crest | modern_arabic | master_bedroom | 1.90 x 0.05 x 1.30 | 0.92 MB | 3,600 (est.) | approved | asiri, najdi_modern | Whitewashed wall headboard with a wide Al-Qatt band and merlon crest; convincing. |
| NST-QAT-ASR-048 | Asiri bedside, plaster with Al-Qatt drawer front | modern_arabic | master_bedroom | 0.48 x 0.39 x 0.55 | 0.24 MB | 1,450 (est.) | approved | asiri | Whitewashed bedside with an Al-Qatt drawer front and iron ring pull; convincing. |
| BEN-QAT-ASR-160 | Asiri built-look bench, Al-Qatt band and seat cushion | modern_arabic | entrance, majlis | 1.60 x 0.45 x 0.46 | 0.75 MB | 3,100 (est.) | approved | asiri | Plaster plinth bench with an Al-Qatt band and red seat cushion; convincing. |
| VAS-QAT-ASR-050 | Three Asiri earthenware pots with Al-Qatt bands | modern_arabic | majlis, living, entrance | 0.52 x 0.31 x 0.34 | 0.93 MB | 480 (est.) | approved | asiri | Whitewashed pots with Al-Qatt belly bands; convincing. |
| DTB-SND-ULA-220 | AlUla sandstone dining table on two tapered slab legs | modern_arabic | dining | 2.20 x 1.00 x 0.75 | 0.15 MB | 16,500 (est.) | approved | alula | Sandstone top on two tapered slab legs; convincing. |
| CNS-SND-ULA-160 | AlUla red sandstone console, slab on two blocks | modern_arabic | entrance, majlis | 1.60 x 0.40 x 0.78 | 0.07 MB | 7,800 (est.) | approved | alula | Red sandstone slab on two blocks; convincing. |
| BEN-SND-ULA-160 | AlUla sandstone bench with a teak seat board | modern_arabic | entrance, majlis, dining | 1.60 x 0.40 x 0.45 | 0.20 MB | 5,200 (est.) | approved | alula | Sandstone U-bench with a teak seat board; convincing. |
| STB-SND-ULA-045 | AlUla sandstone drum side table with a slot | modern_arabic | majlis, living, master_bedroom | 0.45 x 0.45 x 0.48 | 0.10 MB | 2,600 (est.) | approved | alula | Red sandstone drum with a slot; convincing. |
| WPN-SND-ULA-120 | AlUla fluted sandstone wall cladding, 120 x 240 | modern_arabic | majlis, living, entrance | 1.20 x 0.02 x 2.40 | 0.27 MB | 3,900 (est.) | approved | alula | Fluted sandstone cladding panel; reads correctly. |
| TLP-PLM-ULA-056 | AlUla table lamp, sandstone urn, palm-weave shade | modern_arabic | majlis, living, master_bedroom | 0.44 x 0.44 x 0.56 | 0.45 MB | 1,150 (est.) | approved | alula, emirati | Sandstone urn with a palm-weave dome shade with dyed bands; convincing. |
| PND-PLM-ULA-060 | Palm-weave dome pendant, timber rim | modern_arabic | dining, majlis, living | 0.61 x 0.61 x 1.12 | 0.47 MB | 1,050 (est.) | approved | alula, emirati, omani | Palm-weave dome pendant on a teak rim; convincing. |
| DEC-JAR-ULA-078 | Terracotta water jar in a timber stand | modern_arabic | majlis, entrance | 0.38 x 0.38 x 0.78 | 0.68 MB | 950 (est.) | approved | alula | Terracotta jar in a teak stand; the jar profile shows faint facets. |
| SCU-RCK-ULA-041 | AlUla stacked sandstone rock sculpture | modern_arabic | majlis, living, entrance, home_office | 0.33 x 0.20 x 0.41 | 0.11 MB | 690 (est.) | approved | alula | Three stacked sandstone slabs; reads as rounded stones more than wind-cut rock. |
| FLC-JLS-BDW-060 | Bedouin floor chair (jalsa), Sadu seat and back | modern_arabic | majlis, living | 0.60 x 0.66 x 0.54 | 0.85 MB | 1,450 (est.) | approved | bedouin_sadu | Low walnut floor chair with Sadu seat and back; convincing. |
| CTB-TBL-BDW-070 | Bedouin low round tabla, turned walnut, brass band | modern_arabic | majlis | 0.70 x 0.70 x 0.31 | 0.60 MB | 1,250 (est.) | approved | bedouin_sadu | Low turned walnut tabla with brass band on six legs; convincing. |
| STL-SHD-BDW-056 | Camel-saddle stool (shdad), walnut and saddle leather | modern_arabic | majlis, living, entrance | 0.55 x 0.44 x 0.61 | 0.95 MB | 1,650 (est.) | approved | bedouin_sadu | Crossed walnut frames with knobs and a leather seat; the seat reads small, so it looks more like an X-frame stool than a saddle. |
| POF-SDU-BDW-055 | Round pouf in Sadu weave | modern_arabic | majlis, living | 0.58 x 0.58 x 0.42 | 0.42 MB | 890 (est.) | approved | bedouin_sadu | Gored round pouf in Sadu weave; convincing. |
| BEN-SDU-BDW-140 | Upholstered bench, Sadu weave on walnut legs | modern_arabic | entrance, master_bedroom, majlis | 1.41 x 0.43 x 0.47 | 0.82 MB | 2,300 (est.) | approved | bedouin_sadu | Sadu-upholstered bench on walnut legs; convincing. |
| THR-SDU-BDW-050 | Folded Sadu wool throw | modern_arabic | majlis, living, master_bedroom | 0.50 x 0.35 x 0.08 | 0.74 MB | 520 (est.) | approved | bedouin_sadu | Folded Sadu throw; convincing. |
| STB-TRY-BDW-070 | Coffee service tray table, brass tray on walnut stand | modern_arabic | majlis | 0.70 x 0.70 x 0.50 | 0.91 MB | 1,150 (est.) | approved | bedouin_sadu | Brass tray on a walnut folding stand; convincing. |
| STB-BRJ-EMR-038 | Emirati barjeel side table, plaster with louvred vents | modern_arabic | majlis, living, master_bedroom | 0.41 x 0.41 x 0.55 | 0.67 MB | 1,550 (est.) | approved | emirati, gulf_modern | Plaster wind-tower shaft with teak louvres and stepped cap; convincing. |
| MIR-ARS-EMR-070 | Emirati arish mirror, teak frame and palm ribs | modern_arabic | entrance, majlis | 0.70 x 0.03 x 1.00 | 0.89 MB | 1,450 (est.) | approved | emirati, gulf_modern | Teak frame with palm ribs and woven bands around the mirror; convincing. |
| CAB-BRJ-EMR-090 | Emirati barjeel tall cabinet, louvred head over teak doors | modern_arabic | majlis, living, dining | 0.93 x 0.46 x 1.86 | 0.72 MB | 6,400 (est.) | approved | emirati, gulf_modern | Plaster cabinet with louvred head over teak doors and stepped parapet; convincing. |
| PND-BRJ-EMR-028 | Emirati barjeel pendant, teak louvres, opal core | modern_arabic | majlis, dining, entrance | 0.28 x 0.28 x 1.14 | 0.60 MB | 1,250 (est.) | approved | emirati, omani, gulf_modern | Square teak louvred lantern pendant with opal core; convincing. |
| CTB-ARS-EMR-120 | Emirati arish coffee table, palm ribs under glass | modern_arabic | majlis, living | 1.20 x 0.70 x 0.38 | 0.89 MB | 3,600 (est.) | approved | emirati, gulf_modern | Teak frame with palm ribs under clear glass; the ribs barely show through the glass reflection at thumbnail size. |
| TLP-PLM-EMR-056 | Emirati table lamp, teak urn, palm-weave shade | modern_arabic | majlis, living, master_bedroom | 0.44 x 0.44 x 0.56 | 0.43 MB | 990 (est.) | approved | emirati, gulf_modern | Teak urn with palm-weave dome shade; convincing. |
