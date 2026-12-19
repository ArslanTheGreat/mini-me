# Map audit pass 58 proofs (TEST ONLY)

Pass 58 is 20 fresh TEST ONLY rounds for map sound lanes on main `17fee2765`, claimed with a Central-time `FROM: BUCK` heading before source edits. Fix/tests commit `4ec71e699`. Targets: one bed set at a zone border in the zone the player actually stands in; Cutting House bench indoor ambience quieter than the street with the street bed fading out inside; creature or bird sound silent when its zone is not loaded and no queued burst on arrival; respawn inside a zone with no duplicated bed and no restart gap. Scope: non-mine map sound lanes only. Mine, mine mouth, seams, seam colours and payout were not touched. Movement stayed closed: `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` parse errors are reported only and were not touched. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched; no Studio writes, save or publish.

Pairs: `projects/hidden-gems/src/client/ZoneSoundscape.luau` and `projects/hidden-gems/src/server/Wildlife.luau` are map-only modules with no BETA copy, so no BETA/map mine-block difference applies. Pass 57 ZoneSoundscape behaviour is preserved.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.006s FAILED (failures=17, errors=3)`; all 20 new tests failed before the fixes.
- Focused pass 58: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Real Luau proof for ZoneSoundscape: `zone-headless-proof.log` -> `PASS58 ZONE HEADLESS PROOF OK: border single bed, bench fade/mix, respawn continuity` (`.tools/luau` runs the module with mocked Roblox services and exercises street to bench fade, cinder/abyss border conflicts, abyss respawn and stop).
- Real Luau proof for Wildlife (added in pass 59): `wildlife-headless-proof.log` -> `PASS59 WILDLIFE HEADLESS PROOF OK: in range plays, out of range never plays, no arrival burst, two players own zone` (`.tools/luau` loads the real Wildlife server module with the real Wildlife data and SoundAssets, checks in-range play, out-of-range silence, no arrival burst and two players in separate zones).
- Pass 57 ZoneSoundscape compatibility: `pass57-zs.log` -> `Ran 5 tests in 0.000s OK`.
- Related checks: `related.log` -> `Ran 6 tests in 0.001s OK`.
- Own-lane pins: `own-lane.log` -> `Ran 180 tests in 0.026s OK`.
- Map suite: `map-suite.log` -> `Ran 1901 tests in 1.085s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse errors in `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` are reported only, not edited.
- Count mirror: 10189 after origin `8dce1e2d6` merge keeping both sides in `e6d4ce2b3` (origin 10169 + 20 pass 58 tests); the merge refreshed 25 stale Ride absence pins tests only after origin landed BETA `Ride.luau`.
- Stale Ride absence pins: `stale-pins.log` -> `Ran 40 tests in 0.004s OK` (pass 54/55 pin files tests only).
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`. 20 `map pass 58` TEST ONLY ledger rows. Doc `docs/MAP-AUDIT-PASS58.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.
