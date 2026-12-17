# The gem girls' ultimates (pass 148)

One contract, one cinematic, four families wired. All numbers live in `src/shared/Ultimate.luau`.

## What exists

| file | job |
|---|---|
| `shared/Ultimate.luau` | the contract: charge, cap, the moment it fires, what each family does, the cooldown, the HUD text. No Roblox API, so it runs headless |
| `server/GirlUltimate.luau` | carries the contract out: reads the events, fires, touches seam attributes, sends the cinematic message |
| `server/UltimateBoot.luau` | a Script that starts the carrier, so the place needs no edit to `VillageCavern` |
| `client/UltimateCinema.luau` | ONE driver: 3.5 s, character in frame, any tap skips, death stops it, camera type put back |
| `client/UltimateBar.luau` | ONE bar: 296 x 44, BuilderSansBold 12 px, the family's colour; tap or V to fire |
| `client/VerdantRoots.luau` | Verdant only: 8 green root spokes, 3 bands and one light per target, max 20 parts, cleaned up on death, respawn or 5.0 s |

## Charge, and what pays it

Charge is earned in play and never sold. No shop row, no coin, no price path, and no Robux.

| source | what it is in the world | charge |
|---|---|---|
| cut | a seam model's `Spent` turns true | 12 |
| fight | a creature's `HG_Fled` rises | 8 |
| cap | - | 100 |
| cooldown | from a fire to the next charge counting | 45 s |

The first version read the rise in `Cards_bond_<id>`, because a cut and a fight both pay bond. Play showed the
limit: a girl whose bond is at max cannot fill the bar (Wrenna stopped at 68% after ten cuts). The source was
moved to the two world events, so a bond at max costs nothing.

A source is read only when a player is within 24 studs of the model that changed, so a cut pays the player who
made it and not everyone in the mine.

## The four families wired, and the two that wait

| family | girl | the final | what it does |
|---|---|---|---|
| Ember | Ines Marrow | Cinder Break | up to 3 seams inside 18 studs are left one swing from breaking (`MineStr` = `Hits`) |
| Tide | Wrenna Pike | Salt Sweep | the nearest seam's core pays one letter higher (`Grade` I..V) |
| Umbra | Sable Vane | Nightglass | seams inside 30 studs are shown for 20 s (`HG_Revealed`), nearest left one swing short |
| Verdant | - | Root Answer | up to 3 live critters inside 18 studs and ±6 vertical held 3.0 s, 15 damage at 0/1/2 s (45 total), then 40% slow for 2.0 s; 5.0 s total |
| Gale, Radiant | - | not wired yet | the bar shows its charge percent and nothing fires |

The seam families change only seam attributes. Verdant sets `HG_RootUntil` and `HG_RootSlowUntil` on locked critters and damages them through `MineLife.playerHit`. No server geometry is built, moved or destroyed.

## The cinematic

- **3.5 s** exactly; the move ends on the first frame past 3.5 s.
- The camera looks at the player's own character for the whole move, 13 studs in, 9 studs out, about 40 degrees of turn.
- `CameraType` is `Scriptable` for the move and then set back to the type the player had (`Custom`). Third person is kept; first person is never locked.
- Any input skips it. A death, a respawn or leaving stops it. A watchdog puts the camera back 0.3 s after the move should end.
- It makes no part, no image and no screen effect: it writes one CFrame a frame.

## Measured in Play, pass 148 (BETA v400)

```
Ember:  9 seam breaks -> charge 100, CINDER BREAK; fire -> 2 seams at MineStr = Hits 3
        HG_CinemaSeconds 3.50, end = done, frames 53, HG_CinemaMs 67, HG_CinemaCost 0.01 ms
Tide:   charge 100, SALT SWEEP; fire -> nearest core Grade 1 -> 2
        HG_CinemaSeconds 3.50, end = done, HG_CinemaCost 0.01 ms
Umbra:  charge 100, NIGHTGLASS; fire -> 3 seams with HG_Revealed set
        HG_CinemaSeconds 3.54, end = done, HG_CinemaCost 0.01 ms
bar:    296 x 44, Label TextSize 12; camera Custom before and after every fire
```

`HG_CinemaMs` is the whole frame (67 ms in this loaded Studio session, 17 ms in an earlier one), so it says
more about the emulator than the move. `HG_CinemaCost` is the move's own work: **0.01 ms a frame**.

## What is left

- **Unwired girls remain.** Two of six families (Gale, Radiant) have no final yet; their girls show the
  charge percent and nothing fires. The two wired-but-unnamed girls in each family work already, because the
  family decides the effect: this pass wired 3 girls by naming 3 cards, and 5 more girls share those families
  and would work the same way.
- The bar does not hide itself when the bag opens.
- A tap was not fired in Play, so skipping rests on the code and `test_ultimate`, not on a tap.
- The charge reads a cut only when the player stands within 24 studs of the seam that broke.

## Side effects of the proof, and how they were put back

Nine seam breaks were made by toggling `Spent` on the three nearest seams three times each, and then put back.
Four seams near the player were reset to `MineStr` 0, `Grade` I, `Spent` false, and `HG_Revealed` and
`HG_Ultimatum` were removed, so the mine reads as found.

## Update - 2026-12-17: all six families wired in repo source

Repo `src/shared/Ultimate.luau` now sets `wired = true` on all six families and exports `WIRED_FAMILIES = 6`, `TOTAL_FAMILIES = 6`. The text above is pass 148 history and its four-family table is not current.

| family | girl | the final | what it does (repo source) |
|---|---|---|---|
| Ember | Ines Marrow | Cinder Break | up to 3 seams inside 18 studs left one swing from breaking |
| Tide | Wrenna Pike | Salt Sweep | nearest core pays one letter higher |
| Umbra | Sable Vane | Nightglass | seams inside 30 studs shown for 20 s |
| Verdant | - | Root Answer | hold up to 3 critters, 3 ticks of 15 damage, 40% slow 2.0 s, 5.0 s total |
| Gale | - | Long Wind | 6.0 s of sprint wind and 1 extra air jump |
| Radiant | - | Dawn Hold | 8.0 s warm ring: next core pays 1 grade higher, next fall caught |

Charge and UI stay: cut 12, fight 8, cap 100, cooldown 45 s, cinematic 3.5 s, bar 296 x 44 at 12 px. `scripts/test/test_ultimate.py` checks all six families wired, `WIRED_FAMILIES == 6`, the Gale 6.0 s / 1 jump values, and the server boot. Not verified here: no real Studio Play proof for the Gale or Radiant finals.

