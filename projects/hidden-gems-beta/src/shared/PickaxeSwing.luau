--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- Pass 142: the swing is one authored clip - `Shared/PickaxeClip` - played at Action2.
--
-- WHAT CHANGED FROM PASS 140
--   Pass 140 built the arc as a table of numbers and wrote the shoulder's Transform itself. That is a
--   procedural offset, not an animation. The clip is now a real KeyframeSequence with five keys (0, 4, 7, 12,
--   20 at 30 fps), uploaded as Animation asset 74454413073147 and recorded in ASSET-IDS.md, and the client
--   loads it with the Animator at `Enum.AnimationPriority.Action2` - above the character's own idle and walk,
--   below nothing else.
--
-- WHY THERE IS STILL A SECOND PATH
--   Roblox returned "0 keyframes" for every upload of that clip on 13 Dec 2026 (two text and two binary
--   uploads; `KeyframeSequenceProvider:GetKeyframeSequenceAsync` answers with an empty sequence, while a
--   Roblox-made clip answers with 28 keys). So when the track comes back empty the client drives the very
--   same five keys from `PickaxeClip` into the very same joints, in PreSimulation, on the same 30 fps clock.
--   The pose, the contact frame and the phases are identical; only the writer differs. `HG_SwingSource` says
--   which one ran, so nobody has to guess which they are looking at.
--
-- THE BLOW LANDS ON THE CONTACT FRAME
--   Damage, dust and sound are one call, fired once, when the clip's clock first reaches frame 7 (0.2333 s):
--   the end of the 3 strike frames that follow the 4 wind-up frames. Not on the click, not at the end.
--
-- THE TOOL CANNOT FLOAT OR LAG
--   The pickaxe is held by a Motor6D (Part0 = RightHand, Part1 = Handle), installed by `Pickaxe.grip` when the
--   tool reaches the hand. A joint is rigid: the arm turns, the hand turns, the pickaxe turns in the same
--   frame. Nothing here writes the grip.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))

local PickaxeSwing = {}

PickaxeSwing.FPS = PickaxeClip.FPS
PickaxeSwing.CONTACT_FRAME = PickaxeClip.CONTACT_FRAME
PickaxeSwing.CONTACT_TIME = PickaxeClip.CONTACT_TIME
PickaxeSwing.LENGTH = PickaxeClip.LENGTH
PickaxeSwing.CLIP_ID = PickaxeClip.CLIP_ID

local active = {} -- character -> state
local anchors = {} -- character -> the joint pose at equip, so a swing cannot build on a swing

local function handOf(character)
	return character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
end

local function jointOf(character, jointName: string)
	local row
	for _, entry in ipairs(PickaxeClip.JOINTS) do
		if entry.joint == jointName then
			row = entry
			break
		end
	end
	local part = character:FindFirstChild(row and row.part or "")
	local joint = part and part:FindFirstChild(jointName)
	if joint and (joint.ClassName == "AnimationConstraint" or joint:IsA("Motor6D")) then
		return joint
	end
	return nil
end

local function toolOf(character)
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return child, child:FindFirstChild("Handle")
		end
	end
	return nil
end

local function shakeOn(character): boolean
	local player = Players:GetPlayerFromCharacter(character)
	return player ~= nil and player:GetAttribute("HG_CamShake") == true
end

-- Proof only: park the clip on its contact frame so a camera can catch the pose there.
local function holdOn(character): boolean
	local player = Players:GetPlayerFromCharacter(character)
	return player ~= nil and player:GetAttribute("HG_SwingHold") == true
end

