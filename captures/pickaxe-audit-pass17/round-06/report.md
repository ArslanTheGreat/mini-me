# Pickaxe audit pass 17 round 6 - ToolOwn.wantedIds does not grant a pickaxe for an infinite BETA_Pick

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ToolOwn.wantedIds accepted an infinite BETA_Pick through `pick >= 1` and inserted the pickaxe into the wanted list, even though Pickaxe.tierFor reads an infinite pick as no tier.
- **Fix:** wantedIds now requires a finite pick level (pick ~= math.huge and pick ~= -math.huge) before it wants a pickaxe.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round06` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 529 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
