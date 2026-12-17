# Pickaxe audit pass 17 round 9 - MineLifeClient.startStrike SeatPart refusal clears the click cooldown

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The dead or seated early refusal in startStrike cleared nextSwingAt, but the SeatPart refusal branch right after it reset the pattern and left nextSwingAt from the caller, blocking later clicks for a swing that never started.
- **Fix:** The SeatPart branch now sets nextSwingAt = 0 after it publishes the idle pattern and before it returns.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round09` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 532 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
