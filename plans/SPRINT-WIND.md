# SPRINT-WIND - Master's sprint-burst air, in one pass

> **v666 replaced the numbers in this plan.** The saved build uses 32 streaks, speed 42-58, life 0.42-0.58 s, and a +4° FOV push that eases back. The 10 streaks, 24-32 speed and 0.42 s life below are the pre-v666 record; do not re-apply them.

Master's words: "maybe add like a sprint animation like idk liek wind rushing past u as u burst".

## What he sees
- On the rising edge of sprint only (false -> true in `PlayerMoves.press`), 32 thin wind streaks pass the two sides of the view with one whoosh (v666; the pre-v666 plan had 10). The last particle dies within 0.58 s, so the burst is gone under 0.6 s. Steady sprinting emits nothing; there is no loop.
- No camera read and no camera write. It uses only the character's root position and flat `Humanoid.MoveDirection`.

## Cheapest phone-safe way: two side emitters in the world
- **Cost and draw calls:** 1 invisible anchored host part (`Transparency = 1`, no collide/query/touch, no shadow), 2 `Attachment`s, 2 `ParticleEmitter`s and 1 `Sound`; 0 GUI objects. **Draw calls: 2** (one per emitter) only during the ~0.58 s burst; the part is invisible and the emitters are idle before and after. Made once and reused; no `Instance.new` on the press and no per-frame script loop.
- **Why not the other two:** a screen-space overlay (1 `ScreenGui` + 4-6 streak Frames/ImageLabels) is 4-6 draw calls plus per-frame GUI work, sits over the HUD and needs an uploaded streak image. Reusing the foot-dust emitter costs no new object, but `client/FootDust.luau` is build-chat only (not in this repo; save note: one pooled emitter at the feet for 2/s walk and 3/s sprint puffs and the landing cloud); it fires at the same sprint start, sits at the feet, one emitter cannot make two side lanes, and changing its colour/speed/life would break step and landing dust. World particles are moved by the engine and add no physics parts.

## Where it lives
- **Edge:** `client/PlayerMoves.luau` owns sprint today: `press(on)` (lines 46-50) sets `sprinting`, `HG_Sprint` and calls `apply` (WalkSpeed 18/26); Shift `InputBegan`/`InputEnded` (59-67) and the phone stick at 0.4 s (76-99) both call it. On `on and not sprinting` with `MoveDirection.Magnitude > 0.1`, call `SprintWind.start(hum)` after `apply`. No new input listener and no second trigger.
- **New file:** `client/SprintWind.luau` owns the host part, two attachments/emitters and one Sound. It reads `hum.RootPart.Position` and flat `hum.MoveDirection`; it never reads or writes `workspace.CurrentCamera`, `Camera.CFrame` or any camera property.

## Numbers
- **Streaks (v666):** 32 total, 16 per emitter; lanes at local X = +2.2 and -2.2 studs, Y = +0.6, starting 5 studs ahead along movement, 0.4 stud spread. The old pre-v666 plan had 10 total, 5 per emitter.
- **Speed and life (v666):** 42-58 studs/s backward (opposite travel; 71-87 studs/s closing at sprint 29); `Lifetime` 0.42-0.58 s; `Rate = 0`; `Orientation = VelocityParallel`, `Squash = -8`, default white sparkle texture; `Size` 0.12 -> 0.20 -> 0.04, `Transparency` 0 -> 0.7 -> 1. The old pre-v666 numbers were 24-32 and 0.32-0.42 s.
- **Colour:** pale blue-white `Color3.fromRGB(238, 248, 255)` (`#EEF8FF`), `LightEmission = 0.25`, `LightInfluence = 0`. It reads on the BETA town floor: dark Slate `#1A2030`, dark Concrete `#3E4448` and grass `#497E4D`/`#76C47E` (`docs/MATERIALS.md`).
- **Sound:** reuse the client-shipped whoosh `rbxasset://sounds/swordslash.wav` (already in `SoundAssets.luau` as `PickaxeSwing`/`SkyWind`), one-shot, `Volume = 0.25`, `PlaybackSpeed = 0.7`. No upload and no new asset id.

## What it must not break
- Walk 18 and sprint 26 stay (`Config.walkSpeed`/`sprintSpeed`; no `WalkSpeed` writer added).
- The burst Master approved stays: speed 29, burst 0.53 and the same start beat; wind adds no speed or lean change. **v666 adds the +4° FOV push**; the old "no FOV" line is pre-v666.
- Locked turn: no edit to `MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled`, the walk clip id or the `MovePose`/`MovePoseRunner` fingerprint lines; no clip loader added.
- HUD: no new `ScreenGui`, no `HG_Moves` button change, no change to HUD display order or panels.

## Proof
- One Play frame at the burst peak (~0.1 s after the press): streaks past both sides of the player, `HG_Sprint == true`, `HG_MoveWalkSpeed == 26`, `HG_Burst == 1`; print `HG_StreakCount` (32), max particle age (<= 0.58 s), active emitters (2), `HG_WindBursts` (1 after one press, still 1 after a 2 s hold) and the +4° FOV push.
- One frame at 0.6 s after the press: 0 live particles, steady sprint, no wind.
