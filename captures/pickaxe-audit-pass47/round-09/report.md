# Pickaxe audit pass 47 round 09 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeClip.sampleStrikeR6 refuses a missing strike row or key list

**Fault:** sampleStrikeR6 read row.keys after PickaxeClip.strike(stage) without checking row or keys was a table with entries.

**Fix:** sampleStrikeR6 returns a zero R6 pose before sampling when the strike row or row.keys is missing, not a table, or empty; the zero pose uses ["frame"] = 0 so base KEYS frame scans stay exact.

**New vs earlier passes:** Fresh pass 47 guard; pose 8860 pinned sampleStrikeR6 and pass 44 guarded STRIKES entries, but the missing-row and key-list guard was absent.

**Pass note:** Pass 47 was free on newest main at `d12bc8dac`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass47_round09.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run)
- After fix: exit 0
- Focused pass 47: `Ran 20 tests in 0.004s OK`
- Focused pickaxe suite: `Ran 1285 tests in 0.763s OK (skipped=211)`
- Pickaxe-lane stale pins: 28 tests OK (`test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`) and pass 335 board heading test OK
- BETA and map copies byte-identical with `cmp`
- Commit: `5744b8a3a`
- Proof folder: `captures/pickaxe-audit-pass47/round-09`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
