# Pickaxe audit pass 24 round 15 - Mining.oddsOneIn falls back on a non-finite or fractional tier

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: Mining.oddsOneIn indexed nil for a non-finite or fractional tier and errored on w. Fix: oddsOneIn normalizes the tier with tonumber, falls back to 1 and floors it before the weight lookup.
- **New vs earlier passes:** test_module_contract covered valid tiers; a non-finite or fractional tier errored on w.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round15.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round15.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `afdef799` (rounds 14-17 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
