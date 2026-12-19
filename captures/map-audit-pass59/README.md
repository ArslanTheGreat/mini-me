# Map audit pass 59 proofs (TEST ONLY)

Pass 59 is 20 fresh TEST ONLY rounds for the map sound lanes on main `e81b33ed3`, claimed with a Central-time `FROM: BUCK` heading before edits. Fix/tests commit `6b6ad54f2`. Targets: (1) real Wildlife headless proof for the pass 58 unloaded-zone case saved under captures; (2) two players in different zones hear only their own zone; (3) travel door at the edge of hearing range respects distance per listener; (4) respawn at the spawn point leaves no duplicate effects or beds and one clean set. Scope: non-mine map sound lanes only. Mine, mine mouth, seams, colours and payout were not touched. Movement stayed closed; `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` parse errors are reported only and were not edited. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

Pairs: `projects/hidden-gems/src/server/Wildlife.luau` and `projects/hidden-gems/src/client/ZoneSoundscape.luau` are map-only with no BETA copy. `projects/hidden-gems/Server/TravelDoors.luau` was already correct and was not edited; the check is recorded in `travel-hearing.log`.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.004s FAILED (failures=8, errors=12)`; all 20 new tests failed before source edits and proof logs.
- Focused pass 59: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Real Wildlife headless proof: `wildlife-headless-proof.log` -> `PASS59 WILDLIFE HEADLESS PROOF OK: in range plays, out of range never plays, no arrival burst, two players own zone`; real Wildlife module loaded with real Wildlife data and SoundAssets, 19 creatures built.
- Pass 58 Wildlife proof copy: `captures/map-audit-pass58/wildlife-headless-proof.log` (same log, every pass 58 target now has a real proof).
- Real respawn headless proof: `respawn-proof.log` -> `PASS59 RESPAWN PROOF OK: spawn one clean bed, no duplicate effects or beds` with `duplicateBeds=0`, `streetPlaying=1`, `ONE CLEAN SET: 1`.
- Travel door per-listener check: `travel-hearing.log` -> `PASS59 TRAVEL PER-LISTENER OK`; near 1.000 at 0, edge 0.000 at 48, far 0.000 at 60; PassSound parent rift, rolloff 48, min distance 12.
- Pass 57 ZoneSoundscape compatibility: `pass57-zs.log` -> `Ran 5 tests in 0.000s OK`.
- Related checks: `related.log` -> `Ran 6 tests in 0.001s OK`.
- Map suite: `map-suite.log` -> `Ran 1921 tests in 0.844s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse errors reported only.
- Count mirror: 10294 after origin 12aa81c6b was merged keeping both sides in PASS59_MERGE (origin 10274 + 20 pass 59 tests).
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`; 20 `map pass 59` TEST ONLY ledger rows; doc `docs/MAP-AUDIT-PASS59.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.
