# Map audit pass 20 round 17 (TEST ONLY)

- **Fault:** `GirlCompanions` kept non-table girls entries and non-string party ids in live state, so malformed state survived refresh and push paths.
- **Fix:** Added `tableOf` and `sanitizeState` (girls must be tables with a string id, party ids strings), called it in redraw, refresh and the Changed push; both copies match.
- **Focused test:** test_map_pass20_round17: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
