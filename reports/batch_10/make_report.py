import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_10_living_warm.json'))['items']
rev = json.load(open('catalogue/reviews/batch_10.json'))
rows = []
for S in spec:
    c = S['code']; d = os.path.dirname(glob.glob(f'library/*/*/{c}/{c}.blend')[0])
    m = json.load(open(f'{d}/meta.json'))
    qa = json.load(open(f'reports/qa/{c}.json'))
    ok = all(k['pass'] for k in qa['checks'])
    st = 'rejected' if not ok else ('approved' if rev[c]['meets_bar'] and not qa.get('review_flags') else 'needs_review')
    dims = ' x '.join(f'{v:.2f}' for v in m['dims_m'])
    src = 'Procedural (owned geometry).'
    note = rev[c]['note'] if rev[c]['meets_bar'] else 'SHORTFALL: ' + rev[c]['note']
    rows.append(f"| {c} | {S['name_en']} | {dims} | {m['web_bytes'] / 1e6:.2f} MB | {S['price_sar']:,} (est.) | {st} | {src} {note} |")
sec = {}
for S in spec: sec[S['section']] = sec.get(S['section'], 0) + 1
txt = f"""# Batch 10: Living room, warm contemporary (40 items)

![thumbnails](thumbnails_batch10.png)

Sample living room, 6.0 x 5.0 x 3.0 m, furnished with 16 items from this batch. Items are appended unchanged from their .blend files; walls, floor, window and lighting are scene props. Layout: `room_living_warm.json`.

![room](room_living_warm_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch10.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Two items failed the first run and were fixed before release:
  * Ribbed side table (STB-RIB-CRV-042) and ribbed vase set (VAS-RIB-CRV-042) failed the normals check (6.7% and 11.4% inward hits).
  * Cause: the ribs bent each long face out of plane, so test rays hit their own face. Fixed by fading the ribs out smoothly at top and bottom, using more rings and splitting the ribbed faces into flat triangles (`_ribs` in `tools/procedural/warm_living.py`). The ribbed table lamp base was rebuilt the same way; all three pass.
* Status: **{sum('| approved |' in r for r in rows)} approved, {sum('| needs_review |' in r for r in rows)} need review, {sum('| rejected |' in r for r in rows)} rejected**.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
* Sources: all 40 procedural (owned geometry).
  * 35 from 33 new builders in `tools/procedural/warm_living.py`.
  * 5 reuse earlier builders: the two-seat sofa, bordered rug, folded throw, curtain and framed art.
* Code changes during the batch, made before release so nothing published is affected:
  * The modular sofa became SOF-MOD-STR-330, because its real width is 3.32 m.
  * The shell armchair became ARM-SHL-CRV-092, because it is 0.92 m wide.
* New materials (5), all owned or derived from CC0. The catalogue now has 75 materials.
  * Camel linen (MAT-FAB-CML-066): CC0 Fabric066, recoloured.
  * Ivory boucle (MAT-FAB-BCL-001): owned, generated.
  * Warm ivory rug with sand border (MAT-TEX-WRM-001): owned, generated.
  * Arches artwork (MAT-ART-ARC-001): owned, generated.
  * Rice paper (MAT-PAP-RIC-001): owned, generated, translucent.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet. Dimensions are realistic for products sold in the Saudi market.

## Installation notes (design intent)

* **Pendants and sconces:** hard-wired by a licensed electrician. Fix pendants to a ceiling box rated for the weight. Hang a pendant over a coffee table with its bottom about 0.75 to 0.85 m above the table top.
* **Paper lanterns:** use LED lamps only (low heat) and keep them away from curtains.
* **Candles:** keep live flames away from curtains and textiles. The LED flameless candles named in the spec are the safer choice.
* **Tall storage (arched cabinet, grid shelving):** fix to the wall with anti-tip brackets.
* **Rugs:** use a non-slip underlay on stone or porcelain floors.

## Photoreal shortfalls (stated plainly)

* **WSC-PLS-CRV-030 plaster sconce (needs review):** the shape is right, but the limewash texture reads coarse and stony at normal viewing distance. Real lime plaster is smoother. It needs a finer plaster map.
* **CDL-TRY-STR-040 candle tray (needs review):** the candles use the glossy white ceramic material, so they read as ceramic, not wax. They need a matt wax material with soft subsurface light.
* Approved, with minor notes:
  * Curved sofa: the ends are squared off rather than wrapped into arms.
  * Shell armchair: a slight facet shows where the bevel meets the rounded shell ends.
  * Spool stool: end grain uses the side-grain oak texture.
  * Paper lamps: the small black fittings use the shared black metal, which looks mottled close up. This is the library-wide fix that is still awaiting your decision.
  * Organic mirror: the thumbnail looks empty because it reflects the grey studio. In a room it reflects the room correctly.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_10/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
