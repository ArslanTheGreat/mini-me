# MAP-AUDIT-20 pass 2 after R6 acceptance (2026-12-16)

Second whole-map 20-round pass. It starts after the R6 milestone was accepted in Play and uses the
shape and priority order in `docs/MAP-AUDIT-LOOP.md` with `docs/MAP-AUDIT-20.md` as the evidence
base. No round touches Boofy's 13 read-only files (`HudLayout`, `HudButtons`, `HudClient`,
`VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`,
`GuidanceHud`, `WalletHud`, `Boot`). No round adds a trail, an aura, a fake body block, a limb C0
write on the player rig or an R15 path.

| round | findings | fixes | checks | new problems |
| --- | --- | --- | --- | --- |
| 1 | Whole-map pass over spawn, plaza, shops, travel doors, cave entrances and seams found live servers built the Studio crouch ceiling slab and three coloured parkour blocks (HG_TestPad, HG_TestSlab, HG_TestLedge, HG_TestBar, HG_TestWall) around (3990, 806), about 12 studs from the village spawn at (4000, 812); they were visible, collidable and separate from the real spawn floor. | ServerGuard.fixSpawns now builds the test pad, slab, ledge, bar and wall only inside an if RunService:IsStudio() gate; the live spawn levelling, HG_SpawnFloor plate, dead-line move and RespawnLocation pin stay outside the gate. No Boofy read-only file touched. | test_map_pass2_round1 3 pass; test_first_two_minutes_audit 7 pass; test_r6_only_rig 4 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here. | Travel doors still show a false refusal on the first transient failure and race the 6 s settle timer against retries; round 2 inspects travel doors. |
