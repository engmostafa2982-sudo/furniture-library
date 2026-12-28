"""Report for batch 26 (modern, thin slots). Usage: python3 -I reports/batch_26/make_report.py"""
import json, glob, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/user/asset-library')
spec = json.load(open('catalogue/specs/batch_26_modern_thin.json'))['items']
rev = json.load(open('catalogue/reviews/batch_26.json'))
items = {i['code']: i for i in json.load(open('catalogue/items.json'))}
OUT = 'reports/batch_26'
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
sh.save(f'{OUT}/thumbnails_batch26.jpg', quality=88)
txt = f"""# Batch 26: Modern, the last thin slots (20 items)

After batch 25, five modern room-kit slots still had only one piece: the children's nightstand, the dining serving trolley, entrance joinery (wall panels and mouldings), the bathroom roll holder and robe hooks. This batch adds four pieces to each. It is 20 items, not 40, because eight variants of a roll holder or a hook would be repetition, not choice.

Every piece carries the library style `modern` (some also `scandinavian` or `warm_contemporary`), and its materials and colours (finish), so selecting by colour works.

![thumbnails](thumbnails_batch26.jpg)

## Result

* Status: **{stat['approved']} approved, {stat['needs_review']} need review, {stat['rejected']} rejected**.
* Rooms covered: {', '.join(f'{k} {v}' for k, v in sorted(rooms.items()))}.
* The `modern` site style now has **314 core pieces** (294 after batch 25, 248 before it). **Every modern room-kit category now has at least two pieces**, in all eight rooms.
* Automated check: 20/20 passed in the end. The reeded wall panel first failed on collapsed faces (one long profile); it is now a backing board with separate reeds.
* Changes after visual review:
  * **Double roll holder:** the first version, two arms pointing apart on one plate, read like a barbell. It now has two arms one above the other on a tall plate, the lower for the roll in use.
  * **Compact trolley:** the reused builder makes a square three-shelf trolley, so its name no longer says "round".
* Sources: all 20 procedural (owned geometry). Twelve come from new builders in `tools/procedural/modern_b26.py`; eight reuse earlier builders at a new size and finish (floating and kids' nightstands, tea and compact trolleys, slat panel, niche, covered roll holder, hook bar). Only existing library materials were used; nothing bought or licensed.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: {sum(S['price_sar'] for S in spec):,} SAR.

## Photoreal shortfalls (stated plainly)

* **Toilet rolls** use the rice-paper texture, so the fibres read slightly too strong close up.
* **The shadow-gap skirting** only reads properly set into a plastered wall; on its own it is a thin black bar.
* **The slat panel's** black felt backing barely shows in the thumbnail.
* **The floating nightstand** has a plain drawer front (push-to-open), with no visible pull.
* **No sample room render** and **no colourways** for this batch.

## Items

| Code | Name | Library styles | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core, first 5) | Review note |
|---|---|---|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open(f'{OUT}/REPORT.md', 'w').write(txt)
print(stat)
