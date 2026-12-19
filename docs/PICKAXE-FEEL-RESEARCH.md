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

## 10. Pass 56 research update (18 Dec 2026)

Read for pickaxe feel pass 56, continuing the feel/look lane: shoulder rest motion in all five
states, the lingering slash, seam and ore impact, and more The Forge and similar mining games.

### ParticleFX Pickaxe Mining Hit: layer order and fresh crack

The Pickaxe Mining Hit effect page lists 6 particle emitters and 2 glowing strokes over a 0.7 s
loop, 21 frames at 30 fps:

- Fresh Crack A and B are glowing stroke lines traced along a path. Their start and end are
  keyframed, so the crack writes itself on, then off.
- Rock Dust is one burst of 14 smoke puffs from a disc at 0.04 s; puffs grow, spin and slow with
  drag, white to pale orange.
- Flash is one pale gold particle at 0.04 s; Hit Star is one white particle at 0.04 s that swells
  then shrinks.
- Sparks are 34 streaks at 0.04 s that fall under gravity, bounce and slow; Rock Chips are 12
  debris pieces and Grit is 16 pieces, both falling and spinning, grey to orange.
  <https://particlefx.studio/effects/pickaxe-mining-hit>
- Take-away for our R6 lane: a fresh contact crack is a separate read from the star, and it
  should be drawn on, not popped in fully. Pass 56 adds one pooled two-bar Neon fresh-crack
  glint (`impactCrack`, `HG_HitCrack`) that grows from 35% to full length over 0.18 s after a
  0.02 s delay, behind the flash and star. Ore nodes scale it 1.15x and mix it 0.30 toward gold.
  Sparks now drop 0.22 studs at the end of their arc (`sparkFall`) so they read as falling, not
  flat lanes.

### Mytheria rock break: final blow and readable residue

Cobo Makes Games breaks down a rock break at 60 fps in Mytheria:

- Give the final hit more than the others, then move cleanly to the reward. A dust puff on the
  breaking blow lasts about three frames (about 0.05 s at 60 fps).
- The rock shadow shrinks into the ground over 0.2 s, height first, then width; a small rubble
  pile stays behind; drops fly to the player fast.
- Damage number and pickup text take separate lanes so they never overlap.
- The breaking blow plays the rock's hit sound and the break sound together. Playing only a
  break sound makes the final strike feel hollow.
  <https://cobomakesgames.com/blog/rock-break>
- Take-away: our lane already keeps the hit sound and chips on the breaking blow and keeps the
  number and banner apart. Pass 56 adds the fresh-crack residue read (a short 0.18 s crack that
  writes on and fades) so each hit leaves a mark without touching the seam part or adding a
  decal. The impact layers stay staggered: impact only goes down in intensity, never brighter
  in the middle, as RoClicks notes in its residue stage.
  <https://roclicks.gg/resources/vfx/impact-recipe>

### The Forge: boulder health, layers and break read

- VGTimes says each boulder has a health bar; as durability drops, part of the boulder
  disappears, and once the chunk is more than halfway gone the player can see the ore type.
  Rocks come in small, medium and large; small ones can break in one hit with a strong pick,
  while the others shed layers. Boulders are static and respawn about 10 s after they break,
  and one rock can hold one to four ore types, usually 3-5 ore pieces.
  <https://vgtimes.com/guides/143254-the-forge-beginners-guide-top-tips-and-tricks-for-new-players.html>
- The community wiki lists each rock's minimum Mining Damage (Boulder 100 HP, 13+ Mining
  Damage) and notes that rocks with a white sparkle effect have increased luck.
  <https://forge-roblox.fandom.com/wiki/Mining>
- NerdsChalk describes the break read as the node exploding into white sparkles when HP reaches
  zero, then giving materials. <https://nerdschalk.com/mining-in-the-forge-all-you-need-to-know>
- AllThings.How notes Critical Mining weak points spawn randomly while mining and add extra
  mining damage, which speeds up nodes you can already break but does not bypass the Mine
  Power requirement. <https://allthings.how/the-forge-pickaxes-every-stat-cost-and-location-june-2026>
- Take-away: the Forge makes the crack and break sparkle white and gold against dark rock, and
  changes the read as durability drops. Our lane cannot touch seam health, the protected
  `Pickaxe.luau` or add decals to seams, so pass 56 keeps the fresh crack pooled in front of
  the hit point and keeps ore hits warmer and larger than seam hits.

### Slash and shoulder rest refinements

- ParticleFX's sword slash page repeats that the arc should sit a few studs in front of the
  character and rotate per hit so swings do not look identical. Pass 56 keeps the pass 55
  swing-start placement, stretches the leading segment (`slashTipGrow = 0.16`), pushes the arc
  toward the camera (`slashClearance = 0.08`) so it clears the seam face, lifts hit slashes
  (`slashHitLift = 0.08`) and holds the trailing segments 20 ms longer (`slashTailDelay`).
  <https://particlefx.studio/roblox/sword-slash-vfx>
