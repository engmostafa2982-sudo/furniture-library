"""Coverage of the library against the required room kits, and the plan for the next batches.

Reads catalogue/room_kits.json (the required categories per room, editable) and
catalogue/items.json (built by make_catalogue.py), and writes:
  catalogue/coverage.json   machine-readable matrix, gaps and batch plan
  catalogue/COVERAGE.md     the same as a report
  coverage.html             heat-map page, linked from index.html
Runs automatically at the end of tools/make_catalogue.py; can also be run alone:
  python3 -I tools/coverage.py [library root]
"""
import json, os, sys, math, copy, datetime

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = json.load(open(os.path.join(ROOT, "catalogue", "room_kits.json")))
ITEMS = [i for i in json.load(open(os.path.join(ROOT, "catalogue", "items.json"))) if i.get("status") != "rejected"]
STYLES = list(K["market_weight"]["styles"])
ROOMS = list(K["market_weight"]["rooms"])
TIER_W = {"core": 3, "complete": 2, "finish": 1}
STYLE_AR = {"modern": "مودرن", "warm_contemporary": "معاصر دافئ", "modern_classic": "كلاسيك حديث",
            "modern_arabic": "عربي حديث", "bohemian": "بوهيمي", "scandinavian": "إسكندنافي"}
CR = K["credit"]
BATCH = 40
N_PLAN = 6


def credit(item, style):
    st = item.get("styles") or []
    if not st or style not in st: return 0.0
    return CR["primary_style"] if st[0] == style else CR["secondary_style"]


def have_table():
    """have[(style, room)][cat_id] = credited count of library items."""
    H = {}
    for r in ROOMS:
        for s in STYLES:
            H[(s, r)] = {}
            for c in K["rooms"][r]["categories"]:
                H[(s, r)][c["id"]] = sum(credit(i, s) for i in ITEMS if r in (i.get("rooms") or []) and i["type"] in c["types"])
    return H


def cell_stats(H, s, r):
    cats = K["rooms"][r]["categories"]
    tot = sum(TIER_W[c["tier"]] for c in cats)
    got = sum(TIER_W[c["tier"]] * min(1.0, H[(s, r)][c["id"]] / c["min"]) for c in cats)
    gaps = [(c, math.ceil(max(0.0, c["min"] - H[(s, r)][c["id"]]) - 1e-9)) for c in cats]
    gaps = [(c, n) for c, n in gaps if n > 0]
    core_missing = [c for c, n in gaps if c["tier"] == "core"]
    return {"coverage": got / tot, "gaps": gaps, "core_missing": core_missing,
            "missing_weight": sum(TIER_W[c["tier"]] * n for c, n in gaps)}


def priority(H, s, r):
    st = cell_stats(H, s, r)
    mw = K["market_weight"]
    return mw["rooms"][r] * mw["styles"][s] * (st["missing_weight"] + 4 * len(st["core_missing"]))


def plan(H):
    """Greedy: each batch takes the highest-priority cell, fills its gaps (core first), then
    adds variety to its core categories (up to twice the minimum), then the gaps of the next
    cells in the same style, then of any style, until 40 items. Planned items are assumed to
    be made in that style (full credit)."""
    H = copy.deepcopy(H); out = []
    order = {"core": 0, "complete": 1, "finish": 2}
    for b in range(N_PLAN):
        cells = sorted(((priority(H, s, r), s, r) for s in STYLES for r in ROOMS), reverse=True)
        if cells[0][0] <= 0: break
        _, s0, r0 = cells[0]
        lines, n = [], 0

        def take(s, r, cat, k, why):
            nonlocal n
            k = min(k, BATCH - n)
            if k <= 0: return
            H[(s, r)][cat["id"]] += k; n += k
            lines.append({"style": s, "room": r, "category": cat["id"], "name_en": cat["name_en"], "name_ar": cat["name_ar"],
                          "tier": cat["tier"], "count": k, "why": why, "types": cat["types"]})

        def fill_gaps(s, r):
            for c, k in sorted(cell_stats(H, s, r)["gaps"], key=lambda g: order[g[0]["tier"]]):
                take(s, r, c, k, "gap")
        fill_gaps(s0, r0)
        for c in K["rooms"][r0]["categories"]:
            if c["tier"] == "core":
                take(s0, r0, c, math.floor(2 * c["min"] - H[(s0, r0)][c["id"]]), "variety")
        for _, s, r in cells[1:]:
            if s == s0: fill_gaps(s, r)
        for _, s, r in cells[1:]:
            if s != s0: fill_gaps(s, r)
        out.append({"batch": b + 1, "lead_style": s0, "lead_room": r0, "items": n, "lines": lines})
    return out


