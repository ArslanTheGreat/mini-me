# Pickaxe audit pass 18 round 5 - Pickaxe.fit refuses an overflowing scale factor

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Pickaxe.fit divided TARGET_STUDS by the longest size, so a tiny positive Handle size made factor overflow to infinity and fit wrote an infinite Size.
- **Fix:** fit now returns nil when factor is NaN or infinite after the division and before resizing the Handle.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round05` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
