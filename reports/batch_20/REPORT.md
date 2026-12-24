# Batch 20: The Classic family (40 items)

The second family batch. It fills the three classic groups on the Archifai site that had no pieces:
* **Royal and palatial:** baroque, rococo, empire and Italian classic (16 items).
* **English classic:** Victorian, Georgian, Regency and colonial (11 items).
* **Art schools:** Art Deco (6), Art Nouveau (3), postmodern (2) and neoplastic / De Stijl (2).

The library has no royal, Victorian or Deco style tag. Following your rule (at least one of the six names), these pieces carry `modern_classic`, the nearest of the six. Deco pieces also carry `modern`. Postmodern and neoplastic pieces carry `modern`.

![thumbnails](thumbnails_batch20.png)

The sample room is a royal living room, 5.6 x 5.0 x 3.2 m, with 11 placements (11 different items) from this batch. It has a white marble floor and duck-egg walls, and the pieces are appended unchanged from their .blend files. Layout: `room_living_royal.json`.

![room](room_living_royal_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch20.png)

## Result

* Status: **38 approved, 2 need review, 0 rejected**.
* Automated check: 40/40 passed in the end.
  * The gilt fauteuil first failed the normals check: its oval back pad had a bevel too deep for its thickness, and its arm scroll eye folded over itself. Both were rebuilt.
* Plausibility ranges in `tools/qa_check.py` widened after checking real products:
  * sleigh-bed length to 2.5 m;
  * gueridon / centre-table height to 0.76 m, and butler's tray width to 0.8 m;
  * high-back dining chair to 1.15 m;
  * display column height to 1.2 m;
  * planter's chair (arms extended) depth to 1.45 m.
* Sections: decor 6, furniture 26, lighting 4, textiles 4.
* Sources: all 40 procedural (owned geometry).
  * 36 come from new builders in `tools/procedural/classic_family.py`.
  * 4 reuse proven builders with new finishes: the Chesterfield, the two cushion trios and the rug body.
* Changes after visual review (affected items rebuilt and checked again):
  * **Royal chairs and sofa:** the first arms were thin round tubes and read as brass tube furniture. They are now carved show-wood arms (one flat carved profile with a scroll end). Stray back posts were removed and the back frames are wider.
  * **Shell chair:** the fan bevel was wider than the wedges and folded over itself. Each channel is now a padded tube that widens outward.
  * **Convex mirror:** it read as a ship's porthole. It now has an ebonised slip, a moulded outer edge and the balls set in a cove.
  * **Art Nouveau mirror:** the first crown tendrils looked like ears, and the second version lost its frame face. It is now a solid carved frame with pointed leaves at the shoulders and base.
  * **Crests:** the fan rays stuck out beyond the outline. They became a scalloped edge with C-scrolls.
  * **Mahogany:** re-toned darker after it rendered pink. All mahogany pieces were rebuilt.
  * **Damask and brocade:** repeat reduced from 64 to 45 cm.
  * **Others:** larger crystals on the chandelier; the desk leather now sits on the top, not inside it; the dining-table feet no longer dip below the floor.
* New materials (17). The catalogue now has 147 materials.
  * Derived, re-toned CC0 ambientCG sets (`tools/derive_textures.py`):
    * mahogany (Wood066);
    * burgundy and powder-blue velvet (Fabric084);
    * oxblood leather (Leather029).
  * Owned textures (`tools/make_owned_textures.py`):
    * gold leaf;
    * burgundy damask and ivory-gold brocade;
    * tartan;
    * signal red, primary yellow, primary blue and duck-egg paints;
    * leaded stained glass;
    * cut crystal;
    * floral wallpaper;
    * an Aubusson-style rug design and an Art Deco rug design.
  * The tartan sett, the damask, the brocade and both rugs are original patterns.
