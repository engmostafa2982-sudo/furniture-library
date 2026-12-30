# Site-style coverage and gaps

Each of the 911 pieces is tagged with the site styles it fits as it is (**core**) and those it serves after a change of finish or fabric (**works**). The tags come from tools/site_style_tags.py (rules on library style, design family, name, materials and colours) plus hand overrides in catalogue/site_style_overrides.json after a visual review.

A room counts as ready in a style when every essential slot has at least one core piece in that style.

| Family | Style | Core | Works | Living | Bedroom | Dining | Bath | Missing core slots |
|---|---|---|---|---|---|---|---|---|
| Modern | Modern (`modern`) | 778 | 24 | ✓ | ✓ | ✓ | ✓ |  |
| Modern | Contemporary (`contemporary`) | 545 | 66 | ✓ | ✓ | ✓ | ✓ |  |
| Modern | Monochrome (`monochrome`) | 316 | 26 | ✓ | ✓ | ✓ | ✓ |  |
| Modern | Futuristic (`futuristic`) | 73 | 169 | −6 | −4 | −4 | ✓ | rug, curtain, nightstand, wardrobe, dining_table, dining_chair, desk, storage, wall_art, decor, cushion |
| Modern | Minimalist (`minimalist`) | 104 | 299 | −2 | −1 | −1 | −1 | coffee_table, rug, basin |
| Modern | Warm minimalism (`warm_minimalism`) | 371 | 67 | ✓ | ✓ | ✓ | ✓ |  |
| Modern | Organic modern (`organic_modern`) | 94 | 271 | −3 | −3 | −1 | ✓ | curtain, ceiling_light, wardrobe, wall_art, door |
| Modern | Modern luxury (`modern_luxury`) | 150 | 187 | −1 | −1 | −1 | ✓ | rug, desk |
| Modern | Quiet luxury (`quiet_luxury`) | 60 | 181 | −5 | −5 | −3 | −1 | rug, curtain, ceiling_light, wardrobe, dining_table, desk, mirror, wall_art, cushion, door |
| Modern | Hotel luxe (`hotel_luxe`) | 69 | 286 | −6 | −4 | −3 | −3 | rug, curtain, lamp, dining_table, desk, storage, mirror, wall_art, cushion, basin |
| Modern | Mid-century modern (`mid_century`) | 101 | 121 | −5 | −2 | −1 | ✓ | rug, curtain, wall_art, decor, cushion, door |
| Modern | Bauhaus (`bauhaus`) | 48 | 255 | −8 | −6 | −2 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, mirror, wall_art, cushion, basin |
| Modern | Brutalist (`brutalist`) | 35 | 112 | −4 | −5 | −2 | −1 | rug, curtain, nightstand, wardrobe, dining_chair, desk, mirror, wall_art, cushion, door |
| Classic | Classic (`classic`) | 89 | 106 | −3 | −1 | −1 | ✓ | coffee_table, curtain, dining_chair, cushion |
| Classic | Neoclassic (`neoclassic`) | 279 | 6 | ✓ | ✓ | ✓ | ✓ |  |
| Classic | Transitional (`transitional`) | 21 | 161 | −8 | −5 | −4 | −3 | coffee_table, side_table, curtain, ceiling_light, lamp, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, basin |
| Classic | French Parisian (`french_parisian`) | 5 | 59 | −10 | −7 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Classic | Baroque (`baroque`) | 21 | 33 | −4 | −4 | −1 | −2 | coffee_table, rug, curtain, lamp, nightstand, desk, door, basin |
| Classic | Rococo (`rococo`) | 8 | 20 | −9 | −7 | −3 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, dining_table, desk, mirror, wall_art, decor, cushion, door, basin |
| Classic | Empire (`empire`) | 21 | 114 | −7 | −3 | −1 | −1 | armchair, coffee_table, rug, curtain, wardrobe, wall_art, decor, cushion, door, basin |
| Classic | Italian classic (`italian_classic`) | 50 | 144 | −3 | −2 | −1 | ✓ | rug, curtain, desk, cushion |
| Classic | Victorian (`victorian`) | 16 | 74 | −6 | −6 | −2 | −1 | coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, wall_art, decor, door, basin |
| Classic | Georgian (`georgian`) | 9 | 60 | −8 | −8 | −3 | −3 | coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, mirror, wall_art, decor, cushion, door, basin |
| Classic | Regency (`regency`) | 12 | 105 | −7 | −7 | −3 | −2 | rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, wall_art, decor, cushion, door, basin |
| Classic | Colonial (`colonial`) | 10 | 11 | −7 | −8 | −3 | −3 | rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, mirror, wall_art, decor, cushion, door, basin |
| Classic | Art Deco (`art_deco`) | 24 | 197 | −4 | −2 | −2 | −1 | side_table, curtain, bed, dining_table, dining_chair, desk, decor, cushion, basin |
| Classic | Art Nouveau (`art_nouveau`) | 5 | 108 | −9 | −6 | −4 | −1 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Classic | Postmodern (`postmodern`) | 3 | 27 | −10 | −8 | −4 | −3 | armchair, coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Classic | De Stijl (`de_stijl`) | 5 | 129 | −9 | −8 | −4 | −3 | armchair, coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, door, basin |
| Arabic and regional | Najdi modern (`najdi_modern`) | 17 | 26 | −7 | −6 | −4 | −1 | armchair, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, basin |
| Arabic and regional | Hijazi modern (`hijazi_modern`) | 11 | 87 | −8 | −7 | −4 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, basin |
| Arabic and regional | Asiri (`asiri`) | 12 | 10 | −6 | −6 | −4 | −2 | armchair, rug, curtain, ceiling_light, lamp, bed, wardrobe, dining_table, dining_chair, desk, cushion, door, basin |
| Arabic and regional | AlUla heritage (`alula`) | 13 | 9 | −5 | −6 | −2 | −2 | armchair, rug, curtain, bed, nightstand, wardrobe, dining_chair, desk, mirror, wall_art, cushion, door, basin |
| Arabic and regional | Bedouin Sadu (`bedouin_sadu`) | 16 | 29 | −8 | −8 | −5 | −3 | armchair, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Arabic and regional | Gulf modern (`gulf_modern`) | 39 | 224 | −2 | −4 | −3 | −1 | rug, curtain, nightstand, wardrobe, dining_table, dining_chair, desk, basin |
| Arabic and regional | Emirati contemporary (`emirati`) | 11 | 30 | −6 | −5 | −3 | −1 | armchair, rug, curtain, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Arabic and regional | Arab contemporary (`arab_contemporary`) | 192 | 172 | ✓ | ✓ | −1 | ✓ | dining_chair |
| Arabic and regional | Omani (`omani`) | 12 | 174 | −7 | −4 | −3 | −1 | armchair, coffee_table, side_table, rug, curtain, bed, nightstand, dining_table, dining_chair, desk, wall_art, cushion, basin |
| Arabic and regional | Islamic modern (`islamic_modern`) | 8 | 70 | −7 | −6 | −4 | −2 | armchair, side_table, rug, curtain, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, cushion, basin |
| Arabic and regional | Andalusian (`andalusian`) | 5 | 71 | −8 | −7 | −4 | −2 | armchair, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Arabic and regional | Moroccan (`moroccan`) | 11 | 51 | −5 | −5 | −3 | −1 | armchair, rug, curtain, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, cushion, door, basin |
| Arabic and regional | Cairene (`cairene`) | 12 | 53 | −7 | −6 | −4 | −1 | coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, basin |
| Arabic and regional | Damascene (`damascene`) | 8 | 74 | −7 | −7 | −4 | −2 | rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, wall_art, decor, cushion, door, basin |
| Arabic and regional | Ottoman (`ottoman`) | 9 | 23 | −9 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, door, basin |
| Arabic and regional | Persian (`persian`) | 5 | 2 | −8 | −5 | −4 | −1 | armchair, coffee_table, side_table, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, wall_art, cushion, door, basin |
| Natural | Scandinavian (`scandinavian`) | 293 | 6 | ✓ | ✓ | ✓ | ✓ |  |
| Natural | Hygge (`hygge`) | 14 | 121 | −9 | −7 | −4 | −3 | armchair, coffee_table, side_table, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Natural | Lagom (`lagom`) | 104 | 112 | −3 | −2 | −1 | −2 | coffee_table, rug, mirror, cushion, basin |
| Natural | Nordic cabin (`nordic_cabin`) | 11 | 119 | −8 | −7 | −4 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, decor, cushion, door, basin |
| Natural | Japandi (`japandi`) | 123 | 207 | −3 | −3 | −2 | −2 | coffee_table, rug, ceiling_light, mirror, basin |
| Natural | Zen (`zen`) | 39 | 179 | −3 | −5 | −2 | −1 | curtain, ceiling_light, nightstand, wardrobe, dining_chair, desk, mirror, cushion, door |
| Natural | Wabi-sabi (`wabi_sabi`) | 7 | 62 | −10 | −7 | −4 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Natural | Ryokan (`ryokan`) | 39 | 188 | −4 | −4 | −3 | −1 | coffee_table, rug, curtain, nightstand, wardrobe, dining_table, dining_chair, desk, cushion, door, basin |
| Natural | Biophilic (`biophilic`) | 8 | 52 | −9 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, cushion, door, basin |
| Natural | Eco (`eco`) | 28 | 157 | −3 | −4 | −2 | −2 | coffee_table, curtain, bed, wardrobe, dining_table, dining_chair, desk, mirror, cushion, door, basin |
| Natural | Desert modern (`desert_modern`) | 12 | 60 | −6 | −7 | −4 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_chair, desk, storage, mirror, door, basin |
| Natural | Boho (`boho`) | 163 | 6 | ✓ | ✓ | −2 | ✓ | dining_table, dining_chair, desk |
| Country and rustic | Modern farmhouse (`modern_farmhouse`) | 31 | 208 | −6 | −4 | −2 | −2 | armchair, coffee_table, side_table, rug, bed, nightstand, dining_chair, mirror, decor, cushion, basin |
| Country and rustic | Modern rustic (`modern_rustic`) | 26 | 147 | −6 | −6 | −3 | −2 | side_table, rug, curtain, ceiling_light, bed, nightstand, dining_chair, mirror, wall_art, cushion, basin |
| Country and rustic | Rustic (`rustic`) | 7 | 27 | −9 | −8 | −5 | −3 | armchair, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, door, basin |
| Country and rustic | French country (`french_country`) | 8 | 55 | −8 | −6 | −4 | −3 | coffee_table, side_table, rug, curtain, lamp, bed, nightstand, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, door, basin |
| Country and rustic | English country (`english_country`) | 5 | 2 | −9 | −8 | −5 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Country and rustic | Tuscan (`tuscan`) | 4 | 13 | −8 | −7 | −4 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, decor, cushion, door, basin |
| Country and rustic | Alpine chalet (`alpine_chalet`) | 1 | 3 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Country and rustic | Cottage (`cottage`) | 12 | 80 | −10 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, basin |
| Country and rustic | Shabby chic (`shabby_chic`) | 9 | 58 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Country and rustic | Cottagecore (`cottagecore`) | 1 | 42 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Coastal (`coastal`) | 7 | 113 | −8 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, cushion, door, basin |
| Coastal and resort | Coastal grandmother (`coastal_grandmother`) | 20 | 119 | −8 | −5 | −4 | −2 | armchair, coffee_table, side_table, rug, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Nautical (`nautical`) | 5 | 54 | −10 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, cushion, door, basin |
| Coastal and resort | Hamptons (`hamptons`) | 1 | 93 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Mediterranean (`mediterranean`) | 14 | 64 | −6 | −6 | −4 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, nightstand, wardrobe, dining_table, dining_chair, mirror, wall_art, basin |
| Coastal and resort | Santorini (`santorini`) | 7 | 32 | −8 | −6 | −3 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, cushion, door, basin |
| Coastal and resort | Riviera (`riviera`) | 1 | 34 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Tropical (`tropical`) | 2 | 38 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| Coastal and resort | Balinese (`balinese`) | 6 | 43 | −10 | −7 | −5 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Coastal and resort | Maldivian resort (`maldivian_resort`) | 7 | 50 | −9 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, decor, cushion, basin |
| Bold | Glam (`glam`) | 41 | 101 | −7 | −3 | −5 | −2 | side_table, rug, ceiling_light, lamp, dining_table, dining_chair, desk, storage, wall_art, decor, door, basin |
| Bold | Hollywood Regency (`hollywood_regency`) | 9 | 64 | −9 | −7 | −4 | −3 | coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, mirror, wall_art, decor, cushion, door, basin |
| Bold | Maximalist (`maximalist`) | 25 | 23 | −7 | −5 | −4 | −3 | coffee_table, side_table, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
| Bold | Retro fifties (`retro_50s`) | 3 | 0 | −10 | −7 | −5 | −2 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Retro seventies (`retro_70s`) | 4 | 20 | −9 | −7 | −4 | −2 | coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Memphis (`memphis`) | 1 | 0 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Pop art (`pop_art`) | 1 | 0 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Dark academia (`dark_academia`) | 52 | 149 | −4 | −5 | −1 | −1 | rug, curtain, bed, nightstand, wardrobe, wall_art, cushion, door, basin |
| Bold | Gothic (`gothic`) | 3 | 67 | −11 | −7 | −4 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Moody modern (`moody_modern`) | 57 | 156 | −7 | −2 | −1 | −1 | armchair, coffee_table, side_table, rug, curtain, decor, cushion, basin |
| Bold | Industrial (`industrial`) | 69 | 170 | −5 | −4 | −1 | −2 | coffee_table, rug, curtain, nightstand, mirror, wall_art, cushion, basin |
| Bold | Eclectic (`eclectic`) | 3 | 24 | −9 | −6 | −4 | −2 | armchair, coffee_table, side_table, curtain, ceiling_light, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| Bold | Loft (`loft`) | 82 | 211 | −4 | −2 | −1 | −1 | coffee_table, rug, curtain, cushion, basin |
| Bold | Urban modern (`urban_modern`) | 45 | 173 | −6 | −2 | −3 | −1 | armchair, coffee_table, side_table, rug, ceiling_light, dining_chair, decor, basin |
| World | Chinoiserie (`chinoiserie`) | 3 | 4 | −10 | −8 | −5 | −2 | armchair, coffee_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door |
| World | Korean hanok (`korean_hanok`) | 19 | 161 | −6 | −5 | −2 | −2 | armchair, coffee_table, side_table, rug, curtain, nightstand, wardrobe, dining_table, desk, mirror, cushion, door, basin |
| World | Thai contemporary (`thai_contemporary`) | 14 | 15 | −8 | −7 | −2 | −2 | coffee_table, side_table, rug, curtain, ceiling_light, bed, nightstand, wardrobe, mirror, wall_art, decor, cushion, door, basin |
| World | Indian Mughal (`indian_mughal`) | 1 | 16 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Mexican hacienda (`hacienda`) | 7 | 24 | −11 | −7 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| World | Spanish revival (`spanish_revival`) | 3 | 20 | −11 | −7 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, basin |
| World | Southwestern (`southwestern`) | 2 | 15 | −10 | −7 | −4 | −3 | armchair, coffee_table, side_table, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | African tribal (`african_tribal`) | 1 | 46 | −11 | −8 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Safari (`safari`) | 5 | 24 | −10 | −8 | −5 | −3 | armchair, side_table, rug, curtain, ceiling_light, lamp, bed, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, cushion, door, basin |
| World | Afro modern (`afro_modern`) | 3 | 17 | −10 | −7 | −5 | −3 | armchair, coffee_table, side_table, rug, curtain, ceiling_light, lamp, nightstand, wardrobe, dining_table, dining_chair, desk, storage, mirror, wall_art, decor, door, basin |
