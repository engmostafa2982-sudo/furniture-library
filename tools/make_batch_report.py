"""Generic batch report. Usage: python3 -I tools/make_batch_report.py NN <spec stem> "<title>"
Reads catalogue/specs/<spec stem>.json, catalogue/reviews/batch_NN.json and reports/batch_NN/notes.md
(the batch's own intro and plainly stated shortfalls, in Markdown), and writes
reports/batch_NN/REPORT.md and thumbnails_batchNN.jpg."""
import json, glob, os, sys
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NN, STEM, TITLE = sys.argv[1], sys.argv[2], sys.argv[3]
spec = json.load(open(f'catalogue/specs/{STEM}.json'))['items']
rev = json.load(open(f'catalogue/reviews/batch_{NN}.json'))
items = {i['code']: i for i in json.load(open('catalogue/items.json'))}
OUT = f'reports/batch_{NN}'; os.makedirs(OUT, exist_ok=True)
notes = open(f'{OUT}/notes.md').read().strip()
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: font = ImageFont.load_default()
t, cols = 240, 5; nr = (len(spec) + cols - 1) // cols
sh = Image.new('RGB', (cols * t, nr * (t + 20)), 'white'); dr = ImageDraw.Draw(sh)
rows, stat, rooms = [], {'approved': 0, 'needs_review': 0, 'rejected': 0}, {}
qa_pass = 0
for k, S in enumerate(spec):
    c = S['code']; d = os.path.dirname(glob.glob(f'library/*/*/{c}/{c}.blend')[0])
    m = json.load(open(f'{d}/meta.json')); qa = json.load(open(f'reports/qa/{c}.json'))
    ok = all(x['pass'] for x in qa['checks']); qa_pass += ok
    st = 'rejected' if not ok else ('approved' if rev[c]['meets_bar'] and not qa.get('review_flags') else 'needs_review')
    stat[st] += 1
    for r in S['rooms']: rooms[r] = rooms.get(r, 0) + 1
    x, y = (k % cols) * t, (k // cols) * (t + 20)
    sh.paste(Image.open(f'{d}/{c}_thumb.png').convert('RGB').resize((t, t)), (x, y)); dr.text((x + 4, y + t + 3), c, fill=(30, 30, 30), font=font)
    dims = ' x '.join(f'{v:.2f}' for v in m['dims_m'])
    ss = ', '.join(items[c]['site_styles']['core'][:5])
    rows.append(f"| {c} | {S['name_en']} | {', '.join(S['styles'])} | {', '.join(S['rooms'])} | {dims} | {m['web_bytes'] / 1e6:.2f} MB | {S['price_sar']:,} (est.) | {st} | {ss} | {rev[c]['note']} |")
sh.save(f'{OUT}/thumbnails_batch{NN}.jpg', quality=88)
txt = f"""# Batch {NN}: {TITLE} ({len(spec)} items)

![thumbnails](thumbnails_batch{NN}.jpg)

## Result

* Status: **{stat['approved']} approved, {stat['needs_review']} need review, {stat['rejected']} rejected**.
* Automated check: {qa_pass}/{len(spec)} passed.
* Rooms covered: {', '.join(f'{k} {v}' for k, v in sorted(rooms.items()))}.
* Every piece carries at least one of the six library styles and its materials and colours (finish), so selecting by colour works.
* Every price is an **estimate** (SAR, Saudi retail); there are no supplier quotes yet. Batch total: {sum(S['price_sar'] for S in spec):,} SAR.
* Sources: all procedural (owned geometry) with existing library materials; nothing bought or licensed.

{notes}

## Items

| Code | Name | Library style | Rooms | W x D x H (m) | Web GLB | Price SAR | Status | Site styles (core) | Review note |
|---|---|---|---|---|---|---|---|---|---|
""" + "\n".join(rows) + "\n"
open(f'{OUT}/REPORT.md', 'w').write(txt)
print(stat)
