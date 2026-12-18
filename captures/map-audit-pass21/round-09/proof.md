# Map audit pass 21 round 09 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.owned` loops over `p.inventory` without checking it is a table, so a corrupt profile errors the owned list.
- **Fix:** `GemGrowth.owned` now iterates `p.inventory` only when it is a table, else an empty table.
- **Focused test:** `test_map_pass21_round9` 1 test OK; proof `captures/map-audit-pass21/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
