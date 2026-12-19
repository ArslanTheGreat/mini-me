# Card audit pass 53 - 20 fresh fail-first unlock trigger, duplicate meet and persistence rounds (TEST ONLY)

Pass 53 follows card audit pass 52 (`fd6f17622`, fix/tests `bd2739f9b`) and keeps earlier passes intact. Main was checked at `fd6f17622`; no pass 53 artifacts existed. Twenty fresh fail-first rounds check the moment a girl becomes met in the card server and client: meet trigger radius and zone names, starter mica, first-time unlock on face/detail/count/party/tabs, duplicate meet events, saved met list cleaning, and meeting several girls in one frame. Fix/tests commit `ef1110f6e`; close-out commit follows. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Faults found and fixed

1. **Duplicate meet calls pushed and saved every time.** `Cards.meet` set `met` only on the first call but called `push(player)` and `persist(player)` on every call, so a girl met again (rejoin in her zone, two players, or two triggers in the same second) fired another Changed refresh, another state push and another save. Fix: `if s.met[girlId] == true then return true end` before the print, push and persist. A duplicate meet is now a quiet no-op with one unlock, one count and one save.
2. **Saved met values accepted any truthy type.** `saved()` used `rawMet[g.id] and true or false`, so a saved string, number or table counted as met. Fix: `met[g.id] = rawMet[g.id] == true`; `cleanPartyList`, `state` and `snapshot` also require `== true`. Unknown ids remain dropped by the `Roster.all` loop and duplicate ids collapse in the keyed saved map and the roster-order snapshot list.
3. **Meet trigger radius and zone guard were unnamed and unchecked.** `watchFinds` used a literal `< 14` and did not check that the find spot's zone is built. Fix: `local MEET_RADIUS = 14` and a `local zone = Roster.zones[f.girl.zone]` guard with `zone and zone.built` before the radius test. The six zone keys and names still match the map `Roster.zones` exactly: `Wellmouth street`, `Wellmouth plaza`, `Cutting House bench`, `mine mouth`, `bottom of the mine`, `Great Tree route`; all 43 rows use them and every find spot comes from `Roster.placed()` (built zones only).
4. **Starter mica and first unlock checked.** `blank()` and `saved()` keep `mica` met by design; a new profile starts `1 / 43 met` with Mica unlocked. First unlock sets `met`, pushes the new state and saves; client `Changed` refresh redraws face, detail, count, party edge and tier/family headers, so no stale locked placeholder stays. Meeting two find spots in one frame calls `Cards.meet` for each and the state count matches both unlocked girls.
5. **Server copies and card style kept.** BETA and map `GirlCards.luau` are byte-identical. `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`, card art, movement, mine, protected files and `SAVE-LOCK.md` untouched.

## Checks

- Clean base `fd6f17622`: `Ran 20 tests in 0.006s` `FAILED (failures=20)` (`captures/card-audit-pass53/fail-first.log`).
- Focused pass 53 after fix: `Ran 20 tests in 0.008s` `OK` (`captures/card-audit-pass53/focused.log`).
- Card suite after fix: `Ran 1198 tests in 0.388s` `OK (skipped=34)` (`captures/card-audit-pass53/card-suite.log`).
- Count mirror: `9489` Python tests after check (9469 before pass 53 + 20 new); `9529` Python tests final on the merged tree after origin map pass 51 and pickaxe feel pass 89 tests (origin/main `5d1cc93c4` merged keeping both sides in `718774c5d`). Focused 20 OK and card suite 1198 OK (skipped=34) reconfirmed on the merged tree.
- BETA and map `GirlCards.luau` byte-identical.
- `python3 scripts/proof_ledger.py --check`: clean after rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`, UTC timestamp changed to Central-time `FROM: BUCK` on `BOARD-BUFFY.md`; heading and count tests pass.
- Origin/main `5d1cc93c4` merged keeping both sides in `718774c5d`; final count mirror 9529 on merged tree; focused 20 OK and card suite 1198 OK (skipped=34) on merged tree; proof ledger clean and `QUEUE OK`.
- 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine untouched.

## Owner Studio Play checks on TahaLaptop

1. On a fresh profile, walk up to a find spot for a locked girl from each route (street, plaza, cutting bench, mine mouth, bottom of the mine, Great Tree route): her veil should drop, her detail should open unlocked, the count should go up by one, and her tier/family header should change.
2. Stay in the same spot and rejoin or respawn in her zone: the count must not change again, no repeated card refresh or unlock message should appear, and her detail must stay unlocked after rejoin.
3. Stand where two find spots are close enough to trigger in the same watch tick: both girls should unlock and the count should match both.
4. Meet a girl, leave, rejoin, and check the saved collection list has her once with no duplicate or unknown entries; the party edge and tier/family counts should match the met list.
