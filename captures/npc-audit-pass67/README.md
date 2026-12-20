# NPC audit pass 67 captures (TEST ONLY)

- Fresh origin fetch before start: origin unchanged at `b0fddc0f7`; fix/tests `71dfa6175`.
- Fresh origin fetch before close-out: `5ce298add` (pickaxe feel pass 113, map audit pass 69) merged in `59073a4ea` keeping both sides; final fresh origin before push: `e8859a485` (card audit pass 78) merged keeping both sides in `d1daf61d3`; final count mirror `11218`.
- Fail-first on clean pre-fix worktree: 20 of 20 rounds FAILED (`Ran 20 tests FAILED (failures=20)`).
- Focused pass 67: `Ran 20 tests OK`; pass 66 pins: `Ran 20 tests OK`; all NPC suite: `Ran 1347 tests OK (skipped=172)`.
- Full suite after fresh origin merge: `Ran 11198 tests` with baseline failures/errors outside the NPC lane (`FAILED (failures=491, errors=68, skipped=1884)`); count mirror verified by maintain at `11218`.
- BETA/map byte-identical: DeepWellClient. GuidanceHud and HudLayout untouched; 26 hashes for 13 read-only names match live.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
