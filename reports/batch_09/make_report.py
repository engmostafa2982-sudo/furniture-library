import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_09_doors.json'))['items']
rev = json.load(open('catalogue/reviews/batch_09.json'))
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
txt = f"""# Batch 09: Doors (40 door sets)

![thumbnails](thumbnails_batch09.png)

Sample door showroom, 7.0 x 4.0 m, with four door sets fitted into a 150 mm back wall (openings cut to each set's structural size; items appended unchanged from their .blend files; walls, floor and the corridor behind are scene props). Layout: `room_doors.json`.

![room](room_doors_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch09.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Two items failed the first run and were fixed before release:
  * Reeded-glass door (DOR-RED-STR-090): the reeded pane's end faces had zero-area triangles.
  * Fluted walnut door (DOR-FLT-STR-090): the same fault on the flutes, plus some inward-facing faces.
  * Cause: the shared extrude helper fans its end caps across points in a straight line. Both are now built as strips of quads (`_strip_prism` in `tools/procedural/doors.py`). The double pocket door with reeded glass was built after the fix and passed first time.
* Status: **39 approved, 1 needs review, 0 rejected**.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
* Sources: all 40 procedural (owned geometry) from one new parametric builder, `tools/procedural/doors.py`.
  * Its settings are in each spec's `source.params`; defaults and slot rules are in `tools/procedural/door_cfg.py`.
  * It covers hinged, double, pocket, barn and pivot doors; rectangular, round, pointed and rounded heads; and flush, grooved, plank, fluted, panelled, glazed, reeded, louvred, cane, lattice, relief, chalkboard and porthole leaves.
* Designed in groups of modern 7, warm contemporary 7, modern classic 7, modern Arabic 8, bohemian 5, Scandinavian 4 and children's 2. Many sets are tagged for more than one style, so the viewer's style filters show more.
* New materials (5), all owned. The catalogue now has 70 materials.
  * Paints: sky blue, teal and terracotta.
  * Matt chalkboard paint.
  * Smooth matt black powder coat (MAT-PNT-BLK-001): used for the steel and aluminium doors instead of the shared black metal, which looks mottled close up.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`) for the door set with the hardware shown; no supplier quotes yet.

## How door sets are modelled (see `docs/CONVENTIONS.md`)

* One mesh per set: leaf or leaves, lining, architraves (none on concealed frames, front only on barn doors), hardware, and where used a glass, insert, track or threshold slot.
* The origin is the centre of the opening on the finished floor, and the wall's centre plane is y = 0. Place the set in a wall of the stated thickness (150 mm unless the spec says 200 or 250 mm).
* Each spec text gives the leaf size and the **structural opening** to leave in the wall.
* Leaves are drawn closed. Hinges, locks, pivots and seals follow the joiner's schedule and are not modelled. Pocket doors show the opening only, not the wall cavity.

## Installation notes (design intent)

* **Pivot and main entrance doors (DOR-PVT, DOR-ENT):** a 200 to 250 mm wall, floor pivots or security hinges and a multipoint lock from the supplier; the stone threshold is set level with the finished floor.
* **Barn doors:** fix the track into solid wall or a timber header, not plain gypsum board; leave clear wall beside the opening for the leaf to slide.
* **Pocket doors:** need a pocket cassette built into a stud wall at least as wide as the leaf.
* **Glass doors:** use toughened or laminated safety glass. **Children's doors:** fit finger guards on the hinge side.

## Photoreal shortfalls (stated plainly)

* **DOR-CAN-STR-090 cane-panel door (needs review):** from normal viewing distance the cane panels read as flat beige boards. The weave shows only close up, and real cane is see-through, which this is not. A cut-out (alpha) cane texture would fix it.
* Approved, with minor notes:
  * Oak grain on DOR-SHK-STR-090, DOR-ARC-CRV-090 and DOR-FRN-STR-140 is bolder than typical oak veneer.
  * The brass studs on the main entrance door are small and subtle at full-door distance.
  * Star reliefs and mashrabiya are CNC-cut patterns, crisper than hand carving or turned-spindle work.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_09/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
