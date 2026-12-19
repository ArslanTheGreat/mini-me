import pathlib, shutil
root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
j = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'
t = j.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('''local seamSlotCount = 0
local seamStageCue = { stage = 0, slot = 1, seam = nil }
''', '''local seamSlotCount = 0
local seamStageCue = { stage = 0, slot = 1, seam = nil }
-- Pickaxe feel pass 89: slot owner per face, last-seen clock for pruning, reset listeners and cache limits.
local seamSlotOwner = { nil, nil }
local seamLastSeen = setmetatable({}, { __mode = "k" })
local seamStageConns = setmetatable({}, { __mode = "k" })
local SEAM_CACHE_SECONDS = 20
local SEAM_CACHE_RANGE = 40
''')
# drop/prune/watch helpers after clearActiveSeamCue
rep('''local function slash(at: Vector3, colour: Color3)
''', '''-- Pickaxe feel pass 89: drop one seam from every cache and close its reset listeners; optionally clear its cue slot.
local function dropSeamCache(seam, clearCue: boolean)
\tif seam == nil then
\t\treturn
\tend
\tlocal slot = seamSlotIndex[seam]
\tif clearCue and slot then
\t\tclearStageSlot(slot)
\tend
\tif slot and seamSlotOwner[slot] == seam then
\t\tseamSlotOwner[slot] = nil
\tend
\tseamSlotIndex[seam] = nil
\tseamHits[seam] = nil
\tseamStageSeen[seam] = nil
\tseamLastSeen[seam] = nil
\tif seamStageCue.seam == seam then
\t\tseamStageCue.seam = nil
\t\tseamStageCue.stage = 0
\t\tseamStageCue.slot = 1
\t\tstate.impactStage = 0
\t\tstate.impactSlot = 1
\tend
\tlocal conns = seamStageConns[seam]
\tif type(conns) == "table" then
\t\tfor _, conn in ipairs(conns) do
\t\t\tpcall(function()
\t\t\t\tconn:Disconnect()
\t\t\tend)
\t\tend
\tend
\tseamStageConns[seam] = nil
end

-- Pickaxe feel pass 89: prune seams that are gone, far from the hit, or idle past the cache life.
local function pruneSeamCaches(now: number, at: Vector3, keepSeam)
\tlocal stamp = tonumber(now) or 0
\tfor seam, seen in pairs(seamLastSeen) do
\t\tif seam ~= keepSeam then
\t\t\tlocal drop = false
\t\t\tlocal ok, parent = pcall(function()
\t\t\t\treturn seam ~= nil and typeof(seam) == "Instance" and seam.Parent ~= nil
\t\t\tend)
\t\t\tif not ok or not parent then
\t\t\t\tdrop = true
\t\t\telseif type(seen) == "number" and (stamp - seen) > SEAM_CACHE_SECONDS then
\t\t\t\tdrop = true
\t\t\telseif typeof(at) == "Vector3" then
\t\t\t\tlocal posOk, pos = pcall(function()
\t\t\t\t\treturn seam:GetPivot().Position
\t\t\t\tend)
\t\t\t\tif posOk and typeof(pos) == "Vector3" and (pos - at).Magnitude > SEAM_CACHE_RANGE then
\t\t\t\t\tdrop = true
\t\t\t\tend
\t\t\tend
\t\t\tif drop then
\t\t\t\tdropSeamCache(seam, true)
\t\t\tend
\t\tend
\tend
end

-- Pickaxe feel pass 89: when a seam resets to INTACT mid-look, clear its weak count, stage and cue at once.
local function watchSeamStage(seam)
\tif seam == nil or typeof(seam) ~= "Instance" or seamStageConns[seam] ~= nil then
\t\treturn
\tend
\tlocal conns = {}
\tlocal function onChange()
\t\tlocal ok, reset = pcall(function()
\t\t\tlocal st = seam:GetAttribute("Stage")
\t\t\tlocal dmg = seam:GetAttribute("DamageStage")
\t\t\tlocal nm = seam:GetAttribute("StageName")
\t\t\treturn st == 0 or dmg == 0 or nm == "INTACT"
\t\tend)
\t\tif ok and reset then
\t\t\tseamHits[seam] = nil
\t\t\tseamStageSeen[seam] = nil
\t\t\tlocal slot = seamSlotIndex[seam]
\t\t\tif slot then
\t\t\t\tclearStageSlot(slot)
\t\t\tend
\t\t\tif seamStageCue.seam == seam then
\t\t\t\tseamStageCue.seam = nil
\t\t\t\tseamStageCue.stage = 0
\t\t\t\tseamStageCue.slot = 1
\t\t\t\tstate.impactStage = 0
\t\t\t\tstate.impactSlot = 1
\t\t\tend
\t\tend
\tend
\tpcall(function()
\t\ttable.insert(conns, seam:GetAttributeChangedSignal("Stage"):Connect(onChange))
\t\ttable.insert(conns, seam:GetAttributeChangedSignal("StageName"):Connect(onChange))
\t\ttable.insert(conns, seam:GetAttributeChangedSignal("DamageStage"):Connect(onChange))
\tend)
\tif #conns > 0 then
\t\tseamStageConns[seam] = conns
\tend
end

local function slash(at: Vector3, colour: Color3)
''')
# clearLook disconnect conns and clear tables
rep('''\ttable.clear(seamHits)
\t-- Pickaxe feel pass 88: a look reset forgets every seam stage and face slot so the next hit starts fresh.
\ttable.clear(seamStageSeen)
\ttable.clear(seamSlotIndex)
''', '''\t-- Pickaxe feel pass 89: look reset closes every seam reset listener and empties every seam cache.
\tfor seam, conns in pairs(seamStageConns) do
\t\tif type(conns) == "table" then
\t\t\tfor _, conn in ipairs(conns) do
\t\t\t\tpcall(function()
\t\t\t\t\tconn:Disconnect()
\t\t\t\tend)
\t\t\tend
\t\tend
\t\tseamStageConns[seam] = nil
\tend
\ttable.clear(seamStageConns)
\ttable.clear(seamLastSeen)
\tseamSlotOwner[1] = nil
\tseamSlotOwner[2] = nil
\ttable.clear(seamHits)
\t-- Pickaxe feel pass 88: a look reset forgets every seam stage and face slot so the next hit starts fresh.
\ttable.clear(seamStageSeen)
\ttable.clear(seamSlotIndex)
''')
# onImpact prune + jump clamp + slot recycle
rep('''\t-- Pickaxe feel pass 88: track each seam's own stage and face slot. A stage drop means the old segment collapsed or reset, so its old cues clear and the new seam draws fresh. A miss clears the active seam cue.
\tlocal stageNow = seamStageNow(hitSeam, breaking == true)
\tlocal stagePrev = hitSeam and seamStageSeen[hitSeam]
\tlocal slotNow = 1
\tif hitSeam ~= nil then
\t\tslotNow = seamSlotIndex[hitSeam]
\t\tif slotNow == nil then
\t\t\tseamSlotCount = seamSlotCount + 1
\t\t\tslotNow = (seamSlotCount - 1) % 2 + 1
\t\t\tseamSlotIndex[hitSeam] = slotNow
\t\tend
''', '''\t-- Pickaxe feel pass 89: prune gone, far or idle seams before this hit uses its slot.
\tpruneSeamCaches(now, at, hitSeam)
\t-- Pickaxe feel pass 88: track each seam's own stage and face slot. A stage drop means the old segment collapsed or reset, so its old cues clear and the new seam draws fresh. A miss clears the active seam cue.
\tlocal stageNow = seamStageNow(hitSeam, breaking == true)
\tif hitSeam ~= nil then
\t\t-- Pickaxe feel pass 89: bad data cannot jump a normal hit two stages forward; clamp to one stage ahead unless this is a break or Spent.
\t\tlocal spentNow = false
\t\tpcall(function()
\t\t\tspentNow = hitSeam:GetAttribute("Spent") == true
\t\tend)
\t\tlocal prevClamp = seamStageSeen[hitSeam]
\t\tif prevClamp ~= nil and breaking ~= true and not spentNow and stageNow > prevClamp + 1 then
\t\t\tstageNow = math.min(3, prevClamp + 1)
\t\tend
\tend
\tlocal stagePrev = hitSeam and seamStageSeen[hitSeam]
\tlocal slotNow = 1
\tif hitSeam ~= nil then
\t\twatchSeamStage(hitSeam)
\t\tslotNow = seamSlotIndex[hitSeam]
\t\tif slotNow == nil then
\t\t\tseamSlotCount = seamSlotCount + 1
\t\t\tslotNow = (seamSlotCount - 1) % 2 + 1
\t\t\t-- Pickaxe feel pass 89: a recycled slot drops the old owner's cues and state cleanly so returning to that seam starts fresh from its real stage.
\t\t\tlocal oldOwner = seamSlotOwner[slotNow]
\t\t\tif oldOwner ~= nil and oldOwner ~= hitSeam then
\t\t\t\tdropSeamCache(oldOwner, true)
\t\t\tend
\t\t\tseamSlotOwner[slotNow] = hitSeam
\t\t\tseamSlotIndex[hitSeam] = slotNow
\t\tend
\t\tseamLastSeen[hitSeam] = now
''')
rep('''print("[Juice] feel pass 88 ready: crack, ring, weak spot, dust, shade and sound follow the seam Stage; per-seam stage and two face slots stay separate; reset, respawn and rejoin clear every seam cue; one sound per click")
''', '''print("[Juice] feel pass 88 ready: crack, ring, weak spot, dust, shade and sound follow the seam Stage; per-seam stage and two face slots stay separate; reset, respawn and rejoin clear every seam cue; one sound per click")
print("[Juice] feel pass 89 ready: two face slots recycle cleanly across many seams; bad stage data clamps or falls back; seam caches prune gone, idle and far seams; INTACT reset clears cues mid-look; no parts are made per hit")
''')
j.write_text(t)
shutil.copyfile(j, root / 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')
print('patched pass 89')
