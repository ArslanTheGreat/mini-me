# Map audit pass 29 round 02 (TEST ONLY)

- **Fault:** Hoverboard.equip trusts a non-Instance player and Character and calls FindFirstChild on a bad character.
- **Fix:** `Hoverboard.equip` now guards player and Character as Instances before Lookup and Humanoid reads.
- **Focused test:** `test_map_pass29_round2` failed first then 1 test OK; proof `captures/map-audit-pass29/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
