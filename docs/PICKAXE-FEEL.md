## 2026-12-19 23:15 CST (Saturday) - pickaxe feel pass 116 225 unused modules classified (TEST ONLY)

- **Pass 116 closed (TEST ONLY, docs only, 0 Studio Play frames).** `docs/UNUSED-MODULES.md`: all 225 `UNUSED` modules from the Pass 114 module audit sorted by real file evidence into 125 loaded directly by Studio as scripts with a known place, 59 used only by tests, 4 reached by a name string at runtime, and 37 truly unreferenced. The 37 split into 7 old copies of live files, 12 leftover experiments and 18 parked helpers. No deletion, no move, no rename, no player source change. Only `scripts/luau_audits.py` gains one warning line with the count; exit code is unchanged and the 5 known movement parse faults and 5 module faults stay for the owner.
- **Owner row:** `docs/OWNER-DECISIONS.md` row 29 `UNUSED-SET` asks whether a later pass should remove only the safest 12 leftover experiments. Recommendation A: remove only those 12 after a fresh check; keep the 206 must-stay files (125 Studio scripts, 59 test assets, 4 runtime name strings, 18 parked) and keep the 7 old copies for now. Summary is now 29 decisions: 16 plain fault fixes, 5 needs your call, 8 taste choices; 26 open needs an answer; block work now 14; can wait 12.
- **Checks and proof:** 20 fail-first rounds in `captures/pickaxe-feel-pass116/logs/fail-first.txt` then 20 OK in `captures/pickaxe-feel-pass116/logs/tests.txt`; `scripts/luau_audits.py` run shows `UNUSED WARNING: 225 modules nothing requires; see docs/UNUSED-MODULES.md (warning only, not a failure)` and still ends `LUAU AUDITS FAIL` (known faults); proof `captures/pickaxe-feel-pass116/`; 20 `pickaxe feel pass 116` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check` `QUEUE OK`; count mirror `11338`; merged fresh origin main keeping both sides; `docs/PARSE-AUDIT.md` and `docs/MODULE-AUDIT.md` count mirrors 11338. Movement, mine, Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. Fresh origin was fetched and merged before start at `a54cb8bf2` with no new origin commits then; fresh origin fetch and merge before push recorded in the close-out below.

# Pickaxe feel and look job

Date: 18 Dec 2026. Lane: Buffy. Status: code and tests only, 0 Studio Play frames.
Real Play proof is owed on TahaLaptop.

Master stopped numbered pickaxe test passes after pass 53 (closed at `a32955c19`). Pass 54 was
redirected to the real pickaxe feel and look work; it is not a guard-only pass.

## What changed

### 1. Shoulder rest with the right arm holding the handle

`projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and the byte-identical map copy
`projects/hidden-gems/Client/PickaxeCarry.luau`:

- The right arm now poses through `Right Shoulder.C0` only. No `Right Shoulder.Transform`,
  no R15, no direct `Handle.CFrame` write.
- The hand holds the grip in front of the right shoulder. The shaft lies on the right
  shoulder top. The head sits just above and behind the shoulder.
- The pose is active while standing idle, walking, running, sprinting and jumping. It does
  not gate on movement state.
- While a swing is active (`HG_SwingFrameNow` or `HG_ComboPhase == "active"`), carry does
  not write `Right Shoulder.C0`; `PickaxeSwing` owns the shoulder for the swing. When the
  swing stops, carry blends the arm and pickaxe back to the shoulder rest.
- Detach, death and reset restore both `HGGrip.C0` and the base `Right Shoulder.C0`.

### 2. Visible slash on every swing

`projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and the byte-identical map
copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau`:

- Watches `HG_ComboPhase`. When it becomes `"active"` at swing start, it draws the slash arc
  at the pickaxe head (or in front of the root if the handle is missing).
- The slash uses the existing pooled arc and `CONFIG.slashSeconds = 1.0`, so it lingers
  about one second and fades out.
- A hit still draws sparks, chips, flash, impact frame and sound at the contact point. The
  slash is not drawn twice for the same swing.
- Camera shake stays opt-in through `/shake` (`HG_CamShake`). No automatic screen shake.
  No heavy glow or new asset was added.

### 3. Impact on ore nodes too

`projects/hidden-gems-beta/src/server/PhysicalMining.luau` and the byte-identical map copy
`projects/hidden-gems/Server/PhysicalMining.luau`:

- The ore-node hit branch now fires the `Impact` remote to the player and nearby players,
  with the face point and hit colour. Ore nodes now get the same light spark/chip burst as
  seams.
- Seam hits keep the existing `Impact` path.

### 4. Existing pickaxe rules kept

- One hit per click.
- Repeating three-swing pattern: down, left diagonal, right diagonal (`PickaxeClip`).
- Bare hand does nothing.
- Upright in the right fist with the head above and forward while swinging.
- Light hits and breaks.
- Protected `Pickaxe.luau` was not edited. No map, movement, HUD, lighting, card or NPC
  file was touched. Boofy's 13 read-only files and `SAVE-LOCK.md` were not touched. No save
  and no publish.

## Research summary: The Forge and comparable Roblox mining games

Full notes are in `docs/FORGE-PICKAXE-RESEARCH.md` and `docs/PICKAXE-FEEL-RESEARCH.md`.

- The Forge (Roblox): left click tap is one swing; optional hold-to-mine loops swings.
  Mining is stat-driven (mining speed, mining power, luck). Rocks are HP boxes with a
  minimum power gate. The exact animation frames and hitbox are not published.
- Comparable Roblox mining games use a Tool with `Activated`, a debounce or animation gate
  for one hit per swing, a contact marker at the hit frame, and a client-to-server hit
  event. Stock R6 has no elbow or wrist joint, so the arm swing is shoulder rotation only.
- Feel guidance: short anticipation, clear contact, follow-through, body weight, light
  impact feedback on every hit, and no automatic camera shake for mining. A slash crescent
  usually lasts 0.15 to 0.4 s; Master asked for about one second, so the arc lingers 1.0 s.
- What fits our R6 three-swing pattern: keep the locked 20-frame clip and contact frame 7,
  keep one hit per click, show the slash on every swing (not only on a hit), keep the
  impact light (sparks, chips, short flash), and keep camera shake opt-in. The shoulder
  rest uses the existing `HGGrip` and `Right Shoulder` Motor6D `C0` joints only.

## Tests run (repo side, TEST ONLY)

- `python3 -m unittest scripts.test.test_pickaxe_feel_look -v`
- `python3 -m unittest scripts.test.test_pickaxe_feel_weight -v` (new timing and arc pins)
- `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py'`
- `python3 -m unittest discover -s scripts/test -p 'test_r6*.py'`
- Map copies checked byte-identical with `cmp`.

Last run on 18 Dec 2026: `test_pickaxe_feel_weight.py` 6 tests OK; focused pickaxe suite
1395 tests OK (211 skipped); R6 suite 72 tests OK (7 skipped); map copies byte-identical.

## Swing weight pass (18 Dec 2026)

Code only, 0 Studio Play frames. This pass makes the three swings read heavier and cleaner
without changing the contact point or the one-hit-per-click rule.

- **Timing kept on the 20-frame, 30 fps clip (0.667 s).** Wind-up frames 0-4 (0.133 s),
  fast strike frames 4-7 (0.100 s), contact frame 7 at 0.233 s, contact hold frames 7-9
  (2 frames, 0.067 s), follow-through frames 9-12 (0.100 s), settle frames 12-15 (0.100 s),
  recover frames 15-20 (0.167 s). Contact frame 7 and follow frame 12 are unchanged.
- **Hold and settle keys.** Each `STRIKES` row now has a hold key at frame 9 that repeats the
  contact pose, and a settle key at frame 15 that lifts the pick a little before the last
  five frames return to rest. Stage 1 settle is pitch -18, roll 0, elbow -35, waist 18;
  stage 2 roll +18; stage 3 roll -18. Wrist keys are 9 = 10 and 15 = 8. `PATTERN_HOLD_FRAMES`
  is `{ 2, 2, 2 }` and `CONTACT_HOLD_FRAMES = 2`.
- **Direction-matched slash arcs.** `PickaxeJuice.ARC_DIRECTION` adds tilt -14 and side
  -0.28 for the left diagonal, tilt +14 and side +0.28 for the right diagonal, and a small
  lift of 0.06. The existing -25/+25 stage tilt and -3/+3 extra tilt stay, so the diagonals
  read stronger. The arc still lingers 1.0 s, and the impact burst stays at the contact
  point and light, with no automatic screen shake.
- **What was matched.** The Forge publishes no exact swing frames; its public pages confirm
  tap = one swing, optional hold-to-mine, and stat-driven damage. Comparable Roblox game-feel
  guidance gives wind-up 80-200 ms, light hitstop 35-50 ms, and follow-through 300-800 ms.
  This pass matches the short low forward chop with a 133 ms wind-up, 100 ms strike, 67 ms
  contact hold (light/medium hitstop range), 100 ms follow-through, 100 ms settle and 167 ms
  recover. The hold is visual only; server damage still lands once at contact frame 7.

## Tier look pass (18 Dec 2026)

Code only, 0 Studio Play frames. This pass makes the pickaxe itself and its tier
upgrades read at a glance in the hand, without changing the grip, the shoulder rest,
the three-swing pattern, the one-hit-per-click rule, or the light slash and impact.

### Research note: The Forge and comparable mining games

- The Forge's public wiki describes the Stone Pickaxe as a dark-grey stone pick on a
dark-brown wooden stick, the Bronze/Copper pick as a copper head on a medium-brown
stick with a copper pommel, the Iron pick as a rough metal head on a light-brown
handle with black rope near the bottom, the Gold pick as a golden head on a brown
stick with a golden pommel, and the Uranium pick as green with spikes. Later picks
(Lightite, Prismatic) use white-blue glow or rainbow crystal. The Forge publishes no
exact tier colour values.
- Comparable Roblox mining packs make each tier read by a larger or more detailed
head and by a clear material colour: wood is simple, stone is chunky grey, copper is
the first metal, iron is stronger grey metal, and later tiers add trim or spikes.
- Our constraint is the dim hazy mine. This pass keeps the same grounded idea but
  drops bright gold, purple and neon. Gold becomes worn ochre, crystal becomes pale
  blue-grey, obsidian becomes charcoal, and uranium becomes sage grey-green.

### What changed per tier

`PickaxeTiers.LOOK` holds the eight rows. `Tools.build` calls `applyPickaxeLook`
after `Pickaxe.build`, so the look is on the real Tool before it reaches the hand.
The mesh keeps its borrowed template and head shape. The pass tints the mesh
`SurfaceAppearance.Color` (or the fallback part colour) and adds three low-poly trim
blocks welded to `Handle`: a grip wrap, a head collar and a pommel cap. The trim is
sized for the fitted handle, so it lines up after `Pickaxe.fit` scales the mesh to
3.3 studs. The trim adds 3 block parts (36 triangles); the mesh triangle count is
unchanged.

| Tier | Mesh | Tint | Trim / wrap | Read in hand |
| --- | --- | --- | --- | --- |
| Wood | starter | warm oak `188,154,112` | dark wood `104,78,52` / leather `86,64,44` | simple warm wooden starter |
| Stone | starter | cool stone grey `148,152,150` | slate `92,98,100` / dark cord `70,72,70` | clear grey stone head, not wood |
| Copper | steel | muted copper `176,116,78` | dark copper `120,78,54` / dark leather `78,58,44` | first metal, warm copper |
| Iron | steel | cool iron `142,148,152` | dark iron `86,92,98` / charcoal `62,64,68` | stronger cool grey metal |
| Gold | titanium | worn ochre `176,148,92` | dark ochre `118,96,58` / dark brown `74,60,42` | muted ochre, no bright gold |
| Crystal | titanium | pale blue-grey `132,156,164` | slate blue `78,102,112` / dark blue-grey `54,68,76` | pale crystal, no neon |
| Obsidian | obsidian | charcoal `54,58,64` | slate `82,90,98` / near-black `38,40,44` | flat dark charcoal, no purple or gold |
| Uranium | void | sage grey-green `132,148,126` | dark sage `78,94,78` / dark olive `56,64,54` | flat sage, no neon |

- Obsidian and uranium set `flat = true`: the cloned mesh's `SurfaceAppearance` is
  removed and the mesh uses `Slate` with the tint colour. This drops the purple and
  gold from the old obsidian/void textures and keeps the dim hazy look.
- Wood and stone share the starter mesh; copper and iron share steel; gold and
  crystal share titanium. The tint and trim make each pair read apart.
- The upright right-fist grip, `HGGrip` Motor6D, shoulder rest, one hit per click,
  three-swing pattern, bare-hand rule, light slash and light impact are unchanged.

### Tests run (tier look pass)

- `python3 -m unittest scripts.test.test_pickaxe_tier_look -v` -> 8 tests OK.
- `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py'` -> 1403 tests OK (211 skipped).
- `python3 -m unittest discover -s scripts/test -p 'test_r6*.py'` -> 72 tests OK (7 skipped).
- BETA and map copies byte-identical for `PickaxeTiers.luau` and `Tools.luau`.

### Play check for the tier look

1. Hold each tier in the right fist and on the shoulder rest. The head and trim
   stay on the handle and do not float or clip the hand.
2. Wood reads warm wood; stone reads a clear grey stone head; copper reads warm
   copper; iron reads cool grey metal; gold reads muted ochre; crystal reads pale
   blue-grey; obsidian reads dark charcoal; uranium reads sage grey-green.
3. No tier shows bright gold, purple or neon in the dim hazy mine.
4. The grip wrap, head collar and pommel cap sit on the handle and follow the swing
   and the shoulder rest.
5. The swing, slash and impact still feel the same as the weight pass.

## Progression

Code and tests only, 18 Dec 2026. No save, no publish, 0 Studio Play frames.

- **Stone stays 250 Shards + 20 Glimmer.** The ladder is still `PickaxeLadder.rows`; every rung rises
  geometrically with no flat step: Shards 0, 250, 650, 1600, 3800, 9000, 21000, 48000 (about 2.29 to 2.60
times per rung), Glimmer 0, 20, 45, 100, 220, 500, 1200, 3000 (2.18 to 2.50 times). The top two rungs climb
  faster in Glimmer than Shards, so the rare end stays tied to cut seam cores. `Config.economy.pickPrice`,
  `PickaxeTiers` and the market still read the ladder; no second price table exists.
- **A better pickaxe breaks seams visibly faster.** `PhysicalMining.strike` scales the points each blow takes
  with the pick: Wood 1, Stone 1 plus a heavy second blow, Copper/Iron 2, Gold/Crystal 3, Obsidian/Uranium 4;
  the old third-blow power hit stays for long seams and ore nodes. On a 3-hit seam Wood takes 3 clicks, Stone
  2, and Copper and above 1. On a 12-hit rich vein the clicks fall 12, 7, 5, 5, 3, 3, 3, 3, and the ladder gap
  still shortens from 0.900 s to 0.703 s, so each rung is faster or equal in clicks and sooner in time. The
  client float number still reads the server's recorded points (`1` or `2`) and `PickaxeJuice.hitPoints`
  mirrors the same heavy-blow rule.
- **Higher-tier seams need higher tiers.** Cavern `TIERS` now put Dark at Stone (pick 2) and the Vault at
  Copper (pick 3), and `SeamRush.PICK` mirrors that for rich veins. Both `PhysicalMining.strike` and
  `MiningService.onPrompt` also raise the requirement from the seam's own `SeamTier` (Dark 2, Vault 3) and
  grade (`Config.economy.pickByGrade`: grade III Copper, IV Iron, V Gold), so a grade III-V seam refuses a
  lower pick even if its row carries Pick 1. The refusal text names the needed pick as before.
- **Bare hand does nothing.** `PhysicalMining.strike` refuses a bare hand before cooldown, seam lookup or any
  effect, and the client swing gate still blocks a bare-hand arm swing.
- **Tests:** `scripts/test/test_pickaxe_progression.py` pins Stone 250/20, the no-flat price curve, the higher
  Glimmer at the top, tier clicks and clicks on a 3-hit and 12-hit seam, the tier and grade gates, bare-hand
  refusal and BETA/map parity. Existing focused pickaxe suite stays green (1414 tests, 211 skipped);
  BETA/map copies of changed shared and server files are byte-identical.

## Before Play check

Self-review on 18 Dec 2026 found and fixed three real issues before the TahaLaptop Play test:

1. **Shoulder rest geometry was wrong.** The old grip point was 0.69 studs away from the
   stock R6 hand, so the pickaxe floated out of the hand. The shaft also crossed the head
   block and the arm crossed the torso. The rest pose now uses the real stock R6 hand point:
   the right arm points forward at shoulder height, the hand holds the grip at
   `(1.5, 0.5, -1.32)` in torso space, the shaft lies on the right shoulder top at about
   `(1.5, 1.05, 0)`, and the head sits above and behind the shoulder at about
   `(1.5, 1.62, 1.37)`. The shaft stays right of the head block (`x > 1`), so it does not
   cross the head or the left side of the torso. Strafe side lean is clamped to `-0.06..0.06`
   so the arm does not clip the torso on a hard strafe.
2. **Swing start snapped.** `PickaxeSwing` reset `Right Shoulder.C0` to the stock rest pose
   in one frame, so the arm dropped from the shoulder rest before the swing. It now remembers
   the pose at swing start and blends to the swing pose over 0.1 s. The return after the swing
   still blends through `PickaxeCarry` over its normal weight blend.
3. **Swing-start slash sat on the shoulder.** At the first swing frame the pickaxe is still
   on the shoulder, so the slash arc appeared behind the shoulder. The swing-start slash now
   sits in front of the character at chest height; the handle head is only a fallback.

The slash still lingers about 1 second and clears on stop. The impact effect still fires
only on a real hit (seam or ore node) and stays light: sparks, chips, short flash, no
screen shake unless `/shake` is on.

## Integration check before Play

Read-only check on 18 Dec 2026, code only, 0 Studio Play frames. Protected `Pickaxe.luau` was
read and not edited.

- **Tool build and grip**: `Tools.luau` calls `Pickaxe.build`; protected `Pickaxe.luau` builds
the Tool and `HGGrip` Motor6D on `Right Arm` to `Handle`. `Pickaxe.grip` sets `GripC0` and
`GripC1`. It does not call carry, swing or juice, and it does not need to.
- **Equip and carry**: `PickaxeClient.luau` is a `BetaClient` LocalScript. On `Tool.Equipped`
it calls `fit`, `PickaxeSwing.attach`, `PickaxeSwing.idle`, then `PickaxeCarry.attach`. On
`Unequipped` it calls `PickaxeSwing.detach` and `PickaxeCarry.detach`. `PickaxeCarry` also
attaches on load if the pickaxe is already in the character.
- **Swing**: `MineLifeClient.luau` hooks `Tool.Activated` and the `HG_Swing` input. On a click
it publishes `HG_ComboPhase = "active"` and calls `PickaxeSwing.play`, which runs
`PickaxeSwing.playR6`. The swing writes `Right Shoulder.C0` at `Character + 10`.
- **Slash**: `PickaxeJuiceClient.luau` is a `BetaClient` LocalScript, so it runs in Play
without a require. It watches `HG_ComboPhase` on the character and draws the slash on the
change to `"active"`. It also binds the `Impact` remote for sparks, chips and flash.
- **Impact**: `PhysicalMining.luau` fires the `Impact` remote for seam hits and for ore-node
hits. `MineLifeClient` sends the `Swing` remote at the contact frame, and the server runs
`PhysicalMining.strike`.
- **Writer order for `Right Shoulder.C0`**: `MoveFeel` at `Character + 1` skips the right
shoulder when a Tool is carried; `PickaxeSwing` at `Character + 10` owns the shoulder during
a swing; `PickaxeCarry` at `Character + 13` owns the shoulder rest and skips the write while
`HG_SwingFrameNow` or `HG_ComboPhase == "active"`. `StancePoseRunner` at `Character + 11`
writes only `RootJoint`, `Neck` and the hips. `MoveStride` at `Character + 12` writes only
the hips. `MovePoseRunner` writes no joint `C0`. No other player script writes
`Right Shoulder.C0` each frame.
- **Missing wiring found and fixed**: `PickaxeClient.bindTool` attached carry for a pickaxe
that was already in the character at bind time, but it did not attach the swing first. On
that path `PickaxeSwing.attach` could run later from the delayed fit after carry had posed
the shoulder, so the rest anchor could capture the carry pose instead of the stock R6 base.
`bindTool` now fits the tool, records `equippedChar`, attaches the swing, idles the swing,
then attaches carry, in the same order as `Tool.Equipped`.
- **Other pickaxe files**: `PickaxeClip.luau` is pure clip data; `PickaxeTiers.luau` is pure
tier data; `PickaxeIK.luau` is a disabled R6 stub that returns nil; `ToolUse.luau` calls
`PhysicalMining.strike` for the pickaxe. No protected `Pickaxe.luau` change is needed.

## Play checklist for TahaLaptop

Use one real Play session. One real proof is enough. Look at these and correct by eye:

1. **Shoulder rest, idle**: hold the pickaxe and stand still. The right arm holds the handle
   in front of the right shoulder. The shaft lies on the right shoulder top. The head is just
   above and behind the shoulder. The pickaxe is not floating behind the back or pointing
   sideways, and the shaft does not cross the head or the left side of the torso.
2. **Shoulder rest, walk**: walk forward. The pickaxe stays on the shoulder and does not
   jump to the hand.
3. **Shoulder rest, sprint**: sprint. The pickaxe stays on the shoulder with the arm still
   holding the handle.
4. **Shoulder rest, jump**: jump and land. The pickaxe stays on the shoulder in the air and
   on landing.
5. **Swing start and return**: click once. The pickaxe comes off the shoulder into the right
   fist in front. The strike is fast, the pick holds on contact for a short beat, then
   settles back to the shoulder rest. Repeat three clicks and check the down, left diagonal,
   right diagonal pattern.
6. **Slash linger**: each swing leaves a visible slash arc. The left and right diagonals
   tilt and sit a little to the swing side. It stays visible for about one second, then fades
   out. It is light and clean, with no heavy glow and no screen shake. Check a swing that
   misses a rock too.
7. **Impact at hit**: hit a rock seam and an ore node. A small spark/chip burst appears at
   the contact point, with no screen shake.
8. **Rules**: one hit per click; bare hand does nothing; the pickaxe stays upright in the
   right fist with the head above and forward while swinging; light hits and breaks still
   work.
9. **R6 check**: the rig is stock R6. Only joint `C0` moves. No `Right Shoulder.Transform`
   and no R15.

If the shoulder rest angle or the arm pose looks wrong in Play, adjust
`PickaxeCarry.SHOULDER_GRIP` and `PickaxeCarry.SHOULDER_HEAD_DIR` in `PickaxeCarry.luau`
and copy the file to `projects/hidden-gems/Client/PickaxeCarry.luau`.

