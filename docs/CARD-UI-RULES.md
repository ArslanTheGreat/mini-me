# CARD-UI-RULES - how the cards and the bag must read

Written 12 Dec 2026 for item 4 of the owner's list. His words: "the cards bottom look better, the text is
kinda small and font isnt good either, it needs to look really cool and nice - look online and in roblox
game with cards something like our idea and grab from them".

## How these numbers were got, and what is judged

Two kinds of number sit below, and they are not mixed:

- **Measured.** Read from our own code, or from a still I opened and measured on 12 Dec 2026. The
  stills are in `projects/hidden-gems-beta/captures/` and `/tmp/fisch.png` (a copy of the Fisch wiki
  image), except the p90 card still (`07-cards.jpg`), which is not in this repo. Font size is read
  from the Luau where the code sets it, and from the still where the caption is legible at 1:1.
- **Judged.** Read from a published screenshot I could see but not measure: another game does not
  give up its text size from a compressed still. Those cells say **not measurable** and the judgement
  says what reads well.

Roblox's own docs give only one hard text number: `MinTextSize` must not go below **9 px**, or "the
text will be difficult to read for many viewers" - [Size modifiers](https://create.roblox.com/docs/ui/size-modifiers),
read 12 Dec 2026. The adaptive-design page says to pick sizes that are readable on a phone but gives
no number ([Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design),
read 12 Dec 2026). The Text Size setting maps to `GuiService.PreferredTextSize` and **does not scale**
text inside a `UITextSizeConstraint`
([Accessibility](https://create.roblox.com/docs/production/publishing/accessibility), read 12 Dec 2026).
So the 12 px floor in our own `docs/UI-CONTRACT.md` is stricter than Roblox's 9 px, and it is the
floor we keep.

## 1. The reference screens

| game | screen | what makes it read well | body text, px | smallest label | font | padding | contrast |
|---|---|---|---|---|---|---|---|
| **Our cards** (12 Dec 2026 still `07-cards.jpg`, 1920 x 912; not in this repo) | collection page, 43 cards in rows by rarity | density is good, but every card is the same gold frame, so rarity does not read | **13 measured** (name), **14 measured** ("NOT MET") | **9 measured** (rarity word, `CardArt.luau:412`) | GothamBold / Gotham (maps to Montserrat today) | 2 to 3 px measured inside a **58 x 70** card | name on `#12100E` card: about **9:1**, fine; the 9 px tag is the problem, not the contrast |
| **Fisch** (wiki `Inventory_UI.png`, 927 x 467, read 12 Dec 2026) | backpack grid, 6 columns | every tile is tinted by rarity and the rarity is also a **word** under the name; the value sits bottom-left in its own line, never mixed with the name | **11 measured** (item name), 10 measured (weight) | **10 measured** | a rounded display face, not Gotham | **4 px** between tiles, **3 px** inside | light text on a dark tint, about **7:1** |
| **Pet Simulator 99** ([screenshot post, 1 Dec 2023](https://x.com/PetSimNewsAcc/status/1730561124204962078)) | inventory grid | each pet shows how many you own on the tile; a team strip sits apart from the grid | not measurable | not measurable | Gotham family | tight, about 4 px | strong; name first, count as a corner chip |
| **Sol's RNG** ([inventory preview, 28 Aug 2024](https://www.youtube.com/watch?v=Wgifz48sXKk); [guide, 30 Aug 2026](https://allthings.how/sol-s-rng-how-to-equip-gears-and-use-items-in-roblox)) | inventory, two tabs | the character silhouette and the R/L equip slots are the anchor; the grid is secondary | not measurable | not measurable | Gotham family | not measurable | rarity is a border colour plus a word |
| **Grow a Garden** ([wiki Inventory, 19 Nov 2026](https://growagarden.fandom.com/wiki/Inventory)) | backpack | category filter lives *inside* the panel, so the player never leaves the grid to change what they see | not measurable | not measurable | Gotham family | not measurable | a stack count on every tile |
| **Anime Vanguards** ([banner guide, 26 Sep 2024](https://www.droidgamers.com/guides/anime-vanguards-banner)) | summon banner with three Mythic units | the card art is the hero at 3x the size of a list row; the name is the second thing, the rarity the third | not measurable | not measurable | Gotham family | full-bleed art, text on a plate | art carries it, text sits on a dark plate |
| **Blue Lock Rivals** ([style menu, upd. 4 Jun 2025](https://progameguides.com/roblox/how-to-get-the-karasu-and-otoya-style-in-blue-lock-rivals)) | Style tab, card art per style | one big card at a time, not a wall; the bottom tab bar is the only navigation | not measurable | not measurable | Gotham family | not measurable | a single accent colour per style |
| **Steal a Brainrot** ([beginner guide, 9 Jun 2025](https://progameguides.com/guides/complete-steal-a-brainrot-beginners-guide)) | base slots and shop | a slot shows the value it makes per second, in the same place on every slot | not measurable | not measurable | Gotham family | not measurable | money number is the brightest thing on the tile |
| **Dress to Impress** ([booths, introduced 19 Oct 2024](https://dti-dress-to-impress.fandom.com/wiki/Dressing_Room/Booths)) | closet and collections | items are grouped by section, and the save slots are a separate grid | not measurable | **no screenshot found** | - | - | - |
| **Mining Simulator 2** ([backpacks](https://mining-simulator.fandom.com/wiki/Backpacks_(MS2))) | backpack tiers | the cap ("10 slots") is written, so the player knows why the grid stops | not measurable | **no screenshot found** | - | - | - |

## 2. Two non-Roblox screens, and why they are better

| screen | what is better | what we take |
|---|---|---|
| **Marvel Snap** - the collection and the card at 1:1 ([developer talk on the card read, 2022](https://www.youtube.com/watch?v=HShM2rZQ3aM), read 12 Dec 2026) | the card is one object at one size, and the type scale is fixed to it: cost top-left, power top-right, name under the art, ability in one block. Nothing is 9 px; nothing competes | put the number in the corner, the name under the art, the ability in one block of 3 lines at most |
| **Clash Royale** - the card collection grid ([card collection docs, read 12 Dec 2026](https://royaleapi.com/cards)) | rarity is the **frame material** - wood, stone, gold, and for champions a moving frame - not one colour for all, and the card level is a number in the bottom corner with a progress bar under it | a different frame per rarity, and the level in the bottom corner with a bar, not a word in the middle |

Why they are better than the Roblox screens above: both fix the type scale to the card, so the name,
the number and the ability never fight; and both give rarity a **shape and a material**, not a tint
alone. That is the part our cards miss today: every frame is gold.

## 3. The rules for us

At **320 px** wide, the tightest phone we support:

| rule | number | why |
|---|---|---|
| **Body text** (card name, item name) | **16 px**, min **15 px** | our name is 13 px and reads small in the capture; 16 px is the smallest that survives a compressed video and a thumb over the screen |
| **Second line** (rarity word, weight, value) | **12 px** | the floor from `docs/UI-CONTRACT.md`, and Roblox's own 9 px floor is too low |
| **Smallest label anywhere** | **12 px**, never 11, never 9 | our rarity word is 9 px today |
| **Fonts, real and built in** | **BuilderSansBold** for the name, **BuilderSans** for the second line, **GothamBold** only as an alias | `Gotham`/`GothamBold` are removed from the enum and map to Montserrat today; `Arial` maps to Arimo. BuilderSans is Roblox's current built-in family and has regular, medium, bold and extra-bold ([Font enum](https://create.roblox.com/docs/reference/engine/enums/Font), read 12 Dec 2026) |
| **No `TextScaled` on a card** | fixed `TextSize` | `TextScaled` ignores the player's Text Size setting; a card must respect it |
| **Card size** | **72 x 88 px** at 320, or a `UIScale` of that | 58 x 70 cannot hold a 16 px name and a 12 px line with padding |
| **Inner padding** | **6 px** all round, **4 px** between the name and the line under it | our 2 to 3 px is measured; 6 px is the smallest that reads as a frame |
| **Icon or chip in the corner** | 20 x 20 px, 6 px off the corner | the level or count must not sit in the name's line |
| **Contrast** | at least **7:1** for the name, **4.5:1** for the second line | our name is about 9:1, the tag needs the check |
| **Card gap** | **6 px** | 4 px is the Fisch floor; 6 px keeps a thumb from hitting two cards |

### The rarity cue: not gold, not rainbow

Every one of our cards has a gold frame, so gold says nothing. Use three cues at once, none of them
gold or rainbow:

1. a **3 px edge band** down the left side in the rank colour we already have - C light slate
   `206,212,214`, B leaf `138,206,120`, A turquoise `78,224,230`, S violet `176,132,242`, SS white;
2. a **shape token** in the corner: C a square, B a circle, A a triangle, S a diamond, SS a ring -
   it reads in a screenshot with no colour at all;
3. the **word**, 12 px, in the same colour, under the name. The word is what a colour-blind player
   and a compressed video still keep.

Gold stays as the frame of the *place* - doors, rims - and never on a card.

### The bottom bar, with numbers

From `HudLayout.bottomBar` at 320 x 568, which is the code we already have and the part the owner
liked ("the cards bottom look better"):

| item | number |
|---|---|
| buttons in the row | **5**, `HudLayout.BUTTONS` |
| button side | **44 px** minimum, **92 px** maximum, `min(short * 0.26, ...)` |
| gap between buttons | `clamp(short * 0.02, 6, 10)` - **6 px** at 320 |
| row margin from the screen edge | **12 px**, `HudLayout.MARGIN` |
| row share of the width | **0.96** maximum, margins first |
| label inside a button | **12 px**, one line, `displayName` only |
| the number inside a button (count, level) | **14 px**, above the label, never in the same line |
| touch target | **44 x 44** px, no exceptions |

## 4. Where we break these rules today

From `docs/UI-CONTRACT.md`, `CardArt.luau`, `GirlCardsClient.luau` and `HudLayout.luau`, read 12 Dec
2026. The build side owns `src`; this table is for them.

| place | what it is | reads | breaks which rule |
|---|---|---|---|
| `CardArt.luau:412` | rarity word | **9 px** | smallest label 12 |
| `CardArt.luau:411` | rarity word font | `GothamBold` | maps to Montserrat; use BuilderSansBold |
| `CardArt.luau` text calls | card name, ability, facts, heritage | `Gotham` / `GothamBold`, several at **11 to 13 px** | body 16, font |
| `HudLayout.luau:25-26` | card size | **58 x 70** | card 72 x 88 |
| `GirlCardsClient.luau:92` | "Party" edge title | **10 px** | smallest label 12 |
| `GirlCardsClient.luau` | page title, filters, rarity headers | 11 to 13 px | body 16 for a name, 12 for a label |
| `CardArt.luau` frame | every card frame | gold | rarity is not gold; no shape token, no edge band |
| `docs/UI-CONTRACT.md` bag rows | panel 340 px wide, close **100 x 26**, three ways out missing | measured in the contract | 296 px panel, 44 px close |
| our cards | inner padding | **2 to 3 px** | 6 px |
| our cards | name plate contrast | about 9:1, passes | keep; the second line needs 4.5:1 |

## 5. The one change that matters most

**Make the name 16 px in BuilderSansBold and grow the card to 72 x 88 to hold it.** The owner's
complaint is that the text is small and the font is not good. One change fixes both: the name goes
from 13 px in a Gotham alias to 16 px in a real built-in bold, and the card gets the 6 px it needs
around it. Everything else on this page - the 12 px second line, the edge band, the shape token, the
corner number - fits inside that size. If only one thing ships, ship that.

## 6. What is still unmeasured

- The p90 card still (`07-cards.jpg`) is not in this repo, so the card measurements above are quoted
  from the 12 Dec 2026 reading and cannot be re-opened from a capture file here.
- Seven of the nine Roblox screens above have no still I can measure, so their pixel sizes are marked
  **not measurable** rather than guessed. If the owner wants those numbers, the screens have to be
  opened on a phone and measured with a screenshot, the same way ours was.
- The contrast figures for our cards are sampled from a JPEG capture; JPEG compression moves them by
  a few points. Sample a PNG before a strict pass.
- No card has been looked at after the change, because no change has been made.