- R6 locomotion guidance says the run bounces lowest after contact and highest in flight, and
  small counter-motions keep weight readable. Pass 56 adds five shoulder-rest refinements in
  `PickaxeCarry.feelPose`: idle twist 0.006 at 0.55 Hz, walk shaft lag 0.012, run forward lean
  0.018, air head drift 0.020, landing rebound roll 0.010. They add to passes 54 and 55 and
  never gate on movement state. <https://github.com/VuxSussy/Eclipse-Animator-MCP/blob/main/r6-guide/references/weight-and-feel.md>

### Still unverified

- The Forge and comparable games still publish no exact animation frames or VFX timings; the
  numbers above are their own layer counts or timing notes, not open engine data.
- All pass 56 work is repo-side `TEST ONLY`: 0 Studio Play frames. The fresh-crack glint, spark
  fall, slash tip grow and clearance, tail hold and shoulder rest twist/lag/lean/drift/rebound
  need a real Studio Play check on TahaLaptop.

## Pass 57 research update (18 Dec 2026)

Read for pickaxe feel pass 57 on top of the known-good base build (`2e66876ad`) and the
arm-follow fix (`2d14acdb3`). Sources are public guides; The Forge still publishes no exact
swing frames, VFX timings or sound values.

### The Forge: critical weak spot, layers and rock reset

- TechWiser (20 Jan 2026) says the Critical Mining weak spot does not appear at once: after a
  few hits it appears as a shiny crack or white glow on the ore or crystal. The weak point moves
  after each hit, disappears if the player waits or misses, and critical hits deal about 2x to
  3x normal damage. <https://techwiser.com/the-forge-critical-mining>
- Roonby (27 Feb 2026) repeats that weak points appear after several strikes, move after each
  swing, and vanish if the player hesitates or misses; it frames mining as timing and position,
  not only repeated taps. <https://roonby.com/2026/02/27/critical-mining-the-forge-guide-explained-how-to-utilize>
- AllThings.How (19 Jan 2026) says weak points spawn randomly while mining and add extra damage
  that scales with pickaxe damage, but do not bypass the node's Mine Power gate. Its June 2026
  pickaxe guide lists node gates from Pebble (1) and Rock (7) through Boulder (13) to high-tier
  crystals (up to 850).
  <https://allthings.how/how-critical-mining-works-in-the-forge>
  <https://allthings.how/the-forge-pickaxes-every-stat-cost-and-location-june-2026>
- VGTimes (30 Dec 2025) says every boulder has a health bar and sheds visible layers as it
  drops; past halfway the ore inside becomes visible. Rocks come in small, medium and large;
  small ones can break in one hit with a strong pick, larger ones shed layers. Boulders respawn
  in about ten seconds and hold one to four ore types. <https://vgtimes.com/guides/143254-the-forge-beginners-guide-top-tips-and-tricks-for-new-players.html>
- Kill The Game (8 Dec 2025) notes that rock formations let one swing hit several rocks, that the
  ore preview appears midway through breaking, and that stopping mining lets a rock reset and
  reroll its contents after a short delay. Bloxodes (25 Nov 2026) says partly mined rocks reset
  if the player leaves and every rock regenerates HP over time.
  <https://kill-the-game.com/en/the-forge-ores-guide-locations-odds-and-mining-tips>
  <https://bloxodes.com/articles/the-forge-afk-mining-locations>
- Take-away for our R6 lane: we cannot touch seam health, the protected `Pickaxe.luau` or add
  decals to seams. Pass 57 makes the contact crack read sharper instead: a short third bar forks
  off the fresh crack (`impactCrackBranch`, `impactCrackBranchScale = 0.55`), the crack core
  mixes 18% toward white (`impactCrackWhite = 0.18`), and the breaking blow pops both the crack
  and the shockwave ring wider (`breakImpactScale = 1.25`). Ore hits keep the larger 1.15x
  warm-gold read, seams keep the warm-white read, and the old bloom ball stays off.

### ParticleFX slash notes and R6 shoulder rest notes for pass 57

- ParticleFX's sword slash page says the arc should sit a few studs in front of the character
  and rotate a little per hit so repeated swings do not look identical. Pass 57 adds a clock-based
  tilt jitter of up to 5 degrees (`slashTiltJitter = 5`), flares the leading tip thicker
  (`slashTipFlare = 0.12`) and mixes the leading tip hotter (`slashLeadHeat = 0.14`). The arc
  still lasts `slashSeconds = 1.0` and adds no Trail, aura or Attachment.
  <https://particlefx.studio/roblox/sword-slash-vfx>
- R6 locomotion guidance says the run bounces lowest after contact and highest in flight, and
  small counter-motions keep weight readable. Pass 57 adds five small additive shoulder-rest
  motions in `PickaxeCarry.feelPose`: idle sway 0.004 at 0.37 Hz, walk roll 0.012, run cushion
  0.014, air pitch 0.014, landing second settle 0.010. They sit on top of passes 54-56 and never
  gate on movement state. <https://github.com/VuxSussy/Eclipse-Animator-MCP/blob/main/r6-guide/references/weight-and-feel.md>

### Still unverified

- The Forge and comparable games still publish no exact animation frames or VFX timings; the
  layer counts, timings and critical damage figures above come from public guides, not engine
  data. Our values are chosen to fit the locked 20-frame, 30 fps R6 swing.
