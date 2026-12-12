# NPC look sweep - done, 12 Dec 2026

BETA, place `ad08a4a4-b86f-4ad8-9203-de108bdc0a36`, in Play, server data model. The 11 people
were recoloured, given one signature piece each and 11 different skin tones. No joint and no
`Animate` script was touched.

## The numbers after the change

| measure | before | after |
|---|---|---|
| NPCs at 60% dominant colour | **0 of 11** | **11 of 11** (60% to 63%) |
| distinct head colours | **5** | **11** |
| `AnimationConstraint` joints per NPC | 15 | **15** (unchanged) |
| `Animate` script present | yes, 11 of 11 | **yes, 11 of 11** |
| walk, measured live | not measured | **`Person_walker_one` moved 10.11 studs in 2.5 s**, state `Running`, 1 animation track playing; `Person_walker_two` moved 11.40 studs |

| NPC | family | dominant 60% | support 30% | accent 10% | skin | signature piece |
|---|---|---|---|---|---|---|
| `Girl_miner` | Umbra | #3B3348 63% | #1E1A26 27% | #B06BE0 10% | #E8B98F | **head lamp** on the helmet, neon (#B06BE0) |
| `Girl_fighter` | Ember | #8C3A2A 60% | #3B241C 32% | #F2A03C 8% | #C68642 | **pickaxe across the back**, ember head |
| `Person_shopkeeper` | Radiant | #C9A227 60% | #4A3A16 31% | #FFE9A8 9% | #F2D3B3 | **hanging shop lamp** on a post at the shoulder |
| `Person_queue_one` | Verdant | #35603C 60% | #1E3526 30% | #C9D96B 10% | #A9714B | **crate carried in front** |
| `Person_queue_two` | Tide | #20506E 60% | #123040 29% | #7FD3D0 11% | #8D5524 | **satchel at the hip**, tide flap |
| `Person_well_keeper` | Tide | #20506E 60% | #123040 29% | #7FD3D0 11% | #EED5C0 | **bucket in the right hand** |
| `Person_smith` | Ember | #8C3A2A 60% | #3B241C 29% | #F2A03C 11% | #6B3F22 | **hammer over the shoulder**, hot neon head |
| `Person_walker_one` | Gale | #6E7F8C 60% | #333F47 29% | #E6EDF2 11% | #D9A066 | **tall staff with a lantern at the top** |
| `Person_walker_two` | Gale | #6E7F8C 60% | #333F47 29% | #E6EDF2 10% | #B87B5B | **courier pack and bedroll** on the back |
| `Person_sweeper` | Radiant | #C9A227 61% | #4A3A16 30% | #FFE9A8 9% | #4A2C17 | **broom**, pole in hand, head at the ground |
| `Person_sitter` | Verdant | #35603C 60% | #1E3526 30% | #C9D96B 10% | #7A4A2E | **walking cane** with a knob |

The share is measured by part volume: every part except the head, the two hands and the new
pieces. The head and hands carry skin, and the signature pieces carry wood, metal or the accent,
so neither is counted twice.

Four people landed at 57-59% on body parts alone (fighter 57, shopkeeper 59, queue one 59, well
keeper 58). Each got one garment part in the dominant colour, sized from the measured gap to land
on 60.5%: `Look_ChestBand` on the fighter (1.90 x 0.87 x 1.00) and on queue one (1.90 x 0.34 x
1.00), `Look_Apron` on the shopkeeper (1.90 x 0.28 x 1.00) and on the well keeper (1.90 x 0.75 x
1.00).

## Proof

| still | what it shows |
|---|---|
| `captures/p140/npc-walker-1.jpg` | `Person_walker_one` (Toby) mid-stride at about 11 studs: Gale grey-blue coat, pale accent, the lantern staff in the right hand, the town behind |
| `captures/p140/town-wide-1.jpg` | the town from 62 studs up, with the folk in it |

Walk, measured in the server while the game ran: `Person_walker_one` from 4107.9, 2.9, 796.9 to
4118.0, 3.0, 797.9 in 2.5 s = **10.11 studs**, `HumanoidStateType.Running`, 1 track playing.

## What this pass found, and why the look is not saved in the place

The 11 people are **built at runtime** by `src/server/TownFolk.luau` and dressed by
`src/server/TownDresser.luau` (nine `TownFolk`) and `DeepWell.luau` (two `DeepWellGirls`). They do
not exist in the Edit data model at all: a scan of Workspace, ServerStorage, ReplicatedStorage,
Lighting and ServerScriptService found **0** `Person_*` or `Girl_*` models there.

So the look is applied to the live session, and it does not survive a stop. It also gets
overwritten once on start: `RusticLook.repaint()` repaints colour and material across the world and
ran **after** the first pass, which put the old palette back at about 22:20. The pass was run a
second time after the repaint finished, and **held for 10 s and through the stills** (re-measured:
11 of 11 at 60%). Nothing was saved and nothing was published.

To keep the look, the build chat has to put the palette into the dresser. The data is ready in
`plans/npc-look-p140.luau`: family palettes, skin tones, signature pieces and the garment trim
sizes, in the same shape as the `DRESS` table in `TownDresser.luau`.

## Files for a replay

| file | what it does |
|---|---|
| `captures/p140/recolour.luau` | colours, skins and signature pieces, all 11, with the report |
| `captures/p140/pass2.luau` | the garment part that lifts the four short ones to 60.5% |
| `captures/p140/measure.luau` | the check: dominant share, head colours, joints, `Animate` |
| `captures/p140/walk.luau` | the walk sample: two positions 2.5 s apart, state, track count |

Order: start Play, wait for the world to finish its own repaint (about 20 s), run `recolour`, run
`pass2`, run `measure`, then capture.
