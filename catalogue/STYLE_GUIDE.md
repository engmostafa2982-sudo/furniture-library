# Style guide / دليل الستايل

Generated from `catalogue/style_guide.json` by `tools/make_style_guide.py`. Edit the JSON, not this file.
اتعمل أوتوماتيك من `catalogue/style_guide.json`. التعديل يتعمل في ملف الـJSON مش هنا.

The design rules for each style. Every new piece is checked against its primary style: materials from 'core' or 'accent', none from 'avoid', and the forms listed. tools/style_check.py flags pieces that break the material rules. Edit here; catalogue/STYLE_GUIDE.md is generated from this file.

قواعد التصميم لكل ستايل. أي قطعة جديدة بتتقاس على ستايلها الأساسي: خاماتها من الأساسي أو اللمسات، ومفيش خامة من الممنوع، وأشكالها من المذكورة. الأداة tools/style_check.py بتعلّم على أي قطعة بتكسر قواعد الخامات.

## General rules

* Accent materials may cover at most about a quarter of a piece's visible surface; core materials carry the rest.
* At most one statement element per piece (an arch, a fretwork panel, tufting, a carved leg): pieces read as designed, not decorated.
* A piece may also be tagged with other styles only if it breaks none of their 'avoid' rules.
* Seating and tables are sized for Saudi rooms: majlis seating runs long (2.4 m and more per unit) and low; dining for 6 to 10; large wardrobes (2.4 m) are standard in master bedrooms.
* Where a part offers several finishes, a piece suits a style if every part has at least one finish the style allows. catalogue/style_check.json records which finish to use for each style.

Style boards (palette and sample pieces): `reports/styles/<style>.png`.

## Modern / مودرن

![Modern](../reports/styles/modern.png)

Architectural and calm. Straight lines, flat planes and strong contrast between dark and light. Nothing curved unless it is a full geometric circle.

**معماري وهادي. خطوط مستقيمة وأسطح مسطحة وتباين واضح بين الغامق والفاتح. مفيش انحناءات إلا لو دايرة هندسية كاملة.**

**Colours:** charcoal, black, greige, white, smoked oak; cognac leather as the one warm accent  
**الألوان:** فحمي، وأسود، ورمادي بيج، وأبيض، وبلوط مدخّن؛ والجلد الكونياك هو اللمسة الدافية الوحيدة

| | English | عربي |
|---|---|---|
| Core materials / الخامات الأساسية | Smoked oak veneer, matt lacquer (`MAT-WOD-SMK-068`); Charcoal matt lacquer (`MAT-PNT-CHR-001`); Greige satin lacquer (`MAT-PNT-GRG-001`); White satin lacquer (`MAT-PNT-WHT-001`); Black powder-coated steel (`MAT-MET-BLK-046`); Black matt powder coat (`MAT-PNT-BLK-001`); Matte black (fittings finish) (`MAT-MET-MBK-001`); Polished chrome (`MAT-MET-CHR-001`); Brushed stainless steel (`MAT-MET-SST-001`); Wool-look upholstery fabric, charcoal (`MAT-FAB-CHR-066`); Linen-look fabric, stone grey (`MAT-FAB-STN-066`); Black marble (Nero type), polished (`MAT-STN-BLK-016`); Matte white stone resin (solid surface) (`MAT-SLD-WHT-001`); Anthracite stone resin, slate texture (`MAT-SLD-SLT-001`); Porcelain tile 60 x 120 cm, warm grey concrete look, matt (`MAT-TIL-GRY-001`); Ceramic tile 7.5 x 30 cm, gloss white, vertical stack (`MAT-TIL-WHT-001`); Clear glass (`MAT-GLS-CLR-001`); Bronze (smoked) glass (`MAT-GLS-BRZ-001`); Opal (frosted white) glass (`MAT-GLS-OPL-001`); Full-grain leather, black (`MAT-LEA-BLK-029`); Glazed ceramic, gloss white (`MAT-CER-WHT-001`); Wool felt, charcoal (`MAT-FEL-CHR-001`); Wool felt, grey melange (`MAT-FEL-GRY-001`); White high-gloss lacquer (`MAT-PNT-GWH-001`); Black high-gloss lacquer (piano finish) (`MAT-PNT-GBK-001`); Cast concrete, grey, sealed matt (`MAT-CON-GRY-001`) | قشرة بلوط مدخن بورنيش مطفي (`MAT-WOD-SMK-068`); طلاء لاكيه فحمي مطفي (`MAT-PNT-CHR-001`); طلاء لاكيه بيج رمادي (جريج) نصف لامع (`MAT-PNT-GRG-001`); طلاء لاكيه أبيض نصف لامع (`MAT-PNT-WHT-001`); حديد مطلي بالبودرة أسود (`MAT-MET-BLK-046`); طلاء بودرة أسود مطفي (`MAT-PNT-BLK-001`); أسود مطفي (تشطيب الخلاطات والإكسسوارات) (`MAT-MET-MBK-001`); كروم لامع (`MAT-MET-CHR-001`); ستانلس ستيل مصنفر (فرشاة) 304 (`MAT-MET-SST-001`); قماش تنجيد بمظهر الصوف، لون فحمي (`MAT-FAB-CHR-066`); قماش بمظهر الكتان، رمادي حجري (`MAT-FAB-STN-066`); رخام أسود بعروق بيضاء (نوع نيرو) مصقول (`MAT-STN-BLK-016`); حجر صناعي (ستون ريزن) أبيض مطفي (`MAT-SLD-WHT-001`); حجر صناعي أنثراسايت بملمس الأردواز (`MAT-SLD-SLT-001`); بلاط بورسلين 60 × 120 سم، رمادي دافئ بمظهر الخرسانة، مطفي (`MAT-TIL-GRY-001`); بلاط سيراميك 7.5 × 30 سم، أبيض لامع، تركيب عمودي متراص (`MAT-TIL-WHT-001`); زجاج شفاف (`MAT-GLS-CLR-001`); زجاج برونزي مدخن (`MAT-GLS-BRZ-001`); زجاج أوبال أبيض مصنفر (`MAT-GLS-OPL-001`); جلد طبيعي كامل الحبيبات، أسود (`MAT-LEA-BLK-029`); سيراميك مزجج أبيض لامع (`MAT-CER-WHT-001`); لباد صوف، فحمي (`MAT-FEL-CHR-001`); لباد صوف، رمادي مُبرقش (`MAT-FEL-GRY-001`); طلاء لاكيه أبيض لامع جدًا (`MAT-PNT-GWH-001`); طلاء لاكيه أسود لامع جدًا (تشطيب بيانو) (`MAT-PNT-GBK-001`); خرسانة مصبوبة رمادي، مطفية ومعزولة (`MAT-CON-GRY-001`) |
| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | Walnut, satin lacquer (`MAT-WOD-WAL-066`); Oak veneer, natural matt lacquer (`MAT-WOD-OAK-068`); Full-grain leather, tan (`MAT-LEA-TAN-029`); Beige travertine, honed and filled (`MAT-STN-TRV-009`); White marble, polished (`MAT-STN-WHT-021`); Linen-look woven upholstery, natural beige (`MAT-FAB-LIN-066`); Aged brass, satin finish (`MAT-MET-BRS-007`); White-oiled oak veneer, matt (`MAT-WOD-WOK-068`); Teak, oiled (solid) (`MAT-WOD-TEA-068`); Linen-look fabric, mustard (`MAT-FAB-MUS-066`); Signal red satin lacquer (`MAT-PNT-RED-001`); Primary yellow satin lacquer (`MAT-PNT-YEL-001`); Primary blue satin lacquer (`MAT-PNT-BLU-001`); Art Deco rug design, navy and gold (2.0 x 3.0 m) (`MAT-TEX-DCO-001`) | خشب الجوز بورنيش ساتان (`MAT-WOD-WAL-066`); قشرة خشب بلوط بورنيش مطفي طبيعي (`MAT-WOD-OAK-068`); جلد طبيعي كامل الحبيبات، لون عسلي (`MAT-LEA-TAN-029`); حجر ترافرتين بيج مصقول ومعبأ (`MAT-STN-TRV-009`); رخام أبيض مصقول (`MAT-STN-WHT-021`); قماش تنجيد منسوج بمظهر الكتان، بيج طبيعي (`MAT-FAB-LIN-066`); نحاس أصفر معتّق بلمسة ساتان (`MAT-MET-BRS-007`); قشرة بلوط بزيت أبيض، مطفي (`MAT-WOD-WOK-068`); خشب تيك مزيّت (صلب) (`MAT-WOD-TEA-068`); قماش بمظهر الكتان، خردلي (`MAT-FAB-MUS-066`); طلاء لاكيه أحمر ساتان (`MAT-PNT-RED-001`); طلاء لاكيه أصفر ساتان (`MAT-PNT-YEL-001`); طلاء لاكيه أزرق ساتان (`MAT-PNT-BLU-001`); تصميم سجادة آرت ديكو، كحلي ودهبي (2.0 × 3.0 م) (`MAT-TEX-DCO-001`) |
| Avoid / ممنوع | Woven rattan, natural honey (`MAT-RTN-NAT-011`); Woven seagrass, warm honey (`MAT-RTN-SEA-007`); Rattan cane webbing, natural (open Vienna weave) (`MAT-CAN-WEB-001`); Braided jute rope, natural (`MAT-ROP-JUT-002`); Twisted cotton cord, undyed (`MAT-ROP-COT-002`); Split bamboo slats, natural (`MAT-BMB-SPL-013`); Polished nickel (`MAT-MET-NKL-001`); Velvet-look microfibre upholstery, champagne (`MAT-FAB-CHP-084`); Mud-cloth style cotton, charcoal and cream (`MAT-FAB-MUD-001`); Terracotta chalky paint (`MAT-PNT-TER-001`); Sage green satin lacquer (`MAT-PNT-SGE-001`); Dusty blush satin lacquer (`MAT-PNT-BLS-001`); Boucle upholstery fabric, ivory (`MAT-FAB-BCL-001`); Gilded gold leaf, burnished (`MAT-MET-GLF-001`); Damask upholstery, burgundy tone-on-tone (`MAT-FAB-DMS-001`); Brocade upholstery, ivory and gold (`MAT-FAB-BRC-001`); Tartan wool, forest green and navy (`MAT-FAB-TRT-001`); Aubusson-style flat-weave rug design, cream and dusty rose (2.5 x 3.5 m) (`MAT-TEX-AUB-001`); Floral wallpaper, ivory flowers on sage (`MAT-WPP-FLR-001`); Al-Qatt Asiri hand-painted bands, red, yellow, green and blue (`MAT-PNT-QAT-001`); Mother-of-pearl and bone inlay on dark walnut (`MAT-INL-MOP-001`); Iznik-style tile, cobalt, turquoise and coral red on white (`MAT-TIL-IZN-001`); Ottoman-style velvet, crimson and gold (`MAT-FAB-OTV-001`); Persian-style medallion carpet design, red, navy and ivory (2.5 x 3.5 m) (`MAT-TEX-PRS-001`); Sadu-style wool upholstery, red, black and white (`MAT-FAB-SDU-001`); Zellige, emerald and cobalt stars on white (`MAT-TIL-ZLG-001`); Plaited palm leaf (khoos), natural with dyed bands (`MAT-PLM-WVN-001`) | خيزران (راتان) منسوج، لون عسلي طبيعي (`MAT-RTN-NAT-011`); عشب بحري منسوج، عسلي دافئ (`MAT-RTN-SEA-007`); شبكة قش الراتان (نسج فييني مفتوح)، طبيعي (`MAT-CAN-WEB-001`); حبل جوت مضفور، طبيعي (`MAT-ROP-JUT-002`); حبل قطني مبروم، غير مصبوغ (`MAT-ROP-COT-002`); شرائح خيزران (بامبو) مشقوقة، طبيعي (`MAT-BMB-SPL-013`); نيكل لامع (`MAT-MET-NKL-001`); قماش تنجيد ميكروفايبر بمظهر المخمل، شمباني (`MAT-FAB-CHP-084`); قطن بنقشة القماش الطيني (مَد كلوث)، فحمي وكريمي (`MAT-FAB-MUD-001`); طلاء طيني (تيراكوتا) طباشيري نصف لامع (`MAT-PNT-TER-001`); طلاء لاكيه أخضر مريمي نصف لامع (`MAT-PNT-SGE-001`); طلاء لاكيه وردي هادئ نصف لامع (`MAT-PNT-BLS-001`); قماش بوكليه للتنجيد، عاجي (`MAT-FAB-BCL-001`); تذهيب بورق الدهب، ملمّع (`MAT-MET-GLF-001`); قماش دمسكو، عنابي على عنابي (`MAT-FAB-DMS-001`); قماش بروكار، عاجي ودهبي (`MAT-FAB-BRC-001`); قماش صوف كاروهات تارتان، أخضر غامق وكحلي (`MAT-FAB-TRT-001`); تصميم سجادة منسوجة على طريقة أوبيسون، كريمي ووردي (2.5 × 3.5 م) (`MAT-TEX-AUB-001`); ورق حائط ورد، ورد عاجي على أخضر سيج (`MAT-WPP-FLR-001`); نقش القط العسيري، رسم يدوي بألوان أحمر وأصفر وأخضر وأزرق (`MAT-PNT-QAT-001`); تطعيم صدف وعظم على خشب جوز غامق (`MAT-INL-MOP-001`); بلاط على طراز إزنيك، كوبالت وفيروزي وأحمر مرجاني على أبيض (`MAT-TIL-IZN-001`); قماش قطيفة على الطراز العثماني، أحمر قرمزي ودهبي (`MAT-FAB-OTV-001`); تصميم سجادة فارسية بميدالية، أحمر وكحلي وعاجي (2.5 × 3.5 م) (`MAT-TEX-PRS-001`); قماش صوف على طريقة السدو، أحمر وأسود وأبيض (`MAT-FAB-SDU-001`); زليج مقطوع يدوي، نجوم زمردي وكوبالت على أبيض (`MAT-TIL-ZLG-001`); خوص سعف نخيل مضفور، طبيعي بشرايط ملونة (`MAT-PLM-WVN-001`) |

