# Pickaxe audit pass 19 round 14 - PickaxeJuiceClient cancels its impact frame tween on a newer hit and on reset

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** impactFrameFlash played a new fade tween on impactFrame without storing it, so a quick second hit let the older tween cut the new flash fade short and reset could leave it running.
- **Fix:** state now stores frameTween; a new impact flash cancels any previous frame tween before creating and playing the new one, and clearLook cancels and clears it.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round14` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