- All pass 57 work is repo-side `TEST ONLY`: 0 Studio Play frames. The base check and focused
  tests prove source pins and geometry only; the shoulder rest motion, slash tip flare/tilt/heat,
  forked crack, white core, chip fall and break pop need a real Studio Play check on TahaLaptop.

## Pass 58 research: The Forge critical mining and similar Roblox hit layers

### The Forge: critical weak point window and rock/crystal hits

- Game8's Critical Mining guide says a rock or crystal hit can spawn a weak point: a shiny crack
  that is easy to spot. Hitting the weak point deals double the pickaxe damage, so a rock takes
  fewer swings. The weak point disappears if the rock is not hit for a few seconds or if the
  weak point is missed, and the player should stand in front and face it.
  <https://game8.co/games/The-Forge/archives/575147>
- Take-away for our R6 lane: we cannot change seam health, add weak-point hit gates or edit the
  protected `Pickaxe.luau`. Pass 58 keeps the impact read readable at a glance instead: the
  fresh-crack glint still forks (`impactCrackBranch = 0.55`), the crack core keeps its 18% white
  mix, and the breaking blow pops the crack and shockwave ring by `breakImpactScale = 1.25`.
  A seam hit stays warm white; an ore hit stays 1.15x and warmer gold (`oreImpactStarWarm = 0.35`).

### ParticleFX Ore Mining Hit: layer timing and secondary motion

- The ParticleFX Ore Mining Hit breakdown is a 0.9 s loop, 27 frames at 30 fps, with 8 layers:
  impact flash (pale gold) and impact star (white) at 0.05 s, a glowing ring stroke, 34 sparks
  that fall, bounce and slow with drag (white to orange), 10 rock chunks that tumble and bounce,
  4 gold nuggets with glint sub-particles, and 8 dust puffs that grow, spin and slow. Start
  times are staggered from 0 s to 0.06 s so layers arrive one after another.
  <https://particlefx.studio/effects/ore-mining-hit>
- Take-away: our 1.0 s locked slash/impact cadence is close to that 0.9 s read. Pass 58 adds
  secondary motion to existing pooled layers instead of new emitters: star bars tilt 12 degrees
  (`impactStarTilt = 12`), dust puffs drift 0.18 studs wider (`dustDrift = 0.18`), and chips
  spin 40 degrees as they drop (`chipSpin = 40`). No new parts, Trail, Aura or Attachment are
  added to the tool; the pooled crack still forks and the ring still scales on a break.

### ParticleFX hit effects: fast read, rotation and sound alignment

- ParticleFX's Roblox hit-effect guide says a hit has about a tenth of a second to read, should
  sit at the contact point, and should not look stamped: randomize rotation per hit. It also
  recommends putting the hit sound with the effect so they arrive together, keeping camera shake
  for heavy hits only, and using a Z offset so the effect draws in front of the body. For bigger
  reads, crits should be a little larger than normal hits.
  <https://particlefx.studio/roblox/hit-effects>
- Take-away: pass 58 tilts the star per hit (12 degrees) so repeats do not stamp, keeps slash
  clearance and hit lift from pass 56 so the arc reads in front of the seam face, and keeps the
  layered hit sound plus a new low break knock at 0.115 s (`soundBreakDelay = 0.115`, volume 0.22,
  pitch 0.62) only on the breaking blow. Shake stays opt-in via `/shake`.

### Similar Roblox mining showcase: elastic squash, tumbling debris, damage pop

- The DevWithARat MiningSystem showcase describes client-predicted hit juice with server checks:
  rocks squash and bounce with Elastic tweening on hit, 3D debris parts spawn and tumble on
  every hit and break, subtle shake fires on hit with heavy shake on break, and floating damage
  numbers arc with gravity and fade. <https://github.com/DevWithARat/MiningSystem>
- Take-away: our chips already fall (pass 57) and now spin (pass 58); our number popup already
  arcs. We do not tween seam models (map/protected seam rules) and keep camera shake opt-in.
  The closest safe match is the extra break sound knock under the existing tail tick, plus the
  wider break crack and ring from pass 57.

### Pass 58 notes and still unverified

- The Forge still publishes no official animation frames or VFX timings; the critical-window
  behavior above comes from a public guide. ParticleFX's 0.9 s loop is a reference look, not our
  engine data; our arc stays on the locked 20-frame, 30 fps clip with `slashSeconds = 1.0`.
- All pass 58 work is repo-side `TEST ONLY`: 0 Studio Play frames. Focused tests prove source
  pins and layer values only. The shoulder-rest breathe/dip/tip/tuck/tip, slash core/tail
  lift/taper, star tilt, dust drift, chip spin and break sound knock still need a real Studio
  Play check on TahaLaptop.

## Pass 59 research: The Forge Critical Mining visuals and rock-break timing

### The Forge Critical Mining: two weak spot looks and scaling

