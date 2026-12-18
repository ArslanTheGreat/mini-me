# Map audit pass 33 round 14 (TEST ONLY)

- **Fault:** TestHarness.start watch reads Character on a non-Instance player, so a bad player errors the Studio watch.
- **Fix:** The `TestHarness.start` watch helper now returns unless player is an Instance before reading Character and connecting CharacterAdded.
- **Focused test:** `test_map_pass33_round14` failed first then 1 test OK; proof `captures/map-audit-pass33/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
