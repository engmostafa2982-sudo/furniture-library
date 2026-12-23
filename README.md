# Interior asset library

**Browse the models: open `index.html`** (every item with a 3D viewer, filters, specs, BoQ text and plan symbol). It is regenerated and committed with every batch.

Furniture, lighting, textiles, decor, architectural elements and materials for the AI interior-design
pipeline. Conventions (codes, folders, slots, UV maps) are in `docs/CONVENTIONS.md`.

* `catalogue/items.json|csv` holds one row per item (dimensions, parts and allowed materials, price, BoQ text in Arabic and English, licence, files, status).
* `catalogue/materials.json|csv` is the materials catalogue. `catalogue/LICENCES.md` is the licence register.
* `library/` contains the deliverables per item. `reports/` holds the batch reports, check results and sample renders.

## Pipeline (Python 3.13 with `pip install bpy==5.3.1 ifcopenshell shapely pillow`)

```
python3 -I tools/fetch_polyhaven.py <id> 2k _sources/polyhaven      # CC0 source models
python3 -I tools/fetch_ambientcg.py <id> 4K _sources/ambientcg       # CC0 materials
python3 tools/make_owned_textures.py                                 # owned textures (Sadu rug, glass, bulb)
python3 tools/derive_textures.py                                     # adjusted CC0 sets (brass, travertine, ...)
(cd tools/node && npm install)                                       # Draco compression for web GLBs (Node 22)
python3 tools/build_item.py catalogue/specs/<batch>.json <CODE>       # all deliverables
python3 tools/qa_check.py catalogue/specs/<batch>.json <CODE>         # acceptance check
python3 tools/slot_map.py out.png <blend>...                          # slot review sheet
python3 tools/render_room.py <layout.json> out.png [samples] [res]    # room render
python3 -I tools/make_catalogue.py catalogue/specs/*.json             # catalogue (also runs tools/coverage.py)
python3 -I tools/make_licences.py .                                   # licence register
SUPABASE_URL=.. SUPABASE_KEY=.. python3 -I tools/upload_supabase.py . <batch> <manifest.json> catalogue/specs/<batch spec>.json
python3 -I tools/make_viewer.py .                                     # index.html (run after every batch)
```

## Rules every item must meet (checked on every catalogue build)

`tools/finish_tags.py` runs inside `tools/make_catalogue.py`. **It stops the build** if any item breaks either rule:

1. **Style:** every item carries at least one style, and only from the six library styles, spelled exactly:
   * `modern`
   * `warm_contemporary`
   * `scandinavian`
   * `bohemian`
   * `modern_classic`
   * `modern_arabic`
2. **Finish:** every slot names its material, material type and colour, so the site can filter and pick by colour.

In `items.json`, each item carries:

| Field | Content |
|---|---|
| `finish` | Per slot: material code, type, EN/AR name, colour hex, `colour_family`, `colour_ar` |
| `colours` | Colour families of the default finish |
| `colour_options` | Every colour the item can take with its listed finish options |
| `material_types` | Material types of the default finish |

There are 17 colour families:

| Family | Arabic |
|---|---|
| `white` | أبيض |
| `cream` | كريمي |
| `beige` | بيج |
| `brown` | بني |
| `black` | أسود |
| `grey` | رمادي |
| `gold` | دهبي |
| `silver` | فضي |
| `copper` | نحاسي |
| `red` | أحمر |
| `orange` | برتقالي/تراكوتا |
| `yellow` | أصفر/مستردة |
| `green` | أخضر |
| `blue` | أزرق |
| `pink` | وردي |
| `purple` | بنفسجي |
| `clear` | شفاف |

How a material gets its family:
* From the first colour word in its English name (`ivory with charcoal` gives cream).
* If the name has no colour word, from its average texture colour.
* `catalogue/material_colours.json` overrides any material by hand.

Slots that keep a scanned (Poly Haven) texture:
* Their colour is measured from the texture by `tools/original_finishes.py`, which writes `catalogue/original_finishes.json`.
* Where one texture covers several slots, or the slot name does not say the material, the slot is set by hand in `catalogue/original_finish_overrides.json`.
* Run `tools/original_finishes.py` again whenever a scanned item is added.

In Supabase, `items` has `finish` (jsonb) plus `colours`, `colour_options` and `material_types` (text[], GIN-indexed). `materials` has `colour_family`. Filter by colour like this:

```
select * from items where colours @> '{black}'
```

The viewer (`index.html`) has a colour filter, with an option to include finish options.

## Coverage and batch planning

Batches are chosen from data, not ad hoc:

* `catalogue/room_kits.json` is the required kit for each room (128 categories over 8 rooms). It sets:
  * a minimum number of distinct items per style for each category;
  * a tier for each category: core, complete or finish;
  * estimated market weights for rooms and styles. Edit them there.
* `tools/coverage.py` scores every style x room cell against its kit and plans the next six 40-item batches.
  * It runs automatically at the end of `tools/make_catalogue.py`.
  * It writes `catalogue/COVERAGE.md`, `catalogue/coverage.json` and `coverage.html` (linked from the catalogue page).
