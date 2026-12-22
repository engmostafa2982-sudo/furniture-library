# Library coverage against the room kits

Generated 2026-12-22 by `tools/coverage.py` from `catalogue/items.json` (689 items, rejected excluded) and the required kits in `catalogue/room_kits.json`. Updated automatically by `tools/make_catalogue.py` after every batch.

How it is scored:
* Each room has a required kit of categories. Each category has a minimum number of distinct items per style.
* Tiers are weighted: core 3 (the room cannot be designed without it), complete 2, finish 1.
* An item counts fully for its first-listed style and 0.5 for the other styles it is tagged with.
* A cell's coverage is the weighted share of its kit that is met.
* Priority = room market weight x style market weight x (weighted missing items + 4 per missing core category). The market weights are estimates and can be edited in `room_kits.json`.

Overall coverage **69%**. **15 of 48** style-room cells have every core category.

## Matrix (coverage %, and missing core categories)

| Style | majlis | living | master_bedroom | dining | bathroom | entrance | children_bedroom | home_office |
|---|---|---|---|---|---|---|---|---|
| modern_classic | 76% (1 core) | 100% | 100% | 80% (2 core) | 100% | 100% | 9% (7 core) | 46% (5 core) |
| modern_arabic | 89% (1 core) | 82% (3 core) | 40% (5 core) | 51% (4 core) | 46% (6 core) | 64% (3 core) | 7% (8 core) | 14% (6 core) |
| modern | 39% (3 core) | 91% | 97% | 82% | 98% | 63% (3 core) | 66% (4 core) | 86% |
| warm_contemporary | 61% (3 core) | 100% | 100% | 71% (1 core) | 100% | 77% (2 core) | 53% (4 core) | 42% (4 core) |
| scandinavian | 14% (6 core) | 96% (1 core) | 89% (2 core) | 98% | 80% (2 core) | 73% (2 core) | 100% | 95% (1 core) |
| bohemian | 50% (3 core) | 94% (1 core) | 100% | 34% (4 core) | 28% (8 core) | 66% (3 core) | 57% (6 core) | 18% (6 core) |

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
| modern_arabic | master_bedroom | Bed (سرير) | core | 2 | gap |
| modern_arabic | master_bedroom | Nightstand (كومودينو) | core | 2 | gap |
| modern_arabic | master_bedroom | Wardrobe (دولاب) | core | 1 | gap |
| modern_arabic | master_bedroom | Rug (سجادة) | core | 1 | gap |
| modern_arabic | master_bedroom | Ceiling light (إضاءة سقف) | core | 1 | gap |
| modern_arabic | master_bedroom | Dresser / dressing table (تسريحة / شوفونيرة) | complete | 1 | gap |
| modern_arabic | master_bedroom | Armchair / chaise (فوتيه / شيزلونج) | complete | 1 | gap |
| modern_arabic | master_bedroom | Throws and cushions (شالات وخداديات) | complete | 1 | gap |
| modern_arabic | master_bedroom | Wall art (لوحات) | finish | 2 | gap |
| modern_arabic | master_bedroom | Decor objects (قطع ديكور) | finish | 1 | gap |
| modern_arabic | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| modern_arabic | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | gap |
| modern_arabic | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| modern_arabic | children_bedroom | Kids seating (كراسي أطفال) | core | 1 | gap |

