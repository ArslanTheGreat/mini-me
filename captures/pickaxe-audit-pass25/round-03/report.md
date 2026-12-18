# Pickaxe audit pass 25 round 3 - PickaxeLadder.metaFor refuses a non-string borrow

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeLadder.metaFor indexed OWNED_META with a non-string borrow, so a NaN key errored. Fix: metaFor returns nil for a non-string borrow before the table read.
- **New vs earlier passes:** No earlier pass guarded PickaxeLadder.metaFor's OWNED_META[borrow] lookup against a non-string borrow.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass25_round03.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `d246c9c5` (round 3 fix commit: test, source, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
