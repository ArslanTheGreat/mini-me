# Card Audit Pass 50 proof (TEST ONLY)

- Base: main `52ac9c6f3` (pass 49 landed).
- Fix/tests commit: `de7de092b`.
- Test only: 0 Studio Play frames, no Studio writes, no save, no publish.
- Scope: floating companion placement, facing, hide/show and live data in `GirlCompanions.luau`; server card state and push snapshot in `GirlCards.luau`.
- BETA/map `GirlCompanions.luau` and `GirlCards.luau` are byte-identical (`cmp` OK).
- Fail-first on clean base `52ac9c6f3`: `Ran 20 tests in 0.006s FAILED (failures=20)`.
- Focused pass 50: `Ran 20 tests in 0.002s OK`.
- Card suite: `Ran 1138 tests in 0.381s OK (skipped=34)`.
- Discovery count: 9289 tests. Count mirror 9289 in `README.md` and `projects/hidden-gems/progress.json`.
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading: Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md` via `scripts/post_heading.py`.
- Proof files: `captures/card-audit-pass50/round-01..20/`, `fail-first.log`, `focused.log`, `card-suite.log`, `proof.md`.
- Studio Play on TahaLaptop is owed; this pass is static source and test proof only.
