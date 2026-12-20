# NPC audit pass 62 captures (TEST ONLY)

- Fresh origin fetch before start: origin main `8fa41f300` (card 72, pickaxe 106) merged keeping both sides in `ac609c02e`; no conflicts.
- Fix/tests: `7c20958a5`.
- Fail-first on clean pre-fix `ac609c02e`: 20 of 20 rounds FAILED (`FAIL_FIRST_FAILURES=20`).
- Focused pass 62: `Ran 20 tests OK`.
- All NPC suite: `Ran 1252 tests OK (skipped=172)`.
- BETA/map byte-identical: People, TalkBox, Guidance, GuidanceHud, NpcTalk, TownFolk and HudLayout.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
