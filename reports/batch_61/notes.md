# Batch 61 review notes (futuristic M)

- 40 items built; 39 passed QA first time. Minimal-monolith family: seamless gloss blocks with fine reveal lines.
- RUG-SML-FUT-200 failed `no_degenerate_faces` (6 zero-area faces from triangulating the field around the crossing seam lines). A mesh cleanup (as for RUG-PXF in batch 58) left one sliver, which formed after the build joins the mesh. The cause is the T-junctions where seams cross, so the vertical seams now stop 30 mm short of each horizontal seam (dashed); 0 zero-area faces. Rebuilt.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.
