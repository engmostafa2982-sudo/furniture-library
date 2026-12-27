# Batch 25: Modern, missing types (40 items)

This batch fills the gaps in the **modern** room kits. Before it, the modern site style had 248 core pieces and several kit categories had none or one: cushions, throws, wall lights and mirrors in the living room; cushions, mabkhara and coffee service in the majlis; nightstand, rug and textiles in the children's room; serving pieces in dining; shoe, coat and wall-light pieces in the entrance; and shattaf, bath mixer, hooks, laundry and accessories in the bathroom.

Every piece carries the library style `modern` (some also `warm_contemporary` or `scandinavian`), and its materials and colours (finish), so selecting by colour works.

![thumbnails](thumbnails_batch25.jpg)

## Result

* Status: **40 approved, 0 need review, 0 rejected**.
* Rooms covered: bathroom 8, children_bedroom 7, dining 10, entrance 16, home_office 4, living 22, majlis 11, master_bedroom 13.
* The `modern` site style now has **294 core pieces** (it had 248). Remaining modern kit categories with fewer than two pieces: children's nightstand (1), dining serving (1), entrance joinery (1), bathroom roll holder (1) and hooks (1).
* Automated check: 40/40 passed in the end.
  * The trolley, the leather tray and the magazine files first failed on duplicate faces (touching shelves and rims, panels overlapping the sides); the shattaf hose failed on a kinked bend. All were rebuilt.
  * The V-groove wall panel was flagged at 18 mm deep against a 20 mm minimum. Real MDF cladding is 12 to 18 mm, so the panel range now starts at 12 mm.
* Changes after visual review (rebuilt and checked again):
  * **V-groove wall panel:** the first grooves were invisible; it is now built from chamfered boards so each joint reads as a V.
  * **Opal bar light:** the tube read as clear glass; an inner diffuser was added.
  * **Shattaf:** the hose was a stiff zig-zag; it is now a smooth hanging loop.
  * **Matte black fittings:** ten small black metal pieces moved from the mottled powder coat to a clean matte black.
  * **Cushion trio:** the welt seams on the boucle cushion showed as tan stripes; they now match the cushion.
* Sources: all 40 procedural (owned geometry), from new builders in `tools/procedural/modern_b25.py` (29 builders), plus existing floor cushion, masnad, rug and niche builders. Only existing library materials were used; no new materials, and nothing bought or licensed.
* Site styles were re-scored for all 951 pieces. Four plain modern pieces (brass globe sconce, plain masnad, concrete mabkhara, leather tray) had lost `modern` because of a brass, leather or Arabic signal; they were added back by hand in `site_style_overrides.json`.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: 28,010 SAR.

## Photoreal shortfalls (stated plainly)

* **Textiles** (cushions, throws) are sculpted soft shapes, not cloth simulation: no creases or fold sag. The waffle and herringbone weaves are fine textures that only read close up.
* **Small accessories** (finjan cups, dispenser, studs) are plain, without rims or engraving.
* **The shattaf hose** is a smooth tube, not a braided hose.
* **The leather tray** has a coarse pebble grain; a real valet tray usually has a finer grain.
* **No sample room render** was made for this batch, because the pieces are spread over eight rooms.
* **No colourways** were rendered: most pieces are small accessories in one finish.

## Items

