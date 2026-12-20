# Pickaxe Feel Pass 108 (TEST ONLY)

Base `32311e500` on `main`. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Lane source edits only in local `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, copied byte-identical to the map. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PhysicalMining.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `PickaxeJuice.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched. The curve option A, B or C is Arslan's; no ladder value changes in this pass.

## Target 1 - the quiet print wrapper never hides a real fault

- Juice keeps the pass 107 quiet `print` wrapper and adds `FAULT_TAGS = { "[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]" }` with `isFaultPrint(message)`. A message with a fault tag goes to `rawPrint` every time, including repeats and the same text twice. A message with `" ready:"` goes to `rawPrint` once per session for that exact text. Every other message returns before `rawPrint`. Only one `rawPrint(...)` call exists in the wrapper.
- Genuine Lua `warn(...)` and `error(...)` are not touched by the wrapper: the lane never assigns `warn` or `error`, and the wrapper shadows only `print`. A real `warn("boom")` or `error("boom")` reaches Output even during a fight. Carry has no quiet wrapper; its two `warn("[Pick] carry attach ...")` calls stay direct.
- Proof: simulated wrapper call with `[Fault]`, `[Warn]`, `[Error]`, `[ERROR]`, `[WARN]` returns output on every call; per-hit diagnostics `[Juice] hit ...`, `[Juice] ... in hand`, `[Juice] ... tier`, `[Juice] ... failed`, put away, destroyed, died, seat cancel and focus lost return 0 outputs.
- Ready line exactly once per session, including across a rejoin: pass 106, 107 and 108 ready lines are one top-level call each with a local guard flag (`FEEL106_READY_PRINTED`, `FEEL107_READY_PRINTED`, `FEEL108_READY_PRINTED` in both modules). Repeat calls in the same session return early (1 output for 3 calls). A rejoin starts a new client session with fresh local guard flags, so each ready line prints exactly once again; a respawn `CharacterAdded` in the same session never prints a ready line (ready calls are top-level only, absent from `watchCharacter`, `onImpact`, `slash`, `hitSound`, `swingSlash`, `runFx`, `step`, `attach` and `detach`). For 2 sessions (join + rejoin) each ready line prints 2 times total, once per session.

## Target 2 - rapid equip and unequip of all eight tiers, ten times each

- Juice: `dropToolWatch(tool)` runs in `releaseTool()` before `state.tool` is cleared. It disconnects `toolTierConns[tool]` and `toolDestroyConns[tool]` and sets both entries to nil. `watchTier` and `watchDestroy` also disconnect the old connection before storing a new one per tool, so a tool never has more than one Tier watcher and one Destroying watcher, and a released tool has zero. `watchPanelOpen()` skips a hook that already holds `record.wrapper` and `unwrapPanelOpen()` restores originals on release, so no wrapper stacks.
- Carry: `attach` keeps at most `st.diedConn`, `st.removedConn` and `st.unequipConn` (3 connections); `detach` disconnects all three and clears `state`; `ensureBound` has one `bound` flag so `BindToRenderStep` runs once, not once per equip.
- Numbers: all eight tiers (`wood`, `stone`, `copper`, `iron`, `gold`, `crystal`, `obsidian`, `uranium`) equipped and unequipped 10 times each = 80 cycles (160 equip/unequip events). Juice tool watchers: 2 during hold, 0 after each release, 0 leaked after all 80 cycles. Carry connections: 3 during hold, 0 after each release, 0 leaked after 80 cycles. Render bind calls: 1 total. Panel open hook wrappers: at most 1 per hook and 0 after release; no callback runs twice. Output stays clean: the only output is each ready line once per session.
- Proof: Python simulation of the same disconnect/replace rules gives peak Juice watchers 2 per tool and 0 leaked, peak Carry watchers 3 and 0 leaked, 1 render bind, peak panel wrappers 1 per hook and 0 leaked, and ready output 3 lines for 3 ready texts across 160 equip events.

## Target 3 - a non-pickaxe tool in hand (lantern or other)

