# Pass 2 captures — 2026-12-10, Studio Play through the MCP bridge

Studio had the owner's place open, not the Rojo build, so the changed scripts were
injected over the bridge (`ServerScriptService.Server.CrownIsle`, `Archipelago`,
`FloorDress`, `ReplicatedStorage.Shared.ArchipelagoLayout`) before Play started.
Nothing was published. Place version stays 257 / build 60.

| file | what it shows | honest caveat |
| --- | --- | --- |
| `01-bridge-clear-1.jpg` | Crown Isle lawn at the east rim after the ring-band fix. | The bridge deck is behind the camera, so this frame only shows that the island edge is intact. |
| `02-bridge-deck-1.jpg` | The deck at X ≈ -701 walking west into the Crown wall gateway. The wall runs to both sides of the deck and the walkway between them is open and clear. | The translucent colour panel over the player is a billboard label drawing in front of the camera. |
| `03-market-1.jpg` | First attempt at a market shot from the lawn. | Camera ended up inside a sky-ray panel; not usable as evidence. |
| `04-island-ground-1.jpg` | Inside the Verdant Wilds biome content mounted on the meadow island (quarry-style stone walls, rails, gem crystals). | This is the mounted biome scene, not open lawn, so the tone patches are not the subject here. |
| `05-crown-market-1.jpg` | Fixed-camera aerial of the market shelf. | The camera sat inside the crater cloud sheet: the frame is washed out and no trim detail can be judged. |
| `06-crown-terraces-1.jpg` | Fixed-camera view from the crown lawn toward the terraces. | Same cloud-sheet wash: not usable as evidence. |
| `07-vein-approach-1.jpg` | Player 6 studs from a real quarry Quartz vein, pickaxe in hand. | None. |
| `08-reveal-burst-1.jpg` | First real mined vein, taken 0.5 s after the break: banner "Quartz vein shattered! +1664 gems · Mica", HUD 287.2K, gems attribute 287231. | The full-screen ladder did not open: Quartz is common, so the roll correctly routes to the banner. The left half of the frame is a wall the player stood against. |
| `09-reveal-ladder-1.jpg` | Same vein 1.2 s later, banner gone. | No ladder, same reason. Named "ladder" only to keep the sequence order; it does not show the ladder. |
| `10-reveal-0/1/2-1.jpg` | Attempt at the deep Twilight Aquamarine vein in Cinder Descent. | The character ran out of oxygen ("Oxygen empty — surface or find an air-dome") and respawned at the quarry, so these frames show the hub, not a reveal. |

## What the run measured

* Real mined vein #1: `HitsRemaining` 4 → 3 → 2 → 1 → 4, banner `Quartz vein shattered! +1664 gems`, gems 283903 → 285567.
* Real mined vein #2: same vein class, gems 285567 → 287231 (+1664).
* Bridge walk: placed at X = -780 on the deck, `Humanoid:MoveTo(-900, 330, 0)`, ended at X = -898.7 with no wall or rim-skirt part within 14 studs of the deck (`math.abs(z) < 14`, `-860 < x < -760` returned 0 parts).
* World rebuild: `Crown Isle built: 8 seams, 2183 blocks` (2001 before this pass), no build error.

## What is not shown

No video. The bridge exposes `screen_capture` only, with no `video_capture` handler in this
session, so the run is a still sequence, not a clip. No mobile or low-end device view exists.
The five-rung ladder on a real mined vein is still unproven.
