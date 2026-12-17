# Pickaxe audit pass 11 round 19 - MiningService.onPrompt rejects infinite Hits and MineStr

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Infinite Hits made the prompt seam never break, and an infinite shared MineStr broke it on the next hit.
- **Fix:** onPrompt now falls back to 4 for infinite Hits and resets infinite shared MineStr to 0 before quiet or prompt hits.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round19` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
