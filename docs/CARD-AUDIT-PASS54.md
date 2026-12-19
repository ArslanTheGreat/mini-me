# Card audit pass 54 - 20 fresh fail-first find spot map alignment, reachability and crowding rounds (TEST ONLY)

Pass 54 follows card audit pass 53 (`68d1e87dd`) and keeps earlier passes intact. Main was checked at `68d1e87dd`; no pass 54 artifacts existed. Twenty fresh fail-first rounds check all 43 find spots in `Roster.placed()` against the real map data and map module bounds: zone bounds and floor heights, solid props, reachable ground within the 14-stud meet radius, duplicate or crowded spots, overlap with Claim pads, TravelDoors and the Cutting bench, BETA/map mirror zone bases, and the mine spot data. Fix/tests commit `99d2eba96`; close-out commit `73c9b7138`; origin/main `eb0034655` merged keeping both sides in `d45b6b367`; then origin/main `dbe846ebb` (map audit pass 53) merged keeping both sides in `87d39b8d5`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Faults found and fixed

1. **Street, plaza and Cutting spots floated 12.5 studs above the real map floor.** The map floor at street, plaza and Cutting House is y=0.00 to 0.03 in `projects/hidden-gems-beta/extracted/village/village-datamodel.json`, while `Roster.zones` used y=12.5. Every one of the 23 above-ground spots in those zones sat 12.47 to 12.50 studs above the floor. Fix in both `projects/hidden-gems-beta/src/shared/Roster.luau` and `projects/hidden-gems/Shared/Roster.luau`: `street` base `Vector3.new(3880, 0, 902)` and `plaza` base `Vector3.new(4056, 0, 800)`.
2. **Two Cutting spots overlapped the Cutting House bench plinth.** The Cutting base at `(4148, 12.5, 764)` put its row at z=762, inside the bench plinth footprint (center 4148,764; find plinth half 1.3 studs). Mica at `(4146, 762)` and Tavi at `(4151, 762)` overlapped the plinth. Fix: `cutting` base `(4148, 0, 760)` in both Roster copies, moving the row to z=758, 6 studs from bench center and clear of the plinth. Pippa, Tove, Mica, Tavi and June are now at `(4136, 0, 758)` to `(4156, 0, 758)`.
3. **No other spot fault found after the fix.** All 23 ground spots are inside their hint zone bounds, on the floor (0.00 to 0.03), clear of solid props, with clear standable ground within 14 studs; none needs a jump, climb or sealed route. All 29 above-ground spots are distinct: no two girls share a spot; minimum spacing is 5.0 studs outside the tree and 7.0 studs on it. No spot sits in a Claim pad or scan area (Claim scans from x>=4210), no spot overlaps a TravelDoors door (nearest door center at 4022,802 or 4022,816, at least 22 studs from any spot), and no ground spot overlaps the Cutting bench or plinth.
4. **Great Tree route stops stay valid.** The six stops sit on the real `GreatTreeRoute` deck, stair and hollow surfaces: orla `(4124, 23.0, 786)`, brannoc `(4132.5, 23.0, 786)`, ode `(4140.5, 23.0, 786)`, sera `(4160, 33.8, 786)`, dora `(4160, 33.6, 779)`, ede `(4160, 40.4, 762)`. Zone bounds checked: street x3680..4300 z878..922; plaza x4010..4104 z780..830; cutting x4120..4180 z736..800; tree x4124..4160 z762..786.
5. **BETA and map Roster copies stay aligned on the six zone bases.** Both files get the same street, plaza and cutting values; the map copy keeps its extra non-find zone keys. `GirlCards.luau` is unchanged this pass; card style rules, card art, movement, protected files and `SAVE-LOCK.md` are untouched.

## Spot list checked (above ground)

