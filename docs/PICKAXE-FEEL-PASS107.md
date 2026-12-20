# Pickaxe Feel Pass 107 (TEST ONLY)

Base `8fa41f300` on `main`. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Lane source edits only in local `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, copied byte-identical to the map. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `PickaxeJuice.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched. The pass 106 curve options A, B and C stay on the table for Arslan; no ladder value is changed in this pass.

## Target 1 - per-hit Juice diagnostics are quiet

Pass 106 reported these Juice fight-path prints from earlier passes:
- `[Juice] hit ... | blade ... studs from it` (one per hit)
- `[Juice] event type ... value ...` (one per event when DEBUG is true)
- `[Juice] chips failed: ...` and `[Juice] %s failed: ...`
- `[Juice] <tool> in hand: hit juice on` and `[Juice] <tool> tier: ...` (one per equip or swap)
- `[Juice] pickaxe destroyed: hit juice cleared`, `[Juice] pickaxe put away: hit juice cleared`, `[Juice] died: ...`
- `[Juice] feel pass 93: ... cancelled the swing look` and `[Juice] feel pass 103: window focus lost ...`

Pass 107 makes Juice bind a local `print` wrapper (`rawPrint` + `ONCE_PRINTS`) at the top of the file:
- Any message that does not contain `" ready:"` returns before `rawPrint`. Every per-hit, per-swing, per-swap and cancel diagnostic above is silent in Output.
- Any message that contains `" ready:"` prints at most once per session for that exact message, then repeats return early. The pass 105, pass 106 and pass 107 ready lines each appear once at load.
- All existing call sites stay in place; in the `onImpact` hit path they resolve to the local quiet `print`, not global `rawPrint`. `rawPrint` appears only in the wrapper's ready branch. No ready line and no print helper is inside `onImpact`, `chips`, `slash`, `hitSound`, `swingSlash` or `runFx`.
- Prove no output runs in a swing, slash or hit path: the wrapper drops non-ready messages before `rawPrint` (simulated 0 outputs for diagnostic strings), and only the ready branch reaches `rawPrint` once.
- Outside-lane note: protected `PhysicalMining.luau` still prints `[Mining] ... swing ...` and `[Mining] hit point ...` on every landed swing, and protected `MineLifeClient.luau` still prints `[Swing] ...` lines. Those are protected files; reported only, no edit.

## Target 2 - hit reach stays 13 studs while the top-tier arc is 2.4 (wood 2.0)

- Hit reach is server-driven: `PickaxeHit.REACH = 13`; `PhysicalMining.nearestSeam` scans only `if d <= REACH then`, calls `PickaxeHit.inRange(d, facing, REACH)`, and refuses with `if nearestD > REACH then` (`nearest seam ... is ... studs away, reach is 13`). Client `MineLifeClient.reachNow()` reads the tool `Reach` attribute with a `13` fallback; it never reads the arc.
- Visual arc at top tier: `tierArcFor` gives wood `1.00` and uranium `1.20`; base visual radius `2.0` -> wood `2.0000`, uranium `2.4000`. That radius is used only inside Juice `slash` for the `HG_HitArc` parts (`radius`, `length`, `thickness`); it is never sent to the server and never read by `PhysicalMining`, `PickaxeHit` or `MineLifeClient`.
- Numbers at 13.0 vs 13.2 studs with facing `1.0` and reach `13`: `13.0 <= 13` is true and `inRange(13.0, 1.0, 13)` is true -> hit allowed at the edge. `13.2 <= 13` is false and `inRange(13.2, 1.0, 13)` is false -> **a target at 13.2 studs never takes a hit**, even with uranium arc weight `1.20` and visual radius `2.4`.
- The visual arc cannot extend real reach because it only scales mesh parts in the slash pool; the server range check has no arc term. `2.4` studs is below the `13` stud reach, and no arc value can pass a `13.2` stud target through `d <= REACH`.

## Target 3 - two players at the same seam at the same moment (per-player cooldown, one break)

- Server cooldown is per player: `PhysicalMining` holds `local lastSwing = {}` and `local lastChar = {}` keyed by player. Each strike reads `lastSwing[player]` and writes `lastSwing[player] = now` only for the swinging player. There is no shared clock number; player 1's swing never writes or blocks player 2's entry.
- Simultaneous case with both players at `t = 0` on a fresh server: both have `lastSwing[player] == nil`, so both pass the cooldown check and both land. With a 3-hit seam (`Config.seamHits = 3`) and wood picks, player 1 lands hit 1 (`MineStr = 1`) and player 2 lands hit 2 (`MineStr = 2`); no break yet. Each player's next click is gated only by their own `tool.gap` (wood `0.900` s, uranium `0.703` s); a click at `t = 0.1` s by player 1 is refused on player 1's cooldown while player 2's clock is unchanged.
- One break between them: the seam `MineStr` is shared, so the next landed hit reaches `3` and starts the break. The break path guards with `if hits >= needed then if not brokeThis[seam] then ...` and pays once with `if hits >= needed and not seam:GetAttribute("PaidDust") then seam:SetAttribute("PaidDust", true) ...`. Two players landing on the same break moment produce one collapse/core (`brokeThis[seam]`), one pay (`PaidDust`), and `Spent` removes the seam from the target list; the other player gets no second break.
- Numbers: for a 3-hit seam at uranium gap `0.703` s, four swings across two players at `t = 0, 0, 0.703, 0.703` land as hits 1, 2, 3 (break, one core) and the fourth is refused after `Spent`; at most 1 break and 1 core for the pair.

