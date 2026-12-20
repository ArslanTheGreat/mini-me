# NPC audit pass 61 captures (TEST ONLY)

- Fresh origin fetch before start: origin main equal to local HEAD `5992d7917`; merge no-op, no conflicts.
- Fix/tests: `0d33e49be`.
- Fail-first on clean pre-fix `5992d7917`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 61: `Ran 20 tests OK`.
- All NPC suite: `Ran 1232 tests OK (skipped=172)`.
- BETA/map byte-identical: People, TalkBox, Guidance, GuidanceHud, NpcTalk and TownFolk.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
