# Batch 01: Living room (10 items)

![thumbnails](thumbnails_batch01.png)

Sample room (all pieces from the library, appended unchanged from their .blend files):

![room](room_living_sample.png)

## Result

* Automated check: **10/10 passed**, 0 rejected (27 checks each, see `reports/qa/<CODE>.json`).
* Status: **6 approved, 4 needs review**.

| Code | Item | W x D x H (m) | Seat h | Web GLB | Status | Note |
|---|---|---|---|---|---|---|
| SOF-3-STR-230 | Modern 3-seat sofa, straight arms, loose cushions | 2.30 x 0.95 x 0.78 | 0.43 | 0.75 MB | needs_review | Procedural. Correct proportions, crisp welted box cushions, true-scale linen texture. Reads as a high-quality CG catalogue render rather than a photo: upholstery is too taut (no fabric slack, seam puckering or seat creasing). Upgrade path: hand-sculpted wrinkle pass or a purchased scanned sofa. |
| SOF-2-CLS-157 | Classic 2-seat settee, carved wood frame | 1.57 x 0.66 x 0.80 | 0.379 | 0.47 MB | approved | Scanned/pro-modelled (Poly Haven). Carved frame and fabric wear read as a product photo. |
| ARM-STD-CLS-085 | Classic upholstered armchair, carved frame | 0.85 x 0.77 x 1.06 | 0.492 | 0.70 MB | approved | Scanned/pro-modelled (Poly Haven). Photo-real; matches SOF-2-CLS-157 as a set. |
| ARM-LNG-STR-082 | Mid-century lounge armchair, solid wood frame, leather cushions | 0.82 x 0.99 x 1.02 | 0.551 | 0.80 MB | needs_review | Pro-modelled (Poly Haven), 8K source. Leather creasing and wood grain read as a photo. SCALE QUERY: seat top measures 0.55 m (real lounge chairs 0.40-0.45 m); the source model may be ~20% oversize. Needs checking against a real product, then a uniform rescale. |
| POF-REC-STR-088 | Rectangular leather ottoman | 0.89 x 0.62 x 0.62 | - | 0.51 MB | needs_review | Photo-real leather with natural creasing. SCALE QUERY: 0.62 m high (real ottomans 0.40-0.48 m); the source may be oversize, or this is a tall storage ottoman. Needs a decision. |
| CTB-RND-CRV-130 | Round marble coffee table, curved metal base, 130 cm | 1.30 x 1.30 x 0.49 | - | 0.43 MB | approved | Photo-real at thumbnail scale; the marble is fairly plain and cool-toned, so a warmer marble from the materials library would suit Saudi interiors better. |
| CTB-REC-STR-120 | Rectangular coffee table, stone-look top, wood sled frame, 120 cm | 1.20 x 0.60 x 0.39 | - | 0.41 MB | approved | Photo-real stone-effect top and wood sled frame. The style leans rustic/industrial. |
| STB-REC-STR-055 | Solid wood side table with two shelves | 0.55 x 0.45 x 0.55 | - | 0.42 MB | approved | Photo-real solid wood. 2% thin-shell faces flagged (warning only, not visible). |
| TVU-LOW-STR-244 | Low TV unit, slatted doors, metal legs, 244 cm | 2.44 x 0.52 x 0.68 | - | 0.89 MB | approved | Photo-real walnut and slatted doors; steel legs separated into their own slot. |
| BKC-CUB-STR-108 | Cube bookcase 3x4 with fabric bins | 1.08 x 0.37 x 1.56 | - | 0.39 MB | needs_review | Wood frame is photo-real, but the three fabric bins render as flat white panels with no fabric texture or handle cut-out detail. Needs remodelled bins (planned with the textiles batch). |

## Problems found by the checks and fixed in this batch

* **Inverted cushion faces (SOF-3-STR-230):** the cloth simulation folded the cushion rims inward (6-29% of faces). Replaced it with a deterministic cushion shape, which now passes.
* **Wrong part split (CTB-REC-STR-120, TVU-LOW-STR-244):** colour clustering put the table's sled legs and the cabinet's steel legs in the wrong slot. Fixed with height rules, verified on slot-map renders (`slot_maps_batch01.png`).
* **Zero-area faces in a source mesh (CTB-REC-STR-120):** the build now dissolves zero-area faces in source meshes automatically.
* **Web GLB over 1 MB (SOF-3-STR-230):** the web export now steps the triangle count and texture size down until the file is under 1 MB (0.75 MB, 16k triangles, 512 px textures).
* **Seat height measured on a cushion seam (SOF-2-CLS-157):** the measurement now uses a grid across the seat.

## Below the photoreal bar, or needing your decision

1. **SOF-3-STR-230 (procedural modern sofa):** clean, correct and well proportioned, but reads as a high-end CG render, not a photo (the upholstery is too taut). This is the important finding: free sources have no photoreal modern sofas, so modern upholstered pieces will need either purchased scanned models or a manual wrinkle-sculpt pass per form family.
2. **BKC-CUB-STR-108:** the fabric bins are flat white boxes. I'll remodel them with the textiles batch.
3. **ARM-LNG-STR-082 and POF-REC-STR-088: possible scale errors in the source.** Their seat and overall heights (0.55 m and 0.62 m) are above real products of their type. I have not rescaled them; a rescale needs a real reference product.
4. All prices are **estimates**, marked `price_estimated: true`.

## Known limitations of the deliverables

* **Recolouring scanned pieces:** each part keeps its own scanned textures (`original`). It can be tinted, or given any library material through the `uv_world` map. On curved upholstery the box-projected `uv_world` can show soft seams with strongly patterned fabrics; plain weaves look fine.
* **IFC:** a tessellated body per slot (IfcTriangulatedFaceSet) with colours, typed IfcFurnitureType and Pset_AssetLibrary. Revit imports it as a generic model / furniture, not as a native parametric family.
* **Thumbnails:** same camera direction, lens and light rig for every item; only the distance changes with item size.
