# Pickaxe audit pass 42 round 1 - MineLifeClient.startStrike refuses a non-Instance CurrentCamera

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** MineLifeClient.startStrike read CFrame.LookVector from a non-Instance workspace.CurrentCamera.
- **Fix:** startStrike clears a non-Instance CurrentCamera to nil before the rawAim look vector read.
- **New vs earlier passes:** New in pass 42: pass 40 rounds 2 and 3 guarded screenWidth, bindHintCamera and cameraReport; startStrike was still unguarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). Focused pass 42 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass42_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 42 `Ran 20 tests in 0.008s OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `38e7d9d1`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
