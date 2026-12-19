# Card audit pass 56 - 20 fresh fail-first card-lane clean-up and consistency rounds (TEST ONLY)

Pass 56 follows card audit pass 55 (`e65305133`) and keeps earlier passes intact. Pass 56 started on `e65305133`; origin/main `5a26db06c` was then merged fresh keeping both sides in `a38efc32f`. Origin/main then advanced to `828e28e70` (NPC audit pass 53) and was merged keeping both sides in `303c8bb1b`; the NPC TownFolk work stays untouched beside the card lane. 20 fresh fail-first rounds cover clean-up and consistency in `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau` and `FindGround.luau`. Fix/tests commit `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **CardArt stale comments disagreed with the real constants (comments wrong, source layout kept).** `CardArt.W = 132`, `H = 200`, `PICTURE = {6, 40, 84, 50}` are the live layout; comments still said 72 x 114, 60 x 56 at 6, 6, 96 x 140, minimum slot 72 x 114 and "end of build" upload text. Fixed comments in both BETA and map `CardArt.luau`; card style rules and card art untouched.
2. **GirlCardsClient dead code from passes 43-55 removed.** Removed no-op `refreshCompanion` and both calls, unused `shoulder` local/reset and Heartbeat bob, unused `pageClosePad` and `detailClosePad` bindings (kept the `addClosePad` calls), stale Pass 59 header. `waitForRemotes` now requires all four remotes (`State`, `SetParty`, `Changed`, `Reveal`) instead of only State and Reveal.
3. **GirlCompanions default party was invalid.** Default `{ "miner" }` changed to `{ "mica" }`, matching `GirlCards.STARTER`. The `cards` comment no longer lists the nonexistent `offset (CFrame)` field.
4. **FindGround caught up to pass 55.** Removed dead `IN` band table and `_ = IN`. Step changed from 7.5 x 1.4 x 7.5 at `p.Y - 0.7` to 2.8 x 1.4 x 2.8 with center `p.Y - (FIND_PLINTH_LIFT + FIND_GROUND_LIFT)` = `p.Y - 0.9`; lips changed from 0.9 x 1.0 x 7.2 at +/-3.9, `p.Y - 0.5` to 0.9 x 1.0 x 2.6 at +/-1.85, `p.Y - (FIND_PLINTH_LIFT + FIND_LIP_LIFT)` = `p.Y - 0.7`. `p` is the plinth center at base + 0.2, so both tops sit flush at the plinth base. The loose `^Find ` scan now skips `^Find ground `, `^Find step` and `^Find lip`. Top comment now says it protects existing Find plinth parts and that GirlCards builds the normal flush slabs afterward.
5. **FindTruth label offset named.** Added `FIND_LABEL_LIFT = 3.4` and used it in `billboard.StudsOffset`, matching `GirlCards.FIND_LABEL_LIFT` with no behavior change.
6. **Origin map-client fixes kept in both copies.** Origin main changed the map copies of `GirlCardsClient.luau` (removed duplicate unreachable `drawEdge` tail) and `GirlCompanions.luau` (moved `cardViewportLimit`/`cardViewportSlots` after `partySlotLimit`). Merge `a38efc32f` kept both sides and the same fixes were applied to the BETA copies so all six BETA/map pairs stay byte-identical. Three old viewport pins (`test_card_pass43_round09`, `test_card_pass44_round09`, `test_card_pass45_round11`) were refreshed to the reordered helpers.
7. **GirlCards had no source change.** `STARTER = "mica"` and `FIND_PLINTH_LIFT = 0.2` were already correct; the FindGround alignment uses them and the stale pass 55 pin was refreshed for the corrected plinth-center relation.

## Call coverage and attribute reads

- **Helper calls:** every local helper in the six files is called at least once; helper coverage is pinned by pass 56 round 10. Exported `CardArt.usesArt` and `CardArt.awaitsPicture` are called by tests/API only, not by the production client; kept as public helpers.
- **Attribute reads with writers:** `GirlCardsClient.luau` reads `EdgeMenu` and `HG_RevealCardOpen`; both have writers in the same client.
- **Owner note - attribute read with no writer:** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists anywhere in this repo. Likely written by a Boofy place script; reported only, not guessed or added.

## HUD 16-stud toast vs server 14-stud unlock (for owner; HUD not edited)

- **Finding:** server unlock radius is `MEET_RADIUS = 14` / `FIND_RADIUS = 14`, while the read-only HUD files `HudNotices.luau` (map copy) and `HudLayout.CrestRange` use 16 studs for the find hint toast. The toast can therefore show about 2 studs before the server will unlock.
- **Recommendation:** keep the server 14 authoritative and align the read-only HUD toast range to 14 so the hint and unlock use one radius. If the product wants an earlier warning hint, keep 16 deliberately and document it; do not silently keep two values. Do not edit HUD files in this pass.

## Checks

- Clean base `e65305133`: 20 pass 56 tests failed first, `Ran 20 tests FAILED (failures=20)` (`captures/card-audit-pass56/fail-first.log`).
- Focused pass 56 after fix: `Ran 20 tests in 0.152s OK` (`captures/card-audit-pass56/focused.log`).
- Card suite after fix: `Ran 1258 tests in 1.665s OK (skipped=34)` (`captures/card-audit-pass56/card-suite.log`).
- Merged tree `a38efc32f` (origin/main `5a26db06c`): focused pass 56 `Ran 20 tests OK` (`captures/card-audit-pass56/focused-merged.log`), card suite `Ran 1258 tests OK (skipped=34)` (`captures/card-audit-pass56/card-suite-merged.log`).
- Final merged tree `303c8bb1b` (origin/main `828e28e70`, NPC audit pass 53): focused pass 56 `Ran 20 tests OK` (`captures/card-audit-pass56/focused-merged2.log`), card suite `Ran 1258 tests OK (skipped=34)` (`captures/card-audit-pass56/card-suite-merged2.log`).
- Count mirror: `9749` before origin merges (9729 before pass 56 + 20 new); final `9809` on merged tree (origin 9789 + 20 pass 56 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- BETA/map pairs `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau` byte-identical; card style rules, card art, `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.
- Stale pins refreshed: `test_card_pass55_round20.py` and `card_pass55_pin.py` for FindGround plinth-center offsets and named lip X; `test_card_pass7_round08.py` slice boundary; `test_card_pass51_round15.py` dead helper assertion.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on TahaLaptop

1. Check the shoulder companion still floats and turns in `GirlCompanions` and there is no duplicate bob after removing the old `shoulder` Heartbeat code; check collection page and detail close pads still dismiss correctly.
2. Check a find plinth in Play: normal BETA boot should show one flush 2.8 slab, no duplicate step/lips from `FindGround`, and the crest/label heights unchanged.
3. Observe the HUD find hint toast near a find: confirm whether the owner wants it aligned to 14 studs (recommended) or kept at 16; HUD files were not edited.
4. Confirm card face, tap page, edge cards and reveal cinema look unchanged after the CardArt comment-only cleanup and GirlCardsClient dead-code removal.
5. Pass 55's 14 mine spots and Great Tree bridge/plinth checks remain owed from pass 55.
