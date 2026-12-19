# Pickaxe audit pass 47 round 20 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Seams.closestOnBox refuses a non-CFrame box or non-Vector3 size/point

**Fault:** closestOnBox called box:PointToObjectSpace(at) and multiplied size without checking box was a CFrame and size and at were Vector3 values.

**Fix:** closestOnBox returns at when it is a Vector3, else Vector3.zero, before touching box or size when any argument type is wrong.

**New vs earlier passes:** Fresh pass 47 guard; pass 43 round 19 and pass 44 round 10 guarded Seams.faceOf before calling closestOnBox, but closestOnBox had no own type guard.

**Pass note:** Pass 47 was free on newest main at `d12bc8dac`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass47_round20.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run)
- After fix: exit 0
- Focused pass 47: `Ran 20 tests in 0.004s OK`
- Focused pickaxe suite: `Ran 1285 tests in 0.763s OK (skipped=211)`
- Pickaxe-lane stale pins: 28 tests OK (`test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`) and pass 335 board heading test OK
- BETA and map copies byte-identical with `cmp`
- Commit: `5744b8a3a`
- Proof folder: `captures/pickaxe-audit-pass47/round-20`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
