# Map audit pass 20 round 05 (TEST ONLY)

- **Fault:** Grade III map ore nodes carry `Grade` / `GradeNumber` but no `Quality`, so `OreRevamp.qualityOf` fell back to grade I; the pick gate accepted a raw `pickByGrade` value and the comment named the wrong picks.
- **Fix:** `OreRevamp` now falls back to `GradeNumber` then the `Grade` letter, sanitizes the pick need to a finite whole number with fallback 1, and the comment states I/II pick 1, III pick 3, IV pick 4, V pick 5.
- **Focused test:** test_map_pass20_round5: 2 tests, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