**Forms / الأشكال**

* Rectangular and square plans; slab tops with a thin visible edge  
  مساقط مستطيلة ومربعة؛ أسطح لوح بحافة رفيعة ظاهرة
* Bases: slim metal sled or U frames, recessed plinths with a shadow gap, or a single solid block  
  القواعد: إطار معدني رفيع على شكل زحافة أو U، أو قاعدة غاطسة بفاصل ظل، أو بلوك واحد مصمت
* Legs straight and square or thin round steel, never turned or tapered  
  الأرجل مستقيمة مربعة أو حديد دايري رفيع، عمرها ما تبقى مخروطة أو مخرطة
* Hardware: push-to-open, recessed grips or slim black bar pulls  
  المقابض: فتح بالضغط، أو مقبض غاطس، أو مقبض أسود رفيع
* Upholstery tight and tailored, straight arms, no buttons, no skirts  
  التنجيد مشدود ومظبوط، والمساند مستقيمة، من غير زراير ولا كشكشة
* Lighting: cylinders, domes, linear bars, globes; black, chrome or opal  
  الإضاءة: أسطوانات، وقباب، وخطوط مستقيمة، وكرات؛ أسود أو كروم أو زجاج أوبال

**Never / ممنوع خالص**

* Rattan, cane or rope  
  راتان أو خوص أو حبال
* Aged brass as the main metal (a brass cap, pull or knob is fine)  
  النحاس المعتّق كمعدن أساسي (غطا أو مقبض أو زرار نحاس عادي)
* Turned, carved or cabriole legs  
  أرجل مخرطة أو محفورة أو مقوّسة
* Pastel lacquer  
  ألوان لاكيه باستيل
* Boucle (that is warm contemporary)  
  البوكليه (ده بتاع المعاصر الدافئ)

**Boundary / الحد الفاصل:** Versus warm contemporary: if the piece has rounded or pill-shaped corners, light natural oak, boucle or bronze, it is warm contemporary, not modern.  
الفرق عن المعاصر الدافئ: لو القطعة حوافها مدورة أو على شكل كبسولة، أو بلوط فاتح طبيعي، أو بوكليه، أو برونز، تبقى معاصر دافئ مش مودرن.

**Reference pieces / قطع مرجعية:** `CRD-SLD-STR-160` Low office credenza, sliding doors, 160 cm, `OCH-EXE-CRV-068` High-back executive chair, channel-stitched leather, `CAB-DSP-STR-100` Glass display cabinet, black steel frame, 100 x 190, `NST-CHR-STR-050` Two-drawer nightstand, charcoal lacquer, black legs, `WRD-FLT-STR-240` Sliding-door wardrobe, fluted greige doors, 240 cm, `VAN-LEG-WAL-100` Floor-standing vanity on black steel frame, walnut, marble top, 100 cm, `MXB-SHT-MOD-016` Compact single-lever basin mixer, matte black, `BED-CHN-CRV-180` Channel-tufted bed, charcoal, smoked oak frame, 180 x 200

## Warm contemporary / معاصر دافئ

![Warm contemporary](../reports/styles/warm_contemporary.png)

Soft minimalism. Simple shapes made friendly with rounded edges, natural light woods, stone and textured fabric. Tactile and quiet, never shiny.

**مينيمال ناعم. أشكال بسيطة بس ودودة: حواف مدورة، وخشب فاتح طبيعي، وحجر، وقماش ملمسه ظاهر. هادي ومحسوس وعمره ما يلمع.**

**Colours:** natural oak, sand, oat, ivory, lime plaster; bronze, camel, rust and walnut as accents  
**الألوان:** بلوط طبيعي، ورملي، وشوفاني، وأوف وايت، وبياض المحارة؛ واللمسات برونز وكاميل وصدئي وجوز

