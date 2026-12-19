# Map audit pass 25 round 05 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.cut` calls `node:GetAttribute` and indexes grade names without checking node or q, so a bad node or grade errors the gem cut.
- **Fix:** `Growth.cut` now requires an Instance node and a finite number q, clamps q to the grade name range, and keeps the earlier profile guard.
- **Focused test:** `test_map_pass25_round5` failed first then 1 test OK; proof `captures/map-audit-pass25/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
