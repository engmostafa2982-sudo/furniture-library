# Library coverage against the room kits

Generated 2026-12-22 by `tools/coverage.py` from `catalogue/items.json` (689 items, rejected excluded) and the required kits in `catalogue/room_kits.json`. Updated automatically by `tools/make_catalogue.py` after every batch.

How it is scored:
* Each room has a required kit of categories. Each category has a minimum number of distinct items per style.
* Tiers are weighted: core 3 (the room cannot be designed without it), complete 2, finish 1.
* An item counts fully for its first-listed style and 0.5 for the other styles it is tagged with.
* A cell's coverage is the weighted share of its kit that is met.
* Priority = room market weight x style market weight x (weighted missing items + 4 per missing core category). The market weights are estimates and can be edited in `room_kits.json`.

Overall coverage **81%**. **18 of 48** style-room cells have every core category.

## Matrix (coverage %, and missing core categories)

| Style | majlis | living | master_bedroom | dining | bathroom | entrance | children_bedroom | home_office |
|---|---|---|---|---|---|---|---|---|
| modern_classic | 94% | 100% | 100% | 80% (2 core) | 100% | 100% | 18% (6 core) | 78% (3 core) |
| modern_arabic | 90% (1 core) | 82% (3 core) | 60% (3 core) | 75% (2 core) | 46% (6 core) | 77% (3 core) | 16% (7 core) | 63% (3 core) |
| modern | 83% (1 core) | 91% | 97% | 100% | 98% | 80% (3 core) | 75% (3 core) | 97% |
| warm_contemporary | 83% (1 core) | 100% | 100% | 97% | 100% | 83% (2 core) | 62% (3 core) | 76% (2 core) |
| scandinavian | 83% (2 core) | 96% (1 core) | 90% (2 core) | 100% | 80% (2 core) | 88% (2 core) | 100% | 95% (1 core) |
| bohemian | 80% | 94% (1 core) | 100% | 51% (4 core) | 28% (8 core) | 83% (2 core) | 65% (5 core) | 72% (2 core) |

## Batch plan (next batches, 40 items each)

Recomputed after every batch, so the plan follows what was actually built. Batch 1 here is the next batch.

### Next batch 1: bathroom, modern_arabic (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern_arabic | bathroom | WC (مرحاض) | core | 1 | gap |
| modern_arabic | bathroom | Basin mixer (خلاط مغسلة) | core | 1 | gap |
| modern_arabic | bathroom | Shower set (طقم دش) | core | 1 | gap |
| modern_arabic | bathroom | Shower screen / enclosure (حاجز / كابينة دش) | core | 1 | gap |
| modern_arabic | bathroom | Shower tray / drain (قاعدة / صرف دش) | core | 1 | gap |
| modern_arabic | bathroom | Lighting (إضاءة) | core | 1 | gap |
| modern_arabic | bathroom | Bath (بانيو) | complete | 1 | gap |
| modern_arabic | bathroom | Bath mixer / filler (خلاط بانيو) | complete | 1 | gap |
| modern_arabic | bathroom | Towel bar / ring / warmer (حامل فوط) | complete | 1 | gap |
| modern_arabic | bathroom | Roll holder (حامل مناديل) | complete | 1 | gap |
| modern_arabic | bathroom | Robe hooks (علاقات) | complete | 1 | gap |
| modern_arabic | bathroom | Bathroom storage (تخزين حمام) | complete | 1 | gap |
| modern_arabic | bathroom | Laundry basket (سلة غسيل) | complete | 1 | gap |
| modern_arabic | bathroom | Towels (فوط) | finish | 1 | gap |
| modern_arabic | bathroom | Bath mat (دواسة) | finish | 1 | gap |
| modern_arabic | bathroom | Shower set (طقم دش) | core | 1 | variety |
| modern_arabic | bathroom | Shower screen / enclosure (حاجز / كابينة دش) | core | 1 | variety |
| modern_arabic | bathroom | Shower tray / drain (قاعدة / صرف دش) | core | 1 | variety |
| modern_arabic | bathroom | Mirror (مراية) | core | 1 | variety |
| modern_arabic | bathroom | Lighting (إضاءة) | core | 2 | variety |
| modern_arabic | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| modern_arabic | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | gap |
| modern_arabic | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| modern_arabic | children_bedroom | Kids seating (كراسي أطفال) | core | 1 | gap |
| modern_arabic | children_bedroom | Rug (سجادة) | core | 1 | gap |
| modern_arabic | children_bedroom | Ceiling light (إضاءة سقف) | core | 1 | gap |
| modern_arabic | children_bedroom | Table / floor lamp (أباجورة) | core | 1 | gap |
| modern_arabic | children_bedroom | Nightstand (كومودينو) | complete | 1 | gap |
| modern_arabic | children_bedroom | Baskets / toy boxes (سلال وصناديق لعب) | complete | 1 | gap |
| modern_arabic | children_bedroom | Wall shelf (رف حائط) | complete | 1 | gap |
| modern_arabic | children_bedroom | Play items (ألعاب) | complete | 1 | gap |
| modern_arabic | children_bedroom | Wall art (لوحات) | finish | 2 | gap |
| modern_arabic | children_bedroom | Cushions / throws (خداديات وشالات) | finish | 1 | gap |
| modern_arabic | master_bedroom | Bed (سرير) | core | 2 | gap |
| modern_arabic | master_bedroom | Nightstand (كومودينو) | core | 1 | gap |