* Style guide and site taxonomy updated:
  * Royal now maps to `modern_classic`. Baroque, rococo, empire and Italian classic moved from "none" to "near".
  * Victorian, Georgian, Regency and colonial moved to "near".
  * Art Deco moved to "near". Art Nouveau, postmodern and De Stijl moved to "base", with 2 to 3 pieces each; postmodern and De Stijl map to `modern`.
  * New golds, damask, mahogany and similar materials were added to the `modern_classic` palette, and to the avoid lists of Scandinavian, warm contemporary and bohemian.
  * One recorded exception: the planter's chair keeps its cane, which is the colonial signature.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Gilded and carved pieces are priced as carved beech with water gilding, made to order.

## Installation and use notes (design intent)

* **Gilding:**
  * Real water gilding is costly and delicate.
  * Most Saudi suppliers use gold-leaf imitation (Dutch metal) or gold paint with a lacquer coat. That is cheaper but tones differently; ask the supplier which one.
  * Do not use water or alcohol cleaners on gilding.
* **Crystal chandelier:**
  * About 18 to 25 kg. Fix it to the slab with a hook rated for 5 times the weight, not to the gypsum ceiling.
  * It needs a ceiling height of at least 3.0 m. Choose the drop to leave 2.1 m clear underneath.
  * It uses E14 candle bulbs, warm white 2700 K, on a dimmer.
* **Marble column and dining table:**
  * The column is about 95 kg and the table top about 180 kg. Check the floor and the access route.
  * Seal the marble against coffee and oil.
* **Tall pieces:** fix the bookcase and the De Stijl grid to the wall. The bookcase is 2.2 m tall.
* **Stained-glass lamp:** use 2 x E14 LED bulbs (not incandescent), so the cames do not heat.
* **Leather:** aniline leather marks and patinas. If you want low maintenance, specify a pigmented (protected) leather.

## Photoreal shortfalls (stated plainly)

* **Held for review (2):**
  * **MIR-CRS-ROY-110, crested gilt mirror:** the frame is fine, but the crest reads as a smooth lump, not carved shell-and-scroll work. Either it needs a sculpted crest, or the mirror can be offered without a crest, as a plain moulded gilt mirror.
  * **RUG-AUB-ROY-250, Aubusson-style rug:** the drawn pattern reads simple and graphic, not the dense floral of a real Aubusson. It needs a richer pattern, or a licensed rug design.
* **The main gap across the royal pieces:** carving is suggested by modelled outlines, scrolls, beads and rosettes, not sculpted acanthus. At room scale they read as royal pieces. In close-ups they are less rich than real hand carving. True palace-level carving needs sculpted models: either a licensed scan library, or sculpting by hand, which takes days per piece.
* **The damask and brocade figures are simple:** a flower, leaves and an ogee. A real jacquard is denser. They read correctly on furniture at room scale.
* **Gold leaf:** a uniform burnished gilt. Real gilding shows more wear and red bole at the edges.
* **Not modelled:** cabinet and drawer interiors, bulb filaments and chandelier wiring.

## Items

