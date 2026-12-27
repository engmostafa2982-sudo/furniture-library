"""Per-site-style piece lists and gaps, from items.json "site_styles" (written by tools/site_style_tags.py).
Usage: python3 -I tools/site_style_report.py [<root>]
Writes site_style_pieces.html (one section per style: core pieces, then 'works with a finish change')
and catalogue/SITE_STYLE_GAPS.md (which room essentials each style lacks among its core pieces)."""
import json, os, sys, html

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
J = lambda *p: json.load(open(os.path.join(ROOT, *p)))
TAX = J("catalogue", "site_taxonomy.json")
ITEMS = J("catalogue", "items.json"); ITEMS = ITEMS if isinstance(ITEMS, list) else ITEMS["items"]
e = html.escape
PUBLIC = "https://nluxnhjaeyufbxqsaqnz.supabase.co/storage/v1/object/public/library-web/"
# room essentials: a style can furnish a room on its own when each slot has a core piece
SLOTS = {"sofa": {"sofa", "majlis_seating"}, "armchair": {"armchair", "lounge_chair"}, "coffee_table": {"coffee_table"},
         "side_table": {"side_table", "tray_table"}, "rug": {"rug"}, "curtain": {"curtain", "blind"},
         "ceiling_light": {"pendant", "chandelier", "ceiling_light"}, "lamp": {"floor_lamp", "table_lamp", "wall_light", "wall_sconce", "wall_lamp", "lantern"},
         "bed": {"bed"}, "nightstand": {"nightstand"}, "wardrobe": {"wardrobe", "dresser"}, "dining_table": {"dining_table"},
         "dining_chair": {"dining_chair", "chair"}, "desk": {"desk"}, "storage": {"sideboard", "console", "bookcase", "cabinet", "tv_unit", "display_cabinet"},
         "mirror": {"mirror"}, "wall_art": {"wall_art", "art"}, "decor": {"vase", "bowl", "sculpture", "candle_holder", "candleholder", "decor_object", "tray", "incense_burner"},
         "cushion": {"throw_cushion", "floor_cushion", "throw"}, "door": {"door"}, "basin": {"basin", "vanity"}}
SLOT_AR = {"sofa": "كنبة", "armchair": "فوتيه", "coffee_table": "ترابيزة وسط", "side_table": "ترابيزة جانبية", "rug": "سجادة", "curtain": "ستارة",
           "ceiling_light": "إضاءة سقف", "lamp": "أباجورة/أبليك", "bed": "سرير", "nightstand": "كومودينو", "wardrobe": "دولاب/تسريحة",
           "dining_table": "ترابيزة سفرة", "dining_chair": "كرسي سفرة", "desk": "مكتب", "storage": "تخزين/كونسول", "mirror": "مراية",
           "wall_art": "لوحة", "decor": "إكسسوار", "cushion": "مخدات/ثروه", "door": "باب", "basin": "حوض/وحدة حمام"}
ROOMS = {"living": ["sofa", "armchair", "coffee_table", "side_table", "rug", "curtain", "ceiling_light", "lamp", "storage", "wall_art", "decor", "cushion"],
         "master_bedroom": ["bed", "nightstand", "wardrobe", "rug", "curtain", "ceiling_light", "lamp", "mirror"],
         "dining": ["dining_table", "dining_chair", "storage", "ceiling_light", "rug"],
         "bathroom": ["basin", "mirror", "lamp"]}
ROOM_AR = {"living": "معيشة", "master_bedroom": "نوم رئيسية", "dining": "سفرة", "bathroom": "حمام"}
slot_of = {t: s for s, ts in SLOTS.items() for t in ts}

out_md = ["# Site-style coverage and gaps", "",
          "Each of the 911 pieces is tagged with the site styles it fits as it is (**core**) and those it serves after a change of finish or fabric (**works**). "
          "The tags come from tools/site_style_tags.py (rules on library style, design family, name, materials and colours) plus hand overrides in catalogue/site_style_overrides.json after a visual review.",
          "", "A room counts as ready in a style when every essential slot has at least one core piece in that style.", "",
          "| Family | Style | Core | Works | Living | Bedroom | Dining | Bath | Missing core slots |", "|---|---|---|---|---|---|---|---|---|"]
