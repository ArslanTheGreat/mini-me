Pass 54 round 15 - PickaxeJuiceClient.clearLook guards a malformed chip list or slot (TEST ONLY)

Fault: PickaxeJuiceClient.clearLook walked p.chips with ipairs without checking the chips list or each slot was a table, so a malformed chip list or slot errored the look reset.

Fix: clearLook now resets a non-table chips list to an empty table and skips non-table chip slots.

Pass note: Pass 54 was free on newest main `87b38147d` after pass 53 closed; no pass was overwritten. Fix commit `bf0073a09`.

Proof: Test `scripts/test/test_pickaxe_pass54_round15.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.014s FAILED (failures=20)`) and passed after the fix. Fix commit `bf0073a09`. BETA source `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau` are byte-identical with cmp. Focused pass 54: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1556 tests in 0.734s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
