# Map audit pass 22 round 15 (TEST ONLY)

- **Fault:** Ore hit: `OreRevamp.hit` compares raw `p.pick` with `pickNeed`, so a string, table or boolean pick value throws in the pick gate.
- **Fix:** `OreRevamp.hit` now reads `rawPick` only from a table profile and uses `ownedPick = 1` unless it is a finite number.
- **Focused test:** `test_map_pass22_round15` failed first then 1 test OK; proof `captures/map-audit-pass22/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
