# Pickaxe audit pass 26 round 7 - PickaxeSwing.release ignores a non-Instance character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeSwing.release called SetAttribute on a non-Instance character and errored. Fix: release returns true for a non-Instance character before any attribute clear.
- **New vs earlier passes:** Pass 4 round 18 and pass 8 round 11 guarded death and shake cleanup; a non-Instance character still reached SetAttribute.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass26_round07.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 26 tests passed
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `7192a598` (round fix commit: test, source, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
