# Map audit pass 47 round 03 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** deck()
- **Fault:** Pass 46 deck edge guards were 3.6 tall and the X-edge rail only 1.5 above the deck top, so a player could jump both and fall off the terrace or landing.
- **Fix:** Raise the Z edge guards to 10 studs from the deck top and add clear 10-tall guard walls inside both X edges, keeping the same gaps and look.
- **Guard:** `Deck edge guard`
- **Focused test:** `test_map_pass47_round03` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
