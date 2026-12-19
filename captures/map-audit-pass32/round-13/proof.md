# Map audit pass 32 round 13 (TEST ONLY)

- **Fault:** Wallet.ensure profiles a non-Instance player, so a bad player errors the wallet repair.
- **Fix:** `Wallet.ensure` now returns a zero shards, glimmer and lumen table unless player is an Instance before reading the profile.
- **Focused test:** `test_map_pass32_round13` failed first then 1 test OK; proof `captures/map-audit-pass32/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
