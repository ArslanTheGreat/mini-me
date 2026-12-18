# Map audit pass 30 round 06 (TEST ONLY)

- **Fault:** BibleSweep.roleOf reads Material and Name on a non-BasePart, so a bad part errors the colour role lookup.
- **Fix:** `BibleSweep.roleOf` now returns stone unless d is an Instance BasePart before reading Material or Name.
- **Focused test:** `test_map_pass30_round6` failed first then 1 test OK; proof `captures/map-audit-pass30/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
