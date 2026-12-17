# CARD-LOOK-RESEARCH - how Yu-Gi-Oh! and Pokemon cards are built, and what our cards take

Read date: 2026-12-17. Master's words of 17 Dec 2026: "the floating cards need an update. Make
them wider and more like Yu-Gi-Oh or Pokemon cards, and make them look nice." This page is the
research step before the floating-card redesign. It reads published guides and Roblox Creator
documentation; no Roblox game was opened live from this cloud chat, so the Roblox game rows
below are what those guides and pages describe, not a screen measured here. The numbers this
page turns into are in `docs/CARD-UI-SPEC.md` section 13 and in
`projects/hidden-gems-beta/src/shared/CardArt.luau`.

## 1. Pokemon TCG

Sources (read 2026-12-17): [Zukan, How to read a Pokemon card](https://getzukan.com/academy/guides/how-to-read-a-pokemon-card);
[TCG Protectors, 2025 Pokemon Card Anatomy & Rarity Guide](https://tcgprotectors.com/blogs/pokemon-blog/pokemon-card-anatomy-rarity-guide)
(updated 7 Oct 2026 for the Mega Evolution layout); [MyDex TCG, How to Read Pokemon Cards](https://www.mydextcg.com/blog/how-to-read-pokemon-cards-complete-anatomy-guide)
(checked 27 Aug 2026, expanded 9 Oct 2026); [GetCardex, How to Read a Pokemon Card](https://getcardex.app/guides/how-to-read-a-pokemon-card)
(17 Sep 2026); [UltraBall, How to Read a Pokemon Card](https://ultraball.com/guides/how-to-read-a-pokemon-card)
(8 Dec 2026); [TurnZero HQ, How to Read a Pokemon Card](https://turnzerohq.com/pokemon/how-to-read-a-pokemon-card)
(27 Sep 2026); [PokeMasters, How to Read a Pokemon Card](https://pokemasterstcg.com/article/147-how-to-read-a-pokemon-card)
(22 Jun 2026); [TechTroTree, How to Read a Pokemon Card](https://techtrotree.co.uk/guides/how-to-read-a-pokemon-card)
(16 Oct 2026).

| part | where it sits | what the guides say it does |
|---|---|---|
| border / frame | all around the card | frames the whole face and separates it from the table or screen behind it |
| stage, name, HP, type | top band: stage + name top left, HP + type symbol top right | the first line read; HP is the one big number, type is a coloured symbol |
| art window | upper middle, under the title band | the artwork, the largest single area of the card |
| ability and attacks | middle, under the artwork | a framed text area: ability name in colour, then each attack with energy cost, attack name, damage and effect |
| weakness, resistance, retreat cost | a row along the bottom of the text box | the small stat strip that reads at a glance |
| species bar | a thin line under the artwork on modern cards | Pokedex number, category, height and weight; flavour, no rules |
| rarity symbol, set code, collector number, regulation mark | bottom small print, bottom left | the rarity is a **symbol** (circle, diamond, star) plus colour and finish, not only a colour |

Rarity shine: TCG Protectors (7 Oct 2026) lists the 2026 symbols as circle Common, diamond
Uncommon, star Rare, black double star Double Rare, silver double star Ultra Rare, one gold
star Illustration Rare, two gold stars Special Illustration Rare and three gold stars Hyper
Rare. The shine itself is a printed finish on the card: a holographic picture (holo), the
reverse-holo pattern, textured full art and gold stars for the top rarities. The layout does
not change shape with rarity: the symbol and the finish carry the rarity.

Read order: top to bottom (name/HP/type -> art -> attacks -> stat strip -> small print).

## 2. Yu-Gi-Oh!

Sources (read 2026-12-17): [Yugipedia, Card layout](https://yugipedia.com/wiki/Card_layout),
[Yugipedia, Rarity](https://yugipedia.com/wiki/Rarity), [Yugipedia, Ultimate Rare](https://yugipedia.com/wiki/Ultimate_Rare)
and [Yugipedia, Secret Rare](https://yugipedia.com/wiki/Secret_Rare);
[Zukan, How to read Yu-Gi-Oh! cards](https://getzukan.com/academy/guides/how-to-read-yugioh-cards)
(11 Nov 2026); [TurnZero HQ, How to Read a Yu-Gi-Oh! Card](https://turnzerohq.com/yugioh/how-to-read-a-yugioh-card)
(27 Sep 2026); [Misprint.com, How to Read a Yu-Gi-Oh Card](https://www.misprint.com/posts/how-to-read-a-yugioh-card)
(25 Jun 2026); [CollectorDream, Yu-Gi-Oh! Card Rarities Explained](https://collectordream.com/blog/yu-gi-oh-card-rarities-explained)
(29 Oct 2026); [rip.fan, Yu-Gi-Oh! Rarities Explained](https://rip.fan/guides/yu-gi-oh-rarities-explained)
(11 Oct 2026).

| part | where it sits | what the guides say it does |
|---|---|---|
| frame | the whole card around art and text | its colour names the card type; one frame shape, many colours |
| name bar | a bar across the top | the card name starts at the left |
| attribute symbol | round icon at the top right of the name bar | one of seven attributes; works at a glance |
| level / rank stars | a row under the name, right aligned for Level | the level as repeated small symbols; Xyz rank sits left |
| artwork | a boxed window with a card image border | the art sits inside its own bordered window |
| card number and edition | a short strip just under the artwork | set code, edition and card number |
| type line + text box | top of the bordered description box, then the effect or flavour text | the first line is the type; the rest is the effect or lore |
| ATK / DEF | bottom right of the text box | the two numbers in a stat strip at the bottom |
| passcode, copyright, hologram | bottom edge | small print under the stat strip |

Rarity shine: CollectorDream (29 Oct 2026) and rip.fan (11 Oct 2026) describe the finish
ladder. Common has no foil. Rare has a silver foil name. Super Rare has a holofoil artwork
(modern ones also foil the level and attribute icons). Ultra Rare adds a gold foil name.
Secret Rare adds rainbow foil on the name and a diagonal foil pattern on the artwork.
Ultimate Rare is embossed with a raised 3D varnish. Ghost Rare has silver-ish art with a
ghostly look. Starlight Rare lays a lattice holo over almost the whole card, border
included. The frame shape stays the same; the finish and the name treatment carry the rarity.

Read order: frame -> name bar -> attribute and level -> art window -> card number strip ->
type line and text box -> ATK/DEF -> bottom small print.

## 3. Roblox card and inventory games

Sources read 2026-12-17: [RbxUiStudio game notes: Pet Simulator 99](https://github.com/MarkRuiz00/RbxUiStudio/blob/main/juegos/pet-simulator-99.md)
and [the same repo's game index](https://github.com/MarkRuiz00/RbxUiStudio/blob/main/juegos/README.md);
[Playqub, Roblox Card Pack Games](https://playqub.it/blog/roblox-card-pack-games) (11 Nov 2026);
[TCG Shop DB, The card display object](https://tcgshopdb.com/entries/the-card-display-object);
[Roblox, Pet Simulator Shop GUI example](https://robloxguimaker.dev/examples/pet-simulator-shop-gui);
[Telamon: Card Shop Simulator](https://www.roblox.com/games/74057093569146/Telamon-Card-Shop-Simulator)
and [Card Collectors](https://www.roblox.com/games/96682842174906/Card-Collectors) game pages.
The older screens in `docs/CARD-UI-RULES.md` (Fisch, Pet Simulator 99, Anime Vanguards, Sol's
RNG, Grow a Garden, Clash Royale, Marvel Snap) are still the measured reference for tile
density and text size and were re-read for this page.

| source | pattern worth taking |
|---|---|
| Pet Simulator 99 notes | a collectible tile shows the **object first**, with the count/value in a corner; the tooltip card repeats the name and prints the rarity in colour |
| RbxUiStudio game index | "the same rarity ladder everywhere": one rarity language across the inventory, the tooltip and the shop; cards in the grid share one template |
| Playqub card-pack survey (39 games, Nov 2026) | Roblox card games borrow booster packs, binders, shinies and graded slabs; rarity tiers (common up to secret/void) are the main hook, and most games add a rarer version of the same card |
| TCG Shop DB card display | a card is built from separate pieces: a centre frame, a border, an art background and a description background, fade bars and text on the face |
| Roblox UI docs | `UIStroke` gives a border with adjustable thickness and `ApplyStrokeMode = Border`; `UICorner` rounds corners and turns a box into a pill past half its short side; `UIAspectRatioConstraint` keeps a ratio fixed |

Roblox's own Creator Hub pages used for the UI limits:
[UI appearance modifiers](https://create.roblox.com/docs/ui/appearance-modifiers),
[Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers),
[UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner.md).

## 4. What all the references agree on: six parts of a card

1. **Frame** - one continuous border around the whole object. It is the same rounded shape
   for every card; rarity changes a strip, a symbol or a finish, not the outline.
2. **Art window** - a boxed window in the upper part with its own edge, and a large area.
3. **Title bar** - a solid bar at the top that carries the name in the heaviest type.
4. **Rarity or type strip** - a thin solid strip that names the rank or the type, with a
   colour and a shape or symbol so it survives colour blindness and a compressed video.
5. **Stats** - a solid row or box with the numbers at a glance (level, HP, ATK/DEF).
6. **Text box / description page** - a framed text area for the ability, plus the expanded
   page under the card when it is opened.

## 5. What we take to Hidden Gems, at 96 x 140

Master asked for wider cards. A real Yu-Gi-Oh! card is about **59 x 86 mm (0.686 width over
height)** and a Pokemon card is about **63 x 88 mm (0.716)**. Our old card face was 72 x 130
(**0.554**), which is why it read as a thin tile. The new card face is **96 x 140 (0.686)**:
the same height category, 24 px wider, on the Yu-Gi-Oh! ratio and close to Pokemon. The
collection grid drops to **two columns at 320 px** (2 x 96 + 6 = 198 px inside the 296 px
area) instead of three thin columns; 3 columns fit at 360 px and wider, 4 at 480 px, 5 at
568 px. A card never scales under its design size.

| card part | our design at 96 x 140 | bible check |
|---|---|---|
| **frame** | card face `#362F28`, 2 px rim `#6E675C`, 1 px inner hairline `#171310`, 8 px corner | one rounded shape for every girl; no gold, no purple frame, no rainbow, no halo |
| **Title bar** | 84 x 32 at 6, 6, solid `#2A2420` with a 1 px rule at y 37; name 16 / 14 / 13 px `BuilderSansBold` in a 76 x 32 row at 10, 6, wrapped, measured, never cut | name still 16 px first, 12 px floor |
| **Art window** | 84 x 50 at 6, 40 with a 1 px edge; her drawn face, crest and the uploaded picture layer unchanged; a 54 x 50 portrait stage keeps her face from stretching | the same art as before, fallback face still drawn under the picture |
| **Rarity strip** | 84 x 14 at 6, 91, solid `#191614`; rarity word 12 px `BuilderSans` in the rank colour; static 1 px `Rarity shine` line at 6, 91 in the rank colour (35% transparent) | subtle rarity cue: band + token + word + static top line; no distinct frame shapes |
| **Stats** | inside the text box: `LV n` and `BOND p%` at 12 px `BuilderSansExtraBold` `#CEC6BA` on its bottom row | 12 px smallest label, fixed size, never `TextScaled` |
| **Text box** | 84 x 28 at 6, 106, solid `#131110` with a 1 px border; ability name 12 px `BuilderSansBold` on the first row, stats on the second | reads like a Yu-Gi-Oh! effect box; full sentence stays on the description page |
| **rarity cue** | 3 px rank edge band at 6, 6 (84 x 128 area height 128), 10 x 10 shape token at 80, 40 on the art corner, rarity word, static shine line | no gold, no purple frame, no rainbow foil, no halo, no animated effect |
| **Description page** | `CardArt.page`: 2 px rim, title bar with rank band, ability pill, framed description box, stat strip (facts + `LV n - BOND p%`), heritage line | expanded description sits under the card; no new colours |

Rarity shine, the Hidden Gems way: the real games use foil, gold names, rainbow foil and
lattice holo for top rarities. Our card bible bans gold, purple frames, rainbow and halos,
so we take only the **placement** of the finish: a static 1 px highlight line along the top
of the rarity strip in the girl's rank colour, at 35% transparency. It has one shape, no
animation, no gradient, no extra frame and works for every rarity. The rank cue stays the
three approved pieces: 3 px band, shape token, rarity word.

Roblox UI limits checked for this build: `UIStroke` with `ApplyStrokeMode = Border` for the
rim and box edges, `UICorner` at 8 px (well under half of the 96 px width, so it stays a
rounded rectangle), and no `UIAspectRatioConstraint` because the design itself carries the
96 x 140 ratio.

## 6. Sources (all read 2026-12-17)

- Pokemon TCG anatomy and rarity: https://getzukan.com/academy/guides/how-to-read-a-pokemon-card ;
  https://tcgprotectors.com/blogs/pokemon-blog/pokemon-card-anatomy-rarity-guide ;
  https://www.mydextcg.com/blog/how-to-read-pokemon-cards-complete-anatomy-guide ;
  https://getcardex.app/guides/how-to-read-a-pokemon-card ;
  https://ultraball.com/guides/how-to-read-a-pokemon-card ;
  https://turnzerohq.com/pokemon/how-to-read-a-pokemon-card ;
  https://pokemasterstcg.com/article/147-how-to-read-a-pokemon-card ;
  https://techtrotree.co.uk/guides/how-to-read-a-pokemon-card ;
  https://support.pokemon.com/hc/en-us/articles/360001025274-How-do-I-use-the-Trading-Card-Game-database
- Yu-Gi-Oh! layout and rarity shine: https://yugipedia.com/wiki/Card_layout ;
  https://yugipedia.com/wiki/Card_text ; https://yugipedia.com/wiki/Rarity ;
  https://yugipedia.com/wiki/Ultimate_Rare ; https://yugipedia.com/wiki/Secret_Rare ;
  https://getzukan.com/academy/guides/how-to-read-yugioh-cards ;
  https://turnzerohq.com/yugioh/how-to-read-a-yugioh-card ;
  https://www.misprint.com/posts/how-to-read-a-yugioh-card ;
  https://collectordream.com/blog/yu-gi-oh-card-rarities-explained ;
  https://rip.fan/guides/yu-gi-oh-rarities-explained ;
  https://samuraiswordtokyo.com/blogs/news/how-to-read-japanese-yugioh-cards
- Roblox card and inventory games: https://github.com/MarkRuiz00/RbxUiStudio/blob/main/juegos/pet-simulator-99.md ;
  https://github.com/MarkRuiz00/RbxUiStudio/blob/main/juegos/README.md ;
  https://playqub.it/blog/roblox-card-pack-games ;
  https://tcgshopdb.com/entries/the-card-display-object ;
  https://robloxguimaker.dev/examples/pet-simulator-shop-gui ;
  https://www.roblox.com/games/74057093569146/Telamon-Card-Shop-Simulator ;
  https://www.roblox.com/games/96682842174906/Card-Collectors
- Our earlier measured reference: `docs/CARD-UI-RULES.md` (Fisch, Pet Simulator 99, Anime
  Vanguards, Sol's RNG, Grow a Garden, Clash Royale, Marvel Snap)
- Roblox UI docs: https://create.roblox.com/docs/ui/appearance-modifiers ;
  https://create.roblox.com/docs/ui/size-modifiers ;
  https://create.roblox.com/docs/reference/engine/classes/UICorner.md

## 7. Card look pass 2 - what we took on the second read (2026-12-17)

Read again for Master's card look job (framed card, plate, layout, text page, colors; not the
portrait art). New sources checked this pass: [Out of Games, Yu-Gi-Oh! Card Anatomy 101](https://outof.games/realms/yugioh/guides/146-understanding-how-yu-gi-oh-cards-are-laid-out-card-anatomy-101),
[Zukan, How to read Yu-Gi-Oh! cards](https://getzukan.com/academy/guides/how-to-read-yugioh-cards),
[TCG Protectors, Pokemon Card Anatomy & Rarity](https://tcgprotectors.com/blogs/pokemon-blog/pokemon-card-anatomy-rarity-guide),
[MyDex TCG, How to Read Pokemon Cards](https://www.mydextcg.com/blog/how-to-read-pokemon-cards-complete-anatomy-guide),
[Roblox, UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design),
[Roblox Omniskills, rbx-ui-inventory](https://github.com/blushneybusiness-glitch/roblox-omniskills/blob/main/skills/rbx-ui-inventory/SKILL.md),
[Roblox GUI Maker, Pet Simulator Shop GUI](https://robloxguimaker.dev/examples/pet-simulator-shop-gui),
[Andres Pisso, Roblox game UI system](https://byandresfe.com/case/roblox-game-ui-system),
[Elytra Studios, Anime Card Infinity](https://elytrastudios.com/portfolio/Anime-Card-Infinity).

| what the TCG cards do | what our card does now |
|---|---|
| read top to bottom: name bar -> art window -> type/rarity strip -> effect text -> stat line | 96 x 140 face: 84 x 32 title bar at 6, 6, 84 x 50 art window at 6, 40, 84 x 14 rarity strip at 6, 91, 84 x 28 text box at 6, 106, stat row inside |
| the art box has its own border inside the outer frame | 1 px Art edge + 2 px Art inset + 1 px floor + four static Art corner brackets in neutral stone inside the 84 x 50 window |
| one frame shape for the whole set; rarity is a symbol, strip and finish, never a new outline | one 8 px rounded frame, 2 px rim, 1 px hairline; rank stays 3 px band + 10 x 10 shape token + rarity word + one static shine line; no gold, no purple frame, no rainbow, no halo |
| a card is an object in a binder or on a table, not a loose tile | the collection grid puts a dark Card mount sleeve behind each 96 x 140 card (2 px reveal each side, 6 px grid gap leaves 2 px between mounts); the leading girl gets a 2 px cream rim, all other mounts keep a 1 px stone rim |
| tapping a collectible shows a detail panel: card first, then the description and stats | tap a card to flip open the framed detail panel: her full card sits above `CardArt.page` at an 8 px gap, inside a scrollable stone panel; 320 px uses a 128 px wide card (never under the 96 px design width), 720 px uses 188 px; close button, tap outside and Escape close it |
| inventory grids keep one reusable template and clear touch targets | the grid stays 2 columns at 320 px on full 96 x 140 cells; cards are never scaled under design size; the companion card stays hidden by default and B toggles it |

The detail layout uses `detailMetrics(viewW, viewH)`: at 320 x 568 the panel is 296 x 544, the card is 128 x 187 and the page is 268 x 280 (page bond line 12.6 px tall, at or above the 12 px floor); at 720 x 1024 the panel is 420 x 700, the card is 188 x 274 and the page is 392 x 333. Both fit without card/page overlap; shorter screens scroll inside the panel instead of shrinking text or cards.
