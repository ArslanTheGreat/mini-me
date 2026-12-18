Pass 54 round 01 - PickaxeLadder.meshFor guards a non-string borrow key (TEST ONLY)

Fault: PickaxeLadder.meshFor indexed OWNED_MESHES[row.borrow] after only checking OWNED_MESHES was a table, so a non-string borrow such as NaN errored the mesh lookup.

Fix: PickaxeLadder.meshFor now returns nil when the row has a non-string borrow before indexing OWNED_MESHES.

Pass note: Pass 54 was free on newest main `87b38147d` after pass 53 closed; no pass was overwritten. Fix commit `bf0073a09`.

Proof: Test `scripts/test/test_pickaxe_pass54_round01.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.014s FAILED (failures=20)`) and passed after the fix. Fix commit `bf0073a09`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` and map copy `projects/hidden-gems/Shared/PickaxeLadder.luau` are byte-identical with cmp. Focused pass 54: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1556 tests in 0.734s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
