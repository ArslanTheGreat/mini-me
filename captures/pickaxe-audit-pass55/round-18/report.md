Pass 55 round 18 - PickaxeJuiceClient.clearLook guards malformed slash slots and tween lists (TEST ONLY)

Fault: PickaxeJuiceClient.clearLook walked p.slash and each slash slot.tweens and slot.parts without checking they were tables, so a malformed slash list or slot errored the look reset.

Fix: PickaxeJuiceClient.clearLook now replaces a non-table p.slash with an empty list, skips non-table slash slots and normalizes non-table tweens and parts lists before walking them.

Pass note: Pass 55 was free on newest main `990605646` after pass 54 closed; no pass was overwritten. Fix commit `2e3f1f063`.

Proof: Test `scripts/test/test_pickaxe_pass55_round18.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.027s FAILED (failures=20)`) and passed after the fix. Fix commit `2e3f1f063`. BETA source `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau` are byte-identical with cmp. Focused pass 55: `Ran 20 tests in 0.007s OK`; focused pickaxe: `Ran 1576 tests in 1.556s OK (skipped=227)`. TEST ONLY, 0 Studio Play frames, no save, no publish. Protected `Pickaxe.luau`, mine, movement, HUD, `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
