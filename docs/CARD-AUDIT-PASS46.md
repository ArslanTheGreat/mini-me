# Card audit pass 46 - 20 fresh fail-first phone-touch rounds (TEST ONLY)

Pass 46 follows card audit pass 45 (`39931382c`, fix/tests `ce8531822`) and keeps earlier passes untouched. Main was pulled first to `39931382c`; no pass 46 artifacts existed. Fix/tests commit `4aef4c547`; close-out commit follows.

Twenty fresh fail-first rounds focus on phone touch: card tap buttons above the art, party edge tap opening detail, close touch pads, modal tap sinks, drag guard, elastic scroll stops, tab hit areas and no overlap at 320-430 px, canonical art paths and safe fallback, and tier/family filters with the count following the filter.

All 20 rounds failed first on clean HEAD `39931382c`: `Ran 20 tests in 0.020s FAILED (failures=18, errors=2)` (`captures/card-audit-pass46/fail-first.log`). After fixes: `Ran 20 tests in 0.008s OK` (`focused.log`). Full card suite: `Ran 1058 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass46/round-01..20/`.

Both edited BETA/map card pairs (`CardArt`, `GirlCardsClient`) are byte-identical with `cmp`; `CardArtIds` stays byte-identical. Card style rules kept: no tween/gold/purple/rainbow/glow/halo, BuilderSans, stone 186,176,158, ink 23,19,16, one TextScaled=true, companion hides with B, card art untouched. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish; Boofy's 13 read-only files, SAVE-LOCK, Pickaxe.luau, Tools.luau, movement and mine untouched.

## Owner Studio Play checks on TahaLaptop

1. Tap a met collection card: detail opens. Tap the close area and the surrounding pad: detail closes. Tap the left party edge card: it swaps lead and opens detail.
2. Drag starting on a card and on empty space in the grid: the grid scrolls and does not open the card. Fling to top and bottom: scroll stops without bounce. Same in detail scroll.
3. At 320-430 width, tap ALL/tier and family tabs: labels fit, tabs are easy to tap, cards never cover a tab, and the count follows the filter.
4. Close and reopen the collection from a filter: the filter stays selected.
5. Check a girl with art and a girl without art: the face image fills the top half without stretching and the fallback plate draws with no red Output.

## Rounds
- R01: Collection card tap button sits above the card art, is active and opens her detail.
- R02: Party edge card tap button sits on top, swaps her lead and opens her detail.
- R03: Page and detail close areas have an active 112 x 44 touch pad and close on tap.
- R04: Visible page, detail panel and reveal layers are active and modal so taps do not pass through.
- R05: A touch drag over a card cancels the tap when it moves more than 12 px.
- R06: Filter tabs and close pads keep the 44 px touch minimum at 320-430 px width.
- R07: Cards never overlap a filter tab or the close area at 320-430 px width.
- R08: Detail scroll uses never-elastic behavior and clamps at top and bottom.
- R09: Collection scroll uses never-elastic behavior and clamps at top and bottom.
- R10: A drag that starts on a card or empty space scrolls, while a short tap opens the card.
- R11: All family and tier tabs fit at 320-430 px with 44 px height and readable labels.
- R12: Tier and family tab rows sit above the scroll area so cards never cover them.
- R13: Every one of the 43 roster girls has a canonical lowercase card art asset path.
- R14: A missing or wrong-case art path falls back to the drawn plate with no red Output.
- R15: The face image fills the hero top half in Crop mode without stretching.
- R16: Tier tabs exist for ALL and all five rarity tiers and redraw the collection.
- R17: Family tabs at 320 px show all 43 met girls with fitting labels.
- R18: The met count follows the active tier and family filter.
- R19: Tier and family selected styles stay readable and filters survive close and reopen.
- R20: Bad or missing card art falls back cleanly with no error output and valid uploaded ids.
