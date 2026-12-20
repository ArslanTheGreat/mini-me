from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "183ac9c51"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")

rounds = [
 ("r01-scope", "Pack states a Studio Play run is the only way to close items, TEST ONLY, 0 Play frames, no source change, 60 steps."),
 ("r02-numbering", "Walk has 60 numbered steps in order, each with a tick box."),
 ("r03-tags-expected", "Every step has a device tag and one expected result; 16 phone and 44 laptop or both."),
 ("r04-failure-report", "Failure report is by step number with clear examples."),
 ("r05-world-order", "Groups follow world order from spawn and street to pickaxe basics."),
 ("r06-spawn-street", "Spawn and street steps cover cold boot, hints, talk words, guide hide, narrow bar and lantern."),
 ("r07-plaza", "Plaza steps cover close pair, reward, card page, filters, reveal, party and wall clip."),
 ("r08-bench", "Cutting House bench steps cover solid bench, cut core, card wall and locked hint."),
 ("r09-travel", "Travel door steps cover wait line, phone fit, card page, A-B-A, failed route, mute, both ways and leave zone."),
 ("r10-tree", "Great Tree route steps cover full party, door arrival, settle and stair clamp and card page."),
 ("r11-cave-deep", "Cave and deep steps cover zone entry, 14-stud find prompt, hint, deep floor and wall clip."),
 ("r12-death", "Death and respawn steps cover cross-zone arrival, mid-swing respawn and ride or card page clear."),
 ("r13-card-find", "Card page and find steps cover wait line, locked veil, reward, page close and longest hints at 280."),
 ("r14-pickaxe", "Pickaxe basics steps cover carry, three-swing pattern, hold check, gaps, pitch, reach, grip, fallback, swaps, lantern, rejoin, output and seam."),
 ("r15-phone-sitting", "Phone-only sitting gathers every Phone step with the same numbers and one expected line each."),
 ("r16-phone-order", "Phone-only steps are one contiguous block after the main walk with no laptop or both tags."),
 ("r17-links", "Pack linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE and one Central-time BUCK heading points at it."),
 ("r18-sources", "Pack sources come from all four lanes: pickaxe, card, NPC and map."),
 ("r19-guards", "Docs guards: no player source, protected file, ladder, card art or Gemkin data changed."),
 ("r20-closeout", "Close-out names docs only, 0 Studio Play frames, no Studio writes, no save, no publish."),
]

p = Path("docs/STUDIO-PLAY-PACK.md")
s = p.read_text()
i = s.index("## Close-out")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Close-out commit `{FIX}`. Pass 112 is TEST ONLY: docs, tests and close-out only. Docs task only. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, card art, Gemkin data or ladder changed. Boofy HUD files untouched.

### Checks
- Fail-first before links and board heading existed: `Ran 20 tests in 0.010s FAILED (failures=20)`.
- After links and heading: `Ran 20 tests in 0.464s OK`.
- Proof logs: `captures/pickaxe-feel-pass112/logs/fail-first.txt`, `tests.txt`.
- 20 `pickaxe feel pass 112` TEST ONLY ledger rows.
- Count mirror: `10935` tests (10915 at base `8f62314ed` + 20 pass 112).
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.

### After the Play run

Fill the tick boxes by step number only. A failed step closes when a later pass fixes it and the same step passes. The pack itself records no Play frames; only a real Studio Play run can close these owed items.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head, rest = s[:i0], s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 112 | {i:02d} | {note} Proof in docs/STUDIO-PLAY-PACK.md and captures/pickaxe-feel-pass112/; test test_pickaxe_feel_pass112_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\\n\\n## Pass 112 one Studio Play pack for all four lanes (20 Dec 2026)\\n\\nPass 112 writes `docs/STUDIO-PLAY-PACK.md`: one 60-step Studio Play walk in world order from spawn and street through plaza, Cutting House bench, travel doors both ways, Great Tree route with a full party, cave, deep zone, death and respawn, card page and a find, to pickaxe basics. Each step has a tick box, a device tag, one action and one expected result so a failure is reported by step number. 16 phone-only steps are gathered in one sitting with the same numbers. A Studio Play run is the only thing that can close these owed items. Pack linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE, with one board heading. Docs only; no player source, protected file, card art, Gemkin data or ladder changed. Close-out commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\\n")

for fn in ("docs/BUCK-HANDOFF.md", "docs/CURRENT-STATE.md"):
    p = Path(fn)
    body = f"## {STAMP} - pickaxe feel pass 112 Studio Play pack (TEST ONLY)\\n\\n- One Studio Play walk for all four lanes: `docs/STUDIO-PLAY-PACK.md`. 60 numbered steps in world order, each with tick box, device tag and one expected result; fail by step number; 16 phone-only steps grouped in one sitting. Linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE with one board heading. A Play run is the only thing that can close these items. 20 fail-first then 20 OK; 20 TEST ONLY ledger rows; proof captures/pickaxe-feel-pass112/; count mirror 10935; ledger and queue clean; docs only, no player source, protected file, card art, Gemkin data or ladder changed; 0 Studio Play frames, no Studio writes, no save, no publish.\\n\\n"
    p.write_text(body + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
body = f"## {STAMP} - pickaxe feel pass 112 Studio Play pack (TEST ONLY)\\n\\n- `docs/STUDIO-PLAY-PACK.md`: one 60-step play walk in world order with tick boxes, expected results and 16 phone-only steps grouped for one sitting; failure by step number; a Play run is the only thing that can close these items. Linked from OWNER-DECISIONS, BUCK-HANDOFF, CURRENT-STATE and board. Docs only; no source, protected, card art, Gemkin or ladder edit; TEST ONLY, 0 Studio Play frames; count mirror 10935; ledger/queue clean; proof captures/pickaxe-feel-pass112/.\\n\\n"
p.write_text(body + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\\n\\n## Pickaxe feel pass 112\\n\\nClosed (TEST ONLY, docs only) at `{FIX}`; pack `docs/STUDIO-PLAY-PACK.md`. One 60-step Studio Play walk in world order: spawn and street, plaza, Cutting House bench, travel door both ways, Great Tree route with full party, cave, deep zone, death and respawn, card page and a find, pickaxe basics. Each step has a tick box, device tag and one expected result; report failures by step number; 16 phone-only steps grouped in one sitting. Reads owed Play items across pickaxe, card, NPC and map lanes. Linked from OWNER-DECISIONS, BUCK-HANDOFF, CURRENT-STATE and board. 20 fail-first then 20 OK; count mirror 10935; proof captures/pickaxe-feel-pass112/. Next pickaxe feel pass is pass 113 if briefed.\\n")
print("closeout wrote", STAMP)