### Next batch 2: majlis, scandinavian (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| scandinavian | majlis | Majlis seating / sofa (جلسة مجلس / كنب) | core | 2 | gap |
| scandinavian | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | gap |
| scandinavian | majlis | Serving tables (طاولات تقديم) | core | 2 | gap |
| scandinavian | majlis | Rug (سجادة) | core | 2 | gap |
| scandinavian | majlis | Curtains (ستائر) | core | 1 | gap |
| scandinavian | majlis | Ceiling light (إضاءة سقف) | core | 2 | gap |
| scandinavian | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| scandinavian | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 2 | gap |
| scandinavian | majlis | Wall light (أبليك) | complete | 1 | gap |
| scandinavian | majlis | Display / storage (عرض وتخزين) | complete | 1 | gap |
| scandinavian | majlis | Lantern / lamp (فانوس / أباجورة) | complete | 1 | gap |
| scandinavian | majlis | Armchair (كرسي فوتيه) | complete | 1 | gap |
| scandinavian | majlis | Wall art (لوحات) | finish | 2 | gap |
| scandinavian | majlis | Mirror (مراية) | finish | 1 | gap |
| scandinavian | majlis | Decor objects (قطع ديكور) | finish | 2 | gap |
| scandinavian | majlis | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |
| scandinavian | majlis | Majlis seating / sofa (جلسة مجلس / كنب) | core | 1 | variety |
| scandinavian | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | variety |
| scandinavian | majlis | Serving tables (طاولات تقديم) | core | 2 | variety |
| scandinavian | majlis | Rug (سجادة) | core | 2 | variety |
| scandinavian | majlis | Ceiling light (إضاءة سقف) | core | 2 | variety |
| scandinavian | bathroom | Shattaf (شطاف) | core | 1 | gap |
| scandinavian | bathroom | Lighting (إضاءة) | core | 1 | gap |
| scandinavian | bathroom | Bath (بانيو) | complete | 1 | gap |
| scandinavian | bathroom | Bath mixer / filler (خلاط بانيو) | complete | 1 | gap |
| scandinavian | bathroom | Roll holder (حامل مناديل) | complete | 1 | gap |
| scandinavian | bathroom | Robe hooks (علاقات) | complete | 1 | gap |
| scandinavian | bathroom | Vanity accessories (إكسسوارات مغسلة) | finish | 1 | gap |

### Next batch 3: majlis, modern (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | gap |
| modern | majlis | Rug (سجادة) | core | 2 | gap |
| modern | majlis | Ceiling light (إضاءة سقف) | core | 2 | gap |
| modern | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| modern | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 2 | gap |
| modern | majlis | Wall light (أبليك) | complete | 1 | gap |
| modern | majlis | Display / storage (عرض وتخزين) | complete | 1 | gap |
| modern | majlis | Lantern / lamp (فانوس / أباجورة) | complete | 1 | gap |
| modern | majlis | Armchair (كرسي فوتيه) | complete | 1 | gap |
| modern | majlis | Wall art (لوحات) | finish | 2 | gap |
| modern | majlis | Mirror (مراية) | finish | 1 | gap |
| modern | majlis | Vase / plant (فازة / نبات) | finish | 1 | gap |
| modern | majlis | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |
| modern | majlis | Majlis seating / sofa (جلسة مجلس / كنب) | core | 2 | variety |
| modern | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | variety |
| modern | majlis | Serving tables (طاولات تقديم) | core | 1 | variety |
| modern | majlis | Rug (سجادة) | core | 1 | variety |
| modern | majlis | Ceiling light (إضاءة سقف) | core | 2 | variety |
| modern | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 1 | gap |
| modern | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 1 | gap |
| modern | children_bedroom | Rug (سجادة) | core | 1 | gap |
| modern | children_bedroom | Curtains / blinds (ستائر) | core | 1 | gap |
| modern | children_bedroom | Nightstand (كومودينو) | complete | 1 | gap |
| modern | children_bedroom | Baskets / toy boxes (سلال وصناديق لعب) | complete | 2 | gap |
| modern | children_bedroom | Play items (ألعاب) | complete | 1 | gap |
| modern | children_bedroom | Wall art (لوحات) | finish | 2 | gap |
| modern | children_bedroom | Cushions / throws (خداديات وشالات) | finish | 1 | gap |
| modern | entrance | Console / foyer table (كونسول مدخل) | core | 1 | gap |
| modern | entrance | Shoe storage (جزامة) | core | 1 | gap |
| modern | entrance | Coat hooks / stand (شماعة) | core | 1 | gap |

### Next batch 4: children_bedroom, modern_classic (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern_classic | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| modern_classic | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | gap |
| modern_classic | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| modern_classic | children_bedroom | Kids seating (كراسي أطفال) | core | 1 | gap |
| modern_classic | children_bedroom | Rug (سجادة) | core | 1 | gap |
| modern_classic | children_bedroom | Curtains / blinds (ستائر) | core | 1 | gap |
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
| modern_classic | children_bedroom | Curtains / blinds (ستائر) | core | 1 | variety |
| modern_classic | children_bedroom | Table / floor lamp (أباجورة) | core | 1 | variety |
| modern_classic | home_office | Desk (مكتب) | core | 2 | gap |
| modern_classic | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| modern_classic | home_office | Storage / bookcase (تخزين / مكتبة) | core | 1 | gap |
| modern_classic | home_office | Ceiling light (إضاءة سقف) | core | 1 | gap |
| modern_classic | home_office | Curtains / blinds (ستائر) | core | 1 | gap |
| modern_classic | home_office | Rug (سجادة) | complete | 1 | gap |
| modern_classic | home_office | Desk accessories (إكسسوارات مكتب) | complete | 2 | gap |
| modern_classic | home_office | Side table (طاولة جانبية) | complete | 1 | gap |
| modern_classic | home_office | Plant (نبات) | finish | 1 | gap |
| modern_classic | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | gap |

