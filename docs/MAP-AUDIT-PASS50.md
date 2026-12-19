# Map audit pass 50 (TEST ONLY)

Pass 50 is a 20-round non-mine map text and sign audit on main `e97962980` (pass 49 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is every sign, board and carved mark built by the map modules: the CUTTING HOUSE board, claim plot sign boards, the carved junction sign, travel door name plates and the Great Tree climb mark. Checks cover text facing the read side, no mirrored or upside-down text, flush fit with no z-fight, no burial in a post, readable canvas size and label inset on thin and wide boards, tilted board geometry, and clearance from pass 48 prompt radii and the walk path. Work is in `CuttingHouse.luau`, `Claim.luau`, `Clutter.luau`, `TravelDoors.luau` and `GreatTreeRoute.luau`. No prop joint or mine work was done. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched.

## Round table

| Round | Fault and fix | Check |
| --- | --- | --- |
| 1 | `CuttingHouse.luau` build() Cutting board: The cutting board CanvasSize was fixed at 360x140, so a thin or resized board stretched the text aspect. | Use SurfaceGui SizingMode PixelsPerStud at 100 so the cutting sign keeps the board face aspect. | `test_map_pass50_round01` failed first then OK; `captures/map-audit-pass50/round-01/`. Studio Play owed. |
| 2 | `CuttingHouse.luau` build() Cutting board: The cutting board TextLabel filled the whole face and could clip letters at the board edge. | Inset the cutting label to 0.92 x 0.78 at 0.04, 0.11 and keep TextWrapped false. | `test_map_pass50_round02` failed first then OK; `captures/map-audit-pass50/round-02/`. Studio Play owed. |
| 3 | `CuttingHouse.luau` build() Cutting board: The cutting board surface stayed light-influenced and went dark at night. | Set LightInfluence 0 on the cutting board text so it reads at night and at distance. | `test_map_pass50_round03` failed first then OK; `captures/map-audit-pass50/round-03/`. Studio Play owed. |
| 4 | `Claim.luau` buildPlot() Sign post: The claim sign post was collidable inside the pass 48 claim prompt radius 6 and could block the player. | Make the claim sign post non-colliding. | `test_map_pass50_round04` failed first then OK; `captures/map-audit-pass50/round-04/`. Studio Play owed. |
| 5 | `Claim.luau` buildPlot() Sign post: The claim sign post was queryable inside the claim prompt radius and could block a prompt line-of-sight ray. | Make the claim sign post non-queryable. | `test_map_pass50_round05` failed first then OK; `captures/map-audit-pass50/round-05/`. Studio Play owed. |
| 6 | `Claim.luau` buildPlot() Sign post: The claim sign post ran 1.45 studs up through the sign board face. | Stop the post at the board bottom with postHeight = signY - signHeight / 2. | `test_map_pass50_round06` failed first then OK; `captures/map-audit-pass50/round-06/`. Studio Play owed. |
| 7 | `Claim.luau` board(): The claim board CanvasSize was fixed at 640x320, so a thin or wide board stretched the text aspect. | Derive the canvas width from the board face while holding 320 px high. | `test_map_pass50_round07` failed first then OK; `captures/map-audit-pass50/round-07/`. Studio Play owed. |
| 8 | `Claim.luau` board(): The claim text list filled the whole board width, so long names and trickle lines could clip on the edge. | Inset the list to 0.94 width at 0.03 offset. | `test_map_pass50_round08` failed first then OK; `captures/map-audit-pass50/round-08/`. Studio Play owed. |
| 9 | `Claim.luau` board(): The claim sign lines sat at the top of the board with a large blank band below. | Centre the claim UIListLayout vertically. | `test_map_pass50_round09` failed first then OK; `captures/map-audit-pass50/round-09/`. Studio Play owed. |
| 10 | `Claim.luau` board(): The claim board surface stayed light-influenced and went dark at night. | Set LightInfluence 0 on the claim board text. | `test_map_pass50_round10` failed first then OK; `captures/map-audit-pass50/round-10/`. Studio Play owed. |
| 11 | `Claim.luau` setLine(): setLine kept a stale colour when called with nil, so a cleared line could colour later text wrong. | Reset the line ink to the default light colour when colour is nil. | `test_map_pass50_round11` failed first then OK; `captures/map-audit-pass50/round-11/`. Studio Play owed. |
| 12 | `Clutter.luau` carvedSign(): The carved sign mark repeated the tilted board CFrame, so a tilt change could slide it off the board. | Share one boardCF between the carved sign board and mark. | `test_map_pass50_round12` failed first then OK; `captures/map-audit-pass50/round-12/`. Studio Play owed. |
| 13 | `Clutter.luau` carvedSign(): The carved sign mark back sat 0.005 inside the board face and could z-fight. | Place the mark at 0.095 on boardCF so its back is flush with the board front. | `test_map_pass50_round13` failed first then OK; `captures/map-audit-pass50/round-13/`. Studio Play owed. |
| 14 | `TravelDoors.luau` buildDoor() Sign: The door sign CanvasSize was fixed at 500x100 while the plate face is 5.8 x 1.1, distorting the door name aspect. | Derive the door sign canvas from the plate face size. | `test_map_pass50_round14` failed first then OK; `captures/map-audit-pass50/round-14/`. Studio Play owed. |
| 15 | `TravelDoors.luau` buildDoor() Sign: The door sign plate sat at z -0.62 and sank 0.105 into the lintel face. | Seat the sign back on the lintel face with signZ = -(post / 2 + signSize.Z / 2). | `test_map_pass50_round15` failed first then OK; `captures/map-audit-pass50/round-15/`. Studio Play owed. |
| 16 | `TravelDoors.luau` buildDoor() Sign: The door name label filled the whole plate and could clip against the edge. | Inset the door label to 0.94 x 0.82 at 0.03, 0.09. | `test_map_pass50_round16` failed first then OK; `captures/map-audit-pass50/round-16/`. Studio Play owed. |
| 17 | `TravelDoors.luau` buildDoor() Sign: An adopted legacy sign face could keep a stale SizingMode and ignore the new canvas. | Force FixedSize on the door sign face before setting the canvas. | `test_map_pass50_round17` failed first then OK; `captures/map-audit-pass50/round-17/`. Studio Play owed. |
| 18 | `GreatTreeRoute.luau` build() Climb mark: The climb mark ring copied a world CFrame with the mark tilt, so it could slide off the tilted mark. | Attach the ring in the mark own CFrame with markCF. | `test_map_pass50_round18` failed first then OK; `captures/map-audit-pass50/round-18/`. Studio Play owed. |
| 19 | `GreatTreeRoute.luau` build() Climb mark: The climb mark label filled the whole billboard and could clip the last word at the edge. | Inset the climb label to 0.92 x 0.8 at 0.04, 0.1. | `test_map_pass50_round19` failed first then OK; `captures/map-audit-pass50/round-19/`. Studio Play owed. |
| 20 | `GreatTreeRoute.luau` build() Climb mark: The climb mark billboard stayed light-influenced and went dark at night. | Set LightInfluence 0 on the climb mark billboard. | `test_map_pass50_round20` failed first then OK; `captures/map-audit-pass50/round-20/`. Studio Play owed. |

## Other-lane and Boofy sign notes

- `Shop_Sign` and `Shopfront` are place/Boofy-owned world props, not built by a map module. `Shop.luau` is one of Boofy's 13 read-only files. No map text builder exists for a stall board; this pass did not edit them. `ToyPalette.luau` only sets interactable rims for `Shop_Sign` and was not changed.
- `DeepWell.luau` has its own sign board; it is another lane and sits next to the mine/well scope, so it was not edited here. `VillageCavern.luau` quest marker and mine sign were also left alone because BETA and map copies differ in mine seam code and the mine/mouth stay out.
- Any shop board that needs a readable text fix in Studio Play should be reported to Boofy on his board.

## Checks

- Failing first: `Ran 20 tests in 0.007s FAILED (failures=20)` (`captures/map-audit-pass50/fail-first.log`).
- Focused pass 50: `Ran 20 tests in 0.004s OK` (`focused.log`); all five BETA/map pairs byte-identical (`cmp` OK).
- Own-lane pins: `test_map_pass41*` to `test_map_pass49*` -> `Ran 180 tests in 0.028s OK` (`own-lane.log`); stale pins refreshed in `test_map_pass43_round02` and `test_map_pass44_round18`.
- Map suite: `python3 -m unittest discover -s scripts/test -p 'test_map_*.py'` -> `Ran 1741 tests in 0.859s FAILED (failures=68, errors=1, skipped=825)`; 66 failures are prior outside-lane pins, 2 are the pass 49 pins `test_map_pass19_round12` and `test_map_pass19_round13` broken by origin card pass 50 `GirlCompanions`, and the 1 error `test_map_pass35_round9.test_guard` is pre-existing. No pass 41-50 or edited-module test failed (`map-suite.log`).
- Fix/tests commit `78ae71b29`; proof `captures/map-audit-pass50/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 50` TEST ONLY ledger rows.

## Open items for Master in Studio Play

1. **CUTTING HOUSE board:** read it from the plaza approach and from behind the bench; confirm both faces show the text the right way round, centred, not clipped, the same aspect as the board, and readable at night. Check the Cut prompt still shows only from the front at the pass 48 distance.
2. **Claim sign boards:** walk every plot; confirm the post does not block the claim pad or prompt, does not poke through the board, the owner/trickle/shelf lines are centred and not clipped, and a long player display name stays inside the board. Check both sides read right.
3. **Carved junction sign:** stand front and back at the junction; confirm the mark sits flush on the tilted board with no gap or z-fight, follows the tilt, and the Read prompt works at 7 studs without blocking the turn.
4. **Travel door signs:** read each door name from the approach side and at the arrival point in BETA and both map places; confirm the plate sits flush on the lintel, the name is not stretched or clipped, and the pass 48 prompt still belongs to one door.
5. **Great Tree climb mark:** look from the lookout and on the stair; confirm the brass ring stays on the tilted mark, the order line is not clipped, stays readable at distance and at night, and nothing blocks head height or ladders. Report any Boofy/place shop sign issue to his board; confirm the mine was untouched and Output has zero red errors.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.

## Final origin merge

Origin/main `45ed4fd0d` (pickaxe feel pass 86) was merged keeping both sides in `bd1a4f42f`; pass 50 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9369; after merge focused pass 50 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.024s OK`, map suite `Ran 1741 tests in 1.015s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 50 or edited-module failure. Proof ledger clean, `QUEUE OK`.

## Final origin merge 2

Origin/main `943c86477` (card audit pass 51) was merged keeping both sides in `cc00dbfbb`; pass 50 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9389; after merge focused pass 50 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.025s OK`, map suite `Ran 1741 tests in 0.761s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by card pass 50, and 1 pre-existing error; no pass 50 or edited-module failure. Proof ledger clean, `QUEUE OK`.
