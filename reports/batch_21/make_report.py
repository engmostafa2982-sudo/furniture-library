import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_21_arabic_family.json'))['items']
rev = json.load(open('catalogue/reviews/batch_21.json'))
rows = []
for S in spec:
    c = S['code']; d = os.path.dirname(glob.glob(f'library/*/*/{c}/{c}.blend')[0])
    m = json.load(open(f'{d}/meta.json'))
    qa = json.load(open(f'reports/qa/{c}.json'))
    ok = all(k['pass'] for k in qa['checks'])
    st = 'rejected' if not ok else ('approved' if rev[c]['meets_bar'] and not qa.get('review_flags') else 'needs_review')
    dims = ' x '.join(f'{v:.2f}' for v in m['dims_m'])
    note = rev[c]['note'] if rev[c]['meets_bar'] else 'SHORTFALL: ' + rev[c]['note']
    rows.append(f"| {c} | {S['name_en']} | {', '.join(S['styles'])} | {dims} | {m['web_bytes'] / 1e6:.2f} MB | {S['price_sar']:,} (est.) | {st} | Procedural (owned geometry). {note} |")
sec = {}
for S in spec: sec[S['section']] = sec.get(S['section'], 0) + 1
L = json.load(open('reports/batch_21/room_majlis_arabic.json'))
npl, ncod = len(L['items']), len({i['code'] for i in L['items']})
txt = f"""# Batch 21: The Arabic family (40 items)

The third family batch. It covers the four Arabic groups on the Archifai site:
* **Saudi heritage:** Asiri Al-Qatt, Hijazi rawashin, AlUla sandstone and palm, Bedouin Sadu, Najdi plaster (13 items).
* **Gulf:** Omani mandoos and incense burner, Emirati barjeel and arish, Gulf luxury majlis (6 items).
* **Islamic:** Moroccan zellige and tadelakt, Andalusian horseshoe arch, Cairene mashrabiya and kursi, star geometry (10 items).
* **Levant, Persian and Ottoman:** Damascene mother-of-pearl and ablaq, Ottoman divan and Iznik tile, Persian carpet, mirror mosaic and turquoise glaze (11 items).

Every piece carries `modern_arabic`. Secondary tags were added only where the piece honours that style's rules: Moroccan pieces carry `bohemian` (first, for the zellige-on-iron tables and the sedari, because the site maps Moroccan to bohemian), Gulf luxury and Damascene pieces `modern_classic`, sandstone, palm and Najdi pieces `warm_contemporary`, and star-geometry pieces `modern`. A tagging check against the style guide found 0 conflicts with any style's avoid list.

![thumbnails](thumbnails_batch21.png)

The sample room is an Arabic majlis, 6.0 x 5.0 x 3.2 m, with {npl} placements ({ncod} different items) from this batch: Ottoman divan, Persian rug, star table, Iznik panel, kursi with mabkhara, two Gulf majlis chairs, mandoos with turquoise vessels, mashrabiya cabinet, mirror mosaic and star pendant. Travertine floor, lime-plaster walls. Layout: `room_majlis_arabic.json`.

![room](room_majlis_arabic_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch21.png)

## Result

* Status: **{sum('| approved |' in r for r in rows)} approved, {sum('| needs_review |' in r for r in rows)} need review, {sum('| rejected |' in r for r in rows)} rejected**.
* Automated check: 40/40 passed in the end.
  * The masnad armrest, the turquoise jar and the mother-of-pearl mirror first failed (folded bevel, self-folding ribs, a duplicated face). All were rebuilt; the jar lost its ribs.
  * The rawashin wall panel keeps one plausibility flag: 0.21 m deep against a 0.20 m range, because of the crest overhang.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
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
""" + '\n'.join(rows) + '\n'
open('reports/batch_21/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
