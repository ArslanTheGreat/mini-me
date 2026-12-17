# Pickaxe audit pass 19 round 16 - PickaxeJuiceClient.floatNumber sanitizes number timing, rise and sizes

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** floatNumber passed raw CONFIG.numberSeconds, numberRise, numberSize and criticalSize to TweenInfo, CFrame, TextSize and task.delay, so a non-finite value errored the pooled number or left a late hide timer.
- **Fix:** floatNumber now reads seconds and rise as finite positive numbers and sizes as finite clamped numbers with the existing defaults before building the tween, label and delay.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round16.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round16` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
