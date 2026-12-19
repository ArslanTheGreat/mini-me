# Pickaxe audit pass 44 round 8 - Seams.models skips non-table or non-Instance entry

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** Seams.models inserted entry.model without checking the entry or model type.
- **Fix:** models inserts only entries that are tables with Instance models.
- **New vs earlier passes:** Pass 43 round 19 guarded faceOf; models was not guarded.
- **Proof method:** the test failed first on the pre-fix tree (exit 1) and passed after the fix (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass44_round08.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 44 `Ran 20 tests OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `15154081`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; Forge stat-driven one hit at contact frame in range unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no swing pose values changed.
