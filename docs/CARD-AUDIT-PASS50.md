# Card audit pass 50 - 20 fresh fail-first companion placement and server state rounds (TEST ONLY)

Pass 50 follows card audit pass 49 (`52ac9c6f3`, fix/tests `17f97bb46`, close-out `52ac9c6f3`) and keeps earlier passes intact. Main was checked at `52ac9c6f3`; no pass 50 artifacts existed. Twenty fresh fail-first rounds cover the floating companion in the world (`GirlCompanions.luau`) and server card state (`GirlCards.luau`): placement, wall/ground/cliff/head clearance, facing, fast turns and stairs, B/respawn/party hide and show, live card data, and snapshot/state safety under odd saved data. Fix/tests commit `de7de092b`; close-out commit follows. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Faults found and fixed

1. **The phone lead offset was computed and then overwritten.** The trail loop calculated `viewportOffset(i, ...)`, then `companionSlotCFrame(r, i)` rebuilt the slot from `offsetFor(index)`, so a 320-430 px phone used the desktop lead offset 4.8 instead of the phone offset `PHONE_OFFSET_X = 13 / 5` (2.6). Fix: `companionSlotCFrame` reads `workspace.CurrentCamera.ViewportSize.X` and uses `viewportOffset(index, viewW)` as the target, keeping `cf * offsetFor(index)` and `cf * offsetFor(1)` as finite fallbacks. Desktop offsets stay unchanged.
2. **Cards clipped through walls and props beside the Cutting House or a stall.** The card anchor was set purely from the player root with no world check. Fix: `clearCompanionCFrame` casts a ray from chest height toward the card with a `RaycastParams` filter that excludes the player character and the companion folder. A wall or prop hit pulls the card back before the hit with half card width plus `WORLD_MARGIN = 0.35` clearance.
3. **The 6.06-stud-tall card could sink into the ground.** The anchor sat at root Y minus 1.7; with a card half-height of `CARD_HALF_H = 3.03`, the lower part went below the floor. Fix: raycast down under the player (8 studs), take the floor Y (fallback root Y minus 3), and clamp the card centre to `minY = floorY + CARD_HALF_H + WORLD_MARGIN`; final Y clamp guarantees the bottom edge stays 0.35 studs above the floor.
4. **A card could hang off a cliff edge or over a drop.** Fix: probe the floor under the card position and pull it back toward the player in `CLEAR_STEPS = 4` steps until floor is found; if no floor is found near the player, keep the card just right of the root above the player's own ground level.
5. **A pulled-in card could sit inside the player's head on small screens.** Fix: `HEAD_CLEARANCE = 13 / 5` (2.6 studs) minimum horizontal distance from the root; a closer card is pushed along the root right vector to that clearance, still above the ground minimum.
6. **The anchor inherited every body rotation.** The anchor part was set to the full smoothed CFrame; billboard cards face the camera, but the anchor could spin or flip on fast turns or stairs. Fix: new `uprightCFrame(value)` returns a position-only CFrame (`CFrame.new(p.X, p.Y, p.Z)`) and the trail sets `c.part.CFrame = uprightCFrame(now)`. `BillboardGui` stays `AlwaysOnTop = false`, `LightInfluence = 0`, `Adornee = part`, so it faces the camera with no roll, spin or flip.
7. **Bad `dt` values could poison the trail.** Fix: the RenderStepped handler resets non-number or NaN `dt` to 0 and clamps `dt` to 0 to 0.25 s before the existing `Lerp` and `finiteCFrame` guards.
8. **Death or a missing root left the old card enabled in the world.** Fix: new `hideAllCards()` disables every card GUI; it runs in `CharacterRemoving` and in the frame loop when `root()` is nil. `CharacterAdded` still clears smoothing, refreshes state and reapplies the B visibility rule.
9. **B hide/show and overlay hiding stay on one truth table.** `hideAllCards()` is used by rebuild; B toggles `cardsOn`, applies `cardsVisible()`/`applyCardVisibility()` and keeps the pass 45 rules. Overlay, reveal, cinema, Deep Well and talk hiding remain intact.
10. **Rebuild could leave an orphan anchor or duplicate card after a party order change or girl leaving.** Fix: `rebuildCards` hides cards, destroys old card parts, sweeps every remaining child of the `GirlCompanions` folder, clears `cards` and `smoothed`, and builds contiguous slots from the clean `partyKey` order only.
11. **A party girl missing from the first state never appeared when her data arrived later.** `redraw` only rebuilt when the party key changed or no cards existed. Fix: it counts valid girls in `partyKey` and rebuilds when `#cards ~= valid` or empty; the old `local key = table.concat(partyKey(), ",")` line stays.
12. **Companion party sanitizing accepted empty strings.** `sanitizeState` now keeps only non-empty string ids; `partyKey` still dedupes and caps at `MAX_CARDS = 3`, so duplicates and more than 3 in state cannot make duplicate cards.
13-15. **Floating card data now resolves the full roster/live row before its signature.** `refreshCardArt` resolves `local rosterRow = CardArt.byId[girl.id]`, then `girl = CardArt.liveRow(girl, rosterRow)` before the pinned signature. The signature and the one `CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), ...)` path therefore see the same merged name, rarity, rank (derived from rarity with the pass 48 S/A/B/C/D map), colours, level, bond, revealed flag and `CardArt.artId` as the collection face; a tier, art, metre or party change redraws live. No second draw path was added.
16. **Server party cleaning stopped at a nil hole and did not enforce roster/met/unique rules everywhere.** Fix: `orderedListIds(list)` gathers numeric keys with `pairs`, filters finite whole numbers and sorts them, so nil entries and wrong key types are skipped without dropping later valid ids. `cleanPartyList(list, met, fallback)` keeps only non-empty string ids present in `Roster.byId`, met when a met table is supplied, unique, up to `PARTY_MAX = 3`, with a `STARTER` fallback unless `fallback == false`. `setParty`, `push`, `state`, `snapshot` and `saved` use it.
17. **Rejoin could lose a valid party or keep junk saved tables.** `saved` now reads raw `met`, `bond`, `mode`, `revealed` and `party` safely, builds fresh tables for the 43 roster ids only, uses `finiteNumber` and clamps bond to 0..bondMax, forces mode `card` and boolean revealed, then walks the ordered raw party; every valid Roster id is kept and marked met so an old saved party survives rejoin, then cleaned to three unique ids.
18. **Snapshot cloned unfiltered saved tables and could stay large or invalid.** `Cards.snapshot` now cleans party, builds `met` from the roster only, rebuilds `cleanBond` and `cleanRevealed` for the 43 roster ids only with finite clamped bonds and boolean reveals, then returns the cloned cleaned party, bond and revealed tables. Old junk keys, non-finite values and wrong types cannot leak into the snapshot.
19. **State output could send wrong bond/party data.** `Cards.state` cleans party, guards met/bond tables, clamps finite `safeBond` to the girl's bond max, forces mode `card`, and returns a cloned clean party. Its public guard and fallback table stay as pinned.
20. **Push attributes could carry a broken party or bad bond/mode.** `push` keeps the pass 43/44 table guards and clean block, then applies `cleanPartyList`; attributes use finite bond clamped through `finiteNumber`, boolean met and card-only mode inside `setAttr` pcalls; `Changed` stays inside pcall. A malformed saved party table cannot error the push.