| | English | عربي |
|---|---|---|
| Core materials / الخامات الأساسية | Oak veneer, natural matt lacquer (`MAT-WOD-OAK-068`); Solid oak, natural matt lacquer (`MAT-WOD-OAK-049`); Beige travertine, honed and filled (`MAT-STN-TRV-009`); Linen-look upholstery fabric, warm oat (`MAT-FAB-OAT-066`); Linen-look woven upholstery, natural beige (`MAT-FAB-LIN-066`); Linen-look upholstery fabric, camel (`MAT-FAB-CML-066`); Boucle upholstery fabric, ivory (`MAT-FAB-BCL-001`); Brushed bronze (fittings finish) (`MAT-MET-BBZ-001`); Matte warm-sand stone resin (solid surface) (`MAT-SLD-SND-001`); Porcelain tile 60 x 120 cm, travertine look, matt (`MAT-TIL-TRV-001`); Handmade-look glazed tile 6.5 x 20 cm, warm sand, brick bond (`MAT-TIL-SND-001`); Smooth lime plaster, off-white (`MAT-PLS-LIM-001`); Teak, oiled (solid) (`MAT-WOD-TEA-068`); Fluted (reeded) glass (`MAT-GLS-FLT-001`); Opal (frosted white) glass (`MAT-GLS-OPL-001`); Cotton-linen bedding fabric, off-white (`MAT-FAB-WHT-066`); Cotton terry towelling, warm oat (`MAT-FAB-TRO-001`); Glazed ceramic, gloss white (`MAT-CER-WHT-001`) | قشرة خشب بلوط بورنيش مطفي طبيعي (`MAT-WOD-OAK-068`); خشب بلوط صلب بورنيش مطفي طبيعي (`MAT-WOD-OAK-049`); حجر ترافرتين بيج مصقول ومعبأ (`MAT-STN-TRV-009`); قماش تنجيد بمظهر الكتان، لون الشوفان الدافئ (`MAT-FAB-OAT-066`); قماش تنجيد منسوج بمظهر الكتان، بيج طبيعي (`MAT-FAB-LIN-066`); قماش تنجيد بمظهر الكتان، لون الجمل (`MAT-FAB-CML-066`); قماش بوكليه للتنجيد، عاجي (`MAT-FAB-BCL-001`); برونز مصنفر (تشطيب أدوات) (`MAT-MET-BBZ-001`); ريزن حجري رملي دافئ مطفي (سوليد سيرفس) (`MAT-SLD-SND-001`); بلاط بورسلين 60 × 120 سم بمظهر الترافرتين، مطفي (`MAT-TIL-TRV-001`); بلاط سيراميك مزجج بمظهر يدوي 6.5 × 20 سم، رملي دافئ، تركيب طوبي (`MAT-TIL-SND-001`); لياسة جيرية ناعمة، أبيض مكسور (`MAT-PLS-LIM-001`); خشب تيك مزيّت (صلب) (`MAT-WOD-TEA-068`); زجاج مضلّع (فلوتد) (`MAT-GLS-FLT-001`); زجاج أوبال أبيض مصنفر (`MAT-GLS-OPL-001`); قماش مفارش قطن وكتان، أبيض مائل للعاجي (`MAT-FAB-WHT-066`); قماش مناشف قطني بوبر حلقي، شوفاني دافئ (`MAT-FAB-TRO-001`); سيراميك مزجج أبيض لامع (`MAT-CER-WHT-001`) |
| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | Walnut, satin lacquer (`MAT-WOD-WAL-066`); Linen-look fabric, rust (`MAT-FAB-RST-066`); Woven upholstery fabric, terracotta (`MAT-FAB-TER-085`); Aged brass, satin finish (`MAT-MET-BRS-007`); Full-grain leather, tan (`MAT-LEA-TAN-029`); Unglazed terracotta (`MAT-CER-TER-006`); Woven seagrass, warm honey (`MAT-RTN-SEA-007`); Black powder-coated steel (`MAT-MET-BLK-046`); Bronze (smoked) glass (`MAT-GLS-BRZ-001`); Greige satin lacquer (`MAT-PNT-GRG-001`); White satin lacquer (`MAT-PNT-WHT-001`); White marble, polished (`MAT-STN-WHT-021`); Red desert sandstone, honed (`MAT-STN-SND-001`); Plaited palm leaf (khoos), natural with dyed bands (`MAT-PLM-WVN-001`); Tadelakt, warm blush (`MAT-PLS-TDL-001`) | خشب الجوز بورنيش ساتان (`MAT-WOD-WAL-066`); قماش بمظهر الكتان، صدئي (قرميدي) (`MAT-FAB-RST-066`); قماش تنجيد منسوج، لون طيني (`MAT-FAB-TER-085`); نحاس أصفر معتّق بلمسة ساتان (`MAT-MET-BRS-007`); جلد طبيعي كامل الحبيبات، لون عسلي (`MAT-LEA-TAN-029`); فخار (تيراكوتا) غير مزجج (`MAT-CER-TER-006`); عشب بحري منسوج، عسلي دافئ (`MAT-RTN-SEA-007`); حديد مطلي بالبودرة أسود (`MAT-MET-BLK-046`); زجاج برونزي مدخن (`MAT-GLS-BRZ-001`); طلاء لاكيه بيج رمادي (جريج) نصف لامع (`MAT-PNT-GRG-001`); طلاء لاكيه أبيض نصف لامع (`MAT-PNT-WHT-001`); رخام أبيض مصقول (`MAT-STN-WHT-021`); حجر رملي أحمر صحراوي، مصقول مطفي (`MAT-STN-SND-001`); خوص سعف نخيل مضفور، طبيعي بشرايط ملونة (`MAT-PLM-WVN-001`); تدلاكت (جير ملمّع)، وردي ترابي (`MAT-PLS-TDL-001`) |
| Avoid / ممنوع | Polished chrome (`MAT-MET-CHR-001`); Polished nickel (`MAT-MET-NKL-001`); Charcoal matt lacquer (`MAT-PNT-CHR-001`); Deep navy satin lacquer (`MAT-PNT-NVY-001`); Velvet-look microfibre upholstery, champagne (`MAT-FAB-CHP-084`); Velvet-look microfibre upholstery, emerald (`MAT-FAB-EMR-084`); Velvet-look microfibre upholstery, deep navy (`MAT-FAB-NVY-084`); Mud-cloth style cotton, charcoal and cream (`MAT-FAB-MUD-001`); Sage green satin lacquer (`MAT-PNT-SGE-001`); Dusty blush satin lacquer (`MAT-PNT-BLS-001`); Pale sky-blue satin lacquer (`MAT-PNT-SKY-001`); White high-gloss lacquer (`MAT-PNT-GWH-001`); Black high-gloss lacquer (piano finish) (`MAT-PNT-GBK-001`); Gilded gold leaf, burnished (`MAT-MET-GLF-001`); Damask upholstery, burgundy tone-on-tone (`MAT-FAB-DMS-001`); Brocade upholstery, ivory and gold (`MAT-FAB-BRC-001`); Cut crystal, clear (`MAT-GLS-CRY-001`); Al-Qatt Asiri hand-painted bands, red, yellow, green and blue (`MAT-PNT-QAT-001`); Iznik-style tile, cobalt, turquoise and coral red on white (`MAT-TIL-IZN-001`); Ottoman-style velvet, crimson and gold (`MAT-FAB-OTV-001`); Mother-of-pearl and bone inlay on dark walnut (`MAT-INL-MOP-001`); Zellige, emerald and cobalt stars on white (`MAT-TIL-ZLG-001`) | كروم لامع (`MAT-MET-CHR-001`); نيكل لامع (`MAT-MET-NKL-001`); طلاء لاكيه فحمي مطفي (`MAT-PNT-CHR-001`); ورنيش ساتان كحلي غامق (`MAT-PNT-NVY-001`); قماش تنجيد ميكروفايبر بمظهر المخمل، شمباني (`MAT-FAB-CHP-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، أخضر زمردي (`MAT-FAB-EMR-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، كحلي غامق (`MAT-FAB-NVY-084`); قطن بنقشة القماش الطيني (مَد كلوث)، فحمي وكريمي (`MAT-FAB-MUD-001`); طلاء لاكيه أخضر مريمي نصف لامع (`MAT-PNT-SGE-001`); طلاء لاكيه وردي هادئ نصف لامع (`MAT-PNT-BLS-001`); طلاء لاكيه أزرق سماوي فاتح نصف لامع (`MAT-PNT-SKY-001`); طلاء لاكيه أبيض لامع جدًا (`MAT-PNT-GWH-001`); طلاء لاكيه أسود لامع جدًا (تشطيب بيانو) (`MAT-PNT-GBK-001`); تذهيب بورق الدهب، ملمّع (`MAT-MET-GLF-001`); قماش دمسكو، عنابي على عنابي (`MAT-FAB-DMS-001`); قماش بروكار، عاجي ودهبي (`MAT-FAB-BRC-001`); كريستال مقطوع، شفاف (`MAT-GLS-CRY-001`); نقش القط العسيري، رسم يدوي بألوان أحمر وأصفر وأخضر وأزرق (`MAT-PNT-QAT-001`); بلاط على طراز إزنيك، كوبالت وفيروزي وأحمر مرجاني على أبيض (`MAT-TIL-IZN-001`); قماش قطيفة على الطراز العثماني، أحمر قرمزي ودهبي (`MAT-FAB-OTV-001`); تطعيم صدف وعظم على خشب جوز غامق (`MAT-INL-MOP-001`); زليج مقطوع يدوي، نجوم زمردي وكوبالت على أبيض (`MAT-TIL-ZLG-001`) |

**Forms / الأشكال**

* Rounded, pill and racetrack plans; generous radii on tops and cases  
  مساقط مدورة أو على شكل كبسولة أو مضمار؛ وأنصاف أقطار كبيرة في الأسطح والأجسام
* Bases: drums, pedestals, chunky solid legs, plinths with a rounded toe  
  القواعد: درام، وعمود في النص، وأرجل مصمتة تخينة، وقواعد بحافة مدورة
* Fluted or reeded fronts; arched display cabinets  
  واجهات مضلّعة أو مخدّدة؛ وفتارين مقوّسة
* Low, deep seating with loose cushions; boucle and linen  
  قعدات واطية وعميقة بمخدات سايبة؛ بوكليه وكتان
* Stone in honed, bullnose or carved block forms  
  الحجر مطفي، أو بحافة مدورة، أو بلوك منحوت
* Hardware: small round knobs, bronze, or none  
  المقابض: زراير مدورة صغيرة، أو برونز، أو من غير مقابض

**Never / ممنوع خالص**

* Chrome or polished metal  
  كروم أو معدن لامع
* Gloss or white satin lacquer on large surfaces  
  لاكيه لامع أو أبيض ساتان على مساحات كبيرة
* Jewel-tone velvet  
  قطيفة بألوان الأحجار الكريمة
* Tufting, carving or mouldings  
  كابتونيه أو حفر أو كرانيش
* Sharp black-and-white contrast  
  تباين حاد أبيض في أسود

**Boundary / الحد الفاصل:** Versus Scandinavian: warm contemporary is heavier and lower, with stone and bronze; Scandinavian is light, leggy, white-oiled and uses pastel colour.  
الفرق عن الإسكندنافي: المعاصر الدافئ أتقل وأوطى وفيه حجر وبرونز؛ والإسكندنافي خفيف وعلى أرجل وبلوط مزيّت أبيض وفيه ألوان باستيل.

**Reference pieces / قطع مرجعية:** `CNS-PIL-CRV-140` Solid-oak console with pill-shaped legs, 140 cm, `CTB-NST-CRV-090` Nesting coffee tables, travertine and oak, set of two, `CAB-ARC-CRV-090` Arched oak display cabinet with glass door, 90 x 190, `DRS-6DR-STR-160` Six-drawer fluted oak dresser, 160 cm, `TVU-RND-CRV-220` Rounded oak media unit with reeded doors, 220 cm, `POF-BCL-CRV-045` Boucle drum pouf, 45 cm, `MXB-TAL-WRM-028` Tall single-lever basin mixer for vessel basins, brushed bronze, `BSN-STN-TRV-045` Carved stone block countertop basin, travertine, 45 cm

## Modern classic / كلاسيك حديث (نيو كلاسيك)

![Modern classic](../reports/styles/modern_classic.png)

The Saudi neo-classic: symmetrical, panelled and polished, but simplified. Classical details (mouldings, fluting, turned legs, tufting) used one at a time on clean pieces.

**النيو كلاسيك السعودي: متماثل، وفيه حشوات، ومتلمّع، بس مبسّط. التفاصيل الكلاسيكية (كرانيش، وتضليع، وأرجل مخرطة، وكابتونيه) بتتحط واحدة بس في كل قطعة نضيفة.**

**Colours:** white, ivory, greige, champagne, white marble, walnut; brass throughout; navy, emerald or slate as one deep accent  
**الألوان:** أبيض، وأوف وايت، ورمادي بيج، وشمبانيا، ورخام أبيض، وجوز؛ والنحاس في كل حتة؛ وكحلي أو زمردي أو رمادي أزرق كلون غامق واحد

| | English | عربي |
|---|---|---|
| Core materials / الخامات الأساسية | White satin lacquer (`MAT-PNT-WHT-001`); Greige satin lacquer (`MAT-PNT-GRG-001`); Deep navy satin lacquer (`MAT-PNT-NVY-001`); Walnut, satin lacquer (`MAT-WOD-WAL-066`); Aged brass, satin finish (`MAT-MET-BRS-007`); Satin aged brass (fittings finish) (`MAT-MET-BSA-001`); Polished nickel (`MAT-MET-NKL-001`); White marble, polished (`MAT-STN-WHT-021`); Crema marble, polished (`MAT-STN-MRB-014`); Velvet-look microfibre upholstery, champagne (`MAT-FAB-CHP-084`); Velvet-look microfibre upholstery, warm taupe (`MAT-FAB-TAU-084`); Velvet-look microfibre upholstery, ivory (`MAT-FAB-IVR-084`); Velvet-look microfibre upholstery, deep navy (`MAT-FAB-NVY-084`); Velvet-look microfibre upholstery, slate blue-grey (`MAT-FAB-SLT-084`); Clear glass (`MAT-GLS-CLR-001`); Mirror glass (`MAT-GLS-MIR-001`); Marble checkerboard tile 30 x 30 cm, white and black, honed (`MAT-TIL-CHK-001`); White marble herringbone mosaic, 2.5 x 10 cm (`MAT-TIL-HRB-001`); Glazed ceramic, gloss white (`MAT-CER-WHT-001`); Cotton waffle weave, white (`MAT-FAB-WAF-001`); Cotton-linen bedding fabric, off-white (`MAT-FAB-WHT-066`); Sheer cotton gauze, white (light-filtering) (`MAT-FAB-GAU-001`); Mahogany, French polish satin (`MAT-WOD-MAH-066`); Cut crystal, clear (`MAT-GLS-CRY-001`); Art Deco rug design, navy and gold (2.0 x 3.0 m) (`MAT-TEX-DCO-001`) | طلاء لاكيه أبيض نصف لامع (`MAT-PNT-WHT-001`); طلاء لاكيه بيج رمادي (جريج) نصف لامع (`MAT-PNT-GRG-001`); ورنيش ساتان كحلي غامق (`MAT-PNT-NVY-001`); خشب الجوز بورنيش ساتان (`MAT-WOD-WAL-066`); نحاس أصفر معتّق بلمسة ساتان (`MAT-MET-BRS-007`); نحاس معتّق ساتان (تشطيب أدوات) (`MAT-MET-BSA-001`); نيكل لامع (`MAT-MET-NKL-001`); رخام أبيض مصقول (`MAT-STN-WHT-021`); رخام كريما مصقول (`MAT-STN-MRB-014`); قماش تنجيد ميكروفايبر بمظهر المخمل، شمباني (`MAT-FAB-CHP-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، رمادي بني دافئ (توب) (`MAT-FAB-TAU-084`); قماش تنجيد مايكروفايبر بمظهر المخمل، عاجي (`MAT-FAB-IVR-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، كحلي غامق (`MAT-FAB-NVY-084`); قماش تنجيد مايكروفايبر بمظهر المخمل، رمادي أزرق أردوازي (`MAT-FAB-SLT-084`); زجاج شفاف (`MAT-GLS-CLR-001`); زجاج مرآة (`MAT-GLS-MIR-001`); بلاط رخام شطرنج 30 × 30 سم، أبيض وأسود، مصقول مطفي (`MAT-TIL-CHK-001`); موزاييك رخام أبيض بنقشة سنبلة، 2.5 × 10 سم (`MAT-TIL-HRB-001`); سيراميك مزجج أبيض لامع (`MAT-CER-WHT-001`); قماش قطني بنسجة الوافل، أبيض (`MAT-FAB-WAF-001`); قماش مفارش قطن وكتان، أبيض مائل للعاجي (`MAT-FAB-WHT-066`); شاش قطني شفاف، أبيض (يمرر الضوء) (`MAT-FAB-GAU-001`); خشب ماهوجني، تلميع فرنساوي ساتان (`MAT-WOD-MAH-066`); كريستال مقطوع، شفاف (`MAT-GLS-CRY-001`); تصميم سجادة آرت ديكو، كحلي ودهبي (2.0 × 3.0 م) (`MAT-TEX-DCO-001`) |
| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | Velvet-look microfibre upholstery, emerald (`MAT-FAB-EMR-084`); Black marble (Nero type), polished (`MAT-STN-BLK-016`); Full-grain leather, black (`MAT-LEA-BLK-029`); Bronze (smoked) glass (`MAT-GLS-BRZ-001`); Linen-look upholstery fabric, warm oat (`MAT-FAB-OAT-066`); Beige travertine, honed and filled (`MAT-STN-TRV-009`); Black high-gloss lacquer (piano finish) (`MAT-PNT-GBK-001`); Gilded gold leaf, burnished (`MAT-MET-GLF-001`); Damask upholstery, burgundy tone-on-tone (`MAT-FAB-DMS-001`); Brocade upholstery, ivory and gold (`MAT-FAB-BRC-001`); Velvet-look microfibre upholstery, burgundy (`MAT-FAB-BRG-084`); Velvet-look microfibre upholstery, powder blue (`MAT-FAB-PWB-084`); Full-grain leather, oxblood (`MAT-LEA-OXB-029`); Tartan wool, forest green and navy (`MAT-FAB-TRT-001`); Duck-egg blue painted finish (`MAT-PNT-DEG-001`); Leaded stained glass, amber and green (`MAT-GLS-STN-001`); Floral wallpaper, ivory flowers on sage (`MAT-WPP-FLR-001`); Aubusson-style flat-weave rug design, cream and dusty rose (2.5 x 3.5 m) (`MAT-TEX-AUB-001`); Mother-of-pearl and bone inlay on dark walnut (`MAT-INL-MOP-001`); Ottoman-style velvet, crimson and gold (`MAT-FAB-OTV-001`); Silver, soft polish (`MAT-MET-SLV-001`); Persian-style medallion carpet design, red, navy and ivory (2.5 x 3.5 m) (`MAT-TEX-PRS-001`) | قماش تنجيد ميكروفايبر بمظهر المخمل، أخضر زمردي (`MAT-FAB-EMR-084`); رخام أسود بعروق بيضاء (نوع نيرو) مصقول (`MAT-STN-BLK-016`); جلد طبيعي كامل الحبيبات، أسود (`MAT-LEA-BLK-029`); زجاج برونزي مدخن (`MAT-GLS-BRZ-001`); قماش تنجيد بمظهر الكتان، لون الشوفان الدافئ (`MAT-FAB-OAT-066`); حجر ترافرتين بيج مصقول ومعبأ (`MAT-STN-TRV-009`); طلاء لاكيه أسود لامع جدًا (تشطيب بيانو) (`MAT-PNT-GBK-001`); تذهيب بورق الدهب، ملمّع (`MAT-MET-GLF-001`); قماش دمسكو، عنابي على عنابي (`MAT-FAB-DMS-001`); قماش بروكار، عاجي ودهبي (`MAT-FAB-BRC-001`); قماش تنجيد مخمل، عنابي (`MAT-FAB-BRG-084`); قماش تنجيد مخمل، أزرق بودري (`MAT-FAB-PWB-084`); جلد طبيعي، أحمر دموي غامق (أوكسبلود) (`MAT-LEA-OXB-029`); قماش صوف كاروهات تارتان، أخضر غامق وكحلي (`MAT-FAB-TRT-001`); طلاء أزرق فاتح (داك إيج) مطفي (`MAT-PNT-DEG-001`); زجاج معشق بالرصاص، كهرماني وأخضر (`MAT-GLS-STN-001`); ورق حائط ورد، ورد عاجي على أخضر سيج (`MAT-WPP-FLR-001`); تصميم سجادة منسوجة على طريقة أوبيسون، كريمي ووردي (2.5 × 3.5 م) (`MAT-TEX-AUB-001`); تطعيم صدف وعظم على خشب جوز غامق (`MAT-INL-MOP-001`); قماش قطيفة على الطراز العثماني، أحمر قرمزي ودهبي (`MAT-FAB-OTV-001`); فضة، تلميع خفيف (`MAT-MET-SLV-001`); تصميم سجادة فارسية بميدالية، أحمر وكحلي وعاجي (2.5 × 3.5 م) (`MAT-TEX-PRS-001`) |
| Avoid / ممنوع | Woven rattan, natural honey (`MAT-RTN-NAT-011`); Woven seagrass, warm honey (`MAT-RTN-SEA-007`); Rattan cane webbing, natural (open Vienna weave) (`MAT-CAN-WEB-001`); Braided jute rope, natural (`MAT-ROP-JUT-002`); Twisted cotton cord, undyed (`MAT-ROP-COT-002`); Split bamboo slats, natural (`MAT-BMB-SPL-013`); Black powder-coated steel (`MAT-MET-BLK-046`); Black matt powder coat (`MAT-PNT-BLK-001`); Smoked oak veneer, matt lacquer (`MAT-WOD-SMK-068`); White-oiled oak veneer, matt (`MAT-WOD-WOK-068`); Unglazed terracotta (`MAT-CER-TER-006`); Mud-cloth style cotton, charcoal and cream (`MAT-FAB-MUD-001`); Linen-look fabric, rust (`MAT-FAB-RST-066`); Terracotta chalky paint (`MAT-PNT-TER-001`); Boucle upholstery fabric, ivory (`MAT-FAB-BCL-001`); Wool felt, grey melange (`MAT-FEL-GRY-001`); Wool felt, charcoal (`MAT-FEL-CHR-001`); Al-Qatt Asiri hand-painted bands, red, yellow, green and blue (`MAT-PNT-QAT-001`); Sadu-style wool upholstery, red, black and white (`MAT-FAB-SDU-001`); Plaited palm leaf (khoos), natural with dyed bands (`MAT-PLM-WVN-001`) | خيزران (راتان) منسوج، لون عسلي طبيعي (`MAT-RTN-NAT-011`); عشب بحري منسوج، عسلي دافئ (`MAT-RTN-SEA-007`); شبكة قش الراتان (نسج فييني مفتوح)، طبيعي (`MAT-CAN-WEB-001`); حبل جوت مضفور، طبيعي (`MAT-ROP-JUT-002`); حبل قطني مبروم، غير مصبوغ (`MAT-ROP-COT-002`); شرائح خيزران (بامبو) مشقوقة، طبيعي (`MAT-BMB-SPL-013`); حديد مطلي بالبودرة أسود (`MAT-MET-BLK-046`); طلاء بودرة أسود مطفي (`MAT-PNT-BLK-001`); قشرة بلوط مدخن بورنيش مطفي (`MAT-WOD-SMK-068`); قشرة بلوط بزيت أبيض، مطفي (`MAT-WOD-WOK-068`); فخار (تيراكوتا) غير مزجج (`MAT-CER-TER-006`); قطن بنقشة القماش الطيني (مَد كلوث)، فحمي وكريمي (`MAT-FAB-MUD-001`); قماش بمظهر الكتان، صدئي (قرميدي) (`MAT-FAB-RST-066`); طلاء طيني (تيراكوتا) طباشيري نصف لامع (`MAT-PNT-TER-001`); قماش بوكليه للتنجيد، عاجي (`MAT-FAB-BCL-001`); لباد صوف، رمادي مُبرقش (`MAT-FEL-GRY-001`); لباد صوف، فحمي (`MAT-FEL-CHR-001`); نقش القط العسيري، رسم يدوي بألوان أحمر وأصفر وأخضر وأزرق (`MAT-PNT-QAT-001`); قماش صوف على طريقة السدو، أحمر وأسود وأبيض (`MAT-FAB-SDU-001`); خوص سعف نخيل مضفور، طبيعي بشرايط ملونة (`MAT-PLM-WVN-001`) |

**Forms / الأشكال**

* Symmetry; raised or moulded panel doors; cornice tops and plinth bases  
  تماثل؛ أبواب بحشوات بارزة أو بكرانيش؛ وأسطح بكورنيش وقواعد بنعلة
* Legs: tapered or turned, often with brass sabots; cabriole only on chairs and only sparingly  
  الأرجل مخروطة أو مخرطة، وغالبًا بلبسة نحاس؛ والرجل المقوّسة للكراسي بس وبقلة
* Upholstery: scroll or rolled arms, diamond or channel tufting, piping, bergere and wingback shapes  
  التنجيد: مساند ملفوفة، وكابتونيه معيّن أو قنوات، وبيبينج، وأشكال برجير وأذن
* Fluting, pilasters and arches as the statement detail  
  التضليع والأعمدة والأقواس هي التفصيلة المميزة
* Hardware: brass ring pulls, knobs, backplates and gallery rails  
  المقابض: حلقات نحاس، وزراير، وظهور، ودرابزين نحاس
* Lighting: candle chandeliers, drum shades, brass lanterns, bell and urn shapes  
  الإضاءة: نجف شمع، وأباليك درام، وفوانيس نحاس، وأشكال جرس وجرّة

**Never / ممنوع خالص**

* Rattan, jute or rope  
  راتان أو جوت أو حبال
* Black steel frames  
  إطارات حديد أسود
* Smoked or pale raw oak  
  بلوط مدخّن أو بلوط فاتح خام
* Terracotta, rust or mud-cloth  
  تيراكوتا أو صدئي أو قماش طيني
* Several classical details stacked on one piece (carving plus tufting plus gilding)  
  أكتر من تفصيلة كلاسيكية على نفس القطعة (حفر مع كابتونيه مع تذهيب)

**Boundary / الحد الفاصل:** Versus modern arabic: both use walnut and brass. Classic pieces are panelled, painted and tufted; Arabic pieces use fretwork, arches with geometric infill, low floor seating and earthier textiles.  
الفرق عن العربي الحديث: الاتنين فيهم جوز ونحاس. الكلاسيك فيه حشوات ودهان وكابتونيه؛ والعربي فيه مشربية، وأقواس مليانة زخرفة هندسية، وجلسات أرضية واطية، وقماش ألوانه ترابية أكتر.

**Reference pieces / قطع مرجعية:** `ARM-BRG-CLS-066` Bergere-style armchair, lacquered frame and oval medallion back, `DRS-MLD-CLS-160` Six-drawer lacquered dresser with marble top, 160 cm, `CAB-VIT-CLS-090` Glazed display cabinet on brass-shod legs, 90 cm, `NST-FLT-CLS-050` Fluted walnut nightstand with brass ring pulls, 50 cm, `VAN-SHK-NVY-150` Classic double vanity, navy lacquer, marble top, 150 cm, `WRD-MIR-CLS-150` Three-door lacquered wardrobe with mirrored centre door, 150 cm, `CNS-BRX-STR-150` Brass X-frame console with marble top, 150 cm, `MXB-3HL-CLS-020` Three-hole basin mixer, lever handles, swan spout, aged brass

## Modern Arabic / عربي حديث

![Modern Arabic](../reports/styles/modern_arabic.png)

Saudi and Najdi heritage, abstracted for a contemporary home: warm woods, brass and plaster, the arch and the geometric screen, low generous seating. Heritage is quoted, not copied: one motif per piece, clean everywhere else.

**التراث السعودي والنجدي متبسّط لبيت معاصر: خشب دافي، ونحاس، ومحارة، والقوس والمشربية الهندسية، وجلسات واطية وواسعة. التراث بيتلمّح له مش بيتنسخ: موتيف واحد في كل قطعة، والباقي نضيف.**

**Colours:** walnut, sand, lime plaster, natural beige, brass; terracotta, deep teal, black marble and Sadu red as accents  
**الألوان:** جوز، ورملي، ومحارة، وبيج طبيعي، ونحاس؛ واللمسات تيراكوتا، وتيل غامق، ورخام أسود، وأحمر السدو

| | English | عربي |
|---|---|---|
| Core materials / الخامات الأساسية | Walnut, satin lacquer (`MAT-WOD-WAL-066`); Smoked oak veneer, matt lacquer (`MAT-WOD-SMK-068`); Aged brass, satin finish (`MAT-MET-BRS-007`); Satin aged brass (fittings finish) (`MAT-MET-BSA-001`); Brushed bronze (fittings finish) (`MAT-MET-BBZ-001`); Beige travertine, honed and filled (`MAT-STN-TRV-009`); Smooth lime plaster, off-white (`MAT-PLS-LIM-001`); Linen-look woven upholstery, natural beige (`MAT-FAB-LIN-066`); Linen-look upholstery fabric, warm oat (`MAT-FAB-OAT-066`); Linen-look upholstery fabric, camel (`MAT-FAB-CML-066`); Full-grain leather, tan (`MAT-LEA-TAN-029`); Sadu-style flat-weave rug design (2.0 x 3.0 m) (`MAT-TEX-SAD-001`); Kilim flat-weave wool rug design, rust and indigo (2.0 x 3.0 m) (`MAT-TEX-KLM-001`); Porcelain tile 60 x 120 cm, travertine look, matt (`MAT-TIL-TRV-001`); Handmade-look glazed tile 6.5 x 20 cm, warm sand, brick bond (`MAT-TIL-SND-001`); Matte warm-sand stone resin (solid surface) (`MAT-SLD-SND-001`); Opal (frosted white) glass (`MAT-GLS-OPL-001`); Cotton-linen bedding fabric, off-white (`MAT-FAB-WHT-066`); Cotton terry towelling, warm oat (`MAT-FAB-TRO-001`); Sheer linen-look voile, ivory (light-filtering) (`MAT-FAB-IVS-001`) | خشب الجوز بورنيش ساتان (`MAT-WOD-WAL-066`); قشرة بلوط مدخن بورنيش مطفي (`MAT-WOD-SMK-068`); نحاس أصفر معتّق بلمسة ساتان (`MAT-MET-BRS-007`); نحاس معتّق ساتان (تشطيب أدوات) (`MAT-MET-BSA-001`); برونز مصنفر (تشطيب أدوات) (`MAT-MET-BBZ-001`); حجر ترافرتين بيج مصقول ومعبأ (`MAT-STN-TRV-009`); لياسة جيرية ناعمة، أبيض مكسور (`MAT-PLS-LIM-001`); قماش تنجيد منسوج بمظهر الكتان، بيج طبيعي (`MAT-FAB-LIN-066`); قماش تنجيد بمظهر الكتان، لون الشوفان الدافئ (`MAT-FAB-OAT-066`); قماش تنجيد بمظهر الكتان، لون الجمل (`MAT-FAB-CML-066`); جلد طبيعي كامل الحبيبات، لون عسلي (`MAT-LEA-TAN-029`); تصميم سجاد سدو منسوج مسطح (2.0 × 3.0 م) (`MAT-TEX-SAD-001`); تصميم سجادة كليم صوف منسوجة مسطحة، صدئي ونيلي (2.0 × 3.0 م) (`MAT-TEX-KLM-001`); بلاط بورسلين 60 × 120 سم بمظهر الترافرتين، مطفي (`MAT-TIL-TRV-001`); بلاط سيراميك مزجج بمظهر يدوي 6.5 × 20 سم، رملي دافئ، تركيب طوبي (`MAT-TIL-SND-001`); ريزن حجري رملي دافئ مطفي (سوليد سيرفس) (`MAT-SLD-SND-001`); زجاج أوبال أبيض مصنفر (`MAT-GLS-OPL-001`); قماش مفارش قطن وكتان، أبيض مائل للعاجي (`MAT-FAB-WHT-066`); قماش مناشف قطني بوبر حلقي، شوفاني دافئ (`MAT-FAB-TRO-001`); فوال شفاف بمظهر الكتان، عاجي (يمرر الضوء) (`MAT-FAB-IVS-001`) |
| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | Woven upholstery fabric, terracotta (`MAT-FAB-TER-085`); Unglazed terracotta (`MAT-CER-TER-006`); Deep teal satin enamel (`MAT-PNT-TEA-001`); Black marble (Nero type), polished (`MAT-STN-BLK-016`); Velvet-look microfibre upholstery, emerald (`MAT-FAB-EMR-084`); Teak, oiled (solid) (`MAT-WOD-TEA-068`); Solid oak, natural matt lacquer (`MAT-WOD-OAK-049`); Bronze (smoked) glass (`MAT-GLS-BRZ-001`); White marble, polished (`MAT-STN-WHT-021`); Linen-look fabric, rust (`MAT-FAB-RST-066`); White satin lacquer (`MAT-PNT-WHT-001`); Gilded gold leaf, burnished (`MAT-MET-GLF-001`); Velvet-look microfibre upholstery, burgundy (`MAT-FAB-BRG-084`); Al-Qatt Asiri hand-painted bands, red, yellow, green and blue (`MAT-PNT-QAT-001`); Zellige, emerald and cobalt stars on white (`MAT-TIL-ZLG-001`); Tadelakt, warm blush (`MAT-PLS-TDL-001`); Mother-of-pearl and bone inlay on dark walnut (`MAT-INL-MOP-001`); Iznik-style tile, cobalt, turquoise and coral red on white (`MAT-TIL-IZN-001`); Ottoman-style velvet, crimson and gold (`MAT-FAB-OTV-001`); Sadu-style wool upholstery, red, black and white (`MAT-FAB-SDU-001`); Red desert sandstone, honed (`MAT-STN-SND-001`); Plaited palm leaf (khoos), natural with dyed bands (`MAT-PLM-WVN-001`); Persian turquoise glaze (`MAT-CER-TRQ-001`); Hijazi deep green enamel (`MAT-PNT-HJG-001`); Silver, soft polish (`MAT-MET-SLV-001`); Persian-style medallion carpet design, red, navy and ivory (2.5 x 3.5 m) (`MAT-TEX-PRS-001`) | قماش تنجيد منسوج، لون طيني (`MAT-FAB-TER-085`); فخار (تيراكوتا) غير مزجج (`MAT-CER-TER-006`); طلاء مينا أزرق مخضر داكن نصف لامع (`MAT-PNT-TEA-001`); رخام أسود بعروق بيضاء (نوع نيرو) مصقول (`MAT-STN-BLK-016`); قماش تنجيد ميكروفايبر بمظهر المخمل، أخضر زمردي (`MAT-FAB-EMR-084`); خشب تيك مزيّت (صلب) (`MAT-WOD-TEA-068`); خشب بلوط صلب بورنيش مطفي طبيعي (`MAT-WOD-OAK-049`); زجاج برونزي مدخن (`MAT-GLS-BRZ-001`); رخام أبيض مصقول (`MAT-STN-WHT-021`); قماش بمظهر الكتان، صدئي (قرميدي) (`MAT-FAB-RST-066`); طلاء لاكيه أبيض نصف لامع (`MAT-PNT-WHT-001`); تذهيب بورق الدهب، ملمّع (`MAT-MET-GLF-001`); قماش تنجيد مخمل، عنابي (`MAT-FAB-BRG-084`); نقش القط العسيري، رسم يدوي بألوان أحمر وأصفر وأخضر وأزرق (`MAT-PNT-QAT-001`); زليج مقطوع يدوي، نجوم زمردي وكوبالت على أبيض (`MAT-TIL-ZLG-001`); تدلاكت (جير ملمّع)، وردي ترابي (`MAT-PLS-TDL-001`); تطعيم صدف وعظم على خشب جوز غامق (`MAT-INL-MOP-001`); بلاط على طراز إزنيك، كوبالت وفيروزي وأحمر مرجاني على أبيض (`MAT-TIL-IZN-001`); قماش قطيفة على الطراز العثماني، أحمر قرمزي ودهبي (`MAT-FAB-OTV-001`); قماش صوف على طريقة السدو، أحمر وأسود وأبيض (`MAT-FAB-SDU-001`); حجر رملي أحمر صحراوي، مصقول مطفي (`MAT-STN-SND-001`); خوص سعف نخيل مضفور، طبيعي بشرايط ملونة (`MAT-PLM-WVN-001`); خزف بطلاء فيروزي فارسي لامع (`MAT-CER-TRQ-001`); طلاء زيتي أخضر حجازي غامق (`MAT-PNT-HJG-001`); فضة، تلميع خفيف (`MAT-MET-SLV-001`); تصميم سجادة فارسية بميدالية، أحمر وكحلي وعاجي (2.5 × 3.5 م) (`MAT-TEX-PRS-001`) |
| Avoid / ممنوع | Polished chrome (`MAT-MET-CHR-001`); Brushed stainless steel (`MAT-MET-SST-001`); Sage green satin lacquer (`MAT-PNT-SGE-001`); Dusty blush satin lacquer (`MAT-PNT-BLS-001`); Pale sky-blue satin lacquer (`MAT-PNT-SKY-001`); White-oiled oak veneer, matt (`MAT-WOD-WOK-068`); Rattan cane webbing, natural (open Vienna weave) (`MAT-CAN-WEB-001`); Mud-cloth style cotton, charcoal and cream (`MAT-FAB-MUD-001`); Beni Ourain-style shag wool rug design, ivory with charcoal lattice (1.6 x 2.3 m) (`MAT-TEX-BNO-001`); Wool felt, grey melange (`MAT-FEL-GRY-001`); Wool felt, charcoal (`MAT-FEL-CHR-001`); Boucle upholstery fabric, ivory (`MAT-FAB-BCL-001`); White high-gloss lacquer (`MAT-PNT-GWH-001`); Tartan wool, forest green and navy (`MAT-FAB-TRT-001`); Aubusson-style flat-weave rug design, cream and dusty rose (2.5 x 3.5 m) (`MAT-TEX-AUB-001`) | كروم لامع (`MAT-MET-CHR-001`); ستانلس ستيل مصنفر (فرشاة) 304 (`MAT-MET-SST-001`); طلاء لاكيه أخضر مريمي نصف لامع (`MAT-PNT-SGE-001`); طلاء لاكيه وردي هادئ نصف لامع (`MAT-PNT-BLS-001`); طلاء لاكيه أزرق سماوي فاتح نصف لامع (`MAT-PNT-SKY-001`); قشرة بلوط بزيت أبيض، مطفي (`MAT-WOD-WOK-068`); شبكة قش الراتان (نسج فييني مفتوح)، طبيعي (`MAT-CAN-WEB-001`); قطن بنقشة القماش الطيني (مَد كلوث)، فحمي وكريمي (`MAT-FAB-MUD-001`); تصميم سجادة صوف كثيفة على طراز بني ورين، عاجي بشبكة فحمية (1.6 × 2.3 م) (`MAT-TEX-BNO-001`); لباد صوف، رمادي مُبرقش (`MAT-FEL-GRY-001`); لباد صوف، فحمي (`MAT-FEL-CHR-001`); قماش بوكليه للتنجيد، عاجي (`MAT-FAB-BCL-001`); طلاء لاكيه أبيض لامع جدًا (`MAT-PNT-GWH-001`); قماش صوف كاروهات تارتان، أخضر غامق وكحلي (`MAT-FAB-TRT-001`); تصميم سجادة منسوجة على طريقة أوبيسون، كريمي ووردي (2.5 × 3.5 م) (`MAT-TEX-AUB-001`) |

**Forms / الأشكال**

* Arches: round, pointed or the Najdi stepped triangle, on doors, headboards, mirrors, niches and cabinet fronts  
  الأقواس: نص دايرة، أو مدببة، أو المثلث النجدي المدرّج، على الأبواب والضهور والمرايات والكُوَش وواجهات الدواليب
* Geometric fretwork (mashrabiya, eight-point star, girih) as a screen or panel, never all over  
  المشربية والزخرفة الهندسية (النجمة التمانية والجيرية) كبرافان أو حشوة، عمرها ما تغطي القطعة كلها
* Low, long floor and near-floor seating with firm cushions and bolsters; tray tables  
  جلسات أرضية أو قريبة من الأرض، واطية وطويلة، بمخدات جامدة ومساند؛ وطاولات صواني
* Plinth and stepped bases; chamfered edges; thin brass inlay bands  
  قواعد بنعلة أو مدرّجة؛ وحواف مشطوفة؛ وأحزمة نحاس رفيعة مطعّمة
* Brass in hand-beaten, pierced or engraved finishes on lanterns, trays, dallah and mabkhara  
  النحاس مطروق أو مخرّم أو محفور، في الفوانيس والصواني والدلة والمبخرة
* Textiles: Sadu stripes and diamonds, kilim, plain linen; nothing floral  
  الأقمشة: خطوط ومعيّنات السدو، وكليم، وكتان سادة؛ ومفيش ورد

**Never / ممنوع خالص**

* Chrome or stainless as the main metal  
  كروم أو ستانلس كمعدن أساسي
* Pastel or white gloss lacquer  
  لاكيه باستيل أو أبيض لامع
* More than one heritage motif on a piece  
  أكتر من موتيف تراثي في نفس القطعة
* Moroccan or Indian souk clichés used literally (that drifts into bohemian)  
  كليشيهات السوق المغربي أو الهندي بالحرف (دي بتتحول بوهيمي)
* Scandinavian splayed pale-oak legs  
  أرجل بلوط فاتح مفرودة على الطريقة الإسكندنافية

**Boundary / الحد الفاصل:** Versus bohemian: Arabic is ordered, symmetrical and refined (walnut, brass, plaster); bohemian is layered, woven and casual (rattan, jute, mixed prints).  
الفرق عن البوهيمي: العربي منظم ومتماثل وراقي (جوز ونحاس ومحارة)؛ والبوهيمي طبقات ومنسوج وكاجوال (راتان وجوت وطبعات مختلطة).

**Reference pieces / قطع مرجعية:** `BKC-ARC-ARB-090` Arched bookcase, walnut with plaster back, 90 cm, `CNS-ARC-ARB-140` Arched walnut console, travertine top, 140 cm, `STB-MSH-ARB-045` Mashrabiya cube side table, travertine top, 45 cm, `TVU-MSH-ARB-220` Mashrabiya TV unit with brass pulls, 220 cm, `MJL-3-ARB-240` Floor majlis seating unit, 240 cm, `SCR-3-ARB-137` Three-panel mashrabiya folding screen, 180 cm, `DEC-MBK-ARB-015` Walnut and brass mabkhara (incense burner), `WSC-ARC-ARB-016` Arched brass wall sconce, opal glass

## Scandinavian / إسكندنافي

![Scandinavian](../reports/styles/scandinavian.png)

Light, honest and practical. Pale oak and white, visible joinery, slim legs that lift pieces off the floor, soft muted colour.

**خفيف وصريح وعملي. بلوط فاتح وأبيض، وتعشيقات ظاهرة، وأرجل رفيعة بترفع القطعة عن الأرض، وألوان هادية مطفية.**

**Colours:** white-oiled oak, white, fog grey, natural oak; sage, blush, pale sky and a thin black line as accents  
**الألوان:** بلوط مزيّت أبيض، وأبيض، ورمادي ضبابي، وبلوط طبيعي؛ واللمسات مريمية، وبلاش، وسماوي فاتح، وخط أسود رفيع

| | English | عربي |
|---|---|---|
| Core materials / الخامات الأساسية | White-oiled oak veneer, matt (`MAT-WOD-WOK-068`); Oak veneer, natural matt lacquer (`MAT-WOD-OAK-068`); Solid oak, natural matt lacquer (`MAT-WOD-OAK-049`); White satin lacquer (`MAT-PNT-WHT-001`); Sage green satin lacquer (`MAT-PNT-SGE-001`); Dusty blush satin lacquer (`MAT-PNT-BLS-001`); Pale sky-blue satin lacquer (`MAT-PNT-SKY-001`); Linen-look fabric, light fog grey (`MAT-FAB-FOG-066`); Linen-look fabric, sage green (`MAT-FAB-SGE-066`); Linen-look fabric, dusty blush (`MAT-FAB-BLS-066`); Linen-look fabric, sky blue (`MAT-FAB-SKY-066`); Cotton-linen bedding fabric, off-white (`MAT-FAB-WHT-066`); Washed linen, off-white with ink-blue ticking stripe (`MAT-FAB-TCK-001`); Wool felt, grey melange (`MAT-FEL-GRY-001`); Woven Danish paper cord, natural (`MAT-CRD-PAP-001`); Opal (frosted white) glass (`MAT-GLS-OPL-001`); Clear glass (`MAT-GLS-CLR-001`); Glazed ceramic, gloss white (`MAT-CER-WHT-001`); Rice paper lamp shade, warm white (`MAT-PAP-RIC-001`); Natural cork board (`MAT-CRK-NAT-001`) | قشرة بلوط بزيت أبيض، مطفي (`MAT-WOD-WOK-068`); قشرة خشب بلوط بورنيش مطفي طبيعي (`MAT-WOD-OAK-068`); خشب بلوط صلب بورنيش مطفي طبيعي (`MAT-WOD-OAK-049`); طلاء لاكيه أبيض نصف لامع (`MAT-PNT-WHT-001`); طلاء لاكيه أخضر مريمي نصف لامع (`MAT-PNT-SGE-001`); طلاء لاكيه وردي هادئ نصف لامع (`MAT-PNT-BLS-001`); طلاء لاكيه أزرق سماوي فاتح نصف لامع (`MAT-PNT-SKY-001`); قماش بمظهر الكتان، رمادي فاتح ضبابي (`MAT-FAB-FOG-066`); قماش بمظهر الكتان، أخضر مريمي (`MAT-FAB-SGE-066`); قماش بمظهر الكتان، وردي هادئ (`MAT-FAB-BLS-066`); قماش بمظهر الكتان، أزرق سماوي فاتح (`MAT-FAB-SKY-066`); قماش مفارش قطن وكتان، أبيض مائل للعاجي (`MAT-FAB-WHT-066`); كتان مغسول أبيض مكسور بخطوط زرقاء حبرية (`MAT-FAB-TCK-001`); لباد صوف، رمادي مُبرقش (`MAT-FEL-GRY-001`); حبل ورقي دنماركي منسوج، طبيعي (`MAT-CRD-PAP-001`); زجاج أوبال أبيض مصنفر (`MAT-GLS-OPL-001`); زجاج شفاف (`MAT-GLS-CLR-001`); سيراميك مزجج أبيض لامع (`MAT-CER-WHT-001`); ورق أرز لغطاء الإضاءة، أبيض دافئ (`MAT-PAP-RIC-001`); لوح فلين طبيعي (`MAT-CRK-NAT-001`) |
| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | Black matt powder coat (`MAT-PNT-BLK-001`); Black powder-coated steel (`MAT-MET-BLK-046`); Linen-look fabric, mustard (`MAT-FAB-MUS-066`); Linen-look fabric, stone grey (`MAT-FAB-STN-066`); Wool felt, charcoal (`MAT-FEL-CHR-001`); Chalkboard paint, matt black-green (`MAT-PNT-CHK-001`); Polished chrome (`MAT-MET-CHR-001`); Brushed stainless steel (`MAT-MET-SST-001`); Aged brass, satin finish (`MAT-MET-BRS-007`); Satin aged brass (fittings finish) (`MAT-MET-BSA-001`); Woven rattan, natural honey (`MAT-RTN-NAT-011`) | طلاء بودرة أسود مطفي (`MAT-PNT-BLK-001`); حديد مطلي بالبودرة أسود (`MAT-MET-BLK-046`); قماش بمظهر الكتان، خردلي (`MAT-FAB-MUS-066`); قماش بمظهر الكتان، رمادي حجري (`MAT-FAB-STN-066`); لباد صوف، فحمي (`MAT-FEL-CHR-001`); طلاء سبورة طباشير مطفي أسود مخضر (`MAT-PNT-CHK-001`); كروم لامع (`MAT-MET-CHR-001`); ستانلس ستيل مصنفر (فرشاة) 304 (`MAT-MET-SST-001`); نحاس أصفر معتّق بلمسة ساتان (`MAT-MET-BRS-007`); نحاس معتّق ساتان (تشطيب أدوات) (`MAT-MET-BSA-001`); خيزران (راتان) منسوج، لون عسلي طبيعي (`MAT-RTN-NAT-011`) |
| Avoid / ممنوع | Walnut, satin lacquer (`MAT-WOD-WAL-066`); Smoked oak veneer, matt lacquer (`MAT-WOD-SMK-068`); Polished nickel (`MAT-MET-NKL-001`); White marble, polished (`MAT-STN-WHT-021`); Black marble (Nero type), polished (`MAT-STN-BLK-016`); Crema marble, polished (`MAT-STN-MRB-014`); Velvet-look microfibre upholstery, champagne (`MAT-FAB-CHP-084`); Velvet-look microfibre upholstery, warm taupe (`MAT-FAB-TAU-084`); Velvet-look microfibre upholstery, deep navy (`MAT-FAB-NVY-084`); Velvet-look microfibre upholstery, emerald (`MAT-FAB-EMR-084`); Deep navy satin lacquer (`MAT-PNT-NVY-001`); Mud-cloth style cotton, charcoal and cream (`MAT-FAB-MUD-001`); Black high-gloss lacquer (piano finish) (`MAT-PNT-GBK-001`); Gilded gold leaf, burnished (`MAT-MET-GLF-001`); Mahogany, French polish satin (`MAT-WOD-MAH-066`); Damask upholstery, burgundy tone-on-tone (`MAT-FAB-DMS-001`); Brocade upholstery, ivory and gold (`MAT-FAB-BRC-001`); Velvet-look microfibre upholstery, burgundy (`MAT-FAB-BRG-084`); Full-grain leather, oxblood (`MAT-LEA-OXB-029`); Cut crystal, clear (`MAT-GLS-CRY-001`); Aubusson-style flat-weave rug design, cream and dusty rose (2.5 x 3.5 m) (`MAT-TEX-AUB-001`); Art Deco rug design, navy and gold (2.0 x 3.0 m) (`MAT-TEX-DCO-001`); Al-Qatt Asiri hand-painted bands, red, yellow, green and blue (`MAT-PNT-QAT-001`); Zellige, emerald and cobalt stars on white (`MAT-TIL-ZLG-001`); Mother-of-pearl and bone inlay on dark walnut (`MAT-INL-MOP-001`); Iznik-style tile, cobalt, turquoise and coral red on white (`MAT-TIL-IZN-001`); Ottoman-style velvet, crimson and gold (`MAT-FAB-OTV-001`); Persian-style medallion carpet design, red, navy and ivory (2.5 x 3.5 m) (`MAT-TEX-PRS-001`); Sadu-style wool upholstery, red, black and white (`MAT-FAB-SDU-001`); Persian turquoise glaze (`MAT-CER-TRQ-001`); Hijazi deep green enamel (`MAT-PNT-HJG-001`) | خشب الجوز بورنيش ساتان (`MAT-WOD-WAL-066`); قشرة بلوط مدخن بورنيش مطفي (`MAT-WOD-SMK-068`); نيكل لامع (`MAT-MET-NKL-001`); رخام أبيض مصقول (`MAT-STN-WHT-021`); رخام أسود بعروق بيضاء (نوع نيرو) مصقول (`MAT-STN-BLK-016`); رخام كريما مصقول (`MAT-STN-MRB-014`); قماش تنجيد ميكروفايبر بمظهر المخمل، شمباني (`MAT-FAB-CHP-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، رمادي بني دافئ (توب) (`MAT-FAB-TAU-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، كحلي غامق (`MAT-FAB-NVY-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، أخضر زمردي (`MAT-FAB-EMR-084`); ورنيش ساتان كحلي غامق (`MAT-PNT-NVY-001`); قطن بنقشة القماش الطيني (مَد كلوث)، فحمي وكريمي (`MAT-FAB-MUD-001`); طلاء لاكيه أسود لامع جدًا (تشطيب بيانو) (`MAT-PNT-GBK-001`); تذهيب بورق الدهب، ملمّع (`MAT-MET-GLF-001`); خشب ماهوجني، تلميع فرنساوي ساتان (`MAT-WOD-MAH-066`); قماش دمسكو، عنابي على عنابي (`MAT-FAB-DMS-001`); قماش بروكار، عاجي ودهبي (`MAT-FAB-BRC-001`); قماش تنجيد مخمل، عنابي (`MAT-FAB-BRG-084`); جلد طبيعي، أحمر دموي غامق (أوكسبلود) (`MAT-LEA-OXB-029`); كريستال مقطوع، شفاف (`MAT-GLS-CRY-001`); تصميم سجادة منسوجة على طريقة أوبيسون، كريمي ووردي (2.5 × 3.5 م) (`MAT-TEX-AUB-001`); تصميم سجادة آرت ديكو، كحلي ودهبي (2.0 × 3.0 م) (`MAT-TEX-DCO-001`); نقش القط العسيري، رسم يدوي بألوان أحمر وأصفر وأخضر وأزرق (`MAT-PNT-QAT-001`); زليج مقطوع يدوي، نجوم زمردي وكوبالت على أبيض (`MAT-TIL-ZLG-001`); تطعيم صدف وعظم على خشب جوز غامق (`MAT-INL-MOP-001`); بلاط على طراز إزنيك، كوبالت وفيروزي وأحمر مرجاني على أبيض (`MAT-TIL-IZN-001`); قماش قطيفة على الطراز العثماني، أحمر قرمزي ودهبي (`MAT-FAB-OTV-001`); تصميم سجادة فارسية بميدالية، أحمر وكحلي وعاجي (2.5 × 3.5 م) (`MAT-TEX-PRS-001`); قماش صوف على طريقة السدو، أحمر وأسود وأبيض (`MAT-FAB-SDU-001`); خزف بطلاء فيروزي فارسي لامع (`MAT-CER-TRQ-001`); طلاء زيتي أخضر حجازي غامق (`MAT-PNT-HJG-001`) |

**Forms / الأشكال**

* Slim tapered round legs, often splayed; pieces stand clear of the floor  
  أرجل رفيعة مخروطة دايرية، وغالبًا مفرودة؛ والقطع واقفة بعيد عن الأرض
* Small radii on edges; bent plywood; slatted backs and doors  
  أنصاف أقطار صغيرة في الحواف؛ وأبلكاش مثني؛ وضهور وأبواب شرايح
* Visible joinery (through-tenons, finger joints) and simple frames  
  تعشيقات ظاهرة (لسان نافذ، وتعشيق أصابع) وإطارات بسيطة
* Hardware: finger pulls, cut-outs, small wooden knobs  
  المقابض: فتحة صباع، أو قَطع، أو زراير خشب صغيرة
* Upholstery: box cushions on wooden frames, fitted and light  
  التنجيد: مخدات صندوق على إطار خشب، مظبوطة وخفيفة
* Lighting: opal globes, paper, small cones and domes in white or pale wood  
  الإضاءة: كرات أوبال، وورق، وأقماع وقباب صغيرة أبيض أو خشب فاتح

**Never / ممنوع خالص**

* Dark walnut or smoked oak as the main wood  
  جوز غامق أو بلوط مدخّن كخشب أساسي
* Brass as the main metal, polished stone or velvet  
  النحاس كمعدن أساسي، أو حجر لامع، أو قطيفة
* Heavy plinth bases or carved detail  
  قواعد تقيلة أو حفر
* Busy patterns (one simple geometric at most)  
  نقوش كتير (نقشة هندسية بسيطة واحدة بالكتير)

**Boundary / الحد الفاصل:** Versus modern: Scandinavian is pale, leggy and soft-cornered; modern is darker, sits on plinths or metal frames and is hard-edged.  
الفرق عن المودرن: الإسكندنافي فاتح وعلى أرجل وحوافه ناعمة؛ والمودرن أغمق وقاعد على قواعد أو إطارات معدن وحوافه حادة.

**Reference pieces / قطع مرجعية:** `ARM-RDG-STR-074` Oak-frame reading lounge chair with loose cushions, `DCH-BNT-CRV-050` Oak dining chair with bent backrest and upholstered seat, `CAB-HIB-STR-100` Oak highboard with glass upper doors, 100 cm, `DTB-DRP-STR-120` Gateleg drop-leaf table, oak, 40 to 120 cm, `SCD-OAK-STR-090` Writing desk with white hutch and pigeonholes, 90 cm, `NST-KID-CRV-040` Rounded kids' nightstand, sage, oak legs, `BED-BNK-STR-090` Bunk bed with ladder and guard rails, white and oak, 90 x 190, `CRD-SLT-STR-160` Low credenza with oak-slat sliding doors, 160 cm

## Bohemian / بوهيمي

![Bohemian](../reports/styles/bohemian.png)

Relaxed, layered and handmade. Natural fibres, earthy colour, pattern on pattern, low lounging. Collected rather than bought as a set.

**مريح وطبقات وشغل إيد. ألياف طبيعية، وألوان ترابية، ونقشة فوق نقشة، وقعدات واطية للاسترخاء. شكله متجمّع مش متشتري طقم.**

**Colours:** honey rattan, jute, cream cotton, natural oak; rust, terracotta, mustard, charcoal mud-cloth and indigo as accents  
**الألوان:** راتان عسلي، وجوت، وقطن كريمي، وبلوط طبيعي؛ واللمسات صدئي، وتيراكوتا، وخردلي، وقماش طيني فحمي، ونيلي

| | English | عربي |
|---|---|---|
| Core materials / الخامات الأساسية | Woven rattan, natural honey (`MAT-RTN-NAT-011`); Woven seagrass, warm honey (`MAT-RTN-SEA-007`); Rattan cane webbing, natural (open Vienna weave) (`MAT-CAN-WEB-001`); Braided jute rope, natural (`MAT-ROP-JUT-002`); Twisted cotton cord, undyed (`MAT-ROP-COT-002`); Split bamboo slats, natural (`MAT-BMB-SPL-013`); Oak veneer, natural matt lacquer (`MAT-WOD-OAK-068`); Solid oak, natural matt lacquer (`MAT-WOD-OAK-049`); Teak, oiled (solid) (`MAT-WOD-TEA-068`); Unglazed terracotta (`MAT-CER-TER-006`); Linen-look fabric, rust (`MAT-FAB-RST-066`); Linen-look fabric, mustard (`MAT-FAB-MUS-066`); Woven upholstery fabric, terracotta (`MAT-FAB-TER-085`); Mud-cloth style cotton, charcoal and cream (`MAT-FAB-MUD-001`); Linen-look upholstery fabric, warm oat (`MAT-FAB-OAT-066`); Cotton-linen bedding fabric, off-white (`MAT-FAB-WHT-066`); Kilim flat-weave wool rug design, rust and indigo (2.0 x 3.0 m) (`MAT-TEX-KLM-001`); Beni Ourain-style shag wool rug design, ivory with charcoal lattice (1.6 x 2.3 m) (`MAT-TEX-BNO-001`); Braided jute round rug design (diameter 1.5 m) (`MAT-TEX-JUT-001`); Striped cotton flat-weave rug design, cream with rust and ochre (1.2 x 1.8 m) (`MAT-TEX-STP-001`); Rice paper lamp shade, warm white (`MAT-PAP-RIC-001`); Sheer cotton gauze, white (light-filtering) (`MAT-FAB-GAU-001`) | خيزران (راتان) منسوج، لون عسلي طبيعي (`MAT-RTN-NAT-011`); عشب بحري منسوج، عسلي دافئ (`MAT-RTN-SEA-007`); شبكة قش الراتان (نسج فييني مفتوح)، طبيعي (`MAT-CAN-WEB-001`); حبل جوت مضفور، طبيعي (`MAT-ROP-JUT-002`); حبل قطني مبروم، غير مصبوغ (`MAT-ROP-COT-002`); شرائح خيزران (بامبو) مشقوقة، طبيعي (`MAT-BMB-SPL-013`); قشرة خشب بلوط بورنيش مطفي طبيعي (`MAT-WOD-OAK-068`); خشب بلوط صلب بورنيش مطفي طبيعي (`MAT-WOD-OAK-049`); خشب تيك مزيّت (صلب) (`MAT-WOD-TEA-068`); فخار (تيراكوتا) غير مزجج (`MAT-CER-TER-006`); قماش بمظهر الكتان، صدئي (قرميدي) (`MAT-FAB-RST-066`); قماش بمظهر الكتان، خردلي (`MAT-FAB-MUS-066`); قماش تنجيد منسوج، لون طيني (`MAT-FAB-TER-085`); قطن بنقشة القماش الطيني (مَد كلوث)، فحمي وكريمي (`MAT-FAB-MUD-001`); قماش تنجيد بمظهر الكتان، لون الشوفان الدافئ (`MAT-FAB-OAT-066`); قماش مفارش قطن وكتان، أبيض مائل للعاجي (`MAT-FAB-WHT-066`); تصميم سجادة كليم صوف منسوجة مسطحة، صدئي ونيلي (2.0 × 3.0 م) (`MAT-TEX-KLM-001`); تصميم سجادة صوف كثيفة على طراز بني ورين، عاجي بشبكة فحمية (1.6 × 2.3 م) (`MAT-TEX-BNO-001`); تصميم سجادة جوت مضفّرة دائرية (قطر 1.5 م) (`MAT-TEX-JUT-001`); تصميم سجادة قطن منسوجة مسطحة مخططة، كريمي مع صدئي ومغرة (1.2 × 1.8 م) (`MAT-TEX-STP-001`); ورق أرز لغطاء الإضاءة، أبيض دافئ (`MAT-PAP-RIC-001`); شاش قطني شفاف، أبيض (يمرر الضوء) (`MAT-FAB-GAU-001`) |
| Accents (about a quarter at most) / لمسات (ربع القطعة بالكتير) | Aged brass, satin finish (`MAT-MET-BRS-007`); Brushed bronze (fittings finish) (`MAT-MET-BBZ-001`); Terracotta chalky paint (`MAT-PNT-TER-001`); Full-grain leather, tan (`MAT-LEA-TAN-029`); Black matt powder coat (`MAT-PNT-BLK-001`); Black powder-coated steel (`MAT-MET-BLK-046`); Walnut, satin lacquer (`MAT-WOD-WAL-066`); Deep teal satin enamel (`MAT-PNT-TEA-001`); Zellige, emerald and cobalt stars on white (`MAT-TIL-ZLG-001`); Tadelakt, warm blush (`MAT-PLS-TDL-001`); Iznik-style tile, cobalt, turquoise and coral red on white (`MAT-TIL-IZN-001`); Plaited palm leaf (khoos), natural with dyed bands (`MAT-PLM-WVN-001`); Persian turquoise glaze (`MAT-CER-TRQ-001`); Persian-style medallion carpet design, red, navy and ivory (2.5 x 3.5 m) (`MAT-TEX-PRS-001`); Sadu-style wool upholstery, red, black and white (`MAT-FAB-SDU-001`) | نحاس أصفر معتّق بلمسة ساتان (`MAT-MET-BRS-007`); برونز مصنفر (تشطيب أدوات) (`MAT-MET-BBZ-001`); طلاء طيني (تيراكوتا) طباشيري نصف لامع (`MAT-PNT-TER-001`); جلد طبيعي كامل الحبيبات، لون عسلي (`MAT-LEA-TAN-029`); طلاء بودرة أسود مطفي (`MAT-PNT-BLK-001`); حديد مطلي بالبودرة أسود (`MAT-MET-BLK-046`); خشب الجوز بورنيش ساتان (`MAT-WOD-WAL-066`); طلاء مينا أزرق مخضر داكن نصف لامع (`MAT-PNT-TEA-001`); زليج مقطوع يدوي، نجوم زمردي وكوبالت على أبيض (`MAT-TIL-ZLG-001`); تدلاكت (جير ملمّع)، وردي ترابي (`MAT-PLS-TDL-001`); بلاط على طراز إزنيك، كوبالت وفيروزي وأحمر مرجاني على أبيض (`MAT-TIL-IZN-001`); خوص سعف نخيل مضفور، طبيعي بشرايط ملونة (`MAT-PLM-WVN-001`); خزف بطلاء فيروزي فارسي لامع (`MAT-CER-TRQ-001`); تصميم سجادة فارسية بميدالية، أحمر وكحلي وعاجي (2.5 × 3.5 م) (`MAT-TEX-PRS-001`); قماش صوف على طريقة السدو، أحمر وأسود وأبيض (`MAT-FAB-SDU-001`) |
| Avoid / ممنوع | Polished chrome (`MAT-MET-CHR-001`); Polished nickel (`MAT-MET-NKL-001`); Brushed stainless steel (`MAT-MET-SST-001`); Greige satin lacquer (`MAT-PNT-GRG-001`); Charcoal matt lacquer (`MAT-PNT-CHR-001`); Deep navy satin lacquer (`MAT-PNT-NVY-001`); White marble, polished (`MAT-STN-WHT-021`); Black marble (Nero type), polished (`MAT-STN-BLK-016`); Velvet-look microfibre upholstery, champagne (`MAT-FAB-CHP-084`); Velvet-look microfibre upholstery, warm taupe (`MAT-FAB-TAU-084`); Velvet-look microfibre upholstery, deep navy (`MAT-FAB-NVY-084`); Velvet-look microfibre upholstery, slate blue-grey (`MAT-FAB-SLT-084`); Anthracite stone resin, slate texture (`MAT-SLD-SLT-001`); Bronze (smoked) glass (`MAT-GLS-BRZ-001`); White high-gloss lacquer (`MAT-PNT-GWH-001`); Black high-gloss lacquer (piano finish) (`MAT-PNT-GBK-001`); Gilded gold leaf, burnished (`MAT-MET-GLF-001`); Cut crystal, clear (`MAT-GLS-CRY-001`); Brocade upholstery, ivory and gold (`MAT-FAB-BRC-001`) | كروم لامع (`MAT-MET-CHR-001`); نيكل لامع (`MAT-MET-NKL-001`); ستانلس ستيل مصنفر (فرشاة) 304 (`MAT-MET-SST-001`); طلاء لاكيه بيج رمادي (جريج) نصف لامع (`MAT-PNT-GRG-001`); طلاء لاكيه فحمي مطفي (`MAT-PNT-CHR-001`); ورنيش ساتان كحلي غامق (`MAT-PNT-NVY-001`); رخام أبيض مصقول (`MAT-STN-WHT-021`); رخام أسود بعروق بيضاء (نوع نيرو) مصقول (`MAT-STN-BLK-016`); قماش تنجيد ميكروفايبر بمظهر المخمل، شمباني (`MAT-FAB-CHP-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، رمادي بني دافئ (توب) (`MAT-FAB-TAU-084`); قماش تنجيد ميكروفايبر بمظهر المخمل، كحلي غامق (`MAT-FAB-NVY-084`); قماش تنجيد مايكروفايبر بمظهر المخمل، رمادي أزرق أردوازي (`MAT-FAB-SLT-084`); حجر صناعي أنثراسايت بملمس الأردواز (`MAT-SLD-SLT-001`); زجاج برونزي مدخن (`MAT-GLS-BRZ-001`); طلاء لاكيه أبيض لامع جدًا (`MAT-PNT-GWH-001`); طلاء لاكيه أسود لامع جدًا (تشطيب بيانو) (`MAT-PNT-GBK-001`); تذهيب بورق الدهب، ملمّع (`MAT-MET-GLF-001`); كريستال مقطوع، شفاف (`MAT-GLS-CRY-001`); قماش بروكار، عاجي ودهبي (`MAT-FAB-BRC-001`) |

**Forms / الأشكال**

* Woven and caned surfaces; scalloped, arched and round rattan shapes  
  أسطح منسوجة وخوص؛ وأشكال راتان مموّجة ومقوّسة ومدورة
* Low seating, floor cushions, poufs, daybeds and hanging chairs  
  قعدات واطية، ومخدات أرضية، وبوفات، وشيزلونج، وكراسي معلّقة
* Handcrafted irregularity: braided, knotted, fringed, tasselled  
  عدم انتظام شغل الإيد: مضفور، ومعقود، وبشراشيب، وبشُرّابات
* Pattern: kilim, mud-cloth, stripes, Beni Ourain lattice; several per room  
  النقوش: كليم، وقماش طيني، وخطوط، وشبكة بني وارين؛ أكتر من نقشة في الأوضة
* Vintage or painted pieces allowed as one accent per room, not as the base  
  القطع الفينتدج أو المدهونة مسموحة كلمسة واحدة في الأوضة، مش كأساس
* Lighting: woven baskets, paper, rattan cones and pierced brass  
  الإضاءة: سلال منسوجة، وورق، وأقماع راتان، ونحاس مخرّم

**Never / ممنوع خالص**

* Chrome, polished nickel or stainless  
  كروم أو نيكل لامع أو ستانلس
* Gloss lacquer, greige or navy painted cases  
  أجسام مدهونة لاكيه لامع أو رمادي بيج أو كحلي
* Polished marble  
  رخام متلمّع
* Velvet in classic colours  
  قطيفة بالألوان الكلاسيك
* A matched set (everything from one family)  
  طقم متطابق (كل حاجة من عيلة واحدة)

**Boundary / الحد الفاصل:** Versus modern arabic: see there. Versus warm contemporary: warm contemporary is calm and plain; bohemian is patterned, woven and deliberately mixed.  
الفرق عن العربي الحديث: شوف هناك. والفرق عن المعاصر الدافئ: المعاصر الدافئ هادي وسادة؛ والبوهيمي منقوش ومنسوج ومتلخبط عن قصد.

**Reference pieces / قطع مرجعية:** `ARM-CAN-STR-064` Oak and Vienna cane lounge armchair, `DRS-CAN-STR-120` Six-drawer oak and cane dresser, 120 cm, `HBD-RTN-CRV-180` Wall-mounted scalloped rattan headboard, 180 cm, `POF-BRD-CRV-050` Hand-braided jute pouf, 50 cm, `SCR-RTN-CRV-150` Three-panel arched rattan folding screen, `HCH-EGG-CRV-092` Rattan egg chair on steel stand with cushions, `PND-BSK-CRV-040` Tall woven seagrass basket pendant, 40 cm, `SOF-LOW-STR-220` Low three-seat sofa, rust linen, 220 cm

## Exceptions

* `FPL-MRB-CLS-160`: The black is the electric firebox insert, not the furniture finish.
* `BSK-RTN-CLS-040`: Woven laundry baskets are accessories used with every style.
* `ARM-PLN-ENG-066`: Cane is the colonial planter's chair's signature; the English-classic colonial group allows it, only the plain modern-classic palette does not.