### Next batch 5: dining, modern_arabic (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| modern_arabic | dining | Dining table (ترابيزة سفرة) | core | 2 | gap |
| modern_arabic | dining | Dining chair (كرسي سفرة) | core | 2 | gap |
| modern_arabic | dining | Rug (سجادة) | core | 1 | gap |
| modern_arabic | dining | Sideboard / display (بوفيه / فاترينة) | core | 1 | gap |
| modern_arabic | dining | Serving trolley (ترولي تقديم) | complete | 1 | gap |
| modern_arabic | dining | Wall light (أبليك) | complete | 1 | gap |
| modern_arabic | dining | Mirror (مراية) | complete | 1 | gap |
| modern_arabic | dining | Wall art (لوحات) | finish | 1 | gap |
| modern_arabic | dining | Dining table (ترابيزة سفرة) | core | 2 | variety |
| modern_arabic | dining | Dining chair (كرسي سفرة) | core | 2 | variety |
| modern_arabic | dining | Pendant / chandelier (نجفة / معلقة) | core | 1 | variety |
| modern_arabic | dining | Curtains (ستائر) | core | 1 | variety |
| modern_arabic | home_office | Desk (مكتب) | core | 2 | gap |
| modern_arabic | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| modern_arabic | home_office | Storage / bookcase (تخزين / مكتبة) | core | 1 | gap |
| modern_arabic | home_office | Desk / floor lamp (أباجورة مكتب) | core | 1 | gap |
| modern_arabic | home_office | Ceiling light (إضاءة سقف) | core | 1 | gap |
| modern_arabic | home_office | Curtains / blinds (ستائر) | core | 1 | gap |
| modern_arabic | home_office | Rug (سجادة) | complete | 1 | gap |
| modern_arabic | home_office | Reading chair (كرسي قراءة) | complete | 1 | gap |
| modern_arabic | home_office | Desk accessories (إكسسوارات مكتب) | complete | 2 | gap |
| modern_arabic | home_office | Side table (طاولة جانبية) | complete | 1 | gap |
| modern_arabic | home_office | Wall art (لوحات) | finish | 1 | gap |
| modern_arabic | living | Sofa (كنبة) | core | 1 | gap |
| modern_arabic | living | Armchair (كرسي فوتيه) | core | 2 | gap |
| modern_arabic | living | Rug (سجادة) | core | 1 | gap |
| modern_arabic | living | Throw cushions (خداديات) | complete | 1 | gap |
| modern_arabic | living | Throw (شال كنبة) | complete | 1 | gap |
| modern_arabic | living | Wall art (لوحات) | finish | 1 | gap |
| modern_arabic | children_bedroom | Rug (سجادة) | core | 1 | gap |
| modern_arabic | children_bedroom | Curtains / blinds (ستائر) | core | 1 | gap |
| modern_arabic | children_bedroom | Ceiling light (إضاءة سقف) | core | 1 | gap |

### Next batch 6: majlis, warm_contemporary (40 items)