## Checks

- Origin merge: Origin/main `8a595f820` (pickaxe feel pass 85) merged keeping both sides; final count mirror 9309.
- Earlier merge: Origin/main `395e31a4a` (map audit pass 48, NPC audit pass 49, pickaxe feel pass 84 and pass 49 updates) merged keeping both sides; final count mirror 9309.
- Clean base `52ac9c6f3` fail-first: `Ran 20 tests in 0.006s FAILED (failures=20)`.
- Focused pass 50: `Ran 20 tests in 0.002s OK`.
- Card suite: `Ran 1138 tests in 0.381s OK (skipped=34)`.
- Discovery count: `9309` tests; count mirror `9309` in `README.md` and the first check line of `projects/hidden-gems/progress.json`.
- BETA/map `GirlCompanions.luau` and `GirlCards.luau` are byte-identical (`cmp` OK).
- Stale pin refreshed: `scripts/test/test_card_audit_pass42_round17.py` now expects the safe finite bond and card-only mode attribute lines in `push`.
- `python3 scripts/proof_ledger.py --check`: clean; 20 `card audit pass 50` TEST ONLY rows appended.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading tests and count mirror: `Ran 13 tests OK`.
- 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine untouched; card art untouched.

## Owner Studio Play checks on TahaLaptop

1. Stand with the lead card near the Cutting House wall, a stall and the cliff edge: the card should stop before walls/props, keep its bottom above the ground and pull back over ground at the cliff edge.
2. Turn fast and walk up and down stairs: the card should stay upright and face the camera with no spin or flip.
3. On a 320-430 px phone: the lead card should sit at the phone offset, stay inside the safe screen band and not sit inside the player's head.
4. Press B to hide/show, die and respawn, reorder the party and remove a girl, then meet a girl late: no old card should remain in the world, no duplicate card should appear, and the B hidden state should stay after respawn.
5. Change party/rarity/art live if test state is available: the floating card name, rarity, rank letter and colours should match the collection card and update without reopening.
6. Set a party, rejoin, and use odd saved/test data if available: no red Output, party order should restore, and the push snapshot should stay valid and small.

## Rounds
- R01: Pass 50 round 01: phone lead offset is the one the trail loop uses.
- R02: Pass 50 round 02: walls and props stop the floating card before it clips.
- R03: Pass 50 round 03: ground floor sets the lowest safe card centre.
- R04: Pass 50 round 04: cliff edge pulls the card back over ground.
- R05: Pass 50 round 05: card never sits inside the player head on small screens.
- R06: Pass 50 round 06: billboard faces the camera and the anchor stays upright.
- R07: Pass 50 round 07: fast turns and stairs never spin or poison the trail.
- R08: Pass 50 round 08: death and respawn hide the old card and restore state.
- R09: Pass 50 round 09: B hide and show uses one hide helper and stays off over overlays.
- R10: Pass 50 round 10: girl leaves party or order changes with no orphan or duplicate card.
- R11: Pass 50 round 11: a missing girl that arrives late rebuilds the card list.
- R12: Pass 50 round 12: duplicate and over-cap companion party entries are dropped.
- R13: Pass 50 round 13: companion card resolves roster and live fields before its signature.
- R14: Pass 50 round 14: floating card shows the same face draw as the collection card.
- R15: Pass 50 round 15: companion name rarity rank and colours update live.
- R16: Pass 50 round 16: server party cleaner skips nil holes wrong types duplicates and more than three.
- R17: Pass 50 round 17: rejoin keeps valid party data and drops odd saved values.
- R18: Pass 50 round 18: server snapshot stays small valid and cloned after cleaning.
- R19: Pass 50 round 19: server state cleans party and finite bond before sending.
- R20: Pass 50 round 20: server push cleans party and attributes with no error.