def main():
    H = have_table()
    M = {}
    for s in STYLES:
        for r in ROOMS:
            st = cell_stats(H, s, r)
            M[f"{s}|{r}"] = {"coverage": round(st["coverage"], 3), "priority": round(priority(H, s, r), 2),
                             "core_missing": [c["id"] for c in st["core_missing"]],
                             "gaps": [{"category": c["id"], "name_en": c["name_en"], "name_ar": c["name_ar"], "tier": c["tier"], "missing": n}
                                      for c, n in st["gaps"]],
                             "have": {k: round(v, 1) for k, v in H[(s, r)].items()}}
    P = plan(H)
    today = datetime.date.today().isoformat()
    json.dump({"generated": today, "items_counted": len(ITEMS), "styles": STYLES, "rooms": ROOMS, "matrix": M, "plan": P},
              open(os.path.join(ROOT, "catalogue", "coverage.json"), "w"), indent=1, ensure_ascii=False)
    overall = sum(v["coverage"] for v in M.values()) / len(M)
    full = sum(1 for v in M.values() if not v["core_missing"])

    # ------------------------------------------------------------ markdown
    md = [f"# Library coverage against the room kits", "",
          f"Generated {today} by `tools/coverage.py` from `catalogue/items.json` ({len(ITEMS)} items, rejected excluded) and the required kits in `catalogue/room_kits.json`. Updated automatically by `tools/make_catalogue.py` after every batch.", "",
          "How it is scored:",
          "* Each room has a required kit of categories. Each category has a minimum number of distinct items per style.",
          "* Tiers are weighted: core 3 (the room cannot be designed without it), complete 2, finish 1.",
          f"* An item counts fully for its first-listed style and {CR['secondary_style']} for the other styles it is tagged with.",
          "* A cell's coverage is the weighted share of its kit that is met.",
          "* Priority = room market weight x style market weight x (weighted missing items + 4 per missing core category). The market weights are estimates and can be edited in `room_kits.json`.", "",
          f"Overall coverage **{overall:.0%}**. **{full} of {len(M)}** style-room cells have every core category.", "",
          "## Matrix (coverage %, and missing core categories)", "",
          "| Style | " + " | ".join(ROOMS) + " |", "|---|" + "---|" * len(ROOMS)]
    for s in STYLES:
        md.append(f"| {s} | " + " | ".join(f"{M[f'{s}|{r}']['coverage']:.0%}" + (f" ({len(M[f'{s}|{r}']['core_missing'])} core)" if M[f'{s}|{r}']['core_missing'] else "")
                                         for r in ROOMS) + " |")
    md += ["", "## Batch plan (next batches, 40 items each)", "",
           "Recomputed after every batch, so the plan follows what was actually built. Batch 1 here is the next batch.", ""]
    for b in P:
        md.append(f"### Next batch {b['batch']}: {b['lead_room']}, {b['lead_style']} ({b['items']} items)")
        md.append("")
        md.append("| Style | Room | Category | Tier | Items | Why |")
        md.append("|---|---|---|---|---|---|")
        for l in b["lines"]:
            md.append(f"| {l['style']} | {l['room']} | {l['name_en']} ({l['name_ar']}) | {l['tier']} | {l['count']} | {l['why']} |")
        md.append("")
    md += ["## Gaps by cell (highest priority first)", ""]
    for k, v in sorted(M.items(), key=lambda kv: -kv[1]["priority"]):
        if not v["gaps"]: continue
        s, r = k.split("|")
        md.append(f"* **{s} / {r}**: coverage {v['coverage']:.0%}, priority {v['priority']}. Missing: " +
                  "; ".join(f"{g['name_en']} x{g['missing']} ({g['tier']})" for g in v["gaps"]))
    open(os.path.join(ROOT, "catalogue", "COVERAGE.md"), "w").write("\n".join(md) + "\n")

    # ------------------------------------------------------------ html
    def colour(p):
        h = int(120 * p)                                     # red 0 % -> green 100 %
        return f"hsl({h},60%,{88 - 18 * p:.0f}%)"
    rows = []
    for s in STYLES:
        tds = []
        for r in ROOMS:
            v = M[f"{s}|{r}"]
            tip = "&#10;".join(f"{g['name_ar']} ({g['name_en']}): ناقص {g['missing']} [{g['tier']}]" for g in v["gaps"]) or "مكتمل"
            core = f"<small>{len(v['core_missing'])} أساسي ناقص</small>" if v["core_missing"] else "<small>الأساسي كامل</small>"
            tds.append(f'<td style="background:{colour(v["coverage"])}" title="{tip}"><b>{v["coverage"]:.0%}</b><br>{core}</td>')
        rows.append(f"<tr><th>{STYLE_AR[s]}<br><small>{s}</small></th>{''.join(tds)}</tr>")
    head = "".join(f"<th>{K['rooms'][r]['name_ar']}<br><small>{r}</small></th>" for r in ROOMS)
    plan_html = []
    for b in P:
        trs = "".join(f"<tr><td>{STYLE_AR[l['style']]}</td><td>{K['rooms'][l['room']]['name_ar']}</td><td>{l['name_ar']}<br><small>{l['name_en']}</small></td>"
                      f"<td>{ {'core': 'أساسي', 'complete': 'استكمال', 'finish': 'لمسات'}[l['tier']]}</td><td>{l['count']}</td>"
                      f"<td>{'سد نقص' if l['why'] == 'gap' else 'تنويع'}</td></tr>" for l in b["lines"])
        plan_html.append(f"<h3>الدفعة القادمة {b['batch']}: {K['rooms'][b['lead_room']]['name_ar']} {STYLE_AR[b['lead_style']]} ({b['items']} قطعة)</h3>"
                         f"<table class=p><tr><th>الستايل</th><th>الأوضة</th><th>الفئة</th><th>المستوى</th><th>العدد</th><th>السبب</th></tr>{trs}</table>")
    html = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>تغطية المكتبة</title>
