# NPC audit pass 55 captures (TEST ONLY)

- Base after fresh origin merge: main `3cf6e494d` (fast-forward from pass 54 head `03993f8bc`, keeps all pass 54 work; includes newer Boofy commits).
- Fix/tests: `e5568d3d7`.
- Fail-first on pre-fix HEAD: `Ran 20 tests in 0.036s FAILED (failures=20)`.
- Focused pass 55: `Ran 20 tests in 0.005s OK`.
- All NPC suite: `Ran 1112 tests in 5.902s OK (skipped=172)`.
- Stale pins refreshed tests only: origin removed dark_tier and changed Guidance/NpcTalk wording; pass 51 hasProgress pin follows pass 55 hasTalkMemory; pass 54 round 14/16 follow two remaining Sedge hints.
- BETA/map byte-identical: People, TownFolk, NpcTalk and Guidance.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
