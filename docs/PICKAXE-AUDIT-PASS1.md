# Pickaxe feel audit pass 1 (v794 baseline)

Owner: pickaxe lane (Buffy). Baseline: v794 restore (`99b0e966`).
Research: [PICKAXE-FEEL-RESEARCH.md](PICKAXE-FEEL-RESEARCH.md).
Every round is **TEST ONLY**: the Studio bridge is unreachable from this cloud VM, so there are 0 Studio Play frames and no side-by-side Play comparison. The locked pickaxe contract is kept: R6 only, joint C0 only, never the shoulder joint transform, no R15, one hit per click, three-swing pattern (straight down, left diagonal, right diagonal), bare hand does nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), `PickaxeJuice.CONFIG.trail = false`, `aura = false`, `flash = false`.

## Round 01 — shoulder carry core
- Fault: the pickaxe stayed in the fist and never rested on the shoulder while moving or idle.
- Fix: new Client PickaxeCarry (R6 HGGrip.C0 only, priority Character+11) carries the handle at (0.35, 0.75, 0.65) on the torso with head up/back/right unless swinging; PickaxeClient requires it, attaches on Equipped and detaches on Unequipped; map copy synced.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round01.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 02 — swing gate done and all three stages
- Fault: the carry gate could hold the fist after a finished swing or across a stale frame value.
- Fix: isSwinging now ends on HG_SwingDone == true before reading the frame, accepts only a finite non-negative HG_SwingFrameNow, falls back to HG_ComboPhase == active for all three swing stages (down, left diagonal, right diagonal), and excludes no stage.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round02.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 03 — smooth 0.2 s carry blend
- Fault: the carry pose snapped in one frame instead of easing between fist and shoulder.
- Fix: step blends weight over BLEND_SECONDS 0.2 with smoothstep, caps one frame at one third of the blend, sanitizes dt/blend/weight and keeps grip or carry at the ends.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round03.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 04 — carry cleanup on unequip death respawn
- Fault: unequip, death or respawn could leave the grip joint on the carry pose or stale carry attributes.
- Fix: detach and reset restore the saved grip C0, clear HG_PickCarry and HG_PickCarryState on character and tool under pcall, disconnect the death hook, Player.CharacterRemoving/CharacterAdded call reset, and PickaxeClient detaches removed tools and resets on CharacterRemoving.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round04.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 05 — carry ignores invalid tool handle body or rig
- Fault: the carry loop could read or carry a disabled tool, hidden handle, dead body, seated or fallen humanoid, or a mismatched HGGrip joint.
- Fix: targetFor and attach refuse disabled tools, unparented or invalid handles, missing or non-finite health, missing Right Arm or Torso, Sit/PlatformStand and SeatPart; resolve checks BasePart arm/torso/handle and HGGrip Part0 Right Arm and Part1 Handle.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round05.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 06 — hidden handle and non-finite guards
- Fault: a hidden or invalid handle could carry, and a non-finite CFrame, head direction, offset or weight could poison HGGrip.C0.
- Fix: adds isFiniteNumber/finiteCFrame/finiteVector3, refuses handles with Transparency or LocalTransparencyModifier at 1 or non-finite, clamps the carry head axis and offset envelopes, checks finite arm/torso/joint C0/C1 and carry C0 with grip-C0 attribute fallback.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round06.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 07 — missing rig recovery bind retry and pose labels
- Fault: missing rig or tool state left the carry loop silent with a stale pose, render binding had no retry, and the carry state had no pose label.
- Fix: step restores grip C0, clears attributes and drops state when character, tool, parent or joint is missing; pose reads grip/carry/blend/swing into HG_PickCarryState; ensureBound binds under pcall and resets bound on failure; attach of an already-carried rig calls ensureBound; detach calls restore.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round07.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 08 — client wiring complete and scope guards
- Fault: an already-equipped pickaxe or a delayed fit never attached the carry pose, and parity/scope were unguarded.
- Fix: bindTool attaches the carry when the tool is already in the character; the delayed fit in refresh attaches PickaxeCarry after the swing; map copies byte-identical; scope guards keep R6 C0 only, no Transform, no R15, no PickaxeCarry in PickaxeSwing, and the locked 3-stage contact-7 clip.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round08.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 09 — shared hit feel config
- Fault: there were no config switches or numbers for sparks, impact frames or a lingering slash.
- Fix: PickaxeJuice.CONFIG adds sparks/impactFrames/slash switches, 12 sparks over 0.38 s with reach 2.4, 0.06 s impact frame capped at 3/s with brightness/contrast/saturation, and a 1.0 s slash with 7 segments, 2 slots, 120 degree span; existing switches and contact-7 clip untouched.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round09.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 10 — pooled visible slash arc
- Fault: a hit showed no slash arc and nothing visible lingered after contact.
- Fix: adds two pooled 7-part Neon arcs (HG_HitArc) in the HG_Juice folder, a slash(at, colour) that sweeps a 120 degree arc at radius 2 and fades each segment over slashSeconds 1.0 s with token-safe parking, called from onImpact after the hit flash; no Trail, Attachment or PointLight and no client gameplay write.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round10.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 11 — pooled hit sparks
- Fault: a hit showed no hot sparks flying out of the seam.
- Fix: adds a 12-part pooled HG_HitSpark Neon burst in the HG_Juice folder; sparks(at, colour) launches each slim anchored part outward to sparkReach 2.4 over 0.38 s with token-safe parking, called from onImpact after the slash; no Attachment or PointLight.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round11.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 12 — impact frame flash and colour correction
- Fault: hits had no impact frame on the local screen.
- Fix: adds one full-screen HG_ImpactFrame Frame in the juice HUD and one HG_ImpactFrameTint ColorCorrectionEffect in Lighting; impactFrameFlash brightens and raises contrast with lower saturation for impactFrameSeconds 0.06, fades the frame out and turns the tint off under a token, called from onImpact after the sparks.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round12.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 13 — finite impact point and effect cleanup
- Fault: a non-finite impact point could reach the new effects, and death or respawn left slash, spark and impact frame state running.
- Fix: onImpact refuses NaN or infinite impact coordinates; clearLook cancels slash and spark tweens, increments tokens, parks all pooled arc and spark parts, bumps impactToken and hides the impact frame and tint.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round13.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 14 — camera facing slash with stage tilt
- Fault: the slash arc faced one fixed world direction and read flat or edge-on from the camera, with no swing stage tilt.
- Fix: slash now takes the camera LookVector with a finite fallback to the character root, offsets the arc centre 0.45 studs toward the camera and 0.2 up, reads HG_ImpactStage or HG_ComboStage clamped 1..3, and tilts the arc -25 degrees on stage 2 and +25 on stage 3.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round14.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 15 — impact frame rate cap and base tint restore
- Fault: rapid hits could strobe the impact frame beyond three per second and leave lighting values changed.
- Fix: captures the original ColorCorrectionEffect values in impactBase, keeps a rolling one-second window in impactTimes and returns before flashing when impactFrameMaxPerSecond 3 is reached, and restores brightness, contrast and saturation to impactBase on clear or timer end.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round15.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 16 — spark inputs sanitized
- Fault: bad spark count, duration, colour or impact point could break or overrun the spark burst.
- Fix: sparks refuses non-Vector3 or non-finite impact points, clamps the floor of sparkCount into the pool size with 12 fallback, rejects non-finite or non-positive sparkSeconds with 0.38 fallback, falls back to the tier glow colour on a non-Color3, and uses token-safe hide timers.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round16.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 17 — slash inputs sanitized
- Fault: bad slash duration, colour or impact point could break the arc or leave it up too long or too short.
- Fix: slash refuses non-Vector3 or non-finite impact points, sanitizes slashSeconds with 1.0 fallback for NaN, infinite or non-positive values, falls back to the tier glow colour on a non-Color3, and uses the sanitized duration for the tween and token-safe hide timer.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round17.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 18 — stale tool guard and safe effect calls
- Fault: a stale impact for a tool no longer parented to the character could still play hit juice, and a failing new effect could abort the rest of the hit.
- Fix: onImpact drops state.tool and returns when the tool is not parented to the character; a shared runFx helper wraps slash, sparks and impact frame in pcall and prints a named failure instead of aborting the hit.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round18.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 19 — shared linger timer helper
- Fault: effect timers parsed raw CONFIG values without one shared finite fallback.
- Fix: PickaxeJuice.linger(name, fallback) accepts only a finite positive number from CONFIG and returns the fallback otherwise; impactFrameFlash reads impactFrameSeconds through Juice.linger with a 0.06 fallback and uses that value for the tween and the hide timer.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round19.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 20 — summary print proof ledger parity and scope
- Fault: the pass had no single ready summary, no closed proof document or ledger rows, and no final parity and scope guard.
- Fix: adds PickaxeJuice.fxSummary and the client feel-ready print; closes docs/PICKAXE-AUDIT-PASS1.md with 20 round entries and the Studio Play checklist, records 20 proof-ledger rows, verifies all four map copies byte-identical and R6 C0-only scope with no Transform or R15.
- Focused test: `scripts/test/test_pickaxe_anim_pass1_round20.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).


## Pass 1 close-out

- **Done:** research in `docs/PICKAXE-FEEL-RESEARCH.md`; 20 fresh rounds on the complete v794 baseline (`99b0e966`), each failed first on old source, then got a real fix and a passing focused test; proof in this doc and 20 `TEST ONLY` ledger rows; Central-time `FROM: BUCK` `claim holds;` board headings. New `Client/PickaxeCarry.luau` rests the pickaxe on the right shoulder unless swinging (R6 `HGGrip.C0` only, 0.2 s smoothstep carry blend, all three swings, cleanup on unequip/death/respawn, input and finite guards, pose labels, client wiring). `PickaxeJuice.CONFIG` and `PickaxeJuiceClient` add 12 pooled hit sparks, a 0.06 s rate-limited impact frame with lighting restore, and a camera-facing 1.0 s slash arc with stage tilt. `PickaxeJuice.linger` and `fxSummary` share timers and the ready print. Locked contract kept: R6 only, joint C0 only, never the shoulder joint transform, no R15, one hit per click, three-swing pattern, bare hand does nothing, 30 fps, 20 frames, contact frame 7, `trail = false`, `aura = false`, `flash = false`, no trail/aura/pointlight/attachment on the tool. BETA and map copies byte-identical for all four changed sources; Boofy's 13 read-only files, other lanes and `SAVE-LOCK.md` untouched.
- **Round commits:** R1 `228d445e`, R2 `73c0bf15`, R3 `f7592173`, R4 `eb2b770a`, R5 `03035203`, R6 `3402c313`, R7 `f549c964`, R8 `9795904c`, R9 `a8b5c622`, R10 `1dc096ba`, R11 `d823cac3`, R12 `2498c1c1`, R13 `ce302498`, R14 `ebbe3bda`, R15 `782dc8aa`, R16 `b82bf65b`, R17 `1f0eb74b`, R18 `605e47db`, R19 `0a5d2555`, R20 `e5e5a841`; follow-up `e227f221` kept old guard pins (`if not state.tool then` and the single `local now = os.clock()` in `onImpact`) compatible with active earlier pickaxe tests; close-out commit on top.
- **Checks:** all 20 focused pass 1 tests failed first and passed after their fix; `test_pickaxe*.py` 583 tests OK (skipped=223); full suite 3817 tests (count mirror synced to 3817); `proof_ledger.py --check` clean; `queue_check.py` OK; `maintain.py --write --ack-source --tests 3817` and `--check --tests 3817` clean; map copies byte-identical. **0 Studio Play frames.**

### Studio Play checklist owed on TahaLaptop (no frames captured; all TEST ONLY)

- [ ] Equip the pickaxe and stand idle: it rests over the right shoulder (handle behind the torso, head up/back/right), no Output errors, print `[Pick] carry ready: pickaxe slung over the right shoulder unless swinging`.
- [ ] Walk, run and jump while carrying: the pickaxe stays slung on the shoulder (the carry target does not gate on movement).
- [ ] Click once: the pickaxe comes off the shoulder into the right fist before contact frame 7 (7/30 s), straight down; second click left diagonal; third click right diagonal; one seam hit per click; bare hand does nothing.
- [ ] After the swing ends (`HG_SwingDone` true): the pickaxe returns to the shoulder within the 0.2 s blend, no snap.
- [ ] On each valid hit: 12 hot sparks fly outward for about 0.38 s; a brief warm impact frame (0.06 s, at most 3 per second) flashes and lighting values restore; a camera-facing slash arc lingers and fades over about 1.0 s, tilted -25 degrees on left diagonal and +25 degrees on right diagonal.
- [ ] Put the pickaxe away, die and respawn: the grip pose restores, carry attributes clear, and any slash, sparks or impact frame disappear; no stale carry pose on the new rig.
- [ ] Interrupt rapid hits (faster than 3 per second) to confirm the impact frame cap and that lighting returns to its base values.
- [ ] Mobile/performance check: no per-hit `Instance.new`, no `Trail`, `PointLight` or `Attachment` on the pickaxe, print `[Juice] feel ready: ...`, steady frame rate.
