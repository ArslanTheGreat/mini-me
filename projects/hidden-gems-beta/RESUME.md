# Resume — Hidden Gems mine on the BETA place

Place: universe 10783977372, place 102583151469622. Every pass prints `game.GameId` (must be
10783977372) and the Workspace BasePart count.

## Pass 43 state — the toy look pass

Rule change for this pass only: Material and Color of village parts may change. Nothing is
moved, resized or deleted, and their arena is untouched.

`BetaServer/ToyPalette` runs last in `VillageCavern.start()` and remaps every village part by
role. It skips `VillageCavern`, `DeepWellPortal`, `DeepWellGirls`, `BETA_Nodes` and characters.

| role | colour | material |
| --- | --- | --- |
| ground, grass, fern, crop | leaf `138,206,120` / `112,184,96` | Grass, Ground becomes LeafyGrass |
| paving, street, path, floor | cream `250,244,230` / slate `190,200,212` | SmoothPlastic |
| walls, stone, slate, rock | cream / slate pair | SmoothPlastic |
| roof, gable, awning | coral `242,126,110` / `214,98,86` | SmoothPlastic |
| wood, post, beam, door, fence | honey `228,178,106` / `194,142,80` | SmoothPlastic |
| metal, chain, lamp | sky `112,172,220` / slate | SmoothPlastic |
| window, glass | sky `148,208,246` | Glass |
| neon | butter `252,214,118` / `232,186,88` | Neon |
| water, pond, falls | turquoise `78,224,230` / `52,190,205` | Water |

Value steps: the two tones of each pair are picked on a 9-stud grid
(`floor(x/9)+floor(z/9)+floor(y/9)`), so no two neighbouring surfaces get the same value.

Interactables: `PlazaWellHead`, anything named Shop, Bank, WellHead, AuctionHall get butter
colour and a `ToyRim` Highlight with a coral outline. The mine mouth, seams and the Deep Well
already carry their own rims; their accent colours now sit inside the palette.

Before counts (18,517 village parts): top colours `115,157,95` x554, `85,60,44` x538,
`108,88,75` x536; materials Slate 3260, Grass 4426, Wood 2893, SmoothPlastic 1788, Rock 654.

**Bug found and fixed:** `apply` was a local, so the call from `VillageCavern` failed inside a
pcall and the palette never ran. `ToyPalette.apply = apply` is exported now and every file passes
the syntax check, but **the palette has not run in Studio since the fix**: the MCP bridge dropped
(Cloudflare 1033) during the rebuild, so the after frames in `captures/pass43` are marked `stale-`
and do not show the toy palette. Next action: rebuild, take the three after frames at the same
cameras (street `4240,9,842` -> `4120,2,742`, mouth `4360,10,828` -> `4360,-4,872`, vault
`4360,-110,1104` -> `4360,-114,1166`, ClockTime 15.5) plus the dusk street at 19.6.

## PULL x10

`DeepWell.pullMany` charges 450 once and calls `rollOnce` ten times: same rates, same pity,
same duplicate refund of 25. The client sends `InvokeServer(10)` and draws a ten-row summary
card with the best rank and the pity after. It is built and syntax-clean; it has not been played,
because 450 Gem Dust needs more seams than one session can break (33 reachable seams = 330).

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
