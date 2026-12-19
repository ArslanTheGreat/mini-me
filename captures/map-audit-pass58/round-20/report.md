# Map audit pass 58 round 20 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Area:** ZoneSoundscape stop cleanup and pass 57 compatibility
- **Fault:** Stop must disconnect the new character and heartbeat hooks and clear respawnHold without breaking pass 57 zone lines.
- **Fix:** Stop clears respawnHold, disconnects every connection and heartbeat, destroys beds and resets started; pass 57 ZONE_BEDS and zone lines stay present; 5 pass 57 ZoneSoundscape tests still pass.
- **Focused test:** `scripts/test/test_map_pass58_round20.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
