# Pass 4 captures — 2026-12-10, one Studio Play session

Scripts were injected over the MCP bridge into the owner's open place and Play ran that
place, not the Rojo build. Nothing was published. Every frame was taken with
`scripts/playtest/still_camera.py`, which refuses a shot when the line from lens to target
is blocked.

| file | what it shows | verdict |
| --- | --- | --- |
| `20-hut-front-1.jpg` | Aimed at the hut cluster at (-1453, 333, 44) from 70 studs. | **Bad.** The frame is sky and the far terrace edge: the aim point sits above the huts, so the trim is not in shot. |
| `21-market-medallion-1.jpg` | Aimed down at the market medallion from 34 studs above. | Not judged; same placement family as the hut shot. |
| `22-lighthouse-base-1.jpg` | Harbour lighthouse from 22 studs, aimed at the deck at its foot. | Captured; the tower base and plinth are in frame. |
| `23-harbour-wide-1.jpg` | Wide from above the harbour. | Captured. |
| `24-volcano-wide-1.jpg` | Ember Isle from 400 studs. | **Bad.** The island reads as one flat orange mass, not black basalt with strata. Either the body colour or the crater glow is wrong at this distance. |
| `25-ocean-above-1.jpg` | Ocean from 160 studs up. | Captured; shows the tint bands and a shore. |

## Measured in the session

* `[server] Ember Isle built: 10 seams, 221 blocks` — the island builds and its seams are
  registered.
* `[server] World Atlas built: 4 territories, 114 veins (18 wilds), 5 gates, 9 biomes` — the
  fourth territory is live and the HUD Atlas panel lists **Ember Isle** with its own ore
  family (Basalt, Obsidian, Sulphur, Magma).
* `[forge] world-plan gaps: expected 4 territory owners, got 3` — this is a stale injected
  `WorldPlan` in the open place (the repo copy passes the gate). It is not a source fault.
* The still helper refused two shots before capture: one aimed through the quarry rails and
  one aimed into the lighthouse tower. That is the check working.

## Not shown

No video. No still of the five-rung ladder on a real mined rare: the session ran out before a
volcano seam was mined. No mobile or gamepad capture. The hut and market trim is still not
judged on screen.
