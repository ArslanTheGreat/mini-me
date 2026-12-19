import pathlib, shutil
root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
j = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'
t = j.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('''local lastImpactBreaking = nil
''', '''local lastImpactBreaking = nil
local lastBreakShown = false
''')
rep('''\tlastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = nil, nil, nil, nil
\tlastImpactBreaking = nil
''', '''\tlastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = nil, nil, nil, nil
\tlastImpactBreaking = nil
\tlastBreakShown = false
''')
rep('''\tlocal now = os.clock()
\t-- Pass 9 round 14: a late break echo for the last normal hit is the same hit, not a second burst of juice.
\tlocal breakEcho = breaking == true and lastImpactBreaking == false
\t\tand lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
\tlocal duplicate = lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
\t\tand lastImpactClock ~= nil and (now - lastImpactClock) < 0.05
\tlastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = at, _tier, hitColour, now
\tlastImpactBreaking = breaking == true
\tif breakEcho then
\t\tduplicate = true
\tend
''', '''\tlocal now = os.clock()
\t-- Pickaxe feel pass 87: one click makes one look. A late break event after a shown break hit, or a trailing normal event after a break event that arrived first, is the same click and is dropped.
\tlocal breakRepeat = breaking == true and lastBreakShown == true
\t\tand lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
\tlocal trailingEcho = breaking ~= true and lastBreakShown == true
\t\tand lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
\t-- Pass 9 round 14: a late break echo for the last normal hit is the same hit, not a second burst of juice.
\tlocal breakEcho = breaking == true and lastImpactBreaking == false
\t\tand lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
\tlocal duplicate = lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
\t\tand lastImpactClock ~= nil and (now - lastImpactClock) < 0.05
\tlastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = at, _tier, hitColour, now
\tlastImpactBreaking = breaking == true
\tif breakEcho then
\t\tduplicate = true
\tend
\tif breakRepeat or trailingEcho then
\t\tduplicate = true
\t\tlastBreakShown = false
\tend
''')
rep('''\tlocal hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")
\tflash(at, colour)
''', '''\t-- Pickaxe feel pass 87: PhysicalMining writes MineStr, Stage and LastHitPoints before it fires the normal Impact. If that hit reached Hits (or the seam is Spent), this same click is the breaking hit, so it gets the stronger break look once. A later breaking=true event is only its echo.
\tlocal hitsNow = hitSeam and hitSeam:GetAttribute("MineStr")
\tlocal breaksNow = breaking == true
\tif hitSeam ~= nil then
\t\tif hitSeam:GetAttribute("Spent") == true then
\t\t\tbreaksNow = true
\t\tend
\t\tlocal needNow = hitSeam:GetAttribute("Hits")
\t\tif type(needNow) ~= "number" or needNow ~= needNow or needNow < 1 or math.abs(needNow) == math.huge then
\t\t\tneedNow = 4
\t\tend
\t\tneedNow = math.floor(needNow)
\t\tif type(hitsNow) == "number" and hitsNow == hitsNow and math.abs(hitsNow) ~= math.huge and math.floor(hitsNow) >= needNow then
\t\t\tbreaksNow = true
\t\tend
\tend
\tif breaksNow then
\t\tbreaking = true
\t\tlastImpactBreaking = true
\t\tlastBreakShown = true
\telse
\t\tlastBreakShown = false
\tend
\tlocal hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")
\tflash(at, colour)
''')
rep('''\t\tpoints = hitNumberPoints(pickNow(), hitsBefore, dealt)
\t\t-- Pickaxe feel pass 85: an ore hit always shows 1, never a stale seam LastHitPoints.
''', '''\t\tpoints = hitNumberPoints(pickNow(), hitsBefore, dealt)
\t\t-- Pickaxe feel pass 87: the server writes this click's LastHitPoints before Impact, so the shown number follows this hit, including a breaking hit, not the old segment value or an ore drop.
\t\tif type(dealt) == "number" and dealt == dealt and math.abs(dealt) ~= math.huge and dealt > 0 then
\t\t\tpoints = math.clamp(math.floor(dealt), 1, 2)
\t\telseif breaking == true then
\t\t\tpoints = math.max(1, math.min(2, points))
\t\tend
\t\t-- Pickaxe feel pass 85: an ore hit always shows 1, never a stale seam LastHitPoints.
''')
rep('''print("[Juice] feel pass 86 ready: HG_Juice stays below HUD and menus with sibling z-order, survives respawn, fails quietly when disabled and returns after re-enable, and rebuilds only its own layer when missing")
''', '''print("[Juice] feel pass 86 ready: HG_Juice stays below HUD and menus with sibling z-order, survives respawn, fails quietly when disabled and returns after re-enable, and rebuilds only its own layer when missing")
print("[Juice] feel pass 87 ready: one click makes one look; a breaking hit gets the strong look once, a late or early break event is dropped, and the number follows this click's LastHitPoints")
''')
j.write_text(t)
shutil.copyfile(j, root / 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')
print('patched pass 87')