### Next batch 2: children_bedroom, modern_classic (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern_classic | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| modern_classic | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | gap |
| modern_classic | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| modern_classic | children_bedroom | Kids seating (كراسي أطفال) | core | 1 | gap |
| modern_classic | children_bedroom | Rug (سجادة) | core | 1 | gap |
| modern_classic | children_bedroom | Table / floor lamp (أباجورة) | core | 1 | gap |
| modern_classic | children_bedroom | Nightstand (كومودينو) | complete | 1 | gap |
| modern_classic | children_bedroom | Baskets / toy boxes (سلال وصناديق لعب) | complete | 2 | gap |
| modern_classic | children_bedroom | Wall shelf (رف حائط) | complete | 1 | gap |
| modern_classic | children_bedroom | Play items (ألعاب) | complete | 1 | gap |
| modern_classic | children_bedroom | Wall art (لوحات) | finish | 2 | gap |
| modern_classic | children_bedroom | Cushions / throws (خداديات وشالات) | finish | 1 | gap |
| modern_classic | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | variety |
| modern_classic | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | variety |
| modern_classic | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | variety |
| modern_classic | children_bedroom | Kids seating (كراسي أطفال) | core | 1 | variety |
| modern_classic | children_bedroom | Rug (سجادة) | core | 1 | variety |
| modern_classic | children_bedroom | Table / floor lamp (أباجورة) | core | 1 | variety |
| modern_classic | home_office | Desk (مكتب) | core | 2 | gap |
| modern_classic | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| modern_classic | home_office | Storage / bookcase (تخزين / مكتبة) | core | 1 | gap |
| modern_classic | home_office | Desk accessories (إكسسوارات مكتب) | complete | 2 | gap |
| modern_classic | dining | Dining table (ترابيزة سفرة) | core | 1 | gap |
| modern_classic | dining | Dining chair (كرسي سفرة) | core | 1 | gap |
| modern_classic | dining | Serving trolley (ترولي تقديم) | complete | 1 | gap |
| modern_classic | dining | Table setting (أدوات سفرة) | complete | 1 | gap |
| modern_classic | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| bohemian | bathroom | WC (مرحاض) | core | 1 | gap |
| bohemian | bathroom | Shattaf (شطاف) | core | 1 | gap |
| bohemian | bathroom | Vanity unit (وحدة مغسلة) | core | 1 | gap |
| bohemian | bathroom | Basin mixer (خلاط مغسلة) | core | 1 | gap |

