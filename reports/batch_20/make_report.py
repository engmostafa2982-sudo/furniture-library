import json, glob, os
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_20_classic_family.json'))['items']
rev = json.load(open('catalogue/reviews/batch_20.json'))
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
L = json.load(open('reports/batch_20/room_living_royal.json'))
npl, ncod = len(L['items']), len({i['code'] for i in L['items']})
txt = f"""# Batch 20: The Classic family (40 items)

The second family batch. It fills the three classic groups on the Archifai site that had no pieces:
* **Royal and palatial:** baroque, rococo, empire and Italian classic (16 items).
* **English classic:** Victorian, Georgian, Regency and colonial (11 items).
* **Art schools:** Art Deco (6), Art Nouveau (3), postmodern (2) and neoplastic / De Stijl (2).

The library has no royal, Victorian or Deco style tag. Following your rule (at least one of the six names), these pieces carry `modern_classic`, the nearest of the six. Deco pieces also carry `modern`. Postmodern and neoplastic pieces carry `modern`.

![thumbnails](thumbnails_batch20.png)

The sample room is a royal living room, 5.6 x 5.0 x 3.2 m, with {npl} placements ({ncod} different items) from this batch. It has a white marble floor and duck-egg walls, and the pieces are appended unchanged from their .blend files. Layout: `room_living_royal.json`.

![room](room_living_royal_sample.png)

Slot maps (segmentation check for multi-slot items):

![slots](slot_maps_batch20.png)

## Result

* Status: **{sum('| approved |' in r for r in rows)} approved, {sum('| needs_review |' in r for r in rows)} need review, {sum('| rejected |' in r for r in rows)} rejected**.
* Automated check: 40/40 passed in the end.
  * The gilt fauteuil first failed the normals check: its oval back pad had a bevel too deep for its thickness, and its arm scroll eye folded over itself. Both were rebuilt.
* Plausibility ranges in `tools/qa_check.py` widened after checking real products:
  * sleigh-bed length to 2.5 m;
  * gueridon / centre-table height to 0.76 m, and butler's tray width to 0.8 m;
  * high-back dining chair to 1.15 m;
  * display column height to 1.2 m;
  * planter's chair (arms extended) depth to 1.45 m.
* Sections: {', '.join(f'{k} {v}' for k, v in sorted(sec.items()))}.
* Sources: all 40 procedural (owned geometry).
  * 36 come from new builders in `tools/procedural/classic_family.py`.
  * 4 reuse proven builders with new finishes: the Chesterfield, the two cushion trios and the rug body.
* Changes after visual review (affected items rebuilt and checked again):
  * **Royal chairs and sofa:** the first arms were thin round tubes and read as brass tube furniture. They are now carved show-wood arms (one flat carved profile with a scroll end). Stray back posts were removed and the back frames are wider.
  * **Shell chair:** the fan bevel was wider than the wedges and folded over itself. Each channel is now a padded tube that widens outward.
  * **Convex mirror:** it read as a ship's porthole. It now has an ebonised slip, a moulded outer edge and the balls set in a cove.
  * **Art Nouveau mirror:** the first crown tendrils looked like ears, and the second version lost its frame face. It is now a solid carved frame with pointed leaves at the shoulders and base.
  * **Crests:** the fan rays stuck out beyond the outline. They became a scalloped edge with C-scrolls.
  * **Mahogany:** re-toned darker after it rendered pink. All mahogany pieces were rebuilt.
  * **Damask and brocade:** repeat reduced from 64 to 45 cm.
  * **Others:** larger crystals on the chandelier; the desk leather now sits on the top, not inside it; the dining-table feet no longer dip below the floor.
* New materials (17). The catalogue now has 147 materials.
  * Derived, re-toned CC0 ambientCG sets (`tools/derive_textures.py`):
    * mahogany (Wood066);
    * burgundy and powder-blue velvet (Fabric084);
    * oxblood leather (Leather029).
  * Owned textures (`tools/make_owned_textures.py`):
    * gold leaf;
    * burgundy damask and ivory-gold brocade;
    * tartan;
    * signal red, primary yellow, primary blue and duck-egg paints;
    * leaded stained glass;
    * cut crystal;
    * floral wallpaper;
    * an Aubusson-style rug design and an Art Deco rug design.
  * The tartan sett, the damask, the brocade and both rugs are original patterns.
* Style guide and site taxonomy updated:
  * Royal now maps to `modern_classic`. Baroque, rococo, empire and Italian classic moved from "none" to "near".
  * Victorian, Georgian, Regency and colonial moved to "near".
  * Art Deco moved to "near". Art Nouveau, postmodern and De Stijl moved to "base", with 2 to 3 pieces each; postmodern and De Stijl map to `modern`.
  * New golds, damask, mahogany and similar materials were added to the `modern_classic` palette, and to the avoid lists of Scandinavian, warm contemporary and bohemian.
  * One recorded exception: the planter's chair keeps its cane, which is the colonial signature.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Gilded and carved pieces are priced as carved beech with water gilding, made to order.

## Installation and use notes (design intent)

* **Gilding:**
  * Real water gilding is costly and delicate.
  * Most Saudi suppliers use gold-leaf imitation (Dutch metal) or gold paint with a lacquer coat. That is cheaper but tones differently; ask the supplier which one.
  * Do not use water or alcohol cleaners on gilding.
* **Crystal chandelier:**
  * About 18 to 25 kg. Fix it to the slab with a hook rated for 5 times the weight, not to the gypsum ceiling.
  * It needs a ceiling height of at least 3.0 m. Choose the drop to leave 2.1 m clear underneath.
  * It uses E14 candle bulbs, warm white 2700 K, on a dimmer.
* **Marble column and dining table:**
  * The column is about 95 kg and the table top about 180 kg. Check the floor and the access route.
  * Seal the marble against coffee and oil.
* **Tall pieces:** fix the bookcase and the De Stijl grid to the wall. The bookcase is 2.2 m tall.
* **Stained-glass lamp:** use 2 x E14 LED bulbs (not incandescent), so the cames do not heat.
* **Leather:** aniline leather marks and patinas. If you want low maintenance, specify a pigmented (protected) leather.

## Photoreal shortfalls (stated plainly)

* **Held for review (2):**
  * **MIR-CRS-ROY-110, crested gilt mirror:** the frame is fine, but the crest reads as a smooth lump, not carved shell-and-scroll work. Either it needs a sculpted crest, or the mirror can be offered without a crest, as a plain moulded gilt mirror.
  * **RUG-AUB-ROY-250, Aubusson-style rug:** the drawn pattern reads simple and graphic, not the dense floral of a real Aubusson. It needs a richer pattern, or a licensed rug design.
* **The main gap across the royal pieces:** carving is suggested by modelled outlines, scrolls, beads and rosettes, not sculpted acanthus. At room scale they read as royal pieces. In close-ups they are less rich than real hand carving. True palace-level carving needs sculpted models: either a licensed scan library, or sculpting by hand, which takes days per piece.
* **The damask and brocade figures are simple:** a flower, leaves and an ogee. A real jacquard is denser. They read correctly on furniture at room scale.
* **Gold leaf:** a uniform burnished gilt. Real gilding shows more wear and red bole at the edges.
* **Not modelled:** cabinet and drawer interiors, bulb filaments and chandelier wiring.

## Items

| Code | Item | Styles | W x D x H (m) | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open('reports/batch_20/REPORT.md', 'w').write(txt)
print('report rows', len(rows))
