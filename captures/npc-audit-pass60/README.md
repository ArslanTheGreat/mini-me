# NPC audit pass 60 captures (TEST ONLY)

- Fresh origin fetch before start: origin main equal to local HEAD `b09f7a88c`; merge no-op, no conflicts.
- Fix/tests: `304ae3383`.
- Fail-first on clean pre-fix `b09f7a88c`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 60: `Ran 20 tests OK`.
- All NPC suite: `Ran 1212 tests OK (skipped=172)`.
- BETA/map byte-identical: People, TalkBox, Guidance, GuidanceHud, NpcTalk and TownFolk.
- Data report: TownFolk 9/9, Abyss region NPCs 8/8, Wayfarers 3/3 have usable talk lines; none missing.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
