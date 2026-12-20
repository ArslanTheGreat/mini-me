# NPC audit pass 65 captures (TEST ONLY)

- Fresh origin fetch before start: origin unchanged at `dc9a9d3d7`; base merge `dc9a9d3d7`.
- Fix/tests: `502443bec`.
- Fail-first on clean pre-fix worktree: 20 of 20 rounds FAILED (`FAIL_FIRST_FAILURES=20`).
- Focused pass 65: `Ran 20 tests OK`; pass 63/64/65: `Ran 140 tests OK (skipped=16)`.
- All NPC suite: `Ran 1312 tests OK (skipped=172)`.
- BETA/map byte-identical: GuidanceHud, TalkBox and HudLayout.
- HudLayout untouched at pass 63 hash; only the recorded GuidanceHud hash updated for the card page hint queue; other 11 read-only names untouched.
- Target 2 already correct: model check shows talk box clear of live travel wait line and unchanged when countdown ends at 320x568 and 360x640.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
