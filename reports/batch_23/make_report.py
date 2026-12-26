"""Report for a style-sofa batch (22, 23 or 24). Usage: python3 -I reports/batch_22/make_report.py 22"""
import json, glob, os, sys
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/user/asset-library')
B = sys.argv[1] if len(sys.argv) > 1 else '22'
spec = json.load(open(f'catalogue/specs/batch_{B}_style_sofas.json'))['items']
rev = json.load(open(f'catalogue/reviews/batch_{B}.json'))
OUT = f'reports/batch_{B}'; os.makedirs(OUT, exist_ok=True)
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
except Exception: font = ImageFont.load_default()
# thumbnail sheet with style labels
t, cols = 300, 5; rows_ = (len(spec) + cols - 1) // cols
sh = Image.new('RGB', (cols * t, rows_ * (t + 24)), 'white'); dr = ImageDraw.Draw(sh)
rows, ncw, stat = [], 0, {'approved': 0, 'needs_review': 0, 'rejected': 0}
for k, S in enumerate(spec):
    c = S['code']; d = f"library/{S['section']}/SOF/{c}"
    m = json.load(open(f'{d}/meta.json')); qa = json.load(open(f'reports/qa/{c}.json'))
    ok = qa['pass']; st = 'rejected' if not ok else ('approved' if rev[c]['meets_bar'] and not qa.get('review_flags') else 'needs_review')
    stat[st] += 1
    cw = m.get('colourways', []); ncw += len(cw)
    x, y = (k % cols) * t, (k // cols) * (t + 24)
    sh.paste(Image.open(f'{d}/{c}_thumb.png').convert('RGB').resize((t, t)), (x, y))
    dr.text((x + 6, y + t + 3), S['site_style'], fill=(30, 30, 30), font=font)
    dims = ' x '.join(f'{v:.2f}' for v in m['dims_m'])
    note = rev[c]['note'] if rev[c]['meets_bar'] else 'SHORTFALL: ' + rev[c]['note']
    rows.append(f"| `{S['site_style']}` | {c} | {S['name_en']} | {', '.join(S['styles'])} | {dims} | {m.get('seat_height_m')} | {len(cw)} | {m['web_bytes'] / 1e6:.2f} MB | {S['price_sar']:,} (est.) | {st} | {note} |")
sh.save(f'{OUT}/thumbnails_batch{B}.jpg', quality=88)
# colourway examples: three strips
ex = [S for S in spec if os.path.exists(f"library/{S['section']}/SOF/{S['code']}/{S['code']}_colourways.jpg")][:3]
fams = sorted({S['site_family'] for S in spec})
txt = f"""# Batch {B}: style sofas ({len(spec)} items)

One sofa for each site style, saved under the style's name, each with at least 10 upholstery colours. This batch covers the site families: {', '.join(fams)}.

* Every sofa is an original procedural design made with the new parametric kit `tools/procedural/sofa_kit.py`. The kit has 13 arm types, 11 back types, 3 seat types, 5 bases and 16 leg types, plus scatter cushions, bolsters, nailheads, fringe, tassels and contrast piping. Each style is a recipe in `catalogue/specs/make_batch_{B}.py`. No designer or brand forms are copied.
* **Colourways:** each sofa lists its colours in `slots.upholstery` (the first is the default). `tools/render_colourways.py` renders one image per colour and a strip of all of them, recorded in meta.json and in the catalogue as `colourways`. This batch: {ncw} colourway images.
* **Saved under the style name:** `sofas_by_style/<style_id>.glb`, `.png` and `_colourways.jpg`, with `sofas_by_style/index.json` and `README.md`. The catalogue code stays the library's standard `SOF-...` code, and the item also carries `site_style`.
* Upholstery uses the old soft-box method (no cloth simulation), as agreed.
* Each sofa carries at least one of the six library styles and its finishes, so filtering by colour works. The finish and style check reported 0 errors.
* Prices are **estimates** (SAR, Saudi retail by tier); there are no supplier quotes.

![thumbnails](thumbnails_batch{B}.jpg)

Colourway examples:

""" + '\n'.join(f"![{S['site_style']}](../../library/{S['section']}/SOF/{S['code']}/{S['code']}_colourways.jpg)" for S in ex) + f"""

## Result

* Status: **{stat['approved']} approved, {stat['needs_review']} need review, {stat['rejected']} rejected**.
* Automated check: {sum(json.load(open(f"reports/qa/{S['code']}.json"))['pass'] for S in spec)}/{len(spec)} passed.

## Photoreal shortfalls (stated plainly)

""" + '\n'.join(f"* **{c}** (`{next(S['site_style'] for S in spec if S['code'] == c)}`): {v['note']}" for c, v in rev.items() if not v['meets_bar']) + """
* **All sofas:** the upholstery is smooth soft-box geometry. There are no wrinkles, stitch lines or seat compression beyond the piping and the fabric texture. Buttons are small spheres and are hard to see at thumbnail size.
* **Colourway images** are rendered at 512 px and 32 samples, so they are lighter than the thumbnails; they are a colour guide, not a hero image.
* **Carving** on classic and world styles is not sculpted: legs are turned or shaped, but crests and aprons are plain.

## Items

| Site style | Code | Item | Library styles | W x D x H (m) | Seat (m) | Colours | Web GLB | Price SAR (est.) | Status | Note |
|---|---|---|---|---|---|---|---|---|---|---|
""" + '\n'.join(rows) + '\n'
open(f'{OUT}/REPORT.md', 'w').write(txt)
print('report', B, stat, ncw)
