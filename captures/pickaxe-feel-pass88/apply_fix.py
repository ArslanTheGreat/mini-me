import pathlib, shutil
root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
j = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'
t = j.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('''local seamHits = setmetatable({}, { __mode = "k" })
''', '''local seamHits = setmetatable({}, { __mode = "k" })
-- Pickaxe feel pass 88: per-seam stage memory, two face cue slots, and the active seam look.
local seamStageSeen = setmetatable({}, { __mode = "k" })
local seamSlotIndex = setmetatable({}, { __mode = "k" })
local seamSlotCount = 0
local seamStageCue = { stage = 0, slot = 1, seam = nil }
''')
# add second cue slots after first pool build
rep('''\ttable.insert(made.breakShades, shadeSlot)
\thitPool = made
\treturn made
end
''', '''\ttable.insert(made.breakShades, shadeSlot)
\t-- Pickaxe feel pass 88: a second ring, crack, weak spot and break shade so two seam faces hit in the same frame keep their own look.
\tfor _ = 1, 1 do
\t\tlocal ring2 = Instance.new("Part")
\t\tring2.Name = "HG_HitRing"
\t\tring2.Shape = Enum.PartType.Cylinder
\t\tring2.Size = Vector3.new(0.04, 0.3, 0.3)
\t\tring2.CFrame = PARK
\t\tring2.Color = Color3.fromRGB(255, 238, 196)
\t\tring2.Material = Enum.Material.Neon
\t\tring2.Transparency = 1
\t\tring2.Anchored = true
\t\tring2.CanCollide = false
\t\tring2.CanQuery = false
\t\tring2.CanTouch = false
\t\tring2.CastShadow = false
\t\tring2.Parent = folder
\t\ttable.insert(made.rings, { part = ring2, token = 0, tween = nil })
\t\tlocal crack2 = { parts = {}, token = 0, tweens = {} }
\t\tfor _ = 1, 3 do
\t\t\tlocal bar = Instance.new("Part")
\t\t\tbar.Name = "HG_HitCrack"
\t\t\tbar.Size = Vector3.new(0.7, 0.06, 0.02)
\t\t\tbar.CFrame = PARK
\t\t\tbar.Color = Color3.fromRGB(255, 244, 220)
\t\t\tbar.Material = Enum.Material.Neon
\t\t\tbar.Transparency = 1
\t\t\tbar.Anchored = true
\t\t\tbar.CanCollide = false
\t\t\tbar.CanQuery = false
\t\t\tbar.CanTouch = false
\t\t\tbar.CastShadow = false
\t\t\tbar.Parent = folder
\t\t\ttable.insert(crack2.parts, bar)
\t\tend
\t\ttable.insert(made.cracks, crack2)
\t\tlocal weak2 = Instance.new("Part")
\t\tweak2.Name = "HG_HitWeakSpot"
\t\tweak2.Shape = Enum.PartType.Ball
\t\tweak2.Size = Vector3.new(0.34, 0.34, 0.34)
\t\tweak2.CFrame = PARK
\t\tweak2.Color = Color3.fromRGB(255, 250, 224)
\t\tweak2.Material = Enum.Material.Neon
\t\tweak2.Transparency = 1
\t\tweak2.Anchored = true
\t\tweak2.CanCollide = false
\t\tweak2.CanQuery = false
\t\tweak2.CanTouch = false
\t\tweak2.CastShadow = false
\t\tweak2.Parent = folder
\t\ttable.insert(made.weakSpots, { part = weak2, token = 0, tween = nil })
\t\tlocal shade2 = Instance.new("Part")
\t\tshade2.Name = "HG_BreakShade"
\t\tshade2.Size = Vector3.new(0.9, 1.1, 0.02)
\t\tshade2.CFrame = PARK
\t\tshade2.Color = Color3.fromRGB(26, 22, 18)
\t\tshade2.Material = Enum.Material.SmoothPlastic
\t\tshade2.Transparency = 1
\t\tshade2.Anchored = true
\t\tshade2.CanCollide = false
\t\tshade2.CanQuery = false
\t\tshade2.CanTouch = false
\t\tshade2.CastShadow = false
\t\tshade2.Parent = folder
\t\ttable.insert(made.breakShades, { part = shade2, token = 0, tween = nil })
\tend
\thitPool = made
\treturn made
end
''')
# helper clear cue slot and stage reader before slash function
rep('''local function slash(at: Vector3, colour: Color3)
''', '''-- Pickaxe feel pass 88: read the seam's own damage stage (Stage, DamageStage, StageName) instead of the swing stage.
local function seamStageNow(seam, breakingHit: boolean): number
\tif seam == nil or typeof(seam) ~= "Instance" then
\t\treturn 0
\tend
\tlocal ok, rawStage = pcall(function()
\t\tlocal stage = seam:GetAttribute("Stage")
\t\tif type(stage) ~= "number" or stage ~= stage or math.abs(stage) == math.huge then
\t\t\tstage = seam:GetAttribute("DamageStage")
\t\tend
\t\treturn stage
\tend)
\tlocal stage = 0
\tif ok and type(rawStage) == "number" and rawStage == rawStage and math.abs(rawStage) ~= math.huge then
\t\tstage = math.clamp(math.floor(rawStage), 0, 3)
\tend
\tlocal spentOk, spent = pcall(function()
\t\treturn seam:GetAttribute("Spent") == true
\tend)
\tif breakingHit or (spentOk and spent) then
\t\tstage = 3
\tend
\treturn stage
end

-- Pickaxe feel pass 88: clear the old stage cues of one seam face before a fresh stage draws.
local function clearStageSlot(slotIndex: number): number
\tlocal made = hitPool
\tif type(made) ~= "table" then
\t\treturn 0
\tend
\tlocal cleared = 0
\tlocal function clearList(list, count)
\t\tif type(list) ~= "table" or #list == 0 then
\t\t\treturn
\t\tend
\t\tfor i = 1, math.min(count or #list, #list) do
\t\t\tlocal slot = list[(slotIndex - 1) % #list + i]
\t\t\tif type(slot) == "table" then
\t\t\t\tslot.token = (slot.token or 0) + 1
\t\t\t\tif slot.tween then
\t\t\t\t\tpcall(function()
\t\t\t\t\t\tslot.tween:Cancel()
\t\t\t\t\tend)
\t\t\t\t\tslot.tween = nil
\t\t\t\tend
\t\t\t\tif type(slot.tweens) == "table" then
\t\t\t\t\tfor _, tw in ipairs(slot.tweens) do
\t\t\t\t\t\tpcall(function()
\t\t\t\t\t\t\ttw:Cancel()
\t\t\t\t\t\tend)
\t\t\t\t\tend
\t\t\t\t\ttable.clear(slot.tweens)
\t\t\t\tend
\t\t\t\tif slot.part and slot.part.Parent then
\t\t\t\t\tslot.part.Transparency = 1
\t\t\t\t\tslot.part.CFrame = PARK
\t\t\t\tend
\t\t\t\tif type(slot.parts) == "table" then
\t\t\t\t\tfor _, part in ipairs(slot.parts) do
\t\t\t\t\t\tif part.Parent then
\t\t\t\t\t\t\tpart.Transparency = 1
\t\t\t\t\t\t\tpart.CFrame = PARK
\t\t\t\t\t\tend
\t\t\t\t\tend
\t\t\t\tend
\t\t\t\tcleared += 1
\t\t\tend
\t\tend
\tend
\tclearList(made.rings, 1)
\tclearList(made.cracks, 1)
\tclearList(made.weakSpots, 1)
\tclearList(made.breakShades, 1)
\treturn cleared
end

local function clearActiveSeamCue()
	if seamStageCue.seam ~= nil then
		seamHits[seamStageCue.seam] = nil
		seamStageSeen[seamStageCue.seam] = nil
		clearStageSlot(seamStageCue.slot or 1)
	end
	seamStageCue.seam = nil
	seamStageCue.stage = 0
	seamStageCue.slot = 1
	state.impactStage = 0
	state.impactSlot = 1
end

local function slash(at: Vector3, colour: Color3)
''')
# stage scaling crack
rep('''\tif breakingHit then
\t\t-- Pickaxe feel pass 57 round 12: the breaking blow pops the crack larger.
\t\tlocal breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)
\t\tlength = length * breakScale
\t\twidth = width * breakScale
\tend
''', '''\t-- Pickaxe feel pass 88: the seam stage makes a late crack longer and wider than a fresh seam crack.
\tlocal seamStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
\tif seamStage > 0 then
\t\tlocal crackStageGain = math.clamp(finiteNumber(CONFIG.impactCrackStageGain, 0.12), 0, 0.4)
\t\tlength = length * (1 + seamStage * crackStageGain)
\t\twidth = width * (1 + seamStage * crackStageGain * 0.5)
\tend
\tif breakingHit then
\t\t-- Pickaxe feel pass 57 round 12: the breaking blow pops the crack larger.
\t\tlocal breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)
\t\tlength = length * breakScale
\t\twidth = width * breakScale
\tend
''')
# ring stage scaling + choose slot
rep('''\tlocal slot = made.rings[1]
''', '''\tlocal slot = made.rings[((seamStageCue.slot or 1) - 1) % #made.rings + 1]
''') if '\tlocal slot = made.rings[1]\n' in t else None
rep('''\tif breakingHit then
\t\t-- Pickaxe feel pass 57 round 12: the breaking blow pushes the shockwave ring a little wider.
\t\tlocal breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)
\t\tsize = size * breakScale
\tend
''', '''\t-- Pickaxe feel pass 88: the ring grows with the seam stage so a seam close to breaking reads wider.
\tlocal seamStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
\tif seamStage > 0 then
\t\tlocal ringStageGain = math.clamp(finiteNumber(CONFIG.impactRingStageGain, 0.10), 0, 0.35)
\t\tsize = size * (1 + seamStage * ringStageGain)
\tend
\tif breakingHit then
\t\t-- Pickaxe feel pass 57 round 12: the breaking blow pushes the shockwave ring a little wider.
\t\tlocal breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)
\t\tsize = size * breakScale
\tend
''')
# dust stage scaling count/size
rep('''\tcount = math.clamp(math.floor(count), 1, #made.dust)
''', '''\tcount = math.clamp(math.floor(count), 1, #made.dust)
\t-- Pickaxe feel pass 88: a later seam stage throws a little more and larger dust.
\tlocal dustStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
\tif dustStage > 0 then
\t\tcount = math.min(#made.dust, count + (if dustStage >= 2 then 1 else 0))
\tend
''')
rep('''\tlocal size = tonumber(CONFIG.dustSize) or 0.22
\tif size ~= size or size <= 0 or math.abs(size) == math.huge then
\t\tsize = 0.22
\tend
''', '''\tlocal size = tonumber(CONFIG.dustSize) or 0.22
\tif size ~= size or size <= 0 or math.abs(size) == math.huge then
\t\tsize = 0.22
\tend
\tlocal dustStageNow = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
\tif dustStageNow > 0 then
\t\tsize = size * (1 + dustStageNow * math.clamp(finiteNumber(CONFIG.impactDustStageGain, 0.08), 0, 0.3))
\tend
''')
# weakSpot choose slot per face and stage count
rep('''\tlocal slot = made.weakSpots[1]
''', '''\tlocal slot = made.weakSpots[((seamStageCue.slot or 1) - 1) % #made.weakSpots + 1]
''') if '\tlocal slot = made.weakSpots[1]\n' in t else None
rep('''\tlocal count = (seamHits[seam] or 0) + 1
\tseamHits[seam] = count
''', '''\tlocal count = (seamHits[seam] or 0) + 1
\t-- Pickaxe feel pass 88: the seam's own stage also drives the weak spot, so a seam one hit from breaking grows stronger.
\tlocal seamStage = math.clamp(finiteNumber(seamStageNow(seam, breakingHit), 0), 0, 3)
\tif seamStage > count then
\t\tcount = seamStage
\tend
\tseamHits[seam] = count
''')
# crack choose slot: find made.cracks[1]
rep('''\tlocal slot = made.cracks[1]
''', '''\tlocal slot = made.cracks[((seamStageCue.slot or 1) - 1) % #made.cracks + 1]
''') if '\tlocal slot = made.cracks[1]\n' in t else None
# breakShade choose slot and stage size before create
rep('''\tlocal slot = made.breakShades[1]
''', '''\tlocal slot = made.breakShades[((seamStageCue.slot or 1) - 1) % #made.breakShades + 1]
''') if '\tlocal slot = made.breakShades[1]\n' in t else None
# clearLook resets
rep('''\ttable.clear(seamHits)
\ttable.clear(impactTimes)
''', '''\ttable.clear(seamHits)
\t-- Pickaxe feel pass 88: a look reset forgets every seam stage and face slot so the next hit starts fresh.
\ttable.clear(seamStageSeen)
\ttable.clear(seamSlotIndex)
\tseamSlotCount = 0
\tseamStageCue.stage = 0
\tseamStageCue.slot = 1
\tseamStageCue.seam = nil
\tstate.impactStage = 0
\tstate.impactSlot = 1
\ttable.clear(impactTimes)
''')
# state fields
rep('''\timpactBreakHit = false,
''', '''\timpactBreakHit = false,
\t-- Pickaxe feel pass 88: active seam stage, face slot and seam for the stage cues.
\timpactStage = 0,
\timpactSlot = 1,
''', 1) if '\timpactBreakHit = false,\n' in t else None
# onImpact stage tracking after breaking inference, before hitsBefore
rep('''\tlocal hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")
\tflash(at, colour)
''', '''\t-- Pickaxe feel pass 88: track each seam's own stage and face slot. A stage drop means the old segment collapsed or reset, so its old cues clear and the new seam draws fresh. A miss clears the active seam cue.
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
\telse
\t\tif seamStageCue.seam ~= nil then
\t\t\tseamHits[seamStageCue.seam] = nil
\t\t\tclearStageSlot(seamStageCue.slot or 1)
\t\t\tseamStageSeen[seamStageCue.seam] = nil
\t\tend
\t\tseamStageCue.seam = nil
\t\tseamStageCue.stage = 0
\t\tseamStageCue.slot = 1
\tend
\tif hitSeam ~= nil then
\t\tif stagePrev ~= nil and (stageNow < stagePrev or stageNow == 0) then
\t\t\tseamHits[hitSeam] = nil
\t\t\tclearStageSlot(slotNow)
\t\t\tstagePrev = 0
\t\tend
\t\tseamStageSeen[hitSeam] = stageNow
\t\tseamStageCue.seam = hitSeam
\t\tseamStageCue.stage = stageNow
\t\tseamStageCue.slot = slotNow
\tend
\tstate.impactStage = stageNow
\tstate.impactSlot = slotNow
\tlocal hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")
\tflash(at, colour)
''')
# miss path clear before return
rep('''\tif hitSeam == nil and _tier ~= "ore" then
\t\treturn
\tend
''', '''\tif hitSeam == nil and _tier ~= "ore" then
\t\tclearActiveSeamCue()
\t\treturn
\tend
''')
# hitSound stage pitch and ore cue
rep('''\tsound.PlaybackSpeed = Juice.pitch() * Juice.hitStreakPitch(state.hitHeat)
''', '''\t-- Pickaxe feel pass 88: sound follows the seam stage a little and warms for an ore hit, still one hit sound per click.
\tlocal soundStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
\tlocal soundStagePitch = 1 + soundStage * math.clamp(finiteNumber(CONFIG.soundStagePitch, 0.03), 0, 0.12)
\tlocal orePitch = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreSoundPitch, 0.92), 0.7, 1.1) else 1
\tsound.PlaybackSpeed = Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch
''')
rep('''print("[Juice] feel pass 87 ready: one click makes one look; a breaking hit gets the strong look once, a late or early break event is dropped, and the number follows this click's LastHitPoints")
''', '''print("[Juice] feel pass 87 ready: one click makes one look; a breaking hit gets the strong look once, a late or early break event is dropped, and the number follows this click's LastHitPoints")
print("[Juice] feel pass 88 ready: crack, ring, weak spot, dust, shade and sound follow the seam Stage; per-seam stage and two face slots stay separate; reset, respawn and rejoin clear every seam cue; one sound per click")
''')
j.write_text(t)
shutil.copyfile(j, root / 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')
print('patched pass 88')
