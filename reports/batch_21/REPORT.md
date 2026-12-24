# Batch 21: The Arabic family (40 items)

The third family batch. It covers the four Arabic groups on the Archifai site:
* **Saudi heritage:** Asiri Al-Qatt, Hijazi rawashin, AlUla sandstone and palm, Bedouin Sadu, Najdi plaster (13 items).
* **Gulf:** Omani mandoos and incense burner, Emirati barjeel and arish, Gulf luxury majlis (6 items).
* **Islamic:** Moroccan zellige and tadelakt, Andalusian horseshoe arch, Cairene mashrabiya and kursi, star geometry (10 items).
* **Levant, Persian and Ottoman:** Damascene mother-of-pearl and ablaq, Ottoman divan and Iznik tile, Persian carpet, mirror mosaic and turquoise glaze (11 items).

Every piece carries `modern_arabic`. Secondary tags were added only where the piece honours that style's rules: Moroccan pieces carry `bohemian` (first, for the zellige-on-iron tables and the sedari, because the site maps Moroccan to bohemian), Gulf luxury and Damascene pieces `modern_classic`, sandstone, palm and Najdi pieces `warm_contemporary`, and star-geometry pieces `modern`. A tagging check against the style guide found 0 conflicts with any style's avoid list.

![thumbnails](thumbnails_batch21.png)

The sample room is an Arabic majlis, 6.0 x 5.0 x 3.2 m, with 13 placements (12 different items) from this batch: Ottoman divan, Persian rug, star table, Iznik panel, kursi with mabkhara, two Gulf majlis chairs, mandoos with turquoise vessels, mashrabiya cabinet, mirror mosaic and star pendant. Travertine floor, lime-plaster walls. Layout: `room_majlis_arabic.json`.

![room](room_majlis_arabic_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch21.png)

## Result

* Status: **36 approved, 4 need review, 0 rejected**.
* Automated check: 40/40 passed in the end.
  * The masnad armrest, the turquoise jar and the mother-of-pearl mirror first failed (folded bevel, self-folding ribs, a duplicated face). All were rebuilt; the jar lost its ribs.
  * The rawashin wall panel keeps one plausibility flag: 0.21 m deep against a 0.20 m range, because of the crest overhang.
* Sections: architectural 2, decor 9, furniture 22, lighting 3, textiles 4.
* Sources: all 40 procedural (owned geometry), from new builders in `tools/procedural/arabic_family.py` (35 builders), plus the classic cushion and rug builders with new finishes.
* Changes after visual review (affected items rebuilt and checked again):
  * **Mother-of-pearl inlay:** the first stars were large and blotchy. The repeat is now 16 cm with small stars and thin bone fillets; the chest, armchair, mirror and kursi were rebuilt.
  * **Andalusian console:** three large arches read as a bridge. The apron now has five smaller horseshoe arches.
  * **Iznik panel:** the tile grid is shifted so the joints line up with the frame.
  * **Sandstone:** re-toned darker with layered bedding.
  * **Mabkhara:** the silver bowl was oversized and is now in proportion.
* New materials (13, all owned textures, original patterns). The catalogue now has 160 materials: Al-Qatt painted bands, zellige star tile, tadelakt, mother-of-pearl inlay, Iznik-style tile, Ottoman velvet, Sadu weave, red sandstone, palm weave, turquoise glaze, Hijazi green paint, engraved silver, Persian-style rug.
* Style guide and site taxonomy updated:
  * The new materials joined the `modern_arabic` accents; zellige, tadelakt, Iznik, turquoise, palm, Sadu and the Persian rug also joined `bohemian`; Al-Qatt, mother-of-pearl, Iznik and similar went to the avoid lists of `modern` and `scandinavian`.
  * Asiri, Omani, Andalusian, Moroccan, Cairene, Damascene, Ottoman and Persian moved to "near".
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet.

## Installation and use notes (design intent)

