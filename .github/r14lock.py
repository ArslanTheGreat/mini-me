import subprocess
from pathlib import Path

root = Path.cwd()
lock = root / 'SAVE-LOCK.md'
s = lock.read_text(encoding='utf-8').replace('\r\n', '\n')
old = 'HOLDER: none\nSINCE:\nRELEASED BY: PARTNER (Buffy)\nEXPIRES:\nPUBLISHED: BETA saved v784, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v784.\n'
new = ('HOLDER: PARTNER (Buffy)\n'
       'SINCE: 2026-12-17 04:02 UTC\n'
       'RELEASED BY:\n'
       'EXPIRES:\n'
       'PUBLISHED: BETA saved v784, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v784.\n\n'
       '## Lock from PARTNER (Buffy), 2026-12-17 04:02 UTC\n'
       'Lock taken for map audit round 14 on BETA place 102583151469622 only: reload v784 in Play and test real phone taps at 401x778 portrait and 750x381 landscape for BAG, SHOP, Gemkin cards and card scroll, shop Buy, and Deep Well pull and its card; check new lights by screenshot (9 town interiors, CavernShaft, HG_DeepCavern and deep trail) and fix any room too dark or too bright; check and fix the 2 HG_DeepTrail samples over 22 studs; lower the CaptainHall lantern from 10 studs above the floor; continue audit on phone screens and prompts, Gemkin panels and unchecked BETA places; fix and prove in Play; save once with save_place at the end of the round, release the lock, push proof and source changes, and post round 14 on BOARD-BOOFY. Do not edit or save Hollow Lanterns or Lost Meridian. Not publishing.\n\n')
assert old in s, 'lock header not found'
s = s.replace(old, new, 1)
lock.write_text(s, encoding='utf-8', newline='\n')
subprocess.run(['git', 'rm', '-f', '-q', '.github/r14lock.py', '.github/workflows/tmp-r14lock.yml'], check=True)
subprocess.run(['git', 'add', 'SAVE-LOCK.md'], check=True)
subprocess.run(['git', 'commit', '-q', '-m', 'Round 14 lock: BETA save lock held by PARTNER (Buffy)'], check=True)
for i in range(6):
    r = subprocess.run(['git', 'push', 'origin', 'HEAD:main'])
    if r.returncode == 0:
        break
    subprocess.run(['git', 'fetch', 'origin', 'main'])
    subprocess.run(['git', 'rebase', 'origin/main'])
else:
    raise SystemExit('push failed')
