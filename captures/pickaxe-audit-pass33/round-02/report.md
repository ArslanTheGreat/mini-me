# Pickaxe audit pass 33 round 2 - PickaxeJuiceClient.stopHitSounds pooled sound leak

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuiceClient.stopHitSounds pooled sound leak fault exposed on the pickaxe path.
- **Fix:** stopHitSounds now destroys each pooled Sound after Stop so a released or retired pool does not stay parented.
- **New vs earlier passes:** Pass 32 round 6 guarded poolCount and flashSize config reads; stopping the hit sounds left the pool sounds alive.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 33 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass33_round02.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 33 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `d0127bf2` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
