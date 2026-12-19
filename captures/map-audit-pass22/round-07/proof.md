# Map audit pass 22 round 07 (TEST ONLY)

- **Fault:** Gemkin cut: `GemGrowth.cut` indexes `p.inventory` and `worker.id` without guards, so a corrupt profile or team entry errors the cut roll.
- **Fix:** `Growth.cut` now returns on a non-table profile, ensures `p.inventory` is a table, skips non-table or non-string-id workers and checks `p.cards` and `p.cards.met` are tables.
- **Focused test:** `test_map_pass22_round7` failed first then 1 test OK; proof `captures/map-audit-pass22/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
