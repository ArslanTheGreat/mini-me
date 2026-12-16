# LANDING-PLAY-PROOF - one Play pass for the Landing wiring

Runbook for commit **`accdea6`** (`Landing.start(player)` on the server from `VillageCavern.start`,
`Landing.client(player)` on the client from `BetaClientLink`). Follow `docs/PLAY-PROOF-PROTOCOL.md`:
one Studio owner, one Studio call at a time, **one Play pass**, **five frames** for the one clip,
and the proof in `captures/landing-wire/`. Numbers come from `docs/LANDING.md` and
`projects/hidden-gems-beta/src/shared/Landing.luau`. No game code changes.

The Landing module has rules only: no landing pose, puff model or HUD overlay is wired in this build.
Small and medium tiers change no health and show no effect. The flash is read as player attributes,
not as a drawn bar. Fall damage, death, respawn and `profile.deaths` are the live server effects.

## 1. Before the one Play pass

1. Confirm one chat owns Studio. Check the boards and chat. No other chat uses Studio during this pass.
2. Open the BETA place (`102583151469622`) in Studio. Confirm the client output has
   `[ClientLink] landing flash started` and no `[Landing] start failed ...` warning.
3. Confirm save is live, because `Save.save` must write `profile.deaths`:
   read `ReplicatedStorage.BetaClient.SaveMode` = **`datastore`** and `SaveState` = **`ready`** in Play.
   Any other value means the save row cannot pass; record the value and the warning output.
4. Stand in the open spawn plaza near `(4000, 3, 812)`, clear of roofs. For each drop below, lift
   the character straight up by the height over the same XZ with `char:PivotTo(CFrame.new(x, groundY + H, z))`
   and `root.AssemblyLinearVelocity = Vector3.zero`, then let gravity land it. Use a downward ray
   from the character to find `groundY`; never guess it.
5. Start **one** screen recording named `landing-wire`. Stop it after the respawn frame.
6. Read the starting values on the server before the first drop:
   `Humanoid.Health` = **100**; player `HG_Deaths` = **D**;
   `require(game:GetService("ServerScriptService"):WaitForChild("BetaServer"):WaitForChild("Save")).profile(player).deaths` = **D**
   (absent means **0**); `HG_Damage` absent or **0**; `HG_SaveState` = **`ready`**.

## 2. Drop heights, speeds and expected values

Gravity is **196.2**; impact speed is `sqrt(2 * 196.2 * H)` in studs/s.

| drop | height H | impact speed | tier | damage | health before -> after | `HG_Damage` | flash `HG_HealthFlash` | frame |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| small | **4 studs** | **39.6** studs/s | `small` | **0** | 100 -> 100 | absent / unchanged | unchanged (none) | `f01-small-start.jpg`, `f02-small-landed.jpg` |
| medium | **12 studs** | **68.6** studs/s | `medium` | **0** | 100 -> 100 | absent / unchanged | unchanged (none) | `f03-medium-landed.jpg` |
| heavy | **24 studs** | **97.1** studs/s | `heavy` | **10.0** (5 + (97.1 - 87) * 0.5) | 100 -> **90.0** | **10.0** | **0.35** (10 / 40 = 0.25, clamped up to 0.35) | `f04-heavy-hit.jpg` |
| cap | **110 studs** | **207.8** studs/s | `heavy` | **60** (solid cap; uncapped would be 65.4) | 90.0 -> **30.0** | **60** | **1.0** (60 / 40 clamped to 1) | none |
| death | **110 studs** | **207.8** studs/s | `heavy` | **60** (health clamps to 0) | 30.0 -> **0** | **60** | **0.75** (30 / 40) | `f05-respawn.jpg` |

Tier boundary numbers for reference: **50** studs/s is a **6.37-stud** fall (the small/medium line);
**87** studs/s is a **19.28-stud** fall (the medium/heavy line). Below 87 studs/s damage is always **0**.
Above 87 it is `5 + (speed - 87) * 0.5`, capped at **60**. At the cap the bar holds 100, so one fall
from full health cannot kill; the test kills with two capped falls.

The heavy drop of 24 studs gives the module a clear margin over the 87 line. Frame sampling can move
the measured peak by about one frame; record the measured speed and the resulting `HG_Damage` and
health (expected within 0.5 of the row above). The tier must still be `heavy`.

## 3. Order inside the single Play pass

Run one drop at a time. Save the frame at each named moment. Keep the recording running; never restart
Play for another frame.

1. **Small (4 studs).** Lift over the same XZ and let the character fall. Capture `f01-small-start.jpg`
   at the start of the fall and `f02-small-landed.jpg` at ground contact. Expected: no health change,
   `HG_Damage` absent/unchanged, no flash attributes. Read the pure rule `Landing.classify(measuredSpeed)`
   (server, read-only) = **`small`** and record the measured speed.
2. **Medium (12 studs).** Same lift and fall. Capture `f03-medium-landed.jpg` at ground contact.
   Expected: no health change, `HG_Damage` absent/unchanged, no flash attributes.
   `Landing.classify(measuredSpeed)` = **`medium`**.
