# Batch 56 review notes (futuristic H)

- 40 items built; 8 failed `normals_consistent` (BKB-CPS x2, DSK-BRG x2, DRU-PDR x2, SBD-STP x2).
- Root cause (shared): `pc.box` with a bevel leaves 24 non-planar quads at the corners. They face outward, but the QA ray test from a non-planar quad can hit the other triangle of the same quad from behind, so each bevelled box counted 24 'inward' faces. The b54 wardrobe failure was the same thing. Fixed at the source: `pc.box` now splits non-planar faces into triangles (`tri_nonplanar`), which leaves the shape and shading unchanged. Builders that use `pc.box` from now on get this fix; items already published are not rebuilt.
- BKB-CPS x2 (capsule bunk): the safety rails were also swept around sharp 90-degree corners, so the 16 mm tube pinched into itself at each bend. Bends now have a 30 mm radius.
- MJA-PBL-FUT-060 (majlis armrest): an 80 mm bevel on a 280 mm wide organic outline tore at the pointed ends. Changed to a rounded-rectangle bolster with a 50 mm bevel.
- KCH-EAR x2 (kids' chair): two round ears on a round head is close to a well-known trademarked cartoon silhouette. Changed to soft pointed cat ears, and updated the spec text in both languages.
- BEN-CPB-FUT-200: width warning only (2.0 m bench). Approved.
- WSC-STB x2: horizontal wall bars shown at mounting height zero by convention. Approved.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.
