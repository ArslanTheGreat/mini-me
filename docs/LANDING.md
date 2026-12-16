# Landing tiers, fall damage and the health flash (pass 164)

The last offline item on the owner's list. Rules only: no pose, no puff model, no overlay.

Module: `src/shared/Landing.luau`. Tests: `scripts/test/test_landing.py`.

## Where the numbers come from

An R15 with JumpPower 50 leaves the ground at 50 and lands at about **50** studs/s, so a normal jump is the top of
the small tier. The gravity on this place is 196.2, so that jump reaches `50^2 / (2 * 196.2) = 6.4` studs.
**Three times that height**, 19.1 studs, is reached at `sqrt(2 * 196.2 * 19.1) = 86.6` studs/s: that is the **87**
heavy line. The thresholds are measured speeds, not guesses.

## The tiers

| tier | speed down | settle | crouch | puffs | camera dip |
| --- | --- | --- | --- | --- | --- |
| none | flag off | 0 | 0 | 0 | 0 |
| small | under **50** | **0.12** s | **0.0** | **0** | **0.0** |
| medium | **50** to **86** | **0.28** s | **1.2** | **1** | **0.0** |
| heavy | **87** and over | **0.55** s | **3.0** | **2** | **0.9** |

## Fall damage

| number | value |
| --- | --- |
| starts at | **87** studs/s (the heavy line) |
| damage at the line | **5** |
| per stud per second above the line | **0.5** |
| cap | **60** |
| below medium | **0** - no damage at all |
| the cap is reached at | **207** studs/s, about a **109** stud fall |

The cap of 60 is under the 100 a full bar holds, so **one fall can never kill a player at full health**. A 97 fall
takes 10, a 120 takes 21.5, and anything past 207 takes 60 and no more.

## The flash

One red pulse per **drop** in health. Nothing on a heal, nothing when health is unchanged, nothing at full health.

| number | value |
| --- | --- |
| fade time | **0.45** s |
| weakest pulse | **0.35** |
| strength | the drop over **40**, held between 0.35 and 1 |
| colour | **255, 60, 54** |

It touches the health bar's **colour** at the bottom left and nothing else: no overlay, no second bar, no full
screen tint, so it cannot fight the HUD that is already there.

## Death

| number | value |
| --- | --- |
| respawn after | **4.0** s |
| ground burst on respawn | **1** |
| counter field | **`profile.deaths`** |

The counter is a field on the profile the game already saves, beside `cores` and `wallet`. It goes through
`Save.save(player)` and the same DataStore key (`Config.save.keyPrefix .. player.UserId`) as everything else, so
there is **no second store**. `Save.luau` keeps unknown profile fields when it hydrates, which is what makes this
safe: the field rides with the rest of the profile.

## The three functions the studio chat calls

| what | function | side |
| --- | --- | --- |
| landing tiers and fall damage | `Landing.start(player)` | server: watches the humanoid, reads the fall speed, applies the damage, counts a death, sets `HG_Burst` on respawn |
| the health flash | `Landing.client(player)` | client: reads health changes and sets `HG_HealthFlash`, `HG_HealthFlashAt`, `HG_HealthFlashTime` for the HUD |
| one landing on its own | `Landing.landed(player, character, speedDown)` | server: returns `{ tier, effect, damage }`, for a caller that already has the speed |

The pure rules the caller can use without the place: `Landing.classify(speed)`, `Landing.effect(tier)`,
`Landing.damage(speed)`, `Landing.flash(before, after)`, `Landing.heightFor(speed)`.

## Ship off by default

**Nothing here should ship off in its own right** - the module has one flag, `Landing.CFG.on`, and it is on at
`true`. Two parts still want a look in Play before the owner shows them: the **camera dip of 0.9** on a heavy
landing (it can fight a camera script), and the **flash colour** if the HUD bar later gets its own damage state. If
either fights the existing HUD, set `Landing.CFG.cameraDip.heavy = 0` or the flash `time` to 0 rather than turning
the whole module off.

## Not done

**Wired in the BETA build side code, never run in the engine.** `VillageCavern.start()` calls
`Landing.start(player)` for every player already in the server and on each `Players.PlayerAdded`;
`BetaClientLink` calls `Landing.client(player)` for the local player on join. `scripts/test/test_landing_wire.py`
guards both calls and that they run per player. The tests mirror the pure rules in Python and read every number out
of the module, so the rules are tested; the Luau translation is covered only by source and wiring tests.

**Real Play proof is still owed:** the small, medium and heavy landing tiers, fall damage (none under 87 studs/s,
5 + 0.5 per stud/s above it, cap 60), the `HG_HealthFlash` / `HG_HealthFlashAt` / `HG_HealthFlashTime` attributes
on a health drop, the 4.0 s respawn and `profile.deaths` through `Save.save`. No Studio Play capture or frame
exists yet. `PickaxeIK`, `MovePose`, `FootIK`, `Parkour` and the place were not touched.