-- The camera shake is the one piece of screen movement a player may want, so it is off unless the player asks:
-- `/shake` sets HG_CamShake on the local player, and neither the hit nor the seam depends on it.
local function camShake(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	task.spawn(function()
		for frame = 1, 4 do
			local k = (4 - frame + 1) / 4
			humanoid.CameraOffset = Vector3.new(0, -0.09 * k, 0)
			RunService.RenderStepped:Wait()
		end
		humanoid.CameraOffset = Vector3.zero
	end)
end

-- The blow. One call per swing, on the contact frame, from the clip's own clock.
local function fireImpact(character, state)
	if state.fired then
		return
	end
	state.fired = true
	state.firedAt = state.elapsed
	character:SetAttribute("HG_ImpactFrame", PickaxeClip.CONTACT_FRAME)
	character:SetAttribute("HG_ImpactAt", state.elapsed)
	character:SetAttribute("HG_ImpactSource", state.source)
	character:SetAttribute("HG_MarkerWall", workspace:GetServerTimeNow())
	print(string.format("[Swing] contact: frame %d at %.4f s (%s)", PickaxeClip.CONTACT_FRAME, state.elapsed, state.source))
	if state.onImpact then
		local ok, err = pcall(state.onImpact)
		if not ok then
			print("[Swing] impact callback failed: " .. tostring(err))
		end
	end
	if shakeOn(character) then
		camShake(character)
	end
end

-- Bind on equip: keep the joint's own pose as the base every swing returns to.
function PickaxeSwing.attach(tool, character)
	if not character or not tool or not tool:IsA("Tool") then
		return nil
	end
	local joint = jointOf(character, "RightShoulder")
	if joint then
		anchors[character] = joint.Transform
	end
	return joint
end

function PickaxeSwing.detach(_tool, character)
	if character then
		active[character] = nil
		anchors[character] = nil
	end
	return true
end

-- The tool's own frame at rest and at the contact, for the proof: the fist, the handle centre, the head end.
local function measure(character, state, label: string)
	local _, handle = toolOf(character)
	local hand = handOf(character)
	if not handle or not hand or not handle:IsA("BasePart") then
		return
	end
	local headEnd = (handle :: BasePart).CFrame * Vector3.new((handle :: BasePart).Size.X * 0.5, 0, 0)
	character:SetAttribute("HG_Handle" .. label, (handle :: BasePart).CFrame.Position)
	character:SetAttribute("HG_Head" .. label, headEnd)
	character:SetAttribute("HG_Hand" .. label, (hand :: BasePart).CFrame.Position)
	character:SetAttribute("HG_HandToHead" .. label, ((hand :: BasePart).CFrame.Position - headEnd).Magnitude)
	if state then
		state[label] = true
	end
end

function PickaxeSwing.play(character, kind, onImpact)
	if not character then
		return 0
	end
	local tool, handle = toolOf(character)
	if not tool or not handle then
		print("[Swing] no pickaxe in the hand: no swing")
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	local animator = hum and hum:FindFirstChildOfClass("Animator")
	if not animator then
		print("[Swing] no Animator on the character: no swing")
		return 0
	end

	-- the clip, played through the Animator at Action2
	local animation = Instance.new("Animation")
	animation.Name = PickaxeClip.NAME
	animation.AnimationId = "rbxassetid://" .. tostring(PickaxeClip.CLIP_ID)
	local okLoad, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	local useTrack = okLoad and track ~= nil and track.Length > 0
	local source = "authored keys, 5 of them, frame " .. tostring(PickaxeClip.CONTACT_FRAME)
	if useTrack then
		track.Priority = Enum.AnimationPriority.Action2
		track.Looped = false
		source = string.format("Animation asset %d at Action2, %.4f s", PickaxeClip.CLIP_ID, track.Length)
		local okPlay, err = pcall(function()
			track:Play(0)
		end)
		if not okPlay then
			print("[Swing] the clip would not play: " .. tostring(err))
			useTrack = false
			source = "authored keys, the clip would not play"
		end
	end

	local state = {
		kind = kind or "swing",
		elapsed = 0,
		fired = false,
		onImpact = onImpact,
		source = source,
		track = if useTrack then track else nil,
		base = {},
	}
	if not useTrack then
		for _, row in ipairs(PickaxeClip.JOINTS) do
			local joint = jointOf(character, row.joint)
			if joint then
				state.base[row.joint] = joint.Transform
			end
		end
	end
	active[character] = state
	character:SetAttribute("HG_SwingSource", source)
	character:SetAttribute("HG_ContactFrame", PickaxeClip.CONTACT_FRAME)
	character:SetAttribute("HG_SwingFrames", PickaxeClip.LENGTH_FRAMES)
	measure(character, state, "Rest")
	print(string.format("[Swing] %s: %s", state.kind, source))
	return PickaxeClip.LENGTH
end

-- One loop for every character, in PreSimulation: the phase where a joint write reaches the rig.
RunService.PreSimulation:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			active[character] = nil
			continue
		end
		state.elapsed += dt
		if holdOn(character) and state.elapsed > PickaxeClip.CONTACT_TIME then
			state.elapsed = PickaxeClip.CONTACT_TIME
		end
		if state.track then
			-- the clip's own clock is the authority: the blow waits for its contact frame
			local ok, clock = pcall(function()
				return state.track.TimePosition
			end)
			if ok and type(clock) == "number" and clock >= PickaxeClip.CONTACT_TIME and not state.fired then
				state.elapsed = clock
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			local done = not ok or clock >= PickaxeClip.LENGTH - 0.001
			if done then
				pcall(function()
					state.track:Stop(0)
				end)
				active[character] = nil
				character:SetAttribute("HG_SwingDone", state.fired)
			end
		else
			local pose = PickaxeClip.sample(state.elapsed)
			for jointName, target in pairs(pose) do
				local joint = jointOf(character, jointName)
				if joint then
					local base = state.base[jointName] or joint.Transform
					local ok, err = pcall(function()
						joint.Transform = base * target
					end)
					if not ok and not state.err then
						state.err = tostring(err)
						character:SetAttribute("HG_SwingErr", state.err)
					end
				end
			end
			if state.elapsed >= PickaxeClip.CONTACT_TIME and not state.fired then
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			if state.elapsed >= PickaxeClip.LENGTH then
				for jointName, base in pairs(state.base) do
					local joint = jointOf(character, jointName)
					if joint then
						pcall(function()
							joint.Transform = base
						end)
					end
				end
				active[character] = nil
				character:SetAttribute("HG_SwingDone", state.fired)
			end
		end
	end
end)

function PickaxeSwing.stop(character)
	active[character] = nil
end

function PickaxeSwing.length(_kind)
	return PickaxeClip.LENGTH
end

-- Put every joint back where it was. The Animator owns the arms again on the next frame.
function PickaxeSwing.release(character)
	local state = character and active[character]
	if state and state.track then
		pcall(function()
			state.track:Stop(0.05)
		end)
	end
	if character then
		active[character] = nil
	end
	return true
end

function PickaxeSwing.idle(character)
	return PickaxeSwing.release(character)
end

local function watchPlayer(player)
	player.CharacterAdded:Connect(function(character)
		active[character] = nil
		anchors[character] = nil
	end)
end
for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)

PickaxeSwing.Players = Players

return PickaxeSwing
