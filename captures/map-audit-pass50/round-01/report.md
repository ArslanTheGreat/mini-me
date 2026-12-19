# Map audit pass 50 round 01 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Function:** build() Cutting board
- **Fault:** The cutting board CanvasSize was fixed at 360x140, so a thin or resized board stretched the text aspect.
- **Fix:** Use SurfaceGui SizingMode PixelsPerStud at 100 so the cutting sign keeps the board face aspect.
- **Focused test:** `test_map_pass50_round01` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `78ae71b29`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
