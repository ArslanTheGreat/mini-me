from pathlib import Path
from datetime import datetime, timezone
import re
p = Path('SAVE-LOCK.md')
t = p.read_text(encoding='utf-8')
if 'HOLDER: none' not in t:
    raise SystemExit('lock is not free')
now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
t = t.replace('HOLDER: none', 'HOLDER: PARTNER (Buffy)', 1)
t = re.sub(r'SINCE: [^\n]+', 'SINCE: ' + now, t, count=1)
entry = '''
## Lock from PARTNER (Buffy), ''' + now + '''
Lock taken for map audit round 8 on BETA place 102583151469622: fix the open round 7 and round 6 items where safe - 16 deep Lamplit glass windows unlit, 3 Lamp foot and Lampwright sign dark beyond 30 studs, hidden west-wall VaultDress stones with no floor, HG_Clutter climb clusters floating 23.5-39.0 studs, Gloaming camp CampTable/DeepBrazier/Pot gaps and DeepFlame overbright, HG_VaultDress Ore sack gaps, HG_Town_Dressing market cluster floating above Tread, RusticFinish stall goods overhang, HG_Gloaming_Reach.Sleeper leftover at (0,-1000000,0), Sunlit area light count, HG_DeepCavern.ShaftLight overbright, 9 unanchored reward/cart lights; continue audit for critical, gameplay, visual and performance faults; save once through the gate, release the lock, push proof and post round 8 on BOARD-BOOFY. Not publishing.
'''
p.write_text(t.rstrip('\n') + '\n' + entry, encoding='utf-8')
print('lock taken', now)
