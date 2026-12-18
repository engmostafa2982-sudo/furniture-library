# Asset library conventions

These rules are enforced by `tools/qa_check.py`; an item that breaks any of them cannot enter the catalogue.

## Item codes

`TYPE-VARIANT-FAMILY-WIDTH`, e.g. `SOF-3-STR-230`

| Part | Meaning | Examples |
|---|---|---|
| TYPE | 3 letters, item type | SOF sofa, ARM armchair, POF pouf/ottoman, CTB coffee table, STB side table, TVU TV unit, BKC bookcase, CNS console, MJL majlis seating, BED bed, NST nightstand, WRD wardrobe, DRS dresser, DTB dining table, DCH dining chair, SBD sideboard, DSK desk, OCH office chair (task / executive), PED drawer pedestal, CRD credenza, CAB cabinet (display / storage), TRL serving trolley, SCR folding screen, BEN bench, VNT vanity/dressing table, SHF wall shelf; children's room CRB cot, KCH kids' chair, KAR kids' armchair, PTB play table, STL stool / step stool, STG cube storage unit, TNT play tent, HKR peg rail / coat hooks; lighting PND pendant, FLP floor lamp, TLP table lamp, WSC wall sconce, LNT lantern, CLG ceiling flush light; textiles RUG rug, CUS cushion, CUR curtain, TRN table runner, CNP bed canopy; decor VAS vase, BWL bowl/plate, BSK basket, MIR mirror, PLT plant, SCU sculpture, BKS books, CDL candleholder, ART wall art, FRM picture frame, CLK clock, UMB umbrella stand, DEC other decor (mabkhara, dallah, jar, toys, growth chart); entrance CNW wall-hung console, SHC shoe cabinet, HTR hall tree, CST coat stand, PLN display pedestal / plinth, FTB foyer (centre) table; architectural DOR door set (leaf + frame + hardware), WPN wall panelling bay, CRN cornice (per 2.4 m), SKR skirting (per 2.4 m); bohemian HCH hanging (egg) chair on stand, DBD daybed, THR throw blanket; modern bedroom NSW wall-hung bedside unit |
| VARIANT | seats, shape or sub-type | 2 / 3 / L (corner), RND / REC / SQR, STD / LNG (lounge), LOW, CUB (cube), ARC arched, MSH mashrabiya lattice, OCT octagonal, TRY tray, LNT lantern, SAD Sadu, FLR floor, TBL tabletop, GEO geometric |
| FAMILY | form family | STR straight-lined, CRV curved & soft, CLS classic with detail, ARB low Arabic |
| WIDTH | overall width in cm (X) | 230 |

Codes are stable: once published, a code never changes meaning. A changed product gets a new code.

## Folder layout

```
library/<section>/<TYPE>/<CODE>/
  <CODE>.blend          full quality, textures linked relatively from textures/
  <CODE>.glb            full quality glTF binary (textures embedded)
  <CODE>_web.glb        web version: < 1 MB, 1K (or 512) JPEG textures; ~24k triangles, or the full
                        mesh Draco-compressed (KHR_draco_mesh_compression) where decimating would
                        destroy fine detail such as lattice. meta.json `web_draco` says which.
  <CODE>_plan.svg       top-view symbol, 1 unit = 1 mm, front (-Y) at the bottom
  <CODE>.ifc            IFC4: IfcFurniture typed by IfcFurnitureType, tessellated body per slot
  <CODE>_thumb.png      1024 px studio thumbnail (same camera/lights for every item)
  textures/             <CODE>_<map>_<res>.jpg
  meta.json             measured dims, slots, licence, file list, build log
catalogue/items.json|csv, catalogue/materials.json|csv
reports/qa/<CODE>.json  every check with pass/fail and detail
```

## Geometry

* Metres, Z up, front faces -Y. Origin at the centre of the footprint, on the floor (min Z = 0).
* One mesh object per item, named exactly `<CODE>`, with no parent, no empties and an identity transform.
  In glTF this is one node with one mesh, and one primitive per material slot.

## Material slots

* Material names are `<CODE>__<slot>`, e.g. `SOF-3-STR-230__cushion`. To find the slot, split on `__`.
* Slot vocabulary: `fabric, cushion, leather, frame, legs, top, body, door, drawer, base, metal, glass, marble, stone, wood, panel, handle, bin, shade, bulb, rattan, fill, foliage, pot, soil, bedding, ceramic, art, mirror, candle, front, threshold, insert, track, cane, rope, sheer, stitch, wick, throw`.
  A builder may tag faces `_drop` (e.g. scanned candle flames); they are deleted before export.
* Each item's slots, and the materials allowed on each, are listed in `catalogue/items.json` under `parts`.
  The value `original` means the item's own scanned textures, which can be tinted through baseColorFactor.

## Door sets (DOR)

* One parametric builder, `tools/procedural/doors.py` (`door_set`), with its parameters in the spec's
  `source.params` (defaults and slot rules in `tools/procedural/door_cfg.py`, which has no bpy import).
* A door set is the leaf or leaves, the frame (lining plus architraves on both faces; concealed frames have none, barn doors front
  only) and hardware, as one mesh. Slots: `door, frame`, and as needed `handle, glass, insert, track, threshold`.
* Dims are the whole set: W = outside of the architraves, D = wall thickness (or more where hardware
  or a barn track stands proud), H = floor to the top of the architrave or cap.
* The origin is the centre of the opening on the finished floor; the wall's centre plane is y = 0
  (pocket and pivot leaves sit on it; a hinged leaf's face is 35 mm in from the front face of the wall). The leaf is
  drawn closed. The structural opening for each item is written in its spec text.
* `price_sar` is an estimate for the supplied set with the hardware shown; locks, hinges or pivots, seals and installation follow the joiner's schedule.

## UV maps (important for material swapping)

* `TEXCOORD_0` (`UVMap`) holds the authoring UVs that the item's own textures use.
* `TEXCOORD_1` (`uv_world`) is a box projection in metres, where 1 UV unit = 1 m. To put a library
  material (e.g. `MAT-FAB-LIN-066`) on a slot, sample its textures with `uv_world` and scale by
  `1 / repeat_m` from `materials.json`:
  * three.js: `tex.channel = 1; tex.repeat.set(1/repeat_m, 1/repeat_m); tex.wrapS = tex.wrapT = RepeatWrapping`
  * Blender: UV Map node `uv_world` → Mapping node with scale `1/repeat_m`. This is exported as KHR_texture_transform.
* Procedural items use `uv_world` for both maps.

## Textures

PBR metallic-roughness: base colour, normal (OpenGL convention), roughness, and metallic where present.
glTF packs roughness and metallic into one texture (G = roughness, B = metallic). Full models use 2K
textures, 4K for large surfaces; web models use 1K. Tiling materials state their real-world repeat
size in `materials.json` (`repeat_m`, or `repeat_xy` [x, y] for non-square repeats such as rugs).

Texture sources: ambientCG CC0 sets as downloaded; *derived* sets (`_sources/derived/`) are CC0 sets
with a recorded colour/roughness adjustment (glTF cannot carry shader tints, so the adjustment is
baked into the files; `source.json` records the original and the change); *owned* sets
(`_sources/owned/`) are generated for this library by `tools/make_owned_textures.py`.

## Status

`approved` = passed every automated check and my visual review says it reaches the photoreal bar.
`needs_review` = passed every check, but the visual review found a shortfall (stated in `photoreal_review`).
`rejected` = failed at least one automated check.

## Prices

Every price is an estimate (`price_estimated: true`) until replaced with a supplier quote.
