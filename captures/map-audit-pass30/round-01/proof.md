# Map audit pass 30 round 01 (TEST ONLY)

- **Fault:** ToyPalette.has reads lower on a non-string name, so a bad name errors the palette match.
- **Fix:** `ToyPalette.has` now returns false unless name is a string before lowercasing and matching.
- **Focused test:** `test_map_pass30_round1` failed first then 1 test OK; proof `captures/map-audit-pass30/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
