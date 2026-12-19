# Pickaxe audit pass 34 round 2 - pass 335 swing harness reports Instance

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The pass 335 swing harness returned table from typeof for every node, so PickaxeSwing.playR6 refused the character and pass 335 round 10 saw zero impacts.
- **Fix:** The swing shim now reports Instance for tables with a ClassName while keeping Vector3, CFrame and Color3 types.
- **New vs earlier passes:** Pass 26 round 6 added the Instance character guard to PickaxeSwing.playR6; the swing shim was not updated.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 34 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass34_round02.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 34 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `0fee5528` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
