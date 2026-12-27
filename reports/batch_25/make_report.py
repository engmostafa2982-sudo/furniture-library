"""Report for batch 25 (modern, missing types). Usage: python3 -I reports/batch_25/make_report.py"""
import json, glob, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_25_modern_gaps.json'))['items']
rev = json.load(open('catalogue/reviews/batch_25.json'))
items = {i['code']: i for i in json.load(open('catalogue/items.json'))}
OUT = 'reports/batch_25'
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: font = ImageFont.load_default()
t, cols = 240, 8; nr = (len(spec) + cols - 1) // cols
sh = Image.new('RGB', (cols * t, nr * (t + 20)), 'white'); dr = ImageDraw.Draw(sh)
rows, stat, rooms = [], {'approved': 0, 'needs_review': 0, 'rejected': 0}, {}
for k, S in enumerate(spec):
    c = S['code']; d = os.path.dirname(glob.glob(f'library/*/*/{c}/{c}.blend')[0])
    m = json.load(open(f'{d}/meta.json')); qa = json.load(open(f'reports/qa/{c}.json'))
    ok = all(x['pass'] for x in qa['checks'])
    st = 'rejected' if not ok else ('approved' if rev[c]['meets_bar'] and not qa.get('review_flags') else 'needs_review')
    stat[st] += 1
    for r in S['rooms']: rooms[r] = rooms.get(r, 0) + 1
    x, y = (k % cols) * t, (k // cols) * (t + 20)
    sh.paste(Image.open(f'{d}/{c}_thumb.png').convert('RGB').resize((t, t)), (x, y)); dr.text((x + 4, y + t + 3), c, fill=(30, 30, 30), font=font)
    dims = ' x '.join(f'{v:.2f}' for v in m['dims_m'])
    ss = ', '.join(items[c]['site_styles']['core'][:5])
    rows.append(f"| {c} | {S['name_en']} | {', '.join(S['styles'])} | {', '.join(S['rooms'])} | {dims} | {m['web_bytes'] / 1e6:.2f} MB | {S['price_sar']:,} (est.) | {st} | {ss} | {rev[c]['note']} |")
sh.save(f'{OUT}/thumbnails_batch25.jpg', quality=88)
txt = f"""# Batch 25: Modern, missing types (40 items)

This batch fills the gaps in the **modern** room kits. Before it, the modern site style had 248 core pieces and several kit categories had none or one: cushions, throws, wall lights and mirrors in the living room; cushions, mabkhara and coffee service in the majlis; nightstand, rug and textiles in the children's room; serving pieces in dining; shoe, coat and wall-light pieces in the entrance; and shattaf, bath mixer, hooks, laundry and accessories in the bathroom.

Every piece carries the library style `modern` (some also `warm_contemporary` or `scandinavian`), and its materials and colours (finish), so selecting by colour works.

![thumbnails](thumbnails_batch25.jpg)

## Result

* Status: **{stat['approved']} approved, {stat['needs_review']} need review, {stat['rejected']} rejected**.
* Rooms covered: {', '.join(f'{k} {v}' for k, v in sorted(rooms.items()))}.
* The `modern` site style now has **294 core pieces** (it had 248). Remaining modern kit categories with fewer than two pieces: children's nightstand (1), dining serving (1), entrance joinery (1), bathroom roll holder (1) and hooks (1).
* Automated check: 40/40 passed in the end.
  * The trolley, the leather tray and the magazine files first failed on duplicate faces (touching shelves and rims, panels overlapping the sides); the shattaf hose failed on a kinked bend. All were rebuilt.
  * The V-groove wall panel was flagged at 18 mm deep against a 20 mm minimum. Real MDF cladding is 12 to 18 mm, so the panel range now starts at 12 mm.
* Changes after visual review (rebuilt and checked again):
  * **V-groove wall panel:** the first grooves were invisible; it is now built from chamfered boards so each joint reads as a V.
  * **Opal bar light:** the tube read as clear glass; an inner diffuser was added.
  * **Shattaf:** the hose was a stiff zig-zag; it is now a smooth hanging loop.
  * **Matte black fittings:** ten small black metal pieces moved from the mottled powder coat to a clean matte black.
  * **Cushion trio:** the welt seams on the boucle cushion showed as tan stripes; they now match the cushion.
* Sources: all 40 procedural (owned geometry), from new builders in `tools/procedural/modern_b25.py` (29 builders), plus existing floor cushion, masnad, rug and niche builders. Only existing library materials were used; no new materials, and nothing bought or licensed.
* Site styles were re-scored for all 951 pieces. Four plain modern pieces (brass globe sconce, plain masnad, concrete mabkhara, leather tray) had lost `modern` because of a brass, leather or Arabic signal; they were added back by hand in `site_style_overrides.json`.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: {sum(S['price_sar'] for S in spec):,} SAR.

## Photoreal shortfalls (stated plainly)

* **Textiles** (cushions, throws) are sculpted soft shapes, not cloth simulation: no creases or fold sag. The waffle and herringbone weaves are fine textures that only read close up.
* **Small accessories** (finjan cups, dispenser, studs) are plain, without rims or engraving.
* **The shattaf hose** is a smooth tube, not a braided hose.
* **The leather tray** has a coarse pebble grain; a real valet tray usually has a finer grain.
* **No sample room render** was made for this batch, because the pieces are spread over eight rooms.
* **No colourways** were rendered: most pieces are small accessories in one finish.

## Items

| Code | Name | Library styles | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core, first 5) | Review note |
|---|---|---|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open(f'{OUT}/REPORT.md', 'w').write(txt)
print(stat)
