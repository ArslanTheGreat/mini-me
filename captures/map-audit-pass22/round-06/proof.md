# Map audit pass 22 round 06 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.level` indexes `p.gemkin[id]` when `p.gemkin` is a string, number or boolean, so the Gemkin row or upgrade check errors.
- **Fix:** `Growth.level` now requires `p` and `p.gemkin` to be tables before reading `p.gemkin[id]`.
- **Focused test:** `test_map_pass22_round6` failed first then 1 test OK; proof `captures/map-audit-pass22/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