secs = []; nav = []; summary = {}
for f in TAX["families"]:
    nav.append(f'<b>{e(f["name_ar"])}</b> ')
    for g in f["groups"]:
        for s in g["styles"]:
            sid = s["id"]
            core = [i for i in ITEMS if sid in i.get("site_styles", {}).get("core", [])]
            works = [i for i in ITEMS if sid in i.get("site_styles", {}).get("works", [])]
            have = {slot_of.get(i["type"]) for i in core} - {None}
            room = {r: [x for x in sl if x not in have] for r, sl in ROOMS.items()}
            miss = [x for x in SLOTS if x not in have]
            summary[sid] = {"core": len(core), "works": len(works), "missing": miss, "rooms": {r: not v for r, v in room.items()}}
            ok = lambda r: "✓" if not room[r] else f"−{len(room[r])}"
            out_md.append(f"| {f['name_en']} | {s['name_en']} (`{sid}`) | {len(core)} | {len(works)} | {ok('living')} | {ok('master_bedroom')} | {ok('dining')} | {ok('bathroom')} | {', '.join(miss)} |")
            nav.append(f'<a href="#{sid}">{e(s["name_ar"])} <small>{len(core)}</small></a> ')
            card = lambda i: (f'<div class="c"><img loading="lazy" src="{PUBLIC}{e(i["files"]["thumb"])}"><div>{e(i["name_ar"])}</div>'
                              f'<code>{e(i["code"])}</code></div>')
            rooms_html = " ".join(f'<span class="{"y" if not v else "n"}">{ROOM_AR[r]}: {"جاهزة" if not v else "ناقص " + "، ".join(SLOT_AR[x] for x in v)}</span>' for r, v in room.items())
            secs.append(f'<section id="{sid}"><h2>{e(s["name_ar"])} <small>{e(s["name_en"])} · {e(g["name_ar"])} · {e(f["name_ar"])}</small></h2>'
                        f'<p class="r">{rooms_html}</p><h3>مناسبة جداً ({len(core)})</h3><div class="g">{"".join(card(i) for i in core) or "<i>مفيش لسه</i>"}</div>'
                        f'<details><summary>تنفع بتغيير التشطيب أو القماش ({len(works)})</summary><div class="g">{"".join(card(i) for i in works)}</div></details></section>')
ready = sum(1 for v in summary.values() if v["rooms"]["living"])
page = f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>القطع حسب الـ101 ستايل</title><style>
body{{font-family:system-ui,"Noto Kufi Arabic",sans-serif;margin:0;background:#f6f4f0;color:#222}} header{{padding:16px 20px;background:#fff;border-bottom:1px solid #ddd}}
nav{{padding:10px 20px;line-height:2;font-size:13px;background:#fff;border-bottom:1px solid #ddd}} nav a{{margin-inline-end:8px;color:#5b4632;text-decoration:none}}
section{{padding:12px 20px;border-bottom:1px solid #e3ded6}} h2 small{{color:#777;font-weight:normal;font-size:13px}} h3{{font-size:14px;margin:8px 0}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}} .c{{background:#fff;border-radius:6px;padding:4px;font-size:11px}}
.c img{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:4px;background:#eee}} code{{font-size:9px;color:#888}}
.r span{{display:inline-block;margin:2px 4px;padding:2px 8px;border-radius:10px;font-size:12px}} .y{{background:#d8f0d2}} .n{{background:#f7ddd5}}
summary{{cursor:pointer;margin:8px 0;font-size:14px}}</style></head><body>
<header><h1>القطع حسب الـ101 ستايل</h1><p>كل قطعة متصنفة على الستايلات اللي تناسبها كما هي (مناسبة جداً) واللي تنفع لها بعد تغيير التشطيب أو القماش.
{ready} ستايل من 101 عندهم كل أساسيات غرفة المعيشة بقطع مناسبة جداً.</p></header><nav>{"".join(nav)}</nav>{"".join(secs)}</body></html>'''
open(os.path.join(ROOT, "site_style_pieces.html"), "w").write(page)
open(os.path.join(ROOT, "catalogue", "SITE_STYLE_GAPS.md"), "w").write("\n".join(out_md) + "\n")
json.dump(summary, open(os.path.join(ROOT, "catalogue", "site_style_summary.json"), "w"), indent=0)
print(f"styles {len(summary)}; living-ready {ready}; bedroom-ready {sum(v['rooms']['master_bedroom'] for v in summary.values())}; "
      f"dining-ready {sum(v['rooms']['dining'] for v in summary.values())}; bath-ready {sum(v['rooms']['bathroom'] for v in summary.values())}; "
      f"under 10 core: {sum(v['core'] < 10 for v in summary.values())}")