### Next batch 3: living, modern_arabic (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern_arabic | living | Sofa (كنبة) | core | 1 | gap |
| modern_arabic | living | Armchair (كرسي فوتيه) | core | 2 | gap |
| modern_arabic | living | Rug (سجادة) | core | 1 | gap |
| modern_arabic | living | Throw cushions (خداديات) | complete | 1 | gap |
| modern_arabic | living | Throw (شال كنبة) | complete | 1 | gap |
| modern_arabic | living | Wall art (لوحات) | finish | 1 | gap |
| modern_arabic | living | Sofa (كنبة) | core | 1 | variety |
| modern_arabic | living | Armchair (كرسي فوتيه) | core | 2 | variety |
| modern_arabic | living | Side table (طاولة جانبية) | core | 1 | variety |
| modern_arabic | living | Rug (سجادة) | core | 1 | variety |
| modern_arabic | living | Curtains / blinds (ستائر) | core | 1 | variety |
| modern_arabic | living | Ceiling light (إضاءة سقف) | core | 1 | variety |
| modern_arabic | living | Floor / table lamp (أباجورة) | core | 1 | variety |
| modern_arabic | master_bedroom | Nightstand (كومودينو) | core | 1 | gap |
| modern_arabic | master_bedroom | Wardrobe (دولاب) | core | 1 | gap |
| modern_arabic | master_bedroom | Dresser / dressing table (تسريحة / شوفونيرة) | complete | 1 | gap |
| modern_arabic | master_bedroom | Armchair / chaise (فوتيه / شيزلونج) | complete | 1 | gap |
| modern_arabic | master_bedroom | Throws and cushions (شالات وخداديات) | complete | 1 | gap |
| modern_arabic | master_bedroom | Wall art (لوحات) | finish | 1 | gap |
| modern_arabic | dining | Dining table (ترابيزة سفرة) | core | 2 | gap |
| modern_arabic | dining | Dining chair (كرسي سفرة) | core | 2 | gap |
| modern_arabic | dining | Serving trolley (ترولي تقديم) | complete | 1 | gap |
| modern_arabic | dining | Wall art (لوحات) | finish | 1 | gap |
| modern_arabic | home_office | Desk (مكتب) | core | 2 | gap |
| modern_arabic | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| modern_arabic | home_office | Storage / bookcase (تخزين / مكتبة) | core | 1 | gap |
| modern_arabic | home_office | Reading chair (كرسي قراءة) | complete | 1 | gap |
| modern_arabic | home_office | Desk accessories (إكسسوارات مكتب) | complete | 2 | gap |
| modern_arabic | entrance | Console / foyer table (كونسول مدخل) | core | 1 | gap |
| modern_arabic | entrance | Shoe storage (جزامة) | core | 1 | gap |
| modern_arabic | entrance | Coat hooks / stand (شماعة) | core | 1 | gap |
| modern_arabic | majlis | Rug (سجادة) | core | 1 | gap |
| modern_arabic | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 1 | gap |

### Next batch 4: children_bedroom, warm_contemporary (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| warm_contemporary | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| warm_contemporary | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | gap |
| warm_contemporary | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| warm_contemporary | children_bedroom | Baskets / toy boxes (سلال وصناديق لعب) | complete | 1 | gap |
| warm_contemporary | children_bedroom | Play items (ألعاب) | complete | 1 | gap |
| warm_contemporary | children_bedroom | Wall art (لوحات) | finish | 2 | gap |
| warm_contemporary | children_bedroom | Cushions / throws (خداديات وشالات) | finish | 1 | gap |
| warm_contemporary | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | variety |
| warm_contemporary | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 1 | variety |
| warm_contemporary | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | variety |
| warm_contemporary | children_bedroom | Table / floor lamp (أباجورة) | core | 1 | variety |
| warm_contemporary | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 1 | gap |
| warm_contemporary | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| warm_contemporary | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 2 | gap |
| warm_contemporary | majlis | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |
| warm_contemporary | home_office | Desk (مكتب) | core | 2 | gap |
| warm_contemporary | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| warm_contemporary | home_office | Desk accessories (إكسسوارات مكتب) | complete | 3 | gap |
| warm_contemporary | entrance | Shoe storage (جزامة) | core | 1 | gap |
| warm_contemporary | entrance | Coat hooks / stand (شماعة) | core | 1 | gap |
| warm_contemporary | entrance | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |
| warm_contemporary | dining | Serving trolley (ترولي تقديم) | complete | 1 | gap |
| bohemian | bathroom | Shower set (طقم دش) | core | 1 | gap |
| bohemian | bathroom | Shower screen / enclosure (حاجز / كابينة دش) | core | 1 | gap |
| bohemian | bathroom | Shower tray / drain (قاعدة / صرف دش) | core | 1 | gap |
| bohemian | bathroom | Lighting (إضاءة) | core | 2 | gap |
| bohemian | bathroom | Bath (بانيو) | complete | 1 | gap |
| bohemian | bathroom | Bath mixer / filler (خلاط بانيو) | complete | 1 | gap |
| bohemian | bathroom | Towel bar / ring / warmer (حامل فوط) | complete | 1 | gap |
| bohemian | bathroom | Roll holder (حامل مناديل) | complete | 1 | gap |

