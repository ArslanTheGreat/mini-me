# Map audit pass 27 round 05 (TEST ONLY)

- **Fault:** HG_Hollow_Sway treats any truthy Sway attribute as on, so a string or number turns sway on for a model that did not ask for it.
- **Fix:** `HG_Hollow_Sway` now requires the boolean `Sway == true` before swaying a model.
- **Focused test:** `test_map_pass27_round5` failed first then 1 test OK; proof `captures/map-audit-pass27/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
