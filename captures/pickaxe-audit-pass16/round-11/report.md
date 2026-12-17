# Pickaxe audit pass 16 round 11 - PickaxeClip.patternStep normalizes a corrupted nextStage before the pause reset

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** patternStep sanitized activeStage and counters but never normalized nextStage, so a corrupted nextStage leaked into pattern.nextStage and could stall the mine loop stop condition.
- **Fix:** patternStep now normalizes nextStage to a whole 1..pattern-count stage on every step before the idle reset and stop checks.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
