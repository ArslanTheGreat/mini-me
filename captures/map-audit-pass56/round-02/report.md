# Map audit pass 56 round 02 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/TravelDoors.luau and BETA pair projects/hidden-gems-beta/src/server/TravelDoors.luau (byte-identical).
- **Area:** portal hum Sound
- **Fault:** The portal Hum Sound slot could keep a legacy loop or a short RollOff, and a legacy _legacy hum was not stopped.
- **Fix:** Set hum.RollOffMaxDistance to 10000, retire _legacy effects on the rift with retireLegacyEffects (Looped false, Volume 0, Stop), and start hum only when not already playing.
- **Focused test:** `scripts/test/test_map_pass56_round02.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/TravelDoors.luau and projects/hidden-gems-beta/src/server/TravelDoors.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
