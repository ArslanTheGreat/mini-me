# Pickaxe audit pass 44 round 12 - ToolInput.showSpyglass refuses a bad stored base FOV

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** ToolInput.showSpyglass wrote any stored spyglassBase to FieldOfView.
- **Fix:** showSpyglass checks base is a finite number before restoring it.
- **New vs earlier passes:** Pass 42 round 16 guarded camera type; the stored FOV type was not guarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass44_round12.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 44 `Ran 20 tests OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `15154081`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