| Style | Room | Category | Tier | Items | Why |
|---|---|---|---|---|---|
| warm_contemporary | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | gap |
| warm_contemporary | majlis | Rug (سجادة) | core | 1 | gap |
| warm_contemporary | majlis | Ceiling light (إضاءة سقف) | core | 1 | gap |
| warm_contemporary | majlis | Incense burner (mabkhara) (مبخرة) | complete | 1 | gap |
| warm_contemporary | majlis | Arabic coffee / tea service (دلة وطقم ضيافة) | complete | 2 | gap |
| warm_contemporary | majlis | Lantern / lamp (فانوس / أباجورة) | complete | 1 | gap |
| warm_contemporary | majlis | Wall art (لوحات) | finish | 2 | gap |
| warm_contemporary | majlis | Mirror (مراية) | finish | 1 | gap |
| warm_contemporary | majlis | Wall panels / mouldings (تجاليد وبراويز) | finish | 1 | gap |
| warm_contemporary | majlis | Majlis seating / sofa (جلسة مجلس / كنب) | core | 1 | variety |
| warm_contemporary | majlis | Back and floor cushions (مساند ومراتب أرضية) | core | 2 | variety |
| warm_contemporary | majlis | Serving tables (طاولات تقديم) | core | 1 | variety |
| warm_contemporary | majlis | Rug (سجادة) | core | 2 | variety |
| warm_contemporary | majlis | Ceiling light (إضاءة سقف) | core | 2 | variety |
| warm_contemporary | children_bedroom | Bed / cot (سرير / سرير بيبي) | core | 2 | gap |
| warm_contemporary | children_bedroom | Clothes and toy storage (تخزين هدوم ولعب) | core | 2 | gap |
| warm_contemporary | children_bedroom | Desk / play table (مكتب / ترابيزة لعب) | core | 1 | gap |
| warm_contemporary | children_bedroom | Curtains / blinds (ستائر) | core | 1 | gap |
| warm_contemporary | children_bedroom | Baskets / toy boxes (سلال وصناديق لعب) | complete | 1 | gap |
| warm_contemporary | children_bedroom | Play items (ألعاب) | complete | 1 | gap |
| warm_contemporary | children_bedroom | Wall art (لوحات) | finish | 2 | gap |
| warm_contemporary | children_bedroom | Cushions / throws (خداديات وشالات) | finish | 1 | gap |
| warm_contemporary | home_office | Desk (مكتب) | core | 2 | gap |
| warm_contemporary | home_office | Office chair (كرسي مكتب) | core | 2 | gap |
| warm_contemporary | home_office | Desk / floor lamp (أباجورة مكتب) | core | 1 | gap |
| warm_contemporary | home_office | Curtains / blinds (ستائر) | core | 1 | gap |
| warm_contemporary | home_office | Rug (سجادة) | complete | 1 | gap |
| warm_contemporary | home_office | Desk accessories (إكسسوارات مكتب) | complete | 2 | gap |

## Gaps by cell (highest priority first)

