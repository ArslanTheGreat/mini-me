from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "PASS111_COMMIT"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")

rounds = [
 ("r01-summary-count", "Decision pack exists with one-screen summary and 16 decisions."),
 ("r02-summary-split", "Summary shows 12 plain fault fixes, 4 taste, 12 block now and 4 can wait labels."),
 ("r03-labels", "Every decision has one short label and a fast-path answer line for all 16 labels."),
 ("r04-section-fields", "Every decision section gives question, options, real numbers, do-nothing result and recommendation."),
 ("r05-classification", "Every heading marks taste or plain fault fix and block now or can wait."),
 ("r06-curve", "CURVE gives gaps 0.900 to 0.703 s, top seam 1.406 s, options A/B/C and recommends B."),
 ("r07-grip", "GRIP gives size.X error 0.09630 to 0.09928 against longest axis 1.26489 for all eight tiers."),
 ("r08-prints", "PRINTS covers protected Mining and Swing per-swing Output prints and recommends quiet by default."),
 ("r09-build", "BUILD covers Pickaxe.build missing mesh fallback and once-per-tier print recommendation."),
 ("r10-mine-hit", "MINE-HIT covers mouse press repeat, beginPress and startPatternLoop, recommends one click one swing."),
 ("r11-mine-drag", "MINE-DRAG covers touch-only 18 px drag slop in finishPress, recommends mouse and touch share it."),
 ("r12-mine-reset", "MINE-RESET covers missing HG_PickSwingReset listener, recommends patternReset and idle publish."),
 ("r13-sync", "SYNC covers 37 differing copies, 17 origin and 20 older, three commits and pin refresh."),
 ("r14-art", "ART covers 43 missing jpgs, 132 x 200 JPEG contract, checker command and drawn fallback."),
 ("r15-spacing", "SPACING covers 28 studs, 29 spots, 59 and 35 pairs, 94 moves and wait recommendation."),
 ("r16-toast", "TOAST covers HUD 16 against server 14 and recommends keeping server 14 and aligning HUD."),
 ("r17-gemkin", "GEMKIN covers eight girls, seven plus three extra ore ids, find spots and clean data recommendation."),
 ("r18-extras", "SAVE, TALK, AWARD and SHAPE sections cover the remaining open lane items."),
 ("r19-links-board", "Pack linked from BUCK-HANDOFF and CURRENT-STATE and one short Central-time board heading points at it."),
 ("r20-guards", "Docs task guards: no player source, protected file, ladder, card art or Gemkin data changed."),
]

p = Path("docs/OWNER-DECISIONS.md")
s = p.read_text()
i = s.index("## Close-out")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Close-out commit `{FIX}`. Docs task only. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, ladder, card art or Gemkin data changed. Boofy HUD files untouched.

### Checks
- Fail-first before links and board heading existed: `Ran 20 tests in 0.237s FAILED (failures=20)`.
- After links and heading: `Ran 20 tests in 0.210s OK`.
- Proof logs: `captures/pickaxe-feel-pass111/logs/fail-first.txt`, `tests.txt`.
- 20 `pickaxe feel pass 111` TEST ONLY ledger rows.
- Count mirror: `10915` tests (10895 at base `8070a91c3` + 20 pass 111).
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head, rest = s[:i0], s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 111 | {i:02d} | {note} Proof in docs/OWNER-DECISIONS.md and captures/pickaxe-feel-pass111/; test test_pickaxe_feel_pass111_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\\n\\n## Pass 111 owner decision pack for Arslan (20 Dec 2026)\\n\\nPass 111 writes one decision pack at `docs/OWNER-DECISIONS.md` so Arslan can answer every open item in one message. It has 16 labelled decisions (12 plain fault fixes, 4 taste), a one-screen phone summary, 12 items that block work now and 4 that can wait. Each item gives the plain question, options, real numbers, what happens if we do nothing and one recommendation. The pack covers the pickaxe curve, grip, fight prints, missing-mesh print, MineLifeClient calls, pass 98 Part A sync, card art, find spacing, HUD toast, Gemkin rows, Save, Talk, award and pickaxe shape. Docs only; no player source, protected file, ladder, card art or Gemkin data changed. Close-out commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\\n")

for fn in ("docs/BUCK-HANDOFF.md", "docs/CURRENT-STATE.md"):
    p = Path(fn)
    body = f"## {STAMP} - pickaxe feel pass 111 owner decision pack (TEST ONLY)\\n\\n- One decision pack for Arslan: `docs/OWNER-DECISIONS.md`. 16 labelled decisions (12 plain fault fixes, 4 taste; 12 block now, 4 can wait), one-screen summary, real numbers, do-nothing effect and one recommendation each. Linked here and from CURRENT-STATE; one short heading on BOARD-BUFFY.md. 20 fail-first then 20 OK; 20 TEST ONLY ledger rows; proof captures/pickaxe-feel-pass111/; count mirror 10915; ledger and queue clean; docs only, no player source, protected file, ladder, card art or Gemkin data changed; 0 Studio Play frames, no Studio writes, no save, no publish.\\n\\n"
    p.write_text(body + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
body = f"## {STAMP} - pickaxe feel pass 111 owner decision pack (TEST ONLY)\\n\\n- `docs/OWNER-DECISIONS.md`: 16 labelled decisions (12 plain fault fixes, 4 taste; 12 block now, 4 can wait) with one-screen summary, real numbers and one recommendation each. Linked from BUCK-HANDOFF and CURRENT-STATE, board heading posted. Docs only; no source, protected, ladder, card art or Gemkin edit; TEST ONLY, 0 Studio Play frames; count mirror 10915; ledger/queue clean; proof captures/pickaxe-feel-pass111/.\\n\\n"
p.write_text(body + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\\n\\n## Pickaxe feel pass 111\\n\\nClosed (TEST ONLY, docs only) at `{FIX}`; pack `docs/OWNER-DECISIONS.md`. 16 labelled decisions (12 plain fault fixes, 4 taste; 12 block work now, 4 can wait) with one-screen summary, real numbers, do-nothing result and one recommendation each. Covers curve A/B/C, grip, fight prints, missing-mesh print, MineLifeClient calls, pass 98 Part A sync, 43 missing art files, find spacing 28 studs, HUD toast 16 vs server 14, eight girls and Gemkin ore rows, Save.hydrate, HG_TalkOpen, first-find award and pickaxe shape. Linked in BUCK-HANDOFF, CURRENT-STATE and BOARD-BUFFY. 20 fail-first then 20 OK; count mirror 10915; proof captures/pickaxe-feel-pass111/. Next pickaxe feel pass is pass 112 if briefed.\\n")
print("closeout wrote", STAMP)
