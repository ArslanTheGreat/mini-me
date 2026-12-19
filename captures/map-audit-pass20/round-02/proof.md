# Map audit pass 20 round 02 (TEST ONLY)

- **Fault:** `HG_DeepGate.send` accepted a `Vector3` arrival with NaN or infinite components, which would poison the player CFrame on a gate jump (return or Deep Hall).
- **Fix:** Added `finitePosition(v)` and refuse a non-finite `ArrivePos` before the move; cooldown cleanup on `PlayerRemoving` stays.
- **Focused test:** test_map_pass20_round2: 2 tests, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
