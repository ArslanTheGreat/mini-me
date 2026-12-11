# Resume — Hidden Gems mine on the BETA place

Place: universe 10783977372, place 102583151469622. Every pass prints `game.GameId` (must be
10783977372) and the Workspace BasePart count.

## Pass 43 state — the toy look pass (landed)

Rule change for this pass only: Material and Color of village parts may change. Nothing is
moved, resized or deleted, and their arena is untouched.

`BetaServer/ToyPalette` runs last in `VillageCavern.start()` and works from an allow list. It
skips `VillageCavern`, `DeepWellPortal`, `DeepWellGirls`, `BETA_Nodes` and characters, and it
leaves Neon, Glass, Ice, Fabric and every material it does not know alone.

| role | how it is found | colour | material |
| --- | --- | --- | --- |
| ground | Grass, LeafyGrass, Ground, or a name with grass/fern/moss/hedge/lawn/turf/bush/crop | leaf `138,206,120` / `112,184,96` | Grass |
| paving | name has street/path/road/court/market/plaza/paving/tile/threshold | cream `250,244,230` / slate `206,212,214` | SmoothPlastic |
| stone | Slate, Rock, Limestone, Concrete, Cobblestone, Brick, Plaster, Marble, Sandstone, Sand | cream `250,244,230` / creamDeep `226,216,196` | SmoothPlastic |
| roof | name has roof/gable/awning/canopy/chimney | coral `242,126,110` / `214,98,86` | SmoothPlastic |
| wood | Wood, WoodPlanks | honey `228,178,106` / `198,148,84` | SmoothPlastic |
| water | Water, or a name with water/pond/falls/river | turquoise `78,224,230` / `52,190,205` | unchanged |

Value steps: the two tones of a pair are picked on a 9-stud grid
(`floor(x/9)+floor(z/9)+floor(y/9)`), so no two neighbouring surfaces get the same value.

Interactables: `PlazaWellHead`, `Shopfront`, `Shop_Sign`, `WellHead` take butter colour and a
`ToyRim` Highlight with a coral outline. The mine mouth, the seams and the Deep Well keep their
own rims; their accent colours already sit inside the palette.

Real counts, 18,517 village parts:

| | before | after |
| --- | --- | --- |
| Slate | 3260 | 0 |
| Rock | 654 | 18 |
| SmoothPlastic | 1788 | 12041 |
| Grass | 4426 | 4544 |
| parts changed | — | 15395 |
| top colour | `115,157,95` x554 | cream `250,244,230` |

Frames in `captures/pass43`: `before-1-street` / `after-1-street` (camera `4240,9,842` to
`4120,2,742`), `before-2-mouth` / `after-2-mouth` (`4360,10,828` to `4360,-4,872`),
`before-3-vault` / `after-3-vault` (`4360,-110,1104` to `4360,-114,1166`), all at ClockTime
15.5, and `dusk-street-2` at ClockTime 17.9 with the 54 window lights on.

Tier 3 is inside `VillageCavern`, so the palette does not touch it; its frame looks the same on
purpose. The vault floor still carries a magenta slab from its own accent light.

## PULL x10

`DeepWell.pullMany` charges 450 once and calls `rollOnce` ten times: same rates, same pity, same
duplicate refund of 25. The client sends `InvokeServer(10)` and draws a ten-row summary card with
the best rank and the pity after. Syntax clean, **not played end to end**: 450 Gem Dust is 45
seams and one session can reach only 33 (330). To prove it, lower the cost, raise the dust per
seam, or play two sittings.

## Pass 42 state

| item | numbers |
| --- | --- |
| portal | (4240, 0, 800), ring 14.4 across, beam 80 tall, sign `DEEP WELL`, 4 rune stones |
| girls | Mica at (4231, 0, 807), Riya at (4249, 0, 807), 22 and 21 parts |
| window lights | 54 PointLights, range 11, brightness 0.55, inside existing `Window light` panes |
| tier 1 | fill amber 255,186,112 at 1.15, seam glow 0.75, seams now (150,225,200) |
| tier 2 | fill blue-white 186,212,255 at 0.95, seam glow 0.9, seams now (110,200,255) |
| pull 1 | rank A, NEW, MICA, dust 50 → 0, pity A 0/40, S 1/200 |
| pull 2 | rank C, DUPLICATE +25, MICA, dust 55 → 30, collection miner:2 |
| pull 3 | rank C, DUPLICATE +25, MICA, dust 74 → 49, collection miner:3 |
| pull 4 | rank S, NEW, RIYA, dust 93 → 43, pity 0/40 and 0/200 |
| dust per seam | 10 (11 if the Miner is owned), granted on the server when `Spent` flips |

## How the Deep Well is built

`ServerScriptService/BetaServer/DeepWell` owns everything that matters: the portal, the Gem Dust
ledger, the roll, the pity counters and the collection. `StarterPlayerScripts/BetaClient/DeepWellClient`
only draws: the Gem Dust chip, the banner screen, the reveal card and the collection line.

- Rates: C 60, B 28, A 9, S 2.5, SS 0.5. Cost 50 Gem Dust per pull.
- Pity: 40 pulls forces A or better, 200 forces S or better. Both counters are saved.
- Duplicate: the girl is already owned, so the card says DUPLICATE and 25 Gem Dust comes back.
- The pull is a `RemoteFunction`; the server rolls, the client draws. There is no client roll.
- Gem Dust comes from mining only. `VillageCavern` connects a second listener to every cavern
  seam prompt: when `Spent` flips to true it calls `DeepWell.addDust`, once per break.
- Girl rigs: blocky parts, clothes on the body, no skin, faces drawn with a SurfaceGui. Idle
  breathing, walk and cheer run on a Heartbeat loop; they turn to face the nearest player in 34.

## Not proven

- **Rejoin persistence.** `DataStoreService` answers `StudioAccessToApisNotAllowed` in this
  Studio (both their `HiddenGemsBeta` store and ours are refused), so the profile lives in memory
  for the session only. The DataStore code path is written and guarded, but it has not run.
  Fix: Game Settings → Security → "Enable Studio Access to API Services", or test on a
  published test place.
- The x10 button is greyed on purpose and says COMING SOON.
- The portal at night is readable at about 40 studs, not yet measured at 100.

## Pass 41 state

- Drift: `Promenade_Bedrock`, `PromenadeOuter_Bedrock` and the `Wellmouth cliff` parts are solid
  from y 10 down to −420 over z 862–1078. They go into collision group `CavernSolid`, which does
  not collide with the player. Nothing in the village moved, resized, deleted or re-coloured.
- Tiers are 30 wide (timber, dark), the vault 36. The character holds still at 60 frames in all
  three tiers.
