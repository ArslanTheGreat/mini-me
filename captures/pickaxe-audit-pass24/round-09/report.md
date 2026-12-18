# Pickaxe audit pass 24 round 9 - PhysicalMining.oreNodeNear refuses a non-finite root position

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PhysicalMining.oreNodeNear accepted a non-BasePart or non-finite root and built NaN ore arcs. Fix: oreNodeNear refuses a non-BasePart root and a non-finite eye before the ore scan.
- **New vs earlier passes:** Pass 5 round 11 pinned the oreNodeNear range check; root BasePart and finite position were not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round09.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round09.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `61187e0e` (rounds 8-13 and 19 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
