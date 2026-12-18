# Map audit pass 30 round 07 (TEST ONLY)

- **Fault:** BibleSweep.targetColour reads Position and ancestors on a bad part or non-string role, so bad input errors the colour target.
- **Fix:** `BibleSweep.targetColour` now returns CREAM for a bad part and normalises a non-string role to stone before its branches.
- **Focused test:** `test_map_pass30_round7` failed first then 1 test OK; proof `captures/map-audit-pass30/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
