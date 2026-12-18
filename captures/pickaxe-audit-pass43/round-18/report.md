# Pickaxe audit pass 43 round 18 - Seams.nearest refuses a non-Vector3 point and a bad maxDistance

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** Seams.nearest subtracted and compared a non-Vector3 point and a bad maxDistance.
- **Fix:** nearest rejects a non-Vector3 point and clears a non-number, non-positive or non-finite maxDistance.
- **New vs earlier passes:** New in pass 43: pass 41 round 20 guarded seamNear in the client; Seams.nearest itself was unguarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). Focused pass 43 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass43_round18.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 43 `Ran 20 tests OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `e9478e41`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
