# Pickaxe audit pass 34 round 1 - pass 335 harness reports Player and Tool as Instance with default visibility

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The pass 335 harness used plain tables and lacked LocalTransparencyModifier, so pass 335 rounds 7, 8, 9 and 11 refused a valid pick and the bare-hands refusal pin kept the old Guild pick name.
- **Fix:** The shared bare-hands shim now tags Player instances, returns Instance from typeof for ClassName tables, defaults LocalTransparencyModifier to 0, and the stale refusal text pins read Stone Pickaxe.
- **New vs earlier passes:** Pass 28 round 17 added the Instance player guard and pass 23 round 15 read LocalTransparencyModifier; the old harness and refusal text were not updated.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 34 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass34_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 34 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `0fee5528` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