- AllThings.How's Critical Mining guide names two visual versions of the weak point: a white
  glowing spot (the Critical Mining Hit Point) and shiny crack-like markings that stand out
  from the rock or crystal texture. The weak point only appears while the player is actively
  mining, moves to a new random spot after strikes, and disappears after a missed swing or a
  short pause. A critical hit deals about 2x a normal pickaxe hit; on a high-damage tool such
  as the Dragon Head Pickaxe a critical can add roughly 1500-2000 extra damage in one swing.
  Critical damage scales with pickaxe base damage, mining potions, damage runes and the Master
  Miner skill. Players can chain multiple criticals on one node. Tips say stand directly in
  front of the weak point, use vertical positioning, and reduce visual clutter.
  <https://allthings.how/how-critical-mining-works-in-the-forge>
- Take-away for our R6 lane: we still cannot edit seam health, weak-point gates or protected
  `Pickaxe.luau`. Pass 59 makes the existing pooled impact read closer to those two cues:
  the star flash mixes 16% toward white (`impactStarCore = 0.16`), the shockwave ring mixes 10%
  toward white (`impactRingWhite = 0.10`), and the forked crack keeps its white core and ore
  gold warm mix. A seam keeps the warm-white read; an ore node keeps the 1.15x warmer gold
  read. Visual clarity stays the goal, without adding a Trail, Aura or Attachment.

### Mytheria rock break: dust, shadow and the final sound

- Cobo Makes Games's Mytheria rock-break breakdown (60 fps capture) says the breaking blow
  gets a dust puff for about three frames, the rock shadow collapses into the ground over
  0.2 s (height first), a small rubble pile stays behind, drops fly to the player in about
  eight frames, damage and pickup text stay in separate lanes, and the rock hit sound and the
  break sound play together on the final strike. The article warns that playing only a break
  sound on the last hit makes the final blow feel hollow.
  <https://cobomakesgames.com/blog/rock-break>
- Take-away: our low break knock already layers under the main tick and tail tick, and pass 59
  keeps that layered sound intact while sharpening the break pop (crack and ring scale 1.25)
  and the whitened star/ring core. We cannot shrink seam model shadows or add rubble piles
  because seam models are map/protected content; pooled dust growth and drift stay the safe
  match for the three-frame dust puff.

### Adam Does Roblox game-feel stack: fast layers, shake only for big moments

- The Adam Does Roblox vault game-feel deep dive lists a feedback stack that answers within
  about 100 ms: scale pop, colour flash, sound, count-up numbers, particle burst, motion to
  destination and shake. Its rule of thumb is every input gets at least a pop and a sound,
  every reward gets motion and a number, and only big moments get shake because shake tires
  players when overused.
  <https://github.com/adamdoesroblox/adam-does-roblox-vault/blob/main/08%20Animation%20and%20VFX/Deep%20Dives/Lighting%20VFX%20and%20Audio/Game%20Feel%20and%20Juice%20-%20Deep%20Dive.md>
- Take-away: pass 59 adds fast, cheap layers to the existing hit: whiter star and ring,
  sparks that lift before dropping (`sparkLift = 0.08`), and a slightly warmer impact frame
  (`impactFrameWarm = 0.08`). Shake stays opt-in via `/shake`, and no movement or hit-stop
  change is made because movement stays closed.

### Pass 59 notes and still unverified

- The Forge still publishes no official animation frames or VFX timing data; the weak spot
  descriptions, 2x multiplier and Dragon Head example are from public guides. Mytheria is a
  non-Roblox game captured at 60 fps, so its three-frame dust and 0.2 s shadow are reference
  pacing, not our engine values. Our arc stays on the locked 20-frame, 30 fps clip with
  `slashSeconds = 1.0`.
- All pass 59 work is repo-side `TEST ONLY`: 0 Studio Play frames. Focused tests prove source
  pins and layer values only. The shoulder-rest drift/lift/roll/tip/back, slash rim heat/bend/
  center width, star core, ring white, spark lift and frame warm still need a real Studio Play
  check on TahaLaptop.

### Pass 60 research fit: moving weak-spot shine and break dust with shadow collapse

- The Forge Critical Mining (AllThings.How) describes two weak-spot visuals: a white glowing
  spot (Critical Mining Hit Point) or shiny crack markings. The spot only shows while the
  player is actively mining, relocates to a new random spot after strikes, and disappears
  after a missed swing or a pause; a critical hit deals about 2x damage and scales with
  pickaxe base damage, potions, runes and Master Miner. It is damage-only and does not change
  ore luck.
  <https://allthings.how/how-critical-mining-works-in-the-forge>
- Pass 60 fit: we cannot touch seam health, hit gates or protected `Pickaxe.luau`, so the
  weak spot is visual only. A pooled `HG_HitWeakSpot` Neon ball fades in near the hit point
  from the second hit on a seam (`weakSpotHits = 2`, `weakSpotSize = 0.34`, 0.55 s fade) and
  relocates after each hit by a golden-angle offset (`weakSpotMove = 0.42`) so it reads as
  moving; it hides on the breaking blow and in `clearLook`. No Trail, Aura or Attachment is
  added, and ore yield, hit points and seam attributes are unchanged.
