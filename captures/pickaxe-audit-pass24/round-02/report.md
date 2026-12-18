# Pickaxe audit pass 24 round 2 - MineLifeClient Pickup rejects a non-finite rank colour

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: MineLifeClient Pickup accepted a rank Color3 with a non-finite channel and passed it to showPickupHint. Fix: Pickup returns when any rank channel is NaN or infinite before the tier check.
- **New vs earlier passes:** Pass 4 round 11 checked the Pickup rank is a Color3 and pass 9 round 9 checked the tier string; non-finite Color3 channels were not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round02.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round02.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `164b5522` (rounds 2 and 7 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
