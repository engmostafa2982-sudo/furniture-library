# Batch 24: style sofas (21 items)

One sofa for each site style, saved under the style's name, each with at least 10 upholstery colours. This batch covers the site families: bold, world.

* Every sofa is an original procedural design made with the new parametric kit `tools/procedural/sofa_kit.py`. The kit has 13 arm types, 11 back types, 3 seat types, 5 bases and 16 leg types, plus scatter cushions, bolsters, nailheads, fringe, tassels and contrast piping. Each style is a recipe in `catalogue/specs/make_batch_24.py`. No designer or brand forms are copied.
* **Colourways:** each sofa lists its colours in `slots.upholstery` (the first is the default). `tools/render_colourways.py` renders one image per colour and a strip of all of them, recorded in meta.json and in the catalogue as `colourways`. This batch: 210 colourway images.
* **Saved under the style name:** `sofas_by_style/<style_id>.glb`, `.png` and `_colourways.jpg`, with `sofas_by_style/index.json` and `README.md`. The catalogue code stays the library's standard `SOF-...` code, and the item also carries `site_style`.
* Upholstery uses the old soft-box method (no cloth simulation), as agreed.
* Each sofa carries at least one of the six library styles and its finishes, so filtering by colour works. The finish and style check reported 0 errors.
* Prices are **estimates** (SAR, Saudi retail by tier); there are no supplier quotes.

![thumbnails](thumbnails_batch24.jpg)

Colourway examples:

![retro_50s](../../library/furniture/SOF/SOF-R50-BLD-190/SOF-R50-BLD-190_colourways.jpg)
![retro_70s](../../library/furniture/SOF/SOF-R70-BLD-240/SOF-R70-BLD-240_colourways.jpg)
![memphis](../../library/furniture/SOF/SOF-MPH-BLD-210/SOF-MPH-BLD-210_colourways.jpg)

## Result

* Status: **18 approved, 3 need review, 0 rejected**.
* Automated check: 21/21 passed.

## Photoreal shortfalls (stated plainly)

* **SOF-GTH-BLD-220** (`gothic`): Gothic needs pointed-arch tracery or carved crest; this is a wing-back with fringe and studs in dark velvet, so it reads as dark classic rather than gothic.
* **SOF-MGH-WLD-240** (`indian_mughal`): Indian Mughal needs a cusped-arch carved or inlaid frame; the camel back and scroll arms give the outline only, and the gilt shows only on the legs.
* **SOF-SAF-WLD-220** (`safari`): The crossed X-frame ends are hidden under the body and read as a sled base at thumbnail size; the campaign-style X ends need to sit outside the arms to read.
* **All sofas:** the upholstery is smooth soft-box geometry. There are no wrinkles, stitch lines or seat compression beyond the piping and the fabric texture. Buttons are small spheres and are hard to see at thumbnail size.
* **Colourway images** are rendered at 512 px and 32 samples, so they are lighter than the thumbnails; they are a colour guide, not a hero image.
* **Carving** on classic and world styles is not sculpted: legs are turned or shaped, but crests and aprons are plain.

## Items

