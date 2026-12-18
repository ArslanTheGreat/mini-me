# Map audit pass 21 round 10 (TEST ONLY)

- **Fault:** Map travel doors: `HG_TravelDoors.cooldownSeconds` calls `tonumber` on the raw config value, so a non-number config value throws at boot and breaks the door cooldown.
- **Fix:** `HG_TravelDoors.cooldownSeconds` now requires a number or string before `tonumber`, with the 8 s fallback for bad, non-finite or non-positive values.
- **Focused test:** `test_map_pass21_round10` 1 test OK; proof `captures/map-audit-pass21/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
