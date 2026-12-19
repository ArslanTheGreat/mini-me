# Pickaxe audit pass 24 round 10 - PhysicalMining.spawnCore sanitizes coreCutSeconds HoldDuration

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PhysicalMining.spawnCore set CutPrompt.HoldDuration from a non-finite or negative coreCutSeconds. Fix: spawnCore sanitizes coreCutSeconds to the 2.0 s fallback before HoldDuration.
- **New vs earlier passes:** Config tests pinned coreCutSeconds = 2.0; a non-finite or negative value reached CutPrompt.HoldDuration.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round10.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round10.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `61187e0e` (rounds 8-13 and 19 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
