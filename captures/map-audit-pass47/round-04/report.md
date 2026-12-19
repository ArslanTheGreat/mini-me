# Map audit pass 47 round 04 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** stair()
- **Fault:** Pass 46 stair guard stood on one side only and was 3.6 tall, so a player could jump the low guard or the visible side rail.
- **Fix:** Add clear 8-tall guards on both sides of every step, under the visible rails and with the same stair look.
- **Guard:** `Stair guard`
- **Focused test:** `test_map_pass47_round04` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
