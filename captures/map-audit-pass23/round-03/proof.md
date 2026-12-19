# Map audit pass 23 round 03 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.upgrade` trusts `p`, `p.inventory` and `p.gemkin` as tables, so a corrupt profile errors or silently writes to a non-table gemkin field.
- **Fix:** `Growth.upgrade` now rejects a non-table profile, creates a table `p.inventory` and a table `p.gemkin` before the upgrade write.
- **Focused test:** `test_map_pass23_round3` failed first then 1 test OK; proof `captures/map-audit-pass23/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