- Mytheria rock break (Cobo Makes Games, 60 fps capture) uses a dust puff of about three
  frames, a shadow frozen at the break that collapses into the ground over 0.2 s with height
  collapsing first and width second, a tidy rubble pile left behind, drops flying in about
  eight frames, separate damage and pickup text lanes, and the rock hit sound plus break
  sound together on the final strike.
  <https://cobomakesgames.com/blog/rock-break>
- Pass 60 fit: the existing breaking blow already fires the low break knock under the hit
  tick and scales the crack/ring; pass 60 adds a four-puff dust ring from the existing pooled
  dust parts (`breakDustCount = 4`, `breakDustSeconds = 0.42`, `breakDustSize = 0.30`,
  `breakDustDrift = 0.22`) and a dark pooled `HG_BreakShade` plane facing the camera that
  collapses height first (0.6 of 0.20 s) then width while fading (`breakShadeSeconds = 0.20`,
  `breakShadeWidth = 0.9`, `breakShadeHeight = 1.1`). We do not add new rubble geometry,
  pickup-flight, text lanes or seam health changes in this visual-only pass.

### Pass 60 notes and still unverified

- The Forge still publishes no official VFX timing data; the weak-spot description and
  multiplier are from public guides. Mytheria's three-frame dust and 0.2 s shadow are
  reference pacing from a non-Roblox 60 fps capture, not engine values; our dust runs 0.42 s
  and our shade 0.20 s on the existing pooled parts. The arc stays on the locked 20-frame,
  30 fps clip with `slashSeconds = 1.0`.
- All pass 60 work is repo-side `TEST ONLY`: 0 Studio Play frames. Focused tests prove source
  pins and guard strings only. The shoulder-rest pulse/push/lift/side/head, slash crest/rise/
  tail heat, moving weak-spot shine, break dust puff and height-then-width shade collapse
  still need a real Studio Play check on TahaLaptop.

### Pass 61 research fit: clearer weak spot, slash readability, weight and grounded break

- The Forge Critical Mining notes already cited in pass 60 (white glowing spot or shiny crack
  markings, active mining only, relocates after each strike, disappears on a miss or pause)
  fit the pass 61 weak-spot changes without changing damage rules: the visual spot grows 5% per
  later hit (cap +20%) and mixes 12% toward the seam/ore hit colour, so it reads as a living
  target that strengthens toward the break. It stays visual only; seam health, hit points and
  protected `Pickaxe.luau` are unchanged.
  <https://allthings.how/how-critical-mining-works-in-the-forge>
- ParticleFX Studio / FlipFX guidance from passes 54-57 already says a slash should read as an
  arc with a thin bright core and a fading tail, and that impact should stay under a quarter
  second. Pass 61 leans on that: `slashCoreWhite = 0.05` cleans the core on dark rock,
  `slashCenterLift = 0.02` bows the crescent a touch, and `slashTailGlow = 0.05` keeps the tail
  readable a moment longer; the arc still lasts `slashSeconds = 1.0` and adds no Trail, Aura
  or Attachment.
- R6 weight cues from the same research (counter-motion and small settle after landing) fit
  the carry additions: idle tilt 0.006, walk bend 0.007, run contact nod 0.007, air back 0.010
  and landing side 0.008, all additive and all still on `Right Shoulder.C0` only.
- Mytheria rock-break reference (about three frames of break dust, 0.2 s shadow collapse height
  first then width, hit and break sound together) fits pass 61 round 11 and 12: the existing
  `breakDustLift = 0.10` is now read so puffs rise, pooled dust parts reset after the fade, and
  the dark shade sinks 0.06 studs as it collapses height then width over 0.20 s.
  <https://cobomakesgames.com/blog/rock-break>
- No new claim or URL is added here; pass 61 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass61/` are source-based mockups. Live Play look
  (tier silhouette flags, flat Slate on obsidian/uranium, thin CC0 edge, slash core, weak spot
  grow/tint, break dust lift and shade drop) still needs a real Studio Play check on TahaLaptop.

## Pass 62 fit notes (18 Dec 2026)

- **Hit dust and break dust are two layers, not one.** The pass 60/61 breaking blow called
  `impactDust` then `breakDust` on the same four pooled parts, so the break puffs replaced the
  plain impact puffs. Pass 62 gives break dust its own four `HG_BreakDust` parts and token /
  tween slots. Both puffs now read together: a small plain puff at the hit point and a wider
  drifting break puff.
- **Break and weak-spot cues need contrast on dark and tier-tinted rock.** Tier look uses flat
  `Slate` on obsidian and uranium, and mine rock is dark. Pass 62 fits the existing cue shapes:
  weak spot gets a white core (0.22) plus an 8% held-tier glow hint and holds 18% of its life
  before fading; break dust gets hit-colour tint (0.18), ore gold warmth (0.12) and warm white
  lift (0.06); the dark break shade gets a warm grey edge lift (0.12) and 10% held-tier glow
  hint. Slash rim and lead tip get small warm white lifts (0.04 and 0.05). These are small
  contrast lifts, not new assets, trails, auras or screen flashes.
- **Ore break read apart from a seam break.** `onImpact` sets `state.impactOreHit = oreHit`
  around the break block only, so `breakDust` can warm ore puffs without changing its pinned
  call signature or the seam path.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers
  (Option A copies of `starter`), flat `Slate` with no `SurfaceAppearance` on obsidian and
  uranium, and the thin 0.285 stud CC0 edge need model/texture or tier-look work in their own
  lanes. Pass 62 only helps the effects read against those surfaces.
- No new claim or URL is added here; pass 62 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass62/` are source-based SVG mockups. Live Play look
  is still owed on TahaLaptop.

