# Pickaxe audit pass 45 round 18 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** ToolUse.setFor refuses a non-string attribute name or non-finite delay

**Fault:** ToolUse.setFor used name in SetAttribute and seconds in task.delay without checking name is a non-empty string or seconds is finite and non-negative.

**Fix:** setFor returns before useTokens and SetAttribute when name is not a non-empty string, and sets a non-number, NaN, infinite or negative seconds to 0 before task.delay.

**New vs earlier passes:** Fresh pass 45 guard; pass 42 round 18 guarded non-Instance player in setFor and pass 7 round 16 tokened timers, not malformed name/seconds.

**Renumber note:** Pass 42 and pass 43 were already claimed and closed by other lanes on origin/main before this cycle landed; this cycle renumbered its draft pass 43 cycle to pass 45 and kept all pass 42 and pass 43 tests, fixes, proofs and ledger rows untouched. An initial round 17 draft for ToolUse.setFor non-Instance player overlapped pass 42 round 18 and was replaced with PhysicalMining.refuse.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass45_round18.py`
- Before fix: exit 1 (test failed first)
- After fix: exit 0
- Focused pass 45: `Ran 20 tests in 0.008s OK`
- Focused pickaxe suite: `Ran 1264 tests in 0.748s FAILED (failures=4, errors=1, skipped=211) with 0 pass 45 failures (5 outside-lane items: pass335 board heading lost on origin main plus 4 stale pins from origin pass 44 source)` (after origin merge; rerun in final check)
- BETA and map copies byte-identical with `cmp`
- Commit: `81872815`
- Proof folder: `captures/pickaxe-audit-pass45/round-18`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