| Code | Name | Library styles | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core, first 5) | Review note |
|---|---|---|---|---|---|---|---|---|---|
| CUS-TRI-MOD-050 | Sofa cushion trio: piped boucle square, linen square and leather-look lumbar | modern, warm_contemporary | living, majlis | 0.63 x 0.51 x 0.52 | 0.56 MB | 540 (est.) | approved | organic_modern, modern_luxury, modern | Boucle, charcoal linen and tan lumbar read as a real styled trio; covers are smooth (no fabric creasing). |
| CUS-VEL-MOD-050 | Pair of piped velvet box cushions, 50 cm | modern | living, master_bedroom | 0.77 x 0.44 x 0.52 | 0.72 MB | 460 (est.) | approved | modern_luxury, modern | Piped box-edge velvet pair; firm block shapes, piping is tonal so it reads subtly. |
| THR-WAF-MOD-050 | Cotton waffle throw, folded, 130 x 170 cm | modern, scandinavian | living, master_bedroom | 0.50 x 0.35 x 0.08 | 0.65 MB | 290 (est.) | approved | modern, hygge, scandinavian | Folded throw reads correctly; the waffle texture is fine-scale and only visible close up. |
| WSC-CYL-MOD-016 | Up-down cylinder wall light, black, 16 cm | modern | living, majlis, dining, entrance | 0.09 x 0.13 x 0.16 | 0.37 MB | 380 (est.) | approved | modern | Up-down cylinder on a back plate; clean matte black after switching from the mottled powder-coat finish. |
| WSC-GLB-MOD-022 | Wall light with opal globe on a slim arm | modern, warm_contemporary | living, majlis, master_bedroom, dining | 0.15 x 0.29 x 0.23 | 0.34 MB | 560 (est.) | approved | contemporary, modern, warm_minimalism | Brass arm and opal globe read as a real wall light. |
| TRK-SPT-MOD-200 | Surface track with four adjustable spots, black, 2 m | modern | living, dining, home_office, entrance | 2.00 x 0.17 x 0.24 | 0.32 MB | 1,250 (est.) | approved | modern | Track with four aimed spots; correct proportions, spots are small at catalogue scale. |
| MIR-RCT-MOD-120 | Rounded-corner wall mirror, slim black frame, 80 x 120 cm | modern | living, entrance, master_bedroom | 0.80 x 0.03 x 1.20 | 0.23 MB | 980 (est.) | approved | modern | Slim black rounded-corner mirror; frame and proportions right. |
| MIR-RND-MOD-100 | Round mirror in a solid smoked-oak frame, 100 cm | modern, warm_contemporary | living, dining, entrance | 1.00 x 0.04 x 1.00 | 0.32 MB | 1,650 (est.) | approved | modern, warm_minimalism | Round smoked-oak framed mirror; frame reads as solid wood. |
| CUS-FLR-MOD-070 | Square floor cushion, boucle, 70 cm | modern, warm_contemporary | majlis, living | 0.72 x 0.72 x 0.22 | 0.82 MB | 560 (est.) | approved | organic_modern, warm_minimalism, modern | Boucle floor cushion with a soft crown; convincing. |
| CUS-MSN-MOD-060 | Masnad armrest wedges, charcoal, pair | modern | majlis, living | 0.52 x 0.50 x 0.30 | 0.65 MB | 820 (est.) | approved | modern, minimalist, gulf_modern, arab_contemporary | Plain charcoal masnad pair; same proven builder as the Sadu version. |
| DEC-BLK-MOD-018 | Block incense burner, cast concrete with brass bowl and lid | modern | majlis, living, entrance | 0.12 x 0.12 x 0.18 | 0.61 MB | 420 (est.) | approved | brutalist, modern_luxury, gulf_modern, modern | Concrete block mabkhara with brass bowl and domed lid; reads as a real product. |
| TRY-SRV-MOD-045 | Serving tray, smoked oak with black loop handles, 45 cm | modern | majlis, living, dining | 0.48 x 0.30 x 0.05 | 0.56 MB | 360 (est.) | approved | loft, industrial, modern | Rimmed smoked-oak tray with steel loop handles; convincing. |
| CFS-THS-MOD-034 | Arabic coffee service: matte black flask with four finjan cups on a round tray | modern | majlis, living | 0.34 x 0.34 x 0.29 | 0.71 MB | 480 (est.) | approved | modern | Matte black flask, four finjan cups on a round oak tray; cups are plain (no rim detail). |
| CUS-BED-MOD-065 | Bed cushion trio: two 65 cm shams and a lumbar | modern | master_bedroom | 0.76 x 0.52 x 0.67 | 0.56 MB | 620 (est.) | approved | modern | Bed styling trio reads correctly in fog, oat and charcoal. |
| THR-WOL-MOD-060 | Wool bed throw, charcoal, 140 x 220 cm (folded) | modern | master_bedroom, living | 0.60 x 0.41 x 0.11 | 0.70 MB | 640 (est.) | approved | modern | Folded charcoal wool throw; plain but correct. |
| NST-RND-MOD-040 | Child's bedside with open niche and drawer, rounded corners | modern, scandinavian | children_bedroom | 0.40 x 0.36 x 0.45 | 0.54 MB | 690 (est.) | approved | scandinavian, warm_minimalism, contemporary, modern | Rounded white child's bedside with oak drawer and plinth; clean and safe-looking. |
| RUG-RND-MOD-160 | Round herringbone wool rug, grey, 160 cm | modern, scandinavian | children_bedroom, living, master_bedroom | 1.60 x 1.60 x 0.01 | 0.60 MB | 1,350 (est.) | approved | modern, scandinavian | Round flat-weave rug; the herringbone texture reads very pale at catalogue distance. |
| RUG-STP-MOD-140 | Striped flat-weave kids' rug, 140 x 200 cm | modern, scandinavian | children_bedroom | 1.40 x 2.00 x 0.01 | 0.47 MB | 780 (est.) | approved | modern, scandinavian | Striped kids' flat-weave rug; correct. |
| CUS-KID-MOD-040 | Kids' cushion trio: mustard, sage and sky | modern, scandinavian | children_bedroom | 0.51 x 0.49 x 0.42 | 0.59 MB | 260 (est.) | approved | modern, scandinavian | Mustard, sage and sky cushions; cheerful and correct for a child's room. |
| TRL-RND-MOD-070 | Serving trolley, black tube frame with smoked-oak shelves | modern | dining, majlis, living | 0.78 x 0.44 x 0.81 | 0.67 MB | 1,650 (est.) | approved | loft, industrial, modern | Bent-tube trolley with two rimmed oak shelves, castors and glides. |
| WSC-DSC-MOD-030 | Disc wall light, opal halo, 30 cm | modern | dining, living, entrance, majlis | 0.30 x 0.06 x 0.30 | 0.38 MB | 520 (est.) | approved | modern | Opal disc in a black ring off the wall; reads as a halo wall light. |
| BWL-LOW-MOD-040 | Wide low centrepiece bowl, cast concrete, 40 cm | modern | dining, entrance, living | 0.40 x 0.40 x 0.09 | 0.38 MB | 340 (est.) | approved | brutalist, modern | Wide low concrete bowl; convincing. |
| CDL-CON-MOD-024 | Three cast candle holders with pillar candles | modern | dining, living, majlis | 0.30 x 0.15 x 0.24 | 0.47 MB | 240 (est.) | approved | modern | Three cast holders with pillar candles; convincing. |
| BEN-SLT-MOD-120 | Slatted shoe bench with seat pad, smoked oak, 120 cm | modern, warm_contemporary | entrance | 1.20 x 0.38 x 0.53 | 0.85 MB | 1,950 (est.) | approved | modern | Slatted shoe bench with seat pad; reads as a real entrance bench. |
| HKR-RAL-MOD-080 | Wall coat rail with shelf, black steel and smoked oak, 80 cm | modern | entrance, master_bedroom, children_bedroom | 0.80 x 0.24 x 0.27 | 0.59 MB | 590 (est.) | approved | loft, industrial, modern | Wood hat shelf over a black hook bar; correct. |
| WPN-VGR-MOD-120 | V-groove painted wall panel, 120 x 240 cm | modern | entrance, living, master_bedroom | 1.20 x 0.02 x 2.40 | 0.26 MB | 1,450 (est.) | approved | modern | Painted panel built from chamfered boards so the V-joints read; first version had invisible grooves and was rebuilt. |
| UMB-SQR-MOD-025 | Square umbrella stand, black steel, 52 cm | modern | entrance | 0.25 x 0.25 x 0.52 | 0.29 MB | 390 (est.) | approved | modern | Square steel umbrella stand with drip tray; clean. |
| TRY-LEA-MOD-030 | Leather catch-all tray, black, 30 cm | modern | entrance, master_bedroom, home_office | 0.32 x 0.22 x 0.04 | 0.88 MB | 210 (est.) | approved | modern_luxury, hotel_luxe, monochrome, dark_academia, modern | Black pebbled-leather valet tray with pinched corners and brass studs; the leather grain is coarser than a fine calf tray. |
| WSC-SQR-MOD-016 | Up-down square wall light, black, 16 cm | modern | entrance, living, dining | 0.09 x 0.13 x 0.16 | 0.29 MB | 380 (est.) | approved | modern | Square up-down light; reads as an extruded aluminium fitting. |
| SPR-PLT-MOD-030 | Shattaf on a square wall plate, matte black | modern | bathroom | 0.09 x 0.07 x 0.27 | 0.38 MB | 520 (est.) | approved | modern | Shattaf on a square plate with valve and holder; the hose hangs as a smooth loop (rebuilt twice to remove a kinked bend). |
| MXF-WAL-MOD-020 | Wall-mounted bath spout with mixer plate, matte black | modern | bathroom | 0.15 x 0.21 x 0.27 | 0.36 MB | 1,850 (est.) | approved | modern | Flat wall spout with separate round mixer plate; convincing. |
| HOK-BAR-MOD-030 | Robe hook bar with three pins, matte black | modern | bathroom, entrance, master_bedroom | 0.30 x 0.07 x 0.03 | 0.36 MB | 240 (est.) | approved | modern | Three-pin hook bar; convincing. |
| HMP-FEL-MOD-040 | Felt laundry hamper with lid, charcoal, 40 cm | modern, scandinavian | bathroom, master_bedroom, children_bedroom | 0.46 x 0.41 x 0.58 | 0.29 MB | 420 (est.) | approved | nordic_cabin, dark_academia, hygge, modern, scandinavian | Felt hamper with lid and tan tabs; felt texture reads well. |
| ACC-CST-MOD-030 | Bathroom counter set in cast stone resin: dispenser, tumbler and soap dish | modern | bathroom | 0.28 x 0.14 x 0.21 | 0.66 MB | 290 (est.) | approved | modern | Cast resin dispenser, tumbler and dish; convincing. |
| WLT-BAR-MOD-060 | Bathroom bar light over the mirror, opal and black, 60 cm | modern | bathroom | 0.62 x 0.08 x 0.04 | 0.39 MB | 640 (est.) | approved | modern | Opal bar light over a mirror; inner diffuser added so the tube reads opal, not clear. |
| NIC-WID-MOD-090 | Wide recessed shower niche with steel trims, 90 cm | modern | bathroom | 0.90 x 0.10 x 0.30 | 0.56 MB | 1,450 (est.) | approved | brutalist, modern | Long black-stone niche with black trims; convincing. |
| DSP-LEA-MOD-080 | Leather desk pad with oak pen tray, 80 cm | modern | home_office | 0.80 x 0.51 x 0.03 | 0.87 MB | 480 (est.) | approved | moody_modern, loft, modern, dark_academia | Leather desk pad with stitched edge and oak pen tray; plain but correct. |
| MAG-STL-MOD-031 | Pair of steel magazine files, black | modern | home_office, living | 0.21 x 0.25 x 0.31 | 0.67 MB | 230 (est.) | approved | modern | Steel magazine files with sloped fronts and periodicals. |
| WSC-GLB-MOD-018 | Small globe wall light on a short arm, black, for bedside or stairs | modern | master_bedroom, children_bedroom, entrance | 0.12 x 0.21 x 0.20 | 0.39 MB | 390 (est.) | approved | modern | Compact black globe sconce; convincing. |
| MIR-RCT-MOD-060 | Rounded-corner bathroom mirror, matte black frame, 60 x 90 cm | modern | bathroom, entrance | 0.60 x 0.03 x 0.90 | 0.32 MB | 690 (est.) | approved | modern | Matte black rounded-corner bathroom mirror; correct. |
