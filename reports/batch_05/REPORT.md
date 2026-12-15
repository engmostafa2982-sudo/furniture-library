# Batch 05: Children's bedroom, Scandinavian (40 items)

![thumbnails](thumbnails_batch05.png)

Sample room (items appended unchanged from their .blend files; floor, walls and skirting are scene props). Layout: `room_children_scandi.json`.

![room](room_children_scandi_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch05.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Five items failed the first run and were fixed before release:
  * The house-frame bed, cot, cloud shelf and cloud ceiling light all failed the normals ray test (overlapping or buried faces, plus a mis-filled concave cap). Fixes: the bed frame is now a boolean union, the cot slats are open-ended and sit in the rails, and the cloud outline is smoothed with the light's bevel moved to a modifier.
  * The wardrobe was 2 mm under the typical-height range and is now 1803 mm.
* Status: **38 approved, 2 needs review, 0 rejected**.
* Sections: decor 8, furniture 21, lighting 5, textiles 6. Sources: 39 procedural (owned geometry), 1 Poly Haven (CC0: rubber_duck_toy). Poly Haven had no other children's pieces in good enough condition (its rocking chair, stools and balls are worn or rustic scans).
* Style: **Scandinavian** (light oak, white lacquer, sage and blush paint, soft cotton colours). The forms are child-safe: rounded corners, no sharp hooks, round slats.
* New materials (11), all owned or derived from CC0. Catalogue now has 38 materials.
  * Four upholstery and bedding colours (sage, blush, sky, mustard), derived from ambientCG Fabric066 (CC0).
  * Three satin lacquer paints (white, sage, blush), owned.
  * A rainbow-arc rug design, owned.
  * Three children's prints (sun over hills, rainbow, mountains and moon), owned.
* New type codes: CRB cot, KCH kids' chair, KAR kids' armchair, PTB play table, STL stool, STG cube storage, TNT play tent, HKR peg rail, CNP bed canopy (see `docs/CONVENTIONS.md`). QA ranges added for them; bed height range widened to 1.9 m (bunk and house beds), desk height lowered to 0.55 m (kids' desks).
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Safety (design intent, not certification)

* **Cot (CRB-SLT-STR-060):** about 55 mm slat gaps; EN 716 requires 45-65 mm. Adjustable base, no footholds.
* **Bunk bed (BED-BNK-STR-090):**
  * Guard rails on all four sides of the upper berth, 300 mm above the deck, so at least 160 mm above a 120 mm mattress.
  * Upper berth for children aged 6 and over.
  * Designed to the key dimensions of EN 747-1.
* **Tall storage:** comes with an anti-tip wall fixing kit (wardrobe, dresser, book display, cube unit, bunk).
* **Curtain:** a cordless track is specified.
* **Toys:** EN 71 / EN 71-3 is stated as a purchase requirement.
* **Certification:** conformity to these standards and to the SASO children's-product rules is the manufacturer's to certify; the library models are design references.

## Photoreal shortfalls (stated plainly)

* **CUR-SGE-STR-140 curtain**: same ripple-fold generator as the earlier curtains. The folds are too regular and crisp, so it reads as CG close up.
* **CNP-WAL-CRV-150 bed canopy**: the two panels part correctly at the front. But the voile folds are too even, there is no gathering at the crown, and there is no variation in translucency. It needs a cloth simulation or a bought scan for close-ups.
* Approved, with minor notes:
  * Bunk bed: flat folded duvets rather than a drape.
  * Book display: shown empty.
  * Tent: canvas has no wrinkles at the poles.
  * Moon light: internal reflections at grazing angles.
  * Star cushion: one slightly lumpy tip.
  * Growth chart: marks only, no numerals.
  * Duck: size as modelled, a 300 mm jumbo duck.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
| BED-SGL-STR-090 | Solid oak single bed with round cut-out headboard, 90 x 190 | 1.22 x 2.09 x 0.80 | 0.95 MB | 1,900 (est.) | approved | Procedural (owned geometry). Clean solid-oak single bed; draped duvet and pillow read well. Duvet corners flare slightly at the foot. |
| BED-HSE-STR-090 | House-frame floor bed, solid pine-oak, 90 x 200 | 1.20 x 2.21 x 1.64 | 0.92 MB | 2,300 (est.) | approved | Procedural (owned geometry). House frame proportions and joinery read correctly; simple geometry suits the product. |
| BED-BNK-STR-090 | Bunk bed with ladder and guard rails, white and oak, 90 x 190 | 1.07 x 2.01 x 1.60 | 0.97 MB | 3,900 (est.) | approved | Procedural (owned geometry). Bunk with guard rails, ladder opening and oak ladder reads correctly. Bedding is a flat folded duvet (no drape), which suits a guarded berth. |
| CRB-SLT-STR-060 | Baby cot with round oak slats, white, 60 x 120 | 1.29 x 0.69 x 0.90 | 0.80 MB | 1,700 (est.) | approved | Procedural (owned geometry). Cot with round slats at 55 mm gaps; convincing. Certification (EN 716) is the maker's. |
| NST-KID-CRV-040 | Rounded kids' nightstand, sage, oak legs | 0.40 x 0.39 x 0.46 | 0.54 MB | 520 (est.) | approved | Procedural (owned geometry). Rounded painted case with an open niche; reads as a real product. |
| WRD-ARC-CRV-100 | Arched kids' wardrobe, two doors, 100 cm | 1.00 x 0.58 x 1.80 | 0.79 MB | 2,600 (est.) | approved | Procedural (owned geometry). Arched wardrobe with two arched doors; clean lacquer read. |
| DRS-CHG-STR-090 | Four-drawer dresser with changing-top rail, 90 cm | 0.90 x 0.54 x 0.86 | 0.87 MB | 1,900 (est.) | approved | Procedural (owned geometry). Dresser with changing rail; good. |
| BKC-LDG-STR-080 | Front-facing book display, four ledges, oak | 0.80 x 0.29 x 1.01 | 0.52 MB | 690 (est.) | approved | Procedural (owned geometry). Front-facing book ledge; good. Shown empty (no books). |
| STG-CUB-STR-106 | Cube storage unit 3 x 2 with fabric bins | 1.06 x 0.37 x 0.75 | 0.87 MB | 750 (est.) | approved | Procedural (owned geometry). Cube unit with soft bins; good. |
| BEN-TOY-STR-090 | Toy chest bench with cushion, 90 cm | 0.92 x 0.43 x 0.47 | 0.75 MB | 890 (est.) | approved | Procedural (owned geometry). Toy chest bench with welted pad; good. |
| SHF-CLD-CRV-062 | Cloud wall shelf, white | 0.62 x 0.12 x 0.36 | 0.45 MB | 180 (est.) | approved | Procedural (owned geometry). Cloud shelf; good. |
| SHF-HSE-STR-040 | House-shaped wall shelf, oak | 0.40 x 0.12 x 0.52 | 0.21 MB | 160 (est.) | approved | Procedural (owned geometry). House shelf; good. |
| HKR-PEG-STR-060 | Oak peg rail, four pegs, 60 cm | 0.60 x 0.10 x 0.09 | 0.25 MB | 120 (est.) | approved | Procedural (owned geometry). Peg rail; good. |
| DSK-KID-STR-100 | Kids' desk with drawer, oak, 100 cm | 1.00 x 0.55 x 0.64 | 0.52 MB | 1,100 (est.) | approved | Procedural (owned geometry). Kids' desk; good. |
| KCH-WOD-CRV-036 | Kids' oak chair with curved back rail | 0.36 x 0.36 x 0.61 | 0.31 MB | 320 (est.) | approved | Procedural (owned geometry). Kids' chair; good. Back rail is a simple bent plank. |
| PTB-RND-CRV-060 | Round play table, 60 cm | 0.60 x 0.60 x 0.46 | 0.52 MB | 420 (est.) | approved | Procedural (owned geometry). Play table; good. |
| STL-KID-CRV-028 | Kids' three-leg stool, 28 cm | 0.28 x 0.28 x 0.28 | 0.48 MB | 150 (est.) | approved | Procedural (owned geometry). Three-leg stool; good. |
| STL-STP-STR-040 | Two-step stool with hand-hold, birch and oak | 0.40 x 0.37 x 0.40 | 0.51 MB | 260 (est.) | approved | Procedural (owned geometry). Step stool; good. |
| KAR-TUB-CRV-050 | Kids' tub armchair, upholstered | 0.50 x 0.45 x 0.56 | 0.86 MB | 650 (est.) | approved | Procedural (owned geometry). Kids' tub armchair; upholstery reads well at this scale. |
| TNT-PLY-STR-110 | A-frame play tent with floor mat | 1.17 x 1.26 x 1.42 | 0.73 MB | 590 (est.) | approved | Procedural (owned geometry). A-frame tent reads correctly; canvas is smooth with a gentle sag but has no wrinkles at the poles. |
| POF-RND-CRV-050 | Round upholstered pouf, 50 cm | 0.51 x 0.51 x 0.39 | 0.83 MB | 380 (est.) | approved | Procedural (owned geometry). Round pouf with welts; good. |
| PND-LAN-CRV-050 | Ribbed fabric sphere lantern pendant, 50 cm | 0.50 x 0.50 x 1.08 | 0.84 MB | 350 (est.) | approved | Procedural (owned geometry). Sphere lantern pendant; ribs are subtle. |
| TLP-MSH-CRV-024 | Mushroom table lamp, opal glass | 0.24 x 0.24 x 0.30 | 0.36 MB | 260 (est.) | approved | Procedural (owned geometry). Mushroom lamp; good. |
| WSC-MOO-CRV-030 | Crescent moon wall light, 30 cm | 0.26 x 0.05 x 0.30 | 0.49 MB | 290 (est.) | approved | Procedural (owned geometry). Moon wall light; opal acrylic shows some internal reflections at grazing angles. |
| CLG-CLD-CRV-056 | Cloud ceiling light, opal | 0.56 x 0.30 x 0.09 | 0.36 MB | 480 (est.) | approved | Procedural (owned geometry). Cloud ceiling light; good. |
| TLP-NGT-CRV-012 | Globe night light on oak base | 0.12 x 0.12 x 0.15 | 0.35 MB | 140 (est.) | approved | Procedural (owned geometry). Globe night light; good. |
| RUG-RBW-STR-200 | Rainbow arcs cotton rug, 140 x 200 | 1.40 x 2.00 x 0.01 | 0.56 MB | 650 (est.) | approved | Procedural (owned geometry). Rainbow rug with the owned texture; flat pile, no fibre displacement (same as other library rugs). |
| CUR-SGE-STR-140 | Blackout curtain, sage, ripple fold, 140 x 260 | 1.41 x 0.19 x 2.61 | 0.86 MB | 620 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Same procedural ripple-fold curtain as CUR-CHR-STR-140: folds are too regular and stiff, no cloth simulation. Usable for layout; not photoreal close up. |
| CUS-CLD-CRV-048 | Cloud-shaped cushion | 0.49 x 0.16 x 0.30 | 0.62 MB | 120 (est.) | approved | Procedural (owned geometry). Cloud cushion; soft crowned form reads well. |
| CUS-STR-CRV-044 | Star-shaped cushion | 0.36 x 0.15 x 0.35 | 0.70 MB | 110 (est.) | approved | Procedural (owned geometry). Star cushion; one tip slightly lumpy from remeshing, not visible at room scale. |
| CNP-WAL-CRV-150 | Wall-mounted bed canopy, cotton voile | 1.52 x 0.51 x 2.20 | 0.97 MB | 340 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Voile canopy is procedural: panels part correctly, but the folds are too regular and the fabric has no gathering at the crown or translucency variation. Needs a cloth-simulated or scanned model for close-ups. |
| BSK-FAB-CRV-036 | Quilted fabric storage basket, 36 cm | 0.43 x 0.37 x 0.31 | 0.71 MB | 140 (est.) | approved | Procedural (owned geometry). Fabric basket; quilting is in the texture only. |
| ART-SUN-STR-040 | Framed kids' print: sun over hills, 30 x 40 | 0.44 x 0.03 x 0.54 | 0.22 MB | 220 (est.) | approved | Procedural (owned geometry). Framed print with an owned library artwork; glazing tints the mount slightly. |
| ART-RBW-STR-040 | Framed kids' print: rainbow, 30 x 40 | 0.44 x 0.03 x 0.54 | 0.22 MB | 220 (est.) | approved | Procedural (owned geometry). Framed print; as above. |
| ART-MNT-STR-040 | Framed kids' print: mountains and moon, 30 x 40 | 0.44 x 0.03 x 0.54 | 0.22 MB | 220 (est.) | approved | Procedural (owned geometry). Framed print; as above. |
| MIR-WAV-CRV-060 | Wavy-edge kids' wall mirror, acrylic, 60 cm | 0.59 x 0.03 x 0.59 | 0.48 MB | 280 (est.) | approved | Procedural (owned geometry). Wavy mirror; good. |
| DEC-GRW-STR-150 | Oak growth chart, 150 cm | 0.16 x 0.02 x 1.50 | 0.42 MB | 190 (est.) | approved | Procedural (owned geometry). Growth chart; marks are geometry, without numerals. |
| DEC-BLK-STR-035 | Wooden building blocks, set of 14 | 0.37 x 0.18 x 0.20 | 0.99 MB | 120 (est.) | approved | Procedural (owned geometry). Blocks; good. |
| DEC-RNB-CRV-034 | Wooden stacking rainbow, six arches | 0.34 x 0.04 x 0.17 | 0.96 MB | 140 (est.) | approved | Procedural (owned geometry). Stacking rainbow; good. |
| DEC-DUK-CRV-030 | Jumbo rubber duck | 0.21 x 0.30 x 0.29 | 0.27 MB | 60 (est.) | approved | Poly Haven CC0 scan/model. Poly Haven CC0 scanned-quality model; size as modelled (jumbo duck). |