## Target 4 - non-pickaxe tool and bare hand carry nothing, swing nothing, play no pickaxe sound; return clean

- Carry: `PickaxeCarry.targetFor(tool, character)` returns `0` for any Tool with `ToolId ~= "pickaxe"`; `PickaxeCarry.attach` returns `nil` for the same, and `attachInCharacter` walks only children with `ToolId == "pickaxe"`. A non-pickaxe Tool or bare hand never gets a carry state, never gets `HG_PickCarry` or grip writes.
- Juice: `bindTool` returns before binding unless the tool is a `Tool` with `ToolId == "pickaxe"` and parented to the player's character. `swingSlash` returns when `tierKeyInHand() == nil` (bare hand or non-pickaxe). `onImpact` now returns and calls `clearLook()` if the held tool is not a pickaxe (`state.tool:GetAttribute("ToolId") ~= "pickaxe"`) or if `tierKeyInHand() == nil`; `hitSound` returns for the same two cases before any `Sound` is played. A bare hand has `state.tool == nil` and returns at the existing guard.
- No pickaxe sound: `hitSound` checks `Juice.on("sound")`, `state.tool` parent, `ToolId == "pickaxe"` and `tierKeyInHand() ~= nil` before choosing a pooled sound or calling `Play`; a non-pickaxe or bare hand returns with zero sounds played.
- Switching back clean: when the non-pickaxe leaves or is swapped for a pickaxe, `Character.ChildAdded` / `Equipped` binds the pickaxe again (`bindTool`), `bindTool` sets `state.tool`, `state.tierKey` and clears stale arc flags; Carry binds the pickaxe on equip and attaches clean (`targetFor` returns 1..3, one state). Previous juice look is cleared by `releaseTool`/`clearLook`, so the next swing starts clean at stage 1 with the pickaxe's tier sound and arc.

## Outside-lane faults (reported only, no edits)

- Protected `PhysicalMining.luau` per-swing `[Mining]` prints and `MineLifeClient.luau` `[Swing]` prints stay in Output during a fight; lane cannot edit those files. Owner decision.
- Protected `Pickaxe.luau` in-hand `size.X` grip remains from pass 104: `0.09630` to `0.09928` vs longest-axis `1.26489`; all eight tiers affected. Owner decision.
- Protected `Pickaxe.build` prints its own `[Pick] ... no mesh ...` line on each build when a template is missing; lane prints once per tier per session. Owner decision.
- Protected ladder fair curve options A/B/C from pass 106 remain Arslan's decision; no ladder value changed here.
- Protected `MineLifeClient.luau` owner faults stand: mouse press repeat, touch-only drag cancel in `finishPress`, no `HG_PickSwingReset` listener. No edit.
- Pass 98 Part A stands: BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Arslan and Boofy decision.

## Close-out (2026-12-19 19:17 CST (Saturday))

Fix commit `7c846bbdc`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.072s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.055s OK`.
- Focused pickaxe: `Ran 2461 tests in 3.434s FAILED (failures=195, errors=56, skipped=227)`; 2441 baseline tests + 20 pass 107 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.213s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10735` tests (10715 at pass 106 merge + 20 pass 107).

### Proof (`captures/pickaxe-feel-pass107/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 107 (owed on TahaLaptop and the owner's phone)
1. Output check: swing in a fight; no Juice per-hit, per-swap, failed or cancel lines; pass 107 ready lines once at load. Protected `[Mining]` and `[Swing]` lines may stay.
2. Reach check: 13.0 studs hits, 13.2 studs misses with wood and uranium; uranium slash looks 20% bigger but does not reach farther.
3. Two-player seam check: both swings at the same moment land; each player's next click waits only on their own gap; one break and one core between them.
4. Tool check: non-pickaxe and bare hand carry nothing, swing nothing, play no pickaxe sound; switching back returns clean. R6 only, C0 only, no Right Shoulder.Transform, no R15.

### Merge note (2026-12-19 19:19 CST (Saturday))

Merged fresh origin main `bed80a7a1` into pass 107 keeping both sides (pickaxe feel pass 107 + map audit pass 64 + card audit pass 73); no side dropped. Count mirror updated to 10775 tests (origin 10755 + 20 pass 107 tests). Merged checks: pass 107 20 OK; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (same baseline, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; proof ledger clean (PLAY FRAME 0, PC ONLY 4, TEST ONLY 7202); QUEUE OK. TEST ONLY.

### Second merge note (2026-12-19 19:20 CST (Saturday))

Merged fresh origin main `4b7d4f2c9` (NPC audit pass 62) keeping both sides; no side dropped. Count mirror updated to 10795 tests (origin 10775 + 20 pass 107 tests). Merged checks: pass 107 20 OK; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (same baseline, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; proof ledger clean (PLAY FRAME 0, PC ONLY 4, TEST ONLY 7222); QUEUE OK. TEST ONLY.