## Pass 63 fit notes (18 Dec 2026)

- **Tier hints on dark flat Slate need a second mix.** Pass 62's 8% weak-spot and 10%
  break-shade tier mixes read faint on dark obsidian/uranium Slate. Pass 63 adds a second
  guarded mix (weak spot +6%, break shade +4%, break dust 5%) and a 4% warm white edge after
  the weak-spot boost so the spot keeps a white core. Obsidian purple now shows a hint; the
  uranium glow is white, so its spot stays white. These are small contrast/tint lifts, not
  new assets or flashier effects.
- **One ore flag for the whole impact sequence.** In pass 62 `state.impactOreHit` was set
  after impact dust and cleared right after the break block. Pass 63 sets it right after
  `local oreHit = _tier == "ore"` and clears it only at the end of `onImpact`, with
  `clearLook` still clearing it. That lets the impact dust, impact frame and break shade read
  the ore state: 8% gold dust, 6% gold frame, 10% gold break shade, while seam cues stay
  neutral.
- **Readability lifts and short holds.** Plain impact dust gets 5% warm white; the slash tail
  gets 4% warm white after tail heat; the break shade holds 15% of its 0.20 s and break dust
  holds 8% of its 0.42 s before their existing collapse/drift work, using TweenInfo delay
  time so cleanup and pooled resets wait for the hold.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0
  edge need model/texture or tier-look work in their own lanes.
- No new claim or URL is added here; pass 63 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass63/` are source-based SVG mockups. Live Play
  look is still owed on TahaLaptop.

## Pass 64 fit notes (18 Dec 2026)

- **Calm strong tier tints.** Pass 63 lifted the held tier hint to about 14% on the weak spot
  and break shade. On obsidian (purple glow) and uranium (white glow over flat Slate) that can
  read too purple or too grey. Pass 64 adds small calm mixes after the tint: weak spot 6%
  toward warm off-white, break shade 8% toward dark neutral before the ore gold warm, break
  dust 4% back toward base dust. The hint stays, the cast is softer.
- **Seam hit after an ore hit must start clean.** The ore flag (`state.impactOreHit`) is now
  cleared by a small `clearOreCue()` helper at the top of `onImpact`, before validation and
  duplicate checks, in addition to the end-of-hit clear and the `clearLook` clear. `bindTool`
  and `releaseTool` clear it at tool swaps. Seam break dust also returns 4% toward base dust so
  a seam break after an ore break stays neutral. Plain impact dust returns 3% to base dust and
  ore break dust returns 3% to warm dust so dusts stay dusty, not painted.
- **Fit holds inside the fastest swing gap.** Fastest swing gap is 0.703 s (`PickaxeLadder`
  uranium). Pass 63 holds extended cue life. Pass 64 caps the hold shares: break shade 2%
  (about 0.004 s, total about 0.254 s with pad), break dust 5% (about 0.021 s, total about
  0.491 s with pad), weak spot hold 15% (about 0.083 s), and weak spot total life 0.62 s
  (total 0.67 s with pad). Everything clears before the next fast contact.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0
  edge need model/texture or tier-look work in their own lanes.
- No new claim or URL is added here; pass 64 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass64/` are source-based SVG mockups. Live Play
  look is still owed on TahaLaptop.

## Pass 65 fit notes (19 Dec 2026)

- **Dark-tier hint restore on obsidian and uranium.** Pass 64 calm mixes reduced effective tier
  hints to roughly 12-13% and could leave dark flat Slate cues near plain white or grey. Pass 65
  gates a small tier glow restore to `profileNow().key == "obsidian"` or `"uranium"` with
  `isDarkTier()`: weak spot 6% after tier calm, break shade 5% after shade calm and before ore
  warm, break dust 3% after ore/seam calm. Other tiers keep the pass 64 look. This is the same
  idea as pass 63 (boost the hint on dark flat Slate) but balanced after the pass 64 calm and
  limited to two tiers so it does not reintroduce purple/grey cast on other tiers.
- **Short hold beat floors.** Pass 64 caps brought break shade hold to 0.004 s and break dust
  hold to 0.021 s, under about 1.3 frames at 60 fps. Pass 65 adds beat floors after the caps:
  `breakShadeBeat = 0.02` s (cap room `seconds * 0.25`) and `breakDustBeat = 0.03` s (cap room
  `seconds * 0.1`). Totals with pad are 0.27 s and 0.50 s, still well inside the fastest
  0.703 s swing gap (`PickaxeLadder` uranium). The cue reads as a short beat without sticking.
- **Weak spot clearance and beat.** `weakSpotGapMargin = 0.03` s trims the 0.62 s life cap so
  total life with pad is 0.64 s, leaving 0.063 s before the fastest 0.703 s swing. Hold is
  0.04 s. `weakSpotBeatMin = 0.03` s keeps a minimum hold inside the same cap room, so a tight
  life config cannot zero the hold or break the gap.
