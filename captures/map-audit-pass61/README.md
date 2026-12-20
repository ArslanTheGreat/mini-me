# Map audit pass 61 proofs (TEST ONLY)

Pass 61 is 20 fresh TEST ONLY rounds for the map lanes on main `ca2f76cb4`, claimed with a Central-time `FROM: BUCK` heading before edits. Fix/tests commit `aa4a89df2`. Targets: (1) real TravelDoors headless proofs for Hollow Lanterns and Lost Meridian with real `Config.Warp` values and 8 second cooldown, prompt blocked on cooldown, no double travel and sound only on a real accepted pass; (2) two players through the same door at the same second each get own cooldown, one travel each and no shared block; (3) a player travels while holding a tool and keeps the tool, Backpack tool and pickaxe carry state with no stale carry; (4) Wildlife data report for all 19 creatures, real non-empty SoundAsset ids and cues that would warn today. Scope: map lanes only. Mine, mine mouth, seams, colours and payout were not touched. Movement stayed closed; `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` parse errors are reported only and were not edited. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

Pairs: `projects/hidden-gems/Server/TravelDoors.luau` and `projects/hidden-gems-beta/src/server/TravelDoors.luau` are byte-identical after the same pass 61 deferred-sound change in both copies; there is no origin BETA-only mine block in this file, so no BETA/map difference applies. `PickaxeCarry.luau` and `ToolOwn.luau` map/BETA copies are also byte-identical and were not edited. `Wildlife.luau` and `SoundAssets.luau` data were read only for the report.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.007s FAILED (failures=1, errors=19)`; all 20 new tests failed before the proof logs.
- Focused pass 61: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Real TravelDoors other-doors proof: `traveldoors-other-doors-proof.log` -> `PASS61 TRAVELDOORS OTHER DOORS PROOF OK`; real TravelDoors loaded at HollowLanterns 107283362385679 and LostMeridian 86033568702773 with real `Config.Warp` values and cooldown 8; each builds 2 doors; walk and ride cues play once; retry at 0.5 s and 7.9 s is blocked with no double travel; refused TeleportAsync plays no sound and accepted retry plays once; rolloff min 12 max 48 near 1.000 edge 0.000 far 0.000.
- Real two-players proof: `two-players-proof.log` -> `PASS61 TWO PLAYERS SAME DOOR PROOF OK`; two players trigger the same door in the same second, both travel and each gets a pass sound (`travels=2`, `sound per real pass: 2`); player C travels inside player A cooldown; A retry stays blocked; per-player cooldown and no shared block.
- Real tool-carry proof: `tool-carry-travel-proof.log` -> `PASS61 TOOL CARRY TRAVEL PROOF OK`; held pickaxe Tool and Backpack lantern survive a real TravelDoors pass, Tool destroyed 0, carry attrs unchanged 1.
- Real Wildlife data report: `wildlife-data-report.log` -> `PASS61 WILDLIFE DATA REPORT OK`; all 19 creatures listed with real non-empty `rbxasset://sounds/...` ids; `allCueIdsReal=1`, `warnCues=0`, `CUES THAT WOULD WARN TODAY: none`.
- Pass 60 focused: `pass60-focused.log` -> `Ran 20 tests in 0.002s OK`; pass 57 focused: `pass57-focused.log` -> `Ran 20 tests in 0.002s OK`; pass 59 focused: `pass59-focused.log` -> `Ran 20 tests in 0.002s OK`; pass 60 Wildlife proof still OK (`pass60-wildlife-proof.log`).
- Map suite: `map-suite.log` -> `Ran 1961 tests in 0.910s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited TravelDoors files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported only.
- Count mirror: 10414 (origin 10394 + 20 pass 61 tests) before any late origin merge.
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`; 20 `map pass 61` TEST ONLY ledger rows; doc `docs/MAP-AUDIT-PASS61.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.


## Merged checks after fresh origin `b2ab1200c`

- Fresh origin `main` advanced to `b2ab1200c` (card audit passes 68 and 69, pickaxe feel pass 103, NPC audit pass 58) before push; merged keeping both sides in `6c1609645`.
- `merged-focused.log`: `Ran 20 tests in 0.003s OK`.
- `merged-map-suite.log`: `Ran 1961 tests in 0.857s OK (skipped=825)`.
- `merged-pickaxe103-focused.log`, `merged-npc58-focused.log`, `merged-card69-focused.log`, `merged-card68-focused.log`: each `Ran 20 tests ... OK`.
- Final count mirror 10495 (origin 10475 + 20); TravelDoors map/BETA byte-identical; PickaxeCarry and ToolOwn unchanged from origin and not edited by pass 61.
