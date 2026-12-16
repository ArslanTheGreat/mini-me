# R6-ACCEPTANCE - owner's real-play checklist for the R6 rebuild

The exact checklist the owner uses in a real Play session for this rebuild (2026-12-16). One line
per check; the last column is what "pass" looks like. This workspace has no Studio or Play, so no
row is marked passed here. The R6 milestone is accepted only when all 10 rows pass in one real Play
session by the owner, including one respawn.

| # | check in real Play | pass looks like |
| --- | --- | --- |
| 1 | Stock R6 body with stock blocky sizes | The player is the stock R6 character: `HumanoidRootPart`, `Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg` at stock blocky sizes, `Humanoid.RigType = R6`, no R15 parts and no extra welded parts. |
| 2 | Owner's own look (shirt, pants, skin, real accessories) | Shirt, pants, skin tone and real Roblox accessories match the owner's Roblox avatar on spawn and after respawn; nothing falls back to a default placeholder look. |
| 3 | No fake hair or collar blocks | No `HG_Collar`, no `HG_Hair` model and no other fake welded hair, collar or dressing blocks appear on the rig in Edit or Play. |
| 4 | No fixed jacket or white glove or shoe colours | Torso, arms, hands, legs and feet show the owner's own avatar colours; no painted fixed jacket torso, blue trousers, white gloves or white shoes. |
| 5 | Legs never pass the torso in walk or sprint | During a walk and a full sprint, every leg part stays below the torso; no leg lifts through or clips into the torso on any frame. |
| 6 | Stock R6 walk and run visible | The stock R6 idle, walk and run animations show in Play; the legs and arms move in the stock R6 walk and run and do not look frozen or hand-posed. |
| 7 | Pickaxe swings three hits on a click | One click (or tap) starts strike 1 and runs strikes 1 -> 2 -> 3 by itself, with all three arm swings visible on `Right Arm` and no extra clicks needed. |
| 8 | No yellow trail or aura | No yellow swing trail, no `SwingTrail` part, no `HG_Slash` ribbon and no bright pickaxe aura or glow appear during or after a swing, after a respawn or after an unequip/re-equip. |
| 9 | Pickaxe stays in the right hand | The pickaxe stays gripped in the R6 right arm (`Right Arm`) through idle, walk, sprint and swing; it never drops, floats or jumps to the left hand or back. |
| 10 | Swing works after a respawn | After one death and respawn, and after an unequip/re-equip, the next single click still plays the full three-hit swing 1 -> 2 -> 3 with the pickaxe in the right hand; no missing arm motion, no yellow trail and no aura. |

## How to record the result

Write PASS or FAIL for each row with one line of what you saw, on `BOARD-BUFFY.md`. The milestone is
done only when all 10 rows pass in the same Play session after a respawn.

Repo status (2026-12-16 03:29 UTC): the four 03:07 blockers were fixed in the repo at 03:16 UTC,
and two follow-up Play-read faults are fixed now. No trail or aura builder exists in any respawn or
tool re-bind path (`PickaxeJuiceClient` `bindTool`/`releaseTool`/`watchCharacter`/`CharacterAdded`,
`MineLifeClient` `swingArm`/`CharacterAdded`); `test_pickaxe_juice` fails if one returns. One click
starts strike 1 and `PickaxeClip.comboStep` runs the full chain 1 -> 2 -> 3 by itself, ignores extra
taps, then rests at stage 0; `MineLifeClient` resets the chain and stops its loop on respawn
(`CharacterAdded`) and on tool `Unequipped`, so the next click after a respawn or re-equip still
plays all three strikes; `test_pickaxe_combo` covers the chain and both resets on the R6 right arm.
No row is marked passed here: the PC chat and owner must run all 10 rows in one real Play session,
including one respawn and an unequip/re-equip.
