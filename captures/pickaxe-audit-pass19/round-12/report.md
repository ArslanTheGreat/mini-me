# Pickaxe audit pass 19 round 12 - PickaxeJuiceClient.shake sanitizes shake seconds and amplitude

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** shake looped on raw CONFIG.shakeHeavy or shakeLight seconds and amplitude, so a string or NaN duration never ended the shake loop and a NaN amplitude poisoned CameraOffset.
- **Fix:** shake now reads the row seconds and amplitude as numbers, falls back to the heavy or light defaults on invalid values, rejects non-positive seconds, and uses those locals in the loop and offset.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round12` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
