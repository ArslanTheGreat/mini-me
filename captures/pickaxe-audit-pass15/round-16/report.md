# Pickaxe audit pass 15 round 16 - MineLifeClient CharacterAdded skips a dead or invalid body before watchTools

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** MineLifeClient waited 0.6 s on respawn and then called watchTools even when the new Humanoid was dead, non-number or infinite Health.
- **Fix:** MineLifeClient now checks the new Humanoid and Health immediately after the settle wait and returns before the stale-character check and watchTools when the body is not living.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round16.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round16` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
