# Card audit pass 45 - 20 fresh fail-first real-data player-view rounds (TEST ONLY)

Pass 45 follows card audit pass 44 (`af852372a`, fix/tests `2e629addb`) and card redesign 2, all kept untouched. Main was pulled first to `af852372a`; no pass 45 artifacts existed. Fix/tests commit `ce8531822`; close-out commit follows.

Twenty fresh fail-first rounds use the real 43 `Roster.luau` rows (longest name `Rook Halloway`, longest ability `Nightglass: ...` 60 chars, longest rarity `LUSTROUS`) and check what the player sees: face name/ability/rarity/stat fit and order, detail picture/name/stat order and description wrap at 320/1920 with empty fallbacks, 1-3 party companion placement at 320-430/1280/1920, spawn/respawn position and facing, B hide/show after respawn and with overlays, and collection count/grid fit/highlight/close-reopen from each page.

All 20 rounds failed first on clean HEAD `af852372a`: `Ran 20 tests in 0.015s FAILED (failures=19)` (`captures/card-audit-pass45/fail-first.log`). After fixes: `Ran 20 tests in 0.007s OK` (`focused.log`). Full card suite: `Ran 1038 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass45/round-01..20/`.

All three edited BETA/map pairs (`CardArt`, `GirlCardsClient`, `GirlCompanions`) are byte-identical with `cmp`. Card style rules kept: no tween/gold/purple/rainbow/glow/halo, BuilderSans, stone 186,176,158, ink 23,19,16, one TextScaled=true, companion hides with B, card art untouched. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish; Boofy's 13 read-only files, SAVE-LOCK, Pickaxe.luau, Tools.luau, movement and mine untouched.

## Owner Studio Play checks on TahaLaptop

1. Open the collection at 320-430 width: the count reads `X / 43 met`, cards are two columns and readable; tap a card and see the selected card highlight and detail panel.
2. Open detail for a long name/ability (Sable / Rook Halloway / Orca-style long list) at phone 320 and 1920 wide: picture top, name and stats below, description wraps with no cut; close and reopen from a tier/family filter keeps the filter.
3. Spawn with 1, 2 and 3 party cards at phone 320-430, laptop 1280 and wide 1920: lead card stays on screen, cards 2-3 show on wide screens, no HUD overlap.
4. Press B to hide cards, respawn, confirm cards stay hidden until B is pressed again; open a menu overlay and confirm cards hide, then return.
5. On the card face with Sable's long ability, confirm the face shows the short ability name (`Nightglass`) at readable size while the detail page shows the full sentence.

## Rounds
- R01: Face ability label uses the real short ability name so the longest 60-char ability fits 108 px at 12 px.
- R02: Face name uses safe cleaned real names; Rook Halloway and all 43 Roster names wrap in 84 x 32 at 13 px.
- R03: Face stat line handles level 999 and bond 100% with compact text that fits 108 px at >= 10 px.
- R04: Face rarity label uppercases real rarities; LUSTROUS fits 62 px at >= 10 px.
- R05: Face order keeps picture above name, rarity, ability and stats inside DATA; worst-case face guard.
- R06: Face empty or missing name/ability/rarity/stat fields fall back to clean readable text.
- R07: Detail description wraps the longest real ability at 320 and 1920 widths and falls back when empty.
- R08: Detail page keeps picture, name, description and stat strip in player order at 320 and 1920.
- R09: Detail page name and CARD title keep the longest real name whole at 320 and 1920.
- R10: Phone 320-430 lead companion card sits inside the screen with the closer phone offset.
- R11: 1-3 companion cards fit laptop 1280 and wide 1920 with 1/2/3 viewport slots.
- R12: Spawn and respawn companion cards follow the root CFrame position and facing through the anchor helper.
- R13: After respawn the companion B hide/show state is applied again with applyCardVisibility.
- R14: Unified cardsVisible truth table drives B hide/show and overlay hiding on the same frame.
- R15: Detail card picture area, name and stat block ordering hold at 320 and 1920.
- R16: Companion phone and wide cards stay clear of top HUD and bottom bar safe bands.
- R17: Collection count reads right for 0, 1, many and all 43 met girls through binderSummary.
- R18: Grid metrics fit 1, many and all girls at 320, 1280 and 1920 with cells 132-220 px and readable names.
- R19: Open detail girl gets a selected-card highlight in the collection grid with Selected cap/foot.
- R20: Closing and reopening from each tier/family page keeps the filter and clears the selected highlight via redraw.
