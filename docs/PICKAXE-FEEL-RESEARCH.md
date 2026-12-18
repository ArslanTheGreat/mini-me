# Pickaxe feel research (v794 baseline, 17 Dec 2026)

Owner: pickaxe lane (Buffy). Read on 17 Dec 2026 for pickaxe feel pass 1 on the restored
v794 baseline (repo commit `cdca180f`, docs `7ee64fc4`). This note records public sources
and the numbers used by pass 1. Closed-source games (The Forge, Mining Simulator, Treasure
Quest) publish no VFX timings; their public pages confirm the mining loop and controls only,
so every number below comes from Roblox docs, DevForum threads and open Roblox VFX/game-feel
guides, not from those titles.

## Master's ask

- The pickaxe rests on the shoulder when idle, walking, running or just moving around. It
  comes off the shoulder when hitting something.
- More animation on hit: sparks, impact frames, and a visible slash that lingers about a
  second.
- Keep the locked pickaxe rules: R6 only, joint `C0` only, never `Right Shoulder.Transform`,
  no R15, one hit per click, three-swing pattern (down, left diagonal, right diagonal), bare
  hand does nothing, contact frame 7 at 30 fps (`7/30 = 0.2333 s`), 20 frames (0.667 s).

## 1. Swing timing and hit feel

- A Roblox game-feel knowledge base gives the 60 fps frame budget: anticipation 60-100 ms
  (light) to 250-400 ms (heavy); hitstop 2-3 frames (35-50 ms light), 4-5 frames (70-85 ms
  medium), 6-8 frames (100-130 ms heavy); flash 50/80/120 ms; popup life 0.5/0.7/1.0 s. It
  also gives the structure: wind-up 80-200 ms, impact frame with hitstop + white flash +
  shake + particle burst, follow-through 300-800 ms.
  <https://github.com/AntB08/Roblox/blob/claude/roblox-knowledge-base/knowledge/05-game-feel-vfx-audio-animation.md>
- A second Roblox game-feel reference gives hitstop tiers: light 0.04-0.06 s, heavy/crit
  0.08-0.12 s, parry 0.12-0.16 s, and warns that hitstop outside 60-150 ms reads as lag.
  It says to fire one impact per landed hit, not per body part.
  <https://github.com/SyphoDev-yt/roblox-ai-skills/blob/main/skills/roblox-code/references/snippets/FeelConfig.luau>
  <https://raw.githubusercontent.com/ishsharm0/roblox-gamesmith/main/references/game-feel.md>
- Roblox has no global time scale. The community hitstop pattern is `AnimationTrack:AdjustSpeed`
  on the attacker and victim, saving each track speed once and capping chained freezes at
  0.2 s. Hitstop is presentational; server damage is never delayed.
  <https://github.com/SyphoDev-yt/roblox-ai-skills/blob/main/skills/roblox-code/references/snippets/Juice.client.luau>
  <http://roclicks.gg/resources/animation/hit-feel>
- For our 20-frame, 30 fps swing the contact is frame 7 at 0.2333 s and the follow-through
  starts at frame 12 at 0.4000 s (`PickaxeClip`). A full 0.06-0.12 s hitstop would eat most
  of the follow-through, so pass 1 keeps the locked 20-frame clip untouched and uses a
  short impact frame (about 0.06 s) plus a spark burst and a slash; no freeze of the swing.

## 2. Impact frames and screen flash

- Community values for impact frames: a black frame (ColorCorrection Contrast 2-3,
  Saturation -1) and a white frame (Brightness 1, Saturation -1), 1-3 frames long, about
  0.15 s apart; "use them on big moments only - on every hit they become noise".
  <http://roclicks.gg/resources/animation/hit-feel>
- A concrete module signature: `ScreenFlash.impactFrame(0.05)` and a short color/brightness
  impact (`duration = 0.18, contrast = 0.2, bloom = 1.2, blur = 6`) gated to critical hits.
  Flash lifetime is 0.03-0.15 s; accessibility cap 3 flashes per second (WCAG 2.3.1).
  <https://raw.githubusercontent.com/Willikk/Roblox/main/skills/roblox-mesh-vfx/src/shared/VFX/Effects/ImpactBurst.luau>
  <https://github.com/SyphoDev-yt/roblox-ai-skills/blob/main/skills/roblox-code/references/snippets/FeelConfig.luau>
- Pass 1 maps this to a brief warm impact flash on the local screen at hit (a full-screen
  frame plus a short `ColorCorrectionEffect` boost), 0.06 s long, restored to the original
  values, capped to 3 per second, and gated by `PickaxeJuice.CONFIG.impactFrames`.

