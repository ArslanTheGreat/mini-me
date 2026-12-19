# Map audit pass 58 round 18 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Area:** ZoneSoundscape respawn hold
- **Fault:** Respawn could see a transient empty character and stop or restart the active bed.
- **Fix:** CharacterRemoving sets respawnHold true and keeps the bed playing; CharacterAdded clears respawnHold, resets the beat timer and calls refresh; refresh returns while held.
- **Focused test:** `scripts/test/test_map_pass58_round18.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
