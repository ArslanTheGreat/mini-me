# Map audit pass 32 round 02 (TEST ONLY)

- **Fault:** Guide.buy reads the page table and profile on a non-Instance player, so a bad player errors the guidebook buy.
- **Fix:** `Guide.buy` now returns an empty state and Player missing unless player is an Instance before resolving the floor and profile.
- **Focused test:** `test_map_pass32_round2` failed first then 1 test OK; proof `captures/map-audit-pass32/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