## 3. Camera shake

- Trauma model (Squirrel Eiserloh, GDC 2016, "Juicing Your Cameras With Math"): trauma in
  0..1, linear decay about 1/s, shake = trauma^2 or ^3, smooth `math.noise` offsets, not
  per-frame `math.random`. Typical values: jab 0.08-0.12, heavy hit 0.25-0.35, ground slam
  0.4-0.6.
  <https://raw.githubusercontent.com/Willikk/Roblox/main/skills/roblox-mesh-vfx/references/hitstop_and_camera.md>
- Mining feedback on Roblox asks for weaker shake than combat: "the camera shake is really
  strong on mining... nerf it a bit, because it is a bit annoying to readjust the camera
  angle". Existing Hidden Gems shake stays opt-in through `/shake` (`HG_CamShake`), so pass 1
  does not add automatic camera shake.
  <https://devforum.roblox.com/t/feedback-bug-test-for-caverns-before-release/4744773>

## 4. Sparks and slash arcs (no uploaded assets)

- Spark recipe guidance: about 20 sparks per hit is plenty; `Emit` 16, Lifetime 0.25-0.45 s,
  Speed 25-40, Drag 6, `Orientation = VelocityParallel`, `LightEmission = 1`, `ZOffset` 1.
  One-shot emitters: `Enabled = false`, `Rate = 0`, then `Emitter:Emit(n)`. Engine cap is
  400 particles/s per emitter on desktop and 100/s on mobile.
  <https://github.com/Willikk/Roblox/blob/main/skills/roblox-mesh-vfx/references/particles_beams_trails.md>
  <https://create.roblox.com/docs/effects/particle-emitters>
- Built-in textures exist (for example `rbxasset://textures/particles/fire_sparks_main.dds`
  and `sparkles_main.dds`), but an engine engineer on the DevForum warns `rbxasset://` paths
  are hard-coded in C++ with no promise to keep working; a 2020 thread shows a built-in
  texture removed without warning. Pass 1 therefore uses pooled anchored Neon parts and no
  texture path or upload.
  <https://raw.githubusercontent.com/Frxctured/roblox-vfxmith/main/kit/TEXTURES.md>
  <https://devforum.roblox.com/t/the-smoke-texture-i-was-using-is-gone/45917>
  <https://create.roblox.com/docs/reference/engine/classes/Beam>
- Slash arc with no mesh: sweep a Trail through an arc, or use a Beam whose `CurveSize0` and
  `CurveSize1` bend the ribbon; `FaceCamera = true` keeps a ribbon readable from any angle.
  Trail settings for a sword swing: Lifetime 0.15-0.3 s, taper 1 to 0, `MaxLength` capped,
  `Clear()` after a teleport, Enabled only during the swing. Pass 1 avoids a Trail/Beam on
  the tool (locked rule: no trail or aura on the pickaxe) and instead shows a temporary
  pooled arc of anchored parts at the hit point, camera-facing, fading over 1.0 s.
  <http://roclicks.gg/resources/vfx/beams-trails-projectiles>
  <https://github.com/AntB08/Roblox/blob/claude/roblox-knowledge-base/knowledge/05-game-feel-vfx-audio-animation.md>
- How long slash VFX usually lingers: flashes and impact frames 0.03-0.15 s; crescents and
  slashes 0.15-0.4 s; explosion bodies 0.35-1.2 s; rings and debris 0.4-1.4 s. Master asked
  for a visible slash that lingers about a second, so pass 1 sets the slash lifetime to
  1.0 s (longer than the usual 0.15-0.4 s crescent) and fades it over that full second.
  <http://roclicks.gg/resources/animation/hit-feel>
- Mining-specific flipbook packs ("Ore Mining Hit" 0.9 s loop; "Pickaxe Mining Hit" 0.7 s
  loop, 6 emitters, 21 frames at 30 fps) describe the layer stack as impact star + flash +
  ring, hot sparks that bounce, rock chunks and a dust puff. Our existing chips and rare
  banner stay; pass 1 adds hot sparks and the slash arc.
  <https://particlefx.studio/effects/ore-mining-hit>
  <https://particlefx.studio/effects/pickaxe-mining-hit>

## 5. Shoulder carry pose and procedural R6

- Public Roblox tutorials animate a tool by replacing the automatic `RightGrip` weld with a
  `Motor6D` from the arm to the Handle. That is already what Hidden Gems does (`Pickaxe.grip`
  builds `HGGrip` on `Right Arm` to `Handle`).
  <https://devforum.roblox.com/t/how-to-animate-your-tool-using-motor6d-fully-customizeable-idle-unsheathing-multiple-attacks-inspect-animations-and-sound-effects/3026706>
