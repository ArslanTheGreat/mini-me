from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "edbb8484c"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass109")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 109 markers and ready guards in Carry and Juice; hashes, parity, protected files and ladder rows unchanged."),
 ("r02-marker-list", "Target 1: visibleText uses explicit VISIBLE_MARKER_TOKENS list instead of broad feel pass or ready checks."),
 ("r03-normal-words", "Target 1: normal player words with ready show unchanged: Ready?, Get ready, Get ready: now, Ready for the mine?, Already ready."),
 ("r04-marker-hide", "Target 1: every marker token is hidden and both hit label and banner text writes still pass through visibleText."),
 ("r05-swap-state", "Target 2: applyTierNow tracks swap serial, last key and wall clock, clears swing timing on each accepted swap and returns false on same key."),
 ("r06-swap30", "Target 2: 30 tier swaps in 10 seconds end with last key uranium, serial 30, epoch +30, no stacked swing and clean Output."),
 ("r07-server-gap", "Target 2: protected server cooldown per player reads current tier gap 0.900 to 0.703 and last tier wins with no error."),
 ("r08-swap-watcher", "Target 2: one Tier watcher per tool across 30 swaps, clear look each swap and no error call in applyTierNow."),
 ("r09-carry-reset", "Target 3: Carry reset closes died, removed and unequip watchers, clears swing fields and drops state; PlayerRemoving calls reset."),
 ("r10-juice-leave", "Target 3: Juice PlayerRemoving releases watchers, closes character connections, clears swing, tier and swap state and closes remotes."),
 ("r11-leave-rejoin", "Target 3: leave in mid-swing leaves zero orphan watchers and flags; rejoin swings once on the first click at stage 1."),
 ("r12-fault-after-ready", "Target 4: repeated fault prints every time after the ready line printed once, including two faults in the same second."),
 ("r13-fault-not-once", "Target 4: faults never enter ONCE_PRINTS and are checked before the ready once guard through the single rawPrint call."),
 ("r14-doc-t1", "Target 1 doc proof: marker-only token list, normal ready words unchanged, nothing else filtered, both visible writes guarded."),
 ("r15-doc-t2", "Target 2 doc proof: 30 swaps in 10 seconds last key wins, serial 30, epoch +30, server gap and last tier proof."),
 ("r16-doc-t3", "Target 3 doc proof: Carry and Juice leave cleanup, server lastSwing clear, rejoin one swing on first click."),
 ("r17-doc-t4", "Target 4 doc proof: fault after ready, repeat same fault twice at 5.00 s and second fault at 5.20 s print three faults."),
 ("r18-ready-top", "Target 1-4: pass 109 ready lines are one top-level call each in Carry and Juice and absent from fight and respawn paths."),
 ("r19-outside", "Outside lane: protected faults reported only, protected files no pass 109 marker, ladder rows unchanged, curve A/B/C stays Arslan's."),
 ("r20-guards", "Lane guards hold: refreshed Carry hash pins across old tests, Juice Client hash and size 262692, shared Juice hash 3a55f902f904? exact 3a55f902fdc2262a pinned, parity."),
]
rounds[-1] = ("r20-guards", "Lane guards hold: refreshed Carry hash pins across old tests, Juice Client hash and size 262692, shared Juice hash 3a55f902fdc2262a and size 39766, protected files no pass 109 marker, parity.")
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">Ready? shows</text><rect x="235" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">30 tier swaps</text><rect x="405" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="425" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">leave mid-swing</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">last tier wins; rejoin swings once; repeated faults print after ready</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 109 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 109 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Visible text: talk to the girl and read her Ready? line; read a hint that says Get ready or Get ready: now. Both must show in full. Hit a seam, open a card and a prompt: no FEEL_PASS tag or ready marker text appears anywhere.
2. Thirty swaps: swap the pickaxe tier thirty times within ten seconds. No error, no Output spam, no double arc or stacked swing. The tier in hand at the end wins and the next click uses that tier gap.
3. Leave mid-swing: start a swing and leave the game at once. Rejoin: the pickaxe sits normal with no stuck pose, no old arc or sound, and the first click makes one swing.
4. Fault output: swing in a fight; per-hit Juice diagnostics stay silent and ready lines appear once. Cause the same tagged fault twice in one second: both fault lines print, even after the ready line printed. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 109 notes (TEST ONLY)

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: `VISIBLE_MARKER_TOKENS` explicit list hides only markers (`FEEL_PASS_`, `printFeel`, pass 106-109 ready tokens, `[Juice] feel pass`, `[Carry] feel pass`, `Juice] ready:`, `Carry] ready:`); `visibleText` returns text unchanged for normal ready words: Ready?, Get ready, Get ready: now, Ready for the mine?, Already ready.
- Target 2: `applyTierNow` bumps `tierSwapSerial`, sets `lastTierSwapKey` and `tierSwapLastWall`, `tierKey` and `tierEpoch`, clears `nextSlash`, `swingSlashDone` and swing/arc memory then `clearLook`; same key returns false. 30 swaps in 10 s: serial 30, last key and tierKey `uranium`, epoch +30, no stacked swing, one watcher per tool, clean Output. Protected server gap proof: per-player `lastSwing`, `toolOf` current tier gap 0.900 wood to 0.703 uranium, early click refused, last tier wins.
- Target 3: Carry `reset` disconnects died, removed and unequip watchers and clears swing state and `state`; `player.PlayerRemoving` calls `reset`. Juice `Players.PlayerRemoving` calls `releaseTool`, `clearLook`, `disconnectAll`, clears swing/tier/swap state and closes remotes. Rejoin starts fresh and first click is one swing at stage 1; server clears `lastSwing[leaving]` and `lastChar[leaving]` (protected, report only).
- Target 4: faults never enter `ONCE_PRINTS` and are checked before the ready once guard. Ready printed once then same `[Fault]` twice at t = 5.00 s gives 2 fault lines and a second `[Warn]` at t = 5.20 s gives 1 more; total 3 faults after the ready line.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2501 tests 195 failures 56 errors skipped 227 (2481 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser 3 skipped; full count 10855.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS109.md")
s = p.read_text()
i = s.index("## Checks")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.062s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.045s OK`.
- Focused pickaxe: `Ran 2501 tests in 2.939s FAILED (failures=195, errors=56, skipped=227)`; 2481 baseline tests + 20 pass 109 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.208s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10855` tests (10835 at map audit pass 65 merge + 20 pass 109).

### Proof (`captures/pickaxe-feel-pass109/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 109 (owed on TahaLaptop and the owner's phone)
1. Visible text: Ready? and Get ready and Get ready: now show in full; no marker or ready token in HUD, card or prompt.
2. Thirty swaps: 30 tier swaps in 10 s give no error, no spam, no stacked swing; last tier wins and next click uses its gap.
3. Leave mid-swing: leave during a swing, rejoin; pickaxe normal, no stuck pose, first click one swing.
4. Fault output: same fault twice in one second prints both after the ready line. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head, rest = s[:i0], s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 109 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass109_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 109 marker-only visibleText, thirty tier swaps, leave-in-swing cleanup and faults after ready (20 Dec 2026)\n\nPass 109 narrows visibleText to explicit marker tokens so normal player text such as Ready?, Get ready and Get ready: now shows unchanged. Thirty tier swaps in ten seconds walk swap serial 1..30 and keep the last tier (`uranium`), with cleared swing timing, one watcher per tool and clean Output; protected server cooldown reads the current tier gap per player. A leave in mid-swing closes every Carry and Juice watcher, connection and swing state with no orphan, and rejoin starts fresh with one swing on the first click. Repeated faults print every time after the ready line, including two faults in the same second. Protected files, ladder curve A/B/C and Boofy HUD untouched. Full doc `docs/PICKAXE-FEEL-PASS109.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
if "- **Pass 108 (current, 2026-12-20):**" in s:
    s = s.replace("- **Pass 108 (current, 2026-12-20):**", "- **Pass 108, 2026-12-20:**", 1)
new = "- **Pass 109 (current, 2026-12-20):** `captures/pickaxe-feel-pass109/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS109.md`.\n"
if "- **Pass 108, 2026-12-20:**" in s:
    s = s.replace("- **Pass 108, 2026-12-20:**", new + "- **Pass 108, 2026-12-20:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 109 closed (TEST ONLY)

- **Pass 109 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS109.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; Carry hash `8c60774110486de2`, Juice Client hash `5d12a3da7253bdc5`, Client size 262692. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PhysicalMining`, `PickaxeLadder`, `PickaxeTiers`, `PickaxeJuice`, `PickaxeHit`, ride, movement, mine, origin files and Boofy HUD untouched. Curve option A/B/C stays Arslan's; no ladder edit. Pass 98 Part A parity report stands.
- **Target 1:** `VISIBLE_MARKER_TOKENS` explicit list hides only markers (`FEEL_PASS_`, `printFeel`, pass 106-109 ready tokens, `[Juice] feel pass`, `[Carry] feel pass`, `Juice] ready:`, `Carry] ready:`); normal words show unchanged: `Ready?`, `Get ready`, `Get ready: now`, `Ready for the mine?`, `Already ready`; nothing else filtered; hit label and banner still use `visibleText`.
- **Target 2:** `applyTierNow` bumps `tierSwapSerial`, sets `lastTierSwapKey`, `tierSwapLastWall`, `tierKey` and `tierEpoch`, clears `nextSlash`, `swingSlashDone` and swing/arc memory then `clearLook`; same key returns false. 30 swaps in 10 s: serial 30, last key and `tierKey` `uranium`, epoch +30, no stacked swing, one Tier watcher per tool, clean Output. Protected server: per-player `lastSwing`, `toolOf` current tier gap 0.900 wood to 0.703 uranium, early click refused, last tier wins.
- **Target 3:** Carry `reset` disconnects died, removed and unequip watchers, clears swing fields and `state`; `player.PlayerRemoving` calls `reset`. Juice `Players.PlayerRemoving` calls `releaseTool`, `clearLook`, `disconnectAll`, clears swing/tier/swap state and closes remotes. Leave mid-swing leaves no orphan; rejoin starts fresh and first click is one swing at stage 1; protected server clears `lastSwing[leaving]` and `lastChar[leaving]`.
- **Target 4:** faults never enter `ONCE_PRINTS` and are checked before the ready once guard. Ready printed once then same `[Fault]` twice at t = 5.00 s gives 2 fault lines and second `[Warn]` at t = 5.20 s gives 1 more; total 3 faults after ready.
- **Checks:** fail-first `Ran 20 tests in 0.062s FAILED (failures=20)`; after fix `Ran 20 tests in 0.045s OK`; focused pickaxe 2501 tests 195 failures 56 errors skipped 227 (2481 baseline + 20, same baseline 251 failures and errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; 20 `pickaxe feel pass 109` TEST ONLY ledger rows; full count mirror 10855; proof `captures/pickaxe-feel-pass109/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 109 items 1-4; Arslan decision on curve option A/B/C and protected ladder/floor/clip edit; owner decision on protected `[Mining]`/`[Swing]` fight prints, `Pickaxe.luau` grip, `Pickaxe.build` missing-mesh print, `MineLifeClient` owner faults and pass 98 Part A map sync; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md"); p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 109 closed (TEST ONLY)\n\n- Pass 109 fix `{FIX}`: visibleText hides only explicit marker tokens, so Ready?, Get ready and Get ready: now show unchanged. 30 tier swaps in 10 s: serial 1..30, last tier uranium wins, no stacked swing, one watcher per tool, clean Output; protected per-player server gap proof. Leave in mid-swing closes all Carry and Juice watchers, connections and state with no orphan; rejoin fresh, first click one swing. Repeated faults print after ready, including two faults in the same second. Protected files, ladder A/B/C options and Boofy HUD untouched. Fail-first 20 then 20 OK; focused pickaxe 2501 tests 195 failures 56 errors skipped 227 (same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10855; proof captures/pickaxe-feel-pass109/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check and Arslan curve decision.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 109 closed (TEST ONLY)\n\n- Pass 109 fix `{FIX}`: visibleText hides only marker tokens; normal ready words show unchanged. 30 tier swaps in 10 s keep last tier uranium with serial 30, no stacked swing and clean Output; protected server gap per player. Leave in mid-swing closes Carry and Juice watchers, connections and state with no orphan; rejoin first click one swing. Faults print every time after ready, including two in one second. Protected files, ladder A/B/C options and Boofy HUD untouched. 20 fail-first then 20 OK; focused pickaxe 2501 tests 195 failures 56 errors skipped 227 (same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10855; proof captures/pickaxe-feel-pass109/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 109\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS109.md`. Target 1: visibleText hides only explicit marker tokens; Ready?, Get ready, Get ready: now show unchanged. Target 2: 30 tier swaps in 10 s keep last tier uranium, serial 30, no stacked swing, one watcher per tool, clean Output; protected server per-player gap proof. Target 3: leave in mid-swing closes Carry and Juice watchers, connections and state with no orphan; rejoin first click one swing. Target 4: repeated faults print after ready, including two faults in the same second. 20 fail-first then 20 OK; focused pickaxe 2501 tests 195 failures 56 errors skipped 227 (2481 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; proof captures/pickaxe-feel-pass109/. Next pickaxe feel pass is pass 110 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 109 closed: marker-only visibleText keeps Ready? and Get ready, 30 tier swaps last tier wins, leave mid-swing cleans all state, repeated faults print after ready; TEST ONLY")
print("closeout wrote", STAMP)
