Pass 55 round 13 - ToolInput.showSpyglass guards a non-Camera restore camera (TEST ONLY)

Fault: ToolInput.showSpyglass checked only that the stored restore camera was an Instance before restoring FieldOfView, so a non-Camera Instance errored the restore.

Fix: ToolInput.showSpyglass now clears a restore camera that is not a Camera before the FOV restore.

Pass note: Pass 55 was free on newest main `990605646` after pass 54 closed; no pass was overwritten. Fix commit `2e3f1f063`.

Proof: Test `scripts/test/test_pickaxe_pass55_round13.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.027s FAILED (failures=20)`) and passed after the fix. Fix commit `2e3f1f063`. BETA source `projects/hidden-gems-beta/src/client/ToolInput.luau` and map copy `projects/hidden-gems/Client/ToolInput.luau` are byte-identical with cmp. Focused pass 55: `Ran 20 tests in 0.007s OK`; focused pickaxe: `Ran 1576 tests in 1.556s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
