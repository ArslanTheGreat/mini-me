Pass 56 round 02 - PickaxeJuiceClient.clearLook guards a malformed star list, slot and tween/part lists (TEST ONLY)

Fault: PickaxeJuiceClient.clearLook walked p.stars and each star slot.tweens and slot.parts without checking they were tables, so a malformed star list or slot errored the look reset.

Fix: PickaxeJuiceClient.clearLook now replaces a non-table p.stars with an empty list, skips non-table star slots and normalizes non-table tweens and parts lists before walking them.

Pass note: Pass 56 was free on newest main `182a48c4c` after pass 55 closed; no closed pass was overwritten. Fix commit `82f517b73`.

Proof: Test `scripts/test/test_pickaxe_pass56_round02.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.009s FAILED (failures=20)`) and passed after the fix. Fix commit `82f517b73`. BETA source `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau` are byte-identical with cmp. Focused pass 56: `Ran 20 tests in 0.003s OK`; focused pickaxe: `Ran 1626 tests in 0.940s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