- Procedural R6 notes: the Animator writes `Transform`; PreSimulation runs after the Animator;
  R15 shoulders can use `AnimationConstraint`, and code written for `Motor6D` skips them
  without an error. Hidden Gems is R6 only and the locked rule is joint `C0` only, never
  `Right Shoulder.Transform`. Pass 1 therefore moves only the existing tool grip joint
  `HGGrip.C0` (a Motor6D on the R6 `Right Arm`) between the rest grip and a shoulder sling;
  it never writes `Right Shoulder.Transform` and never adds parts or R15 joints.
  <http://roclicks.gg/resources/animation/procedural-r6-animation>
- Pickaxe animation critique threads ask for body weight in the swing (hips and torso) and a
  cleaner return; the locked clip already has the waist twist on `RootJoint`, so pass 1
  leaves the clip and shoulder keys untouched.
  <https://devforum.roblox.com/t/made-pickaxe-swinging-animations/1844345>
- Mining-game feedback threads ask for feedback on every hit (VFX and SFX): "There needs to
  be feedback to the player when mining something, like vfx and sfx" and "the SFX... need
  stronger impact and feedback". Pass 1 keeps the existing hit sound and number and adds
  sparks, impact frame and slash.
  <https://devforum.roblox.com/t/mining-system-feedback-and-suggestions/1758695>
  <https://devforum.roblox.com/t/game-feedback-mining-quest-pt-2/4562310>

## 6. Mobile performance budget

- Particle rate at most 100/s per emitter on mobile; roughly 300-500 live particles on
  screen; FX flashes `Shadows = false`; trails `MaxLength` set and disabled when not moving;
  dynamic lights mostly non-shadowed.
  <https://github.com/AntB08/Roblox/blob/claude/roblox-knowledge-base/knowledge/05-game-feel-vfx-audio-animation.md>
- Pass 1 keeps one pooled effects folder (`HG_Juice`): existing flash/chips/numbers plus a
  small spark pool (12 slim Neon parts), 2 slash arc slots (7 arc parts each) and one
  full-screen impact frame with one `ColorCorrectionEffect`. No per-hit `Instance.new`; all
  parts are anchored, CanCollide/CanQuery/CanTouch false, CastShadow false.

## 7. Mapping to pass 1 numbers

| Item | Value | Source |
| --- | --- | --- |
| Shoulder sling | Handle behind torso at (0.35, 0.75, 0.65), head up/back/right | new pose for this pass; mechanism from Motor6D tool tutorials |
| Carry blend | 0.2 s smoothstep, capped at one third of the blend per frame | inside the 0.2333 s contact window |
| Swing-off-shoulder gate | `HG_SwingFrameNow` or `HG_ComboPhase == "active"`, ended by `HG_SwingDone` | existing `PickaxeSwing` / `MineLifeClient` attributes |
| Slash lifetime | 1.0 s fade, 7-part arc, 2 pooled slots | Master asked "about a second"; usual crescent 0.15-0.4 s |
| Sparks | 12 pooled Neon parts, 0.38 s outward flight | spark recipe 16 / 0.25-0.45 s, scaled for mobile |
| Impact frame | 0.06 s full-screen flash + ColorCorrection boost, max 3/s | flash 0.03-0.15 s, WCAG 3/s cap |
| Camera shake | unchanged opt-in `/shake` only | mining feedback says keep shake subtle |
| No uploads | pooled parts only, no `rbxasset://` texture, no Trail/Beam on tool | built-in texture warning; locked no trail/aura rule |

## What was not verified

- No closed-source Roblox mining title (including The Forge) publishes its VFX numbers.
- The `rbxasset://` built-in texture paths are not used in pass 1 because their stability is
  not guaranteed.
- All pass 1 work is repo-side and `TEST ONLY`: 0 Studio Play frames. The feel of the carry
  blend, slash, sparks and impact frame still needs real Studio Play frames on TahaLaptop.

## 8. Pass 54 research update (18 Dec 2026)

Read for pickaxe feel pass 54. Master redirected the pickaxe passes from guard-only rounds to
feel and look work: the shoulder hold, the lingering slash on every swing, the impact animation
on seams and ore nodes, and continued research into The Forge and comparable Roblox games.

### The Forge: mining read and critical hits

