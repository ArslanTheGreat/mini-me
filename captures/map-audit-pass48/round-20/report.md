# Map audit pass 48 round 20 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** carvedSign()
- **Fault:** The carved sign looked interactable but had no read prompt.
- **Fix:** Add a front-side SignPrompt Read action at 7 studs with line of sight true on the sign board (non-colliding, CanQuery true) and an HG_SignRead response.
- **Focused test:** `test_map_pass48_round20` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `6676e5a9d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