* Each new batch takes batch 1 of the current plan, unless the client asks for something else.
* `tools/make_matrix.py` (run by `make_catalogue.py`) writes the piece x style matrix to `matrix.html`, `catalogue/matrix.xlsx` and `catalogue/matrix.csv`. Each cell is done, partial, borrowed or missing against the kit minimum, counting only pieces designed in that style (primary style).
* `tools/retag_rooms.py` adds rooms that an item suits beyond the one its batch was made for. Examples: a living-room rug or pendant also tagged for the majlis, office or dining room.
  * It applies explicit rules by item type, source room and size.
  * It never removes a room, never changes styles, and never adds the bathroom.
  * It adds the children's room only for curtains, blinds and enclosed ceiling lights.
  * The result goes to `catalogue/room_retag.json`. `make_catalogue.py` runs it first and adds those rooms on top of the spec rooms.
* **Per-item review (overrides the rules).** Every item's rooms and styles were reviewed by eye on contact sheets.
  * The decisions are in `catalogue/tag_review_decisions.txt`, one line per changed item with its reason. Items without a line were kept as they were.
  * `tools/build_item_tags.py` turns them into `catalogue/item_tags.json`. `make_catalogue.py` uses that file for every item listed in it.
  * An added style always goes after the existing ones, so an item's primary style never changes.
  * New batches get their tags reviewed as part of the batch review. Until then they use the spec rooms plus the rules.

## Style guide

* `catalogue/style_guide.json` holds the design rules for each style. `catalogue/STYLE_GUIDE.md` (Arabic and English) is generated from it.
  * Each style has an intent, colours, and core, accent and avoid materials (by material code).
  * It also lists forms, things the style never uses, the boundary with neighbouring styles, and reference pieces.
* `tools/style_check.py` runs with `make_catalogue.py`. It checks every item part by part.
  * A piece suits a style if every part has a finish option that the style does not avoid.
  * It writes `catalogue/style_check.json`, including which finish to use for each part in each style the piece is tagged with.
* Every new piece is designed and reviewed against its primary style in the guide.
* `tools/make_style_boards.py` draws `reports/styles/<style>.png`. `tools/make_style_guide_html.py` (run by `make_catalogue.py`) writes the visual guide `style_guide.html`, linked from the catalogue page.

* `catalogue/site_taxonomy.json` holds the website's style taxonomy: 8 families, 28 groups and 101 styles.
  * Each group has the library styles that serve it, plus core, accent and avoid materials.
  * Each group lists the materials the library still lacks.
  * Each of the 101 styles has a fit level (direct, near, base, none), the nearest library style, a palette, what changes within the group, and preferred finishes.
* `tools/site_styles.py` runs with `make_catalogue.py` and writes four files:
  * `catalogue/site_check.json`: which groups each piece serves, with finishes per group and per style.
  * `site_styles.html`: the guide.
  * `site_matrix.html`: the piece x group matrix.
  * `catalogue/site_matrix.xlsx`.
* The library builds at group level: a group's furniture serves all its styles, and each style shifts colours, finishes and accessories.
* Groups whose best fit is only "base" show as "base only" in the matrix, never "done".

## Batches

* Batch 01: living room, modern (10 items). Report: `reports/batch_01/REPORT.md`
* Batch 02: living room, Modern Arabic (40 items). Report: `reports/batch_02/REPORT.md`
* Batch 03: master bedroom, warm contemporary (40 items). Report: `reports/batch_03/REPORT.md`
* Batch 04: dining room + home office, modern (40 items). Report: `reports/batch_04/REPORT.md`
* Batch 05: children's bedroom, Scandinavian (40 items). Report: `reports/batch_05/REPORT.md`
* Batch 06: entrance / foyer, modern classic (40 items). Report: `reports/batch_06/REPORT.md`
* Batch 07: living room, bohemian (40 items). Report: `reports/batch_07/REPORT.md`
* Batch 08: master bedroom, modern (40 items). Report: `reports/batch_08/REPORT.md`
* Batch 09: doors, all six styles plus children's (40 door sets). Report: `reports/batch_09/REPORT.md`
* Batch 10: living room, warm contemporary (40 items). Report: `reports/batch_10/REPORT.md`
* Batch 11: bedroom, bohemian (40 items). Report: `reports/batch_11/REPORT.md`
* Batch 12: master bedroom, modern classic (40 items). Report: `reports/batch_12/REPORT.md`
* Batch 13: home office, Scandinavian (40 items). Report: `reports/batch_13/REPORT.md`
* Batch 14: dining, Scandinavian (40 items). Report: `reports/batch_14/REPORT.md`
* Batch 15: living room, modern classic (40 items). Report: `reports/batch_15/REPORT.md`
* Batch 16: bathroom, modern (40 items; sanitaryware, vanities, mixers, lighting, accessories, tile materials). Report: `reports/batch_16/REPORT.md`
* Batch 17: bathroom, warm contemporary (40 items; brushed bronze fittings, travertine, walnut, teak). Report: `reports/batch_17/REPORT.md`
* Batch 18: bathroom, modern classic (40 items; satin brass and polished nickel fittings, navy lacquer, marble checkerboard and herringbone). Report: `reports/batch_18/REPORT.md`

## Where the files are

* **This repo** holds the code, catalogue, docs, reports, and per item the web GLB, plan SVG, IFC, thumbnail and meta.json.
* **Supabase project "furniture library"**:
  * tables `items` and `materials`, holding the catalogue the AI designer queries
  * bucket `library-web` (public): web GLBs, thumbnails and plan SVGs, at the same paths as in this repo
  * bucket `library-full` (private): .blend files, full GLBs and textures, at the same paths

* `catalogue/files_manifest.json` lists every stored file with its bucket, size and SHA-256.