## What Master needs to know

- Nothing in this job required editing protected `Pickaxe.luau`.
- Real Play proof on TahaLaptop is still owed. The repo-side tests cannot prove the look.
- The shoulder rest uses the stock R6 arm, which has no elbow. The hand reaches the grip in
  front of the chest; the arm is straight. If Master wants a bent elbow, that needs a rig
  change and is outside this job.

## Studio Play arm-follow bug fix (18 Dec 2026)

Code, tests and docs only. `TEST ONLY`, 0 Studio Play frames, no save and no publish. Fix commit
`2d14acdb3`. BETA and map copies of `PickaxeCarry.luau`, `PickaxeClient.luau` and
`PickaxeSwing.luau` stay byte-identical.

### Root cause

`PickaxeCarry.step` kept writing `HGGrip.C0` every frame (the pickaxe moved) while the
`Right Shoulder.C0` write was skipped or reset to base (the arm stayed still):

- `resolve` and `attach` required `Torso:FindFirstChild("Right Shoulder")` with exact
  `Part0 == Torso` and `Part1 == Right Arm`. A live R6 shoulder that did not match left
  `st.shoulder = nil`, while the `HGGrip` write still ran.
- `carryShoulderC0` returned `nil` when the captured base C0 was already posed (horizontal
  arm rest vector, `|vy| < 0.05`), so the step wrote the stock base every frame.
- `PickaxeCarry` and `StancePoseRunner` both bound at `Character + 11`; Swing could capture a
  carry-posed shoulder as its rest anchor; and a late-replicating `HGGrip` skipped the
  `fitDone`-gated Carry retry.
- Studio did not hold fixed main: deploy notes show sweep 19's 2558-line `PickaxeCarry`
  (103821 bytes) or sweep 21's pass 54 copy (106763 bytes) versus pass 56 112568 bytes and
  fixed main 2814 lines / 115474 bytes, sha256
  `e2f456f53aa33e693002f9e2110db9090ba235d4b02d73f2eb69cc5fc7571ce5`.

### Fix

- `findRightShoulder` prefers the direct child with matching parts, then searches
  `character:GetDescendants()` for a `Right Shoulder` Motor6D, then accepts a same-named
  Motor6D even when part refs are incomplete. `resolve` and `attach` use it.
- `canonicalShoulderC0` / `canonicalShoulderC1` hold stock R6 values. `restShoulderBase`
  accepts only a true rest C0; any posed base captured from carry or swing is rebuilt from
  canonical stock R6, so the carry target is always finite and the arm follows the grip.
- If no shoulder exists yet, `step` restores `HGGrip` and keeps the pickaxe in the right hand
  instead of sliding it alone.
- `PickaxeCarry.RENDER_PRIORITY` moves to `Character + 13` (after Swing `+10`, Stance `+11`,
  MoveStride `+12`). `PickaxeSwing.attach` and `playR6` use canonical stock R6 when the
  anchor is missing or posed.
- `PickaxeClient.retryCarry` calls `PickaxeCarry.attach` at `+0.05 s` and `+0.35 s` after
  equip and binds, without the `fitDone` gate.

Only `Right Shoulder.C0` moves for the arm; no `Right Shoulder.Transform`, no R15, no
`Handle.CFrame`; protected `Pickaxe.luau` untouched. The arm holds and follows the pickaxe in
rest, walk, run, jump and swing, and the pickaxe stays in the right hand through `HGGrip`.

### Tests run for the fix (repo side, TEST ONLY)

- Failing-first `python3 -m unittest scripts.test.test_pickaxe_carry_arm_follow`:
  `Ran 6 tests`, `FAILED (failures=6)`.
- After fix: `Ran 6 tests`, `OK`; focused pickaxe suite:
  `Ran 1476 tests in 0.923s`, `OK (skipped=211)`.
- BETA/map copies byte-identical for the three files; Luau analyzer found no syntax errors.

### Studio Play check owed (TahaLaptop, after guardian pushes the three files)

1. Rest: right arm holds the pickaxe in front of the chest, pickaxe follows the arm.
2. Walk, run and jump: the arm keeps following the pickaxe; the pickaxe never floats or moves alone.
3. Swing: the arm swings the pickaxe from the stock rest shoulder; the pickaxe stays in the right hand.
4. Output: no Carry or Swing errors; R6 only, joint C0 only.

## Pass 54 feel and look pass (18 Dec 2026)

Code, tests and SVG frame mockups only. `TEST ONLY`, 0 Studio Play frames, no save and no
publish. Fix commit `42452d7bb`. Proof mockups are under `captures/pickaxe-feel-pass54/`:
`shoulder-rest-frames.svg`, `slash-linger-frames.svg`, `impact-frames.svg`,
`ore-vs-seam-impact.svg`, plus `round-01..12/proof.md` and the failing-first log.

### Shoulder rest while not swinging (PickaxeCarry.luau)

Five additive motions in `feelPose` make the shoulder hold read alive while the pickaxe rests
on the right shoulder and the right hand holds the handle. They never gate on movement state.

- Idle: `IDLE_REST_ROLL = 0.010` at `IDLE_REST_RATE = 0.9` Hz rolls the head gently on the
  shoulder with the existing idle lift and drift.
- Walk: `WALK_REST_SWAY = 0.014` counter-sways the head opposite each step so the shaft stays
  planted on the shoulder.
- Run: `RUN_REST_BOB = 0.020` lifts the pick with the sprint stride.
- Jump: `AIR_REST_ROLL = 0.018` tucks the head a little outward in the air.
- Landing: `LAND_REST_ROLL = 0.014` settles the head back onto the shoulder.

The pose still uses R6 `Right Shoulder.C0` only; no `Right Shoulder.Transform`, no R15, no
`Handle.CFrame` write. Carry still skips the shoulder write while `HG_SwingFrameNow` or
`HG_ComboPhase == "active"` and blends back on `HG_SwingDone`.

### Lingering slash on every swing (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCoreGlow = 0.22` adds a brighter centre band inside the 7-part arc, like a slash core
  line.
- `slashLeadGlow = 0.18` glints the first segment of the sweep so the leading edge reads at
  swing start.
- `swingSlashSide = 0.28` moves the swing-start slash to the stage side: left diagonal starts
  left, right diagonal starts right, down stays centre.
- The arc still uses `slashSeconds = 1.0`, fades out, draws once per swing, and adds no Trail,
  aura or Attachment on the tool. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `impactStar = true`: one pooled slot with two crossed Neon bars at the contact point,
  `impactStarSeconds = 0.14`, `impactStarSize = 0.9`, `impactStarWidth = 0.12`. Star roll
  varies from the clock so repeated hits do not look stamped. This is a short star flash and
  does not re-enable the old 1.6-stud bloom ball (`CONFIG.flash` stays `false`).
- `dust = true`: four pooled SmoothPlastic blocks, `dustSeconds = 0.36`, `dustSize = 0.22`,
  grey-brown `150/138/122` with a little hit colour, drifting out and up then fading.
- Ore nodes: `oreImpactStarScale = 1.2` and `oreImpactStarWarm = 0.35` make ore-node stars
  slightly larger and warm gold `255/214/120`; seams keep the normal star. Both still fire
  the server `Impact` remote with the contact point and hit colour.
- `soundLayer = true`: after the main pooled hit tick, a second pooled tick plays at
  `soundLayerDelay = 0.035` s, volume x0.55 and pitch x1.35 on the same sound id. No new asset.
- Existing sparks (12), chips (12), impact frame 0.06 s with centre bar 0.14 s, rate cap 3/s,
  floating numbers and banner stay. Camera shake stays opt-in through `/shake`.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

The Forge's critical mining weak spot (white glowing spot or shiny crack marks, about 2x
damage), boulder layers shedding as durability drops, and ten-second node respawn; ParticleFX
Studio's mining hit layer stack (star flash, sparks, chips, dust puff, gold flecks on ore) and
random rotation tip; FlipFX slash layers (arc, thin bright core, debris, impact) and impact
frame layers (flash, silhouette, freeze, burst, shake; keep under a quarter second); R6 run
bounce and counter-motion notes; and layered impact sound guidance. Sources are listed in the
research doc.

### Tests run for pass 54 (repo side, TEST ONLY)

- Failing-first run on the 12 new tests: `Ran 12 tests`, `FAILED (failures=12)`.
- `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass54_round*.py'`:
  `Ran 12 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1446 tests`, `OK (skipped=211)`.
- BETA and map copies byte-identical for `PickaxeCarry.luau`, `PickaxeJuice.luau` and
  `PickaxeJuiceClient.luau`; Luau analyzer found no syntax errors in the three BETA files.
- Twelve `pickaxe feel pass 54` `TEST ONLY` ledger rows; one Central-time `FROM: BUCK` heading
  on `BOARD-BUFFY.md`.

### Play check for pass 54 by eye (owed on TahaLaptop)

1. Stand idle with the pickaxe: the pick head on the right shoulder has a small slow roll,
   not a stiff freeze and not a float off the shoulder.
2. Walk: the head counter-sways gently with the steps while the shaft stays on the shoulder.
3. Sprint: the pick bobs with the run stride; the hand still holds the handle.
4. Jump and land: the head tucks clear in the air and settles back on the shoulder on landing.
5. Swing once as down, left and right: the slash has a brighter core line and a small leading
   edge glint; the left and right swings start their slash a little to the swing side; it
   still lingers about one second and fades out. A swing that misses also shows the slash.
6. Hit a seam and an ore node: a short star flash and dust puff join the sparks, chips,
   impact frame, floating number and hit sound. The ore node star reads warmer and a little
   bigger than the seam star. The hit sound has a short second tick.
7. Check that no heavy white ball flash returns (the old bloom ball stays off), camera shake
   stays off unless `/shake` is on, and the hash check is still light enough to read the seam.
8. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform` and no R15.

## Pass 55 feel and look pass (18 Dec 2026)

Code, tests and SVG frame mockups only. `TEST ONLY`, 0 Studio Play frames, no save and no
publish. Fix commit `f9fcead64`. Proof mockups are under `captures/pickaxe-feel-pass55/`:
`shoulder-rest-pass55.svg`, `slash-pass55.svg`, `impact-ring-pass55.svg`,
`ore-vs-seam-ring-pass55.svg`, plus `round-01..12/proof.md`, `failing-first.log`,
`focused-pass55.log` and `focused-pickaxe.log`.

### Shoulder rest in all five states (PickaxeCarry.luau)

Five added motions in `feelPose` sit on top of pass 54. They never gate on movement state and
still write R6 `Right Shoulder.C0` only.

- Idle: `IDLE_REST_NOD = 0.008` at `IDLE_REST_NOD_RATE = 1.3` Hz adds a slower nod harmonic to
  `headLift` with the existing idle roll.
- Walk: `WALK_REST_TIP = 0.010` tips the head with each step (`walkWave`).
- Run: `RUN_REST_SWAY = 0.022` counter-sways `side` opposite the sprint stride.
- Jump: `AIR_REST_LIFT = 0.024` lifts `headLift` a touch in the air so the head clears the shoulder.
- Landing: `LAND_REST_DIP = 0.012` dips `lift` once on landing so the pick settles.

### Lingering slash (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashRimGlow = 0.14` brightens the outer ends of the 7-part arc so the crescent rim reads clean
  alongside the pass 54 core band and leading-edge glint.
- `swingSlashLift = 0.10` starts the swing-start slash 0.10 studs higher; `swingSlashForward = 0.18`
  starts it 0.18 studs further forward. Stage-side offset 0.28 stays.
- The arc still lasts `slashSeconds = 1.0`, fades out, draws once per swing, and adds no Trail,
  aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `impactRing = true`: one pooled flat Neon disc (`HG_HitRing`, cylinder facing the camera). It
  starts at 0.24 scale, grows to `impactRingSize = 1.5` over `impactRingSeconds = 0.20` and fades
  out, after `impactRingDelay = 0.03` s so flash and star read first.
- Ore nodes: `oreImpactRingScale = 1.15` makes the ring 1.15x larger and `oreImpactRingWarm = 0.25`
  mixes it toward gold `255/214/120`; seals keep the warm-white ring `255/238/196`.
- `dustLift = 0.08` raises the dust puff direction so the four puffs lift as they drift out.
- `soundTail = true`: a third pooled hit tick plays at `soundTailDelay = 0.075` s, volume x0.28 and
  pitch 0.78, rounding off the main tick and the pass 54 higher tick. No new audio asset.
- Old 1.6-stud bloom ball stays off (`CONFIG.flash = false`); sparks (12), chips (12), impact
  frame 0.06 s with bar 0.14 s, rate cap 3/s, floating numbers and banner stay. Camera shake
  stays opt-in through `/shake`.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

Game8 and Beebom details on The Forge critical weak spots (shiny cracks or white glowing spot,
2x damage, changes each smash, times out on a miss or pause); RoClicks "Anatomy of an impact"
timeline and stagger cause/effect rule, including the 0.2 s thin shockwave disc; ParticleFX
ore-mining ring and forward slash placement; DevForum hit-effect thread. Sources are listed in
the research doc.

### Tests run for pass 55 (repo side, TEST ONLY)

- Failing-first on the 12 new tests: `Ran 12 tests`, `FAILED (failures=12)`.
- `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass55_round*.py'`:
  `Ran 12 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1458 tests`, `OK (skipped=211)`.
- BETA and map copies byte-identical with `cmp`; Luau analyzer found no syntax errors in the three
  BETA files.
- Twelve `pickaxe feel pass 55` `TEST ONLY` ledger rows; one Central-time zone-less `FROM: BUCK`
  heading on `BOARD-BUFFY.md`.

### Play check for pass 55 by eye (owed on TahaLaptop)

1. Idle: the pick head on the right shoulder nods slowly with the existing roll, not stiff and not
   floating off the shoulder.
2. Walk and sprint: the head tips with the steps and sways opposite the stride while the shaft
   stays on the shoulder and the hand still holds the handle.
3. Jump and land: the head lifts clear in the air and dips once as it settles on landing.
4. Swing as down, left and right: the slash crescent has clean rim edges and the swing-start slash
   sits a little higher and further forward; it still lingers about one second and fades out, with
   one slash per swing even on a miss.
5. Hit a seam: the short shockwave disc grows from the contact point about 30 ms after the star
   flash, dust lifts as it drifts, and the hit sound has a short lower tail after the first tick.
6. Hit an ore node: the ring is a little larger and warmer than the seam ring, and the star and
   dust read richer than seam hits.
7. Check that the old white bloom ball stays off, camera shake stays off unless `/shake` is on,
   and the seam hash check is still light enough to read.
8. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform` and no R15; one hit per
   click; bare hand refused.

## Pass 56 feel and look pass (18 Dec 2026)

Code, tests and SVG frame mockups only. `TEST ONLY`, 0 Studio Play frames, no save and no
publish. Fix commit `e67ea5e2f`. Proof mockups are under `captures/pickaxe-feel-pass56/`:
`shoulder-rest-pass56.svg`, `slash-pass56.svg`, `impact-crack-pass56.svg`,
`ore-vs-seam-crack-pass56.svg`, plus `round-01..12/proof.md`, `failing-first.log`,
`focused-pass56.log` and `focused-pickaxe.log`.

### Shoulder rest in all five states (PickaxeCarry.luau)

Five added motions in `feelPose` sit on top of passes 54 and 55. They never gate on movement
state and still write R6 `Right Shoulder.C0` only.

- Idle: `IDLE_REST_TWIST = 0.006` at `IDLE_REST_TWIST_RATE = 0.55` Hz adds a slow twist on `bend`
  so the pick head drifts, not just rolls.
- Walk: `WALK_REST_LAG = 0.012` lags the shaft a touch behind each step on `back`.
- Run: `RUN_REST_LEAN = 0.018` braces the head forward on `bend` with each sprint step.
- Jump: `AIR_REST_DRIFT = 0.020` trails the head back a touch in the air on `headBack`.
- Landing: `LAND_REST_REBOUND = 0.010` rolls the head through the landing settle on `bend`.

### Lingering slash (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashTipGrow = 0.16`: the leading slash segment stretches up to 16% longer so the tip reads
  longer on the swing side.
- `slashClearance = 0.08`: the arc sits 0.08 studs toward the camera so it clears the seam face.
- `slashHitLift = 0.08`: hit slashes sit 0.08 studs higher at chest height.
- `slashTailDelay = 0.020`: trailing segments wait up to 20 ms longer before they fade, so the
  tail lingers. The arc still lasts `slashSeconds = 1.0`, fades out, draws once per swing and
  adds no Trail, aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `impactCrack = true`: one pooled two-bar Neon fresh-crack glint (`HG_HitCrack`) writes itself
  on from 35% to full length over `impactCrackSeconds = 0.18`, after `impactCrackDelay = 0.02`
  s so the flash and star read first. It sits in the pool integrity check and look reset.
- Ore nodes: `oreImpactCrackScale = 1.15` makes the crack 1.15x larger and `oreImpactCrackWarm = 0.30`
  mixes it toward gold `255/214/120`; seams keep the warm-white crack `255/244/220`.
- `sparkFall = 0.22`: the end point of each spark drops 0.22 studs, so sparks arc and fall
  instead of flying flat.
- Hit order stays staggered: flash and star, dust, fresh crack at +20 ms, shockwave ring at
  +30 ms, sparks and chips, impact frame, hit sound. The pass 55 ring, dust lift and layered
  sound stay. Old 1.6-stud bloom ball stays off (`CONFIG.flash = false`); camera shake stays
  opt-in through `/shake`.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

ParticleFX Pickaxe Mining Hit layer stack (fresh-crack strokes write on and off, 14-puff dust
burst, pale gold flash, white hit star, 34 sparks fall with gravity, 12 rock chips and 16 grit);
Cobo Makes Games / Mytheria rock-break frame rules (final hit bigger, short dust puff, shadow
shrinks over 0.2 s, rubble pile, separate text lanes, hit plus break sound on the final blow);
The Forge boulder health, layer shedding, ore reveal past halfway, white sparkle break read and
10 s respawn; RoClicks residue stage and cause/effect stagger. Sources are in the research doc.

### Tests run for pass 56 (repo side, TEST ONLY)

- Failing-first on the 12 new tests: `Ran 12 tests`, `FAILED (failures=12)`.
- `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass56_round*.py'`:
  `Ran 12 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1470 tests`, `OK (skipped=211)`.
- BETA and map copies byte-identical with `cmp`; twelve `pickaxe feel pass 56` `TEST ONLY` ledger
  rows; one Central-time zone-less `FROM: BUCK` heading on `BOARD-BUFFY.md`.

### Play check for pass 56 by eye (owed on TahaLaptop)

1. Idle: the pick head on the right shoulder drifts with a slow twist plus the existing roll and
   nod, not stiff and not floating off the shoulder.
2. Walk and sprint: the shaft lags a touch behind the steps and the head braces forward on the
   sprint stride while the shaft stays on the shoulder and the hand holds the handle.
3. Jump and land: the head trails slightly back in the air and rolls back through the landing
   settle.
4. Swing as down, left and right: the leading slash tip reads longer, the arc clears the seam
   face toward the camera and sits a little higher; the tail lingers a touch longer; it still
   lasts about one second, fades out, and draws one slash per swing even on a miss.
5. Hit a seam: a short fresh-crack glint writes itself on about 20 ms after the star flash,
   between the dust and the shockwave ring; sparks arc and fall before they fade.
6. Hit an ore node: the fresh-crack glint is a little larger and warmer gold than the seam
   glint, matching the warmer ore star and ring.
7. Check that the old white bloom ball stays off, camera shake stays off unless `/shake` is on,
   and the seam hash check is still light enough to read.
8. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform` and no R15; one hit per
   click; bare hand refused.

## Pass 57 feel and look pass (18 Dec 2026)

Code, tests and docs only. `TEST ONLY`, 0 Studio Play frames, no save and no publish. Fix commit
`b296b0d49`. BETA and map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` are byte-identical.

### Base check first (known-good build before passes 54-56)

- `test_pickaxe_feel_pass57_base.py` runs first and passes on the known-good base `2e66876ad`:
  the movement files (`MoveFeel`, `MoveStride`, `MovePoseRunner`, `Locomotion`, `StancePoseRunner`,
  `PlayerMoves`, `MovePose`, `MoveClip`, `MovementClips`) match the pre-feel hashes; protected
  `Pickaxe.luau` is unchanged.
- The arm-follow fix `2d14acdb3` stays intact: descendant R6 shoulder lookup, canonical stock
  R6 C0/C1 fallback for posed bases, grip restore when the shoulder is absent, Carry at
  `Character + 13`, late `HGGrip` retries, Swing canonical anchor.
- Pickaxe hold constants are unchanged (`CARRY_OFFSET`, `CARRY_HEAD_DIR`, `SHOULDER_GRIP`,
  `SHOULDER_HEAD_DIR`, `SHOULDER_PIVOT`, `SHOULDER_ARM_LENGTH = 1.4115`); the stock R6 rest hand
  reaches the grip line, the pickaxe stays in the right hand through `HGGrip` in idle, walk,
  run, jump, landing and swing, and the 20-frame / contact frame 7 / three-swing clip is unchanged.
- Render order stays Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. MoveFeel still
  skips the right shoulder when a Tool is carried; Stance and MoveStride do not write the shoulder.

### Shoulder rest motion (PickaxeCarry.luau)

Five additive motions on top of passes 54-56 in `feelPose`; they never gate on movement state:

- Idle: `IDLE_REST_SWAY = 0.004` at `IDLE_REST_SWAY_RATE = 0.37` Hz sways the shoulder rest sideways.
- Walk: `WALK_REST_ROLL = 0.012` rolls the pick head with each step.
- Run: `RUN_REST_CUSHION = 0.014` dips the rest on foot contact.
- Jump: `AIR_REST_PITCH = 0.014` pitches the pick head back a touch in the air.
- Landing: `LAND_REST_SETTLE = 0.010` adds a small second settle bounce.

Still `Right Shoulder.C0` only; no `Right Shoulder.Transform`, no R15, no `Handle.CFrame` write.

### Lingering slash (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashTipFlare = 0.12`: the leading slash tip gets thicker as well as longer.
- `slashTiltJitter = 5`: each slash tilts a few degrees from the clock so repeats do not look stamped.
- `slashLeadHeat = 0.14`: the leading tip mixes further toward hot colour.

The arc still lasts `slashSeconds = 1.0`, fades out, draws once per swing and adds no Trail,
aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `impactCrackBranch = true` and `impactCrackBranchScale = 0.55`: a third short pooled bar forks
  off the fresh crack glint (`HG_HitCrack` pool is 3 bars).
- `impactCrackWhite = 0.18`: the crack core mixes toward white so it reads against dark rock;
  ore keeps the warmer gold mix and 1.15x scale.
