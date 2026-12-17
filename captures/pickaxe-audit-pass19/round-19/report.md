# Pickaxe audit pass 19 round 19 - MineLifeClient.ensureCorePool reuses existing HG_CoreFlash parts

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ensureCorePool always created CORE_SLOTS new HG_CoreFlash parts even when HG_CorePool already held them, so a rebuilt pool left stale duplicate parts in the folder.
- **Fix:** ensureCorePool now collects existing HG_CoreFlash BaseParts in HG_CorePool, reuses them for the slots before creating missing ones, and destroys any extras past CORE_SLOTS.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round19` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
