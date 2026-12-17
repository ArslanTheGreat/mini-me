# Pickaxe audit pass 17 round 2 - PickaxeTiers.forPick rejects an infinite pick level

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeTiers.forPick let positive infinity past its loop and returned the last tier (uranium) instead of the first tier, unlike Pickaxe.tierFor which refuses an infinite pick level.
- **Fix:** forPick now maps positive or negative infinity to 1 before the tier loop, so an infinite pick level reads as the first tier.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round02` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 525 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
