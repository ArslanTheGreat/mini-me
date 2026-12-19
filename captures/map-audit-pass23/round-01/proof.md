# Map audit pass 23 round 01 (TEST ONLY)

- **Fault:** Map doors: `HG_TravelDoors.bindPads` reuses an existing child named `WarpPrompt` without checking it is a ProximityPrompt, so a wrong-class child errors when prompt fields are set and later pads never wire.
- **Fix:** `bindPads` now destroys a non-ProximityPrompt `WarpPrompt`, sets it to nil and creates a fresh `ProximityPrompt` before wiring.
- **Focused test:** `test_map_pass23_round1` failed first then 1 test OK; proof `captures/map-audit-pass23/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