- `chipFall = 0.24`: rock chips drop toward the floor as they fly out.
- `breakImpactScale = 1.25`: the breaking blow scales both the crack glint and the shockwave
  ring, set around `onImpact` with `state.impactBreaking` and reset in `clearLook`.
- Old 1.6-stud bloom ball stays off (`CONFIG.flash = false`); camera shake stays opt-in through
  `/shake`; hit order stays flash/star, dust, crack, ring, sparks/chips, frame, sound.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

The Forge critical weak spot (appears after a few hits, shiny crack/white glow, moves each hit,
critical 2x-3x normal, does not bypass Mine Power), boulder layers and ore reveal past halfway,
drop preview and reset/reroll, multi-rock positioning, plus ParticleFX slash placement and R6
locomotion counter-motion notes. Sources are in the research doc.

### Tests run for pass 57 (repo side, TEST ONLY)

- Base check on current main: `python3 -m unittest scripts.test.test_pickaxe_feel_pass57_base`
  -> `Ran 3 tests`, `OK`; focused movement tests `test_move_pose`, `test_move_stride`,
  `test_move_pose_runner`, `test_locomotion_owner` -> `Ran 62 tests`, `OK`.
- Failing-first on the 12 new pass 57 tests before applying the patch: `Ran 12 tests`,
  `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass57*.py'`
  -> `Ran 15 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1491 tests in 1.946s`, `OK (skipped=211)`.
- BETA and map copies byte-identical with `cmp`; Luau analyzer found no syntax errors; 13 `pickaxe feel pass 57`
  `TEST ONLY` ledger rows; one Central-time zone-less `FROM: BUCK` heading on `BOARD-BUFFY.md`.

### Play check for pass 57 by eye (owed on TahaLaptop)

1. First check the arm-follow fix in Studio: right arm holds and follows the pickaxe in rest,
   walk, run, jump, landing and swing; the pickaxe stays in the right hand and never floats.
2. Idle: the pick head on the right shoulder sways slowly side to side with the roll, nod and twist.
3. Walk and run: the head rolls with each step and cushions on run foot contact; shaft stays on
   the shoulder and hand holds the handle.
4. Jump and land: the head pitches back a touch in the air and adds a small second settle bounce
   on landing.
5. Swing as down, left and right: the leading slash tip looks thicker and hotter, each repeat
   tilts a little, the arc still clears the seam and lingers about one second.
6. Hit a seam: the fresh-crack glint forks a short branch and has a whiter core; chips drop as
   they fly out.
7. Hit an ore node: the forked crack is larger and warmer gold, matching the warmer star and ring.
8. Break a seam or node: the breaking blow pops a larger crack and wider shockwave ring.
9. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; one hit per
   click; bare hand refused; old bloom flash off; camera shake only with `/shake`.

## Pass 58 feel and look pass (18 Dec 2026)

Pass 58 adds 12 small feel/look changes on top of passes 54-57, in byte-identical BETA and map
copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and `PickaxeJuiceClient.luau`. It keeps the
known-good base hold and arm-follow fix, R6 only, joint `C0` only, no `Right Shoulder.Transform`,
no R15, and no movement changes. TEST ONLY, 0 Studio Play frames.

### Shoulder rest while idle, walking, running, jumping and landing

- `IDLE_REST_BREATHE = 0.007` at `IDLE_REST_BREATHE_RATE = 0.72` Hz: a slow lift breath on top
  of idle roll, nod, twist and sway (`lift += sin(t * 0.72) * 0.007`).
- `WALK_REST_DIP = 0.008`: the pick head dips a little on each foot plant
  (`lift -= abs(walkWave) * 0.008`).
- `RUN_REST_TIP = 0.012`: the pick head tips back a touch on each run stride
  (`back += sprintWave * 0.012`).
- `AIR_REST_TUCK = 0.016`: in the air the pick tucks lower to clear the shoulder
  (`lift -= air * 0.016`).
- `LAND_REST_TIP = 0.008`: on landing the pick head tips forward through the settle
  (`headLift += sin(land * pi) * 0.008`).

All five are guarded, additive terms in `PickaxeCarry.feelPose`; the carry still never gates on
movement state, and the right hand stays on the grip with the shaft on the shoulder.

### Lingering slash (about 1 s, one per swing, fades out)

- `slashCoreHeat = 0.10`: the centre band of the arc warms toward the hot colour as it lingers.
- `slashTailLift = 0.07`: the trailing edge lifts slightly (`arc.CFrame + (0, (1 - t) * lift, 0)`).
- `slashTailThin = 0.10`: trailing segments taper thinner while they linger.

The arc still lasts `slashSeconds = 1.0`, fades out, draws once per swing and adds no Trail,
Aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes

- `impactStarTilt = 12`: the star flash bars tilt 12 degrees so repeated hits look hand-struck.
- `dustDrift = 0.18`: dust puffs drift wider as they fade.
- `chipSpin = 40`: rock chips spin 40 degrees on the way out while they drop.
- `soundBreak = true`, `soundBreakDelay = 0.115`, `soundBreakVolume = 0.22`,
  `soundBreakPitch = 0.62`: the breaking blow adds a short low knock after the trailing tick,
  set with `state.impactBreakHit` around `hitSound()` and reset in `clearLook`.

Existing layers stay: star flash, forked fresh crack, shockwave ring, dust, falling sparks and
chips, impact frames, layered hit sound; ore keeps the warmer 1.15x crack/star/ring read. Old
bloom ball stays off (`flash = false`); camera shake stays opt-in through `/shake`.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

The Forge Critical Mining weak points (shiny cracks appear after hits, 2x damage, vanish after
a few seconds or a miss), ParticleFX Ore Mining Hit layer timing (0.9 s, 27 frames at 30 fps,
8 layers staggered 0-0.06 s: star, flash, ring, 34 falling/bouncing sparks, 10 tumbling rock
chunks, 4 gold nuggets with glints, 8 dust puffs), ParticleFX hit-effect tips (one-tenth of a
second read, random rotation, sound with effect, Z offset), and the MiningSystem showcase
(elastic squash, tumbling debris, shake) with URLs in the research doc.

### Tests run for pass 58 (repo side, TEST ONLY)

- Base check on current main: `python3 -m unittest scripts.test.test_pickaxe_feel_pass58_base`
  -> `Ran 3 tests`, `OK`; focused movement tests `test_move_pose`, `test_move_stride`,
  `test_move_pose_runner`, `test_locomotion_owner` -> `Ran 62 tests`, `OK`.
- Failing-first on the 12 new pass 58 tests before applying the patch: `Ran 12 tests`,
  `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass58*.py'`
  -> `Ran 15 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1506 tests`, `OK (skipped=211)`.
- BETA and map copies byte-identical with `cmp`; Luau analyzer found no syntax errors; 13 `pickaxe feel pass 58`
  `TEST ONLY` ledger rows; one Central-time zone-less `FROM: BUCK` heading on `BOARD-BUFFY.md`.
  Proof logs and SVG frame mockups are under `captures/pickaxe-feel-pass58/`.

### Play check for pass 58 by eye (owed on TahaLaptop)

1. First check the arm-follow fix in Studio: right arm holds and follows the pickaxe in rest,
   walk, run, jump, landing and swing; the pickaxe stays in the right hand and never floats.
2. Idle: the pick head on the right shoulder rises and falls slowly with the breath on top of
   the roll, nod, twist and sway.
3. Walk: the head dips a little at each foot plant; shaft stays on the shoulder, hand on handle.
4. Run: the head tips back a touch on each stride and still cushions on contact.
5. Jump and land: the pick tucks slightly lower in the air and tips forward through the landing
   settle.
6. Swing as down, left and right: the arc core warms, the trailing edge lifts and thins as it
   lingers about one second, one slash per swing and none added on a hit mid-swing.
7. Hit a seam: the star flash tilts, dust drifts wider, chips spin as they drop, the forked crack
   and ring still fire; impact frame and layered tick still read.
8. Hit an ore node: the warm gold 1.15x star/crack/ring read still stands out from a seam hit.
9. Break a seam or node: a short low knock arrives just after the trailing tick, and crack/ring
   pop wider.
10. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; one hit per
    click; bare hand refused; old bloom flash off; camera shake only with `/shake`.

## Pass 89 two-seam slot recycling, bad stage data, long-session cache and speed (19 Dec 2026)

Pass 89 hardens the pass 88 seam state for many seams and a long session. Full pass doc: `docs/PICKAXE-FEEL-PASS89.md`. Fix commit `4853381b1`. TEST ONLY, 0 Studio Play frames, no save, no publish. Count mirror after merge is 11158.

- `seamSlotOwner` drops the old seam state and cue when a slot recycles for C; returning to A reads A's real stage.
- Bad stage data clamps or falls back through pcall; a normal stage jump clamps to one stage ahead; break or Spent keeps stage 3.
- `pruneSeamCaches` drops gone, idle over 20 s and far over 40 studs seams; `clearLook` clears all caches and listeners.
- `watchSeamStage` listens to Stage, DamageStage and StageName; an INTACT reset mid-look clears weak spot, stage and cue.
- No parts per hit; sound pool stays three; reset listeners disconnect on drop and reset.
- 20 new fail-first tests (failed first 10 failures and 10 errors; after fix 20 OK); focused pickaxe 2101 OK (skipped=227); movement 65 OK; count mirror 9509. Proof `captures/pickaxe-feel-pass89/`.

## Pass 88 seam stage cues, clearing, per-face state and one sound per click (19 Dec 2026)

Pass 88 makes the seam cues track the seam's own damage stage. Full pass doc: `docs/PICKAXE-FEEL-PASS88.md`. Fix commit `eb216702c`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- `seamStageNow` reads `Stage`, `DamageStage` then `StageName` (INTACT 0, CRACKED 1, CHIPPED 2, BROKEN 3), with `Spent` or a break hit at 3.
- Crack, ring, dust, weak spot, break shade and hit sound scale with the stage; a seam near breaking reads stronger.
- Two cue slots and `seamSlotIndex` keep two seam faces separate in the same frame.
- Stage drop, stage 0, a miss leaving the seam, `clearLook`, respawn and rejoin clear old seam cues and stage memory.
- One hit sound per click, break knock once, ore once; echo returns before sound or cue.
- 20 new fail-first tests (failed first 17 failures and 3 errors; after fix 20 OK); focused pickaxe 2081 OK (skipped=227); movement 65 OK; count mirror 9449. Proof `captures/pickaxe-feel-pass88/`.

## Pass 87 one click, one hit look and event order (19 Dec 2026)

Pass 87 maps the server Impact order and fixes doubled or missing looks. Full pass doc: `docs/PICKAXE-FEEL-PASS87.md`. Fix commit `0b1ac7e8b`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Server writes `MineStr`, `LastHitPoints` and `Stage` before the normal Impact, then sends a breaking Impact for a break click; `CorePop` is banner only.
- The normal Impact now detects a breaking click from `Spent` or `MineStr >= Hits`, so the breaking hit gets the strong look once.
- Late break echoes and trailing normal events are dropped with `lastBreakShown`; release clears it.
- Number follows this click's `LastHitPoints`, falls back with a break clamp, and ore still shows 1.
- 20 new fail-first tests (failed first 16 failures and 4 errors; after fix 20 OK); focused pickaxe 2061 OK (skipped=227); movement 65 OK; count mirror 9409. Proof `captures/pickaxe-feel-pass87/`.

## Pass 86 screen layers, respawn lifetime, hidden GUI and pool cleanup (19 Dec 2026)

Pass 86 checks the screen layers and their lifetime. Full pass doc: `docs/PICKAXE-FEEL-PASS86.md`. Fix commit `c6f5bb8f6`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- HG_Juice uses DisplayOrder 4 and sibling z-order, under HUD 5, menus 6 and 7, TalkBox 41, doors 55 and cards 60; no Boofy layer changed.
- Own ScreenGui survives respawn (ResetOnSpawn false); a destroyed own GUI is rebuilt once with hit bar and flash; only HG_Juice is touched.
- Disabled or missing own GUI fails quietly with no red error and no writes; effects return after re-enable.
- Number hosts stay two, slash slots stay fixed, and a rebuild destroys old pool parts; no pile over a long session or rejoin.
- 20 new fail-first tests (failed first 11 failures and 9 errors; after fix 20 OK); focused pickaxe 2041 OK (skipped=227); movement 65 OK; count mirror 9349. Proof `captures/pickaxe-feel-pass86/`.

## Pass 85 panel wrapper safety, number cleanup, spread zones and stat-rule match (19 Dec 2026)

Pass 85 hardens the pass 84 code. Full pass doc: `docs/PICKAXE-FEEL-PASS85.md`. Fix commit `157a7775b`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Panel wrappers call the original first inside pcall, pass args and returns, rethrow errors, clear once after success, never stack, and restore originals when idle.
- clearNumberPool keeps a newer same-frame hit, bumps tokens before cancel, and clearLook still clears all.
- Six screen pixel offsets plus world spread keep numbers inside a 320 px phone screen, out of the centre bar band and above the hotbar.
- Ore hits show 1; hitNumberPoints matches the real server progression for picks 1-8 and break hits.
- 20 new fail-first tests (failed first 13 failures and 7 errors; after fix 20 OK); focused pickaxe 2021 OK (skipped=227); movement 65 OK; count mirror 9269. Proof `captures/pickaxe-feel-pass85/`. Stale pass 84 round08/19 refreshed.

## Pass 84 hit number accuracy, spread, cleanup and feedback strength (19 Dec 2026)

Pass 84 covers hit number and hit look accuracy. Full pass doc: `docs/PICKAXE-FEEL-PASS84.md`. Fix commit `da1a99813`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Hit number now replays the server stat rule from pre-hit MineStr and pick tier (picks 1-8, all three swings), so a stale LastHitPoints from the previous hit never overrides it.
- Six spread offsets (`NUMBER_SPREAD`) fan rapid seam and ore numbers apart; `clearNumberPool()` clears tweens, labels, hosts and the spread counter; HUD panel open hooks clear numbers mid-number.
- Plain miss on air and bare hand show no hit bar, flash or number; break bar and flash read stronger; ore bar runs a touch longer than seam; phone cap 0.62 still holds.
- `numberOrigin()` keeps numbers inside a 320 px wide screen with a 24 px phone margin; phone floor 32 and desktop 26/34 stay.
- 20 new fail-first tests (failed first 14 failures and 6 errors; after fix 20 OK); focused pickaxe 2001 OK (skipped=227); movement 65 OK; count mirror 9209. Proof `captures/pickaxe-feel-pass84/`. `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched.

## Pass 83 phone edges: shared flag agreement, touch memory and rotation (19 Dec 2026)

Pass 83 tests and hardens the pass 82 phone code. Full pass doc: `docs/PICKAXE-FEEL-PASS83.md`. Fix commit `a4418d2c5`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- `phoneNow()` in Carry and Juice now requires touch and a phone viewport (short side 480 or both sides 900); small non-touch desktop windows are not phones, phones are caught in landscape, and touch tablets stay non-phone. Juice reads `HG_PickCarryPhone` first so both agree mid-swing.
- Carry latches `st.phone` while `HG_ComboPhase == "active"` and recomputes after idle; rotation mid-carry re-rests smoothly through the eased `C0` lerp.
- Juice applies the hit number floor 32 to every hit number, records the pass 82 floors and caps in `PHONE_LAYOUT`, and keeps desktop values unchanged.
- Touch memory: second finger ignored, focus loss clears memory, lost touch clears after 0.75 s, stale touch cleared before the drag guard in `swingSlash` and the watcher, no stuck drag flag.
- Stale pass 82 threshold tests refreshed (`round02`, `round03`, `round09`, `round10`). 20 new fail-first tests (failed first 15 failures and 5 errors; after fix 20 OK); focused pickaxe 1981 OK (skipped=227); movement 65 OK; count mirror 9149. Proof `captures/pickaxe-feel-pass83/`.

## Pass 82 phone touch: small screen layout, touch drag guard, clean first tap (19 Dec 2026)

Pass 82 covers the phone player: touch input, drag and hold safety, and small screen layout. Full pass doc: `docs/PICKAXE-FEEL-PASS82.md`. Fix commit `1e4e0da9c`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Carry and Juice add `phoneNow()` (touch and viewport checks); Carry reports `HG_PickCarryPhone` and scales the shoulder rest closer on a phone; Juice raises the hit number floor, adds a slash radius and thickness floor, and caps flash transparency, tint, scale and hit bar width on a phone.
- Juice touch handlers track one input and an 18 px drag clears swing arming and frame memory; `swingSlash` and the frame watcher return on drag; touch end, clearLook, release and spawn clear drag memory.
- Touch input path lives in read-only `MineLifeClient.luau` and HUD files; faults there (panel opened between touch begin and end, release swings on touch up, HUD tap swallow) are documented in the pass doc and not edited.
- 20 new fail-first tests (failed first 18 failures and 2 errors; after fix 20 OK); focused pickaxe 1961 OK (skipped=227); movement 65 OK; count mirror 9089. Proof `captures/pickaxe-feel-pass82/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

## Pass 81 swing timing: one arc per swing, combo resets to swing one (19 Dec 2026)

Pass 81 covers the timing feel between the click, the swing and the hit. Full pass doc: `docs/PICKAXE-FEEL-PASS81.md`. Fix commit `310aba9d5`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Carry teleport and swing cancel clear the cancel fields and send `HG_PickSwingReset`; idle carry reports stage one; fresh attach starts stage one; reset sends `HG_PickSwingReset`.
- Juice shares `swingFrameNow` for the watcher, swing-start arc and hit look, keeps `impactFrame` and `slashFrame`, marks the fallback slash done, and ignores idle frames and clears frame memory.
- A fresh frame arcs once only when the combo is active and a prior frame exists; dropped forward frames do not double the arc; late early frames count fresh. Reset watcher, idle phase, spawn and release clear the timing memory.
- 20 new fail-first tests (failed first 17 failures and 3 errors; after fix 20 OK); focused pickaxe 1941 OK (skipped=227); movement 65 OK; count mirror 9029. Proof `captures/pickaxe-feel-pass81/`. `PickaxeJuice.luau` untouched. Cooldown and pattern timer stay in `MineLifeClient` and `PickaxeClip`; tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

## Pass 80 every tier: exact tier key mapping, real tier name, bare hand silent (19 Dec 2026)

Pass 80 covers every pickaxe tier in the feel and juice code. Full pass doc: `docs/PICKAXE-FEEL-PASS80.md`. Fix commit `b66be46fc`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Tier ids from `Shared/PickaxeLadder`: wood, stone, copper, iron, gold, crystal, obsidian, uranium. Carry `TIER_KEYS` and `tierKeyFor` match exact strings only, no default and no lowercasing; `step` reports `HG_PickCarryTier` from the tool tier key or nil; `clearAttributes` clears it.
- Juice `tierKeyOf` and `tierKeyInHand` match exact keys; `pickNow` maps only an exact key to its ladder index; `profileNow` uses the tier's own profile row with a `Color3` glow and a safe fallback; `swingSlash` returns before the done flag on a bare hand or unknown tier, so no swing arc plays and nothing prints; `bindTool` prints the exact tier key or unknown; `releaseTool` clears it.
- Tier look per tier: arc, hit bar, impact flash and break boost run for all eight tiers; glow stays valid and bright; dark hint stays on obsidian and uranium only. One hit per click and the three-stage pattern stay unchanged.
- 20 new fail-first tests (failed first 16 failures and 2 errors; after fix 20 OK); focused pickaxe 1921 OK (skipped=227); movement 65 OK; count mirror 8989. Proof `captures/pickaxe-feel-pass80/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

## Pass 79 tool and tier switching: swaps, Backpack equips, destroy and quick re-equip (19 Dec 2026)

Pass 79 covers switching between tools and tiers. Full pass doc: `docs/PICKAXE-FEEL-PASS79.md`. Fix commit `578b36def`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Carry swaps: `attach` drops the old tool stray right grip before detach, drops a stale grip on the new tool, and clears Backpack pickaxe flags before the new state starts. A late old-tool unequip on the same character clears only the old tool and the child loop skips the active `st.tool`. `detach`, `reset` and the `step` parent guard drop stray grips before restore.
- Juice swaps: `bindTool` clears break flags and calls `clearLook()` when binding a different pickaxe; `clearLook` cancels the hit frame tween before the bar tween; a non-pickaxe tool or late pickaxe removal releases stale juice; `watchDestroy` keeps one `Destroying` connection per tool and releases a destroyed pickaxe once; the initial character loop binds only pickaxes and swaps clean.
- 20 new fail-first tests (failed first 18 failures and 1 error; after fix 20 OK); focused pickaxe 1901 OK (skipped=227); movement 65 OK; count mirror 8929. Proof `captures/pickaxe-feel-pass79/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

## Pass 78 review: live break cues, swing frame reset, teleport and seat, removal cleanup (19 Dec 2026)

Pass 78 is a review pass over passes 73-77 notes. Full pass doc: `docs/PICKAXE-FEEL-PASS78.md`. Fix commit `46180166d`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Break cues live again: `onImpact` cleared `impactBreaking` before the slash and impact frame, so pass 69-73 break slash boosts and the pass 77 break frame hold 1.15 never ran. A local `breakingHit` re-raises the flag around both.
- Rapid clicks: a new `HG_SwingFrameNow` watcher resets `swingSlashDone` on a fresh frame; `lastSwingFrame` clears on look reset and release.
- Cleanup: tool-left-character impact calls `clearLook`; `releaseTool` clears break flags; removed character and leaving player clear tool and hit look.
- Carry: teleport over 60 studs and Seated state clear air, fall and land; a disabled tool detaches with stray grip clear; `restore` clears cancel fields; `reset` clears Backpack pickaxe flags.
- 20 new fail-first tests (failed first 14 failures and 4 errors; after fix 20 OK); focused pickaxe 1881 OK (skipped=227); movement 65 OK; count mirror 8909. Proof `captures/pickaxe-feel-pass78/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

## Pass 77 swing arcs, impact holds, carry equip cycle and cancels (19 Dec 2026)

Pass 77 tightens the feel the owner judges in Studio Play. Full pass doc: `docs/PICKAXE-FEEL-PASS77.md`. Fix commit `4cb291eea`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Arcs: swing and arc keys must match; `arcSide` and `tiltDeg` follow the sweep sign; lead and tail clamp inside `radius * 1.05` of the centre; `startFade` guards destroyed arcs and pcall play; a reused slot hides old arcs at once.
- Impact: break frame hold 1.15 and ore bar hold 1.12 strengthen those cues; bar cleanup uses the full boosted bar plus pad.
- Carry: clear blend, head-up and idle-rest flags on detach; spawn and respawn re-attach a pickaxe already in hand via `attachInCharacter` in pcall; mid-jump attach seeds air and wasAir from the Humanoid state; fresh cancel fields; detach and cancel clear `returnHold`; a rapid click frame wins over a stale done flag.
- 20 new fail-first tests (failed first 18 failures and 2 errors; after fix 20 OK); focused pickaxe 1861 OK (skipped=227); movement 65 OK; count mirror 8849 (final merged tree 8889). Proof `captures/pickaxe-feel-pass77/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast and thin edge stay open owner calls.