| Site style | Code | Item | Library styles | W x D x H (m) | Seat (m) | Colours | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| `retro_50s` | SOF-R50-BLD-190 | Retro fifties sofa, 190 cm | modern, scandinavian | 1.90 x 0.85 x 0.80 | 0.44 | 10 | 0.98 MB | 6,200 (est.) | approved | Retro fifties sofa: proportions, seat height 0.44 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `retro_70s` | SOF-R70-BLD-240 | Retro seventies sofa, 240 cm | bohemian, modern | 2.40 x 1.00 x 0.72 | 0.4 | 10 | 0.85 MB | 6,900 (est.) | approved | Retro seventies sofa: proportions, seat height 0.4 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `memphis` | SOF-MPH-BLD-210 | Memphis sofa, 210 cm | modern, bohemian | 2.10 x 0.91 x 0.89 | 0.44 | 10 | 0.53 MB | 7,400 (est.) | approved | Memphis sofa: proportions, seat height 0.44 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `pop_art` | SOF-POP-BLD-200 | Pop art sofa, 200 cm | modern | 2.00 x 0.93 x 0.74 | 0.42 | 10 | 0.97 MB | 6,800 (est.) | approved | Pop art sofa: proportions, seat height 0.42 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `dark_academia` | SOF-DKA-BLD-210 | Dark academia sofa, 210 cm | modern_classic, modern | 2.10 x 0.93 x 0.80 | 0.46 | 10 | 0.52 MB | 12,200 (est.) | approved | Dark academia sofa: proportions, seat height 0.46 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `gothic` | SOF-GTH-BLD-220 | Gothic sofa, 220 cm | modern_classic, modern | 2.25 x 0.95 x 1.04 | 0.46 | 10 | 0.99 MB | 13,400 (est.) | needs_review | SHORTFALL: Gothic needs pointed-arch tracery or carved crest; this is a wing-back with fringe and studs in dark velvet, so it reads as dark classic rather than gothic. |
| `moody_modern` | SOF-MDY-BLD-250 | Moody modern sofa, 250 cm | modern | 2.50 x 1.01 x 0.76 | 0.43 | 10 | 0.98 MB | 9,800 (est.) | approved | Moody modern sofa: proportions, seat height 0.43 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `industrial` | SOF-IND-BLD-220 | Industrial sofa, 220 cm | modern, bohemian | 2.20 x 0.94 x 0.80 | 0.45 | 10 | 0.91 MB | 7,800 (est.) | approved | Industrial sofa: proportions, seat height 0.45 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `eclectic` | SOF-ECL-BLD-220 | Eclectic sofa, 220 cm | bohemian, modern_classic | 2.25 x 0.92 x 0.86 | 0.45 | 10 | 0.51 MB | 8,200 (est.) | approved | Eclectic sofa: proportions, seat height 0.45 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `loft` | SOF-LFT-BLD-280 | Loft sofa, 280 cm | modern, bohemian | 2.80 x 1.03 x 0.87 | 0.43 | 10 | 0.61 MB | 9,400 (est.) | approved | Loft sofa: proportions, seat height 0.43 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `urban_modern` | SOF-URB-BLD-230 | Urban modern sofa, 230 cm | modern | 2.30 x 0.94 x 0.76 | 0.44 | 10 | 0.91 MB | 7,200 (est.) | approved | Urban modern sofa: proportions, seat height 0.44 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `chinoiserie` | SOF-CHN-WLD-210 | Chinoiserie sofa, 210 cm | modern_classic, bohemian | 2.11 x 0.88 x 0.90 | 0.45 | 10 | 0.95 MB | 11,800 (est.) | approved | Chinoiserie sofa: proportions, seat height 0.45 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `korean_hanok` | SOF-HNK-WLD-220 | Korean hanok sofa, 220 cm | scandinavian, warm_contemporary | 2.21 x 0.90 x 0.66 | 0.38 | 10 | 0.99 MB | 6,600 (est.) | approved | Korean hanok sofa: proportions, seat height 0.38 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `thai_contemporary` | SOF-THA-WLD-240 | Thai contemporary sofa, 240 cm | bohemian, warm_contemporary | 2.41 x 0.95 x 0.87 | 0.42 | 10 | 0.86 MB | 9,400 (est.) | approved | Thai contemporary sofa: proportions, seat height 0.42 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `indian_mughal` | SOF-MGH-WLD-240 | Indian Mughal sofa, 240 cm | bohemian, modern_arabic | 2.41 x 0.95 x 0.90 | 0.44 | 10 | 0.49 MB | 11,200 (est.) | needs_review | SHORTFALL: Indian Mughal needs a cusped-arch carved or inlaid frame; the camel back and scroll arms give the outline only, and the gilt shows only on the legs. |
| `hacienda` | SOF-HCD-WLD-230 | Mexican hacienda sofa, 230 cm | bohemian, modern_classic | 2.32 x 0.96 x 0.90 | 0.45 | 10 | 0.59 MB | 9,200 (est.) | approved | Mexican hacienda sofa: proportions, seat height 0.45 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `spanish_revival` | SOF-SPR-WLD-230 | Spanish revival sofa, 230 cm | bohemian, modern_classic | 2.30 x 0.93 x 0.90 | 0.46 | 10 | 0.93 MB | 9,800 (est.) | approved | Spanish revival sofa: proportions, seat height 0.46 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `southwestern` | SOF-SWS-WLD-230 | Southwestern sofa, 230 cm | bohemian, warm_contemporary | 2.30 x 0.97 x 0.89 | 0.44 | 10 | 0.66 MB | 7,400 (est.) | approved | Southwestern sofa: proportions, seat height 0.44 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `african_tribal` | SOF-AFT-WLD-220 | African tribal sofa, 220 cm | bohemian | 2.20 x 0.93 x 0.88 | 0.43 | 10 | 0.90 MB | 7,600 (est.) | approved | African tribal sofa: proportions, seat height 0.43 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
| `safari` | SOF-SAF-WLD-220 | Safari sofa, 220 cm | bohemian, modern_classic | 2.21 x 0.93 x 0.90 | 0.44 | 10 | 0.74 MB | 9,600 (est.) | needs_review | SHORTFALL: The crossed X-frame ends are hidden under the body and read as a sled base at thumbnail size; the campaign-style X ends need to sit outside the arms to read. |
| `afro_modern` | SOF-AFM-WLD-240 | Afro modern sofa, 240 cm | bohemian, modern | 2.40 x 0.97 x 0.88 | 0.43 | 10 | 0.97 MB | 9,200 (est.) | approved | Afro modern sofa: proportions, seat height 0.43 m and the style's signature parts read correctly; upholstery is smooth soft-box geometry (no cloth simulation, as agreed). |
