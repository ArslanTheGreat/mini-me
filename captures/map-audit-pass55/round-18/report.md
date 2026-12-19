# Map audit pass 55 round 18 (TEST ONLY)

- **Map file:** projects/hidden-gems/Client/RideClient.luau (map-only).
- **Area:** phone tap lock
- **Fault:** RideClient bound the RIDE button with no tap lock, so a double tap on a phone sent two toggles on one press.
- **Fix:** Add an asking flag around ask(id) so a second Activated tap is ignored while the first is in flight.
- **Focused test:** `test_map_pass55_round18` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `9d8caa054`.
- **Pairs:** Map-only module; no BETA copy exists. Hoverboard.luau pair stays byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
