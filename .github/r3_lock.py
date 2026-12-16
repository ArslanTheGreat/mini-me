from pathlib import Path
p = Path('SAVE-LOCK.md')
s = p.read_text(encoding='utf-8')
assert 'HOLDER: none' in s
s = s.replace('HOLDER: none', 'HOLDER: PARTNER (Buffy)', 1)
s = s.replace('SINCE: 2026-12-16 11:25 UTC', 'SINCE: 2026-12-16 11:50 UTC', 1)
marker = '## Lock from PARTNER (Buffy), 2026-12-16 11:25 UTC'
assert marker in s
block = ('## Lock from PARTNER (Buffy), 2026-12-16 11:50 UTC\n'
         'Lock taken for map audit round 3 on BETA place 102583151469622: guard the WorldMotionClient Head fix on saved v750 '
         '(show a cast/scenery part still moves and the player walks beside it), close the three open round 1-2 items '
         '(mine-mouth pathfinding dev-only closure + walked stair test, Accept quest bar screenshot or CoreGui proof, '
         'legacy Handle prompt by-design line), then run round 3 town structure and collision inspection with real Play, '
         'frames and evidence on the saved place. Save once through the gate, keep the lock honest, release, push proof '
         'to origin before BOARD-BOOFY. Not publishing.\n\n')
s = s.replace(marker, block + marker, 1)
p.write_text(s, encoding='utf-8')
print('lock taken')
