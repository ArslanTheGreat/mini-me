# Map audit pass 27 round 06 (TEST ONLY)

- **Fault:** HG_Hollow_Sway tween create errors when the sway root is destroyed mid-loop, so the sway thread fails instead of stopping.
- **Fix:** `HG_Hollow_Sway` now wraps both tween create/play calls in pcall, checks root after each step and breaks cleanly.
- **Focused test:** `test_map_pass27_round6` failed first then 1 test OK; proof `captures/map-audit-pass27/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
