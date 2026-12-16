import io
p = 'SAVE-LOCK.md'
with io.open(p, 'r', encoding='utf-8', newline='') as f:
    t = f.read()
nl = '\r\n' if '\r\n' in t else '\n'
t = t.replace('HOLDER: none', 'HOLDER: PARTNER (Buffy)', 1)
t = t.replace('SINCE: 2026-12-16 11:50 UTC', 'SINCE: 2026-12-16 12:34 UTC', 1)
lock = nl.join([
    '## Lock from PARTNER (Buffy), 2026-12-16 12:34 UTC',
    'Lock taken for map audit round 4 on BETA place 102583151469622: terrain, ground and geometry audit in real Play on saved v750; find and fix the cast-bucket cap in WorldMotionClient and prove a cast part moving if safe; move TownSign_ARCHIVE, TownSign_BANK, TownSign_MUSEUM, LanternPost1 at Restaurant and rotated PlotWall_S at Tavern clear of doorways; drop Bank_Threshold and RoofStepped2 to supports; leave CaptainHall RESTRICTED and Auction CLOSED signs; keep Archive and Restaurant empty interiors on the polish list; save once through the gate; release the lock; push proof to origin and post round 4 on BOARD-BOOFY. Not publishing.',
    '',
])
marker = '## Lock from PARTNER (Buffy), 2026-12-16 11:50 UTC'
if marker in t:
    t = t.replace(marker, lock + marker, 1)
else:
    t = t.rstrip() + nl + nl + lock
with io.open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(t)
print('lock taken')
