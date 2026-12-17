# Pickaxe audit pass 17 round 5 - ToolOwn.gripOnEquip ignores a Tool whose ToolId is no longer pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ToolOwn.gripOnEquip connected an Equipped handler and a delayed retry with no ToolId check, so a Tool repurposed away from pickaxe still installed the pickaxe HGGrip Motor6D.
- **Fix:** Both the Equipped handler and its 0.3 s retry now require tool:GetAttribute("ToolId") == "pickaxe" before Pickaxe.grip runs.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round05` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 528 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
