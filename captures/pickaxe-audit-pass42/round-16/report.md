# Pickaxe audit pass 42 round 16 - ToolInput.showSpyglass refuses a non-Instance fallback camera

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** ToolInput.showSpyglass read FieldOfView from a non-Instance fallback workspace.CurrentCamera.
- **Fix:** showSpyglass clears a non-Instance cam to nil before writing FieldOfView.
- **New vs earlier passes:** New in pass 42: pass 36 round 18 guarded the first camera read; the restore fallback was not guarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). Focused pass 42 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass42_round16.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 42 `Ran 20 tests in 0.008s OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `dd181589`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
