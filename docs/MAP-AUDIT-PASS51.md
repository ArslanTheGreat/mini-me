# Map audit pass 51 (TEST ONLY)

Pass 51 is a 20-round non-mine map scenery collision and physical cleanliness audit on main `a721795b2` (pass 50 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is the rocks, boulders, tree trunks, roots, branches, bushes, flowers, stumps and debris built by `RusticForms`, `RusticShapes`, `RusticLook`, `Clutter` and `GreatTreeRoute`. Checks cover CanCollide on big scenery the player walks through, CanCollide off thin parts that snag, CanTouch and CanQuery on scenery, hidden old shape colliders, thin Clutter rails and posts, solid RusticLook props and Great Tree walk surfaces for camera and interaction rays. Fixes keep the look unchanged. No mine work was done. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched.

## Round table

| Round | Fault and fix | Check |
| --- | --- | --- |
| 1 | `RusticForms.luau` buildTree() Tree trunk: The 3.4-wide Tree trunk was built with CanCollide=false, so a player could walk straight through a big trunk. | Set trunk.CanCollide = true; CanQuery and CanTouch stay false so the trunk never blocks a prompt or a touch handler. | `test_map_pass51_round01` failed first then OK; `captures/map-audit-pass51/round-01/`. Studio Play owed. |
| 2 | `RusticForms.luau` buildTree() Tree trunk split: The split tree trunk was built with CanCollide=false, so the fork could be walked through. | Set split.CanCollide = true; CanQuery and CanTouch stay false. | `test_map_pass51_round02` failed first then OK; `captures/map-audit-pass51/round-02/`. Studio Play owed. |
| 3 | `RusticForms.luau` buildTree() Root flare: The thick root flares at every trunk base were built with CanCollide=false and could be walked through. | Set rootFlare.CanCollide = true; the low 0.55 profile is stepped over, not through. | `test_map_pass51_round03` failed first then OK; `captures/map-audit-pass51/round-03/`. Studio Play owed. |
| 4 | `RusticForms.luau` Forms.rocks() Rock slab: The boulder rock slabs were built with CanCollide=false, so the visible rocks could be walked through. | Set slab.CanCollide = true; CanQuery and CanTouch stay false. | `test_map_pass51_round04` failed first then OK; `captures/map-audit-pass51/round-04/`. Studio Play owed. |
| 5 | `RusticForms.luau` hide() hidden old look: Hidden old trunks and canopies in RusticForms kept CanCollide, CanQuery and CanTouch on, leaving invisible colliders, query hits and touch handlers. | hide() now sets CanCollide=false, CanQuery=false and CanTouch=false when it hides a part. | `test_map_pass51_round05` failed first then OK; `captures/map-audit-pass51/round-05/`. Studio Play owed. |
| 6 | `RusticForms.luau` Forms.rocks() hidden old sphere: Hidden old geology spheres kept CanCollide, CanQuery and CanTouch on inside the new rock slabs, leaving an invisible collider. | Set d.CanCollide=false, d.CanQuery=false and d.CanTouch=false when the old sphere is hidden. | `test_map_pass51_round06` failed first then OK; `captures/map-audit-pass51/round-06/`. Studio Play owed. |
| 7 | `RusticShapes.luau` Shapes.start() hidden shape balls: Hidden old crown, shrub, flower, ivy and cloud balls kept CanCollide=true, leaving invisible colliders after the look was replaced. | Set d.CanCollide=false on every hidden old ball. | `test_map_pass51_round07` failed first then OK; `captures/map-audit-pass51/round-07/`. Studio Play owed. |
| 8 | `RusticShapes.luau` Shapes.start() hidden shape balls: Hidden old shapes kept CanTouch and CanQuery on, leaving invisible touch handlers and query hits. | Set d.CanTouch=false and d.CanQuery=false on every hidden old ball. | `test_map_pass51_round08` failed first then OK; `captures/map-audit-pass51/round-08/`. Studio Play owed. |
| 9 | `RusticShapes.luau` guardCliffGardens() hidden Moss crown: Hidden cliff-garden moss crowns kept CanCollide, CanQuery and CanTouch on, leaving invisible colliders on the cliff. | Set d.CanCollide=false, d.CanQuery=false and d.CanTouch=false when the cliff crown is hidden. | `test_map_pass51_round09` failed first then OK; `captures/map-audit-pass51/round-09/`. Studio Play owed. |
| 10 | `RusticLook.luau` part() helper: The RusticLook part helper forced every prop to CanCollide=false with no solid option, so all big props could be walked through. | Add a solid argument to part() and set p.CanCollide = solid and true or false; CanQuery and CanTouch stay false. | `test_map_pass51_round10` failed first then OK; `captures/map-audit-pass51/round-10/`. Studio Play owed. |
| 11 | `RusticLook.luau` windlass(): The windlass posts, beam, drum and bucket were non-colliding, so the mine windlass could be walked through. | Pass solid=true for the two posts, beam, drum and bucket; rope and crank stay decoration. | `test_map_pass51_round11` failed first then OK; `captures/map-audit-pass51/round-11/`. Studio Play owed. |
| 12 | `RusticLook.luau` scaffold(): The scaffold posts and planks were non-colliding, so the scaffold frames could be walked through. | Pass solid=true for the scaffold posts and planks; braces, straps and ladder rungs stay decoration. | `test_map_pass51_round12` failed first then OK; `captures/map-audit-pass51/round-12/`. Studio Play owed. |
| 13 | `RusticLook.luau` bellPost(): The town bell post was non-colliding, so the 8.4 tall post could be walked through. | Pass solid=true for the bell post; arm, bell, strap and rope stay decoration. | `test_map_pass51_round13` failed first then OK; `captures/map-audit-pass51/round-13/`. Studio Play owed. |
| 14 | `RusticLook.luau` cart(): The broken cart was non-colliding, so its bed, sides and wheels could be walked through. | Pass solid=true for the cart bed, sides, wheels and broken wheels; shaft and strap stay decoration. | `test_map_pass51_round14` failed first then OK; `captures/map-audit-pass51/round-14/`. Studio Play owed. |
| 15 | `RusticLook.luau` shrine(): The candle shrine was non-colliding, so its back and shelf could be walked through. | Pass solid=true for the shrine back and shelf; candles, flames and cloth stay decoration. | `test_map_pass51_round15` failed first then OK; `captures/map-audit-pass51/round-15/`. Studio Play owed. |
| 16 | `RusticLook.luau` cratesAndSacks(): The hoist crates and ore sacks were non-colliding, so the goods pile could be walked through. | Pass solid=true for both crates, the lid and both ore sacks; the crystal stays decoration. | `test_map_pass51_round16` failed first then OK; `captures/map-audit-pass51/round-16/`. Studio Play owed. |
| 17 | `Clutter.luau` queueRail() Queue rail: The 0.16 x 0.16 x 6.8 queue rail at the Cutting House line was collidable and snagged players. | Make the Queue rail non-colliding; the four solid queue posts stay. | `test_map_pass51_round17` failed first then OK; `captures/map-audit-pass51/round-17/`. Studio Play owed. |
| 18 | `Clutter.luau` lanternStand() Lantern stand post: The 0.16 x 3.2 lantern stand post on the street was collidable and snagged players. | Make the Lantern stand post non-colliding; the stand is decoration only. | `test_map_pass51_round18` failed first then OK; `captures/map-audit-pass51/round-18/`. Studio Play owed. |
| 19 | `Clutter.luau` pulleyBasket() Pulley post: The thin 0.2 x 3.0 pulley post stood at the first deck landing mouth and snagged the climb path. | Make the Pulley post non-colliding so the landing mouth stays clear. | `test_map_pass51_round19` failed first then OK; `captures/map-audit-pass51/round-19/`. Studio Play owed. |
| 20 | `GreatTreeRoute.luau` part() walk surfaces: GreatTreeRoute set CanQuery=false on every solid deck, step, landing and bridge, so camera and interaction rays ignored the walk surfaces. | Set p.CanQuery = collide and true or false; invisible edge guards still reset CanQuery=false right after they are made. | `test_map_pass51_round20` failed first then OK; `captures/map-audit-pass51/round-20/`. Studio Play owed. |

## Walk-path and other-lane notes

- Thin RusticLook parts (windlass rope and crank, scaffold braces, straps and ladder rungs, cart shaft and strap, shrine candles and cloth, crystal, lantern string posts) stay non-colliding, so no thin part snags and the pass 45-49 street route stays clear.
- The RusticLook windlass sits at the mine mouth only as look scenery; no mine/mouth collision, seam or payout was changed.
- Thin Clutter rails and posts (Cutting House queue rail, lantern stand post, pulley post at the first deck landing) are now decoration; the solid queue posts, stump, crate, cart and lantern housing are unchanged.
- GreatTreeRoute invisible edge guards and side guards still reset CanQuery=false right after they are made; the pass 45-47 stair, bridge and hollow mouths and lanes are unchanged, and the pass 47 lane widths still match.
- No Boofy read-only file was involved. Any shop or place prop outside these five modules was left alone.

## Checks

- Failing first: `Ran 20 tests in 0.008s FAILED (failures=20)` (`captures/map-audit-pass51/fail-first.log`).
- Focused pass 51: `Ran 20 tests in 0.003s OK` (`focused.log`); all five BETA/map pairs byte-identical (`cmp` OK).
- Own-lane pins: `test_map_pass41*` to `test_map_pass49*` -> `Ran 180 tests in 0.024s OK` (`own-lane.log`); stale pins refreshed in `test_map_pass41_round20`, `test_map_pass44_round02`, `test_map_pass44_round05`, `test_map_pass44_round06`, `test_map_pass34_round14` and `test_map_pass34_round15`.
- Map suite: `python3 -m unittest discover -s scripts/test -p 'test_map_*.py'` -> `Ran 1761 tests in 0.925s FAILED (failures=68, errors=1, skipped=825)`; 66 failures are prior outside-lane pins, 2 are the pass 49 pins `test_map_pass19_round12` and `test_map_pass19_round13` broken by origin card pass 50 `GirlCompanions`, and the 1 error `test_map_pass35_round9.test_guard` is pre-existing. No pass 41-51 or edited-module test failed (`map-suite.log`).
- Fix/tests commit `2889cc243`; proof `captures/map-audit-pass51/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 51` TEST ONLY ledger rows.

## Open items for Master in Studio Play

1. **Trunks, roots and rocks:** walk into gnarled and split trunks, root flares and boulder rock slabs; confirm the big scenery is solid, root flares are stepped over without snagging, and the player is not jittered, launched or wedged.
2. **Hidden old scenery:** check old tree spots, the cliff garden and boulder sites; confirm no invisible collider remains where old crowns, shrubs, flowers, ivy, clouds or spheres were hidden, and brushing bushes or branches triggers no touch handler, damage, pickup or error.
3. **RusticLook big props:** check the windlass, scaffold frames, bell post, broken cart, candle shrine and hoist crates/sacks; confirm they are solid and the thin rope, crank, ladder rungs, straps and candles do not snag. Confirm Claim, Cut, door and sign prompt rays still work.
4. **Clutter thin pieces:** check the Cutting House queue rail, the street lantern stand post and the first deck landing pulley post; confirm no snag and the street, plaza, Cutting House and climb landing paths stay clear.
5. **Great Tree climb:** walk the landing step, flights, decks, hollow and bridges; confirm the camera does not clip through the walk surfaces, all pass 45-47 stair, bridge and hollow mouths stay open, and prompts and signs still work. Confirm the mine was untouched and Output has zero red errors.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.

## Final origin merge

Origin/main `fd6f17622` (card audit pass 52 and pickaxe feel pass 87/88) was merged keeping both sides in `c53c1ae50`; pass 51 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9489; after merge focused pass 51 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.024s OK`, map suite `Ran 1761 tests in 0.933s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 51 or edited-module failure. Proof ledger clean, `QUEUE OK`.
