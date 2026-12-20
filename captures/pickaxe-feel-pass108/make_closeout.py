from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "ab26ead26"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass108")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 108 markers and ready guards in Carry and Juice; hashes, parity, protected files and ladder rows unchanged."),
 ("r02-fault-tags", "Target 1: Juice wrapper defines FAULT_TAGS and isFaultPrint, rawPrint is called once, and per-hit diagnostics stay silent."),
 ("r03-fault-prints", "Target 1: genuine tagged Fault, Warn and Error messages print every time including repeats, while per-hit diagnostics print zero."),
 ("r04-warn-error", "Target 1: real Lua warn and error are never overridden; direct Carry warns stay; genuine fault output and quiet diagnostics proof."),
 ("r05-ready-rejoin", "Target 1: ready lines print exactly once per session; repeat calls are silent and a rejoin session prints each ready line once again."),
 ("r06-ready-top", "Target 1: pass 108 ready lines are one top-level call each and absent from respawn, watch and fight paths."),
 ("r07-juice-watchers", "Target 2: Juice releaseTool calls dropToolWatch; tier and destroy connections disconnect and clear; 8 tiers x 10 cycles peak 2 watchers, 0 leaked."),
 ("r08-carry-watchers", "Target 2: Carry detach drops died, removed and unequip connections and state; render bind runs once; 80 cycles peak 3 watchers, 0 leaked."),
 ("r09-panel-stack", "Target 2: panel open hooks skip an already wrapped hook and unwrap restores originals; peak 1 wrapper per hook and 0 after release across 80 cycles."),
 ("r10-cycles-clean", "Target 2: 80 rapid equip and unequip cycles stay quiet; only ready lines print once; no rawPrint or io.write in the fight path."),
 ("r11-carry-nonpick", "Target 3: Carry activeNonPickaxe blocks attach with nil and step runs dropNonPickaxeCarry at once, restoring arm and clearing pickaxe attributes."),
 ("r12-lantern-clean", "Target 3: lantern in hand gives zero carry frames, zero pickaxe writes; lantern Enabled, Parent and ToolId stay unchanged while it keeps working."),
 ("r13-juice-nonpick", "Target 3: Juice releases pickaxe look for any non-pickaxe tool even when old pickaxe stays parented; guards give 0 arcs and 0 pickaxe sounds."),
 ("r14-visible-text", "Target 4: visibleText blocks FEEL_PASS_, feel pass and ready strings; normal hit numbers, CRITICAL 2 and banner text pass unchanged."),
 ("r15-text-paths", "Target 4: hit label and banner both pass through visibleText; every Juice text write is empty reset, hit number or safe banner text."),
 ("r16-visible-scan", "Target 4: scan every Text, Name, ActionText, PlaceholderText and SetAttribute path in lane files; no marker or ready token reaches UI, attribute or prompt."),
 ("r17-attr-values", "Target 4: Carry attribute names and values are numeric or tier keys only; markers and ready text live only in print lines and locals; Juice writes no attributes."),
 ("r18-doc-proof", "Target 1-4: pass 108 doc states fault passthrough, once-per-session rejoin ready, 80 cycles watcher numbers, lantern proof and visible text scan."),
 ("r19-outside", "Outside lane: protected faults reported only, protected files carry no pass 108 marker, ladder rows unchanged, curve A/B/C stays Arslan's."),
 ("r20-guards", "Lane guards hold: refreshed Carry hash pins across 21 old tests, Juice Client hash and size 260501, shared Juice hash 3a55f902f904? exact 3a55f902f904 pinned, parity."),
]
# fix the exact shared hash text in the last round note
rounds[-1] = ("r20-guards", "Lane guards hold: refreshed Carry hash pins across 21 old tests, Juice Client hash and size 260501, shared Juice hash 3a55f902fdc2262a and size 39766, protected files no pass 108 marker, parity.")
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">faults still print</text><rect x="245" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="265" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">8 tiers x 10 cycles</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">lantern clean</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">no leaked watchers; no marker or ready string in HUD, card or prompt</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 108 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 108 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Fault output: swing in a fight; per-hit Juice diagnostics stay silent and ready lines print once at load. Cause a tagged fault print or a real warn/error: it must still appear in Output. Rejoin: each ready line appears once in the new session.
2. Rapid equip check: swap all eight pickaxe tiers on and off ten times each. Output stays clean, there are no double sounds or stacked arcs, and a normal swing after the swaps looks the same as a fresh join.
3. Lantern check: hold a lantern or other non-pickaxe tool. No slash arc, no pickaxe hit sound, no pickaxe head movement. The lantern still lights and works normally. Equip the pickaxe again: it returns clean.
4. Visible text check: hit a seam, open a card, open a tool prompt and read every HUD, card and prompt string. No pass marker, feel pass tag or ready text appears anywhere. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 108 notes (TEST ONLY)

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: Juice quiet wrapper adds `FAULT_TAGS` and `isFaultPrint`; tagged fault messages always reach `rawPrint`, ready lines print once per session, all other quiet diagnostics return before `rawPrint`. Real `warn` and `error` are not overridden; Carry warns stay direct. Ready guards are local per session, so a rejoin prints each ready line once again and a respawn does not.
- Target 2: Juice `releaseTool` calls `dropToolWatch`, disconnecting Tier and Destroying watchers and clearing their entries; `watchPanelOpen` skips an existing wrapper and `unwrapPanelOpen` restores originals. Carry `detach` drops died, removed and unequip connections and state; `ensureBound` runs one render bind. Numbers: 8 tiers x 10 = 80 cycles, Juice peak 2 watchers per tool and 0 leaked, Carry peak 3 and 0 leaked, render bind 1, panel wrapper max 1 per hook and 0 leaked; Output only ready lines.
- Target 3: Carry `activeNonPickaxe` blocks attach and `step` calls `dropNonPickaxeCarry` when a non-pickaxe tool sits in the character; no head or joint writes and no writes to the other tool. Juice non-pickaxe `ChildAdded` releases pickaxe look even if an old pickaxe stays parented; guards give 0 arcs, 0 pickaxe sounds and 0 carry writes, lantern fields unchanged.
- Target 4: Juice `visibleText` returns empty for any text with `FEEL_PASS_`, `feel pass` or `ready:` and is applied to hit label and banner text; all other text writes are empty resets; Carry has no UI text and writes only numeric or tier-key attributes. Scan of every `.Text`, `.Name`, `.ActionText`, `.PlaceholderText`, `SetAttribute` path finds 0 marker or ready tokens.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2481 tests 195 failures 56 errors skipped 227 (2461 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser 3 skipped; full count 10815.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS108.md")
s = p.read_text()
i = s.index("## Checks")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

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
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head, rest = s[:i0], s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 108 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass108_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 108 fault passthrough, rapid tier watcher cleanup, lantern guard and visible-text safety (20 Dec 2026)\n\nPass 108 keeps the quiet Juice wrapper but lets genuine tagged faults through to Output every time; real Lua warn and error are not overridden. Ready lines print once per session, including a fresh session after rejoin. Juice releases Tier and Destroying tool watchers on unequip and panel hooks never stack; all eight tiers equipped and unequipped ten times each leave zero leaked watchers, zero leaked Carry connections, one render bind and clean Output. A non-pickaxe lantern in hand gives no carry, no arc and no pickaxe sound while the lantern keeps working. Visible text paths in the lane carry no pass marker or ready string. Protected files, ladder curve A/B/C and Boofy HUD untouched. Full doc `docs/PICKAXE-FEEL-PASS108.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
if "- **Pass 107 (current, 2026-12-20):**" in s:
    s = s.replace("- **Pass 107 (current, 2026-12-20):**", "- **Pass 107, 2026-12-20:**", 1)
new = "- **Pass 108 (current, 2026-12-20):** `captures/pickaxe-feel-pass108/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS108.md`.\n"
if "- **Pass 107, 2026-12-20:**" in s:
    s = s.replace("- **Pass 107, 2026-12-20:**", new + "- **Pass 107, 2026-12-20:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 108 closed (TEST ONLY)

- **Pass 108 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS108.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; Carry hash `e43e1f1d96bfdcdb`, Juice Client hash `b5ea539fd3ea73a0`, Client size 260501. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PhysicalMining`, `PickaxeLadder`, `PickaxeTiers`, `PickaxeJuice`, `PickaxeHit`, ride, movement, mine, origin files and Boofy HUD untouched. Curve option A/B/C stays Arslan's; no ladder edit. Pass 98 Part A parity report stands.
- **Target 1:** Juice quiet wrapper adds `FAULT_TAGS` and `isFaultPrint`; a tagged fault reaches `rawPrint` every time including repeats, ready lines print once per session, all other diagnostics stay silent. Real Lua `warn` and `error` are never overridden; Carry warns stay direct. Ready guards are local per session, so a rejoin prints each ready line once again and a respawn does not. Ready line exactly once per session, including across a rejoin: 2 sessions give 2 prints each.
- **Target 2:** Juice `releaseTool` calls `dropToolWatch`, disconnecting Tier and Destroying watchers and clearing their weak-table entries; `watchPanelOpen` skips an existing wrapper and `unwrapPanelOpen` restores originals. Carry `detach` drops died, removed and unequip connections and state; `ensureBound` runs one render bind. 8 tiers x 10 = 80 cycles (160 equip/unequip events): Juice peak 2 watchers and 0 leaked, Carry peak 3 and 0 leaked, render bind 1, panel wrapper max 1 per hook and 0 leaked; Output only ready lines.
- **Target 3:** Carry `activeNonPickaxe` blocks attach and `step` calls `dropNonPickaxeCarry` at once when a non-pickaxe tool (lantern) sits in the character; no head or joint write and no write to the other tool. Juice non-pickaxe `ChildAdded` releases pickaxe look even if an old pickaxe stays parented; guards give 0 arcs, 0 pickaxe sounds and 0 carry writes; lantern Enabled, Parent and ToolId unchanged.
- **Target 4:** Juice `visibleText` returns empty for any text with `FEEL_PASS_`, `feel pass` or `ready:` and is applied to hit label and banner text; all other text writes are empty resets. Carry creates no UI text and writes only numeric or tier-key attributes. Scan of every `.Text`, `.Name`, `.ActionText`, `.PlaceholderText`, `SetAttribute` path finds 0 marker or ready tokens; HUD, card and prompt untouched.
- **Checks:** fail-first `Ran 20 tests in 0.062s FAILED (failures=20)`; after fix `Ran 20 tests in 0.069s OK`; focused pickaxe 2481 tests 195 failures 56 errors skipped 227 (2461 baseline + 20, same baseline 251 failures and errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; 20 `pickaxe feel pass 108` TEST ONLY ledger rows; full count mirror 10815; proof `captures/pickaxe-feel-pass108/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 108 items 1-4; Arslan decision on curve option A/B/C and protected ladder/floor/clip edit; owner decision on protected `[Mining]`/`[Swing]` fight prints, `Pickaxe.luau` grip, `Pickaxe.build` missing-mesh print, `MineLifeClient` owner faults and pass 98 Part A map sync; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md"); p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 108 closed (TEST ONLY)\n\n- Pass 108 fix `{FIX}`: quiet Juice wrapper lets tagged faults print every time while per-hit diagnostics stay silent; real warn/error untouched; ready lines once per session, including rejoin. Juice drops Tier and Destroying watchers on release; 8 tiers x 10 cycles = 80 cycles leak 0 watchers and 0 Carry connections, 1 render bind, 0 stacked panel wrappers, clean Output. Non-pickaxe lantern gives 0 carry, 0 arc, 0 pickaxe sound; lantern fields unchanged. visibleText strips FEEL_PASS_, feel pass and ready strings from hit label and banner; scan of all lane text, name and attribute paths finds 0 markers; HUD/card/prompt untouched. Protected files, ladder A/B/C options and Boofy HUD untouched. Fail-first 20 then 20 OK; focused pickaxe 2481 tests 195 failures 56 errors skipped 227 (same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10815; proof captures/pickaxe-feel-pass108/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check and Arslan curve decision.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 108 closed (TEST ONLY)\n\n- Pass 108 fix `{FIX}`: quiet Juice wrapper passes tagged faults every time and keeps per-hit diagnostics silent; real warn/error untouched; ready lines once per session including rejoin. Juice drops Tier/Destroying watchers on release; 80 rapid equip/unequip cycles across 8 tiers leak 0 watchers, 0 Carry connections, 1 render bind, 0 stacked panel wrappers; Output clean. Non-pickaxe lantern gives no carry, arc or pickaxe sound and its fields stay unchanged. visibleText strips markers and ready strings from hit label and banner; scan of all lane visible text, name and attribute paths is clean. Protected files, ladder A/B/C options and Boofy HUD untouched. 20 fail-first then 20 OK; focused pickaxe 2481 tests 195 failures 56 errors skipped 227 (same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10815; proof captures/pickaxe-feel-pass108/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 108\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS108.md`. Target 1: tagged faults always print, per-hit diagnostics silent, real warn/error untouched, ready lines once per session including rejoin. Target 2: 8 tiers x 10 equip/unequip = 80 cycles, 0 leaked Juice watchers, 0 leaked Carry connections, 1 render bind, 0 stacked panel wrappers, clean Output. Target 3: lantern or non-pickaxe gives no carry, arc or pickaxe sound and keeps working; switch back clean. Target 4: visibleText and scan prove no marker or ready string reaches HUD, card or prompt. 20 fail-first then 20 OK; focused pickaxe 2481 tests 195 failures 56 errors skipped 227 (2461 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; proof captures/pickaxe-feel-pass108/. Next pickaxe feel pass is pass 109 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 108 closed: faults still print, ready once per session incl rejoin, 8 tiers x 10 equip cycles no leaks, lantern clean, no marker in visible text; TEST ONLY")
print("closeout wrote", STAMP)
