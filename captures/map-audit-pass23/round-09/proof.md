# Map audit pass 23 round 09 (TEST ONLY)

- **Fault:** Deep Well load: `DeepWell.safeWhole` calls raw `tonumber(value)`, so a boolean or table value throws instead of returning 0.
- **Fix:** Both `DeepWell` copies now call `tonumber` in `safeWhole` only for a number or string value, keeping the existing finite/non-negative guard.
- **Focused test:** `test_map_pass23_round9` failed first then 1 test OK; proof `captures/map-audit-pass23/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