3. **Heavy (24 studs).** Same lift and fall. Capture `f04-heavy-hit.jpg` at ground contact. Expected:
   `Landing.classify(measuredSpeed)` = **`heavy`**; `Humanoid.Health` drops about 100 -> 90.0;
   `HG_Damage` about **10.0**; on the client read LocalPlayer `HG_HealthFlash` = **0.35**,
   `HG_HealthFlashTime` = **0.45**, `HG_HealthFlashAt` = the client `os.clock()` of that health drop
   (a number close to the impact time, greater than its previous value or previously unset).
   No death yet.
4. **Cap (110 studs).** Lift and fall again. No frame needed. Expected: `HG_Damage` = **60**;
   `Humanoid.Health` about 90.0 -> **30.0**; client `HG_HealthFlash` = **1.0**,
   `HG_HealthFlashTime` = **0.45**, `HG_HealthFlashAt` updated at the drop.
5. **Death and respawn (110 studs).** Lift and fall once more. Expected:
   - Server output prints `[Landing] <name> died, death <D+1>, respawn in 4.0 s`.
   - `Humanoid.Health` reaches **0**; client `HG_HealthFlash` = **0.75**, `HG_HealthFlashTime` = **0.45**.
   - Player attribute `HG_Deaths` = **D+1**; `Save.profile(player).deaths` = **D+1**.
   - `Save.save(player)` succeeds in the landing death path: `HG_SaveState` = **`ready`** and server output
     has `[Save] wrote profile for <name> ...`. (`Save.summary` does not print `deaths`, so read the
     `deaths` field on the profile directly; also record the save line.)
   - Dead character `HG_RespawnAt` = the server `os.clock()` at death + **4.0**.
   - At **4.0 s** after death, read the dead character `HG_Burst` = **1**. Capture `f05-respawn.jpg`
     at the respawn moment. Record the time when `player.Character` becomes a new character and
     compare it to **4.0 s**; also record `Players.RespawnTime`. Expected new character at **4.0 s**.
     On the new character, read `Humanoid.Health` = **100** and `HG_Deaths` still **D+1**.

## 4. What to read and where

| where | instance / source | attribute or value | expected |
| --- | --- | --- | --- |
| Server | player | `HG_Damage` | absent/0 for small and medium; `~10.0` after heavy; `60` after cap and death |
| Server | player | `HG_Deaths` | `D` before, `D + 1` after death |
| Server | player | `HG_SaveState` | `ready`; `SaveMode` = `datastore` |
| Server | character `Humanoid` | `Health` | `100` after small/medium; `~90.0` after heavy; `~30.0` after cap; `0` after death; `100` on respawn |
| Server | dead character | `HG_RespawnAt` | server `os.clock()` at death + `4.0` |
| Server | dead character | `HG_Burst` | `1` at 4.0 s after death |
| Server | `Save.profile(player)` | `deaths` | `D + 1` after death, through `Save.save(player)` |
| Client | `Players.LocalPlayer` | `HG_HealthFlash` | `0.35` heavy, `1.0` cap, `0.75` death; unchanged on small/medium |
| Client | `Players.LocalPlayer` | `HG_HealthFlashAt` | client `os.clock()` at the drop; updates on each drop |
| Client | `Players.LocalPlayer` | `HG_HealthFlashTime` | `0.45` on each drop, unchanged on small/medium |
| Client output | Boot | `[ClientLink] landing flash started` | present, no `HG_LandingErr` / `[Landing] start failed` |
| Server output | death and save | `[Landing] ... died ... respawn in 4.0 s`, `[Save] wrote profile for ...` | both present after death |

`HG_Damage`, `HG_Deaths`, `HG_SaveState` and the character attributes are server attributes; read
them with a server `execute_luau` call. The `HG_HealthFlash*` attributes are set by `Landing.client`
on the local player; read them with a client `execute_luau` call.

## 5. Proof folder and frames

Write the proof in `captures/landing-wire/`:

```text
captures/landing-wire/
  proof.md
  proof.json
  f01-small-start.jpg
  f02-small-landed.jpg
  f03-medium-landed.jpg
  f04-heavy-hit.jpg
  f05-respawn.jpg
```

- Clip name: **`landing-wire`**. Use exactly these five frame names.
- `proof.md` is short: commit **`accdea6`**, place version or build version, change tested, Play pass
  count **1**, clip name, the five frame names, the readings table above with the measured values,
  what was seen, what was not seen, and the result.
- `proof.json` follows `docs/PLAY-PROOF-PROTOCOL.md`: `proof` = `landing-wire`, `commit` = `accdea6`,
  `date_utc`, `change`, `clip` = `landing-wire`, `frames`, `saw`, `did_not_see`, `play_passes` = 1,
  `studio_calls`, `timeouts` = 0, `result` = `pass`, plus the measured drop readings and
  `deaths_before` / `deaths_after`.
- State honestly what the frames do **not** show: small and medium have no pose, puff or overlay;
  the health flash is attributes only, not a drawn bar; a frame shows the character and landing,
  and the numbers come from the attributes and output.
- If a check fails, record the measured value and set `result` = `fail`; open the next build-chat fix.
  Do not rerun Studio to hunt for better frames in this proof.
- If Studio times out twice, stop, write `blocked` with
  `blocked_reason` = `Studio not answering`, and post that on the board. Do not retry.
