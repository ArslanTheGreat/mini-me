# Map audit pass 20 round 07 (TEST ONLY)

- **Fault:** `GuidePanel` trusted `HG_OpenGuide` and its open argument as a page floor without requiring a finite whole number present in `Guidebook.floors`.
- **Fix:** Added `validFloor(value): number?` requiring a finite whole known floor, and used it in `openPanel` and the `HG_OpenGuide` handler on both copies.
- **Focused test:** test_map_pass20_round7: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
