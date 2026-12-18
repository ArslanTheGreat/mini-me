# Map audit pass 25 round 16 (TEST ONLY)

- **Fault:** Ore art: `OreArt.dress` loops `m:GetDescendants` on a non-Instance model, so a bad model errors the ore art dressing.
- **Fix:** `Art.dress` now returns a no-op toggle when `m` is not an Instance, before the descendant loop.
- **Focused test:** `test_map_pass25_round16` failed first then 1 test OK; proof `captures/map-audit-pass25/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
