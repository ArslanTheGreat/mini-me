# CARD-LOOK-RESEARCH — what makes a card read as a real card

Read date: 2026-12-17. Master's words: "maybe that chat can make the card look better not the
picture of the girl but like how the card looks" and "the card is too thin idk maybe look more
like a Pokemon or yugioh or u could do research into games on roblox and come up wit something".

This page is the research step before the card look redesign. It reads published guides and
Roblox Creator documentation; no Roblox game was opened live from this cloud chat, so the
Roblox game rows below are what those guides and pages describe, not a screen measured here.
The number each rule turns into is in `docs/CARD-UI-SPEC.md` section 12 and in
`projects/hidden-gems-beta/src/shared/CardArt.luau`.

## 1. Pokemon TCG

Sources: [Zukan, How to read a Pokemon card](https://getzukan.com/academy/guides/how-to-read-a-pokemon-card)
(read 2026-12-17); [MyDex TCG, How to Read Pokemon Cards](https://www.mydextcg.com/blog/how-to-read-pokemon-cards-complete-anatomy-guide);
[TCG Protectors, Pokemon Card Anatomy & Rarity Guide](https://tcgprotectors.com/blogs/pokemon-blog/pokemon-card-anatomy-rarity-guide);
[PokeMasters, How to Read a Pokemon Card](https://pokemasterstcg.com/article/147-how-to-read-a-pokemon-card);
[Pokemon Support, Trading Card Game database](https://support.pokemon.com/hc/en-us/articles/360001025274-How-do-I-use-the-Trading-Card-Game-database).

| part | where it sits | what the guides say it does |
|---|---|---|
| border / frame | all around the card | frames the whole face and separates it from the table or screen behind it |
| name and stage | top left, in the title bar | the name is the first thing read; stage sits with it |
| HP and type symbol | top right | the one number and the coloured type icon, on the same top line as the name |
| art window | upper half, under the title bar | the artwork, the biggest single area of the card |
| ability and attacks | middle, under the artwork | a framed text area: ability/attack name, energy cost, damage and effect |
| weakness, resistance, retreat cost | a row along the bottom of the text box | the small stat strip that reads at a glance |
| rarity symbol, set code, collector number, regulation mark | bottom small print | the rarity is a **symbol** (circle, diamond, star), not only a colour |

Read order: top to bottom (name/HP -> art -> attacks -> stat strip -> small print). Every part
has its own boxed home; the rarity has a shape token as well as colour.

## 2. Yu-Gi-Oh!

Sources: [Yugipedia, Card layout](https://yugipedia.com/wiki/Card_layout) and
[Yugipedia, Card text](https://yugipedia.com/wiki/Card_text) (read 2026-12-17);
[Zukan, How to read Yu-Gi-Oh! cards](https://getzukan.com/academy/guides/how-to-read-yugioh-cards);
[TurnZero HQ, How to Read a Yu-Gi-Oh! Card](https://turnzerohq.com/yugioh/how-to-read-a-yugioh-card);
[The Ludarium, How to Read a Yu-Gi-Oh! Card](https://theludarium.com/academy/yugioh/how-to-read-a-yugioh-card);
[Out of Games, Card Anatomy 101](https://outof.games/realms/yugioh/guides/146-understanding-how-yu-gi-oh-cards-are-layed-out-card-anatomy-101/);
[Samurai Sword Tokyo, How to Read a Japanese Yu-Gi-Oh! Card](https://samuraiswordtokyo.com/blogs/news/how-to-read-japanese-yugioh-cards).

| part | where it sits | what the guides say it does |
|---|---|---|
| frame | the whole card around art and text | its colour names the card type (monster, spell, trap and the extra-deck kinds); one frame shape, many colours |
| name bar | a bar across the top | the card name starts at the left |
| attribute symbol | round icon at the top right | seventh cue that works at a glance |
| level stars | a row under the name, right aligned | the level, as repeated small symbols |
| artwork | a boxed window with a card image border | the art sits inside its own bordered window |
| card number | right side, just under the artwork | a short strip between art and text box |
| type line + text box | top of the bordered description box, then the effect or flavour text | the first line in square brackets is the type; the rest is the description |
| ATK / DEF | bottom right of the text box | the two numbers in a stat strip at the bottom |
| passcode, copyright, hologram | bottom edge | small print under the stat strip |

Every text area has a visible border. The card reads frame -> name bar -> level -> art window ->
type line -> description box -> stat numbers.

## 3. Roblox card and inventory games

Sources read 2026-12-17: [RbxUiStudio game notes: Pet Simulator 99](https://github.com/MarkRuiz00/RbxUiStudio/blob/main/juegos/pet-simulator-99.md)
and [the same repo's game index](https://github.com/MarkRuiz00/RbxUiStudio/blob/main/juegos/README.md);
[Playqub, Roblox Card Pack Games](https://playqub.it/blog/roblox-card-pack-games) (11 Nov 2026);
[TCG Shop DB, The card display object](https://tcgshopdb.com/entries/the-card-display-object);
[Roblox, Pet Simulator Shop GUI example](https://robloxguimaker.dev/examples/pet-simulator-shop-gui);
[Telamon: Card Shop Simulator](https://www.roblox.com/games/74057093569146/Telamon-Card-Shop-Simulator) and
[Card Collectors](https://www.roblox.com/games/96682842174906/Card-Collectors) game pages.
The older screens in `docs/CARD-UI-RULES.md` (Fisch, Pet Simulator 99, Anime Vanguards, Sol's RNG,
Grow a Garden, Clash Royale, Marvel Snap) are still the measured reference for tile density and
text size and were re-read for this page.

| source | pattern worth taking |
|---|---|
| Pet Simulator 99 notes | a collectible tile shows the **object first**, with the count/value in a corner; the tooltip card repeats the name and prints the rarity in colour |
| RbxUiStudio game index | "the same rarity ladder everywhere": players read one rarity language across the inventory, the tooltip and the shop; cards in the grid share one template |
| Playqub card-pack survey (39 games, Nov 2026) | Roblox card games borrow booster packs, binders, shinies and graded slabs; rarity tiers (common up to secret/void) are the main hook, and most games add a rarer version of the same card |
| TCG Shop DB card display | a card is built from separate pieces: a centre frame, a border, an art background and a description background, fade bars and text on the face |
| Roblox UI docs | `UIStroke` gives a border with adjustable thickness and `ApplyStrokeMode = Border`; `UICorner` rounds corners and turns a box into a pill past half its short side; `UIAspectRatioConstraint` keeps a card's ratio fixed |

Roblox's own Creator Hub pages used for the UI limits:
[UI appearance modifiers](https://create.roblox.com/docs/ui/appearance-modifiers),
[Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers),
[UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner.md).

## 4. What all the references agree on: six parts of a card

1. **Frame** — one continuous border around the whole object. It is the same rounded shape for
   every card; rarity or type changes a strip or a symbol, not the outline.
2. **Art window** — a boxed window in the upper part with its own edge, and the largest area.
3. **Name bar** — a solid bar that carries the name in the heaviest type on the card.
4. **Rarity or type strip** — a thin solid strip that names the rank or the type in words, with a
   colour and a shape or symbol so it survives colour blindness and a compressed video.
5. **Stat strip** — a solid row with the numbers or labels at a glance (level, HP, ATK/DEF,
   weakness and retreat).
6. **Description box / page** — a framed text area for the ability or lore: a box on the card
   face, and the expanded page under the card when it is opened.

## 5. What we take to Hidden Gems, at 72 x 130

Our card is **72 x 130** px in `HudLayout.CARD_W` / `CARD_H` (read-only, Boofy's file) and in the
locked `card-size` row of `docs/UI-CONTRACT.md`. A real Pokemon or Yu-Gi-Oh card is proportionally
wider (about 0.68 to 0.72 width over height); ours is 0.55. The collection grid, the party edge
and the reveal are all built on 72 x 130 and "a card never draws under that size", so the look
redesign keeps the locked size and adds frame weight and card anatomy inside that box. The art
window stays **60 x 56 at 6, 6** (`card-art` row, locked) and her portrait art is untouched.

| card part | our design at 72 x 130 | bible check |
|---|---|---|
| **frame** | card face `#362F28`, 2 px rim `UIStroke` `#6E675C`, 1 px inner hairline `#171310`, rounded corner 8 px | one rounded shape for every girl, no halo, no gold, no purple, no rainbow |
| **art window** | 60 x 56 at 6, 6 with a 1 px `#171310` edge; her drawn face, crest and the uploaded picture layer unchanged | the same art as before, fallback face still drawn under the picture |
| **name bar** | 60 x 34 solid bar at 6, 62 (`#2A2420`) with a 1 px rule under it; name 16 / 14 / 13 px `BuilderSansBold`, wrapped, measured, never cut | name still 16 px first, 12 px floor |
| **rarity strip** | 60 x 14 solid strip at 6, 96 (`#191614`); rarity word 12 px `BuilderSans` in the rank colour; keeps the 3 px rank edge band at x 6..9 and the 10 x 10 shape token at 56, 6 | subtle rarity cue: band + token + word; no distinct frame shapes |
| **stat strip** | 60 x 14 solid strip at 6, 110 (`#131110`); `LEVEL n` 12 px `BuilderSansExtraBold` `#CEC6BA` | 12 px smallest label, fixed size, never `TextScaled` |
| **description page** | framed page: name bar with rank band, ability pill, framed description box, stat strip (gem/family/trade/rank and level/bond), heritage line | expanded description sits under the girl card; no new colours |

Roblox UI limits checked for this build: `UIStroke` with `ApplyStrokeMode = Border` for the rim
and the box edges, `UICorner` at 8 px (well under half of the 72 px width, so it stays a rounded
rectangle), and no `UIAspectRatioConstraint` because the locked 72 x 130 frame already has its
ratio.

## 6. Sources (all read 2026-12-17)

- Pokemon TCG anatomy: https://getzukan.com/academy/guides/how-to-read-a-pokemon-card ;
  https://www.mydextcg.com/blog/how-to-read-pokemon-cards-complete-anatomy-guide ;
  https://tcgprotectors.com/blogs/pokemon-blog/pokemon-card-anatomy-rarity-guide ;
  https://pokemasterstcg.com/article/147-how-to-read-a-pokemon-card ;
  https://support.pokemon.com/hc/en-us/articles/360001025274-How-do-I-use-the-Trading-Card-Game-database
- Yu-Gi-Oh anatomy: https://yugipedia.com/wiki/Card_layout ; https://yugipedia.com/wiki/Card_text ;
  https://getzukan.com/academy/guides/how-to-read-yugioh-cards ;
  https://turnzerohq.com/yugioh/how-to-read-a-yugioh-card ;
  https://theludarium.com/academy/yugioh/how-to-read-a-yugioh-card ;
  https://outof.games/realms/yugioh/guides/146-understanding-how-yu-gi-oh-cards-are-layed-out-card-anatomy-101/ ;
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
