import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_08_bedroom_modern.json'))['items']
rev = json.load(open('catalogue/reviews/batch_08.json'))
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
txt = f"""# Batch 08: Master bedroom, modern (40 items)

![thumbnails](thumbnails_batch08.png)

Sample modern master bedroom, 5.4 x 4.8 m (items appended unchanged from their .blend files; floor, walls and ceiling are scene props). Layout: `room_bedroom_modern.json`.

![room](room_bedroom_modern_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch08.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). One item failed the first run and was fixed before release:
  * Flush door: the lever's sharp 90-degree bend made its tube cut through itself, so some faces pointed inward. The bend is now a 20 mm radius arc.
* **Code clash found and fixed:** 8 codes first chosen for this batch already belonged to items from batches 03, 04 and 06, and the first build overwrote those items in the working library. They were rebuilt from their own specs (dimensions, triangle counts, slots and plans identical to the published versions), the batch 08 pieces got new codes, and `tools/build_item.py` now refuses any code that another batch already owns. The files already in Supabase were never replaced (uploads do not overwrite).
* Spec dimensions were set to the modelled sizes before the full build. Two codes changed with them: the barrel chair is 880 mm wide (ARM-BRL-CRV-088), and the arc lamp reaches 1650 mm and stands 1860 mm high (FLP-ARC-CRV-165).
* Status: **37 approved, 3 needs review, 0 rejected**.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
* Sources: all 40 procedural (owned geometry; 18 new builders in `tools/procedural/modern_bed.py`, the rest reused). Poly Haven was searched, but nothing fitted a modern bedroom (an industrial 2.35 m rack and aged cookware were rejected).
* Style: **modern**. Smoked oak, greige and charcoal matt lacquer, stone-grey linen-look fabric, bronze glass, black metal, travertine and black marble.
* New materials (8), all owned or derived from CC0. The catalogue now has 65 materials.
  * Derived from ambientCG (CC0): smoked oak (Wood068) and stone-grey fabric (Fabric066).
  * Owned: charcoal and greige lacquer, bronze glass, the modern arcs rug, and the line-art and tonal-blocks artworks.
* New type code: NSW (wall-hung bedside or media unit). The bed width range now goes to 3.20 m, for beds with built-in ledges. See `docs/CONVENTIONS.md`.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Installation notes (design intent)

* **Floating bedside and media units, shelf and slat panels:** fix into solid wall or blocking; not to plain gypsum board.
* **Wardrobes and dressers:** anti-tip wall fixing.
* **Pendants beside the bed:** hang with the bottom about 0.5 to 0.6 m above the ledge or nightstand.
* **Flush door:** the concealed frame needs a 150 mm finished wall and is set before the plaster.

## Photoreal shortfalls (stated plainly)

* **WSC-LIN-STR-060 linear wall light (needs review):** the black aluminium profile renders mottled, like galvanised steel, and reads as a raw channel rather than a finished fitting. The diffuser is not lit.
* **WSC-SWG-STR-011 swing-arm reading light (needs review):** the shade and backplate look hammered and blotchy instead of smooth matt powder coat.
* **MIR-FLR-STR-060 floor mirror (needs review):** the slim black frame has a coarse hammered texture.
* All three come from the shared black-metal material (ambientCG Metal046A), which is too rough at close range. A smooth satin black material would fix them and also tidy the slightly mottled metal on the arc lamp, the ceiling light and the bench frame.
* Approved, with minor notes:
  * Beds: the shared duvet has an evenly scalloped drop, slightly tidier than real linen.
  * LED mirror and linear light: the light is not switched on in renders.
  * Bronze-glass wardrobe: the interior is not modelled, so open doors or very clear glass would show an empty box.
  * Sheer curtain: not translucent.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_08/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