* **Zellige and Iznik tile:** cut tile is set in mortar on a rigid board; tables need a steel or plywood sub-top. Seal the grout.
* **Tadelakt:** it is lime plaster polished with olive soap; it tolerates water but marks with acids (lemon, vinegar).
* **Mother-of-pearl inlay:** keep out of direct sun and away from humidifiers; the shell lifts if the wood moves. Clean with a dry cloth only.
* **Mabkhara (incense burner):** use on a heat-proof surface; the silver bowl must take the coal, never the wood.
* **Barjeel lamp:** LED only, warm white 2700 K, because the slats are timber.
* **Star pendant:** about 6 kg; fix to the slab, not the gypsum ceiling.
* **Sandstone tables:** sandstone is porous. Seal it against coffee and oil. The coffee table is about 140 kg.
* **Rawashin panel and tall cabinets:** fix to the wall.

## Photoreal shortfalls (stated plainly)

* **Held for review (4).** One is only the automatic depth flag: WPN-RWS-HJZ-120, rawashin wall panel, is 0.21 m deep against a 0.20 m range, because of the crest. It looks right; approve it if 21 cm is acceptable for a wall piece. The other three are real shortfalls:
  * **RUG-PRS-PRS-250, Persian-style rug:** the layout is right, but the drawn pattern is bold and graphic, not the dense fine knotting of a real Persian carpet. It needs a richer design, or a licensed rug scan.
  * **MIR-MSC-PRS-064, mirror mosaic:** scattered mirror squares on white plaster read as a craft piece. Real aineh-kari is a dense faceted tessellation; it needs a rebuilt mosaic.
  * **CTB-SND-ULA-120, sandstone coffee table:** the shape is right, but the stone still reads close to wood at a glance. A real sandstone scan (CC0 where available) would fix it.
* **Inlay, zellige and Al-Qatt are textures**, not separate modelled pieces. They read right at room scale; in close-ups the surface is flat.
* **Carving** (Omani doors, Damascene crests) is suggested by modelled outlines, not sculpted.
* **The sample room render** was made before the kursi table's inlay was rebuilt, so the small kursi beside the divan shows the older, larger inlay.
* **Not modelled:** cabinet interiors, bulb filaments.

## Items

