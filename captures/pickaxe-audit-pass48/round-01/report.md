# Pickaxe audit pass 48 round 01 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeHit.inRange refuses a malformed REACH constant

**Fault:** PickaxeHit.inRange assigned PickaxeHit.REACH to maxReach without checking it was a positive finite number, so a malformed constant could error the range compare.

**Fix:** inRange now resets a non-number, NaN, infinite or non-positive REACH to 13 before the reach fallback.

**New vs earlier passes:** Fresh pass 48 guard; pass 7 round 3 guarded the reach argument and pass 10 round 18 the selected reach, but the REACH constant itself had no guard.

**Pass note:** Pass 48 was free on newest main at `0dff0740a`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass48_round01.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run)
- After fix: exit 0
- Focused pass 48: `Ran 20 tests in 0.006s OK`
- Focused pickaxe suite: `Ran 1305 tests in 0.779s OK (skipped=211)`
- Pickaxe-lane stale pins: 28 tests OK (`test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`)
- BETA and map copies byte-identical with `cmp`
- Commit: `7b7ae6581`
- Proof folder: `captures/pickaxe-audit-pass48/round-01`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
