# Pickaxe audit pass 36 round 11 - PhysicalMining.ensureStarterRock refuses malformed tutorial config

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ensureStarterRock indexed Config.nodes and Config.nodes.tutorial and passed a table or boolean regrow to tonumber.
- **Fix:** ensureStarterRock clears a non-table Config.nodes or tutorial and a non-number, non-string regrow before the existing configured line.
- **New vs earlier passes:** Pass 20 round 18 guarded non-finite regrow after tonumber; a malformed config tree was not guarded.
- **Renumber note:** Pass 35 was claimed by another lane on newest main while this cycle ran, so this cycle renumbered to pass 36 and did not overwrite pass 35.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 36 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass36_round11.py`
- **Before fix:** exit 1 (expected fail); pass 36 focused run 20 failures
- **After fix:** exit 0 (pass); pass 36 focused run 20 tests OK
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `a3bbe152` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