| Code | Item | Styles | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|---|
| MJL-QAT-ASR-240 | Asiri floor majlis unit, Al-Qatt painted plinth, 240 cm | modern_arabic | 2.41 x 0.84 x 0.74 | 0.46 MB | 7,400 (est.) | approved | Procedural (owned geometry). Low majlis seat on a walnut plinth with Al-Qatt painted back cushions; reads as an Asiri-inspired majlis. |
| CAB-QAT-ASR-100 | Asiri two-door cupboard, teak with Al-Qatt painted panels | modern_arabic | 1.02 x 0.49 x 1.20 | 0.97 MB | 6,200 (est.) | approved | Procedural (owned geometry). Oak cabinet with Al-Qatt painted door panels and iron ring pulls; reads as a real painted cabinet. |
| ART-QAT-ASR-120 | Asiri Al-Qatt wall panel with plaster merlons, 120 cm | modern_arabic | 1.23 x 0.05 x 0.95 | 0.23 MB | 2,400 (est.) | approved | Procedural (owned geometry). Framed Al-Qatt wall panel under a white stepped-merlon crest; the pattern is an original graphic, flatter than hand-painted work. |
| WPN-RWS-HJZ-120 | Hijazi rawashin wall screen, green painted timber, 120 x 180 | modern_arabic | 1.28 x 0.21 x 1.80 | 0.68 MB | 9,800 (est.) | needs_review | Procedural (owned geometry). Hijazi-green rawashin wall panel with timber slat screen and triangular crest; depth 0.21 m is 1 cm over the panel range because of the crest overhang (flag only). |
| CAB-RWS-HJZ-090 | Hijazi display cabinet with rawashin lattice doors, 90 cm | modern_arabic | 0.96 x 0.47 x 1.95 | 0.90 MB | 8,600 (est.) | approved | Procedural (owned geometry). Hijazi-green display cabinet with rawashin slat doors over panelled doors and a triangle crest. |
| BEN-RWS-HJZ-160 | Hijazi window bench with rawashin lattice back, 160 cm | modern_arabic | 1.60 x 0.54 x 0.94 | 0.40 MB | 7,200 (est.) | approved | Procedural (owned geometry). Green Hijazi bench with slatted back, crest, cushions and panelled base. |
| CTB-SND-ULA-120 | AlUla sandstone coffee table, crow-step base, 120 cm | modern_arabic, warm_contemporary | 1.20 x 0.70 x 0.38 | 0.08 MB | 6,900 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Stepped sandstone coffee table: the shape is right but at a glance the warm stone still reads close to wood; a real sandstone scan would fix it. |
| STB-SND-ULA-040 | AlUla sandstone side block, stepped cap | modern_arabic, warm_contemporary | 0.44 x 0.44 x 0.52 | 0.10 MB | 2,600 (est.) | approved | Procedural (owned geometry). Sandstone pedestal side table with stepped base and incised bands; reads as cast/carved stone. |
| BSK-KHS-ULA-060 | Set of three khoos palm-leaf baskets with lids | modern_arabic, warm_contemporary, bohemian | 0.60 x 0.33 x 0.44 | 0.42 MB | 650 (est.) | approved | Procedural (owned geometry). Pair of lidded palm-leaf (khoos) baskets with dyed bands. |
| MJL-SDU-BDW-300 | Bedouin floor seating in Sadu weave, 300 cm | modern_arabic, bohemian | 3.01 x 0.84 x 0.70 | 1.00 MB | 8,200 (est.) | approved | Procedural (owned geometry). Floor majlis with Sadu-woven back cushions on a low plinth. |
| CUS-MSN-BDW-060 | Pair of masnad armrest wedges, Sadu weave | modern_arabic, bohemian | 0.52 x 0.50 x 0.30 | 0.11 MB | 980 (est.) | approved | Procedural (owned geometry). Pair of tapered masnad armrests in Sadu weave. |
| CUS-SDU-BDW-050 | Sadu cushion trio: two squares and a bolster | modern_arabic, bohemian | 1.05 x 0.45 x 0.51 | 0.93 MB | 520 (est.) | approved | Procedural (owned geometry). Two Sadu cushions and a plain bolster. |
| CNS-NJD-NJD-140 | Najdi plaster console, pierced triangles, walnut top, 140 cm | modern_arabic, warm_contemporary | 1.40 x 0.38 x 0.93 | 0.66 MB | 3,900 (est.) | approved | Procedural (owned geometry). Najdi lime-plaster console with walnut top, triangular niches and merlon crest. |
| CHT-MND-OMN-090 | Mandoos chest, teak with brass studs, 90 cm | modern_arabic, modern_classic | 1.00 x 0.54 x 0.65 | 0.81 MB | 5,400 (est.) | approved | Procedural (owned geometry). Teak mandoos chest with brass studs, corner plates and hasp. |
| DEC-MBK-OMN-016 | Omani incense burner, teak with silver bowl | modern_arabic, modern_classic | 0.16 x 0.16 x 0.25 | 0.49 MB | 850 (est.) | approved | Procedural (owned geometry). Omani-style teak incense burner with silver bowl and studs. |
| FLP-BRJ-EMR-030 | Barjeel wind-tower floor lamp, plaster and oak | modern_arabic, warm_contemporary | 0.34 x 0.34 x 1.55 | 0.82 MB | 2,900 (est.) | approved | Procedural (owned geometry). Barjeel (wind-tower) floor lamp in plaster with timber slats and crenellated top. |
| WPN-ARS-EMR-090 | Arish palm-rib wall panel in a teak frame, 90 x 120 | modern_arabic, warm_contemporary, bohemian | 0.90 x 0.04 x 1.20 | 0.98 MB | 1,900 (est.) | approved | Procedural (owned geometry). Arish palm-frond wall panel in a teak frame with dyed bands. |
| CTB-MRB-GLF-140 | Gulf coffee table, cream marble with brass edge, walnut plinth, 140 cm | modern_arabic, modern_classic | 1.40 x 0.80 x 0.38 | 0.76 MB | 7,800 (est.) | approved | Procedural (owned geometry). Gulf marble-top coffee table on a walnut plinth with brass bands. |
| ARM-MJL-GLF-092 | Gulf majlis armchair on a walnut plinth, taupe velvet | modern_arabic, modern_classic | 0.93 x 0.89 x 0.84 | 0.97 MB | 5,600 (est.) | approved | Procedural (owned geometry). Wide Gulf majlis armchair on a walnut plinth with brass inlay line. |
| CTB-ZLG-MRC-080 | Moroccan octagonal coffee table, zellige top, wrought iron, 80 cm | bohemian, modern_arabic | 0.80 x 0.80 x 0.41 | 0.82 MB | 3,600 (est.) | approved | Procedural (owned geometry). Octagonal zellige-top table on wrought-iron scroll legs. |
| STB-ZLG-MRC-046 | Moroccan round side table, zellige top, wrought iron | bohemian, modern_arabic | 0.49 x 0.51 x 0.51 | 0.82 MB | 1,700 (est.) | approved | Procedural (owned geometry). Round zellige-top side table on wrought-iron legs. |
| SOF-SDR-MRC-220 | Moroccan sedari banquette with arched apron and bolsters, 220 cm | bohemian, modern_arabic | 2.20 x 0.80 x 0.79 | 0.37 MB | 8,400 (est.) | approved | Procedural (owned geometry). Moroccan sedari with terracotta back cushions and a painted tile-band base. |
| VAS-TDL-MRC-046 | Three tadelakt vessels, warm blush | modern_arabic, bohemian, warm_contemporary | 0.73 x 0.43 x 0.46 | 0.29 MB | 780 (est.) | approved | Procedural (owned geometry). Three tadelakt vessels in warm plaster pink. |
| MIR-HRS-AND-072 | Andalusian horseshoe-arch mirror with zellige alfiz | modern_arabic, bohemian | 0.72 x 0.03 x 1.14 | 0.51 MB | 3,400 (est.) | approved | Procedural (owned geometry). Horseshoe-arch mirror with brass arch inside a zellige frame. |
| CNS-HRS-AND-120 | Andalusian console, horseshoe-arch aprons, zellige-inset top, 120 cm | modern_arabic, bohemian | 1.20 x 0.36 x 0.80 | 0.90 MB | 4,800 (est.) | approved | Procedural (owned geometry). Walnut console with a zellige-inset top and a front apron pierced with five horseshoe arches. |
| CAB-MSH-CRN-100 | Cairene cabinet with turned mashrabiya doors, walnut, 100 cm | modern_arabic, modern_classic | 1.07 x 0.47 x 1.65 | 0.71 MB | 11,800 (est.) | approved | Procedural (owned geometry). Walnut cabinet with turned-mashrabiya upper doors over panelled lower doors. |
| STB-KRS-CRN-050 | Kursi hexagonal side table, mother-of-pearl inlay | modern_arabic, modern_classic | 0.55 x 0.48 x 0.50 | 0.78 MB | 4,200 (est.) | approved | Procedural (owned geometry). Hexagonal Cairene kursi table in mother-of-pearl inlay with arched sides and lower shelf. |
| PND-STR-ISL-032 | Eight-point star pendant, pierced brass and opal glass | modern_arabic, modern | 0.32 x 0.16 x 0.63 | 0.65 MB | 2,300 (est.) | approved | Procedural (owned geometry). Eight-point-star brass pendant with pierced lattice faces. |
| CTB-STR-ISL-100 | Eight-point star coffee table, walnut with brass inlay, 100 cm | modern_arabic, modern | 1.00 x 1.00 x 0.36 | 0.59 MB | 5,200 (est.) | approved | Procedural (owned geometry). Eight-point-star walnut coffee table with inlaid brass line on an octagonal base. |
| CHT-MOP-DMC-100 | Damascene chest, mother-of-pearl inlay, 100 cm | modern_arabic, modern_classic | 1.03 x 0.48 x 0.56 | 0.35 MB | 9,800 (est.) | approved | Procedural (owned geometry). Damascene mother-of-pearl chest on a walnut plinth, brass hasp and ring handles; inlay is a texture, not real inset pieces. |
| ARM-MOP-DMC-062 | Damascene armchair, mother-of-pearl inlay, crimson velvet seat | modern_arabic, modern_classic | 0.64 x 0.60 x 1.00 | 0.72 MB | 6,900 (est.) | approved | Procedural (owned geometry). Damascene mother-of-pearl armchair with crested back and red cushion. |
| MIR-MOP-DMC-080 | Damascene mirror, mother-of-pearl frame, pointed arch, 80 cm | modern_arabic, modern_classic | 0.83 x 0.04 x 1.12 | 0.97 MB | 4,600 (est.) | approved | Procedural (owned geometry). Mother-of-pearl arched mirror with stepped crest. |
| CNS-ABL-DMC-130 | Ablaq console, black and white marble courses, 130 cm | modern_arabic, modern_classic, modern | 1.30 x 0.40 x 0.82 | 0.53 MB | 8,900 (est.) | approved | Procedural (owned geometry). Ablaq console in alternating white and black marble courses. |
| SOF-DVN-OTM-280 | Ottoman divan, crimson-and-gold velvet, 280 cm | modern_arabic, modern_classic | 2.80 x 0.89 x 0.85 | 0.40 MB | 12,800 (est.) | approved | Procedural (owned geometry). Low Ottoman divan on turned feet with crimson-and-gold velvet back cushions and bolsters. |
| ART-IZN-OTM-110 | Iznik-style tile panel in a walnut frame, 4 x 3 tiles | modern_arabic, bohemian | 1.10 x 0.04 x 0.85 | 0.73 MB | 3,800 (est.) | approved | Procedural (owned geometry). Framed panel of Iznik-style tiles (original design), tile joints now aligned with the frame. |
| CUS-OTV-OTM-050 | Ottoman velvet cushion trio: two squares and a bolster | modern_arabic, modern_classic | 1.05 x 0.45 x 0.51 | 0.91 MB | 720 (est.) | approved | Procedural (owned geometry). Two Ottoman velvet cushions with a bolster. |
| RUG-PRS-PRS-250 | Persian-style medallion carpet, red and navy, 250 x 350 | modern_arabic, bohemian, modern_classic | 2.50 x 3.50 x 0.01 | 0.65 MB | 9,500 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Persian-style medallion rug: layout is right (medallion, corners, border) but the drawn pattern is graphic and bold, not the fine density of a hand-knotted carpet; needs a richer design or a licensed rug scan. |
| MIR-MSC-PRS-064 | Aineh-kari mirror-mosaic medallion, 64 cm | modern_arabic, modern_classic | 0.66 x 0.04 x 0.66 | 0.42 MB | 3,200 (est.) | needs_review | Procedural (owned geometry). SHORTFALL: Round aineh-kari mirror mosaic: the scattered mirror squares on white plaster read as a craft piece, not the dense faceted mirror work of real aineh-kari; needs a denser tessellated mosaic. |
| VAS-TRQ-PRS-046 | Three Persian turquoise-glazed vessels | modern_arabic, bohemian | 0.74 x 0.43 x 0.43 | 0.26 MB | 690 (est.) | approved | Procedural (owned geometry). Three turquoise-glazed vessels: bottle, round jar, footed bowl. |
| TLP-TRQ-PRS-038 | Persian turquoise gourd table lamp, linen drum shade | modern_arabic, bohemian | 0.38 x 0.38 x 0.64 | 0.93 MB | 1,250 (est.) | approved | Procedural (owned geometry). Turquoise-glazed baluster table lamp with linen shade and brass foot. |
