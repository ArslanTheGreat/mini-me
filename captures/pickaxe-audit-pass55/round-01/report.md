Pass 55 round 01 - PickaxeTiers module load guards non-string ladder keys and names (TEST ONLY)

Fault: PickaxeTiers module load copied row.key and row.name into each tier record without checking they were strings, so malformed ladder keys or names escaped into tiers.

Fix: PickaxeTiers module load now resets a non-string row.key or row.name to an empty string before the tier record is written.

Pass note: Pass 55 was free on newest main `990605646` after pass 54 closed; no pass was overwritten. Fix commit `2e3f1f063`.

Proof: Test `scripts/test/test_pickaxe_pass55_round01.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.027s FAILED (failures=20)`) and passed after the fix. Fix commit `2e3f1f063`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeTiers.luau` and map copy `projects/hidden-gems/Shared/PickaxeTiers.luau` are byte-identical with cmp. Focused pass 55: `Ran 20 tests in 0.007s OK`; focused pickaxe: `Ran 1576 tests in 1.556s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
