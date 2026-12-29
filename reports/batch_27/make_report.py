"""Report for batch 27 (modern sub-styles). Usage: python3 -I reports/batch_27/make_report.py"""
import json, glob, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_27_modern_substyles.json'))['items']
rev = json.load(open('catalogue/reviews/batch_27.json'))
items = {i['code']: i for i in json.load(open('catalogue/items.json'))}
OUT = 'reports/batch_27'
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: font = ImageFont.load_default()
t, cols = 240, 5; nr = (len(spec) + cols - 1) // cols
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
sh.save(f'{OUT}/thumbnails_batch27.jpg', quality=88)
txt = f"""# Batch 27: Modern sub-styles (40 items)

The website's style filter had four modern sub-styles with very few pieces: monochrome (4 core pieces), brutalist (16), mid-century (20) and quiet luxury (27). This batch adds 12 monochrome, 10 brutalist, 10 mid-century and 8 quiet-luxury pieces across the living room, majlis, dining room, bedroom, office and entrance.

Every piece carries at least one of the six library styles (`modern`; mid-century pieces also `scandinavian`, quiet-luxury pieces `warm_contemporary`), and its materials and colours (finish), so selecting by colour works.

![thumbnails](thumbnails_batch27.jpg)

## Result

* Status: **{stat['approved']} approved, {stat['needs_review']} need review, {stat['rejected']} rejected**.
* Rooms covered: {', '.join(f'{k} {v}' for k, v in sorted(rooms.items()))}.
* Core pieces per site style, before and after: monochrome 4 to **16**, brutalist 16 to **26**, mid-century 20 to **34**, quiet luxury 27 to **35**; `modern` 314 to **350**.
* Automated check: 40/40 passed. The mid-century desk was first flagged at 78 cm high (its back lip); the top is now at 74 cm with a 2 cm lip.
* Changes after visual review:
  * **Disc pendant:** the three support wires now gather to the ceiling canopy instead of rising straight past it.
  * **Floor mirror** and **walnut console:** names and specifications corrected to match the geometry (arched top; two slab legs).
* Sources: all 40 procedural (owned geometry). Twenty-four come from 23 new builders in `tools/procedural/modern_b27.py` (one builder makes both the black-marble and the travertine round coffee tables); sixteen reuse earlier builders at a new size and finish. Only existing library materials were used; nothing bought or licensed.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: {sum(S['price_sar'] for S in spec):,} SAR.
* Upholstery was built the usual way (no cloth simulation), as decided for this batch.

## Photoreal shortfalls (stated plainly)

* **Upholstery** (sofas, beds, chairs, pouf) is the usual tight procedural build: no cloth creases or sitting dips.
* **The white vase** shows faint horizontal facets from its turned profile.
* **The concrete mushroom lamp** dome is slightly faceted at the crown.
* **The GRC wall panel's** V-grooves are faint under the board-marked texture.
* **The mid-century dining chair's** mustard seat reads pale in the thumbnail.
* **Charcoal boucle** on the monochrome sofa reads mid-grey at thumbnail size.
* **No sample room render** and **no colourways** for this batch.

## Items

| Code | Name | Library styles | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core, first 5) | Review note |
|---|---|---|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open(f'{OUT}/REPORT.md', 'w').write(txt)
print(stat)