- The Forge shows a mining weak spot while a node is being worked: a white glowing spot or
  shiny crack-like markings on the rock or crystal. Hitting that spot in time counts as a
  critical mining hit and does about 2x normal pickaxe damage; high-tier picks can add roughly
  1500-2000 extra damage on a critical. <https://allthings.how/how-critical-mining-works-in-the-forge>
- The Forge boulder health bar sheds layers as durability drops; chunk shape reveals what ore
  is inside around halfway, and small boulders break in one hit with a strong enough pickaxe.
  Boulders respawn about ten seconds after being destroyed. This supports readable hit
  feedback on every blow and a distinct read for ore nodes, not only seams.
  <https://vgtimes.com/guides/143254-the-forge-beginners-guide-top-tips-and-tricks-for-new-players.html>
- The Forge still publishes no exact swing frame numbers, hit VFX timing or sound values. The
  useful take-away for our R6 locked clip is the read: every landed hit should show a clear
  contact mark, and ore nodes should read a little richer than plain rock.

### Impact layer stack

- ParticleFX Studio's Pickaxe Mining Hit stack: star flash, hot sparks that arc and fall, rock
  chips knocked back to bounce, a puff of rock dust and a fresh crack. Ore Mining Hit adds a
  white impact star, flash and ring, hot sparks, rock chunks, gold nuggets that fly and bounce,
  and a dust puff. <https://particlefx.studio/effects/pickaxe-mining-hit>
  <https://particlefx.studio/effects/ore-mining-hit>
- Roblox hit-effect guidance: a hit effect has about a tenth of a second to read, should show
  where the weapon met the target, and should vary its rotation per hit so repeated hits do not
  look stamped. Put the hit sound with the effect so sound and visual read as one beat.
  <https://particlefx.studio/roblox/hit-effects>
- FlipFX impact frames break into flash (ColorCorrection or full-screen frame), silhouette,
  freeze, burst (star/shockwave at contact) and a short camera kick. Most read well under a
  quarter second; repeated hits need lighter versions so the eye does not tire.
  <https://flipfx.app/guides/roblox-impact-frames>
- Pass 54 adds a pooled 0.14 s two-bar Neon star and a 0.36 s four-block dust puff at contact.
  Repeated hits vary the star roll from the clock, and ore nodes get a warmer gold star at 1.2x
  size. The old 1.6-stud bloom flash stays off (`CONFIG.flash = false`); the short impact frame
  and centre bar stay as before.

### Slash layers and timing

- FlipFX slash anatomy lists the arc, a thin bright core line inside the arc, the trail, debris
  and the impact flash. The arc is the part players see first; the core is often a brighter
  layer. The slash should stay synced to the swing. <https://flipfx.app/guides/roblox-slash-vfx>
- Roblox game-feel guidance says trails should never run through the wind-up, and smear or
  glint accents belong on the fastest strike frames. Our locked rule keeps no Trail, aura or
  Attachment on the tool, so the slash stays a pooled arc in front of the player.
  <https://github.com/VuxSussy/Eclipse-Animator-MCP/blob/main/r6-guide/references/weight-and-feel.md>
- Pass 54 adds a brighter centre band (core glow 0.22) and a leading-edge glint (0.18) to the
  existing 7-part arc, and moves the swing-start slash a little to the swing side (0.28) for
  the left and right diagonals. The arc still lingers 1.0 s and fades out, and a swing still
  draws one slash only.

### Shoulder carry motion and layered sound

- R6 locomotion reference: a run bounces lowest just after foot contact and highest in flight;
  walk and run read better when the torso and limbs have small counter-motions; effects should
  meet the motion, not bury it. <https://github.com/VuxSussy/Eclipse-Animator-MCP/blob/main/r6-guide/references/weight-and-feel.md>
- Game-feel guide structure: anticipation, impact with flash and burst, follow-through; hit
  feedback should layer channels (visual, audio, camera/UI) and scale them by importance.
  <https://github.com/AntB08/Roblox/blob/claude/roblox-knowledge-base/knowledge/05-game-feel-vfx-audio-animation.md>
- Pass 54 adds five small shoulder-rest motions in `PickaxeCarry.feelPose`: idle rest roll
  (0.010 at 0.9 Hz), walk counter-sway (0.014), run stride bounce (0.020), air tuck roll
  (0.018) and landing settle roll (0.014). They add to the existing carry pose and never gate
  on movement state.
- Pass 54 layers the hit sound with a second pooled tick at +35 ms (volume x0.55, pitch x1.35)
  on the same sound id. No new audio asset is uploaded and no sound is added to the tool.

### Still unverified

