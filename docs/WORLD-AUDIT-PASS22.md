# WORLD-AUDIT-PASS22 - world-side lane, Pass 22 (TEST ONLY)

Pass 22 of the world-side lane, on newest fetched `origin/main` (`81d6bf3d7`). World pass 21 is closed, so pass 22 was free; no closed pass was touched. All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish. `SAVE-LOCK.md` untouched. Boofy's 13 read-only files, protected `Pickaxe.luau` and other lanes' source untouched.
- **Method:** 20 fresh rounds in world-side modules only: `Clutter`, `TravelDoors`, `FloorPatch`, `RusticFinish`, `RusticLook`. Each round wrote a failing test first (`scripts/test/test_world_pass22_roundNN.py`; baseline all 20 failed: 20 failures), made a small guard fix in BETA source, synced the matching `projects/hidden-gems` map copy byte-identical, recorded the round here, added a `world pass 22` TEST ONLY row to `docs/PROOF-LEDGER.md`, recorded proof under `captures/world-audit-pass22/round-NN/` (report.md, evidence.json, checks.log), posted a `FROM: BUCK` `claim holds;` heading, and pushed to `main`.
- **No mine interior work:** no seam colour, seam break, seam payout or mine light edit; no mine builder was touched.
- **Fix commit:** R1-R20 `f85a4be87`.

## Rounds

| # | Module | Fault | Fix | Test |
| --- | --- | --- | --- | --- |
| 1 | `Clutter.bucket` | Clutter.bucket accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round01.py` failed first, then OK. |
| 2 | `Clutter.broom` | Clutter.broom accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round02.py` failed first, then OK. |
| 3 | `Clutter.stump` | Clutter.stump accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round03.py` failed first, then OK. |
| 4 | `Clutter.ledger` | Clutter.ledger accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round04.py` failed first, then OK. |
| 5 | `Clutter.queueRail` | Clutter.queueRail accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round05.py` failed first, then OK. |
| 6 | `Clutter.timberProp` | Clutter.timberProp accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round06.py` failed first, then OK. |
| 7 | `Clutter.ladder` | Clutter.ladder accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round07.py` failed first, then OK. |
| 8 | `Clutter.winch` | Clutter.winch accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round08.py` failed first, then OK. |
| 9 | `Clutter.canaryLamp` | Clutter.canaryLamp accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round09.py` failed first, then OK. |
| 10 | `Clutter.pulleyBasket` | Clutter.pulleyBasket accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round10.py` failed first, then OK. |
| 11 | `Clutter.lookoutSeat` | Clutter.lookoutSeat accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round11.py` failed first, then OK. |
| 12 | `Clutter.carvedSign` | Clutter.carvedSign accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round12.py` failed first, then OK. |
| 13 | `Clutter.ropeCoil` | Clutter.ropeCoil accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round13.py` failed first, then OK. |
| 14 | `Clutter.shrine` | Clutter.shrine accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. | Now also rejects a CFrame whose position is not finite. | `test_world_pass22_round14.py` failed first, then OK. |
| 15 | `TravelDoors.piece` | TravelDoors.piece accepted a non-finite size or CFrame, so a door part reached the engine with bad values. | Now returns nil unless size and at are finite. | `test_world_pass22_round15.py` failed first, then OK. |
| 16 | `TravelDoors.buildDoor` | TravelDoors.buildDoor indexed door.here with no guard, so a door table without a Vector3 here errored. | Now returns nil unless door.here is a finite Vector3. | `test_world_pass22_round16.py` failed first, then OK. |
| 17 | `TravelDoors.watchArrival` | TravelDoors.watchArrival accepted any Instance as player, so a non-Player errored on CharacterAdded. | Now returns unless player is a Player. | `test_world_pass22_round17.py` failed first, then OK. |
| 18 | `FloorPatch.slab` | FloorPatch.slab accepted a non-finite CFrame, so a patch part was built at a bad position. | Now returns nil unless cf is finite. | `test_world_pass22_round18.py` failed first, then OK. |
| 19 | `RusticFinish.part` | RusticFinish.part accepted a non-finite CFrame or size, so a finish part reached the engine with bad values. | Now returns nil unless cf and size are finite. | `test_world_pass22_round19.py` failed first, then OK. |
| 20 | `RusticLook.shrine` | RusticLook.shrine set light.Parent to flame without checking flame, so a nil part errored before flicker ran. | Now wraps the candle light and flicker in if flame then. | `test_world_pass22_round20.py` failed first, then OK. |

## Close-out

- **Status:** 20 of 20 rounds fixed. 5 BETA/map pairs byte-identical: `Clutter`, `TravelDoors`, `FloorPatch`, `RusticFinish`, `RusticLook`.
- **Own-lane pins:** no own-lane pin needed an update; the new finite checks sit after the old type guards, so earlier pins still hold. No assertion was weakened.
- **Checks:** focused pass 22 `Ran 20 tests OK` after failing first `FAILED (failures=20)`; world suite `test_world*.py` `Ran 505 tests FAILED (failures=6)` with 0 pass 22 failures (pre-existing outside-lane stale pins: TalkBox pass 12 r10, VillageCavern pass 4 r20 x2 and pass 5 r3, UndergroundLight pass 4 r8 x2); map suite `test_map*.py` `Ran 1501 tests FAILED (failures=7, errors=1, skipped=891)` with 0 pass 22 failures (pre-existing outside-lane failures untouched: People pass 19 r19, map pass 19 r4, DeepWell pass 2 r3 and pass 35 r9 error, Wallet pass 32 r13/r15/r16/r17); `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` `QUEUE OK`. Logs in `captures/world-audit-pass22/`.
- **Open / Lock / Play:** TEST ONLY, 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop is owed (one real proof is enough). `SAVE-LOCK.md` read only, untouched; no save, no publish; no movement work (closed through pass 48); no NPC, card, pickaxe, map pass 39 or mine interior work started.
