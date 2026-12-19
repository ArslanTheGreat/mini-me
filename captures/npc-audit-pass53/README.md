# NPC audit pass 53 captures (TEST ONLY)

- Base: main `07f67ab99` (pass 52 landed).
- Fix/tests: `355279f63`.
- Fail-first on pre-fix HEAD: `Ran 20 tests in 3.043s FAILED (failures=20)`.
- Focused pass 53: `Ran 20 tests in 9.104s OK`.
- All NPC suite: `Ran 1072 tests in 11.343s OK (skipped=172)`.
- Count mirror before merge: 9689; final merged tree (`306172870`, origin `decc21371`): 9789 (9769 origin plus 20 pass 53); focused 20 OK, all NPC 1072 OK (skipped=172), old pins 2 OK.
- Second merge (`e978e0c18`, origin `5a26db06c`): final count mirror 9789; after merge focused 20 OK, all NPC 1072 OK (skipped=172).
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
