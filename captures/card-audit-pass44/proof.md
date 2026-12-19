# Card audit pass 44 proof (TEST ONLY)

- **Scope:** TEST ONLY, 0 Studio Play frames, 0 PC-only frames; no Studio writes, no save, no publish.

- **Fail-first:** `captures/card-audit-pass44/fail-first.log` (copy `fail-first.txt`): all 20 rounds failed on clean HEAD `08ead204c` before the fixes. `Ran 20 tests in 0.010s FAILED (failures=19, errors=1)`.

- **After fixes:** `captures/card-audit-pass44/round-tests.log`: `Ran 20 tests in 0.004s OK`.

- **Card suite:** `captures/card-audit-pass44/card-suite.log`: `Ran 1018 tests in 0.411s OK (skipped=34)`.

- **Round proof:** `captures/card-audit-pass44/round-01..20/` each has `checks.log` (fail-first + after-fix), `evidence.json`, `report.md` and the test file copy.

- **Rounds:** R01 face finite numbers; R02 row minimum and unique names; R03 face split finiteRect and gap; R04 stats slack guard; R05 detail finite viewport; R06 detail camera viewport reflow; R07 same-card scroll reset; R08 detail metrics viewport fields; R09 card slot thresholds 700/1280; R10 applyCardVisibility redraw; R11 RenderStepped restore; R12 B same-frame apply; R13 early talkFlagOpen; R14 EdgeMenu attribute pcall; R15 late talkFlagOpen; R16 closePage scroll helper; R17 togglePage reflow helper; R18 server broken save type guard; R19 server push clean party; R20 server reveal failure log.
