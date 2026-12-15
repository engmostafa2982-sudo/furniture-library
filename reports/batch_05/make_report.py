import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_05_children_bedroom.json'))['items']
rev = json.load(open('catalogue/reviews/batch_05.json'))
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
txt = f"""# Batch 05: Children's bedroom, Scandinavian (40 items)

![thumbnails](thumbnails_batch05.png)

Sample room (items appended unchanged from their .blend files; floor, walls and skirting are scene props). Layout: `room_children_scandi.json`.

![room](room_children_scandi_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch05.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). Five items failed the first run and were fixed before release:
  * The house-frame bed, cot, cloud shelf and cloud ceiling light all failed the normals ray test (overlapping or buried faces, plus a mis-filled concave cap). Fixes: the bed frame is now a boolean union, the cot slats are open-ended and sit in the rails, and the cloud outline is smoothed with the light's bevel moved to a modifier.
  * The wardrobe was 2 mm under the typical-height range and is now 1803 mm.
* Status: **38 approved, 2 needs review, 0 rejected**.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}. Sources: 39 procedural (owned geometry), 1 Poly Haven (CC0: rubber_duck_toy). Poly Haven had no other children's pieces in good enough condition (its rocking chair, stools and balls are worn or rustic scans).
* Style: **Scandinavian** (light oak, white lacquer, sage and blush paint, soft cotton colours). The forms are child-safe: rounded corners, no sharp hooks, round slats.
* New materials (11), all owned or derived from CC0. Catalogue now has 38 materials.
  * Four upholstery and bedding colours (sage, blush, sky, mustard), derived from ambientCG Fabric066 (CC0).
  * Three satin lacquer paints (white, sage, blush), owned.
  * A rainbow-arc rug design, owned.
  * Three children's prints (sun over hills, rainbow, mountains and moon), owned.
* New type codes: CRB cot, KCH kids' chair, KAR kids' armchair, PTB play table, STL stool, STG cube storage, TNT play tent, HKR peg rail, CNP bed canopy (see `docs/CONVENTIONS.md`). QA ranges added for them; bed height range widened to 1.9 m (bunk and house beds), desk height lowered to 0.55 m (kids' desks).
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Safety (design intent, not certification)

* **Cot (CRB-SLT-STR-060):** about 55 mm slat gaps; EN 716 requires 45-65 mm. Adjustable base, no footholds.
* **Bunk bed (BED-BNK-STR-090):**
  * Guard rails on all four sides of the upper berth, 300 mm above the deck, so at least 160 mm above a 120 mm mattress.
  * Upper berth for children aged 6 and over.
  * Designed to the key dimensions of EN 747-1.
* **Tall storage:** comes with an anti-tip wall fixing kit (wardrobe, dresser, book display, cube unit, bunk).
* **Curtain:** a cordless track is specified.
* **Toys:** EN 71 / EN 71-3 is stated as a purchase requirement.
* **Certification:** conformity to these standards and to the SASO children's-product rules is the manufacturer's to certify; the library models are design references.

## Photoreal shortfalls (stated plainly)

* **CUR-SGE-STR-140 curtain**: same ripple-fold generator as the earlier curtains. The folds are too regular and crisp, so it reads as CG close up.
* **CNP-WAL-CRV-150 bed canopy**: the two panels part correctly at the front. But the voile folds are too even, there is no gathering at the crown, and there is no variation in translucency. It needs a cloth simulation or a bought scan for close-ups.
* Approved, with minor notes:
  * Bunk bed: flat folded duvets rather than a drape.
  * Book display: shown empty.
  * Tent: canvas has no wrinkles at the poles.
  * Moon light: internal reflections at grazing angles.
  * Star cushion: one slightly lumpy tip.
  * Growth chart: marks only, no numerals.
  * Duck: size as modelled, a 300 mm jumbo duck.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_05/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