- **Street (11):** wrenna `(3868,0,900)`, cass `(3873,0,900)`, nell `(3878,0,900)`, mira `(3883,0,900)`, pip `(3888,0,900)`, hild `(3893,0,900)`, mara `(3868,0,905)`, kit `(3873,0,905)`, sook `(3878,0,905)`, letty `(3883,0,905)`, ria `(3888,0,905)`. (11 street rows; all inside bounds and clear at the spot. Wrenna sits 4 studs from a PlanterWall but the spot and standable ground are clear.)
- **Plaza (7):** bess `(4044,0,798)`, ivo `(4049,0,798)`, lune `(4054,0,798)`, greta `(4059,0,798)`, anwe `(4064,0,798)`, coby `(4069,0,798)`, peg `(4044,0,803)` — all inside bounds and clear; nearest TravelDoors center is at least 22 studs away.
- **Cutting (5):** pippa `(4136,0,758)`, tove `(4141,0,758)`, mica `(4146,0,758)`, tavi `(4151,0,758)`, june `(4156,0,758)` — clear of bench plinth; Tove is 4 studs from a PortalPillar but the spot and standable ground are clear.
- **Great Tree route (6):** orla, brannoc, ode, sera, dora, ede as above.

## Mine owner notes

- The 14 mine spots are untouched: 8 `cave` (`mine mouth`) around base `(4000, 12.5, 748)` and 6 `deep` (`bottom of the mine`) around base `(4046, -18, 770)`. Data is consistent with the hints: each spot is inside its mine zone, the two groups are separated by at least 14 studs, and each group sits within 14 studs of its zone base in xz. Per the pass rule, mine interior files were not read or touched, so the y=12.5 and y=-18 bases and the 14-stud walkable reachability inside the mine could not be checked against mine geometry. Owner should confirm in Studio Play.

## Checks

- Clean base `68d1e87dd`: `Ran 20 tests in 0.123s` `FAILED (failures=20)` (`captures/card-audit-pass54/fail-first.log`).
- Focused pass 54 after fix: `Ran 20 tests in 1.013s` `OK` (`captures/card-audit-pass54/focused.log`).
- Card suite after fix: `Ran 1218 tests in 1.431s` `OK (skipped=34)` (`captures/card-audit-pass54/card-suite.log`).
- Count mirror: `9549` Python tests before origin merge (9529 before pass 54 + 20 new); `9629` Python tests after first merge `d45b6b367` (origin/main `eb0034655`), and `9649` Python tests final on the merged tree after second merge `87d39b8d5` (origin/main `dbe846ebb`, map audit pass 53 kept both sides). Focused 20 OK and card suite 1218 OK (skipped=34) reconfirmed on the merged tree.
- `python3 scripts/proof_ledger.py --check`: clean after rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`, UTC timestamp changed to Central-time `FROM: BUCK` on `BOARD-BUFFY.md`; heading and count tests pass.
- Origin/main `eb0034655` merged keeping both sides in `d45b6b367`; final count mirror `9629` on that tree. Then origin/main `dbe846ebb` merged keeping both sides in `87d39b8d5`; final count mirror `9649` on merged tree; focused 20 OK and card suite 1218 OK (skipped=34) reconfirmed on final merged tree; proof ledger clean and `QUEUE OK`.
- BETA and map `Roster.luau` zone bases identical; both copies compared.
- 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine and card art untouched.

## Owner Studio Play checks on TahaLaptop

1. Walk up to a street spot (for example Wrenna at 3868,900) and a plaza spot (for example Bess at 4044,798): the find plinth should sit on the paving, not float 12.5 studs up, and the girl should unlock when you stand in her zone.
2. Walk along the Cutting House bench row to Mica and Tavi: their plinths should sit on the open paving at z=758, clear of the bench plinth, and all five Cutting girls should unlock from the bench approach without stepping on the bench.
3. Check the six Great Tree route stops up the route: no stop should need a jump or float off its deck, stair or hollow.
4. Confirm the mine mouth and bottom of the mine spots still sit on their floor and unlock within 14 studs; these are owner checks because mine interior geometry was not read this pass.
