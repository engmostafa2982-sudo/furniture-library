## About this batch

21 new builders in `tools/procedural/modern_b36.py` (beds, nightstands, a glass-door wardrobe,
dressing tables, bed-end benches, pendants, a glass-dome lamp, swing-arm wall lights, line arc
floor lamps, mirrors, wire and plaster art, sculptures, a book stack, tube lanterns) and 19 second
sizes or finishes of them.

## Fixes before publishing

* BED-CNP canopy beds (2) failed the orientation check as symmetric four-posters; redesigned as half-testers with the top frame over the head end only, then rebuilt and passed.
* ART-WIR wire art (2) failed the normals check where the wire crossed itself and turned sharply; redrawn as a smooth wave, rebuilt and passed.

## Photoreal shortfalls (plainly)

* MIR-ORG frameless organic mirrors (2): faceted outline and almost invisible glass edge. Marked needs_review.
* BKS-STK decor books: read as stone slabs, with no page block or spine. Marked needs_review.
* Bedding is the library's simple soft-box set: no cloth folds.
