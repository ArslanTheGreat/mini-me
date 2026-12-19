import pathlib, shutil

root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
carry = root / 'projects/hidden-gems-beta/src/client/PickaxeCarry.luau'
juice = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'

c = carry.read_text()
def rep(text, old, new):
    assert text.count(old) == 1, (old[:60], text.count(old))
    return text.replace(old, new)

c = rep(c, 'PickaxeCarry.FEEL_PASS_80 = 80\n',
 'PickaxeCarry.FEEL_PASS_80 = 80\n-- Pickaxe feel pass 81: teleport and swing cancel reset the next click to swing one, the stage flag drops to one when not swinging, and spawn or reset announces a clean swing reset.\nPickaxeCarry.FEEL_PASS_81 = 81\nPickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"\n')

c = rep(c, '\t\t\tst.landBoost = 1\n\t\t\tst.shoulderWake = 0\n\t\tend\n',
 '\t\t\tst.landBoost = 1\n\t\t\tst.shoulderWake = 0\n\t\t\t-- Pickaxe feel pass 81: a teleport also cancels any swing in progress and resets the next click to swing one.\n\t\t\tst.wasSwinging = false\n\t\t\tst.shoulderWake = 0\n\t\t\tst.returnHold = 0\n\t\t\tcharacter:SetAttribute("HG_PickSwingReset", os.clock())\n\t\tend\n')

c = rep(c, '\t\tst.wasSwinging = false\n\t\tst.weight = math.clamp(st.weight, 0, 1)\n\t\tst.returnHold = 0\n\tend\n',
 '\t\tst.wasSwinging = false\n\t\tst.weight = math.clamp(st.weight, 0, 1)\n\t\tst.returnHold = 0\n\t\t-- Pickaxe feel pass 81: a cancelled swing resets the hit look timing so the next click starts at swing one.\n\t\tcharacter:SetAttribute("HG_PickSwingReset", os.clock())\n\tend\n')

c = rep(c, '\tlocal stageShown = tonumber(rawStage) or 1\n\tif stageShown ~= stageShown or stageShown == math.huge or stageShown == -math.huge then\n\t\tstageShown = 1\n\tend\n\tcharacter:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))\n',
 '\tlocal stageShown = tonumber(rawStage) or 1\n\tif stageShown ~= stageShown or stageShown == math.huge or stageShown == -math.huge then\n\t\tstageShown = 1\n\tend\n\t-- Pickaxe feel pass 81: when no swing is active, the reported carry stage drops to swing one so a stale combo stage cannot leak into the next click.\n\tif not swingingNow then\n\t\tstageShown = 1\n\tend\n\tcharacter:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))\n')

c = rep(c, '\tclearAttributes(character, tool)\n\tlocal st = {\n',
 '\tclearAttributes(character, tool)\n\t-- Pickaxe feel pass 81: a fresh attach starts the reported carry stage at swing one.\n\tcharacter:SetAttribute("HG_PickCarryStage", 1)\n\tlocal st = {\n')

c = rep(c, '\tif current then\n\t\tclearAttributes(current, nil)\n\t\tfor _, child in ipairs(current:GetChildren()) do\n',
 '\tif current then\n\t\tclearAttributes(current, nil)\n\t\t-- Pickaxe feel pass 81: a respawn or unequip reset tells the hit look to clear its swing timing.\n\t\tcurrent:SetAttribute("HG_PickSwingReset", os.clock())\n\t\tfor _, child in ipairs(current:GetChildren()) do\n')

c = rep(c, 'print("[Carry] feel pass 80 ready: every tier key maps by exact string wood, stone, copper, iron, gold, crystal, obsidian, uranium; HG_PickCarryTier reports the tool tier key and clears with carry flags")\n',
 'print("[Carry] feel pass 80 ready: every tier key maps by exact string wood, stone, copper, iron, gold, crystal, obsidian, uranium; HG_PickCarryTier reports the tool tier key and clears with carry flags")\nprint("[Carry] feel pass 81 ready: teleport and swing cancel reset the next click to swing one, idle stage reports one, fresh attach and reset clear swing timing")\n')