## Pass 76 guards on the carry blend and cancel handback (19 Dec 2026)

Pass 76 guards the pass 75 blend at its extremes and closes early-cancel and rapid-swing gaps. Full pass doc: `docs/PICKAXE-FEEL-PASS76.md`. Fix commit `07dab79ad`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Exact head-up lift: `headUpClamp` raises Y by `horizontal * minUp / sqrt(1 - minUp^2)`, so the unit axis holds Y >= 0.86 at the first clamp and after the side clearance push.
- State, axis, clearance, grip and shoulder reads are type-guarded; non-finite state offsets read as zero; the final head axis is checked finite; handle X values are clamped to 0.5..2.0.
- Early swing cancel: `wasSwinging` hands weight back clamped to 0..1; shoulder carry wakes over `SHOULDER_WAKE_SECONDS 0.12` so no arm pop.
- Slash and hit bar: token and total-life guards; bar cleanup time guard; `releaseTool` cancels the hit frame tween as well as the bar tween.
- 20 new fail-first tests (failed first 18 failures and 2 errors; after fix 20 OK); focused pickaxe 1841 OK (skipped=227); movement 65 OK; count mirror 8749 (final merged tree 8829). Proof `captures/pickaxe-feel-pass76/`. Content flags stay open: shared CC0 tier silhouette, flat Slate contrast, thin 0.285 stud edge.

## Pass 75 head-up carry blend across states (18 Dec 2026)

Pass 75 answers the player report that the pickaxe still went low at rest and flipped between
head-up and head-down in motion. It blends idle, walk, run, jump, land and windup into one head-up
over-the-shoulder carry, keeps the head clear of cheek, shoulder and torso in every blend pose, and
fixes two swing-effect defects found in review. Full pass doc: `docs/PICKAXE-FEEL-PASS75.md`.
Work is only in byte-identical BETA and map `PickaxeCarry.luau`, `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau`. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no
Trail/Aura/Attachment/new parts, no movement, mine or model edits. TEST ONLY, 0 Studio Play frames,
no save, no publish. Fix commit `39bf171a5`.

- New constants: `FEEL_PASS_75 75`, `REST_HEAD_MIN_UP 0.86`, `BLEND_HEAD_PERTURB 0.05`,
  `STATE_BLEND_SECONDS 0.12`, `SWING_BLEND_SECONDS 0.20`, `HEAD_CLEAR_SIDE 1.02`,
  `HEAD_CLEAR_UP 1.15`, `CARRY_C1_X 1.265`.
- `blendPoseState` smooths lift, back, side, dip, pull, headLift, headBack and bend every frame
  before `carryBasis`; `carryBasis` feeds the state head terms into the head-up axis at 0.05 gain,
  clamps it to Y >= 0.86 and keeps the head end at torso-local x >= 1.02, y >= 1.15.
- `carryShoulderC0` rotates the grip target with the torso like `carryBasis`; `step` eases carry
  weight into the windup over 0.20 s while swinging; new attribute `HG_PickCarryBlend` and print
  `[Carry] feel pass 75 ready: ...`.
- Slash: pass 73 vertical white values kept; `slashLingerCap 1.10` caps the linger; cleanup waits
  `seconds + maxDelay + 0.05` so every arc segment finishes its fade.
- Impact: pass 73 stronger values and break cues kept; the white hit bar now fades for its own
  `barSeconds + 0.03` instead of being hidden when the 0.06 s frame cleanup runs.
- Checks: failing first `Ran 15 tests in 0.030s FAILED (failures=10)`; after fix `Ran 15 tests in
  0.019s OK`; focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`; movement with base
  `Ran 65 tests in 0.264s OK`; count mirror 8729; 13 `pickaxe feel pass 75` TEST ONLY ledger rows;
  proof `captures/pickaxe-feel-pass75/` (16 source SVG frames + notes, not live Play); stale pin
  `test_pickaxe_anim_pass1_round17.py` updated. Content flags stay open: shared CC0 tier silhouette,
  flat Slate contrast, thin 0.285 stud edge; live Play owed on TahaLaptop.

## Pass 74 idle rest matches the head-up hit pose (18 Dec 2026)

Pass 74 responds to the guardian's real Play finding in BETA Studio: standing idle, the pickaxe hung
head-down at rest, while the seam-hit frames showed the head up over the shoulder as Master wants.
The pass makes the live idle rest use the same head-up shoulder read as the hit frames and keeps
pass 73's gait bounds, vertical white slash and stronger impact. Work is only in `PickaxeCarry.luau`
and its tests, in byte-identical BETA and map copies. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement, mine, model,
Tools or protected `Pickaxe.luau` edits. TEST ONLY, 0 Studio Play frames here, no save, no publish.

### Base check first

- `scripts/test/test_pickaxe_feel_pass74_base.py` (lifted from pass 73 base) runs first and passes:
  `Ran 3 tests OK`. v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel
  movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow fix; hold
  constants; clip locks; byte-identical copies.
- Focused movement with the base: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` + base -> `Ran 65 tests OK`.

### 1. Likely cause of the idle head-down hang

- The swing's seam-hit/windup frames show the head up because `PickaxeSwing` drives the R6 Right
  Shoulder C0 (pitch +60 at chamber) over the rest grip C0, which rotates the handle head axis to
  `(0, 0.966, 0.259)` in torso space (up and slightly back over the shoulder).
- The idle carry built its handle axis from a raw world-space sling vector in `carryBasis` and
  wrote the shoulder C0 in the same frame after reading the stale `Right Arm.CFrame`; that let the
  shoulder write and any late engine `RightGrip` weld hold a different C0 at rest than the carry
  target, so idle did not match the head-up hit read.

### 2. Idle rest fix (PickaxeCarry.luau)

- New constants: `FEEL_PASS_74 = 74`, `REST_HIT_PITCH_DEG = 60`, `REST_HIT_ROLL_DEG = 0`,
  `REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit`, `REST_WORLD_UP_MIN = 0.45`.
- `carryBasis` now builds the idle handle in torso space: the rest grip and head direction are
  rotated by `torsoCFrame.Rotation`, the head follows `REST_HEAD_UP` (dot > 0.995 with the hit-pose
  head axis), and if torso tilt drops world Y below `0.45` it falls back to the hit-derived head
  axis `CFrame.Angles(rad(60), 0, 0) * (0, cos45, -sin45)`. Pass 72/73 rest tilt 6, yaw -4, roll -8
  and +4 outward roll stay on top. Head end sits about `(1.77, 3.15, 0.13)`: right of the head
  block, above the shoulder and behind it, clear of cheek and torso.
- `step` keeps the handle world pose fixed when the carry shoulder C0 is written in the same frame:
  after the shoulder write it computes `predictedArm = torso.CFrame * shoulder.C0 * shoulder.C1:Inverse()`
  and left-multiplies `joint.C0` by `predictedArm:Inverse() * st.arm.CFrame` when not swinging.
- `dropStrayRightGrip` destroys any late `RightGrip` Weld/Motor6D under Right Arm, Handle or tool
  during idle/non-swing frames so a default hand weld cannot hold the old C0 over the carry pose.
- `HG_PickCarryIdleRest` and `HG_PickCarryHeadUp` (1 at idle rest) are published each frame; new
  print: `[Carry] feel pass 74 ready: idle rest matches the head-up hit pose in torso space, stray RightGrip cleared, shoulder and arm C0 stay locked on C0`.
- Pass 73 kept: `REST_OUT_DEG 4`, `REST_CLEAR_SIDE 0.04`, `REST_CLEAR_LIFT 0.03`,
  `CARRY_BODY_SIDE_MIN -0.06`, `CARRY_GAIT_SIDE_CAP 0.10`, `CARRY_CAMERA_BACK_MAX 0.08`,
  `CARRY_HEAD_CAP 0.08`; `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` are byte-unchanged
  (slash 0.10/0.06/0.22, impact 0.08/0.18/0.15/0.015).

### Captures, checks and flags (`captures/pickaxe-feel-pass74/`)

- 16 fresh frames, each with `frame.svg` and `note.md`: 4 summary frames (idle 3 angles, idle vs
  hit pose, vertical slash 3 angles, stronger impact) and 12 round frames; `NOTES.md`,
  `LOOK-CHECK.md` and `look-check.svg` added. Frames are source SVG mockups, not live Studio Play;
  live look is owed on TahaLaptop. Pointer doc: `docs/PICKAXE-FEEL-CAPTURES.md`.
- Failing-first 12 round tests `FAILED (failures=12)` before patch; after patch 12 round OK, base +
  12 = `15 OK`; focused pickaxe `Ran 1806 tests OK (skipped=211)`; movement with base `Ran 65 tests
  OK`; BETA/map copies byte-identical; count mirror 8573 (`test_count_mirror` 2 OK);
  `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK.
- Still weird: source mockups only, 0 live Play frames here; live Play look on TahaLaptop and
  guardian push into BETA Studio Edit (byte-verify, no save, no publish) are owed; shared CC0 tier
  silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags
  outside effect scripts. Luau analyzer binary is not on this VM. Main BETA map mine, seams, mine
  lighting, mine mouth and seam colours not touched. `SAVE-LOCK.md`, Boofy's 13 read-only files,
  protected `Pickaxe.luau`, movement and Tools/model untouched.

## Pass 73 feel and look pass (18 Dec 2026)

Pass 73 continues the Master direction polish on main after pass 72 (`fa22cd3de`, merged with
origin `8016e6f4e`). It reviews the idle rest from three camera angles, tightens walk, run, jump
and land carry so the pickaxe stays clear of the body and camera, makes the vertical white slash
a cleaner right-side C arc, and makes the impact pop, frame, bar and hold clearly stronger. Work
is only in `PickaxeCarry.luau`, `PickaxeJuice.luau`, `PickaxeJuiceClient.luau`, their tests and
docs, in byte-identical BETA and map copies. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement, mine or
model edits. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Base check first

- `scripts/test/test_pickaxe_feel_pass73_base.py` (lifted from pass 72 base to the pass 73
  known-good pins) runs first and passes: `Ran 3 tests OK`. v794 baseline hashes unchanged and
  PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected
  `Pickaxe.luau` `153f021c...`; arm-follow fix; hold constants; clip locks; byte-identical copies.
- Focused movement with the base: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` + base -> `Ran 65 tests OK`.

### 1. Idle pose from several camera angles (PickaxeCarry.luau)

- Pass 72 rest values stay (`SHOULDER_GRIP (1.42, 0.32, -0.58)`, arm reach 0.78, head dir
  `(0.08, 0.62, 0.78)`, rest tilt 6 / yaw -4 / roll -8).
- `REST_OUT_DEG = 4` adds a small outward roll after the pass 72 handle matrix, clamped
  -10..+10, so the pick face clears the cheek from front, side and three-quarter views.
- `REST_CLEAR_SIDE = 0.04` and `REST_CLEAR_LIFT = 0.03` move the grip 0.04 right and 0.03 up in
  both carry builders (`carryBasis` and `carryShoulderC0`), keeping the shaft right of the head
  block and torso and the head clear of the shoulder in three-quarter view.
- Frame: `captures/pickaxe-feel-pass73/frames/idle-multi-angle/`.

### 2. Walk, run, jump and land carry clear of body and camera (PickaxeCarry.luau)

- `CARRY_BODY_SIDE_MIN = -0.06`: side offset never pushes toward or across the torso (was -0.12).
- `CARRY_GAIT_SIDE_CAP = 0.10`: tighter side cap after the pass 72 cap so gait offsets stay in a
  right-shoulder lane.
- `CARRY_CAMERA_BACK_MAX = 0.08`: back offset never moves past +0.08 toward the camera (was
  +0.12), so the pick head cannot back into a close third-person camera.
- `CARRY_HEAD_CAP = 0.08`: `headLift`, `headBack` and `bend` are clamped in `carryBasis` before
  the head axis is built, so the head cannot whip far while running, jumping or landing.
- Frame: `captures/pickaxe-feel-pass73/frames/carry-body-camera/`.

### 3. Slash: clean right-side lifted vertical white C from 3 angles (PickaxeJuice, PickaxeJuiceClient)

- New config keys: `slashVerticalRight = 0.10`, `slashVerticalLift = 0.06`,
  `slashVerticalEdge = 0.22`.
- On the camera plane the vertical arc shifts 0.10 studs right and lifts 0.06 studs, so the C
  sits right of the character and runs from head height down past the hip from front, side and
  three-quarter views.
- Outer segments mix a further 0.22 toward pure white after the rim lerp, so both ends of the
  crescent read crisp white next to the pass 72 white core and base. One arc per swing, existing
  7 segments and pools, no Trail/Aura/Attachment/new parts.
- Frames: `slash-3-angles-clean/`, `r07`..`r09`.

### 4. Impact clearly stronger (PickaxeJuice, PickaxeJuiceClient)

- New config keys: `impactStarPunch = 0.08`, `impactFramePop = 0.18`, `impactBarPop = 0.15`,
  `impactHoldAdd = 0.015`.
- Star: pass 72 first/follow pop plus `x (1 + 0.08)` punch = x1.312 on a first hit and x1.215 on
  a follow-up, so the burst reads clearly stronger than mid while follow-ups stay smaller.
- Frame and bar: full-screen impact frame scale is multiplied by 1.18 (clamp 1.8); hit bar width
  and height are multiplied by 1.15 before the bar size is set, so the frame and white bar land
  bolder at the hit point.
- Hold: `impactHoldAdd 0.015` adds to the pass 72 `impactStarHold 0.045`, so the crisp star sits
  about 0.060 s before the fade tween starts; cleanup delay uses the same `starHold`.
- Frames: `impact-stronger/`, `r10`..`r12`.

### Captures, checks and flags (`captures/pickaxe-feel-pass73/`)

- 16 fresh frames, each with `frame.svg` and `note.md`: 4 summary frames (idle 3 angles, slash 3
  angles, stronger impact, body/camera bounds) and 12 round frames; `NOTES.md`, `LOOK-CHECK.md`
  and `look-check.svg` added. Frames are source SVG mockups, not live Studio Play captures; live
  pass 73 look is owed on TahaLaptop, and the guardian is taking real Play frames of pass 72.
- Failing-first 12 round tests `FAILED (failures=12)` before patch; after patch 12 round OK,
  base + 12 = `15 OK`; focused pickaxe `Ran 1791 tests OK (skipped=211)`; movement with base
  `Ran 65 tests OK`; new prints `[Carry] feel pass 73 ready: ...` and `[Juice] feel pass 73
  ready: ...`; count mirror 8558 (`test_count_mirror` 2 OK); `proof_ledger.py --check` clean;
  `queue_check.py` `QUEUE OK`; heading tests OK.
- Still weird: source mockups only, 0 live Play frames here; shared CC0 tier silhouette, flat
  Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags outside effect
  scripts. Luau analyzer binary is not on this VM. Main BETA map mine, seams, mine lighting, mine
  mouth and seam colours not touched. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected
  `Pickaxe.luau`, movement and Tools/model untouched.

## Pass 72 feel and look pass (19 Dec 2026)

Pass 72 is a Master direction pass in four parts, in order: idle shoulder rest, overall carry
look, vertical white slash, and stronger impact. Pass 71 was already on main (`0cf9` head
`6969a6cf2`), so it is kept. Work is only in `PickaxeCarry.luau`, `PickaxeJuice.luau`,
`PickaxeJuiceClient.luau` and their tests, in byte-identical BETA and map copies. R6 only, joint
`C0` only, no `Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement
source edits. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Base check first

- `scripts/test/test_pickaxe_feel_pass72_base.py` (lifted from pass 71 base to the pass 72
  known-good pins) runs first and passes: `Ran 3 tests OK`. v794 baseline hashes unchanged and
  PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected
  `Pickaxe.luau` `153f021c...`; arm-follow fix; hold constants; clip locks; byte-identical copies.
- Focused movement with the base: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` + base -> `Ran 65 tests OK`.
- Old base/look tests that pinned the pre-pass-72 shoulder constants and arm reach were moved to
  the new known-good values or relaxed to the arm-length rule; old round tests stay unchanged.

### 1. Idle pose (PickaxeCarry.luau)

- Before: `SHOULDER_GRIP = (1.5, 0.5, -1.32)`, `SHOULDER_ARM_LENGTH = 1.4115`,
  `SHOULDER_HEAD_DIR = (0, 0.55, 1.32)`. The hand sat far out in front of the chest and the
  shaft was near vertical, so the pickaxe read as held out front instead of resting on the
  shoulder.
- After: `SHOULDER_GRIP = (1.42, 0.32, -0.58)`, `SHOULDER_ARM_LENGTH = 0.78`,
  `SHOULDER_HEAD_DIR = (0.08, 0.62, 0.78).Unit`. Grip fallback paths in both carry builders
  match. Hand now sits near the right shoulder front; the shaft leans up and back over the
  shoulder so the head ends above and behind (about Y +2.13, Z +1.69 from the shoulder pivot).
- New `REST_TILT_DEG = 6`, `REST_YAW_DEG = -4`, `REST_ROLL_DEG = -8`, each clamped +/-15 and
  applied once to the handle matrix before `c1`, so the head tips out slightly and the pick face
  rolls outward instead of twisting.
- Before/after frame: `captures/pickaxe-feel-pass72/frames/idle-before-after/`.

### 2. Overall look while walking, running, jumping and landing (PickaxeCarry.luau)

- Inspected the walk, sprint, air and landing branches in `feelPose`: walk bob 0.035/sway 0.028,
  run bob 0.055/lean 0.06, air tuck 0.10 down/head 0.08, landing settle side 0.008. Offsets were
  allowed to reach side +/-0.25 and back +/-0.20 before render clamps, so combined gait offsets
  could push the pickaxe off the shoulder.
- Added `CARRY_SIDE_CAP = 0.12` and `CARRY_BACK_CAP = 0.12` and clamp `side` and `back` in
  `feelPose` just before the pose return, after every walk/run/jump/land contribution. The base
  shoulder rest now holds in every gait. Nothing else in the pose math looked off enough to
  change in this lane.
- Frame: `captures/pickaxe-feel-pass72/frames/overall-walk-run-jump-land/`.

### 3. Slash: vertical white downward arc (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- New config keys in `PickaxeJuice.CONFIG`: `slashVertical = 1`, `slashVerticalSpan = 0.92`,
  `slashWhite = 0.82`, `slashWhiteCore = 0.55`, `slashWhiteRim = 0.12`.
- In `slash`, vertical mode replaces the flat horizontal bowl with a tall vertical C arc on the
  camera plane: `radial = (cos(theta), sin(theta), 0)` with segment turn
  `theta + pi/2`, so the arc reads top to bottom from front, side and three-quarter views.
  Span is scaled by 0.92 in vertical mode only.
- White: `safeColour` mixes 0.82 toward pure white before stage/hot mixing; the centre band
  mixes 0.55 toward pure white after the warm core mix; the rim gets +0.12 extra white. One arc
  per swing, existing 7 segments and pools, no Trail/Aura/Attachment/new parts.
- Frames: `slash-front-side-three-quarter/`, `r05`..`r09`.

### 4. Impact pop, flash and short hit-stop feel (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- New config: `impactPopBoost = 0.15`, `impactFirstPop = 0.20`, `impactFollowPop = 0.10`,
  `impactStarWhite = 0.25`, `impactBarWhite = 0.50`, `impactStarHold = 0.045`.
- Crisp pop: the impact star size gets `1 + 0.15 + 0.20` = x1.215 on a first hit and
  `1 + 0.15 + 0.10` = x1.125 on follow-ups (`state.hitHeat > 0.04`), readable first vs follow.
- White flash: the star core mixes +0.25 toward pure white after the existing core mix; the hit
  bar mixes 0.50 toward white at the hit point, in world space, no full-screen change.
- Short hit-stop feel: the star stays at full size for 0.045 s before its fade tween starts;
  cleanup delay adds the same hold. No movement code changed.
- Frames: `impact-first-vs-follow/`, `r10`..`r12`.

### Captures, checks and flags (`captures/pickaxe-feel-pass72/`)

- 16 frames, each with `frame.svg` and `note.md`: 4 summary frames (idle before/after, slash
  from 3 angles, impact first vs follow, overall walk/run/jump/land) and 12 round frames.
  `NOTES.md`, `LOOK-CHECK.md` and `look-check.svg` added. Frames are source SVG mockups, not
  live Studio Play captures; live look is owed on TahaLaptop.
- Failing-first 12 round tests `FAILED (failures=12)` before patch; after patch 12 round OK,
  base + 12 = `15 OK`; focused pickaxe `Ran 1776 tests OK (skipped=211)`; movement with base
  `Ran 65 tests OK`; new prints `[Carry] feel pass 72 ready: ...` and `[Juice] feel pass 72
  ready: ...`.
- Still weird: source mockups only, no live Play; shared CC0 tier silhouette, flat Slate on
  obsidian/uranium and thin 0.285 stud CC0 edge remain content flags outside effect scripts.
  Luau analyzer binary is not on this VM. Main BETA map mine, seams, mine lighting, mine mouth
  and seam colours not touched.

## Pass 71 feel and look pass (19 Dec 2026)

Pass 71 answers the pass 70 watch items and adds one visible win: the swing-start slash at
stage 2 and 3 now starts further to its swing side, a little higher and a little further
forward, so each diagonal hit reads wider. It also caps spark reach, white, heat and life, adds
a total stagger ceil, applies the span floor only from stage 2 and holds stage 3 breaking arc
body caps a touch tighter. Changes are in byte-identical BETA and map copies of
`PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged
main). Keeps the known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint
`C0` only, no `Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play
frames, no save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass71_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 71 base -> `Ran 65 tests`, `OK`. Ran on merged origin
  `269e38bd9` (already up to date).

### Pass 70 watch items answered (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashSpanFloorStage = 2`: sets `spanFloor = 0` when `stage < 2` before the span floor max,
  so stage 1 arcs keep their own width and only stage 2/3 use the 0.94 floor.
- `slashBreakStaggerCeil = 0.016`: caps total `stagger` with `math.min` after the breakStagger
  add, so the breaking arc always stays snappy (default 0.012 + 0.004 = 0.016).
- `breakSparkReachMax = 0.35`: caps `breakSparkReach` after `breakSparkReach` (0.30), so the
  shower never looks messy.
- `breakSparkWhiteMax = 0.12`: caps `breakSparkWhite` after `breakSparkWhite` (0.08), so the
  spark core never blows out.
- `breakSparkHotMax = 0.12`: caps `breakSparkHot` after `breakSparkHot` (0.10), so the shower
  never turns orange.
- `breakSparkLifeMax = 0.45`: caps total spark `seconds` after the breakSparkLife multiply
  (0.38 * 1.12 = 0.426 s), so sparks always fade before a fast next swing.
