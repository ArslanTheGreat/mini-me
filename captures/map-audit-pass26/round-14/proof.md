# Map audit pass 26 round 14 (TEST ONLY)

- **Fault:** TreeDepth.start writes OnInvoke on any existing TreeControl, so a wrong-class TreeControl errors the tree probe hook.
- **Fix:** `TreeDepth.start` now destroys a wrong-class TreeControl and makes a BindableFunction.
- **Focused test:** `test_map_pass26_round14` failed first then 1 test OK; proof `captures/map-audit-pass26/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
