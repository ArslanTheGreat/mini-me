# Map audit pass 23 round 04 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.upgrade` reads raw `C.maxLevel` and `C.levelCost[level+1]`, so a short or bad config errors the upgrade or compares against a nil cost.
- **Fix:** `Growth.upgrade` now defaults `maxLevel` to 5 for a non-whole/non-positive/non-number value and rejects an upgrade when the level cost is not a finite non-negative number.
- **Focused test:** `test_map_pass23_round4` failed first then 1 test OK; proof `captures/map-audit-pass23/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
