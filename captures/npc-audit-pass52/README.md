# NPC audit pass 52 captures (TEST ONLY)

- Base: main `51e6c6661` (pass 51 landed).
- Fix/tests: `5457c4811`.
- Fail-first on pre-fix HEAD: `Ran 20 tests in 0.005s FAILED (failures=20)`.
- Focused pass 52: `Ran 20 tests in 0.004s OK`.
- All NPC suite: `Ran 1052 tests in 0.931s OK (skipped=172)`.
- Count mirror before merge: 9609; final merged tree (`453041fcf`, origin `24eb0380c`): 9669 (9649 origin plus 20 pass 52); focused 20 OK, all NPC 1052 OK (skipped=172), map pass 52 wait pins 5 OK.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
