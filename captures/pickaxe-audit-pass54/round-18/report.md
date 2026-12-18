Pass 54 round 18 - PickaxeJuiceClient guards non-Instance impact and pop children (TEST ONLY)

Fault: PickaxeJuiceClient top-level remotes called IsA on WaitForChild Impact and CorePop results without checking they were Instances, so a non-Instance child errored binding.

Fix: PickaxeJuiceClient now clears a non-Instance Impact or CorePop child to nil before IsA.

Pass note: Pass 54 was free on newest main `87b38147d` after pass 53 closed; no pass was overwritten. Fix commit `bf0073a09`.

Proof: Test `scripts/test/test_pickaxe_pass54_round18.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.014s FAILED (failures=20)`) and passed after the fix. Fix commit `bf0073a09`. BETA source `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau` are byte-identical with cmp. Focused pass 54: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1556 tests in 0.734s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
