# Pickaxe audit pass 18 round 2 - PickaxeClient.bindTool rejects a non-finite Handle transparency in Equipped and pending fit

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The Equipped hook and delayed pendingFit check compared (Transparency or 0) >= 1 only, so a NaN or non-number transparency skipped the hidden Handle refusal and let fit and attach bind an invisible or corrupt pickaxe.
- **Fix:** Both the Equipped hook and pendingFit now require numeric, non-NaN Transparency and LocalTransparencyModifier after the existing hidden Handle guard and return before fit or attach.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round02` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
