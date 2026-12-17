# Pickaxe audit pass 15 round 18 - PickaxeClient.bindTool attaches an already equipped pickaxe at bind time

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** bindTool only connected Equipped and Unequipped, so a pickaxe already in the character when the script or respawn watcher first bound it never attached swing grip or shoulder carry until a later re-equip.
- **Fix:** bindTool now fits, records equippedChar, attaches and idles swing, and attaches shoulder carry immediately when the bound pickaxe is enabled and already parented to player.Character.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round18` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
