import re
from pathlib import Path

STAMP = '2026-12-17 01:04 UTC'
p = Path('SAVE-LOCK.md')
s = p.read_text(encoding='utf-8')
s = re.sub(r'^HOLDER:.*$', 'HOLDER: PARTNER (Buffy)', s, count=1, flags=re.M)
s = re.sub(r'^SINCE:.*$', f'SINCE: {STAMP}', s, count=1, flags=re.M)
s = re.sub(r'^RELEASED BY:.*$', 'RELEASED BY:', s, count=1, flags=re.M)
s = re.sub(r'^EXPIRES:.*$', 'EXPIRES:', s, count=1, flags=re.M)
s = re.sub(r'^PUBLISHED:.*$', 'PUBLISHED: BETA saved v775, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v775.', s, count=1, flags=re.M)
lines = s.splitlines()
out = []
inserted = False
for line in lines:
    out.append(line)
    if not inserted and line.startswith('PUBLISHED:'):
        out.extend([
            '',
            f'## Lock from PARTNER (Buffy), {STAMP}',
            'Lock taken for map audit round 10 on BETA place 102583151469622: reduce or merge the 182 waterfall beams while keeping the look; fix remaining edge and roof dark samples in SunlitQuarter, Plaza and Waterfall; check and fix safe transparent CastShadow parts; continue full audit for critical, gameplay, navigation, visual and performance faults; save once through the gate, release the lock, push proof to origin and post round 10 on BOARD-BOOFY. Not publishing.',
        ])
        inserted = True
p.write_text('\n'.join(out) + '\n', encoding='utf-8')
print('round 10 lock written')
