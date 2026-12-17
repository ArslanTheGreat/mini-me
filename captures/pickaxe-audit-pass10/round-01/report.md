# Pickaxe audit pass 10 round 1 - PickaxeClient NaN-health notice and watch guard

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** PickaxeClient.refresh and delayed CharacterAdded only rejected Health <= 0; NaN health passed, so the no-pick notice could show and the watcher could bind a dead body.
- **Fix:** Both checks now treat any non-positive health, including NaN, as dead and keep the notice hidden or skip the watch.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round01` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
