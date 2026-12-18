# Pickaxe audit pass 48 round 02 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeHit.inRange refuses a malformed FACING_MIN constant

**Fault:** PickaxeHit.inRange compared facing to PickaxeHit.FACING_MIN without checking it was a finite number, so a malformed constant could error the facing compare.

**Fix:** inRange now resets a non-number, NaN or infinite FACING_MIN to 0.1 before the facing compare.

**New vs earlier passes:** Fresh pass 48 guard; earlier passes guarded distance, facing and reach arguments, but the FACING_MIN constant itself had no guard.

**Pass note:** Pass 48 was free on newest main at `0dff0740a`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass48_round02.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run)
- After fix: exit 0
- Focused pass 48: `Ran 20 tests in 0.006s OK`
- Focused pickaxe suite: `Ran 1305 tests in 0.779s OK (skipped=211)`
- Pickaxe-lane stale pins: 28 tests OK (`test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`)
- BETA and map copies byte-identical with `cmp`
- Commit: `7b7ae6581`
- Proof folder: `captures/pickaxe-audit-pass48/round-02`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
