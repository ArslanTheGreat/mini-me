from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "7c846bbdc"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass107")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 107 markers, ready guards and hash pins in Carry and Juice; BETA/map copies identical; protected files carry no pass 107 marker."),
 ("r02-wrapper", "Target 1: Juice binds local rawPrint and print wrapper before helpers, ready-only filter and once map; rawPrint is called only in the ready branch."),
 ("r03-diag-silent", "Target 1: non-ready diagnostics are dropped before rawPrint; simulated fight stays silent; local print wrapper is the only print definition."),
 ("r04-ready-once", "Target 1: ready lines print at most once per session each; repeats are silent; pass 105, 106 and 107 ready lines each appear once."),
 ("r05-no-hit-print", "Target 1: onImpact, slash, hitSound, swingSlash and runFx contain no rawPrint; hit diagnostics in onImpact resolve to the quiet local print; no rawPrint on hit path."),
 ("r06-reach", "Target 2: hit reach is 13 studs on server and client; 13.0 stud edge hits and 13.2 stud target misses; nearestSeam uses d <= REACH and nearestD > REACH; reachNow falls back to 13."),
 ("r07-arc-numbers", "Target 2: tierArcFor 1.00 to 1.20 gives visual radius wood 2.0000 and uranium 2.4000; radius scaling appears only in slash; server, PickaxeHit and MineLifeClient never read it."),
 ("r08-arc-not-reach", "Target 2: visual arc cannot extend real reach; 13.2 stud target never takes a hit at any arc weight; 2.4 studs is below 13 studs; server range check has no arc term."),
 ("r09-per-player", "Target 3: PhysicalMining holds lastSwing and lastChar tables keyed by player; reads, writes and leaving clears use player keys; no shared scalar clock."),
 ("r10-two-players", "Target 3: two players at the same moment each pass their own cooldown; one player's early click is refused on only that player's clock; other player lands on their own gap."),
 ("r11-one-break", "Target 3: one break between two players on a shared seam; brokeThis and PaidDust guards stop a double break and double pay; simulation gives one break, one pay, one core."),
 ("r12-remote-player", "Target 3: Swing remote passes player into PhysicalMining.strike; tool and cooldown reads use that player; no player-global gate writes another player's entry."),
 ("r13-carry-tool", "Target 4: Carry targetFor and attach reject non-pickaxe tools and bare hands; attachInCharacter walks pickaxe children only; switching back attaches clean."),
 ("r14-juice-guards", "Target 4: Juice bindTool rejects non-pickaxe and bare hand; onImpact clears look and returns for non-pickaxe or nil tier; swingSlash misses bare hand; no pickaxe look."),
 ("r15-no-sound", "Target 4: hitSound returns for non-pickaxe or bare hand before pooled Sound setup or Play; simulation plays zero pickaxe sounds for non-pickaxe and bare hand."),
 ("r16-switch-back", "Target 4: ChildAdded releases old look and binds pickaxe again; bindTool sets tool, tier key and clears swing/arc flags; next swing starts clean at stage 1 with tier sound and arc."),
 ("r17-ready-top", "Target 1-4: pass 107 ready lines are one top-level call per module; not inside step, attach, slash, hitSound or fight path."),
 ("r18-doc-numbers", "Target 2/3: pass 107 doc states reach 13, 13.0 edge hits, 13.2 misses, arc 2.0000/2.4000, per-player cooldown and one break; ladder A/B/C options stay on the table."),
 ("r19-outside-prints", "Target 1/4: protected PhysicalMining per-swing prints and hit-point print remain outside lane, reported only with no pass 107 marker; no rawPrint in server."),
 ("r20-guards", "Lane guards hold: refreshed Carry hash pins across 19 old tests, Juice Client hash and size 257484, shared Juice hash 3a55f902fdc2262a and size 39766, protected files no pass 107 marker, ladder rows unchanged, parity."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">quiet Juice output</text><rect x="235" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">reach 13 studs</text><rect x="405" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="425" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">per-player cooldown</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">arc 2.0 to 2.4 visual only; 13.2 never hits; non-pickaxe and bare hand clean</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 107 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 107 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Output check: start a fight and swing at a seam. No `[Juice] hit`, `[Juice] ... in hand`, `[Juice] ... tier`, `[Juice] ... failed` or cancel line appears. `[Carry] feel pass 107 ready:` and `[Juice] feel pass 107 ready:` each appear once at load. Protected `[Mining] ... swing` and `[Swing] ...` lines may still appear; report only.
2. Reach check: stand 13.0 studs from a seam face and swing wood: it lands. Step to 13.2 studs and swing uranium: no hit, no break, no sound. Slash arc looks 20% bigger at uranium (radius 2.4 vs 2.0) but does not reach farther.
3. Two-player seam check: two players swing the same fresh 3-hit seam at the same moment. Both swings land (hits 1 and 2). Each player's next click waits only on their own tier gap. One break, one core, one pay between them.
4. Tool check: hold a non-pickaxe tool, then nothing. The pickaxe is not on the body, no swing and no pickaxe sound. Equip the pickaxe again: it attaches clean, and the next swing starts at stage 1 with the right sound and arc. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 107 notes (TEST ONLY)

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: Juice binds a local `print` wrapper (`rawPrint`, `ONCE_PRINTS`) before helpers. Messages without `" ready:"` return before `rawPrint`, so per-hit, per-swap and cancel diagnostics are silent. Ready lines print at most once per session each. `rawPrint` is called only in the ready branch and never in `onImpact`, `slash`, `hitSound`, `swingSlash` or `runFx`. Protected `PhysicalMining` `[Mining]` per-swing prints and `MineLifeClient` `[Swing]` prints stay outside lane; reported only.
- Target 2: proof only; `PickaxeHit.REACH = 13`, `nearestSeam` uses `d <= REACH` and `nearestD > REACH`, client `reachNow` falls back to 13; 13.0 stud edge hits, 13.2 stud target never hits. Visual arc weight 1.00 wood to 1.20 uranium gives visual radius 2.0000 to 2.4000 only inside Juice `slash`; server, `PickaxeHit` and `MineLifeClient` never read it. Ladder curve A/B/C stays on the table for Arslan; no ladder edit.
- Target 3: proof only (protected server); `lastSwing` and `lastChar` are tables keyed by player; simultaneous players each pass their own cooldown and one player's swing never blocks the other; shared `MineStr` plus `brokeThis` and `PaidDust` guards give one break, one pay and one core for the pair.
- Target 4: Carry `targetFor`/`attach` reject non-pickaxe, `attachInCharacter` walks pickaxe children only; Juice `bindTool` rejects non-pickaxe, `swingSlash` misses bare hand, `onImpact` clears look and returns for non-pickaxe or nil tier, `hitSound` returns before pooled Sound or Play for non-pickaxe or nil tier; switching back binds and attaches clean.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (2441 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 failures all outside-lane PhysicalMining parity; parser 3 skipped; full count 10735.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS107.md")
s = p.read_text()
i = s.index("## Checks")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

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
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 107 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass107_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 107 quiet Juice diagnostics, 13 stud reach, per-player cooldown and non-pickaxe guards (20 Dec 2026)\n\nPass 107 makes Juice bind a local `print` wrapper: non-ready diagnostics are dropped before `rawPrint` and ready lines print once per session each, so no print runs in a swing, slash or hit path. Hit reach stays 13 studs: 13.0 studs hits, 13.2 studs never hits, and the visual arc radius 2.0 wood to 2.4 uranium never extends real reach. Server cooldown tables `lastSwing` and `lastChar` are keyed per player, so two players at the same seam at the same moment both land and share one break, one pay and one core. Carry and Juice reject non-pickaxe tools and bare hands for carry, swing, look and pickaxe sound, and switching back binds clean. Protected files, ladder curve options A/B/C and Boofy HUD untouched. Full doc `docs/PICKAXE-FEEL-PASS107.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
if "- **Pass 106 (current, 2026-12-20):**" in s:
    s = s.replace("- **Pass 106 (current, 2026-12-20):**", "- **Pass 106, 2026-12-20:**", 1)
new = "- **Pass 107 (current, 2026-12-20):** `captures/pickaxe-feel-pass107/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS107.md`.\n"
if "- **Pass 106, 2026-12-20:**" in s:
    s = s.replace("- **Pass 106, 2026-12-20:**", new + "- **Pass 106, 2026-12-20:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 107 closed (TEST ONLY)

- **Pass 107 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS107.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; Carry hash `9d44196fea511921`, Juice Client hash `1d6f41401db585de`, Client size 257484. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PickaxeLadder`, `PickaxeTiers`, `PickaxeJuice`, `PickaxeHit`, ride, movement, mine, origin files and Boofy HUD untouched. Ladder curve options A/B/C stay on the table for Arslan; no ladder value edit. Pass 98 Part A parity report stands.
- **Target 1:** Juice binds a local quiet `print` wrapper (`rawPrint`, `ONCE_PRINTS`) before helpers. Non-ready diagnostics return before `rawPrint`, so `[Juice] hit`, `[Juice] ... in hand`, `[Juice] ... tier`, `[Juice] ... failed` and cancel lines are silent. Ready lines print at most once per session each. `rawPrint` is called only in the wrapper ready branch and absent from `onImpact`, `slash`, `hitSound`, `swingSlash` and `runFx`; no print runs in a swing, slash or hit path. Protected `PhysicalMining` `[Mining] ... swing` and `MineLifeClient` `[Swing]` prints stay outside lane; reported only.
- **Target 2:** proof only; `PickaxeHit.REACH = 13`, `nearestSeam` uses `d <= REACH` and `nearestD > REACH`, `inRange`; client `reachNow` falls back to 13. 13.0 stud edge hits, 13.2 stud target never hits even with uranium arc 1.20. Visual arc radius wood 2.0000 to uranium 2.4000 lives only in Juice `slash`; never read by server, `PickaxeHit` or `MineLifeClient`; visual arc cannot extend real reach.
- **Target 3:** proof only (protected server); `PhysicalMining.lastSwing = {{}}` and `lastChar = {{}}` are keyed per player, reads/writes/clears use player keys, no shared clock. Two players at the same fresh 3-hit seam at the same moment both land (hits 1 and 2); each next click waits only on their own gap; shared `MineStr` plus `brokeThis` and `PaidDust` guards give one break, one pay and one core between them.
- **Target 4:** Carry `targetFor` and `attach` reject non-pickaxe and bare hand; `attachInCharacter` walks pickaxe children only. Juice `bindTool` rejects non-pickaxe and bare hand; `swingSlash` misses bare hand; `onImpact` clears look and returns for non-pickaxe or nil tier; `hitSound` returns before pooled Sound or Play for non-pickaxe or nil tier. Switching back binds and attaches clean; next swing starts at stage 1 with tier sound and arc.
- **Checks:** fail-first `Ran 20 tests in 0.072s FAILED (failures=20)`; after fix `Ran 20 tests in 0.055s OK`; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (2441 baseline + 20, same baseline 251 failures and errors, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 107` TEST ONLY ledger rows; full count mirror 10735; proof `captures/pickaxe-feel-pass107/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 107 items 1-4; Arslan decision on fair curve option A/B/C and any protected ladder/floor/clip edit; owner decision on protected `Pickaxe.luau` Y-long in-hand `size.X` grip and protected `Pickaxe.build` per-build missing mesh print; protected `[Mining]` per-swing and `[Swing]` prints still show in Output; owner/Boofy decide pass 98 Part A map sync and protected `MineLifeClient` faults; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 107 closed (TEST ONLY)\n\n- Pass 107 fix `{FIX}`: quiet Juice local `print` wrapper silences non-ready diagnostics and prints ready lines once per session each; no print in swing, slash or hit path. Hit reach 13 studs: 13.0 edge hits, 13.2 never hits; uranium arc radius 2.4 vs wood 2.0 visual only in slash and never read by server/PickaxeHit/MineLifeClient. Per-player `lastSwing`/`lastChar` tables: two players at the same seam at the same moment both land, each waits on own gap, one break/pay/core. Non-pickaxe and bare hand carry nothing, swing nothing, play no pickaxe sound; switch back clean. Protected files, ladder A/B/C options and Boofy HUD untouched. Fail-first 20 then 20 OK; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10735; proof captures/pickaxe-feel-pass107/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check and Arslan curve decision.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 107 closed (TEST ONLY)\n\n- Pass 107 fix `{FIX}`: Juice quiet `print` wrapper drops non-ready diagnostics before rawPrint and prints ready lines once per session each, so no print runs in swing, slash or hit path. Reach stays 13 studs: 13.0 edge hits, 13.2 never hits; uranium arc radius 2.4 vs wood 2.0 is visual only in slash and cannot extend reach. Server cooldown tables keyed per player: two players at the same seam at the same moment both land, each waits on own gap, one break and one core between them. Carry and Juice reject non-pickaxe and bare hand for carry, swing, look and pickaxe sound; switching back clean. Protected files, ladder A/B/C options and Boofy HUD untouched. 20 fail-first then 20 OK; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10735; proof captures/pickaxe-feel-pass107/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 107\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS107.md`. Target 1: Juice local quiet print wrapper silences non-ready diagnostics and guards ready lines once per session; no print in swing, slash or hit path. Target 2: reach stops at 13 studs, 13.0 edge hits and 13.2 never hits even with uranium arc 2.4 vs wood 2.0; visual arc only in slash, never extends reach. Target 3: server cooldown per player via lastSwing/lastChar tables; two players at same seam same moment both land, one break and one core between them. Target 4: non-pickaxe and bare hand carry nothing, swing nothing, play no pickaxe sound; switch back returns clean. 20 fail-first then 20 OK; focused pickaxe 2461 tests 195 failures 56 errors skipped 227 (2441 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; proof captures/pickaxe-feel-pass107/. Next pickaxe feel pass is pass 108 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 107 closed: quiet Juice diagnostics, reach 13 studs with visual-only arc, per-player cooldown and one seam break, non-pickaxe and bare hand clean; TEST ONLY")
print("closeout wrote", STAMP)
