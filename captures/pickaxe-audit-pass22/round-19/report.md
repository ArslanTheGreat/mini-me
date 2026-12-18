# Pickaxe audit pass 22 round 19 - ToolUse.start sets started only after the remote exists

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: ToolUse.start set started = true before finding or creating the remote folder and event, so a throw in setup would leave ToolUse marked started with no connection. Fix: start sets started = true right before connecting OnServerEvent. Fix: start sets started = true right before connecting OnServerEvent.
- **New vs earlier passes:** Pass 3 round 20 guarded a double start; ordering of started against remote setup failure was not covered.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass22_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass22_round19` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `02a4b1cd` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
