# Map audit pass 30 round 11 (TEST ONLY)

- **Fault:** BibleSweep.keyOf reads R/G/B on a non-Color3 or non-finite colour, so a bad colour errors the colour key.
- **Fix:** `BibleSweep.keyOf` now returns 0,0,0 unless c is a finite Color3 before string formatting.
- **Focused test:** `test_map_pass30_round11` failed first then 1 test OK; proof `captures/map-audit-pass30/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
