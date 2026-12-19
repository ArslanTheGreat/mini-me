# Map audit pass 29 round 05 (TEST ONLY)

- **Fault:** CuttingHouse.rateFor indexes raw Economy.shardPerCut, so a missing or non-table table errors the bench rate lookup.
- **Fix:** `CuttingHouse.rateFor` now returns nil unless Economy and shardPerCut are non-empty tables before indexing.
- **Focused test:** `test_map_pass29_round5` failed first then 1 test OK; proof `captures/map-audit-pass29/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
