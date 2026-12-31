# Batch 59 review notes (futuristic K)

- 40 items built; 38 passed QA first time.
- POF-PRG x2 (puffy ring pouf): a design error in the builder. With Dm 0.60 and H 0.40 the torus tube radius (H/2 = 0.20 m) was larger than the ring radius (0.10 m), so the ring self-intersected, and the centre disc radius (R - 2r + 0.02) came out at -0.08 m, so the gloss slot vanished and the GLB did not match the .blend. Rebuilt as a lathed ring (inner radius 38% of R, 90 mm rounded section) around a gloss centre disc.
- TLP-PUF x2 and VAS-PUF-FUT-030: the `_puff` bevelled-box builder leaves faint facets in its crowned faces. Fabric hides them; opal glass and gloss ceramic show them. Rebuilt from a smooth superellipsoid. The puffy upholstered pieces (sofas, armchairs, beds, bath mat) keep `_puff`, since their fabric texture hides the facets.
- Each design ships in a white and a black colourway; these are pairs of one design, not separate designs.
