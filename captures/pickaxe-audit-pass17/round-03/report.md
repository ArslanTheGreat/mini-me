# Pickaxe audit pass 17 round 3 - PickaxeClient.tierNow rejects an infinite BETA_Pick

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeClient.tierNow let positive infinite BETA_Pick through `not (t >= 1)` and clamped math.floor(math.huge) to the top tier, so the no-pick notice and tier print treated an infinite pick as uranium.
- **Fix:** tierNow now returns 0 for positive or negative infinite BETA_Pick after the existing non-number check, matching the NaN refusal.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round03.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round03` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 526 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