- `slashBreakCenterStage = 0.09` and `slashBreakThickStage = 0.12`: when `stage >= 3`, hold the
  breaking centre fill and thick boost under these caps after the pass 70 caps, so the stage 3
  break arc stays clean.

### Stage 2/3 swing-start slash shifts with the diagonal (PickaxeJuice.luau, PickaxeJuiceClient.luau)

In `pickaxeHeadPoint`; stage 1 and normal hits are identical to pass 70. No new part or tween.

- `swingSlashSideStage = 0.04`: adds 0.04 to `swingSide` when stage >= 2, so stage 2 left and
  stage 3 right starts sit further to their swing side.
- `swingSlashSideCap = 0.38`: caps total `swingSide` with `math.min` after the stage shift, so
  the start slash stays in the swing lane (default 0.28 + 0.04 = 0.32; stage 1 stays 0.28).
- `swingSlashLiftStage = 0.03`: adds 0.03 to `swingLift` when stage >= 2 (0.10 to 0.13), so
  later starts sit a touch higher.
- `swingSlashForwardStage = 0.04`: adds 0.04 to `swingForward` when stage >= 2 (0.18 to 0.22),
  so later starts sit a touch closer to the target.

New print: `[Juice] feel pass 71 ready: spark reach, white, hot and life are capped, span floor
starts at stage 2, stage 3 arc body caps tighter, and stage 2/3 swing-start slash shifts to the
swing side`.

### Captures and look check (`captures/pickaxe-feel-pass71/`)

- One proof frame per change: `frames/r01-span-floor-stage/` .. `frames/r12-break-thick-stage/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the pass 70 watch items and the stage 2/3 swing-start slash shift.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: stage 2/3 swing-start slashes sit clearly to the swing side, higher and
  forward without looking detached from the body; 0.38 side cap keeps them in the swing lane;
  stage 3 break arc stays clean; spark caps keep the break shower warm and tidy and clear
  before the next fast swing. Frames are source-based SVG mockups, not live Studio Play
  screenshots; live look is owed on TahaLaptop. BETA map mine, seams, mine lighting, mine mouth
  and seam colours not touched.

### Tests run for pass 71 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 71 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass71_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass71_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1761 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 71 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 71` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass71/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 71 by eye (owed on TahaLaptop)

1. Swing through stages 1, 2 and 3: check stage 2 and 3 swing-start slashes sit clearly to
   their swing side, a little higher and forward, without looking detached from the body.
2. Break a seam on stage 3: check the arc body and centre stay clean and snappy.
3. Break a seam fast: check the spark shower stays warm and tidy, not orange, and sparks fade
   before the next fast swing.
4. Hit a seam once: check the chip is still a small pitched flake and clears before hit two.
5. Re-check pass 64-70 watch items and the carried-forward content flags.

## Pass 70 feel and look pass (19 Dec 2026)

Pass 70 answers the pass 69 watch items and adds one visible win: the breaking blow now throws a
short spark shower that lifts higher, reaches wider, runs bigger, warmer, whiter and lasts a
little longer than a normal hit. It also adds a stage span floor, break join follows and caps
on the breaking thick, centre fill and extra trail. Changes are in byte-identical BETA and map
copies of `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from
merged main). Keeps the known-good base hold, v794-base carry build and arm-follow fix, R6
only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY,
0 Studio Play frames, no save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass70_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 70 base -> `Ran 65 tests`, `OK`. Ran on merged origin
  `892d6c0f6` which did not touch the pickaxe files.

### Pass 69 watch items answered (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashBreakFollow = 0.015`: when breaking and `leadFollow > 0`, adds 0.015 to `leadFollow`
  before the 0.04 cap, so the wider lead tip stays joined.
- `slashBreakTailFollow = 0.01`: when breaking and `tailFollow > 0`, adds 0.01 to `tailFollow`
  before the 0.03 cap, so the drawn tail stays joined.
- `slashSpanFloor = 0.94`: keeps `span` at least `rad(slashSpanDeg) * 0.94` after all span
  modifiers, so fast stage 3 arcs never read too short.
- `slashBreakThickMax = 0.14`: caps `breakThick` after `slashBreakThick` (0.10) so stage 3
  breaking arcs never look bloated.
- `slashBreakCenterMax = 0.10`: caps `breakCenter` after `slashBreakCenterWidth` (0.08) so the
  arc never smears wide.
- `slashBreakStaggerMax = 0.005`: caps `breakStagger` after `slashBreakStagger` (0.004) so the
  extra trail never feels slow.

### Breaking blow spark shower reads stronger (PickaxeJuice.luau, PickaxeJuiceClient.luau)

In `sparks`; only when `state.impactBreaking == true`, normal hits identical to pass 69. Uses
the same pooled sparks, no new part.

- `breakSparkUp = 0.12`: `up` adds 0.12 after `hitStreakSparkUp`, clamped 1.7, so sparks lift
  higher on the final hit.
- `breakSparkReach = 0.30`: `reach` multiplies by 1.30 after `hitStreakReach`, clamped 6, so the
  shower spreads wider.
- `breakSparkSize = 0.12`: `scale` multiplies by 1.12 after `hitStreakSize` and before
  `spark.Size`, so sparks read a touch bolder.
- `breakSparkHot = 0.10`: spark colour mixes 10% toward `hotColour` after the heat lerp, so the
  shower runs a little warmer.
- `breakSparkWhite = 0.08`: spark colour mixes 8% toward warm white `255,248,232` after the hot
  lift and before transparency 0, so sparks read on dark rock.
- `breakSparkLife = 0.12`: `seconds` multiplies by 1.12 after the seconds check (0.38 s to
  0.426 s), so the shower lingers just enough without feeling slow.

New print: `[Juice] feel pass 70 ready: break joins follow, span floor and break caps keep the
arc clean, breaking blow sparks lift higher, reach wider, run bigger, warmer, whiter and last
a little longer`.

### Captures and look check (`captures/pickaxe-feel-pass70/`)

- One proof frame per change: `frames/r01-break-lead-follow/` .. `frames/r12-spark-life/`, each
  with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md` lists
  all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against `docs/PICKAXE-SHAPE.md`,
  the pass 69 watch items and the breaking blow spark shower.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: breaking spark shower reads stronger than normal hits but not messy or
  orange; sparks still fade before a fast next swing; span floor does not make low-stage arcs
  too wide; extra trail cap keeps the final arc snappy; thick and centre caps keep the arc clean
  at stage 3. Frames are source-based SVG mockups, not live Studio Play screenshots; live look
  is owed on TahaLaptop. BETA map mine, seams, mine lighting, mine mouth and seam colours not
  touched.

### Tests run for pass 70 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 70 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass70_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass70_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1746 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 70 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 70` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass70/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 70 by eye (owed on TahaLaptop)

1. Break a seam on the last hit: check the spark shower lifts higher, spreads wider, runs
   bigger, warmer and brighter than a normal hit, without looking messy or orange. Check sparks
   fade before the next fast swing.
2. Swing fast through stage 3 on normal hits: check the arc does not look too short or wide.
3. Break a seam at stage 3: check the breaking arc body stays clean, not bloated or smeared,
   and the final sweep still feels snappy.
4. Hit a seam once: check the chip is still a small pitched flake and clears before hit two.
5. Re-check pass 64-69 watch items and the carried-forward content flags.

## Pass 69 feel and look pass (19 Dec 2026)

Pass 69 answers the pass 68 watch items and adds one visible win: the breaking blow swing arc
now reads fuller in body as well as wider. It caps the follow joins, chip grow and breaking
row boosts so none can crowd, clump or flash, then thickens the breaking arc, fills its centre,
stretches the lead tip, tapers the tail, lifts the crest and trails the segments a touch
longer. Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass69_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 69 base -> `Ran 65 tests`, `OK`.

### Pass 68 watch items capped (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashFollowMax = 0.04`: caps `leadFollow` after `slashLeadFollow` (default 0.03), so the
  forward join cannot step out of line or crowd the arc.
- `slashTailFollowMax = 0.03`: caps `tailFollow` after `slashTailFollow` (default 0.02), so the
  back join cannot shorten or clump the arc.
- `firstSeamChipGrowCap = 1.7`: caps `chipGrow` after `firstSeamChipGrow` (default 1.55, old
  clamp 2.2), so the pitched chip stays a small flake. Life cap 0.55 s with 0.05 pad kept.
- `slashBreakWhiteMax = 0.035`: caps `breakWhite` after `slashBreakWhite` (default 0.03), so
  the breaking warm lift never reads as a flash.
- `slashBreakRimMax = 0.18`: caps `rimGlow` after `slashBreakRim` is added (default 0.17), so
  the breaking rim stays clean.
- `slashBreakSpanMax = 0.10`: caps `breakSpan` after `slashBreakSpan` (default 0.08), so the
  final arc never over-widens into a clump.

### Breaking blow arc reads fuller in body (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Only when `state.impactBreaking == true` in `slash`; normal hits and combo stages are identical
to pass 68. Each value is clamped and runs before the arc Size, CFrame or delay line it feeds.

- `slashBreakThick = 0.10`: `thin` multiplies by 1.10 after the taper line, so the whole arc
  reads fuller on the final hit.
- `slashBreakCenterWidth = 0.08`: adds a second centre Size line using `breakCenter`, clamped
  0.2; the base centre line is kept intact and `breakCenter` is 0 when not breaking.
- `slashBreakLeadFlare = 0.08`: stretches only the lead segment (`lead * breakLeadFlare`) after
  the `tipGrow` line, clamped 0.25.
- `slashBreakTailThin = 0.06`: adds 0.06 to `tailThin`, clamped 0.5, so the tail sharpens.
- `slashBreakCrest = 0.04`: lifts the crest by `bendBand * 0.04` after `centerLift`, clamped
  0.15, so ends stay put.
- `slashBreakStagger = 0.004`: adds 0.004 s to `stagger` when breaking, clamped 0.02, so the
  final arc trails out a touch longer.

New print: `[Juice] feel pass 69 ready: follow joins and breaking boosts are capped, breaking
blow arc body is thicker, fuller, longer at the tip, thinner at the tail and lifted at the
crest`.

### Captures and look check (`captures/pickaxe-feel-pass69/`)

- One proof frame per change: `frames/r01-lead-follow-cap/` .. `frames/r12-break-stagger/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the pass 68 watch items and the breaking blow arc.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: capped joins still look smooth and stage 3 arc is not too short; breaking
  arc body is not bloated or smeared at stage 3; longer lead tip and thinner tail stay joined;
  extra 0.004 s stagger does not feel slow; break warm lift and rim glow stay clean. Frames are
  source-based SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop.
  BETA map mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 69 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 69 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass69_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass69_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1731 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 69 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 69` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass69/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 69 by eye (owed on TahaLaptop)

1. Hit a seam once: check the pitched chip stays a small flake and clears before hit two.
2. Swing through stage 2 and 3: check the forward and back arc joins stay smooth and the arc is
   not short or clumped.
3. Break a seam on the last hit: check the arc body reads fuller and stronger than a normal hit
   (thicker, fuller centre, longer tip, sharper tail, lifted crest), still a clean crescent and
   not bloated, smeared or flashy. Check the slightly longer trail does not feel slow.
4. Use obsidian and uranium picks: check the chip dark hint stays a hint.
5. Re-check pass 64-68 watch items and the carried-forward content flags.

## Pass 68 feel and look pass (19 Dec 2026)

Pass 68 answers the pass 67 watch items and adds one visible win: the breaking blow swing arc
now reads stronger than a normal hit (a little wider, fuller and brighter). The first-hit chip
pitches off plane so the twist reads as a struck flake, the crescent lead and tail followed
segments keep the arc joined, and the glint, stage bow light and dark tier chip hint are capped.
Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass68_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 68 base -> `Ran 65 tests`, `OK`.

### Pass 67 watch items tightened (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `firstSeamChipPitch = 12`: after the 20 degree tilt, the first-hit chip pitches 12 degrees off
  plane (`CFrame.Angles(rad(chipPitch), 0, 0)`), so the 45 degree twist shows the flake face and
  thickness and does not read as a square turning flat. Block shape, flake size, warm edge and
  hit-two Ball restore are unchanged.
- `slashLeadFollow = 0.03`: the segment after the lead follows the 0.06 outward lead reach, so
  the forward arc stays one smooth curve.
- `slashTailFollow = 0.02`: the segment before the tail follows the 0.04 inward tail draw, so
  the back arc tapers as one curve.
- `slashBowGlintCap = 0.03`: caps the centre glint after `slashBowGlint` (default 0.02).
- `slashBowWhiteMax = 0.045`: caps `bowWhite` after the stage 2/3 1.15x lift (default 0.0345),
  so later combo hits stay subtle.
- `firstSeamChipDarkCap = 0.06`: caps the dark tier chip hint after the 0.2 config clamp. Default
  stays 5% on obsidian and uranium only; the six other tiers get no tier mix.

### Breaking blow swing arc reads stronger (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Only when `state.impactBreaking == true` in `slash`; normal hits and combo stages are identical
to pass 67. Each value is clamped and runs before the existing colour and transparency lines.

- `slashBreakSpan = 0.08`: arc span multiplies by 1.08 after `hitStreakSpan`, clamped 0.25.
- `slashBreakBow = 0.03`: `slashCrescentBow` multiplies by 1.03, clamped 0.2, before the bow step.
- `slashBreakLead = 0.03`: `leadReach` adds 0.03, clamped 0.25, before the lead radial move.
- `slashBreakTail = 0.02`: `tailDraw` adds 0.02, clamped 0.2, before the tail radial move.
- `slashBreakWhite = 0.03`: arc colour mixes 3% toward warm white `255,248,232` by `bendBand`
  after `bowSoft` and before core transparency.
- `slashBreakRim = 0.03`: `rimGlow` adds 0.03, clamped 0.4, before rim heat and rim alpha.

New print: `[Juice] feel pass 68 ready: chip pitches off plane, crescent joins follow lead and
tail, glint and stage light stay capped, breaking blow arc reads stronger`.

### Captures and look check (`captures/pickaxe-feel-pass68/`)

- One proof frame per change: `frames/r01-chip-pitch/` .. `frames/r12-break-rim/`, each with
  `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md` lists all 12.
  `look-check.svg` and `LOOK-CHECK.md` check each change against `docs/PICKAXE-SHAPE.md`, the
  pass 67 watch items and the breaking blow arc.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: pitched chip still reads as a small flake and clears before hit two;
  follow joins do not make the arc look short or clumped; glint cap 0.03 and bow white cap
  0.045 keep stage 2/3 gentle; dark chip hint cap 0.06 stays a hint; breaking blow arc reads a
  little wider, fuller and brighter than a normal hit without a flash. Frames are source-based
  SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop. BETA map mine,
  seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 68 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 68 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass68_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass68_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1716 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 68 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 68` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass68/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 68 by eye (owed on TahaLaptop)

1. Hit a seam once: check the chip still reads as a small tilted flake with a struck twist, not
   a spinning square. Hit it again: check the weak spot is still the round tiered bloom.
2. Swing at a seam from the front and the side: check the forward arc stays joined at the lead
   and the back arc tapers without a notch. Check stage 2/3 centre light stays gentle.
3. Break a seam on the last hit: check the breaking blow arc reads a little wider, fuller and
   brighter than a normal hit, without a flash. Compare a normal hit on the same seam.
4. Use obsidian and uranium picks: check the chip dark hint stays a hint (5%, capped 6%).
5. Re-check pass 64-67 watch items and the carried-forward content flags.

## Pass 67 feel and look pass (19 Dec 2026)

Pass 67 picks up the pass 66 watch items and makes two visible feel wins: the first-hit chip
now reads as a tilted spinning block flake (not a round stray dot), and the slash crescent now
turns with its bow slope, tapers with lead reach and tail draw, and keeps a subtle lit centre.
Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish. Fix commit `f89fbbd0b`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass67_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 67 base -> `Ran 65 tests`, `OK`.

### First-hit chip reads as a struck flake, not a stray dot (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `part.Shape = Enum.PartType.Block` in the first-hit chip branch: the pooled weak spot part was
  a Ball, so the chip read as a round dot. After the branch, `part.Shape = Enum.PartType.Ball`
  restores the ball for the hit-two weak spot; no new pool or part.
- `firstSeamChipWide = 1.25`: chip flake X size is 1.25x base (about 0.2375), wider than tall.
- `firstSeamChipFlat = 0.55`: chip flake Z depth is 0.55x base (about 0.1045), so the thin face
  turns toward the player.
- `firstSeamChipTilt = 20`: chip CFrame tilts 20 degrees so it reads angled and struck.
- `firstSeamChipEdge = 0.04`: chip mixes 4% toward warm off-white `255,244,226` after the 30%
  white core and before the dark tier hint, matching the weak spot edge palette.
- `firstSeamChipSpin = 45`: chip tween adds a 45 degree CFrame twist while it fades, so the
  flake reads struck and moving, not a static dot. The size pop, alpha, cleanup cap and gap
  clearance from pass 66 are unchanged: default total 0.23 s, worst case 0.55 s, clearing before
  a fast second hit. Dark hint stays 5% on obsidian/uranium only.

### Slash crescent reads curved from the side and keeps a subtle warm centre (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCrescentTurn = 8`: after bow and belly, each arc segment turns around local Y by
  `rad(8 * cos(pi * t))`, following the bow slope so the curve reads smooth from the side and
  not skewed flat pieces.
- `slashLeadReach = 0.06`: leading segment moves 0.06 outward along its radial so the swing
  reads eager.
- `slashTailDraw = 0.04`: trailing segments pull 0.04 inward along radial so the crescent
  tapers into its tail.
- `slashBowSoft = 0.03`: after the 3% white and 4% hot bow mixes, the bowed centre pulls 3% back
  toward base colour so the warm centre stays subtle on strong hit streaks.
- `slashBowGlint = 0.02`: bowed centre transparency lowers by `bendBand * 0.02` after crest
  glint, so the curve reads clean without a flash.
- `slashBowStage = 0.15`: `bowWhite` scales 1.15x on stage 2 and 3 before clamping back to 0.2,
  so later combo hits catch a touch more bow light. Ends/knots/span/seconds/stage tilts stay
  unchanged; no Trail, Aura, Attachment or new part.

New print: `[Juice] feel pass 67 ready: first seam chip reads as a tilted spinning flake,
crescent follows its curve with lead reach, tail draw and soft centre`. Pass 66 watch items
still hold: chip reads stronger and not a stray dot, chip clears before a fast hit two, crescent
not side-warped, warm centre subtle, chip dark hint stays a hint; pass 64-65 hint and beat
items and the weak spot gap stay as before.

### Captures and look check (`captures/pickaxe-feel-pass67/`)

- One proof frame per change: `frames/r01-chip-block-shape/` .. `frames/r12-bow-stage/`, each
  with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md` lists
  all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against `docs/PICKAXE-SHAPE.md`
  and the pass 66 watch items.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: the chip must read as a small tilted flake and hit-two weak spot as a round
  bloom again (ball restored); flake twist must read as a struck chip, not a spinning square;
  crescent must look smooth from side and front and lead/tail reach must not break the arc;
  centre glint and stage boost must stay subtle; chip dark hint must stay a hint. Frames are
  source-based SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop.
  BETA map mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 67 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 67 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass67_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass67_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1701 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 67 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 67` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass67/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 67 by eye (owed on TahaLaptop)

1. Hit a seam once: check the chip reads as a small tilted flat flake that twists a little as
   it fades, not a round stray dot. Hit the seam again: check the weak spot is a round tiered
   bloom again (ball shape restored).
2. Mine fast on uranium: check the chip still clears before hit two and the weak spot still
   clears 0.063 s before the next fast swing.
3. Swing at a seam from the front and the side: check the crescent curve reads smooth, not
   skewed or warped; check the leading tip reaches out and the tail draws in without breaking
   the arc.
4. Check the bowed centre glint is subtle on stage 1, and stage 2/3 bow white is a touch
   brighter but still subtle on strong streaks.
5. Use obsidian and uranium picks: check the chip's 5% dark hint stays a hint, and other six
   tiers stay warm with no tier mix.
6. Re-check pass 64-66 watch items: hints subtle, shade beat 0.02 s, dust beat 0.03 s, weak spot
   hold 0.04 s, and the carried-forward content flags.

## Pass 66 feel and look pass (19 Dec 2026)

Pass 66 picks two visible feel wins on top of passes 54-65: the first hit on a seam now reads
stronger with a small warm chip, and the swing slash arc now bows into a curved crescent with a
lit centre. It also keeps the pass 64-65 watch items: subtle tier hints, readable short beats
and the weak spot clearing before a fast uranium swing. Changes are in byte-identical BETA and
map copies of `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged
from merged main). Keeps the known-good base hold, v794-base carry build and arm-follow fix, R6
only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY,
0 Studio Play frames, no save, no publish. Fix commit `5d2529685`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass66_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 66 base -> `Ran 65 tests`, `OK`.

### First seam hit reads stronger (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Before pass 66, the `weakSpot` branch `if count < needHits then` hid the pooled part on hit
one, so the first hit on a seam had no seam cue of its own. Pass 66 shows a small warm chip on
that first seam hit and still starts the weak spot on hit two (`weakSpotHits = 2`).

- `firstSeamChipSeconds = 0.18`, `firstSeamChipSize = 0.19`: the first-hit chip is smaller
  than the weak spot (0.34) and fades over 0.18 s; total with pad 0.23 s, far under the fastest
  0.703 s swing gap, so it clears before a fast second hit.
- `firstSeamChipTint = 0.12`: chip colour mixes 12% toward the hit colour when it is a Color3.
- `firstSeamChipWhite = 0.30`: chip mixes 30% toward white so it reads on dark rock.
- `firstSeamChipDarkHint = 0.05`: on obsidian and uranium only (`isDarkTier()`), chip mixes 5%
  toward the tier glow after the white core. Other six tiers get no tier mix; the hint stays a
  hint and stays smaller than the weak spot.
- `firstSeamChipGrow = 1.55`: chip pops to 1.55x size while it fades, so it reads as a struck
  flake, not a static dot.
- `firstSeamChipLift = 0.06`: chip sits 0.06 studs above the hit point so it clears the seam face.
- `firstSeamChipAlpha = 0.06`: chip starts close to opaque, then fades to 1.
- `firstSeamChipPad = 0.05`, `firstSeamChipMaxLife = 0.55`: `chipSeconds = min(firstSeconds,
  max(0.04, chipMaxLife - chipPad))`; cleanup delays by `chipSeconds + chipPad`, cancels the
  tween and parks the part. Worst-case total 0.55 s leaves 0.153 s before the 0.703 s gap.
  The pooled weak spot part, token and count are reused, so no new pool or part is added.

### Swing arc reads as a curved crescent (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCrescentBow = 0.05`: after the arc CFrame is placed, each segment moves toward the
  camera by `sin(pi * t) * 0.05`, so the middle bows and the crescent reads curved, not flat.
  Ends stay on the original CFrame.
