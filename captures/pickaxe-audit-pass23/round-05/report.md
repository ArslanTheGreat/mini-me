# Pickaxe audit pass 23 round 5 - PickaxeHit.powerOf falls back from a non-finite power or requirement

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeHit.powerOf accepted +inf through n >= 1 and returned math.floor(+inf), so an infinite power met every gate. Fix: powerOf returns 1 for an infinite power or requirement.
- **New vs earlier passes:** Pass 335 and 336 pinned powerOf clamp; infinite power or requirement passing n >= 1 was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round05` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `529d6795` - test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
