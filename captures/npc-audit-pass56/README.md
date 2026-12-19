# NPC audit pass 56 captures (TEST ONLY)

- Base fresh origin: main `4f18c516f` (no new origin commits at pass start).
- Fix/tests: `f87dda42a`.
- Fail-first on pre-fix HEAD `4f18c516f`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 56: `Ran 20 tests OK`.
- All NPC suite: `Ran 1132 tests OK (skipped=172)`.
- Stale pins refreshed tests only: 22 old NPC pins updated for per-player holds, walker cleanup and ride-safe TalkBox; no assertion weakened outside the old direct-attribute shapes.
- BETA/map byte-identical: NpcTalk, People, TalkBox, TownFolk and Guidance.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