<style>body{{font-family:system-ui,Tahoma,sans-serif;margin:24px;color:#222}}table{{border-collapse:collapse;margin:12px 0}}
td,th{{border:1px solid #ccc;padding:8px 10px;text-align:center;vertical-align:middle}}th small,td small{{color:#555;font-weight:normal}}
table.p td{{text-align:right}}h3{{margin-top:28px}}.note{{color:#555;max-width:900px;line-height:1.6}}a{{color:#1a5fb4}}</style></head><body>
<h1>تغطية المكتبة مقابل القائمة الإلزامية لكل أوضة</h1>
<p class=note>اتعملت {today} من {len(ITEMS)} قطعة (من غير المرفوض). التغطية الكلية <b>{overall:.0%}</b>، و<b>{full} من {len(M)}</b> خانة فيها كل الفئات الأساسية.
النسبة = الجزء المتحقق من القائمة الإلزامية بالأوزان (أساسي 3، استكمال 2، لمسات 1). القطعة بتتحسب كاملة لستايلها الأول ونص للستايلات التانية المتعلّمة بيها.
عدّي بالماوس على أي خانة عشان تشوف الناقص. الصفحة دي بتتحدث أوتوماتيك مع كل دفعة.
<a href="index.html">رجوع للكتالوج</a> · <a href="catalogue/COVERAGE.md">التقرير الإنجليزي</a> · <a href="catalogue/room_kits.json">القائمة الإلزامية</a></p>
<table><tr><th></th>{head}</tr>{''.join(rows)}</table>
<h2>ترتيب الدفعات الجاية (40 قطعة لكل دفعة)</h2>
<p class=note>الترتيب بيتحسب من جديد بعد كل دفعة: الأولوية = وزن الأوضة في السوق × وزن الستايل × حجم النقص (والنقص في الأساسي أتقل). الأوزان تقديرية وتتعدل في room_kits.json.</p>
{''.join(plan_html)}
</body></html>"""
    open(os.path.join(ROOT, "coverage.html"), "w").write(html)
    print(f"coverage: overall {overall:.0%}, {full}/{len(M)} cells core-complete; plan {len(P)} batches; next = {P[0]['lead_room']}/{P[0]['lead_style']}" if P else "coverage: complete")


if __name__ == "__main__":
    main()