j = juice.read_text()
j = rep(j, 'local function swingSlash()\n',
 '-- Pickaxe feel pass 81: one reader for the swing frame attribute so the watcher, the swing-start arc and the hit look agree on the same frame.\nlocal function swingFrameNow(character)\n\tif character == nil or typeof(character) ~= "Instance" then\n\t\treturn nil\n\tend\n\tlocal frame = character:GetAttribute("HG_SwingFrameNow")\n\tif type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then\n\t\treturn nil\n\tend\n\treturn frame\nend\n\nlocal function swingSlash()\n')

j = rep(j, '\tstate.swingSlashDone = true\n\trunFx("slash", slash, at, profileNow().glow)\nend\n',
 '\tstate.swingSlashDone = true\n\t-- Pickaxe feel pass 81: remember the swing frame that started the arc so it matches the hit look frame.\n\tstate.slashFrame = swingFrameNow(state.character)\n\trunFx("slash", slash, at, profileNow().glow)\nend\n')

j = rep(j, '\tnextSlash = 0,\n\tswingSlashDone = false,\n\tlastComboPhase = nil,\n',
 '\tnextSlash = 0,\n\tswingSlashDone = false,\n\tlastComboPhase = nil,\n\t-- Pickaxe feel pass 81: swing timing memory for frame drops, late clicks and hit look alignment.\n\tlastSwingWall = nil,\n\timpactFrame = nil,\n\tslashFrame = nil,\n')

j = rep(j, '\tstate.lastSwingFrame = nil\n\tstate.lastComboPhase = nil\n\ttable.clear(seamHits)\n',
 '\tstate.lastSwingFrame = nil\n\tstate.lastComboPhase = nil\n\t-- Pickaxe feel pass 81: a look reset also clears the swing timing memory so the next click starts at swing one.\n\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n\ttable.clear(seamHits)\n')

j = rep(j, '\tstate.nextSlash = 0\n\tstate.swingSlashDone = false\n\tstate.lastSwingFrame = nil\n\tstate.lastComboPhase = nil\n',
 '\tstate.nextSlash = 0\n\tstate.swingSlashDone = false\n\tstate.lastSwingFrame = nil\n\tstate.lastComboPhase = nil\n\t-- Pickaxe feel pass 81: putting the tool away clears the swing timing memory.\n\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n')

j = rep(j, '\tlocal now = os.clock()\n\t-- Pass 9 round 14: a late break echo for the last normal hit is the same hit, not a second burst of juice.\n',
 '\t-- Pickaxe feel pass 81: record the swing frame the hit landed on so the hit look reads the same frame as the swing-start arc.\n\tlocal hitFrame = swingFrameNow(character)\n\tstate.impactFrame = hitFrame\n\tlocal now = os.clock()\n\t-- Pass 9 round 14: a late break echo for the last normal hit is the same hit, not a second burst of juice.\n')

j = rep(j, '\tif not state.swingSlashDone then\n\t\tstate.impactBreaking = breakingHit\n\t\trunFx("slash", slash, at, colour)\n\t\tstate.impactBreaking = false\n\tend\n',
 '\tif not state.swingSlashDone then\n\t\tstate.impactBreaking = breakingHit\n\t\trunFx("slash", slash, at, colour)\n\t\t-- Pickaxe feel pass 81: the fallback slash marks this swing done and keeps the hit frame so a late frame or combo phase cannot play a second arc.\n\t\tstate.slashFrame = hitFrame\n\t\tstate.swingSlashDone = true\n\t\tstate.impactBreaking = false\n\tend\n')

j = rep(j, '\tstate.character = character\n\tlocal humanoid = character:FindFirstChildOfClass("Humanoid")\n',
 '\tstate.character = character\n\t-- Pickaxe feel pass 81: the first swing after spawn or rejoin starts with no stale frame counter or combo index.\n\tstate.swingSlashDone = false\n\tstate.lastComboPhase = nil\n\tstate.lastSwingFrame = nil\n\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n\tlocal humanoid = character:FindFirstChildOfClass("Humanoid")\n')

