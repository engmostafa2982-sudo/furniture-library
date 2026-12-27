# Site-style coverage and gaps

Each of the 911 pieces is tagged with the site styles it fits as it is (**core**) and those it serves after a change of finish or fabric (**works**). The tags come from tools/site_style_tags.py (rules on library style, design family, name, materials and colours) plus hand overrides in catalogue/site_style_overrides.json after a visual review.

A room counts as ready in a style when every essential slot has at least one core piece in that style.

| Family | Style | Core | Works | Living | Bedroom | Dining | Bath | Missing core slots |
|---|---|---|---|---|---|---|---|---|
| Modern | Modern (`modern`) | 248 | 30 | ✓ | ✓ | ✓ | ✓ |  |
| Modern | Contemporary (`contemporary`) | 58 | 124 | −4 | −3 | −2 | −1 | rug, curtain, ceiling_light, wall_art, basin |
| Modern | Monochrome (`monochrome`) | 3 | 21 | −9 | −7 | −3 | −3 | armchair, coffee_table, side_table, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, door, basin |
| Modern | Futuristic (`futuristic`) | 23 | 73 | −6 | −5 | −4 | −1 | rug, curtain, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, wall_art, decor, cushion, basin |
| Modern | Minimalist (`minimalist`) | 88 | 170 | −3 | −2 | −1 | −2 | coffee_table, rug, mirror, cushion, basin |
| Modern | Warm minimalism (`warm_minimalism`) | 267 | 64 | ✓ | ✓ | ✓ | ✓ |  |
| Modern | Organic modern (`organic_modern`) | 48 | 183 | −4 | −3 | −2 | ✓ | curtain, ceiling_light, wardrobe, dining_table, desk, wall_art, cushion, door |
| Modern | Modern luxury (`modern_luxury`) | 99 | 87 | −2 | −1 | −2 | ✓ | rug, dining_chair, desk, wall_art |
| Modern | Quiet luxury (`quiet_luxury`) | 27 | 75 | −7 | −6 | −3 | −2 | side_table, rug, curtain, ceiling_light, lamp, wardrobe, dining_table, desk, mirror, wall_art, cushion, door |
| Modern | Hotel luxe (`hotel_luxe`) | 49 | 130 | −7 | −5 | −4 | −3 | rug, curtain, lamp, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Modern | Mid-century modern (`mid_century`) | 20 | 87 | −7 | −6 | −3 | −1 | side_table, rug, curtain, ceiling_light, nightstand, wardrobe, dining_table, mirror, wall_art, decor, cushion, door |
| Modern | Bauhaus (`bauhaus`) | 38 | 140 | −9 | −6 | −2 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, mirror, wall_art, decor, cushion, basin |
| Modern | Brutalist (`brutalist`) | 13 | 40 | −6 | −6 | −4 | −1 | armchair, rug, curtain, ceiling_light, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, cushion, door |
| Classic | Classic (`classic`) | 89 | 106 | −3 | −1 | −1 | ✓ | coffee_table, curtain, dining_chair, cushion |
| Classic | Neoclassic (`neoclassic`) | 266 | 17 | ✓ | ✓ | ✓ | ✓ |  |
| Classic | Transitional (`transitional`) | 21 | 161 | −8 | −5 | −4 | −3 | coffee_table, side_table, curtain, ceiling_light, lamp, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, basin |
| Classic | French Parisian (`french_parisian`) | 5 | 57 | −10 | −7 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Classic | Baroque (`baroque`) | 21 | 33 | −4 | −4 | −1 | −2 | coffee_table, rug, curtain, lamp, nightstand, desk, door, basin |
| Classic | Rococo (`rococo`) | 8 | 20 | −9 | −7 | −3 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, dining_table, desk, mirror, wall_art, decor, cushion, door, basin |
| Classic | Empire (`empire`) | 21 | 114 | −7 | −3 | −1 | −1 | armchair, coffee_table, rug, curtain, wardrobe, wall_art, decor, cushion, door, basin |
| Classic | Italian classic (`italian_classic`) | 50 | 144 | −3 | −2 | −1 | ✓ | rug, curtain, desk, cushion |
| Classic | Victorian (`victorian`) | 16 | 74 | −6 | −6 | −2 | −1 | coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, wall_art, decor, door, basin |
| Classic | Georgian (`georgian`) | 9 | 60 | −8 | −8 | −3 | −3 | coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, mirror, wall_art, decor, cushion, door, basin |
| Classic | Regency (`regency`) | 12 | 105 | −7 | −7 | −3 | −2 | rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, wall_art, decor, cushion, door, basin |
| Classic | Colonial (`colonial`) | 10 | 11 | −7 | −8 | −3 | −3 | rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, mirror, wall_art, decor, cushion, door, basin |
| Classic | Art Deco (`art_deco`) | 24 | 152 | −4 | −2 | −2 | −1 | side_table, curtain, bed, dining_table, dining_chair, desk, decor, cushion, basin |
| Classic | Art Nouveau (`art_nouveau`) | 5 | 64 | −9 | −6 | −4 | −1 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Classic | Postmodern (`postmodern`) | 3 | 15 | −10 | −8 | −4 | −3 | armchair, coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Classic | De Stijl (`de_stijl`) | 3 | 19 | −9 | −8 | −4 | −3 | armchair, coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, door, basin |
| Arabic and regional | Najdi modern (`najdi_modern`) | 4 | 16 | −10 | −8 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, basin |
| Arabic and regional | Hijazi modern (`hijazi_modern`) | 11 | 58 | −8 | −7 | −4 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, basin |
| Arabic and regional | Asiri (`asiri`) | 4 | 10 | −9 | −8 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, decor, cushion, door, basin |
| Arabic and regional | AlUla heritage (`alula`) | 4 | 8 | −9 | −8 | −5 | −3 | armchair, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Arabic and regional | Bedouin Sadu (`bedouin_sadu`) | 8 | 26 | −10 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Arabic and regional | Gulf modern (`gulf_modern`) | 31 | 144 | −3 | −5 | −3 | −2 | rug, curtain, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, cushion, basin |
| Arabic and regional | Emirati contemporary (`emirati`) | 3 | 19 | −10 | −7 | −5 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Arabic and regional | Arab contemporary (`arab_contemporary`) | 172 | 88 | ✓ | ✓ | −1 | ✓ | dining_chair |
| Arabic and regional | Omani (`omani`) | 9 | 131 | −9 | −6 | −4 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, dining_table, dining_chair, desk, wall_art, cushion, basin |
| Arabic and regional | Islamic modern (`islamic_modern`) | 8 | 64 | −7 | −6 | −4 | −2 | armchair, side_table, rug, curtain, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, cushion, basin |
| Arabic and regional | Andalusian (`andalusian`) | 5 | 55 | −8 | −7 | −4 | −2 | armchair, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Arabic and regional | Moroccan (`moroccan`) | 11 | 51 | −5 | −5 | −3 | −1 | armchair, rug, curtain, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, cushion, door, basin |
| Arabic and regional | Cairene (`cairene`) | 12 | 42 | −7 | −6 | −4 | −1 | coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, basin |
| Arabic and regional | Damascene (`damascene`) | 8 | 63 | −7 | −7 | −4 | −2 | rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Arabic and regional | Ottoman (`ottoman`) | 9 | 23 | −9 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, door, basin |
| Arabic and regional | Persian (`persian`) | 5 | 2 | −8 | −5 | −4 | −1 | armchair, coffee_table, side_table, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, wall_art, cushion, door, basin |
| Natural | Scandinavian (`scandinavian`) | 265 | 11 | ✓ | ✓ | ✓ | ✓ |  |
| Natural | Hygge (`hygge`) | 12 | 111 | −9 | −7 | −4 | −3 | armchair, coffee_table, side_table, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Natural | Lagom (`lagom`) | 104 | 104 | −3 | −2 | −1 | −2 | coffee_table, rug, mirror, cushion, basin |
| Natural | Nordic cabin (`nordic_cabin`) | 10 | 111 | −8 | −7 | −4 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, decor, cushion, door, basin |
| Natural | Japandi (`japandi`) | 106 | 150 | −3 | −3 | −2 | −2 | coffee_table, rug, ceiling_light, mirror, basin |
| Natural | Zen (`zen`) | 25 | 129 | −5 | −6 | −3 | −1 | side_table, rug, curtain, ceiling_light, nightstand, wardrobe, dining_chair, desk, mirror, cushion, door |
| Natural | Wabi-sabi (`wabi_sabi`) | 4 | 42 | −10 | −7 | −5 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Natural | Ryokan (`ryokan`) | 27 | 144 | −5 | −5 | −4 | −1 | coffee_table, rug, curtain, ceiling_light, nightstand, wardrobe, dining_table, dining_chair, desk, cushion, door, basin |
| Natural | Biophilic (`biophilic`) | 8 | 52 | −9 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, cushion, door, basin |
| Natural | Eco (`eco`) | 28 | 113 | −3 | −4 | −2 | −2 | coffee_table, curtain, bed, wardrobe, dining_table, dining_chair, desk, mirror, cushion, door, basin |
| Natural | Desert modern (`desert_modern`) | 10 | 39 | −6 | −7 | −5 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, door, basin |
| Natural | Boho (`boho`) | 163 | 5 | ✓ | ✓ | −2 | ✓ | dining_table, dining_chair, desk |
| Country and rustic | Modern farmhouse (`modern_farmhouse`) | 25 | 166 | −8 | −5 | −3 | −2 | armchair, coffee_table, side_table, rug, ceiling_light, bed, nightstand, dining_chair, mirror, wall_art, decor, cushion, basin |
| Country and rustic | Modern rustic (`modern_rustic`) | 26 | 100 | −6 | −6 | −3 | −2 | side_table, rug, curtain, ceiling_light, bed, nightstand, dining_chair, mirror, wall_art, cushion, basin |
| Country and rustic | Rustic (`rustic`) | 7 | 26 | −9 | −8 | −5 | −3 | armchair, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, door, basin |
| Country and rustic | French country (`french_country`) | 7 | 55 | −9 | −7 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, door, basin |
| Country and rustic | English country (`english_country`) | 5 | 2 | −9 | −8 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Country and rustic | Tuscan (`tuscan`) | 4 | 12 | −8 | −7 | −4 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, decor, cushion, door, basin |
| Country and rustic | Alpine chalet (`alpine_chalet`) | 1 | 3 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Country and rustic | Cottage (`cottage`) | 12 | 76 | −10 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, basin |
| Country and rustic | Shabby chic (`shabby_chic`) | 9 | 54 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Country and rustic | Cottagecore (`cottagecore`) | 1 | 42 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Coastal (`coastal`) | 7 | 108 | −8 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, cushion, door, basin |
| Coastal and resort | Coastal grandmother (`coastal_grandmother`) | 17 | 114 | −8 | −5 | −4 | −2 | armchair, coffee_table, side_table, rug, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Nautical (`nautical`) | 5 | 53 | −10 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, door, basin |
| Coastal and resort | Hamptons (`hamptons`) | 1 | 88 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Mediterranean (`mediterranean`) | 14 | 47 | −6 | −6 | −4 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, nightstand, wardrobe, dining_table, dining_chair, mirror, wall_art, basin |
| Coastal and resort | Santorini (`santorini`) | 5 | 21 | −8 | −7 | −3 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, cushion, door, basin |
| Coastal and resort | Riviera (`riviera`) | 1 | 26 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Tropical (`tropical`) | 2 | 38 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Coastal and resort | Balinese (`balinese`) | 5 | 37 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Maldivian resort (`maldivian_resort`) | 7 | 50 | −9 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, cushion, basin |
| Bold | Glam (`glam`) | 41 | 90 | −7 | −3 | −5 | −2 | side_table, rug, ceiling_light, lamp, dining_table, dining_chair, desk, storage, wall_art, decor, door, basin |
| Bold | Hollywood Regency (`hollywood_regency`) | 9 | 59 | −9 | −7 | −4 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, door, basin |
| Bold | Maximalist (`maximalist`) | 25 | 23 | −7 | −5 | −4 | −3 | coffee_table, side_table, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Bold | Retro fifties (`retro_50s`) | 2 | 0 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Retro seventies (`retro_70s`) | 2 | 19 | −10 | −8 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Memphis (`memphis`) | 1 | 0 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Pop art (`pop_art`) | 1 | 0 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Dark academia (`dark_academia`) | 10 | 61 | −7 | −7 | −3 | −2 | coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, mirror, wall_art, decor, cushion, door, basin |
| Bold | Gothic (`gothic`) | 1 | 47 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Moody modern (`moody_modern`) | 50 | 98 | −7 | −2 | −2 | −1 | armchair, coffee_table, side_table, rug, curtain, dining_chair, decor, cushion, basin |
| Bold | Industrial (`industrial`) | 38 | 63 | −6 | −4 | −1 | −2 | coffee_table, side_table, rug, curtain, nightstand, mirror, wall_art, cushion, basin |
| Bold | Eclectic (`eclectic`) | 3 | 24 | −9 | −6 | −4 | −2 | armchair, coffee_table, side_table, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Loft (`loft`) | 54 | 100 | −5 | −2 | −1 | −1 | coffee_table, side_table, rug, curtain, cushion, basin |
| Bold | Urban modern (`urban_modern`) | 42 | 89 | −6 | −2 | −3 | −1 | armchair, coffee_table, side_table, rug, ceiling_light, dining_chair, decor, basin |
| World | Chinoiserie (`chinoiserie`) | 3 | 0 | −10 | −8 | −5 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door |
| World | Korean hanok (`korean_hanok`) | 16 | 120 | −7 | −6 | −3 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, nightstand, wardrobe, dining_table, desk, mirror, cushion, door, basin |
| World | Thai contemporary (`thai_contemporary`) | 6 | 14 | −10 | −8 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Indian Mughal (`indian_mughal`) | 1 | 13 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Mexican hacienda (`hacienda`) | 7 | 22 | −11 | −7 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| World | Spanish revival (`spanish_revival`) | 3 | 20 | −11 | −7 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| World | Southwestern (`southwestern`) | 2 | 15 | −10 | −7 | −4 | −3 | armchair, coffee_table, side_table, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | African tribal (`african_tribal`) | 1 | 46 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Safari (`safari`) | 5 | 24 | −10 | −8 | −5 | −3 | armchair, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Afro modern (`afro_modern`) | 3 | 17 | −10 | −7 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
