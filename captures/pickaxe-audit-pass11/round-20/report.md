# Pickaxe audit pass 11 round 20 - PhysicalMining.toolOf rejects a NaN or infinite saved pick

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** toolOf only rejected non-numbers, so a NaN BETA_Pick produced a NaN tier index and an infinite one became the top tier.
- **Fix:** toolOf now falls back to pick 1 for a NaN, infinite or below-1 need before clamping the tool index.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round20` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
