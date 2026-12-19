# Card audit pass 41 proof (TEST ONLY)

- **Scope:** TEST ONLY, 0 Studio Play frames, 0 PC-only frames; no save, no publish.
- **Fail-first:** `captures/card-audit-pass41/fail-first.log` (copy `fail-first.txt`): all 20 rounds failed first. `Ran 21 tests ... FAILED (failures=22)` (two server subtests each for R19 and R20).
- **After fixes:** `captures/card-audit-pass41/round-tests.log`: `Ran 21 tests OK`.
- **Card suite:** `captures/card-audit-pass41/card-suite.log`: `Ran 958 tests OK (skipped=34)`.
- **Round proof:** `captures/card-audit-pass41/round-01..20/` each has `checks.log`, `evidence.json` and `report.md`.
- **Rounds:** R01 offset fallback and 1-3 card overlap; R02 partyKey dedupe/cap; R03 contiguous slots; R04 EdgeMenu truthy; R05 reveal attribute truthy; R06 shown GuiObject parent; R07 missing PlayerGui hide and reveal/cinema/Deep Well/B rules; R08 blank/control id; R09 clear stale detail content; R10 closePage clears detail; R11 collection tap pcall; R12 R rotate pcall; R13 detail scroll Y; R14 detail scroll clamp; R15 preserve same-girl scroll; R16 stat width 108; R17 grid padding at 320/1920; R18 all card copies identical; R19 setParty player guard; R20 persist player guard/return.
