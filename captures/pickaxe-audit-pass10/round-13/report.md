# Pickaxe audit pass 10 round 13 - PickaxeJuiceClient onCorePop dedupes concurrent retries at one point

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** Two CorePop events at the same point each advanced the same corePopToken retry chain, so duplicate drops could reset retry attempts or queue the banner twice.
- **Fix:** onCorePop now keeps a pendingCorePops set keyed by the drop point, ignores a second call while a retry is pending, and clears the key on every exit path and in clearBanner.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round13` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
