# Map audit pass 20 round 12 (TEST ONLY)

- **Fault:** `DeepWell.state` returned the live `p.collection` table, so a caller or remote path could mutate the saved profile collection.
- **Fix:** Added `copyCollection(src)` and `DeepWell.state` now returns a copy of `p.collection`; both copies match.
- **Focused test:** test_map_pass20_round12: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