- **Hit cues share a small tier hint.** Star 4%, ring 4%, crack 3% after ore warm, plain impact
  dust 3% after dust calm. Each runs after its white/core/ore cue so white and ore gold stay
  primary; the tier hint only ties the hit set together on dark tiers.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 65
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.

## Pass 66 fit notes (19 Dec 2026)

- **First hit on a seam was silent.** The pass 60 weak spot starts on hit two (`weakSpotHits =
  2`), so hit one had no seam cue of its own beyond the shared hit set. Pass 66 uses the same
  `if count < needHits then` branch to show a small warm chip on hit one: 0.19 size against the
  0.34 weak spot, 0.18 s fade, 12% hit colour, 30% white core, 5% dark tier hint on obsidian and
  uranium, 1.55x pop, 0.06 lift, 0.06 start transparency. Weak spot count, hits and movement
  stay unchanged, so the two hits read as a build: small chip then bigger tiered spot.
- **Chip fits the fastest swing gap.** `firstSeamChipPad = 0.05` and `firstSeamChipMaxLife =
  0.55` cap `chipSeconds = min(firstSeconds, max(0.04, chipMaxLife - chipPad))`; cleanup delays
  by `chipSeconds + chipPad`. Default total is 0.23 s, worst case 0.55 s, leaving 0.153 s before
  the fastest 0.703 s swing gap (`PickaxeLadder` uranium). The pooled weak spot part and token
  are reused; cleanup cancels the tween and parks the part.
- **Swing arc reads as a curved crescent.** `slashCrescentBow = 0.05` bows mid-arc segments
  toward the camera by `sin(pi * t)`, `slashCrescentBelly = 0.06` deepens mid-arc Z depth by 6%,
  and `slashBowWhite = 0.03` plus `slashBowHeat = 0.04` light and warm the bowed centre after
  the existing white and hot mixes. Ends, span, seconds, stage tilts and stagger stay as before;
  no Trail, Aura, Attachment or new part.
- **Pass 64-65 watch items still hold.** Dark tier hints stay subtle because only the chip adds
  a new 5% dark mix; beats stay 0.02 s shade, 0.03 s dust, 0.04 s weak spot hold; weak spot
  clears 0.063 s before the fastest swing; tier hint restore on weak spot, shade and break dust
  is untouched.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 66
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.

## Pass 67 fit notes (19 Dec 2026)

- **First-hit chip read as a round dot.** Pass 66 showed the chip on the pooled weak spot part,
  which is a Ball, so it could look like a stray dot. Pass 67 switches the part to Block only in
  the chip branch (`part.Shape = Enum.PartType.Block`), widens the flake 1.25x, flattens depth
  to 0.55x, tilts it 20 degrees, twists it 45 degrees while fading, and adds a 4% warm off-white
  edge. After the branch `part.Shape = Enum.PartType.Ball` restores the round weak spot for hit
  two. The same pooled part, token, cap (0.55 s with pad) and dark hint (5%) stay.
- **Crescent could look side-warped.** Pass 66 bowed segments in Z without turning them, so from
  the side flat pieces followed a curve. Pass 67 turns each segment around local Y by
  `8 * cos(pi * t)` degrees (`slashCrescentTurn`) to follow the bow slope, reaches the lead tip
  0.06 outward (`slashLeadReach`), draws the tail 0.04 inward (`slashTailDraw`) and adds a 0.02
  centre glint (`slashBowGlint`).
- **Warm centre stays subtle.** `slashBowSoft = 0.03` pulls the centre 3% back toward base
  colour after the 3% white and 4% hot mixes; `slashBowStage = 0.15` lifts bow white only 15%
  on stage 2 and 3, clamped to 0.2. No flash or bloom is added.
- **Pass 66 watch items still hold.** Chip clears before hit two (0.23 s default, 0.55 s worst
  case, 0.153 s before the fastest 0.703 s gap), dark hint stays 5% on obsidian/uranium only,
  warm centre stays subtle, crescent reads curved, and the pass 64-65 hint/beat/weak spot
  clearances are untouched.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 67
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.

## Pass 68 fit notes (19 Dec 2026)

- **Pass 67 watch items answered.** The chip could still read as a square turning flat, so
  pass 68 adds `firstSeamChipPitch = 12` after the 20 degree tilt (off-plane flake). The crescent
  lead reach and tail draw could leave a small notch at each end, so `slashLeadFollow = 0.03`
  and `slashTailFollow = 0.02` move the next segments with them. The centre glint and stage bow
  light had wide config clamps (0.1 and 0.2), so `slashBowGlintCap = 0.03` and
  `slashBowWhiteMax = 0.045` keep them subtle. The dark tier chip hint had a 0.2 clamp, so
  `firstSeamChipDarkCap = 0.06` keeps it a hint (5% default on obsidian/uranium only).
