## About this batch

32 new modern builders in `tools/procedural/modern_b30.py` (cantilever and plywood-shell chairs,
stools, halo and tube wall lights, flush ceiling rings, ring chandelier, lantern, bowls, sculptures,
candle columns, clocks, trays, plinths, hooks, dressers, a steel vitrine, reeded cabinet, chest,
ottoman, tray table, bookcases, floating shelves, slat screen, channel headboard, floating dressing
table, backlit mirror). 8 of the 40 are second sizes or finishes of those builders.

## Fixes made before publishing

* BKC-GRD-MDR-080 crashed: the builder placed back panels in a third column that the 80 cm size does not have. Fixed and rebuilt.
* VNT-SLD-MDR-100 failed the normals check (11% of faces pointing inward at the bent-tube corners). The sled frame is now square bar. Rebuilt; passes.

## Photoreal shortfalls (plainly)

* **MIR-BKL-MDR-070**: the mirror renders as a flat pale sheet and the LED halo does not show. Marked needs_review. Mirrors in general look weak in the studio thumbnails; the mirror shader needs work across the library.
* **WSC-HLO / WSC-HLB**: the halo wall lights are shown switched off, so they read as plain discs.
* **CLG-SQR-MDR-045**: correct but reads as a plain stepped slab from the thumbnail angle.
* Cantilever chairs: the frame is modelled as round tube, which is correct, but the seat-to-frame join is simplified (no visible fixings).
