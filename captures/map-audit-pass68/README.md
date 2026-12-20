# Map Audit Pass 68 captures (TEST ONLY)

Single lane close-out for Map Audit Pass 68. 0 Studio Play frames, no Studio writes/save/publish. Everything here is proof evidence only; no source behavior changed.

- `pass68_end_to_end.luau` - one scripted ordered run loading the real `TravelDoors.luau` twice and real `ZoneSoundscape.luau` once, with combined mocks. Run with `.tools/luau captures/map-audit-pass68/pass68_end_to_end.luau`.
- `end-to-end-proof.log` - real run output; `PASS68 END TO END PROOF OK`, `END_TO_END_ONE_RUN=1`, and every step marker in order.
- `map-suite-run1.log`, `map-suite-run2.log` - two back-to-back map suite runs (both `Ran 2081 tests`, `OK (skipped=825)`).
- `suite-twice-compare.log` - comparison (`RUN1_RAN=2081`, `RUN2_RAN=2081`, `RUN1_SKIPPED=825`, `RUN2_SKIPPED=825`, `SUITE_TWICE_SAME=1`, `FLAKY_TEST=none`, `PASS68 SUITE TWICE OK`).
- `copy-pairs.log` - every lane BETA/map pair listed as SAME, BETA_MINE_BLOCK, or MAP_ONLY; `PASS68 COPY PAIRS OK`.
- `fail-first.log` - 20 pass68 tests fail first: `Ran 20 tests`, `FAILED (failures=20)`.

Ledger and doc: `docs/MAP-AUDIT-PASS68.md`, `docs/PROOF-LEDGER.md` (20 TEST ONLY rows). Protected HUD files and pickaxe/tools files untouched.
