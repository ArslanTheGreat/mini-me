# NPC audit pass 68 captures (TEST ONLY)

- Fresh origin fetch before start: origin unchanged at `1eeb1d148`; fix/tests `e59efb7ec`.
- Fail-first on clean pre-fix worktree: 20 of 20 rounds failed (`Ran 20 tests FAILED (failures=15, errors=5)`).
- Old 13 Pass 4-9 tests with pinned Luau: `RAN=13 SKIPPED=0 FAILURES=0 ERRORS=0 OLD13 OK`.
- Focused pass 68 with pinned Luau: `Ran 20 tests OK`; focused without Luau: `Ran 20 tests OK (skipped=14)`.
- Pass 66 pins: `Ran 20 tests OK`; pass 67 pins: `Ran 20 tests OK`; all NPC suite: `Ran 1367 tests OK (skipped=186)`.
- Fresh origin before push: `42362e9e3` (card 79; pickaxe 114 and map 70 not present) merged keeping both sides in `2b6e0a2ef`; final count mirror `11258`.
- BETA/map byte-identical: DeepWellClient. GuidanceHud and HudLayout untouched; 26 hashes for 13 read-only names match live.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
