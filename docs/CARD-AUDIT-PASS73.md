# Card Audit Pass 73 — lane close-out proof and Arslan summary

Base: `88d05b8b8` (Card Audit Pass 72). Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No new player behaviour in this pass. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, card art, Gemkin data, movement and mine are untouched.

## Target 1 — one scripted end-to-end run in order

Added `scripts/test/card_pass73_e2e.py`. This is one single run, not separate tests. It is one process and one run. It reads real lane source and models only in memory, with no file writes. It runs these steps in this one order and confirms each step before moving on:

1. Cold boot with an empty save: only `mica` is met, party is `[mica]`, wallet is `0 / 0 / 0`.
2. Page open: the Collection page opens and sets `EdgeMenu` to `CARDS`.
3. Filter switch: family filter `Verdant` shows 8 of 43 cards and includes `anwe`.
4. Take a find by hand: in radius 14, tap names `anwe`; reward is 25 Shards and 3 EXP; duplicate take pays nothing (one award).
5. Reveal: full bond fires the reveal once, sets revealed, opens and closes the cinema.
6. Party swap: `[anwe, mica]` is accepted in order, unique and persisted.
7. Hide with B: 2 cards hide, same card list and slots are kept, no rebuild or destroy.
8. Persist: `Save.push` then `Save.save` writes met, revealed, bond and party.
9. Rejoin with that save: restores met pair `mica` and `anwe`, revealed `anwe`, party `[anwe, mica]`, 2 unique cards visible.

Check: `python3 scripts/test/card_pass73_e2e.py` passed all 9 steps in one run (`captures/card-audit-pass73/e2e.log`).

## Target 2 — full card suite twice in a row

Ran the full card suite twice in a row: `python3 -m unittest discover -s scripts/test -p 'test_card*.py'`. Both runs: `Ran 1604 tests`, `OK (skipped=34)`. The pass count and skip count are the same in both runs (`run1=1604 run2=1604`, `skipped=34`). No flaky test was found, so no flake fix was needed. Check: `captures/card-audit-pass73/suite-run1.log`, `suite-run2.log`, `suite-compare.log`.

## Target 3 — every BETA and map lane copy byte-identical

Target 3 already correct. Check run: byte compare of each BETA and map pair (`captures/card-audit-pass73/mirror.log`, all `SAME`). All pairs are byte-identical:

- `CardArt`: `projects/hidden-gems-beta/src/shared/CardArt.luau` = `projects/hidden-gems/Shared/CardArt.luau` (153762 bytes).
- `CardArtIds`: `projects/hidden-gems-beta/src/shared/CardArtIds.luau` = `projects/hidden-gems/Shared/CardArtIds.luau` (1068 bytes).
- `GirlCardsClient`: `projects/hidden-gems-beta/src/client/GirlCardsClient.luau` = `projects/hidden-gems/Client/GirlCardsClient.luau` (153945 bytes).
- `GirlCompanions`: `projects/hidden-gems-beta/src/client/GirlCompanions.luau` = `projects/hidden-gems/Client/GirlCompanions.luau` (57764 bytes).
- `GirlCards`: `projects/hidden-gems-beta/src/server/GirlCards.luau` = `projects/hidden-gems/Server/GirlCards.luau` (31064 bytes).
- `FindTruth`: `projects/hidden-gems-beta/src/server/FindTruth.luau` = `projects/hidden-gems/Server/FindTruth.luau` (5500 bytes).
- `FindGround`: `projects/hidden-gems-beta/src/server/FindGround.luau` = `projects/hidden-gems/Server/FindGround.luau` (5013 bytes).
- `Roster`: `projects/hidden-gems-beta/src/shared/Roster.luau` = `projects/hidden-gems/Shared/Roster.luau` (24148 bytes).

No pair differed, so no mirror fix was needed.

## Target 4 — lane summary for Arslan

## For Arslan

Here is the card lane in plain words: what passes 43 to 72 changed for a player, what is still your decision, and what you still owe a Studio Play check on.

What changed for a player, passes 43 to 72:

- Card faces, the detail panel and the collection page fit and stay readable on phones from 320 wide up to a wide screen. Long names, stats and descriptions wrap without cutting off.
- The collection shows a clear count, two-column cards, family and rank filters, and remembers the chosen filter while the page stays open.
- First find of a girl unlocks her card and pays 25 Shards and 3 EXP once. A repeat find never pays again. Old saves with the old Glimmer currency convert to EXP once.
- One find prompt appears at a time, names the nearest un-met girl, and takes the girl the tap names even if the prompt was about to switch.
- A full party of three cards follows in spaced slots, clear of each other, walls, stairs, NPC prompts and find plinths. Cards stop jittering when you stand still and move cleanly when you walk again.
- Cards stay on the Great Tree route and do not fall off edges or drop to a lower level. They snap to you once after cross-zone death and travel doors, with no copy left behind.
- B hides and shows the party cards. The card page hides world cards cleanly while open, and cards come back in their slots when it closes.
- A saved game keeps met cards, party order, bond and reveal state after a rejoin or a disconnect right after a find.

Open owner decisions:

- Old save cards that are not a table are rejected on load (Save.hydrate); decide whether that needs a repair outside this lane.
- The client reads HG_TalkOpen, but nothing writes it; decide whether to add a server writer or drop the read.
- The HUD find toast says 16 studs while the server uses 14; server 14 is right. Decide when to align the read-only HUD.
- Confirm the card lane stays closed for new behaviour until the owner Studio Play checks below are done.

Studio checks you still owe on TahaLaptop:

- One real phone Studio Play of cold boot, card page, filter switch, take a find, reveal, party swap, B hide, persist and rejoin.
- One real phone Studio Play of a full party on the Great Tree route, cross-zone death and travel door arrival, with no fall-through, stuck card or left-behind copy.
- One real phone Studio Play of the card page open over the world cards, then close, to confirm no cards poke through the page.
- The older owed phone checks for long card names and detail scroll, collection filters, reveal cinema, and first-find reward text.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean base `88d05b8b8` and all failed before the pass 73 doc and script existed (`captures/card-audit-pass73/fail-first.log`).
- Focused pass 73 tests: 20 OK. Full card suite: 1604 OK (skipped=34), twice in a row with the same result.
- Every BETA/map lane pair is byte-identical; capture logs are in `captures/card-audit-pass73/`.
- 20 TEST ONLY ledger rows and count mirror handled in the close-out. No Studio Play frames, no Studio writes, no save, no publish.
