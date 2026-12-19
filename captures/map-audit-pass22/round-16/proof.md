# Map audit pass 22 round 16 (TEST ONLY)

- **Fault:** Ore grant: `OreRevamp.grant` indexes `p.inventory` and adds raw values with no table, key or number guards, so a bad profile or count errors seam rewards.
- **Fix:** `grant` now requires a table profile and string key, creates a table `p.inventory` if needed and sanitises both the old count and the added amount.
- **Focused test:** `test_map_pass22_round16` failed first then 1 test OK; proof `captures/map-audit-pass22/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
