# Pickaxe audit pass 24 round 12 - PhysicalMining.looseCore requires a BasePart root

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PhysicalMining.looseCore cast a non-BasePart HumanoidRootPart to BasePart for CFrame. Fix: looseCore returns no root when HumanoidRootPart is not a BasePart before the CFrame read.
- **New vs earlier passes:** No earlier pass checked the looseCore root type before its BasePart cast.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round12.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round12.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `61187e0e` (rounds 8-13 and 19 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
