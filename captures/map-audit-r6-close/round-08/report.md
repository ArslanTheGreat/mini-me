# Map audit round 8 of 20 - round 7 and round 6 open items fixed

Date: 2026-12-17 00:45 UTC. BETA place 102583151469622. Lock holder PARTNER (Buffy) (taken 2026-12-17 00:39 UTC, released after save).
Saved once through `save_place` as **v772** (ACK: location TeamCreate, status Saved, version 772, message "Saved to Roblox."; from v770; Team Create may have intermediate versions). Published stays **681**; nothing published.

## 1. Fixed items (live Edit + Play numbers)
- 16 deep `Lamplit glass` windows: added `R8_WindowLight` PointLight B0.9/R12 warm (255,205,140), Shadows false. Play: 16/16 deep Lamplit glass have own light; deep fixtures 28 total (Lamplit glass 16, Lamp foot 6, Amber glass 6), 28 within 30 studs, 26 within 12, 0 bad. SunlitQuarter lights 20 total / 20 on (round 6: 8 lights for 1,624 parts).
- 3 Lamp foot + Lampwright sign: 5 deep Lamp foot are 1.1-2.0 studs from Amber glass B1.8/R30; 6th is 12.4 studs from Guide lamp B1.25/R18; Lampwright sign is 9.7 studs from a Lamplit glass B0.9/R12 light.
- Hidden west-wall VaultDress stones: `VaultDress` source skips west pack stones outside pocket z 1128..1152 (10 stones) and west props/caps outside (3 props + 3 caps); source 10013 chars. Play: 0 Pack stone/Vault prop/Prop cap outside pocket; 4 Ore sacks max gap 0.000003.
- HG_Clutter climb clusters: `climbPlan` now uses `clusterGround` (source 20452 chars). Play: 137 parts total; climb area 36 parts, max gap 2.48 (Pulley arm on a seated cluster), bases seated.
- Gloaming camp: CampTable y -991.70 gap 0.00; DeepBrazier x4 y -990.70 gap 0.00; Pot y -991.16 gap 0.00; DeepFlame x4 B1.5/R28, size 2.2x3.6x2.2, transparency 0.30, y -987.70 (bottom -989.50 on brazier top -989.40).
- HG_Town_Dressing market cluster: barrels y 3.83 gap 0.00, crate y 3.81 gap 0.00; hoops y 2.73/4.93 and crate slat y 4.29 follow barrels/crate (attached, not floating).
- RusticFinish stall goods: 25 StallGoods balls resized to 0.75x0.7x0.75 and placed on each StallCounter top (3.86/15.86) in 5 rows; Play 25 goods boxes checked, 0 bad (bottom = counter top, no overhang).
- HG_Gloaming_Reach.Sleeper at (0,-1000000,0): removed; Play sleeperFar 0.
- HG_DeepCavern.ShaftLight: SpotLight B4.00/R120 -> B1.80/R60; Play B1.80/R60.
- Unanchored lights: 2 static reward lights anchored (Chest_Firefly FireFly, StarterCabin Chest_Lantern Glass); Edit unanchored light parts 0. Play 7 remaining are welded creature Crest parts on moving critters (RockBeetle, GlowMoth x3, CrystalCrab, CaveBat x2), all welded=true; left unanchored by design.
- Chest_Cyclotron Handle light B0/R0 -> B0.60/R12; Play B0.60/R12.

## 2. Audit
- Boot: `BETA_BootLog` ends `party ready`; `BETA_Nodes` 53 children (StarterRock + 52 seams), 52/52 seam prompts ready.
- Lights: 939 total, 864 on, 0 enabled with B<=0 or R<=0.
- Far parts: 0; enabled prompts: 94.
- No repo test suite run; checks are live Studio Edit and Play probes.

## 3. Open / round 9 candidates
- No new critical, gameplay, visual or performance fault found in this pass.
- Round 8 DONE; round 9 not started.
