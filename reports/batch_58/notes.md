# Batch 58 review notes (futuristic J)

- 40 items built; 5 failed first time.
- BED-AEW x2 (aero-wing bed): declared an empty 'fabric' slot, so the build stopped. The bedside shelves also sat 5 cm in front of the headboard wings with nothing joining them; they now tie into the wings.
- TUB-AER-FUT-165 (aero bathtub): the hollowing boolean returned an empty mesh at 1.65 x 0.76 m, so only the 52 mm plinth exported (QA caught it: GLB did not match the .blend). Booleans with an 80 mm or 50 mm inner bevel failed; 40 mm works at both sizes. TUB-AER-FUT-175 rebuilt with the same value.
- RUG-PXF x2 (pixel-field rug): pixel squares clipped by the stepped edge left degenerate sliver faces. The pixel field is now kept 30 mm inside the edge and simplified, and a mesh cleanup removes the sliver triangles left by triangulating a field with many square holes (QA now 1-2 zero-area faces, under the 0.1% limit).
- WSC-AER x2: horizontal wall lights shown at mounting height zero. Approved.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.
