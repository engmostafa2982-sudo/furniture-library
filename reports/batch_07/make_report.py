import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_07_living_boho.json'))['items']
rev = json.load(open('catalogue/reviews/batch_07.json'))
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
txt = f"""# Batch 07: Living room, bohemian (40 items)

![thumbnails](thumbnails_batch07.png)

Sample bohemian living room, 5.0 x 4.5 m (items appended unchanged from their .blend files; floor, walls and ceiling are scene props). Layout: `room_living_boho.json`.

![room](room_living_boho_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch07.png)

## Result

* Automated check: **40/40 passed** (see `reports/qa/<CODE>.json`). One item failed the first run and was fixed before release:
  * Bead garland: the ten strands of each jute tassel started on the same two points, so their first tube segments were identical (duplicate faces). The strands now fan out from the bead.
* Visual review before the full build: the Poly Haven descriptions were corrected to what the models really show (a black-lacquer carved coffee table, a distressed white cabinet, red-painted bench and shelf, a grey-white painted stool, a dark Ming-style stool, a daybed with a woven back), and the dimensions in the specs of the new procedural pieces were set to the modelled sizes.
* Status: **37 approved, 3 needs review, 0 rejected**.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
* Sources: 30 procedural (owned geometry; 21 new bohemian designs in `tools/procedural/boho.py`, 9 reused builders), 10 Poly Haven (CC0): CoffeeTable_01, treasure_chest, vintage_day_bed, painted_wooden_cabinet, painted_wooden_bench, painted_wooden_stool, painted_wooden_shelves, chinese_stool, wooden_lantern_01 and vintage_suitcase.
* Style: **bohemian**. Rattan, seagrass, Vienna cane, jute and cotton rope, terracotta, rust and mustard linen, mud-cloth print, kilim and Beni Ourain rugs, pierced brass, painted and lacquered vintage wood.
* New materials (12), all owned or CC0. The catalogue now has 57 materials.
  * Natural rattan, seagrass and split bamboo weaves: ambientCG Wicker011A, Wicker007A and Wicker013 (CC0).
  * Jute rope and cotton cord: derived from ambientCG Rope002 (CC0). Terracotta: derived from ambientCG Clay006 (CC0). Rust linen: derived from ambientCG Fabric066 (CC0).
  * Owned designs: Vienna cane webbing (with an opacity map, so the weave is see-through), kilim rug, Beni Ourain-style rug, mud-cloth print and the arches-and-sun art print.
  * The pipeline now supports alpha-clipped (cut-out) materials, exported as glTF MASK.
* New type codes: HCH hanging (egg) chair, DBD daybed, THR throw. QA ranges were added for them; the cabinet depth range now goes to 0.65 m and the bench height range to 0.95 m (benches with a back). See `docs/CONVENTIONS.md`.
* Every price is an **estimate** (SAR, Saudi retail, `price_estimated: true`); no supplier quotes yet.

## Installation notes (design intent)

* **Egg chair:** freestanding on its own stand (no ceiling fixing). Keep 0.3 m clear around it for the swing.
* **Leaning ladder shelf and blanket ladder:** use the anti-tip wall strap.
* **Pendants:** hang with the bottom at least 2.1 m above the floor where people walk, or about 0.75 m above a coffee or dining table.
* **Moroccan lantern:** use a battery LED candle only; the pierced brass gets hot with a real flame.

## Photoreal shortfalls (stated plainly)

* **HCH-EGG-CRV-092 egg chair (needs review):** the rattan weave is a texture on a solid shell, without the see-through gaps of real hand-woven rattan, and the back cushion reads as a ball rather than a soft pillow.
* **RUG-BNO-STR-230 Beni Ourain rug (needs review):** the 25 mm shag is only a normal map, so the rug reads as a flat print. It needs a hair/particle or displaced pile.
* **THR-FRG-STR-050 folded throw (needs review):** the folds read as rigid stacked slabs with square edges; a real folded throw has soft rounded folds and sag.
* Approved, with minor notes:
  * Rattan and seagrass pendants and the sconce: the shades are opaque. A real woven shade lets light through in a dappled pattern, which these do not reproduce when lit. The sconce weave shows some horizontal banding up close.
  * Side table drum: the weave is a texture on a solid drum (fine at room distance).
  * Macramé: knots are simplified; the net reads lighter than real 5 mm cord.
  * Blanket ladder: the throw over the rung is simplified to flat folds.
  * Daybed (Poly Haven): mattress and cushions are baked into one material, so they cannot be re-upholstered separately.
  * Low sofa: tailored, not slouchy; the block feet are mostly hidden.

## Items

| Code | Item | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_07/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
