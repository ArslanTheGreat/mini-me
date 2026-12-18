# Pickaxe audit pass 33 round 1 - PickaxeJuiceClient.releaseTool impact dedupe memory

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuiceClient.releaseTool impact dedupe memory fault exposed on the pickaxe path.
- **Fix:** releaseTool reset lastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock and lastImpactBreaking to nil so the next tool starts with a clean impact dedupe memory.
- **New vs earlier passes:** Pass 31 round 1 guarded releaseTool nil state; the remembered impact keys were not cleared on release.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 33 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass33_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 33 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `80ea668c` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