j = rep(j, '\tkeep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()\n\t\tlocal frame = character:GetAttribute("HG_SwingFrameNow")\n\t\tif type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then\n\t\t\treturn\n\t\tend\n\t\t-- Pickaxe feel pass 78: a new swing frame (0 or lower than the last) allows a fresh swing-start slash on rapid clicks.\n\t\tlocal last = state.lastSwingFrame\n\t\tif frame == 0 or (type(last) == "number" and frame < last) then\n\t\t\tstate.swingSlashDone = false\n\t\tend\n\t\tstate.lastSwingFrame = frame\n\tend))\n',
 '\tkeep(character:GetAttributeChangedSignal("HG_PickSwingReset"):Connect(function()\n\t\t-- Pickaxe feel pass 81: a teleport, swing cancel or reset clears the hit look and its swing timing so the next click starts at swing one.\n\t\tstate.swingSlashDone = false\n\t\tstate.lastComboPhase = nil\n\t\tstate.lastSwingFrame = nil\n\t\tstate.lastSwingWall = nil\n\t\tstate.impactFrame = nil\n\t\tstate.slashFrame = nil\n\t\tclearLook()\n\tend))\n\tkeep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()\n\t\tlocal frame = character:GetAttribute("HG_SwingFrameNow")\n\t\tif type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then\n\t\t\treturn\n\t\tend\n\t\t-- Pickaxe feel pass 78: a new swing frame (0 or lower than the last) allows a fresh swing-start slash on rapid clicks.\n\t\tlocal last = state.lastSwingFrame\n\t\tif frame == 0 or (type(last) == "number" and frame < last) then\n\t\t\tstate.swingSlashDone = false\n\t\tend\n\t\t-- Pickaxe feel pass 81: frame drops or a late click after a long gap count as a fresh swing; an active combo gets its swing-start arc once.\n\t\tlocal now = os.clock()\n\t\tlocal gapFresh = type(state.lastSwingWall) == "number" and (now - state.lastSwingWall) > 0.25\n\t\tlocal fresh = frame == 0 or (type(last) == "number" and frame < last) or gapFresh\n\t\tif fresh then\n\t\t\tstate.swingSlashDone = false\n\t\t\tstate.impactFrame = nil\n\t\t\tstate.slashFrame = nil\n\t\t\tif character:GetAttribute("HG_ComboPhase") == "active" then\n\t\t\t\tswingSlash()\n\t\t\tend\n\t\tend\n\t\tstate.lastSwingFrame = frame\n\t\tstate.lastSwingWall = now\n\tend))\n')

j = rep(j, '\t\telse\n\t\t\tstate.swingSlashDone = false\n\t\tend\n\t\tstate.lastComboPhase = phase\n',
 '\t\telse\n\t\t\tstate.swingSlashDone = false\n\t\t\t-- Pickaxe feel pass 81: an idle combo phase clears the swing timing memory so a late frame cannot start an arc.\n\t\t\tstate.lastSwingFrame = nil\n\t\t\tstate.lastSwingWall = nil\n\t\t\tstate.impactFrame = nil\n\t\t\tstate.slashFrame = nil\n\t\tend\n\t\tstate.lastComboPhase = phase\n')

j = rep(j, 'print("[Juice] feel pass 80 ready: every tier key maps by exact string wood, stone, copper, iron, gold, crystal, obsidian, uranium; a valid tool tier uses its own profile row, the tier print reports the tool tier key, a bare hand makes no swing arc")\n',
 'print("[Juice] feel pass 80 ready: every tier key maps by exact string wood, stone, copper, iron, gold, crystal, obsidian, uranium; a valid tool tier uses its own profile row, the tier print reports the tool tier key, a bare hand makes no swing arc")\nprint("[Juice] feel pass 81 ready: swing frame reader shared by watcher, arc and hit look; fresh frames after drops or late clicks start one arc; teleport, cancel and reset clear swing timing; spawn starts clean")\n')

carry.write_text(c)
juice.write_text(j)
for src, rel in [(carry, 'projects/hidden-gems/Client/PickaxeCarry.luau'), (juice, 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')]:
    shutil.copyfile(src, root / rel)
print('patched')