- **Next visible win: the breaking blow swing arc read the same as a normal hit.** Pass 68 adds
  breaking-only arc lifts in `slash`: `slashBreakSpan = 0.08`, `slashBreakBow = 0.03`,
  `slashBreakLead = 0.03`, `slashBreakTail = 0.02`, `slashBreakWhite = 0.03` and
  `slashBreakRim = 0.03`. They run only when `state.impactBreaking == true`, are clamped and run
  before the existing colour and transparency lines. No new part, tween, Trail, Aura or
  Attachment; normal hits are identical to pass 67.
- **Pass 67 watch items still hold.** Chip cap 0.55 s with pad clears before hit two; Ball
  restores for the weak spot; crescent turn 8 stays; hint 5% stays; stage 2/3 lift stays at 1.15x
  and is now capped.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 68
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.

## Pass 69 fit notes (19 Dec 2026)

- **Pass 68 watch items capped.** Pass 68 gave follow joins, chip grow and breaking boosts wide
  clamps (0.15, 0.12, 2.2, 0.15, 0.4, 0.25) that could crowd the arc, grow the flake large or read
  flashy. Pass 69 adds `slashFollowMax = 0.04`, `slashTailFollowMax = 0.03`,
  `firstSeamChipGrowCap = 1.7`, `slashBreakWhiteMax = 0.035`, `slashBreakRimMax = 0.18` and
  `slashBreakSpanMax = 0.10`. Defaults stay as pass 68 and sit under each cap.
- **Next visible win: breaking arc body read wider but still thin in body.** Pass 68 widened and
  deepened the breaking blow arc; pass 69 fills the body only when `state.impactBreaking == true`:
  `slashBreakThick = 0.10`, `slashBreakCenterWidth = 0.08`, `slashBreakLeadFlare = 0.08`,
  `slashBreakTailThin = 0.06`, `slashBreakCrest = 0.04` and `slashBreakStagger = 0.004`. All are
  clamped; the base centre Size line is kept and normal hits are identical to pass 68. No new
  part, tween, Trail, Aura or Attachment.
- **Pass 67-68 watch items still hold.** Chip cap 0.55 s with pad clears before hit two; Ball
  restores for the weak spot; pitch 12 and twist 45 stay; crescent turn 8, lead reach 0.06 and
  tail draw 0.04 stay; hint 5% on dark tiers stays; stage 2/3 bow white 0.0345 stays under cap.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 69
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.

## Pass 70 fit notes (19 Dec 2026)

- **Pass 69 watch items answered.** Breaking arc joins needed to track the wider tip and drawn
  tail, so `slashBreakFollow = 0.015` and `slashBreakTailFollow = 0.01` add to the joins under
  the pass 69 caps. A `slashSpanFloor = 0.94` keeps stage 3 arcs from reading short. Caps
  `slashBreakThickMax = 0.14`, `slashBreakCenterMax = 0.10` and `slashBreakStaggerMax = 0.005`
  stop the breaking arc body bloating and the extra trail feeling slow.
- **Next visible win: breaking hit shower read the same as a normal hit.** Pass 68-69 made the
  breaking slash arc stronger; the sparks still matched a normal hit. Pass 70 adds breaking-only
  spark lifts in `sparks`: `breakSparkUp = 0.12`, `breakSparkReach = 0.30`,
  `breakSparkSize = 0.12`, `breakSparkHot = 0.10`, `breakSparkWhite = 0.08`,
  `breakSparkLife = 0.12`. Same pooled sparks, no new part, all clamped; normal hits identical
  to pass 69.
- **Pass 67-69 watch items still hold.** Chip stays a small pitched flake and clears before hit
  two; Ball restores for the weak spot; follow joins stay capped; glint, stage light and dark
  hint caps stay; breaking arc span, bow, lead, tail, white and rim stay under caps.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 70
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.

## Pass 71 fit notes (19 Dec 2026)

- **Pass 70 watch items answered.** The break spark shower could still look messy or orange or
  outstay a fast swing, so pass 71 caps `breakSparkReachMax = 0.35`,
  `breakSparkWhiteMax = 0.12`, `breakSparkHotMax = 0.12` and `breakSparkLifeMax = 0.45`. The
  span floor now applies only from stage 2 (`slashSpanFloorStage = 2`), total stagger is capped
  at `slashBreakStaggerCeil = 0.016`, and stage 3 break body caps are held at
  `slashBreakCenterStage = 0.09` and `slashBreakThickStage = 0.12`.
- **Next visible win: stage 2 and 3 swing-start slash read too close to stage 1.** Pass 54 moved
  the swing-start slash to its swing side (0.28) for stage 2/3, but the offset, lift and forward
  start stayed fixed. Pass 71 adds `swingSlashSideStage = 0.04`, `swingSlashSideCap = 0.38`,
  `swingSlashLiftStage = 0.03` and `swingSlashForwardStage = 0.04` in `pickaxeHeadPoint`, so
  stage 2/3 starts sit further to their side (0.32), higher (0.13) and forward (0.22). Stage 1
  and normal hits are identical to pass 70.
- **Pass 67-70 watch items still hold.** Chip stays a small pitched flake and clears before hit
  two; Ball restores for the weak spot; follow joins stay capped; glint, stage light and dark
  hint caps stay; breaking arc and spark row stay under caps.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 71
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.
