# Card audit pass 42 proof (TEST ONLY)

- **Scope:** TEST ONLY, 0 Studio Play frames, 0 PC-only frames; no save, no publish.

- **Fail-first:** `captures/card-audit-pass42/fail-first.log` (copy `fail-first.txt`): all 20 rounds failed first. `Ran 20 tests ... FAILED (failures=24)` (server rounds have BETA and map subtests).

- **After fixes:** `captures/card-audit-pass42/round-tests.log`: `Ran 20 tests OK`.

- **Card suite:** `captures/card-audit-pass42/card-suite.log`: `Ran 978 tests OK (skipped=34)`.

- **Round proof:** `captures/card-audit-pass42/round-01..20/` each has `checks.log`, `evidence.json` and `report.md`.

- **Rounds:** R01 DATA clipping and face row bounds; R02 hero name fit fallback; R03 rank badge and token geometry; R04 face line shrink-to-fit; R05 detail metrics at both widths; R06 layoutDetail uses metrics maxScroll; R07 detail card scale fit guard; R08 closePage clears detail and scroll; R09 finite CFrame trail guard; R10 talk box hide and placement; R11 collection scroll axis; R12 openPage hook pcall; R13 closePage attribute pcall; R14 spawn starts disabled; R15 truthy reveal strings; R16 openPage EdgeMenu order; R17 server push guard; R18 server public player guards; R19 server remote pcall handlers; R20 server Studio hook pcall.