### Next batch 5: children_bedroom, modern (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 1 | gap |
| modern | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 1 | gap |
| modern | children_bedroom | Rug (سجادة) | core | 1 | gap |
| modern | children_bedroom | Nightstand (كومودينو) | complete | 1 | gap |
| modern | children_bedroom | Baskets / toy boxes (سلال وصناديق لعب) | complete | 2 | gap |
| modern | children_bedroom | Play items (ألعاب) | complete | 1 | gap |
| modern | children_bedroom | Wall art (لوحات) | finish | 2 | gap |
| modern | children_bedroom | Cushions / throws (خداديات وشالات) | finish | 1 | gap |
| modern | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 1 | variety |
| modern | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 1 | variety |
| modern | entrance | Console / foyer table (كونسول مدخل) | core | 1 | gap |
| modern | entrance | Shoe storage (جزامة) | core | 1 | gap |
| modern | entrance | Coat hooks / stand (شماعة) | core | 1 | gap |
| modern | entrance | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |
| modern | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | gap |
| modern | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| modern | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 1 | gap |
| modern | living | Throw cushions (خداديات) | complete | 2 | gap |
| modern | living | Throw (شال كنبة) | complete | 1 | gap |
| modern | home_office | Desk accessories (إكسسوارات مكتب) | complete | 2 | gap |
| modern | master_bedroom | Throws and cushions (شالات وخداديات) | complete | 1 | gap |
| modern | bathroom | Robe hooks (علاقات) | complete | 1 | gap |
| bohemian | dining | Dining table (ترابيزة سفرة) | core | 2 | gap |
| bohemian | dining | Dining chair (كرسي سفرة) | core | 2 | gap |
| bohemian | dining | Sideboard / display (بوفيه / فاترينة) | core | 1 | gap |
| bohemian | dining | Curtains (ستائر) | core | 1 | gap |
| bohemian | dining | Serving trolley (ترولي تقديم) | complete | 1 | gap |
| bohemian | dining | Table setting (أدوات سفرة) | complete | 1 | gap |
| scandinavian | majlis | Majlis seating / sofa (جلسة مجلس / كنب) | core | 2 | gap |
| scandinavian | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 1 | gap |
| scandinavian | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| scandinavian | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 1 | gap |

### Next batch 6: bathroom, scandinavian (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| scandinavian | bathroom | Shattaf (شطاف) | core | 1 | gap |
| scandinavian | bathroom | Lighting (إضاءة) | core | 1 | gap |
| scandinavian | bathroom | Bath (بانيو) | complete | 1 | gap |
| scandinavian | bathroom | Bath mixer / filler (خلاط بانيو) | complete | 1 | gap |
| scandinavian | bathroom | Roll holder (حامل مناديل) | complete | 1 | gap |
| scandinavian | bathroom | Robe hooks (علاقات) | complete | 1 | gap |
| scandinavian | bathroom | Vanity accessories (إكسسوارات مغسلة) | finish | 1 | gap |
| scandinavian | bathroom | Shower niche (تجويف دش) | finish | 1 | gap |
| scandinavian | bathroom | Stool / caddy / bench (مقعد / حامل بانيو) | finish | 1 | gap |
| scandinavian | bathroom | WC (مرحاض) | core | 1 | variety |
| scandinavian | bathroom | Shower set (طقم دش) | core | 1 | variety |
| scandinavian | bathroom | Shower screen / enclosure (حاجز / كابينة دش) | core | 1 | variety |
| scandinavian | bathroom | Lighting (إضاءة) | core | 1 | variety |
| scandinavian | master_bedroom | Nightstand (كومودينو) | core | 1 | gap |
| scandinavian | master_bedroom | Wardrobe (دولاب) | core | 1 | gap |
| scandinavian | master_bedroom | Throws and cushions (شالات وخداديات) | complete | 1 | gap |
| scandinavian | entrance | Console / foyer table (كونسول مدخل) | core | 1 | gap |
| scandinavian | entrance | Shoe storage (جزامة) | core | 1 | gap |
| scandinavian | living | Coffee table (طاولة وسط) | core | 1 | gap |
| scandinavian | living | Throw cushions (خداديات) | complete | 1 | gap |
| scandinavian | living | Mirror (مراية) | finish | 1 | gap |
| scandinavian | home_office | Office chair (كرسي مكتب) | core | 1 | gap |
| bohemian | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| bohemian | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 1 | gap |
| bohemian | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| bohemian | children_bedroom | Ceiling light (إضاءة سقف) | core | 1 | gap |
| bohemian | children_bedroom | Table / floor lamp (أباجورة) | core | 1 | gap |
| bohemian | children_bedroom | Nightstand (كومودينو) | complete | 1 | gap |
| bohemian | home_office | Desk (مكتب) | core | 2 | gap |
| bohemian | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| bohemian | home_office | Desk accessories (إكسسوارات مكتب) | complete | 3 | gap |
| bohemian | entrance | Console / foyer table (كونسول مدخل) | core | 2 | gap |
| bohemian | entrance | Doors (أبواب) | core | 1 | gap |
| bohemian | entrance | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |

