import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_06_entrance_classic.json'))['items']
rev = json.load(open('catalogue/reviews/batch_06.json'))
rows = []
for S in spec:
    c = S['code']; d = os.path.dirname(glob.glob(f'library/*/*/{c}/{c}.blend')[0])
    m = json.load(open(f'{d}/meta.json'))
    qa = json.load(open(f'reports/qa/{c}.json'))
    ok = all(k['pass'] for k in qa['checks'])
    st = 'rejected' if not ok else ('approved' if rev[c]['meets_bar'] and not qa.get('review_flags') else 'needs_review')
    dims = ' x '.join(f'{v:.2f}' for v in m['dims_m'])
    src = 'Poly Haven CC0 scan/model.' if S['source']['kind'] == 'polyhaven' else 'Procedural (owned geometry).'
    note = rev[c]['note'] if rev[c]['meets_bar'] else 'SHORTFALL: ' + rev[c]['note']
    rows.append(f"| {c} | {S['name_en']} | {dims} | {m['web_bytes'] / 1e6:.2f} MB | {S['price_sar']:,} (est.) | {st} | {src} {note} |")
sec = {}
for S in spec: sec[S['section']] = sec.get(S['section'], 0) + 1
txt = f"""# Batch 06: Entrance / foyer, modern classic (40 items)

![thumbnails](thumbnails_batch06.png)

Sample foyer (items appended unchanged from their .blend files; floor, walls and ceiling are scene props). Layout: `room_entrance_classic.json`.

![room](room_entrance_classic_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch06.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Six items failed the first run and were fixed before release:
  * Shoe bench and hall tree: the end panels and the seat board shared coincident faces (16 duplicates each). The ends now stop under the board.
  * Tilt-out shoe cabinet: inward-facing faces (3.7%). The leg tops sat exactly on the case bottom, the pulls had self-overlapping sharp bends and landed on the panel moulding, and the fronts touched the case. Fixed with a 0.5 mm leg gap, rounded bar pulls set in the top rail, and a 1 mm reveal.
  * Longcase clock and brass chandelier (Poly Haven): the clock glass and the chandelier bulbs had no PBR textures. They now use the library clear glass and bulb. The chandelier's ivory shades are baked into its frame texture, so they cannot be re-coloured on their own. The crystal chandelier's drops also use the library glass.
  * Coir door mat: 0.8999 m sat just under the rug depth range (0.9 m). The range now starts at 0.5 m to cover door mats.
* Visual fixes made before the full build, found in previews: the floating console's open top, black inner faces on the fluted console pedestals, overlapping architrave corners on both doors, tufting too shallow on the bench, and the navy velvet reading too light (darkened, normal map softened).
* Status: **38 approved, 2 needs review, 0 rejected**.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
* Sources: 31 procedural (owned geometry), 9 Poly Haven (CC0). The Poly Haven items are ClassicConsole_01, GreenChair_01, round_wooden_table_01, vintage_grandfather_clock_01, Chandelier_01, Chandelier_03, antique_ceramic_vase_01, fancy_picture_frame_02 and mantel_clock_01.
* Style: **modern classic**. Raised and moulded panels, fluting, turned legs, aged brass, white and black marble, walnut, navy and emerald velvet-look upholstery.
* New materials (7), all owned or derived from CC0. The catalogue now has 45 materials.
  * White and black marble: ambientCG Marble021 and Marble016 (CC0).
  * Navy and emerald velvet-look microfibre: derived from ambientCG Fabric084 (CC0).
  * Three owned designs: a classic bordered runner, a round medallion rug and a coir mat.
* New type codes:
  * Furniture: CLK clock, UMB umbrella stand, CNW wall console, SHC shoe cabinet, HTR hall tree, CST coat stand, PLN pedestal, FTB foyer table.
  * Architectural: DOR door set, WPN wall panelling, CRN cornice, SKR skirting.
  * QA ranges were added for each (see `docs/CONVENTIONS.md`).
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Installation notes (design intent)

* **Coat stand, hall tree, longcase clock, shoe cabinets and the floating console:** wall fixing is required (anti-tip kit, or concealed rail for the floating console).
* **Doors:**
  * The door sets include frame and architrave.
  * The double entrance door is specified as solid walnut with a marble threshold.
  * Fire or security rating, locks and the door closer are the supplier's to specify.
* **Chandeliers in double-height foyers:** hang with the bottom at least 2.2 m above the floor. The ceiling fixing must be rated for the weight (crystal chandelier).
* **Boiserie, cornice and skirting** are priced per bay or per 2.4 m length; site measure sets the final quantities.

## Photoreal shortfalls (stated plainly)

* **POF-DRM-CRV-045 velvet ottoman (needs review):** the emerald microfibre reads as an embossed, pebbled leather, not velvet. A true velvet needs a scanned velvet material or a sheen-driven pile shader.
* **CNS-CRV-CLS-154 carved console (needs review):** the Poly Haven scan looks right. It is flagged only because its 589 mm depth is outside the typical console range. Check that it fits the hall before use.
* Approved, with minor notes:
  * Tufted bench: tufts are shallow, and the navy reads closer to soft leather than deep velvet up close.
  * Crystal chandelier: crystal dispersion (rainbow sparkle) is not simulated.
  * Arched mirror: the bevel is too narrow to read.
  * Round mirror: the moulding profile is fairly flat.
  * Candle sconce: the arm is a bent rod rather than a cast scroll.
  * Hall tree: the mirror has no bevel.
  * Cornice and skirting: plain painted profiles, correct for the product.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_06/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
