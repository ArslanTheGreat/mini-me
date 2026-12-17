# Pickaxe audit pass 11 round 11 - MineLifeClient.popFlash rejects a non-finite CorePop point

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** popFlash checked only the Vector3 type, so a NaN or infinite point moved a pooled flash to a broken CFrame.
- **Fix:** popFlash now ignores a Vector3 with a NaN or infinite component before it touches the pool.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
