# NPC audit pass 64 captures (TEST ONLY)

- Fresh origin fetch before start: origin unchanged at `647cd1e69`; base merge `647cd1e69`.
- Fix/tests: `8deda5ed2`.
- Fail-first on clean pre-fix worktree: 20 of 20 rounds FAILED (`FAIL_FIRST_FAILURES=20`).
- Focused pass 64: `Ran 20 tests OK`; pass 62/63/64: `Ran 60 tests OK`.
- All NPC suite: `Ran 1292 tests OK (skipped=172)`.
- BETA/map byte-identical: GuidanceHud, TalkBox and HudLayout.
- HudLayout untouched; GuidanceHud recorded hash updated for the explicit HUD attribute change.
- Scratch guard proof changed one byte only in temporary copies and never touched the real read-only files.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