- `slashCrescentBelly = 0.06`: mid-arc Z depth grows by `1 + sin(pi * t) * 0.06`, so the bowed
  middle reads fuller without changing length, thickness or tip shape.
- `slashBowWhite = 0.03`: after the core white, the bowed centre mixes 3% toward warm white
  `255,248,232` (`bendBand`), so it catches a little light.
- `slashBowHeat = 0.04`: after the bow white, the bowed centre mixes 4% toward the hot hit
  colour, so the curved middle reads warm and lit. Slash seconds, span, stage tilts, tint and
  stagger are unchanged; no Trail, Aura or Attachment added.

New print: `[Juice] feel pass 66 ready: first seam hit chip reads stronger, slash crescent bows
and catches warm light at its centre`. Pass 64-65 watch items still hold: hints stay subtle,
beats stay 0.02 s shade / 0.03 s dust / 0.04 s weak spot hold, weak spot still clears 0.063 s
before the fastest uranium swing, and the chip clears before hit two.

### Captures and look check (`captures/pickaxe-feel-pass66/`)

- One proof frame per change: `frames/r01-first-seam-chip/` .. `frames/r12-slash-bow-heat/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the tier look table and the pass 64-65 watch items.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: the first-hit chip must read as a stronger hit one and not as a second weak
  spot or stray dot; the chip must clear before a fast second hit; the bowed crescent must read
  curved and not warped from the side; the warm centre light must stay subtle on all stages and
  tiers; the chip dark hint must stay a hint on obsidian and uranium. Frames are source-based
  SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop. BETA map
  mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 66 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 66 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass66_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass66_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1686 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 66 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 66` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass66/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 66 by eye (owed on TahaLaptop)

1. Hit a seam once, then again: check hit one shows a small warm chip with a short fade, and
   hit two shows the bigger tiered weak spot. The chip must not look like a second weak spot or
   a stray dot.
2. Mine fast on uranium: check hit one's chip is gone before hit two lands, and the weak spot
   still clears before the next fast swing (pass 64-65 watch).
3. Swing at a seam and check the slash arc bows in the middle toward the camera, reads as a
   curved crescent and not a flat bar, and the warm centre light stays subtle on stages 1-3.
4. Use obsidian and uranium picks: check the chip's 5% dark tier hint reads on dark rock and
   stays a hint; other six tiers stay warm with no tier mix.
5. Re-check pass 64-65 watch items: weak spot, break shade and break dust hints stay subtle;
   shade beat 0.02 s, dust beat 0.03 s and weak spot hold 0.04 s still read; no frozen feel.
6. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
   thin CC0 edge.

## Pass 65 feel and look pass (18 Dec 2026)

Pass 65 checks and tunes the three pass 64 watch items on top of passes 54-64: the calmed
tier hints on obsidian and uranium, the shorter break holds after the fast-swing caps, and
the capped weak spot life before a fast uranium swing. It also ties the hit cues to the held
tier. Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` keeps the origin pass 56 guards after merge). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish. Fix commit `a5d418652`. Origin merge auto-merged pickaxe pass 56 guards into `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; BETA and map copies stay byte-identical (PickaxeJuice 36221 B, PickaxeJuiceClient 144775 B, PickaxeCarry 131702 B) and the focused pickaxe suite rerun on the merged tree passed 1671 tests (skipped 211).

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass65_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies of the three
  pickaxe feel files byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 65 base -> `Ran 65 tests`, `OK`.

### Dark tier hint restore on obsidian and uranium (PickaxeJuiceClient.luau)

Pass 64 calmed the ~14% tier mixes and could leave dark-tier cues close to plain white or grey.
Pass 65 adds a small tier glow mix back only for the two dark flat Slate tiers, after the
pass 64 calm mixes, so the hint still reads there and the other six tiers keep the pass 64 look.

- `isDarkTier()` helper: returns true only when `profileNow().key` is `"obsidian"` or
  `"uranium"`; placed after `profileNow()` and shared by the three dark hint restores.
- `weakSpotDarkHint = 0.06`: after `weakSpotTierCalm`, dark tiers mix `spotColour` 6% toward
  `profileNow().glow`, so obsidian reads faintly violet and uranium faintly pearly, not flat
  white or grey.
- `breakShadeDarkHint = 0.05`: after `breakShadeTierCalm` and before `oreBreakShadeWarm`, dark
  tiers mix `shadeColour` 5% toward tier glow; the shade stays a dark shadow with a hint.
- `breakDustDarkHint = 0.03`: after the ore/seam dust calm branches, dark tiers mix
  `dustColour` 3% toward tier glow; break dust stays mostly rock dust with a small hint.

### Short holds still read as beats (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `breakShadeBeat = 0.02`: after the pass 64 `breakShadeHoldMax` cap, break shade hold lifts
  to at least `min(0.02, seconds * 0.25)` (about 0.02 s; about 1.2 frames at 60 fps). Total
  with height, width and 0.05 pad is about 0.27 s, under the fastest 0.703 s swing gap.
- `breakDustBeat = 0.03`: after the pass 64 `breakDustHoldMax` cap, break dust hold lifts to
  at least `min(0.03, seconds * 0.1)` (about 0.03 s; about 1.8 frames at 60 fps). Total with
  fade and 0.05 pad is about 0.50 s, under the fastest 0.703 s gap.

### Weak spot clears before a fast uranium swing (PickaxeJuiceClient.luau)

- `weakSpotGapMargin = 0.03`: after the pass 64 `weakSpotMaxLife` cap, `holdDelay` also caps
  to `max(0, spotMaxLife - seconds - gapMargin)`. With defaults, hold is about 0.04 s and total
  life with the 0.05 cleanup pad is 0.64 s, leaving 0.063 s clearance before the fastest
  0.703 s swing gap (up from 0.033 s).
- `weakSpotBeatMin = 0.03`: after the gap margin, `holdDelay` lifts to at least
  `min(0.03, max(0, spotMaxLife - seconds - gapMargin))`, so the spot keeps a short beat and
  never pushes past the safe gap cap.

### Hit cues carry a small tier hint together (PickaxeJuiceClient.luau)

- `impactStarTierTint = 0.04`: after the star white core, each bar mixes 4% toward tier glow.
- `impactRingTierTint = 0.04`: after the ring white mix, the ring mixes 4% toward tier glow.
- `impactCrackTierTint = 0.03`: after the ore warm branch, the crack mixes 3% toward tier glow
  so ore gold stays dominant.
- `impactDustTierTint = 0.03`: after `impactDustCalm`, plain impact dust mixes 3% toward tier
  glow so it matches the other hit cues while staying mostly rock dust.

New print: `[Juice] feel pass 65 ready: dark tier hint restored on obsidian and uranium, short
hold beats read, weak spot clears before fast swing, star ring crack and impact dust carry tier
hint`. Shapes, hold order, pools, cleanup pads and gameplay data are unchanged.

### Captures and look check (`captures/pickaxe-feel-pass65/`)

- One proof frame per change: `frames/r01-dark-tier-guard/` .. `frames/r12-impact-dust-tier/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the tier look table and the pass 64 watch items.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: the dark tier hint restore must read as a hint and not bring back the pass 64
  purple/grey cast; the 0.02 s shade beat, 0.03 s dust beat and 0.04 s weak spot hold must read
  as beats and not feel frozen; fast uranium swings must always clear the prior weak spot; the
  star, ring, crack and impact dust tier hints must stay subtle and ore gold must stay dominant.
  Frames are source-based SVG mockups, not live Studio Play screenshots; live look is owed on
  TahaLaptop. BETA map mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 65 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 65 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass65_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass65_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1651 tests`, `OK (skipped=211)` before merge; `Ran 1671 tests`, `OK (skipped=211)` after the clean origin merge.
- Pre-feel movement tests with the pass 65 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 65` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass65/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 65 by eye (owed on TahaLaptop)

1. Hold obsidian and uranium picks on dark rock and hit a seam twice: check the weak spot shows
   a faint tier hint (violet on obsidian, pearly on uranium) and is not plain white or grey;
   check wood, gold and crystal picks keep the calmer pass 64 look.
2. Break a seam on obsidian and uranium: check the break shade stays a dark shadow with a hint,
   and break dust stays mostly rock dust with a hint, not a return of the pass 64 cast.
3. Break a seam on a fast hit: check the shade holds about 0.02 s and the dust holds about
   0.03 s as short beats, then clears before the next fast swing; nothing feels frozen.
4. Repeat fast uranium swings: check the weak spot clears with a clear gap (about 0.063 s
   before the next hit) and never overlaps the next hit.
5. Check star, ring, crack and plain impact dust on obsidian and uranium show a small tier hint,
   and ore hits still read warm gold first.
6. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
   thin CC0 edge.

## Pass 64 feel and look pass (18 Dec 2026)

Pass 64 adds 12 small feel/look changes on top of passes 54-63. It tunes the three items
flagged for a look at the end of pass 63: the ~14% tier mixes on obsidian (purple) and
uranium (grey), a seam hit right after an ore hit staying neutral, and the break holds not
smearing into a fast next swing. Changes are in byte-identical BETA and map copies of
`PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` is unchanged from
merged main). It keeps the known-good base hold, the v794-base carry build and the arm-follow
fix, R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, and no movement
changes. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `795ddc35b`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass64_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged, and `PickaxeCarry` is still
    absent from the v794 snapshot as its README says;
  - the pre-feel movement files still match the `2e66876ad` hashes; protected `Pickaxe.luau` is
    unchanged (`153f021c...`, 18367 bytes, BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact;
  - pickaxe hold constants and 20-frame/contact-7/three-swing clip stay locked;
  - BETA and map copies of the three pickaxe feel files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 64 base -> `Ran 65 tests`, `OK`.

### Tier mixes calmed on obsidian and uranium (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Pass 63 raised the held tier hint to about 14% on the weak spot and break shade. Pass 64 adds
a guarded calm mix after each one so the hints stay faint and do not read too purple on
obsidian or too grey on uranium.

- `weakSpotTierCalm = 0.06`: after the pass 63 edge white, the weak-spot colour mixes 6% toward
  warm off-white `255,244,226` to temper strong tier colours while keeping a light hint.
- `breakShadeTierCalm = 0.08`: after the pass 63 shade tier boost and before the ore gold warm,
  the shade colour mixes 8% toward dark neutral `54,46,38`, so the break shadow stays dark
  grey-brown instead of purple or grey.
- `breakDustTierCalm = 0.04`: break dust mixes 4% back toward base dust `150,138,122` after the
  pass 63 tier tint, so break puffs stay rock-coloured with a small tier hint.

### Ore flag cleaned on hit start and tool swaps (PickaxeJuiceClient.luau)

- New helper `clearOreCue()` sets `state.impactOreHit = false`. `onImpact` calls it at the top,
  before CONFIG/argument validation and the duplicate check, so a seam hit right after an ore
  hit always starts with the flag false even if the previous call exited early. The literal
  end-of-hit clear after `floatNumber` and the `clearLook` clear are kept.
- `bindTool` clears `state.impactOreHit = false` at its start before ToolId checks, and
  `releaseTool` clears it before token bumps, so a tool swap cannot carry a stale ore cue.
- `seamBreakDustCalm = 0.04`: break dust has a seam-only branch when `state.impactOreHit ~= true`
  that mixes 4% back toward base dust `150,138,122`, keeping seam break puffs neutral after an
  ore break. The ore branch is separate.

### Dust calm and fast-swing caps (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `oreBreakDustCalm = 0.03`: ore break dust mixes 3% toward warm dust `188,166,130` after the
  tier calm when `state.impactOreHit == true`, so ore dust stays warm gold but looks like dust,
  not flat paint.
- `impactDustCalm = 0.03`: plain impact dust mixes 3% back toward base dust after the white
  lift, so it stays neutral rock dust on coloured tiers while keeping the ore warm cue.
- `breakShadeHoldMax = 0.02`: caps the pass 63 break shade hold share to 2% (about 0.004 s on
  the 0.20 s collapse); with the 0.05 cleanup pad total is about 0.254 s.
- `breakDustHoldMax = 0.05`: caps the pass 63 break dust hold share to 5% (about 0.021 s on the
  0.42 s fade); with the 0.05 cleanup pad total is about 0.491 s.
- `weakSpotHoldMax = 0.15`: caps the weak spot hold share to 15% (about 0.083 s at 0.55 s life).
- `weakSpotMaxLife = 0.62`: caps the weak spot hold delay to `max(0, spotMaxLife - seconds)`, so
  total life with the 0.05 cleanup pad is 0.67 s, under the fastest 0.703 s swing gap
  (`PickaxeLadder` gap for uranium).

All cues finish inside the fastest 0.703 s swing gap, so the holds do not smear into a fast
next swing. The shapes, colour mixes and hold order stay as in pass 63. New print:
`[Juice] feel pass 64 ready: tier calm mixes, hold caps and weak spot life cap, ore flag cleared
on hit start and tool swap, seam dust calm, ore dust calm`.

### Captures and look check (`captures/pickaxe-feel-pass64/`)

- One proof frame per visible change: `frames/r01-weak-spot-tier-calm/` ..
  `frames/r12-weak-spot-life-cap/`, each with `frame.svg` and `note.md` (what to look for and
  whether it looks right or is off); `NOTES.md` lists all 12. `look-check.svg` and
  `LOOK-CHECK.md` compare the look with `docs/PICKAXE-SHAPE.md` and the tier look table.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier
  blades); obsidian and uranium use `flat = true` and remove the cloned `SurfaceAppearance`
  (flat `Slate` + trim); the CC0 mesh is thin from the edge (0.285 studs after fit).
- New watch items: confirm the calmed tier mixes still show a hint on obsidian and uranium and
  do not become plain white/grey; confirm a seam hit straight after an ore hit and after a tool
  swap stays neutral; confirm the shorter holds (shade about 0.004 s, dust about 0.021 s) still
  read as beats; confirm the capped weak spot life clears before a fast uranium swing.
- Frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine
  lighting, mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 64 fit notes: calm mixes after strong tier tints
so cues do not read purple/grey on obsidian/uranium, one ore-flag clear helper at the top of
each hit plus clears at equip/unequip so a seam hit after ore stays neutral, seam and ore dust
calm mixes, and hold/life caps so break cues and weak spot fit inside the fastest 0.703 s
swing gap. The Forge/Metheria/ParticleFX and rock-break sources are the same ones cited in
passes 54-63; no new claim or URL was added.

### Tests run for pass 64 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 64 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass64_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass64_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12 rounds).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1636 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 64 base: `Ran 65 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 64` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass64/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 64 by eye (owed on TahaLaptop)

1. Hold obsidian and uranium picks on dark rock: check the weak spot and break shade still
   show a light tier hint but are not strongly purple or grey; check wood, gold and crystal
   still look right.
2. Hit an ore node to a break, then immediately hit a seam. Check the seam impact dust, break
   dust and break shade stay neutral (no leftover gold). Swap pickaxe right after an ore break
   and hit a seam; check the same.
3. On a break, check the dark shade still shows a tiny beat before it sinks and collapses, and
   the break puffs show a small beat before drifting; confirm the shorter holds (about 0.004 s
   shade, 0.021 s dust) read and do not stick into a fast next swing.
4. Hit a seam to show the weak spot, then hit fast: check the weak spot clears before the next
   hit lands (total life capped at 0.62 s plus cleanup).
5. Check ore break dust still reads warm gold but dustier, and plain impact dust stays
   rock-coloured.
6. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
   thin CC0 edge.

## Pass 63 feel and look pass (18 Dec 2026)

Pass 63 adds 12 small feel/look changes on top of passes 54-62. It tunes the two items
flagged for a look at the end of pass 62: the 8%/10% held tier glow hints on dark flat Slate
tiers, and whether the short-lived `state.impactOreHit` flag covered the whole break flash.
Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` is unchanged by pass 63). It keeps the
known-good base hold, the v794-base carry build and the arm-follow fix, R6 only, joint `C0`
only, no `Right Shoulder.Transform`, no R15, and no movement changes. TEST ONLY, 0 Studio
Play frames, no save, no publish. Fix commit `b30b0f6ca`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass63_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged, and `PickaxeCarry` is still
    absent from the v794 snapshot as its README says;
  - the pre-feel movement files still match the `2e66876ad` hashes; protected `Pickaxe.luau` is
    unchanged (`153f021c...`, 18367 bytes, BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact;
  - pickaxe hold constants and 20-frame/contact-7/three-swing clip stay locked;
  - BETA and map copies of the three pickaxe feel files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 63 base -> `Ran 65 tests`, `OK`.

### Tier hints on dark flat Slate tiers (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Pass 62 added 8% / 10% held-tier glow mixes. On dark flat Slate obsidian/uranium those were
small, so pass 63 adds a second guarded mix and a white lift so the spot stays readable.

- `weakSpotTierBoost = 0.06`: a second mix toward `profileNow().glow` after the pass 62 8%
  weak-spot tier tint (about 14% total), so the obsidian purple hint shows on dark Slate.
  Uranium's glow is white, so it adds no tint.
- `weakSpotEdgeWhite = 0.04`: after the tier boost, the spot mixes 4% toward warm white
  `255,248,232`, so the stronger tier hint does not dull the white core.
- `breakShadeTierBoost = 0.04`: a second mix toward `profileNow().glow` after the pass 62 10%
  break-shade tier tint (about 14% total); the shade stays darker than the rock around it.
- `breakDustTierTint = 0.05`: break dust mixes 5% toward `profileNow().glow` after the warm
  white lift, so break puffs carry a small held-tier hint on dark tiers too.

### `state.impactOreHit` covers the whole impact flash (PickaxeJuiceClient.luau)

- Pass 62 set `state.impactOreHit = oreHit` after impact dust and cleared it right after the
  break block, so impact dust, the slash, sparks, impact frame, sound, shake and weak spot
  never saw the ore state. Pass 63 sets `state.impactOreHit = oreHit` right after
  `local oreHit = _tier == "ore"`, before the impact star and dust, and clears it only at the
  end of `onImpact` after `floatNumber`. `clearLook` still clears it on death or respawn.
- `oreImpactDustWarm = 0.08`: plain impact dust mixes 8% toward gold `255,214,120` while
  `state.impactOreHit` is true, so ore hits read warm from the first puff; seam dust stays
  neutral.
- `oreImpactFrameWarm = 0.06`: the impact frame colour mixes 6% toward gold while
  `state.impactOreHit` is true, after the existing frame warm and hot mix; the 3-per-second
  flash cap and frame lifetime are unchanged.
- `oreBreakShadeWarm = 0.10`: the break shade mixes 10% toward gold while `state.impactOreHit`
  is true (the break block runs while the flag is set), so an ore break shadow carries a warm
  cue; seam breaks stay neutral.

### Dust, slash and break readability (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `impactDustWhite = 0.05`: plain impact dust mixes 5% toward warm white `255,248,236` after
  the ore warm mix, so the plain puffs read on dark rock and flat Slate. It stays in
  `HG_HitDust` and separate from the `HG_BreakDust` pool.
- `slashTailWhite = 0.04`: the trailing slash tail mixes `(1 - t) * 0.04` toward warm white
  `255,248,232` after tail heat, so the lingering tail holds on dark rock. The arc is still
  `slashSeconds = 1.0`, one per swing, fades out, and adds no Trail, Aura or Attachment.
- `breakShadeHold = 0.15`: the dark shade holds at full size for 15% of its 0.20 s (about
  0.03 s) before the height-then-width collapse starts (TweenInfo delay time on the height
  tween); the width step and cleanup wait for `holdDelay` too. The 0.06 sink and 0.20 s
  collapse shape are kept; total life is about 0.23 s.
- `breakDustHold = 0.08`: break dust holds for 8% of its 0.42 s (about 0.034 s) before the
  drift and fade tween starts; cleanup and the reset to `PARK` wait for `holdDelay` too.
  Total life is about 0.454 s.

New print: `[Juice] feel pass 63 ready: weak spot tier boost/edge white, shade tier boost/ore
warm/hold, break dust tier tint/hold, ore flag full flash, impact dust warm/white, slash tail
white`.

### Captures and look check (`captures/pickaxe-feel-pass63/`)

- One proof frame per visible change: `frames/r01-weak-spot-tier-boost/` ..
  `frames/r12-break-dust-hold/`, each with `frame.svg` and `note.md` (what to look for and
  whether it looks right or is off); `NOTES.md` lists all 12. `look-check.svg` and
  `LOOK-CHECK.md` compare the look with `docs/PICKAXE-SHAPE.md` and the tier look table.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier
  blades); obsidian and uranium use `flat = true` and remove the cloned `SurfaceAppearance`
  (flat `Slate` + trim); the CC0 mesh is thin from the edge (0.285 studs after fit).
- New watch items: the stronger tier mixes (about 14% on weak spot and break shade) may look
  too purple on obsidian or too grey on uranium; the ore flag now spans all of `onImpact`, so
  check a seam hit straight after an ore hit stays neutral; the break holds add about 0.03 s
  to shade and 0.034 s to dust, so check they do not smear into a fast next swing.
- Frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine
  lighting, mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 63 fit notes: a second tier-glow mix plus a
warm white edge for dark flat Slate tiers, an ore flag that spans the whole impact effect
sequence, slight warm gold lifts on ore impact dust/frame/shade, warm white lifts on plain
impact dust and slash tail, and short holds before the break shade collapse and break dust
drift. The Forge/Metheria/ParticleFX and rock-break sources are the same ones cited in passes
54-62; no new claim or URL was added.

### Tests run for pass 63 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 63 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass63_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass63_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12 rounds).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1621 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 63 base: `Ran 65 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 63` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass63/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 63 by eye (owed on TahaLaptop)

1. Hold obsidian and uranium picks on dark rock: check the weak spot shows a faint tier hint
   but still reads near white, and the break shade shows a hint of tier colour while staying
   dark shadow. Re-check on wood, gold and crystal too.
2. On an ore node, watch the whole hit: impact dust warms gold, the screen flash leans warm
   gold, weak spot and sparks read warm, then break dust and break shade read warm gold. Hit
   a seam straight after and check nothing stays warm.
3. On any hit, check the plain impact dust puffs read a little brighter on dark rock and the
   slash tail reads as it lingers and fades.
4. On a break, check the dark shade holds a blink before it sinks and collapses height then
   width, and the break puffs hold a blink before drifting out. Confirm neither smears into a
   fast next swing.
5. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
   thin CC0 edge.

## Pass 62 feel and look pass (18 Dec 2026)

