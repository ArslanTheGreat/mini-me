# Resume — Hidden Gems mine on the BETA place

Place: universe 10783977372, place 102583151469622. Every pass prints `game.GameId` (must be
10783977372) and the Workspace BasePart count.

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
