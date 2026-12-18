# Pickaxe audit pass 47 round 10 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeClip.nextStage refuses a non-table or malformed PATTERN_NEXT row

**Fault:** nextStage indexed PickaxeClip.PATTERN_NEXT[n] without checking PATTERN_NEXT was a table or the next stage was a number >= 1.

**Fix:** nextStage reads PATTERN_NEXT only when it is a table and returns 1 when the next stage is not a number >= 1.

**New vs earlier passes:** Fresh pass 47 guard; pass 8 round 3 pinned the exact return line and pass 23 round 6 normalized stage, but PATTERN_NEXT itself was unguarded.

**Pass note:** Pass 47 was free on newest main at `d12bc8dac`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass47_round10.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run)
- After fix: exit 0
- Focused pass 47: `Ran 20 tests in 0.004s OK`
- Focused pickaxe suite: `Ran 1285 tests in 0.763s OK (skipped=211)`
- Pickaxe-lane stale pins: 28 tests OK (`test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`) and pass 335 board heading test OK
- BETA and map copies byte-identical with `cmp`
- Commit: `5744b8a3a`
- Proof folder: `captures/pickaxe-audit-pass47/round-10`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