- Carry: `activeNonPickaxe(character, pickaxeTool)` walks the character's children and returns true when a `Tool` child other than the pickaxe has `ToolId ~= "pickaxe"` (for example a lantern). `attach` returns nil while such a tool is in the character, and `step` calls `dropNonPickaxeCarry` at once: it restores the arm/shoulder, drops the stray grip, clears pickaxe attributes and drops the carry state. No joint or head write runs while the lantern is in hand. No write in Carry touches the lantern's properties or attributes; the lane only reads its `ToolId` and clears attributes on pickaxe tools. The lantern keeps its `Enabled`, `Parent` and `ToolId` unchanged.
- Juice: the non-pickaxe branch in `Character.ChildAdded` now calls `releaseTool()` for any non-pickaxe tool in hand, even if an old pickaxe is still parented to the character; the pass 107 guards in `onImpact`, `hitSound` and `swingSlash` still reject non-pickaxe and bare hand. Result: no arc part is shown, no pickaxe pooled sound plays and no pickaxe look runs while the lantern is in hand.
- Proof: simulated lantern equip while a pickaxe was carried -> `attach` nil, carry frames 0, arcs 0, pickaxe sounds 0, lantern fields unchanged; simulated lantern swing -> 0 arc plays, 0 pickaxe sounds, 0 carry writes. Switching back to the pickaxe returns clean as in pass 107.

## Target 4 - pass markers and ready strings never reach player-visible text

- Juice adds `visibleText(text)`: if the text contains `FEEL_PASS_`, `"feel pass"` or `"ready:"`, it returns `""`; otherwise it returns the text. It is applied to both player-visible text writes in the lane: the hit number label (`label.Text = visibleText(hitText)`, values number or `CRITICAL <n>`) and the rare banner (`text = visibleText(text); banner.Text = text`, values core drop text). All other lane `.Text =` writes are empty string resets.
- Scan of every player-visible text path the lane touches: Juice `Text` assignments are `""`, hit number, or banner text after `visibleText`; Juice `.Name` values are fixed internal names (`HG_Juice`, `HG_HitArc`, `HG_HitNumber`, `HG_Number`, `HG_HitSound`, `HG_RareBanner`, and similar) with no marker or ready text; Carry creates no HUD, card or prompt text and writes only numeric or tier-key attributes (`HG_PickCarry*`, `HG_PickSwingReset`, `HG_PickCarryTier`). No `FEEL_PASS_108`, `FEEL_PASS_107`, `feel pass 108 ready`, `feel pass 107 ready`, `printFeel108ReadyOnce` or `visibleText` marker string appears in any `.Text`, `.Name`, prompt, card or attribute value.
- Proof: scan every `.Text =`, `.Name =`, `.ActionText`, `.PlaceholderText`, `SetAttribute(` in both lane files for marker/ready tokens -> 0 hits; simulation of `visibleText` over marker and ready strings returns `""`; normal hit number `12`, `CRITICAL 2` and banner `Rare core` pass unchanged. HUD, card and prompt files are untouched.

## Outside-lane faults (reported only, no edits)

- Protected `PhysicalMining.luau` per-swing `[Mining]` prints and `MineLifeClient.luau` `[Swing]` prints still show in Output during a fight.
- Protected `Pickaxe.luau` in-hand `size.X` grip and protected `Pickaxe.build` per-build missing mesh print stand from pass 104.
- Protected `MineLifeClient.luau` owner faults (mouse press repeat, touch-only drag cancel, no `HG_PickSwingReset` listener) stand.
- Pass 98 Part A parity report stands (BETA/map mismatch files and origin commits).
- Pass 106 fair curve options A, B and C remain Arslan's decision; no ladder edit.

## Close-out (2026-12-19 19:33 CST (Saturday))

Fix commit `ab26ead26`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.062s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.069s OK`.
- Focused pickaxe: `Ran 2481 tests in 4.524s FAILED (failures=195, errors=56, skipped=227)`; 2461 baseline tests + 20 pass 108 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.350s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10815` tests (10795 at origin NPC pass 62 merge + 20 pass 108).

### Proof (`captures/pickaxe-feel-pass108/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 108 (owed on TahaLaptop and the owner's phone)
1. Fault output: per-hit Juice diagnostics silent; tagged fault or real warn/error still shows; ready lines once at load and once in a rejoin session.
2. Rapid equip: all eight tiers on and off ten times each; Output clean, no stacked sound or arc, next swing normal.
3. Lantern: no arc, no pickaxe sound, no pickaxe head movement; lantern works normally; pickaxe returns clean.
4. Visible text: no marker, feel pass tag or ready text in any HUD, card or prompt. R6 only, C0 only, no Right Shoulder.Transform, no R15.

### Merge note (2026-12-19 19:33 CST (Saturday))

Merged fresh origin main `3a9d90cf5` (map audit pass 65) keeping both sides; no side dropped. Count mirror updated to 10835 tests (origin 10815 + 20 pass 108 tests). Merged checks: pass 108 20 OK; focused pickaxe 2481 tests 195 failures 56 errors skipped 227 (same baseline, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; proof ledger clean (PLAY FRAME 0, PC ONLY 4, TEST ONLY 7262); QUEUE OK. TEST ONLY.
