# Pickaxe audit pass 47 round 03 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** sparkCount refuses a non-table CONFIG before reading sparkCount

**Fault:** sparkCount indexed PickaxeJuice.CONFIG.sparkCount without checking CONFIG was a table.

**Fix:** sparkCount returns zero (math.max(0, 0)) before reading sparkCount when PickaxeJuice.CONFIG is not a table.

**New vs earlier passes:** Fresh pass 47 guard; pass 31 round 02 guarded the sparkCount field type and pass 21 round 7 the formatted count, not a non-table CONFIG.

**Pass note:** Pass 47 was free on newest main at `d12bc8dac`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass47_round03.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run)
- After fix: exit 0
- Focused pass 47: `Ran 20 tests in 0.004s OK`
- Focused pickaxe suite: `Ran 1285 tests in 0.763s OK (skipped=211)`
- Pickaxe-lane stale pins: 28 tests OK (`test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`) and pass 335 board heading test OK
- BETA and map copies byte-identical with `cmp`
- Commit: `5744b8a3a`
- Proof folder: `captures/pickaxe-audit-pass47/round-03`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