Pass 62 adds 12 small feel/look changes on top of passes 54-61. The main work is the flagged
dust handoff and the readability of the weak spot, break dust, break shade and slash on dark
rock and on flat Slate tiers. Changes are in byte-identical BETA and map copies of
`PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (PickaxeCarry is unchanged from pass 61).
It keeps the known-good base hold, the v794-base carry build and the arm-follow fix, R6 only,
joint `C0` only, no `Right Shoulder.Transform`, no R15, and no movement changes. TEST ONLY,
0 Studio Play frames, no save, no publish. Fix commit `11aaecb45`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass62_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged, and `PickaxeCarry` is still
    absent from the v794 snapshot as its README says;
  - the pre-feel movement files still match the `2e66876ad` hashes; protected `Pickaxe.luau` is
    unchanged (`153f021c...`, 18367 bytes, BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact;
  - pickaxe hold constants and 20-frame/contact-7/three-swing clip stay locked;
  - BETA and map copies of the three pickaxe feel files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` -> `Ran 62 tests`, `OK` (65 with the pass 62 base test).

### Impact and break dust handoff (PickaxeJuiceClient.luau)

- **Separate break dust pool.** `ensurePool` now makes four `HG_BreakDust` parts in
  `made.breakDust` (size follows `CONFIG.breakDustCount`, fallback 4, cap 8). The pool is
  checked in `poolIntact`, destroyed with the old pool on rebuild, and cleared in `clearLook`
  with token bump, tween cancel and reset to `PARK`.
- **Break dust writes only its own pool.** `breakDust` now checks `made.breakDust`, counts
  `#made.breakDust` and writes `made.breakDust[i]`; `made.dust` is no longer touched. A
  breaking blow now plays the plain impact puffs and the wider break puffs together, fixing
  the pass 61 flagged item where break dust replaced plain impact dust.

### Break cues that read against dark rock and tier tint (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `breakDustTint = 0.18`: break dust colour mixes 18% toward the seam/ore hit colour.
- `oreBreakDustWarm = 0.12`: `onImpact` sets `state.impactOreHit = oreHit` around the break
  block and clears it after the block and in `clearLook`; `breakDust` mixes ore break puffs
  12% toward gold `255,214,120` so an ore break reads apart from a seam break.
- `breakDustWhite = 0.06`: break dust colour mixes 6% toward warm white `255,248,236` after
  the hit and ore mixes, so puffs hold on dark obsidian/uranium Slate.
- `breakShadeEdge = 0.12`: the dark `HG_BreakShade` mixes 12% toward warm grey `92,82,70`
  so its edge separates from dark rock while staying a dark shadow.
- `breakShadeTier = 0.10`: the shade mixes 10% toward `profileNow().glow`, so the break
  shadow picks up a little held-tier colour (obsidian and uranium included). Collapse timing
  stays height first (60%) then width (40%) over `breakShadeSeconds = 0.20`, with the pass 61
  0.06 sink.

### Weak spot readability (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `weakSpotWhite = 0.22`: after the pass 61 12% hit-colour tint, the weak-spot colour mixes
  22% toward pure white so it reads on dark or tinted rock.
- `weakSpotTierTint = 0.08`: the weak-spot colour mixes 8% toward `profileNow().glow`, so it
  picks up a small held-tier hint while staying near white.
- `weakSpotHold = 0.18`: the fade tween starts after `seconds * hold` (TweenInfo delay time),
  so at the 0.55 s life the spot holds bright for about 0.10 s before fading; cleanup waits
  `seconds + holdDelay + 0.05`. The spot still grows 5% per later hit, moves by golden angle,
  hides on the breaking blow and is visual only (a `Neon` Ball part; no damage or health
  change).

### Slash readability (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashRimWhite = 0.04`: the outer rim of the crescent mixes 4% toward warm white
  `255,248,232` after the rim heat mix, so the outer edge reads on dark rock.
- `slashLeadWhite = 0.05`: the leading segment mixes 5% toward the same warm white after the
  lead heat mix, so the first edge of the swing reads on dark rock.

The arc still lasts `slashSeconds = 1.0`, draws once per swing, fades out, and adds no Trail,
Aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged. New print:
`[Juice] feel pass 62 ready: separate break dust pool, break dust tint/warm/white, shade
edge/tier, weak spot white/tier/hold, slash rim/lead white`.

### Captures and look check (`captures/pickaxe-feel-pass62/`)

- One proof frame per visible change: `frames/r01-break-dust-pool/` .. `frames/r12-slash-lead-white/`,
  each with `frame.svg` and `note.md` (what to look for and whether it looks right or is off);
  `NOTES.md` lists all 12. `look-check.svg` and `LOOK-CHECK.md` compare the look with
  `docs/PICKAXE-SHAPE.md` and the tier look table.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier
  blades); obsidian and uranium use `flat = true` and remove the cloned `SurfaceAppearance`
  (flat `Slate` + trim); the CC0 mesh is thin from the edge (0.285 studs after fit). Pass 62
  helps the cues read on that flat Slate but does not change the model or tier look.
- New watch item: `weakSpot` and `breakShade` read `profileNow().glow`; on a dark tier glow
  the 8%/10% hint can be subtle. `state.impactOreHit` is a short-lived flag around the break
  block only. Both need a real Play look on a seam and on an ore node.
- Frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine
  lighting, mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 62 fit notes: separate hit and break dust layers
so both read, warm/white/contrast lifts on break and weak-spot cues for dark and tier-tinted
rock, and a short weak-spot hold so the cue stays readable. The Forge/Metheria/ParticleFX and
rock-break sources are the same ones cited in passes 54-61; no new claim or URL was added.

### Tests run for pass 62 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 62 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass62_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass62_*.py'`
  -> base 3 OK + 12 round tests OK (15 total with base).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1586 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 62 base: `Ran 65 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 62` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass62/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 62 by eye (owed on TahaLaptop)

1. Hit a seam and an ore node to the break. On the breaking blow, check that the small plain
   impact puffs show and the four wider break puffs play beside them, not over them.
2. Check the break dust colour: seam break stays neutral, ore break leans warm gold; on dark
   obsidian/uranium rock check the puff and shade are still readable.
3. Check the break shade: dark shadow that sinks and collapses height then width; slight warm
   grey edge and tier hint, not a grey patch and not an invisible hole.
4. Watch the weak spot from hit 2: near-white core with a slight tier hint, grows 5% per later
   hit, holds about 0.10 s before fading, moves by golden angle, hides on the breaking blow.
5. Watch the slash: outer rim and leading tip read a little brighter on dark rock while the
   crescent stays one arc for 1.0 s, no Trail, Aura or Attachment.
6. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
   thin CC0 edge.

## Pass 61 feel and look pass (18 Dec 2026)

Pass 61 adds 12 small feel/look changes on top of passes 54-60, with a proof frame for each
visible change and a look check against how the pickaxe is supposed to look. Changes are in
byte-identical BETA and map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau`. It keeps the known-good base hold, the v794-base carry build and
the arm-follow fix, R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, and no
movement changes. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `baf630aa3`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass61_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged (`shared/Pickaxe.luau`
    `3ede88cba891...`, `PickaxeJuice`, `PickaxeSwing`, `PickaxeClip`, `client/PickaxeClient`
    and `PickaxeJuiceClient`), and `PickaxeCarry` is still absent from the v794 snapshot as its
    README says (it was added later);
  - the pre-feel movement files (`MoveFeel`, `MoveStride`, `MovePoseRunner`, `Locomotion`,
    `StancePoseRunner`, `PlayerMoves`, `MovePose`, `MoveClip`, `MovementClips`) still match the
    `2e66876ad` hashes; protected `Pickaxe.luau` is unchanged (`153f021c...`, 18367 bytes,
    BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact (descendant R6 shoulder lookup, canonical
    stock R6 C0/C1, grip restore when the shoulder is absent, Carry `+13`, late grip retry,
    Swing canonical anchor);
  - pickaxe hold constants are unchanged (`CARRY_OFFSET`, `CARRY_HEAD_DIR`, `SHOULDER_GRIP`,
    `SHOULDER_HEAD_DIR`, `SHOULDER_PIVOT`, `SHOULDER_ARM_LENGTH = 1.4115`); the stock R6 rest
    hand reaches the grip line;
  - clip rules stay locked (20 frames, 30 fps, contact frame 7, three-swing pattern, R6
    `Right Shoulder`, `trail = false`, `aura = false`, `flash = false`, `slashSeconds = 1.0`);
  - BETA and map copies of the three changed files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` -> `Ran 62 tests`, `OK`.

### Shoulder rest (PickaxeCarry.luau, `FEEL_PASS_61 = 61`)

Five additive, guarded terms in `feelPose`; carry still never gates on movement state, the
right hand stays on the grip and the shaft stays on the shoulder.

- Idle: `IDLE_REST_TILT = 0.006` at `IDLE_REST_TILT_RATE = 0.33` Hz adds a slow `headBack` tilt
  on top of roll, nod, twist, sway, breathe, drift and pulse
  (`headBack = headBack + math.sin(t * 0.33) * 0.006 * carryWeight * driftCut`).
- Walk: `WALK_REST_BEND = 0.007` bends the rest slightly with each step
  (`bend = bend + walkWave * 0.007 * pace * carryWeight`).
- Run: `RUN_REST_NOD = 0.007` nods the pick head down a touch on each foot contact
  (`headLift = headLift - math.max(0, -sprintWave) * 0.007 * run * carryWeight`).
- Jump: `AIR_REST_BACK = 0.010` shifts the shaft slightly back in the air
  (`back = back - air * 0.010 * carryWeight`).
- Landing: `LAND_REST_SIDE = 0.008` settles the head slightly to the side
  (`side = side + math.sin(land * pi) * 0.008 * carryWeight`).

### Lingering slash (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCoreWhite = 0.05`: the core band mixes 5% toward color `255,248,232` so the slash core
  reads clean on dark mine rock.
- `slashCenterLift = 0.02`: the centre of the crescent lifts a touch more as it lingers
  (`arc.CFrame += Vector3.new(0, bendBand * 0.02, 0)` on top of `slashBend`).
- `slashTailGlow = 0.05`: the trailing tail lowers transparency by `(1 - t) * 0.05`, so it stays
  visible a little longer before it fades in the same `slashSeconds = 1.0`.

The arc still fades out, draws once per swing and adds no Trail, Aura or Attachment. The
20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `weakSpotGrow = 0.05`: from hit 2 the pooled `HG_HitWeakSpot` grows 5% per later hit (cap +20%,
  four later hits) so the shine reads stronger toward the break; it still hides on the breaking
  blow.
- `weakSpotTint = 0.12`: the weak-spot colour mixes 12% toward the seam/ore hit colour, so ore
  leans warm gold while a seam stays near white-warm. Visual only: no damage, seam health or
  protected `Pickaxe.luau` change.
- `breakDustLift = 0.10` (already in CONFIG, now read): break dust puffs start 0.10 studs higher
  before drifting out, and each pooled `HG_HitDust` part now resets to `PARK` and size `0.22`
  after the 0.42 s fade instead of staying parked at the drifted point.
- `breakShadeDrop = 0.06`: the dark pooled `HG_BreakShade` sinks 0.06 studs while it collapses
  height first (60% of the 0.20 s) then width (40%) over the same `breakShadeSeconds = 0.20`.

Existing layers stay: star flash, forked fresh crack, shockwave ring, dust, falling sparks and
chips, impact frames, layered hit sound and the breaking-blow low knock from pass 58; ore keeps
its warmer 1.15x crack/star/ring read. Old bloom ball stays off (`flash = false`); camera shake
stays opt-in through `/shake`. New print: `[Juice] feel pass 61 ready: shoulder rest
tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust
lift and shade drop`.

### Captures and look check (`captures/pickaxe-feel-pass61/`)

- One proof frame per visible change: `frames/r01-idle-tilt/frame.svg` .. `frames/r12-break-shade-drop/frame.svg`;
  Each frame folder has `frame.svg` and `note.md` (what to look for and whether it looks right or is off); `NOTES.md` lists them all. `look-check.svg` and `LOOK-CHECK.md`
  compare the look with `docs/PICKAXE-SHAPE.md` and the tier look table.
- Flagged weird items (full text in `LOOK-CHECK.md`): (1) all eight tiers share one CC0
  silhouette because `steel`, `titanium`, `obsidian` and `void` are Option A copies of `starter`
  pending Option C re-exports; (2) obsidian and uranium use `flat = true` and remove the cloned
  `SurfaceAppearance` (flat `Slate` + trim, no colour map); (3) the CC0 mesh is thin from the
  edge (0.285 studs after fit); (4) `breakDustLift` was unused and pooled break dust parts were
  left at the drift point, both fixed in round 11; (5) on a breaking blow `breakDust` reuses the
  dust slots just set by `impactDust`, so the plain impact puffs are replaced by the four break
  puffs (existing pass 60 behaviour, left unchanged).
- The frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine lighting,
  mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 61 fit notes (weak spot reads stronger as mining
continues, dark-rock slash readability, weight cues on run contact and landing, grounded break
shadow). The Forge/Metheria/ParticleFX sources are the same ones cited in passes 54-60; no new
claim or URL was added.

### Tests run for pass 61 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 61 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass61_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass61_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12 rounds).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1551 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner`: `Ran 62 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 61` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass61/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 61 by eye (owed on TahaLaptop)

1. Hold each tier in the right fist and on the shoulder rest. The pickaxe is upright in the
   right hand, head above and forward while swinging, shaft on the right shoulder top on rest.
   Check the flagged weird items: same silhouette for all eight tiers, flat Slate on obsidian
   and uranium, thin CC0 edge from the side.
2. Idle: the pick head adds a slow tilt on top of roll, nod, twist, sway, breathe, drift and
   pulse; it stays on the shoulder.
3. Walk: the shaft bends slightly forward/back with each step while the head stays planted.
4. Run: the head nods a little on each foot contact; the flight lift still reads.
5. Jump and land: the shaft sits slightly back in the air; the head settles slightly to the side
   on landing and returns to rest.
6. Swing as down, left and right: the slash core reads a little whiter, the crescent bows a
   little higher through the middle and the tail stays visible a moment longer; still about one
   second, once per swing, no Trail/Aura/Attachment.
7. Mine a seam: the weak-spot shine shows from hit 2, grows a little on later hits, stays near
   white-warm, and hides on the breaking blow. It is visual only.
8. Hit an ore node: the weak spot leans warm gold; the warm gold 1.15x star/crack/ring read still
   stands out from a seam hit.
9. Break a seam or node: break dust rises slightly before drifting out; the dark shade sinks a
   touch while it collapses height first then width over about 0.2 s; the pooled parts reset out
   of sight.
10. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; one hit per
    click; bare hand refused; old bloom flash off; camera shake only with `/shake`.

## Pass 60 feel and look pass (18 Dec 2026)

Pass 60 adds 12 small feel/look changes on top of passes 54-59, plus two research ideas, in
byte-identical BETA and map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau`. It keeps the known-good base hold and arm-follow fix, R6 only, joint
`C0` only, no `Right Shoulder.Transform`, no R15, and no movement changes. TEST ONLY, 0 Studio
Play frames.

### Shoulder rest while idle, walking, running, jumping and landing

- `IDLE_REST_PULSE = 0.004` at `IDLE_REST_PULSE_RATE = 0.46` Hz: a small roll pulse on top of the
  drift, breathe, sway, twist and nod (`bend += sin(t * 0.46) * 0.004`).
- `WALK_REST_PUSH = 0.005`: the shaft settles slightly forward and back with each step
  (`back -= walkWave * 0.005`).
- `RUN_REST_LIFT = 0.008`: the pick head lifts a little on each run flight phase
  (`lift += max(0, sprintWave) * 0.008`).
- `AIR_REST_SIDE = 0.014`: the pick head drifts slightly to the side while airborne
  (`side -= air * 0.014`).
- `LAND_REST_HEAD = 0.006`: the head rolls with the landing settle
  (`headBack += sin(land * pi) * 0.006`).

All five are guarded, additive terms in `PickaxeCarry.feelPose`; the carry still never gates on
movement state, and the right hand stays on the grip with the shaft on the shoulder.

### Lingering slash (about 1 s, one per swing, fades out)

- `slashCrestGlint = 0.06`: the slash crest band glints a touch brighter while it lingers.
- `slashRise = 0.03`: the whole slash sits a little higher as it lingers.
- `slashTailHeat = 0.07`: the trailing slash tail carries a little heat as it lingers.

The arc still lasts `slashSeconds = 1.0`, fades out, draws once per swing and adds no Trail,
Aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes

- `weakSpot = true`, `weakSpotHits = 2`, `weakSpotSeconds = 0.55`, `weakSpotSize = 0.34`,
  `weakSpotMove = 0.42`: from the second hit on a seam a brief pooled white-warm shine
  (`HG_HitWeakSpot`, Neon ball) fades in near the hit point, then relocates after each hit on a
  golden-angle offset so it reads as a moving weak spot. It hides on the breaking blow and
  clears with `clearLook`; `seamHits` is a weak-keyed client table. The Forge Critical Mining
  reference (white glowing spot, moves after strikes, active mining only). Visual only: no
  damage, seam health or protected `Pickaxe.luau` change.
- `breakDust = true`, `breakDustCount = 4`, `breakDustSeconds = 0.42`, `breakDustSize = 0.30`,
  `breakDustDrift = 0.22`: the breaking blow throws a short wider four-puff dust ring from the
  existing pooled dust parts, drifting outward and upward (Mytheria rock break).
- `breakShade = true`, `breakShadeSeconds = 0.20`, `breakShadeWidth = 0.9`,
  `breakShadeHeight = 1.1`: the breaking blow drops a flat dark pooled shade (`HG_BreakShade`)
  facing the camera that collapses in height first (0.6 of the 0.20 s) and then collapses in
  width while fading out (Mytheria shadow collapse).

Existing layers stay: star flash, forked fresh crack, shockwave ring, dust, falling sparks and
chips, impact frames, layered hit sound and the breaking-blow low knock from pass 58; ore keeps
its warmer 1.15x crack/star/ring read. Old bloom ball stays off (`flash = false`); camera shake
stays opt-in through `/shake`.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

The Forge Critical Mining weak spot from AllThings.How (white glowing spot or shiny crack
appears during active mining, moves to a new random spot after strikes, ~2x damage, scales with
pickaxe and bonuses, disappears on a miss or pause) now has a visual-only R6 fit: a pooled
weak-spot shine from hit 2 that relocates each hit. Mytheria rock-break feel (about three frames
of break dust, shadow collapse 0.2 s height first then width, rubble left behind, hit and break
sound together on the final blow) now has a pooled break dust puff and a height-then-width shade
collapse on the breaking blow. URLs are in the research doc.

### Tests run for pass 60 (repo side, TEST ONLY)

- Base check on current main: `python3 -m unittest scripts.test.test_pickaxe_feel_pass60_base`
  -> `Ran 3 tests`, `OK`; focused movement tests `test_move_pose`, `test_move_stride`,
  `test_move_pose_runner`, `test_locomotion_owner` -> `Ran 62 tests`, `OK`.
- Failing-first on the 12 new pass 60 tests before applying the patch: `Ran 12 tests`,
  `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass60_*.py'`
  -> `Ran 15 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1536 tests`, `OK (skipped=211)`.
- BETA and map copies byte-identical with `cmp`; Luau analyzer found no syntax errors; 13 `pickaxe feel pass 60`
  `TEST ONLY` ledger rows; one Central-time zone-less `FROM: BUCK` heading on `BOARD-BUFFY.md`.
  Proof logs and SVG frame mockups are under `captures/pickaxe-feel-pass60/`.

### Play check for pass 60 by eye (owed on TahaLaptop)

1. First check the arm-follow fix in Studio: right arm holds and follows the pickaxe in rest,
   walk, run, jump, landing and swing; the pickaxe stays in the right hand and never floats.
2. Idle: the pick head pulses a small roll on top of the slow drift, breathe, sway, twist and
   nod; it stays on the shoulder.
3. Walk: the shaft pushes slightly forward and back with each step while the head lifts on
   toe-off.
4. Run: the head lifts a little on each flight phase and rolls on push-off.
5. Jump and land: the head drifts slightly to the side in the air and rolls with the landing
   settle.
6. Swing as down, left and right: the slash crest glints, the whole arc sits a touch higher and
   the trailing tail keeps a little heat while it lingers about one second; one slash per swing
   and none added on a hit mid-swing; no Trail, Aura or Attachment.
7. Mine a seam: the first hit shows no shine; from the second hit a brief white-warm weak-spot
   ball fades in near the hit and moves to a new spot after each hit; it vanishes on the
   breaking blow. It is visual only and never changes ore, damage or seam health.
8. Hit an ore node: the warm gold 1.15x star/crack/ring read still stands out from a seam hit.
9. Break a seam or node: a wider four-puff dust ring drifts out and up, and a dark flat shade
   facing the camera collapses in height first then in width over about 0.2 s; the low break
   knock still arrives under the trailing hit tick.
10. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; one hit per
    click; bare hand refused; old bloom flash off; camera shake only with `/shake`.

## Pass 59 feel and look pass (18 Dec 2026)

Pass 59 adds 12 small feel/look changes on top of passes 54-58, in byte-identical BETA and map
copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and `PickaxeJuiceClient.luau`. It keeps the
known-good base hold and arm-follow fix, R6 only, joint `C0` only, no `Right Shoulder.Transform`,
no R15, and no movement changes. TEST ONLY, 0 Studio Play frames.

### Shoulder rest while idle, walking, running, jumping and landing

- `IDLE_REST_DRIFT = 0.005` at `IDLE_REST_DRIFT_RATE = 0.28` Hz: a slow forward/back drift of
  the pick head on top of roll, nod, twist, sway and breathe (`back += sin(t * 0.28) * 0.005`).
- `WALK_REST_LIFT = 0.006`: a small lift of the pick head on each toe-off
  (`lift += max(0, walkWave) * 0.006`).
- `RUN_REST_ROLL = 0.012`: the head rolls to the side on each push-off
  (`side += max(0, sprintWave) * 0.012`).
- `AIR_REST_TIP = 0.012`: the head tips slightly forward while in the air
  (`headBack -= air * 0.012`).
- `LAND_REST_BACK = 0.007`: the pick shifts back as the body absorbs the landing
  (`back -= sin(land * pi) * 0.007`).

All five are guarded, additive terms in `PickaxeCarry.feelPose`; the carry still never gates on
movement state, and the right hand stays on the grip with the shaft on the shoulder.

### Lingering slash (about 1 s, one per swing, fades out)

- `slashRimHeat = 0.08`: the outer rim of the arc warms toward the hot colour as it lingers.
- `slashBend = 0.04`: the centre of the arc bows upward slightly (`bendBand * slashBend`).
- `slashCenterWidth = 0.06`: the middle band thickens slightly so the crescent reads fuller.

The arc still lasts `slashSeconds = 1.0`, fades out, draws once per swing and adds no Trail,
Aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes

