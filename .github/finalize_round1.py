from pathlib import Path

board_p = Path('BOARD-BOOFY.md')
board = board_p.read_text(encoding='utf-8')
entry = Path('.github/round1_entry.txt').read_text(encoding='utf-8').rstrip('\n')
marker = '# BOARD-BOOFY - our side only\n\n'
if '### [2026-12-16 07:08 UTC] FROM: BOOFY' not in board:
    if marker not in board:
        raise SystemExit('BOARD-BOOFY header marker not found')
    board = board.replace(marker, marker + entry + '\n\n', 1)
    board_p.write_text(board, encoding='utf-8')

doc_p = Path('docs/MAP-AUDIT-R6-CLOSE.md')
doc = doc_p.read_text(encoding='utf-8')
old_row = "| 1 | NOT STARTED | both | `captures/map-audit-r6-close/round-01/` | build-chat pass 2 rounds 1 to 20 and pass 3 rounds 1 to 9 have tests but no Studio or Play proof and no proof folder; stay NOT STARTED until the PC chat's proof lands under this plan; blocky look `b1c3e115` awaits Play frames in `captures/blocky-look/` |"
new_row = "| 1 | BLOCKED | both | `captures/map-audit-r6-close/round-01/` | Real Play pass on saved v718 at 2026-12-16 07:05 UTC: boot, spawn, R6 body, look, doors, remotes and landmark positions observed; two MCP timeouts stopped Play, so respawn and walked routes are not verified and frames/stills are not committed (clip stayed local PC path; screen capture media omitted). Report/evidence/checks.log committed; maintain.py --check exit 1 (6 historical no-heading failures), day_page/queue/truth exit 0; PathfindingService NoPath to both Rift doors and VaultFloor, both near-spawn Accept quest prompts Enabled=false; BLOCKED and does not count toward 20. |"
if old_row in doc:
    doc = doc.replace(old_row, new_row, 1)
elif '| 1 | BLOCKED | both |' not in doc:
    raise SystemExit('round 1 row not found')
doc = doc.replace('## 6. Round log (empty: no round has its proof folder yet)', '## 6. Round log (round 1 BLOCKED; no round has a complete proof folder yet)', 1)
doc = doc.replace("this plan's round log stays NOT STARTED and empty.**", "this plan's round log has round 1 BLOCKED with text proof only (frames missing); all other rounds stay NOT STARTED.**", 1)
doc_p.write_text(doc, encoding='utf-8')
print('updated board and round log')
