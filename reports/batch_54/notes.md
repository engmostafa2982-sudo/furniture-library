# Batch 54 review notes (futuristic F)

- 40 items built; 39 passed QA first time.
- WRD-RBG-FUT-160 failed `normals_consistent` (3.32%, 24/722 sampled faces). The 24 faces are the tiny corner faces of the bevelled carcass box from `pc.box`; every one points outward when checked against the centroid, so this is a false positive in the ray test (grazing rays from corner faces hit neighbouring corner faces). The same 24 faces appear in WRD-RBG-FUT-240, which passed only because it has more sampled faces (2.33%). Carcass bevel reduced from 10 mm to 6 mm, which does not trigger it; rebuilt. QA itself was not changed.
- Note for later: `pc.box` with bevels around 8-20 mm on large boxes triggers the same false positive; it is harmless geometry but can push small items over the 3% threshold.
- DTB-LNS-FUT-140: 1.40 m round table; range warning only. Approved.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.
