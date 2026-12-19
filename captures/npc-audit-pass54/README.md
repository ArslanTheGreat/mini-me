# NPC audit pass 54 captures (TEST ONLY)

- Base: main `828e28e70` (pass 53 landed).
- Fix/tests: `fdab0c453`.
- Fail-first on pre-fix HEAD: `Ran 20 tests in 0.016s FAILED (failures=20)`.
- Focused pass 54: `Ran 20 tests in 0.014s OK`.
- All NPC suite: `Ran 1092 tests in 13.829s OK (skipped=172)`.
- Old pins refreshed and passing: `Ran 3 tests in 0.003s OK`.
- BETA/map byte-identical: NpcTalk, TalkBox and TownFolk; Guidance keeps its intentional map block and carries the same Sedge hint change in both copies.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
