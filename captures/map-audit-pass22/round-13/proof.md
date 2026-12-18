# Map audit pass 22 round 13 (TEST ONLY)

- **Fault:** Gemkin lead: `GemkinMine.activeId` indexes `cards.met[id]` without checking `p.cards`, `cards.party` or `cards.met` are tables, so a corrupt profile errors the lead pick.
- **Fix:** `GemkinMine.activeId` now requires table `cards`, table `party`, table-array index 1 and treats a non-table `met` as unmet.
- **Focused test:** `test_map_pass22_round13` failed first then 1 test OK; proof `captures/map-audit-pass22/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
