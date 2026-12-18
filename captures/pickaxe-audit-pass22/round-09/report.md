# Pickaxe audit pass 22 round 9 - MiningService.cores replaces a non-table saved cores value

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: MiningService.cores reused a non-table HG_CORES or profile cores value, so pairs errored. Fix: cores replaces a non-table cached or saved list with a new empty table before normalising or saving. Fix: cores replaces a non-table cached or saved list with a new empty table before normalising or saving.
- **New vs earlier passes:** Earlier MiningService rounds guarded prompt attributes and remotes, never a corrupted saved cores table.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass22_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass22_round09` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `9d11dbe1` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