* **modern_arabic / bathroom**: coverage 46%, priority 46.4. Missing: WC x1 (core); Basin mixer x1 (core); Shower set x1 (core); Shower screen / enclosure x1 (core); Shower tray / drain x1 (core); Lighting x1 (core); Bath x1 (complete); Bath mixer / filler x1 (complete); Towel bar / ring / warmer x1 (complete); Roll holder x1 (complete); Robe hooks x1 (complete); Bathroom storage x1 (complete); Laundry basket x1 (complete); Towels x1 (finish); Bath mat x1 (finish)
* **scandinavian / majlis**: coverage 14%, priority 46.2. Missing: Majlis seating / sofa x2 (core); Back and floor cushions x2 (core); Serving tables x2 (core); Rug x2 (core); Curtains x1 (core); Ceiling light x2 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x2 (complete); Wall light x1 (complete); Display / storage x1 (complete); Lantern / lamp x1 (complete); Armchair x1 (complete); Wall art x2 (finish); Mirror x1 (finish); Decor objects x2 (finish); Wall panels / mouldings x1 (finish)
* **modern_arabic / master_bedroom**: coverage 40%, priority 45.0. Missing: Bed x2 (core); Nightstand x2 (core); Wardrobe x1 (core); Rug x1 (core); Ceiling light x1 (core); Dresser / dressing table x1 (complete); Armchair / chaise x1 (complete); Throws and cushions x1 (complete); Wall art x2 (finish); Decor objects x1 (finish)
* **modern / majlis**: coverage 39%, priority 44.1. Missing: Back and floor cushions x2 (core); Rug x2 (core); Ceiling light x2 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x2 (complete); Wall light x1 (complete); Display / storage x1 (complete); Lantern / lamp x1 (complete); Armchair x1 (complete); Wall art x2 (finish); Mirror x1 (finish); Vase / plant x1 (finish); Wall panels / mouldings x1 (finish)
* **modern_arabic / children_bedroom**: coverage 7%, priority 43.8. Missing: Bed / cot x2 (core); Clothes and toy storage x2 (core); Desk / play table x1 (core); Kids seating x1 (core); Rug x1 (core); Curtains / blinds x1 (core); Ceiling light x1 (core); Table / floor lamp x1 (core); Nightstand x1 (complete); Baskets / toy boxes x1 (complete); Wall shelf x1 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern_classic / children_bedroom**: coverage 9%, priority 40.8. Missing: Bed / cot x2 (core); Clothes and toy storage x2 (core); Desk / play table x1 (core); Kids seating x1 (core); Rug x1 (core); Curtains / blinds x1 (core); Table / floor lamp x1 (core); Nightstand x1 (complete); Baskets / toy boxes x2 (complete); Wall shelf x1 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern_arabic / dining**: coverage 51%, priority 32.8. Missing: Dining table x2 (core); Dining chair x2 (core); Rug x1 (core); Sideboard / display x1 (core); Serving trolley x1 (complete); Wall light x1 (complete); Mirror x1 (complete); Wall art x1 (finish)
* **warm_contemporary / majlis**: coverage 61%, priority 32.4. Missing: Back and floor cushions x2 (core); Rug x1 (core); Ceiling light x1 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x2 (complete); Lantern / lamp x1 (complete); Wall art x2 (finish); Mirror x1 (finish); Wall panels / mouldings x1 (finish)
* **modern_arabic / home_office**: coverage 14%, priority 29.5. Missing: Desk x2 (core); Office chair x2 (core); Storage / bookcase x1 (core); Desk / floor lamp x1 (core); Ceiling light x1 (core); Curtains / blinds x1 (core); Rug x1 (complete); Reading chair x1 (complete); Desk accessories x2 (complete); Side table x1 (complete); Wall art x1 (finish)
* **bohemian / bathroom**: coverage 28%, priority 29.2. Missing: WC x1 (core); Shattaf x1 (core); Vanity unit x1 (core); Basin mixer x1 (core); Shower set x1 (core); Shower screen / enclosure x1 (core); Shower tray / drain x1 (core); Lighting x2 (core); Bath x1 (complete); Bath mixer / filler x1 (complete); Towel bar / ring / warmer x1 (complete); Roll holder x1 (complete); Robe hooks x1 (complete); Bathroom storage x1 (complete); Vanity accessories x1 (finish); Shower niche x1 (finish)
* **modern_arabic / living**: coverage 82%, priority 26.1. Missing: Sofa x1 (core); Armchair x2 (core); Rug x1 (core); Throw cushions x1 (complete); Throw x1 (complete); Wall art x1 (finish)
* **modern_classic / home_office**: coverage 46%, priority 25.0. Missing: Desk x2 (core); Office chair x2 (core); Storage / bookcase x1 (core); Ceiling light x1 (core); Curtains / blinds x1 (core); Rug x1 (complete); Desk accessories x2 (complete); Side table x1 (complete); Plant x1 (finish)
* **warm_contemporary / children_bedroom**: coverage 53%, priority 22.14. Missing: Bed / cot x2 (core); Clothes and toy storage x2 (core); Desk / play table x1 (core); Curtains / blinds x1 (core); Baskets / toy boxes x1 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **modern / children_bedroom**: coverage 66%, priority 21.06. Missing: Bed / cot x1 (core); Clothes and toy storage x1 (core); Rug x1 (core); Curtains / blinds x1 (core); Nightstand x1 (complete); Baskets / toy boxes x2 (complete); Play items x1 (complete); Wall art x2 (finish); Cushions / throws x1 (finish)
* **bohemian / majlis**: coverage 50%, priority 20.0. Missing: Rug x1 (core); Curtains x1 (core); Ceiling light x2 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x2 (complete); Wall light x1 (complete); Display / storage x1 (complete); Armchair x1 (complete); Wall art x2 (finish); Mirror x1 (finish); Wall panels / mouldings x1 (finish)
* **warm_contemporary / home_office**: coverage 42%, priority 19.8. Missing: Desk x2 (core); Office chair x2 (core); Desk / floor lamp x1 (core); Curtains / blinds x1 (core); Rug x1 (complete); Desk accessories x3 (complete); Side table x1 (complete)
* **modern_classic / majlis**: coverage 76%, priority 19.0. Missing: Back and floor cushions x2 (core); Incense burner (mabkhara) x1 (complete); Arabic coffee / tea service x1 (complete); Wall light x1 (complete); Wall art x2 (finish); Mirror x1 (finish)
* **modern / entrance**: coverage 63%, priority 18.27. Missing: Console / foyer table x1 (core); Shoe storage x1 (core); Coat hooks / stand x1 (core); Rug / runner x1 (complete); Table lamp x1 (complete); Key tray / umbrella stand x1 (complete); Vase / plant x1 (finish); Wall panels / mouldings x1 (finish)
* **bohemian / dining**: coverage 34%, priority 17.6. Missing: Dining table x2 (core); Dining chair x2 (core); Sideboard / display x1 (core); Curtains x1 (core); Serving trolley x1 (complete); Table setting x1 (complete); Wall light x1 (complete); Mirror x1 (complete); Wall art x1 (finish); Vase / plant x1 (finish)
* **modern_arabic / entrance**: coverage 64%, priority 17.5. Missing: Console / foyer table x1 (core); Shoe storage x1 (core); Coat hooks / stand x1 (core); Bench / stool x1 (complete); Table lamp x1 (complete)
* **modern_classic / dining**: coverage 80%, priority 15.2. Missing: Dining table x1 (core); Dining chair x1 (core); Serving trolley x1 (complete); Table setting x1 (complete); Wall art x1 (finish)
* **bohemian / home_office**: coverage 18%, priority 15.0. Missing: Desk x2 (core); Office chair x2 (core); Storage / bookcase x1 (core); Desk / floor lamp x1 (core); Ceiling light x1 (core); Curtains / blinds x1 (core); Rug x1 (complete); Desk accessories x3 (complete); Side table x1 (complete); Wall art x1 (finish); Clock / decor x1 (finish)
* **bohemian / children_bedroom**: coverage 57%, priority 14.1. Missing: Bed / cot x2 (core); Clothes and toy storage x1 (core); Desk / play table x1 (core); Curtains / blinds x1 (core); Ceiling light x1 (core); Table / floor lamp x1 (core); Nightstand x1 (complete)
* **modern_arabic / majlis**: coverage 89%, priority 12.0. Missing: Rug x1 (core); Arabic coffee / tea service x1 (complete); Armchair x1 (complete); Wall art x1 (finish)
* **scandinavian / bathroom**: coverage 80%, priority 12.0. Missing: Shattaf x1 (core); Lighting x1 (core); Bath x1 (complete); Bath mixer / filler x1 (complete); Roll holder x1 (complete); Robe hooks x1 (complete); Vanity accessories x1 (finish); Shower niche x1 (finish); Stool / caddy / bench x1 (finish)
* **warm_contemporary / entrance**: coverage 77%, priority 10.71. Missing: Shoe storage x1 (core); Coat hooks / stand x1 (core); Table lamp x1 (complete); Wall panels / mouldings x1 (finish)
* **bohemian / entrance**: coverage 66%, priority 10.15. Missing: Console / foyer table x2 (core); Ceiling light x1 (core); Doors x1 (core); Wall light x1 (complete); Table lamp x1 (complete); Wall panels / mouldings x1 (finish)
* **warm_contemporary / dining**: coverage 71%, priority 10.08. Missing: Rug x1 (core); Serving trolley x1 (complete); Wall light x1 (complete); Mirror x1 (complete); Wall art x1 (finish)
* **scandinavian / master_bedroom**: coverage 89%, priority 9.18. Missing: Nightstand x1 (core); Wardrobe x1 (core); Throws and cushions x1 (complete); Decor objects x1 (finish)
* **scandinavian / entrance**: coverage 73%, priority 7.98. Missing: Console / foyer table x1 (core); Shoe storage x1 (core); Table lamp x1 (complete); Key tray / umbrella stand x1 (complete); Wall art x1 (finish)
* **scandinavian / living**: coverage 96%, priority 5.4. Missing: Coffee table x1 (core); Throw cushions x1 (complete); Mirror x1 (finish)
* **modern / dining**: coverage 82%, priority 5.04. Missing: Wall light x1 (complete); Mirror x1 (complete); Wall art x2 (finish); Vase / plant x1 (finish)
* **modern / living**: coverage 91%, priority 4.86. Missing: Throw cushions x2 (complete); Throw x1 (complete)
* **bohemian / living**: coverage 94%, priority 4.05. Missing: Sofa x1 (core); Console / sideboard x1 (complete)
* **modern / home_office**: coverage 86%, priority 3.6. Missing: Desk accessories x2 (complete); Side table x1 (complete); Wall art x1 (finish); Plant x1 (finish)
* **scandinavian / home_office**: coverage 95%, priority 2.1. Missing: Office chair x1 (core)
* **modern / master_bedroom**: coverage 97%, priority 1.62. Missing: Throws and cushions x1 (complete)
* **modern / bathroom**: coverage 98%, priority 1.44. Missing: Robe hooks x1 (complete)
* **scandinavian / dining**: coverage 98%, priority 0.48. Missing: Wall art x1 (finish)