- The Forge and comparable games still publish no exact animation frames or VFX timings.
- All pass 54 work is repo-side `TEST ONLY`: 0 Studio Play frames. The star size, dust density,
  shoulder-rest roll and layered sound need a real Studio Play check on TahaLaptop.

## 9. Pass 55 research update (18 Dec 2026)

Read for pickaxe feel pass 55, continuing the feel/look lane: shoulder rest motion in all five
locomotion states, the lingering slash, seam and ore impact, and more The Forge and Roblox
mining/game-feel detail.

### The Forge: how the critical weak spot appears

- Game8 describes Critical Mining as a quick-time minigame: weak points randomly appear after a
  hit on a rock or crystal, look like shiny cracks, and deal double pickaxe damage when hit.
  The weak point disappears if the player misses it or does not hit the rock for a few seconds,
  and the avatar must face it. <https://game8.co/games/The-Forge/archives/575147>
- Beebom gives the other look, a white glowing spot called the Critical Mining Hit Point. The
  spot changes each time the player smashes the rock and only appears once mining has started.
  On the Dragon Head Pickaxe a critical adds roughly 1500-2000 damage, about 2x base.
  <https://beebom.com/the-forge-critical-mining>
- Take-away for our R6 lane: the contact mark must be easy to find and must change or vary each
  hit, and ore nodes should read richer than plain rock. We already vary the impact star roll
  from the clock; pass 55 keeps that and adds an ore-warm shockwave ring.

### Impact layers: stagger cause and effect

- RoClicks' "Anatomy of an impact" timeline: flash 0-2.5R, lifetime 0.06-0.1 s; impact stars
  +0.03 s, lifetime 0.075-0.15 s; streaks and ring +0.05 s; ring grows to 2-3R over 0.2-0.4 s;
  dust/smoke follows at +0.05 s. It says intensity only goes down, and warns that layers fired at
  the same instant read as noise: stagger cause and effect. The cheapest strong trick it lists is
  a thin flat shockwave disc that grows from small to large in 0.2 s while its transparency goes
  from 0 to 1. <https://roclicks.gg/resources/vfx/impact-recipe>
- ParticleFX Studio's Ore Mining Hit lists a white impact star, flash and ring, hot sparks, rock
  chunks and gold nuggets, and a dust puff. Its sword slash page says to place the slash a few
  studs in front of the character (3 studs forward) and rotate it per combo hit so swings do not
  look identical. <https://particlefx.studio/effects/ore-mining-hit>
  <https://particlefx.studio/roblox/sword-slash-vfx>
- A DevForum hit-effect thread asks for faster, more exaggerated swings and impact particles;
  our locked clip and opt-in `/shake` stay as they are, and the extra weight goes into layers.
  <https://devforum.roblox.com/t/how-do-i-make-my-rpg-game-hit-effects-more-impactfull/4523869>
- Pass 55 adds one pooled flat Neon shockwave disc (`impactRing`, cylinder part facing the
  camera) that starts small and grows to `impactRingSize = 1.5` over `impactRingSeconds = 0.20`,
  after `impactRingDelay = 0.03` so the flash and star read first. Ore nodes scale the ring
  1.15x and mix it 0.25 toward gold. Dust puffs lift `dustLift = 0.08` higher so they read as a
  puff instead of a flat spill.
- Pass 55 adds a lower hit sound tail: a third pooled tick at +75 ms, volume x0.28 and pitch
  0.78, after the main tick and the +35 ms higher tick from pass 54. No new audio asset.

### Slash and shoulder rest refinements

- FlipFX and ParticleFX both make the arc's outer shape and its launch point matter: the arc
  reads first and should sit where the swing peaks. Pass 55 brightens the outer rim of the
  7-part arc (`slashRimGlow = 0.14`) so the crescent edge reads clean, and moves the swing-start
  slash up 0.10 studs (`swingSlashLift`) and forward 0.18 studs (`swingSlashForward`). The arc
  still lasts 1.0 s, fades out, draws once per swing, and adds no Trail, aura or Attachment.
- R6 locomotion guidance says small counter-motions in walk and run keep weight readable. Pass
  55 adds five shoulder-rest motions in `PickaxeCarry.feelPose`: idle nod harmonic 0.008 at
  1.3 Hz, walk step tip 0.010, run counter-sway 0.022, air head lift 0.024 and landing dip
  0.012. They add to pass 54 and never gate on movement state.

### Still unverified

- The Forge and comparable games still publish no exact animation frames or VFX timings.
- All pass 55 work is repo-side `TEST ONLY`: 0 Studio Play frames. The rim glint, start lift,
  shockwave ring size, dust lift and low sound tail need a real Studio Play check on TahaLaptop.