- `impactStarCore = 0.16`: the star flash mixes 16% toward white so it pops off dark rock.
- `impactRingWhite = 0.10`: the shockwave ring mixes 10% toward white so it reads clean.
- `sparkLift = 0.08`: sparks lift a little before they drop, so they arc instead of sliding down.
- `impactFrameWarm = 0.08`: the impact frame warms a little more so the flash sinks into the
  hit colour.

Existing layers stay: star flash, forked fresh crack, shockwave ring, dust, falling sparks and
chips, impact frames, layered hit sound and the breaking-blow low knock from pass 58; ore keeps
its warmer 1.15x crack/star/ring read. Old bloom ball stays off (`flash = false`); camera shake
stays opt-in through `/shake`.

### Research added to docs/PICKAXE-FEEL-RESEARCH.md

The Forge Critical Mining weak spot from AllThings.How (white glowing spot or shiny crack,
appears only during active mining, moves randomly after strikes, ~2x damage, scales with pickaxe
and mining bonuses, Dragon Head Pickaxe example), Mytheria rock-break feel (about three frames
of break dust, shadow collapse 0.2 s, hit and break sound together on the final blow, separate
text lanes), and the Adam Does Roblox game-feel feedback stack (feedback within about 100 ms,
scale/colour/sound/particles/motion, shake only for big moments) with URLs in the research doc.

### Tests run for pass 59 (repo side, TEST ONLY)

- Base check on current main: `python3 -m unittest scripts.test.test_pickaxe_feel_pass59_base`
  -> `Ran 3 tests`, `OK`; focused movement tests `test_move_pose`, `test_move_stride`,
  `test_move_pose_runner`, `test_locomotion_owner` -> `Ran 62 tests`, `OK`.
- Failing-first on the 12 new pass 59 tests before applying the patch: `Ran 12 tests`,
  `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass59*.py'`
  -> `Ran 15 tests`, `OK`.
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1521 tests`, `OK (skipped=211)`.
- BETA and map copies byte-identical with `cmp`; Luau analyzer found no syntax errors; 13 `pickaxe feel pass 59`
  `TEST ONLY` ledger rows; one Central-time zone-less `FROM: BUCK` heading on `BOARD-BUFFY.md`.
  Proof logs and SVG frame mockups are under `captures/pickaxe-feel-pass59/`.

### Play check for pass 59 by eye (owed on TahaLaptop)

1. First check the arm-follow fix in Studio: right arm holds and follows the pickaxe in rest,
   walk, run, jump, landing and swing; the pickaxe stays in the right hand and never floats.
2. Idle: the pick head drifts slowly forward and back with the breath on top of roll, nod,
   twist and sway.
3. Walk: the head lifts a little at each toe-off and dips at each foot plant.
4. Run: the head rolls on each push-off and tips/cushions through the stride.
5. Jump and land: the head tips slightly forward in the air and shifts back as the landing is
   absorbed.
6. Swing as down, left and right: the arc rim warms, the centre bows upward and the middle
   band reads fuller while it lingers about one second; one slash per swing and none added on a
   hit mid-swing; no Trail, Aura or Attachment.
7. Hit a seam: the star flash and shockwave ring read whiter, sparks arc up slightly before
   dropping, and the impact frame warms; forked crack, dust, chips and layered tick still fire.
8. Hit an ore node: the warm gold 1.15x star/crack/ring read still stands out from a seam hit.
9. Break a seam or node: crack/ring pop wider and the low break knock still arrives under the
   trailing hit tick.
10. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; one hit per
    click; bare hand refused; old bloom flash off; camera shake only with `/shake`.


## Pass 90 swing stage and seam stage separation, carry agreement (19 Dec 2026)

Pass 90 keeps the two stage families apart and brings carry and juice to one swing stage order. Full pass doc: `docs/PICKAXE-FEEL-PASS90.md`. Fix commit `5bca6000c`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 91 clean-up and coverage after passes 73-90 (19 Dec 2026)

Pass 91 removes dead state fields and old stage reads, makes every phone layout field live and fixes stale phone comments. Full pass doc: `docs/PICKAXE-FEEL-PASS91.md`. Fix commit `129dd5a23`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 92 pooled hit sounds (19 Dec 2026)

Pass 92 hardens the pooled hit sounds: three-sound pool comment fixed, delayed layer/tail/break sounds cancelled by epoch and GUI guard, GUI hide/remove/destroy stops the pool, all play pitches clamp 0.5-2.0 on every play, cleanup covers unequip, tier swap, respawn, teleport, rejoin and GUI hide/destroy, and the ready print lists pool state. Full pass doc: `docs/PICKAXE-FEEL-PASS92.md`. Fix commit `6d05e5962`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 93 suspended carry states (19 Dec 2026)

Pass 93 handles the carried pickaxe while seated, on the owner's hoverboard, platform standing, climbing or swimming: carry suspends and restores arm and grip with no stray RightGrip, clears blend and motion state, cancels a held swing look and restores cleanly on dismount. Low frame gaps stay clamped. Full pass doc: `docs/PICKAXE-FEEL-PASS93.md`. Fix commit `3c6985a83`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 94 HG_Ride riding bridge (19 Dec 2026)

Pass 94 treats HG_Ride (non-empty id on player or character) as riding exactly like HG_Riding true for hoverboard, skates, bike and reli_bike. Carry target, riding check and suspended reason read both; Juice keeps pass 93 watchers and adds HG_Ride watchers with respawn re-read. Switching attributes does not flicker; both gone clears; neither client writes either attribute. Full pass doc: `docs/PICKAXE-FEEL-PASS94.md`. Fix commit `98a3c1170`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 95 mid-swing interruptions (19 Dec 2026)

Pass 95 covers mid-swing card/talk prompt open, tool swap or unequip mid-swing, fast pattern clicks, clicks while suspended, and a server hit one frame late. Carry and Juice detect HG_RevealCardOpen and HG_TalkBox TalkOpen, cancel held look at open, write suspended swing reset once, reset on detach, and skip a duplicate fallback arc for a late hit while keeping the hit look. Full pass doc: `docs/PICKAXE-FEEL-PASS95.md`. Fix commit `fac130d25`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 96 world-state survival (19 Dec 2026)

Pass 96 covers held pickaxe and glow across respawn, rejoin, zone teleport (street, plaza, Cutting House, Great Tree route), tier swap while carry is suspended on a ride or card/talk prompt is open, and toast timing against seam break. Carry keeps suspended attrs and the new tier key immediately on suspended swap, clears leftover carry motion on zone teleport, and Juice clears lastArcWall on a new life. Full pass doc: `docs/PICKAXE-FEEL-PASS96.md`. Fix commit `24a293146`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 97 equip entry (19 Dec 2026)

Pass 97 covers auto-equip on join and fresh respawn, phone tool button while riding or card/talk prompt open, backpack pickup after drop, death drop respawn, and fast double tap equip. Carry resets swing once on every fresh attach, same-tool double attach refreshes suspension, and Juice clears timing and arc clock on every fresh bind so carry settles in the same place and no swing starts by itself. Full pass doc: `docs/PICKAXE-FEEL-PASS97.md`. Fix commit `d15e8dc5d`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 98 tier swap sound and hit beat (19 Dec 2026)

Pass 98 covers higher and lower tier swaps while held, a swing on the swap frame and two quick swings across a swap. Hit beat, break sound and arc use the tier actually equipped; old-tier arcs and delayed old-tier sounds are cancelled. Part A of `docs/PICKAXE-FEEL-PASS98.md` reports all 37 BETA/map mismatches, origin commits and changed constants before/after for origin 3cf6e494d (reported only, not fixed). Fix commit `ccf43efdb`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 99 mid-swing unequip, tier fallback and rejoin load (19 Dec 2026)

Pass 99 checks target 1 line 5521 and finds no real syntax fault (line 5521 is `end`; the only `unbound` is the valid pass 92 ready if-expression). Targets 2-4: mid-swing unequip or disable restores carry and writes one reset, hit sound and delayed layer/tail/break callbacks stop once the tool is gone; missing or unknown tier on a bad or older save falls back to wood with no error and carry reports wood once; join or rejoin load clears leftover arc, carry lean, tier epoch and delayed sound. Pass 98 Part A parity report stands; no origin file edited. Fix commit `d19f96a8b`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 100 milestone: third-beat swap, drop and pickup, rapid tier head and pattern reset finding (19 Dec 2026)

Pass 100 is the milestone pass. Target 2: Carry aborts a third-beat tier swap clean via `swapAbort` and zero pose fields, and Juice clears arc, timing and delayed sound. Target 3: Carry watches character ChildRemoved and tool Unequipped to detach at once, so drop and pickup inside one swing leaves no second carry state or ghost swing. Target 4: Carry resolves grip, handle, shoulder and rest C0 on every tier change and zeroes pose; Juice pickaxeHeadPoint syncs tier in hand first. Target 1: lane reset signal stands, but the three-swing pattern reset lives in protected `MineLifeClient.luau` with no `HG_PickSwingReset` listener; reported as outside-lane fault, not edited. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS100.md` ends with the Pass 100 summary. Fix commit `d01c23a00`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 101 death respawn, stowed teleport, stowed tier swap and respawn juice (19 Dec 2026)

Pass 101 covers death mid-swing then respawn, teleport or zone change while stowed, tier swap while stowed and juice after respawn. Carry clears every motion and pose field on death before detach and reset; teleport keeps full stow weight and tier key; stowed tier swaps keep weight one and new tier grip geometry across same-tool and cross-tool swaps with no pull or swing. Juice death and respawn stop pooled sounds and bump sound and tier epochs so no old sound, arc or delayed callback fires, and the next swing binds and uses the held tier. Target 1 pattern reset stays an outside-lane owner decision in protected `MineLifeClient`; respawn resets through existing CharacterAdded/Removing. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS101.md`. Fix commit `78b632d6d`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 102 mouse drag, fast two-tool swap, impact tool swap and eight-tier grip X (19 Dec 2026)

Pass 102 covers mouse hold and drag, two pickaxes swapped quickly from the Backpack, a swing that lands exactly when the server changes the tool, and the head-to-shaft offset for all eight tiers in hand and stowed. Juice adds a Heartbeat mouse drag poll with the 18 px slop and blocks swing arcs and hit juice while dragging; protected `MineLifeClient` mouse press repeat and touch-only drag cancel are reported as an outside-lane owner decision. Carry clears every other pickaxe in character and Backpack, detaches old state before new attach, clears every swing and pose field before restore and drops state. Juice binds only a pickaxe parented to the current character and drops old impact on a parent mismatch before and after tier sync. Carry reads live per-tier `GripC1` / joint C1 / Handle size for stowed `passC1X` with a matching C1 fallback so all eight tiers share the 0.3833 grip fraction in hand and stowed. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS102.md`. Fix commit `61a425065`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 103 shared 18 px slop, focus-loss clean-up, two-finger drag lock and measured tier grip (19 Dec 2026)

Pass 103 makes mouse and touch use the same strict 18 px straight-line slop, ends Carry and Juice clean on window focus loss mid-drag or mid-swing, keeps drag lock through two-finger swings until all fingers lift, and measures the real longest handle axis for stowed per-tier grip. All five owned pickaxe GLBs are Y-long, not X-long; stowed grip X is 1.26489 for all eight tiers, while protected `Pickaxe.luau` in-hand `GripC1` uses `size.X` and gives 0.0963-0.0993, reported as a protected geometry question. `MineLifeClient` owner faults stand. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS103.md`. Fix commit `973a58492`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 104 in-hand grip report, exact prices, X-long stowed proof and missing-tier fallback (20 Dec 2026)

Pass 104 records the in-hand grip fault for all eight tiers from the five Y-long owned meshes: protected `Pickaxe.luau` `size.X` gives C1 X 0.09630 to 0.09928 at mid-shaft on the +X side, while longest-axis grip is 1.26489 (0.38511 from butt, 11.67%); no protected edit. It reports exact ladder prices with `shards` and `exp` keys, and plainly says Stone is 250 Shards plus 20 exp, not Glimmer. Carry stowed grip is proven at 1.26489 for an X-long test mesh (3.3 x 0.18 x 0.18) and a Y-long real tier (starter 0.25480 x 3.30000 x 1.61345). Carry reports a missing tier mesh once per tier, keeps the visible part fallback and has no error. Protected `MineLifeClient` faults and Pass 98 Part A stand. Full doc `docs/PICKAXE-FEEL-PASS104.md`. Fix commit `5ffee2340`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 105 heavier tier arc and pitch, five-mesh fallback proof and curve report (20 Dec 2026)

Pass 105 maps live ladder `trailWidth` (1.00 wood to 1.50 uranium) to pitch 1.08000 down to 0.96000 (-0.01714 per step) and arc weight 1.00000 up to 1.20000 (+0.02857 per step), so top tiers sound and look heavier and no neighbouring pair sounds the same. It proves all five borrowed meshes missing at once report each of the eight tiers once (8 total), repeat adds 0, visible part fallback keeps one carry state with no ghost and no drop, and down/left/right pattern stays clean on fallback. It reports the live ladder price/power curve with numbers: Shards rises 2.29x-2.60x per step vs break speed 1.03x-1.04x; top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000; TOOL flag jumps once at wood -> stone. Protected files and ladder untouched; owner decisions stand. Full doc `docs/PICKAXE-FEEL-PASS105.md`. Fix commit `970a3d6a0`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 106 fair curve options, gap timing proof, once-per-session ready prints and visual-only arc (20 Dec 2026)

Pass 106 gives Arslan the numbers for the fair curve: price rises 2.2857x-2.6000x per step while break speed rises 1.03x-1.04x. Matching price with speed needs +128.57% to +160.00% per step and gaps 0.00455-0.33615 s, below the 0.70 s floor and 0.6667 s clip. Option B cuts obsidian 21000->9372 and uranium 48000->9679; option C sets top gaps 0.700 s and prices 9720/9720; top 16-hit seam break time is 1.406 s now, 0.00910 s with speed-only, 1.406 s with price-only, 1.400 s with both at floor. It proves the 0.900 to 0.703 s gap chain plays per tier with no dropped beat and resets on swap and rejoin. Carry and Juice add once-per-session ready print guards. Arc weight stays visual only: hit reach stays 13 studs and damage stays stat-driven while uranium arc radius is 2.4 vs wood 2.0 studs. Protected files and ladder untouched; owner decisions stand. Full doc `docs/PICKAXE-FEEL-PASS106.md`. Fix commit `920d671e7`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 107 quiet Juice diagnostics, 13 stud reach, per-player cooldown and non-pickaxe guards (20 Dec 2026)

Pass 107 makes Juice bind a local `print` wrapper: non-ready diagnostics are dropped before `rawPrint` and ready lines print once per session each, so no print runs in a swing, slash or hit path. Hit reach stays 13 studs: 13.0 studs hits, 13.2 studs never hits, and the visual arc radius 2.0 wood to 2.4 uranium never extends real reach. Server cooldown tables `lastSwing` and `lastChar` are keyed per player, so two players at the same seam at the same moment both land and share one break, one pay and one core. Carry and Juice reject non-pickaxe tools and bare hands for carry, swing, look and pickaxe sound, and switching back binds clean. Protected files, ladder curve options A/B/C and Boofy HUD untouched. Full doc `docs/PICKAXE-FEEL-PASS107.md`. Fix commit `7c846bbdc`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 108 fault passthrough, rapid tier watcher cleanup, lantern guard and visible-text safety (20 Dec 2026)

Pass 108 keeps the quiet Juice wrapper but lets genuine tagged faults through to Output every time; real Lua warn and error are not overridden. Ready lines print once per session, including a fresh session after rejoin. Juice releases Tier and Destroying tool watchers on unequip and panel hooks never stack; all eight tiers equipped and unequipped ten times each leave zero leaked watchers, zero leaked Carry connections, one render bind and clean Output. A non-pickaxe lantern in hand gives no carry, no arc and no pickaxe sound while the lantern keeps working. Visible text paths in the lane carry no pass marker or ready string. Protected files, ladder curve A/B/C and Boofy HUD untouched. Full doc `docs/PICKAXE-FEEL-PASS108.md`. Fix commit `ab26ead26`. TEST ONLY, 0 Studio Play frames, no save, no publish.


## Pass 109 marker-only visibleText, thirty tier swaps, leave-in-swing cleanup and faults after ready (20 Dec 2026)

Pass 109 narrows visibleText to explicit marker tokens so normal player text such as Ready?, Get ready and Get ready: now shows unchanged. Thirty tier swaps in ten seconds walk swap serial 1..30 and keep the last tier (`uranium`), with cleared swing timing, one watcher per tool and clean Output; protected server cooldown reads the current tier gap per player. A leave in mid-swing closes every Carry and Juice watcher, connection and swing state with no orphan, and rejoin starts fresh with one swing on the first click. Repeated faults print every time after the ready line, including two faults in the same second. Protected files, ladder curve A/B/C and Boofy HUD untouched. Full doc `docs/PICKAXE-FEEL-PASS109.md`. Fix commit `edbb8484c`. TEST ONLY, 0 Studio Play frames, no save, no publish.
\n\n## Pass 110 lane close-out: one ordered session, twice-run suite, byte-identical pairs and Arslan summary (20 Dec 2026)\n\nPass 110 closes the pickaxe lane with no new behaviour and no lane source edits. One scripted session confirmed seven steps in order: join wood, three swings down, left, right, swap stone and one swing, drop and pickup, teleport stowed, die and respawn, rejoin same save. The full pickaxe suite ran twice in a row with identical 2521-test results, same skips and no flaky test. All 12 Pickaxe BETA/map pairs were checked: 9 identical, 3 protected mismatches left as Pass 98 Part A report. One readable Arslan summary covers passes 75 to 109 player changes, open decisions and Studio checks owed. Full doc `docs/PICKAXE-FEEL-PASS110.md`. Close-out commit `75a462cfc`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n\n## Pass 111 owner decision pack for Arslan (20 Dec 2026)\n\nPass 111 writes one decision pack at `docs/OWNER-DECISIONS.md` so Arslan can answer every open item in one message. It has 16 labelled decisions (12 plain fault fixes, 4 taste), a one-screen phone summary, 12 items that block work now and 4 that can wait. Each item gives the plain question, options, real numbers, what happens if we do nothing and one recommendation. The pack covers the pickaxe curve, grip, fight prints, missing-mesh print, MineLifeClient calls, pass 98 Part A sync, card art, find spacing, HUD toast, Gemkin rows, Save, Talk, award and pickaxe shape. Docs only; no player source, protected file, ladder, card art or Gemkin data changed. Close-out commit `e71cf510b`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n\n## Pass 112 one Studio Play pack for all four lanes (20 Dec 2026)\n\nPass 112 writes `docs/STUDIO-PLAY-PACK.md`: one 60-step Studio Play walk in world order from spawn and street through plaza, Cutting House bench, travel doors both ways, Great Tree route with a full party, cave, deep zone, death and respawn, card page and a find, to pickaxe basics. Each step has a tick box, a device tag, one action and one expected result so a failure is reported by step number. 16 phone-only steps are gathered in one sitting with the same numbers. A Studio Play run is the only thing that can close these owed items. Pack linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE, with one board heading. Docs only; no player source, protected file, card art, Gemkin data or ladder changed. Close-out commit `183ac9c51`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n\n## Pass 113 Luau parse audit (20 Dec 2026)

Pass 113 adds `scripts/test/luau_parse_audit.py` and `docs/PARSE-AUDIT.md`. It walks all 553 `.luau` files in the beta project and the map project with real `luau-analyze`: 548 clean, 5 failing, 0 skipped. All 5 faults are movement files (`FootIK.luau` line 226, `Locomotion.luau` line 50, beta `PlayerMoves.luau` line 611, plus map copies of FootIK and Locomotion); they are reported only, not edited, and need a movement decision. No fault was fixed in this pass. No false alarm from data-table or Studio-only classes; the tool skips those classes. Close-out commit `63f25d8c8`. TEST ONLY, 0 Studio Play frames, no save, no publish. Count mirror after merge is 11158.

## Pass 114 Luau module audit (20 Dec 2026)

Pass 114 adds `scripts/test/luau_module_audit.py`, `scripts/luau_audits.py` and `docs/MODULE-AUDIT.md`. It walks all 553 `.luau` files in beta and map projects, finds every project require and checks the target: 547 clean modules, 6 fault modules, 938 project requires checked, 21 dynamic skips, 2 external; 5 faults left for the owner (4 missing-target, 0 case-mismatch, 1 duplicate-name), 0 fixed; 225 modules nothing requires. Missing targets: map `Client/BetaClientLink.luau:125` `MoveR6Layer` (movement file only in beta), map `Server/Boot.luau:122` live-only `Party`, map `Server/Top/GemkinMine.luau:17` and `Shared/GemkinPools.luau:21` guarded optional `Shared.GemkinMining`. Duplicate: map-flat `Shared/Mining.luau` and map-src `src/shared/Mining.luau` both resolve `ReplicatedStorage.Shared.Mining`. No source edited, no behaviour change; movement, mine, Boofy HUD, protected tier, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` untouched; five movement parse faults left alone. One combined command `python3 scripts/luau_audits.py` runs parse then module audit and ends with one `LUAU AUDITS OK` or `LUAU AUDITS FAIL` line; noted in `docs/BUCK-HANDOFF.md`. 20 fail-first then 20 OK; proof `captures/pickaxe-feel-pass114/`; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Count mirror after merge is 11278.

## Pass 115 left faults on one decisions page (20 Dec 2026)

Pass 115 appends decisions 24 to 28 to `docs/OWNER-DECISIONS.md`; Card Audit Pass 80 rows 17 to 23 stay in the same shape as the existing rows and keeps rows 1 to 16 in place. The six left faults are PARSE-MOVE (five movement parse faults: three typo-level slips, an extra `end` in two files and a broken `if`, each stops that file loading; fix the typos only), MOVE-LAYER (map `Client/BetaClientLink.luau:125` kept as a guarded hook), LIVE-PARTY (map `Server/Boot.luau:122` live-only `Party` kept as a guarded hook), GEMKIN-MAP (`Server/Top/GemkinMine.luau:17` and `Shared/GemkinPools.luau:21` optional `Shared.GemkinMining` probe kept), and MINING-DUP (map-flat `Shared/Mining.luau` and map-src `src/shared/Mining.luau` separated so two files cannot resolve to one name). Total decisions are now 28 with 16 plain fault fixes (3 fixed card text), 4 needs-your-call items and 8 taste choices; 3 marked no decision needed, fixed. Block work now is 14 and can wait is 11. PARSE-MOVE is the plain fault fix with no taste; the other four need Arslan's call. Fast-path answer line updated. Docs only: no player source, no movement file, no mine file, no protected file, no card art, no Gemkin data, no ladder changed. 20 fail-first then 20 OK; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass115/`; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Merged fresh origin card 80 at merge commit `88e5ecc7a`, keeping both sides (rows 17 to 23 and rows 24 to 28). Count mirror after merge is 11318.