## Gaps by cell (highest priority first)

* **modern_arabic / bathroom**: coverage 46%, priority 46.4. Missing: WC x1 (core); Basin mixer x1 (core); Shower set x1 (core); Shower screen / enclosure x1 (core); Shower tray / drain x1 (core); Lighting x1 (core); Bath x1 (complete); Bath mixer / filler x1 (complete); Towel bar / ring / warmer x1 (complete); Roll holder x1 (complete); Robe hooks x1 (complete); Bathroom storage x1 (complete); Laundry basket x1 (complete); Towels x1 (finish); Bath mat x1 (finish)
* **modern_arabic / children_bedroom**: coverage 16%, priority 39.6. Missing: Bed / cot x2 (core); Clothes and toy storage x2 (core); Desk / play table x1 (core); Kids seating x1 (core); Rug x1 (core); Ceiling light x1 (core); Table / floor lamp x1 (core); Nightstand x1 (complete); Baskets / toy boxes x1 (complete); Wall shelf x1 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern_classic / children_bedroom**: coverage 18%, priority 36.6. Missing: Bed / cot x2 (core); Clothes and toy storage x2 (core); Desk / play table x1 (core); Kids seating x1 (core); Rug x1 (core); Table / floor lamp x1 (core); Nightstand x1 (complete); Baskets / toy boxes x2 (complete); Wall shelf x1 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern_arabic / master_bedroom**: coverage 60%, priority 30.6. Missing: Bed x2 (core); Nightstand x2 (core); Wardrobe x1 (core); Dresser / dressing table x1 (complete); Armchair / chaise x1 (complete); Throws and cushions x1 (complete); Wall art x1 (finish)
* **bohemian / bathroom**: coverage 28%, priority 29.2. Missing: WC x1 (core); Shattaf x1 (core); Vanity unit x1 (core); Basin mixer x1 (core); Shower set x1 (core); Shower screen / enclosure x1 (core); Shower tray / drain x1 (core); Lighting x2 (core); Bath x1 (complete); Bath mixer / filler x1 (complete); Towel bar / ring / warmer x1 (complete); Roll holder x1 (complete); Robe hooks x1 (complete); Bathroom storage x1 (complete); Vanity accessories x1 (finish); Shower niche x1 (finish)
* **modern_arabic / living**: coverage 82%, priority 26.1. Missing: Sofa x1 (core); Armchair x2 (core); Rug x1 (core); Throw cushions x1 (complete); Throw x1 (complete); Wall art x1 (finish)
* **modern_arabic / dining**: coverage 75%, priority 18.4. Missing: Dining table x2 (core); Dining chair x2 (core); Serving trolley x1 (complete); Wall art x1 (finish)
* **warm_contemporary / children_bedroom**: coverage 62%, priority 18.36. Missing: Bed / cot x2 (core); Clothes and toy storage x2 (core); Desk / play table x1 (core); Baskets / toy boxes x1 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern / children_bedroom**: coverage 75%, priority 17.28. Missing: Bed / cot x1 (core); Clothes and toy storage x1 (core); Rug x1 (core); Nightstand x1 (complete); Baskets / toy boxes x2 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern_arabic / home_office**: coverage 63%, priority 16.5. Missing: Desk x2 (core); Office chair x2 (core); Storage / bookcase x1 (core); Reading chair x1 (complete); Desk accessories x2 (complete)
* **modern_classic / home_office**: coverage 78%, priority 15.5. Missing: Desk x2 (core); Office chair x2 (core); Storage / bookcase x1 (core); Desk accessories x2 (complete)
* **bohemian / dining**: coverage 51%, priority 15.2. Missing: Dining table x2 (core); Dining chair x2 (core); Sideboard / display x1 (core); Curtains x1 (core); Serving trolley x1 (complete); Table setting x1 (complete)
* **modern_arabic / entrance**: coverage 77%, priority 14.7. Missing: Console / foyer table x1 (core); Shoe storage x1 (core); Coat hooks / stand x1 (core)
* **modern_classic / dining**: coverage 80%, priority 14.4. Missing: Dining table x1 (core); Dining chair x1 (core); Serving trolley x1 (complete); Table setting x1 (complete)
* **modern / entrance**: coverage 80%, priority 13.86. Missing: Console / foyer table x1 (core); Shoe storage x1 (core); Coat hooks / stand x1 (core); Wall panels / mouldings x1 (finish)
* **modern / majlis**: coverage 83%, priority 12.6. Missing: Back and floor cushions x2 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x1 (complete)
* **warm_contemporary / majlis**: coverage 83%, priority 12.6. Missing: Back and floor cushions x1 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x2 (complete); Wall panels / mouldings x1 (finish)
* **scandinavian / majlis**: coverage 83%, priority 12.6. Missing: Majlis seating / sofa x2 (core); Back and floor cushions x1 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x1 (complete)
* **modern_arabic / majlis**: coverage 90%, priority 12.0. Missing: Rug x1 (core); Arabic coffee / tea service x1 (complete); Armchair x1 (complete); Wall art x1 (finish)
* **scandinavian / bathroom**: coverage 80%, priority 12.0. Missing: Shattaf x1 (core); Lighting x1 (core); Bath x1 (complete); Bath mixer / filler x1 (complete); Roll holder x1 (complete); Robe hooks x1 (complete); Vanity accessories x1 (finish); Shower niche x1 (finish); Stool / caddy / bench x1 (finish)
* **bohemian / children_bedroom**: coverage 65%, priority 12.0. Missing: Bed / cot x2 (core); Clothes and toy storage x1 (core); Desk / play table x1 (core); Ceiling light x1 (core); Table / floor lamp x1 (core); Nightstand x1 (complete)
* **warm_contemporary / home_office**: coverage 76%, priority 11.7. Missing: Desk x2 (core); Office chair x2 (core); Desk accessories x3 (complete)
* **warm_contemporary / entrance**: coverage 83%, priority 9.45. Missing: Shoe storage x1 (core); Coat hooks / stand x1 (core); Wall panels / mouldings x1 (finish)
* **scandinavian / master_bedroom**: coverage 90%, priority 8.64. Missing: Nightstand x1 (core); Wardrobe x1 (core); Throws and cushions x1 (complete)
* **bohemian / home_office**: coverage 72%, priority 6.5. Missing: Desk x2 (core); Office chair x2 (core); Desk accessories x3 (complete)
* **bohemian / entrance**: coverage 83%, priority 6.3. Missing: Console / foyer table x2 (core); Doors x1 (core); Wall panels / mouldings x1 (finish)
* **scandinavian / entrance**: coverage 88%, priority 5.88. Missing: Console / foyer table x1 (core); Shoe storage x1 (core)
* **scandinavian / living**: coverage 96%, priority 5.4. Missing: Coffee table x1 (core); Throw cushions x1 (complete); Mirror x1 (finish)
* **modern / living**: coverage 91%, priority 4.86. Missing: Throw cushions x2 (complete); Throw x1 (complete)
* **bohemian / majlis**: coverage 80%, priority 4.5. Missing: Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x2 (complete); Display / storage x1 (complete); Wall panels / mouldings x1 (finish)
* **bohemian / living**: coverage 94%, priority 4.05. Missing: Sofa x1 (core); Console / sideboard x1 (complete)
* **scandinavian / home_office**: coverage 95%, priority 2.1. Missing: Office chair x1 (core)
* **modern_classic / majlis**: coverage 94%, priority 2.0. Missing: Incense burner (mabkhara) x1 (complete)
* **modern / home_office**: coverage 97%, priority 1.8. Missing: Desk accessories x2 (complete)
* **modern / master_bedroom**: coverage 97%, priority 1.62. Missing: Throws and cushions x1 (complete)
* **modern / bathroom**: coverage 98%, priority 1.44. Missing: Robe hooks x1 (complete)
* **warm_contemporary / dining**: coverage 97%, priority 1.44. Missing: Serving trolley x1 (complete)
