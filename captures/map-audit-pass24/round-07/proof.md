# Map audit pass 24 round 07 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.cost` reads raw `C.maxLevel` and `C.levelCost`, so a missing config or non-number cost errors the upgrade cost row.
- **Fix:** `Growth.cost` now defaults maxLevel to 5, returns nil for a non-table levelCost, and returns only a finite non-negative whole cost.
- **Focused test:** `test_map_pass24_round7` failed first then 1 test OK; proof `captures/map-audit-pass24/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