| Code | Item | Styles | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|---|
| ARM-FTL-ROY-068 | Royal armchair, gilded carved frame, oval back, ivory-gold brocade | modern_classic | 0.67 x 0.75 x 1.01 | 0.30 MB | 6,800 (est.) | approved | Procedural (owned geometry). Gilt fauteuil with an oval brocade back, shell crest, serpentine rail and cabriole legs; the arms are now carved show-wood with scrolls, so it reads as a carved royal chair. Carving is suggested by outlines and rosettes, not sculpted acanthus. |
| ARM-ARC-ROY-068 | Rococo armchair, duck-egg painted frame, arched back, powder-blue velvet | modern_classic | 0.67 x 0.75 x 1.01 | 0.90 MB | 5,600 (est.) | approved | Procedural (owned geometry). Duck-egg painted rococo armchair with arched powder-blue back reads as a real painted French-style chair; same carving limit as the gilt one. |
| SOF-CNP-ROY-210 | Royal canape sofa, gilded carved frame, burgundy damask, 210 cm | modern_classic | 2.09 x 0.88 x 1.09 | 0.29 MB | 16,500 (est.) | approved | Procedural (owned geometry). Gilt canape with serpentine crest, damask back and seat, carved arms and six cabriole legs reads as a royal sofa; the damask figure is simple. |
| BEN-CAB-ROY-110 | Royal bench on cabriole legs, gilded, damask seat, 110 cm | modern_classic | 1.10 x 0.43 x 0.49 | 0.95 MB | 4,300 (est.) | approved | Procedural (owned geometry). Welted damask bench on carved aprons and cabriole legs reads as a real royal bench. |
| CNS-GLT-ROY-130 | Gilded console with white marble top, 130 cm | modern_classic | 1.30 x 0.45 x 0.86 | 0.99 MB | 7,800 (est.) | approved | Procedural (owned geometry). Gilt console with marble top, carved apron, cabriole legs and X-stretcher with urn reads correctly. |
| MIR-CRS-ROY-110 | Gilded overmantel mirror with carved crest, 110 x 140 cm | modern_classic | 1.10 x 0.07 x 1.43 | 0.80 MB | 4,200 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The stepped gilt frame with bead and rosettes is right, but the crest reads as a smooth lump rather than carved shell-and-scroll work. Either a sculpted crest is needed or the mirror should be offered without one. |
| PND-CHD-ROY-090 | Crystal chandelier, twelve candle arms, gilded, 90 cm | modern_classic | 0.88 x 0.88 x 1.48 | 0.39 MB | 9,800 (est.) | approved | Procedural (owned geometry). Two-tier gilt candle-arm chandelier with crystal festoons and drops reads as a crystal chandelier at room scale; it is lighter and sparser than a real palace chandelier (fewer drops). |
| DRS-BMB-ROY-110 | Bombe commode, duck-egg painted, marble top, gilt mounts | modern_classic | 1.10 x 0.56 x 0.86 | 0.72 MB | 8,900 (est.) | approved | Procedural (owned geometry). Painted bombe commode with gilt bails, escutcheons, sabots and marble top reads correctly; the bombe swell is gentle. |
| BED-SLG-ROY-180 | Empire sleigh bed, mahogany with gilt mounts, 180 x 200 | modern_classic | 1.94 x 2.41 x 1.14 | 0.43 MB | 14,500 (est.) | approved | Procedural (owned geometry). Mahogany sleigh bed with outward scrolls, gilt rosette mounts and plinth feet reads as a real Empire bed. |
| STB-GRD-ROY-060 | Empire gueridon, marble top on mahogany column, 60 cm | modern_classic | 0.61 x 0.61 x 0.73 | 0.87 MB | 3,600 (est.) | approved | Procedural (owned geometry). Marble-topped mahogany gueridon on a triangular plinth with gilt ball feet reads correctly. |
| DTB-PED-ROY-240 | Italian classic dining table, marble on twin pedestals, 240 cm | modern_classic | 2.40 x 1.10 x 0.76 | 0.78 MB | 18,500 (est.) | approved | Procedural (owned geometry). Marble top on twin turned pedestals with scroll feet reads as a classic pedestal dining table; the pedestals are turned, not carved. |
| DCH-ROY-ROY-052 | Royal dining chair, carved walnut, damask back and seat | modern_classic | 0.51 x 0.63 x 1.10 | 0.23 MB | 2,900 (est.) | approved | Procedural (owned geometry). High-back damask dining chair with carved crest and cabriole front legs reads correctly. |
| CDL-CND-ROY-055 | Gilded five-light candelabra with ivory candles | modern_classic | 0.31 x 0.31 x 0.57 | 0.51 MB | 1,100 (est.) | approved | Procedural (owned geometry). Gilt five-light candelabra reads correctly; the arms are plain round section. |
| PED-COL-ROY-110 | Fluted marble display column, 110 cm | modern_classic | 0.36 x 0.36 x 1.10 | 0.58 MB | 3,400 (est.) | approved | Procedural (owned geometry). Fluted white-marble display column with gilt astragal reads correctly. |
| CUS-DMS-ROY-050 | Damask cushion trio: two squares and a bolster | modern_classic | 1.05 x 0.45 x 0.51 | 0.88 MB | 650 (est.) | approved | Procedural (owned geometry). Damask squares and brocade bolster read correctly; the damask figure is simpler than a real jacquard. |
| RUG-AUB-ROY-250 | Aubusson-style flat-weave rug, cream and dusty rose, 250 x 350 | modern_classic | 2.50 x 3.50 x 0.01 | 0.34 MB | 5,200 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: The geometry is fine, but the drawn Aubusson-style pattern reads simple and graphic, not the dense floral of a real Aubusson. It needs a richer pattern (or a licensed rug design) before it is client-ready. |
| SOF-CHS-ENG-220 | Chesterfield sofa, oxblood leather, 220 cm | modern_classic | 2.20 x 0.93 x 0.76 | 0.54 MB | 15,800 (est.) | approved | Procedural (owned geometry). Oxblood leather Chesterfield with deep buttoning and rolled arms reads correctly. |
| ARM-WNG-ENG-080 | Wingback armchair, tartan wool, cabriole legs | modern_classic | 0.85 x 0.92 x 1.10 | 0.96 MB | 5,400 (est.) | approved | Procedural (owned geometry). Tartan wingback with shaped wings, rolled arms and cabriole legs reads as a real English wing chair. |
| BKC-BRK-ENG-180 | Victorian breakfront bookcase, mahogany, glazed, 180 cm | modern_classic | 1.80 x 0.48 x 2.20 | 0.86 MB | 16,000 (est.) | approved | Procedural (owned geometry). Mahogany breakfront bookcase with glazing bars, panelled base and cornice reads correctly. |
| DSK-PED-ENG-150 | Georgian pedestal desk, mahogany with leather inset, 150 cm | modern_classic | 1.50 x 0.77 x 0.76 | 0.63 MB | 11,500 (est.) | approved | Procedural (owned geometry). Mahogany pedestal desk with leather inset, graduated drawers and brass bails reads correctly. |
| DCH-SBR-ENG-048 | Regency sabre-leg chair, mahogany, burgundy seat | modern_classic | 0.50 x 0.61 x 0.84 | 0.99 MB | 2,400 (est.) | approved | Procedural (owned geometry). Regency sabre-leg chair with brass-lined top rail reads correctly. |
| ARM-PLN-ENG-066 | Colonial planter's chair, teak and cane | modern_classic, warm_contemporary | 0.74 x 1.36 x 0.86 | 0.74 MB | 3,900 (est.) | approved | Procedural (owned geometry). Teak and cane planter's chair with extending arms reads correctly; the seat frame is simple. |
| STB-BTL-ENG-076 | Butler's tray table, mahogany on folding stand | modern_classic | 0.76 x 0.54 x 0.52 | 0.64 MB | 1,900 (est.) | approved | Procedural (owned geometry). Mahogany butler's tray on a folding X stand with straps reads correctly. |
| FLP-LIB-ENG-155 | Library floor lamp, reeded brass, pleated shade | modern_classic | 0.43 x 0.43 x 1.57 | 0.90 MB | 2,300 (est.) | approved | Procedural (owned geometry). Reeded brass library lamp with pleated shade reads correctly. |
| POF-BTN-ENG-056 | Victorian buttoned pouf, tartan wool | modern_classic | 0.59 x 0.59 x 0.43 | 0.78 MB | 1,800 (est.) | approved | Procedural (owned geometry). Buttoned tartan pouf reads correctly; the skirt pleats are a little regular and the buttons small. |
| CUS-TRT-ENG-050 | Tartan cushion trio: two squares and a bolster | modern_classic | 1.05 x 0.45 x 0.51 | 0.92 MB | 550 (est.) | approved | Procedural (owned geometry). Tartan squares and burgundy bolster read correctly. |
| MIR-CNV-ENG-060 | Regency convex mirror, gilded ball frame, 60 cm | modern_classic | 0.63 x 0.06 x 0.71 | 0.71 MB | 2,100 (est.) | approved | Procedural (owned geometry). Convex mirror with ebonised slip, gilt cove and balls reads as a Regency convex mirror; the glass dome reflects plainly in a studio render. |
| ARM-SHL-DCO-080 | Art Deco shell chair, emerald velvet channels, brass plinth | modern_classic, modern | 0.98 x 0.73 x 0.80 | 0.63 MB | 6,200 (est.) | approved | Procedural (owned geometry). Emerald shell chair with nine padded channels on a brass plinth reads as an Art Deco scallop chair. |
| SBD-FAN-DCO-180 | Art Deco sideboard, piano black with brass sunray inlay, 180 cm | modern_classic, modern | 1.82 x 0.51 x 0.80 | 0.49 MB | 9,800 (est.) | approved | Procedural (owned geometry). Piano-black sideboard with brass sunray inlay and stepped brass plinth reads correctly. |
| CTB-DRM-DCO-100 | Art Deco cocktail table, piano black and reeded brass, 100 cm | modern_classic, modern | 1.01 x 1.01 x 0.40 | 0.70 MB | 5,600 (est.) | approved | Procedural (owned geometry). Lacquered drum cocktail table with brass reeds reads correctly. |
| PND-TRD-DCO-052 | Art Deco tiered pendant, opal glass and brass, 52 cm | modern_classic, modern | 0.53 x 0.53 x 0.92 | 0.31 MB | 3,200 (est.) | approved | Procedural (owned geometry). Tiered opal-glass and brass pendant reads correctly. |
| MIR-FAN-DCO-090 | Art Deco fan mirror, bevelled segments and brass fillets | modern_classic, modern | 0.90 x 0.03 x 1.15 | 0.67 MB | 3,800 (est.) | approved | Procedural (owned geometry). Arched mirror with bevelled sunray segments and brass fillets reads correctly at room scale; in a studio render the segments are subtle. |
| RUG-DCO-DCO-200 | Art Deco rug, navy with gold fans, 200 x 300 | modern_classic, modern | 2.00 x 3.00 x 0.01 | 0.13 MB | 4,200 (est.) | approved | Procedural (owned geometry). Navy and gold Deco rug reads correctly. |
| CNS-WHP-NVO-120 | Art Nouveau console, walnut whiplash stems, 120 cm | modern_classic | 1.20 x 0.41 x 0.80 | 0.69 MB | 6,400 (est.) | approved | Procedural (owned geometry). Walnut console with whiplash stems, undulating apron and pill shelf reads as Art Nouveau. |
| TLP-STG-NVO-040 | Leaded stained-glass dome lamp, bronze base | modern_classic, bohemian | 0.41 x 0.41 x 0.61 | 0.84 MB | 2,600 (est.) | approved | Procedural (owned geometry). Leaded stained-glass dome lamp on a bronze base reads correctly. |
| MIR-ORG-NVO-070 | Art Nouveau mirror, organic carved walnut frame | modern_classic, bohemian | 0.67 x 0.04 x 1.04 | 0.36 MB | 2,200 (est.) | approved | Procedural (owned geometry). Organic walnut mirror with carved leaves along the shoulders and base reads as Art Nouveau. |
| STB-COL-PMO-046 | Postmodern column side table, blush and teal | modern, modern_classic | 0.46 x 0.46 x 0.56 | 0.81 MB | 1,900 (est.) | approved | Procedural (owned geometry). Blush column table with teal torus and marble top reads as a postmodern piece. |
| DCH-ARC-PMO-056 | Postmodern arch chair, teal frame, blush back | modern | 0.57 x 0.55 x 0.93 | 0.79 MB | 2,200 (est.) | approved | Procedural (owned geometry). Teal and blush arch chair reads as a postmodern piece. |
| BKC-GRD-NPL-120 | Primary-colour grid bookcase, black frame, 120 cm | modern | 1.33 x 0.35 x 1.60 | 0.25 MB | 4,800 (est.) | approved | Procedural (owned geometry). Black grid bookcase with primary panels reads as a neoplastic piece. |
| STB-PLN-NPL-045 | Primary-plane side table, red, yellow and blue | modern | 0.47 x 0.45 x 0.45 | 0.93 MB | 1,600 (est.) | approved | Procedural (owned geometry). Primary-plane side table reads as a neoplastic piece. |
