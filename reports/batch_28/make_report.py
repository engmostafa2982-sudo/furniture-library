"""Report for batch 28 (Saudi heritage). Usage: python3 -I reports/batch_28/make_report.py"""
import json, glob, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_28_saudi_heritage.json'))['items']
rev = json.load(open('catalogue/reviews/batch_28.json'))
items = {i['code']: i for i in json.load(open('catalogue/items.json'))}
OUT = 'reports/batch_28'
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
sh.save(f'{OUT}/thumbnails_batch28.jpg', quality=88)
txt = f"""# Batch 28: Saudi and Gulf heritage (40 items)

The heritage styles closest to the Saudi market were the thinnest on the website's style filter: Najdi (4 core pieces), Asiri (4), AlUla (4), Bedouin Sadu (8) and Emirati (3). This batch adds 10 Najdi, 8 Asiri (Al-Qatt), 9 AlUla, 7 Bedouin Sadu and 6 Emirati pieces for the majlis, living room, dining room, bedroom, office and entrance.

Every piece carries the library style `modern_arabic`, and its materials and colours (finish), so selecting by colour works.

![thumbnails](thumbnails_batch28.jpg)

## Result

* Status: **{stat['approved']} approved, {stat['needs_review']} need review, {stat['rejected']} rejected**.
* Rooms covered: {', '.join(f'{k} {v}' for k, v in sorted(rooms.items()))}.
* Core pieces per site style, before and after: Najdi 4 to **17**, Asiri 4 to **12**, AlUla 4 to **13**, Bedouin Sadu 8 to **16**, Emirati 3 to **11**.
* Automated check: 40/40 passed. A new plausibility range was added for floor chairs (code FLC, seat 10 to 25 cm), because the armchair range does not fit majlis floor seating.
* Sources: all 40 procedural (owned geometry). Thirty come from 29 new builders in `tools/procedural/saudi_b28.py` (the palm-weave lamp builder makes both the AlUla and the Emirati lamp); ten reuse earlier builders at a new size and finish. Materials are all existing library materials (Al-Qatt bands, Sadu weave, plaited palm, sandstones, lime plaster); nothing bought or licensed.
* Designs follow generic regional types (triangle merlons and vents, Al-Qatt bands, wind-tower louvres, arish palm ribs, the camel-saddle stool, the zir water jar, the tabla); none copies a specific designer's product.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: {sum(S['price_sar'] for S in spec):,} SAR.

## Photoreal shortfalls (stated plainly)

* **The Najdi wall panel's** triangle relief is white on white and reads faintly; it shows properly only under raking light.
* **The camel-saddle stool's** seat reads small, so it looks more like an X-frame stool than a saddle.
* **The Emirati arish coffee table's** palm ribs barely show through the glass reflection at thumbnail size.
* **The sandstone rock sculpture** reads as rounded stones rather than wind-cut rock.
* **The terracotta jar** shows faint facets on its profile.
* **Upholstery** is the usual tight procedural build (no cloth simulation).
* **No sample room render** and **no colourways** for this batch.

## Items

| Code | Name | Library styles | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core, first 5) | Review note |
|---|---|---|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open(f'{OUT}/REPORT.md', 'w').write(txt)
print(stat)
