# NPC audit pass 53 (TEST ONLY)

Pass 53 is a 20-round NPC seat and walker loop audit against the map and card work landed the same night, on main `07f67ab99` (pass 52 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is every TownFolk stander seat, home look target and walker loop against map pass 51 solid props (bell post, windlass, scaffolds, cart, shrine, hoist goods, Clutter queue rail posts), map passes 45-47 collision (Claim pads, Cutting House plinth, deck guards), card pass 54 moved find spots and the card pass 53 14-stud meet radius. No Studio Play frames, no Studio writes, no save, no publish. The mine, movement, outfits, Boofy 13 read-only files, protected `Pickaxe.luau` and `Tools.luau` were not touched. BETA and map `TownFolk.luau` stay byte-identical.

## Round table

| Round | Fault and fix | Check |
| --- | --- | --- |
| 1 | Sedge seat inside the solid PlazaWellHead: Sedge's FOLK seat at (4188,776) is inside the solid PlazaWellHead footprint, so he stands inside the well and the fallback spot is left to move him. Fix: Move Sedge's seat to (4180,768), outside the well footprint. | `test_npc_pass53_round01` failed first then OK; `captures/npc-audit-pass53/round-01/`. Studio Play owed. |
| 2 | Sedge look target inside the solid PlazaWellHead: Sedge's home look target at (4195,782) is inside the solid PlazaWellHead, so his idle facing points into the well. Fix: Move Sedge's look target to (4185,771), outside the well and toward it. | `test_npc_pass53_round02` failed first then OK; `captures/npc-audit-pass53/round-02/`. Studio Play owed. |
| 3 | Ida seat clips the solid PlazaWellHead edge: Ida's FOLK seat at (4200,790) is 0.92 studs from the solid PlazaWellHead box, inside shoulder clearance. Fix: Move Ida's seat to (4198,792), 2.37 studs clear of the well. | `test_npc_pass53_round03` failed first then OK; `captures/npc-audit-pass53/round-03/`. Studio Play owed. |
| 4 | Nell seat inside the solid Forge_Mass: Nell's FOLK seat at (4200,808) is inside the solid Forge_Mass building. Fix: Move Nell's seat to (4208,798), clear of Forge_Mass and still beside the queue. | `test_npc_pass53_round04` failed first then OK; `captures/npc-audit-pass53/round-04/`. Studio Play owed. |
| 5 | Pip seat inside the solid Forge_Mass: Pip's FOLK seat at (4176,812) is inside the solid Forge_Mass building. Fix: Move Pip's seat to (4176,798), clear of Forge_Mass on the plaza side. | `test_npc_pass53_round05` failed first then OK; `captures/npc-audit-pass53/round-05/`. Studio Play owed. |
| 6 | Rowe waypoint floor is raised on the Dais: Rowe's first waypoint at (4012,800) sits on the Dais top at y=2.0 while the other waypoints are on floor y=0.03, so the loop starts with a hover and drop. Fix: Move the Rowe loop to the flat street rectangle (4034,764)-(4076,780). | `test_npc_pass53_round06` failed first then OK; `captures/npc-audit-pass53/round-06/`. Studio Play owed. |
| 7 | Rowe loop overlaps the solid Dais: Rowe's left loop edge at x=4012 crosses the solid Dais footprint at z=788..800, so the walker jitters on or climbs the edge. Fix: Move the Rowe loop east of the Dais to x=4034..4076, z=764..780. | `test_npc_pass53_round07` failed first then OK; `captures/npc-audit-pass53/round-07/`. Studio Play owed. |
| 8 | Rowe loop crosses Bess find plinth: Rowe's top loop edge z=800 crosses Bess find plinth at (4044,798) within body width. Fix: Move the Rowe loop clear of the plaza find plinth row. | `test_npc_pass53_round08` failed first then OK; `captures/npc-audit-pass53/round-08/`. Studio Play owed. |
| 9 | Rowe loop crosses Ivo find plinth: Rowe's top loop edge z=800 crosses Ivo find plinth at (4049,798) within body width. Fix: Move the Rowe loop clear of the plaza find plinth row. | `test_npc_pass53_round09` failed first then OK; `captures/npc-audit-pass53/round-09/`. Studio Play owed. |
| 10 | Rowe loop crosses Lune find plinth: Rowe's top loop edge z=800 crosses Lune find plinth at (4054,798) within body width. Fix: Move the Rowe loop clear of the plaza find plinth row. | `test_npc_pass53_round10` failed first then OK; `captures/npc-audit-pass53/round-10/`. Studio Play owed. |
| 11 | Rowe loop crosses Greta find plinth: Rowe's top edge and corner at (4060,800) cross Greta find plinth at (4059,798) within body width. Fix: Move the Rowe loop clear of the plaza find plinth row. | `test_npc_pass53_round11` failed first then OK; `captures/npc-audit-pass53/round-11/`. Studio Play owed. |
| 12 | Rowe loop enters the 14-stud plaza meet radius: Rowe's loop passes 1.0 stud from Greta find spot, inside the card pass 53 MEET_RADIUS of 14, so a player near Rowe auto-meets girls. Fix: Move the Rowe loop at least 14 studs from every plaza find spot. | `test_npc_pass53_round12` failed first then OK; `captures/npc-audit-pass53/round-12/`. Studio Play owed. |
| 13 | Toby loop hits solid Clutter queue rail posts: Toby's top edge z=800 crosses the four solid Clutter queue rail posts at x=4122, 4124.2, 4126.4 and 4128.6. Fix: Move the Toby loop north of the rail to z=778..794. | `test_npc_pass53_round13` failed first then OK; `captures/npc-audit-pass53/round-13/`. Studio Play owed. |
| 14 | Toby waypoint inside the solid Brazier: Toby's corner waypoint (4140,770) is inside the solid Descent Gates Brazier footprint at (4141.4,771). Fix: Move the Toby loop west to x=4100..4126, z=778..794. | `test_npc_pass53_round14` failed first then OK; `captures/npc-audit-pass53/round-14/`. Studio Play owed. |
| 15 | Toby loop segment passes through the solid Brazier: Toby's right loop edge x=4140 and bottom edge z=770 pass through the solid Brazier at (4141.4,771). Fix: Move the Toby loop clear of the Brazier footprint. | `test_npc_pass53_round15` failed first then OK; `captures/npc-audit-pass53/round-15/`. Studio Play owed. |
| 16 | Toby corner floor is a raised 3.3-stud rim: Toby's waypoint (4140,770) has floor top y=3.3 on the Brazier top while the other waypoints are at floor y=0, so the loop starts with a hover and drop. Fix: Move the Toby loop to flat street floor at z=778..794. | `test_npc_pass53_round16` failed first then OK; `captures/npc-audit-pass53/round-16/`. Studio Play owed. |
| 17 | Toby loop enters Tove 14-stud meet radius: Toby's corner at (4140,770) is 12.04 studs from Tove's find spot at (4141,758), inside the 14-stud meet radius. Fix: Move the Toby loop clear of the Cutting find row. | `test_npc_pass53_round17` failed first then OK; `captures/npc-audit-pass53/round-17/`. Studio Play owed. |
| 18 | Toby loop enters Pippa 14-stud meet radius: Toby's corner at (4140,770) is 12.00 studs from Pippa's find spot at (4136,758), inside the 14-stud meet radius. Fix: Move the Toby loop clear of the Cutting find row. | `test_npc_pass53_round18` failed first then OK; `captures/npc-audit-pass53/round-18/`. Studio Play owed. |
| 19 | Toby loop enters Mica 14-stud meet radius: Toby's corner at (4140,770) is 13.42 studs from Mica's find spot at (4146,758), inside the 14-stud meet radius. Fix: Move the Toby loop clear of the Cutting find row. | `test_npc_pass53_round19` failed first then OK; `captures/npc-audit-pass53/round-19/`. Studio Play owed. |
| 20 | Rowe loop crosses plaza find ground pads: Rowe's top edge z=800 crosses the collidable 8x8 Find ground pads under the plaza find spots at z=798. Fix: Move the Rowe loop south to z=764..780, clear of the find ground pads. | `test_npc_pass53_round20` failed first then OK; `captures/npc-audit-pass53/round-20/`. Studio Play owed. |

## Fix summary

- TownFolk seats: Sedge `(4188,776)` -> `(4180,768)` with look `(4195,782)` -> `(4185,771)`; Ida `(4200,790)` -> `(4198,792)`; Nell `(4200,808)` -> `(4208,798)`; Pip `(4176,812)` -> `(4176,798)`. Marlow, Bram and Ottilie stay at their seats; all seven standers remain at least 10 studs apart and on flat floor y 0.00-0.03.
- Walker loops: Toby `(4100,800)-(4140,800)-(4140,770)-(4100,770)` -> `(4100,778)-(4126,778)-(4126,794)-(4100,794)` with start x,z `(4100,778)`; Rowe `(4012,800)-(4060,800)-(4060,778)-(4012,778)` -> `(4034,764)-(4076,764)-(4076,780)-(4034,780)` with start x,z `(4034,764)`. Both loops stay on flat floor, clear of solid map and scripted props, clear of find plinths and find ground pads, and at least 14 studs from every street/plaza/cutting find spot.
- Old pin `test_npc_pass1_round07.py` refreshed for the new seat coordinates; `test_npc_pass2_round20.py` still checks Rowe start equals the first loop point.
- Find prompt order: no stander seat is within 24 studs of any find spot and no walker route is within 14 studs of any find spot, so the talk prompt is reached without the auto-meet trigger firing first. `GirlCards.luau`, `NpcTalk.luau` and `Guidance.luau` needed no edit.

## Map notes

- No map file edit was needed for pass 53. All faults were NPC seat or waypoint coordinates and were fixed in `TownFolk.luau` in both BETA and map.
- Cutting House plinth at `(4148,764)` (5.2 x 3.4, collision pass 46) is clear of the new Toby loop; no map note. Claim plot pads and fence (pass 46-47) are clear of all TownFolk seats and loops; no map note. Great Tree deck rails, guards, hollow and stairs have no TownFolk seat or loop; no map note.
- Map owner note only: Clutter queue rail posts remain solid at z=800 as pass 51 intended; the Toby loop now stays north of them.

## Checks

- Fail-first on pre-fix HEAD `07f67ab99`: `Ran 20 tests in 3.043s FAILED (failures=20)`.
- Focused pass 53: `Ran 20 tests in 9.104s OK`.
- All NPC suite: `Ran 1072 tests in 11.343s OK (skipped=172)`.
- Old pins `test_npc_pass1_round07` and `test_npc_pass2_round20`: `Ran 2 tests OK`.
- BETA/map `TownFolk.luau` byte-identical (`cmp` 0).
- Count mirror 9689 before merge (9669 plus 20 pass 53 tests); 20 `npc pass 53` TEST ONLY ledger rows; proof ledger clean; `queue_check.py` `QUEUE OK`.
- Fix/tests commit `355279f63`; close-out commit `da7a88a74`; origin/main `decc21371` merged keeping both sides in `306172870`; final count mirror 9789 (9769 from origin plus 20 pass 53 tests); after merge focused 20 OK, all NPC 1072 OK (skipped=172), old pins 2 OK; Origin/main `5a26db06c` merged keeping both sides in `e978e0c18`; final count mirror stays 9789; after merge focused 20 OK, all NPC 1072 OK (skipped=172). TEST ONLY, 0 Studio Play frames.

## Owed on TahaLaptop Studio Play

1. Fresh Play on the real place: confirm Sedge stands beside the well (not inside), Ida and Nell queue on the open plaza, Pip sweeps the plaza side, and no NPC is inside the PlazaWellHead or Forge_Mass.
2. Watch Toby and Rowe for one full loop each: flat floor, no hover, no jitter at the old Brazier, Dais, Clutter queue posts or Cutting House plinth.
3. Walk up to a Cutting find plinth (Pippa, Tove, Mica) and a plaza find plinth (Bess, Ivo, Lune, Greta): the plinths stand clear, and the girl meet trigger does not fire while walking or talking with Toby or Rowe.
4. Talk to every TownFolk NPC at 7-10 studs: the talk prompt appears normally, no auto-meet fires first, and walkers keep their route after close.
5. Confirm no red Output from TownFolk, People, NpcTalk or GirlCards on fresh boot, leave and rejoin.
6. Earlier pass 45-52 Studio Play checklists remain owed.
