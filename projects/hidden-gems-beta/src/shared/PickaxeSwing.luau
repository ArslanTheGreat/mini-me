--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- The pickaxe swing: the held tool's own grip weld is animated, frame by frame, on one client loop.
--
-- WHY THE WELD (pass 126)
--   A Tool is held by a Weld named RightGrip, from the right hand to the Handle. That weld already moves the
--   handle every frame, which is why the tool follows the hand at all. Animating its C0 swings the tool about
--   the hand, with no animation asset and no joint. Measured in Play on pass 125: a Motor6D made at runtime
--   does not move its Part1 in this place (0.00 studs for a Transform write and for a C0 write, while gravity
--   moved a free part 0.42 studs), so the joint route is kept but switched off.
--
-- TIMING (ORE-DROPS.md): strike at 0.20 s, full swing 0.40 s, three swings per seam, 2.00 s on the core cut.
-- Pose keys are in degrees of pitch about the hand, plus a small shift in studs along the haft: negative
-- pitch is back over the shoulder, positive is the arc down and past.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local PickaxeSwing = {}

PickaxeSwing.SWING_SECONDS = 0.40
PickaxeSwing.BREAK_SECONDS = 0.40
PickaxeSwing.CORE_SECONDS = 2.00
PickaxeSwing.STRIKE_AT = 0.20 -- seconds into a swing when the pick meets the seam
PickaxeSwing.SHIFT_STUDS = 0.20 -- the most the tool leaves the fist, in studs
PickaxeSwing.USE_MOTOR6D = false -- measured in Play: a runtime Motor6D does not drive its part here
PickaxeSwing.JOINT_NAME = "HG_ToolJoint"

-- Pass 130: the ARM swings. Writing RightGrip.C0 only moves the tool inside a still hand; the hand is driven by
-- the shoulder joint, and the character's own animation is the way Roblox swings an arm.
-- The built-in slash ids, from the Roblox docs (Tool, Sword Tool Example) and the default R15/R6 lists:
--   R15 toolslash 522635514, toollunge 522638767;  R6 toolslash 129967390, toollunge 129967478.
PickaxeSwing.SLASH_ID = { R15 = 522635514, R6 = 129967390 }
PickaxeSwing.LUNGE_ID = { R15 = 522638767, R6 = 129967478 }
PickaxeSwing.ARM_ARC = 100 -- degrees the shoulder turns when the fallback joint route drives the arm
PickaxeSwing.GRIP_OVERLAY = 18 -- the wrist reads as a wrist: the grip only adds up to this many degrees
PickaxeSwing.armId = nil -- the id that played last, or "shoulder fallback"
-- MEASURED IN PLAY, pass 130: the R15 built-in slash (522635514), played on the Animator at Action priority,
-- turned the arm 76.1 deg at its peak. That is the route that moves the arm, so the clip is the arm.
--
-- THE JOINT ROUTE IS CLOSED ON R15: RightUpperArm.RightShoulder is an AnimationConstraint in this place. Its
-- C0 is read only (a write throws "Property is read only"), and a Transform write is kept for one frame but
-- the arm turned 0.1 deg, so the animation system puts it back. R6 Torso["Right Shoulder"] is a Motor6D, and
-- C0 is writable there, so the fallback stays for that rig.
PickaxeSwing.USE_CLIP = true
PickaxeSwing.CLIP_ARM_DEGREES = 76.1

-- one track shape: { duration, loop, strike, keys = { { t, pitch, shift } } }
local TRACKS = {
	idle = {
		duration = 2.4,
		loop = true,
		keys = {
			{ t = 0.00, pitch = -2, shift = 0.00 },
			{ t = 0.60, pitch = 2, shift = 0.02 },
			{ t = 1.20, pitch = -1, shift = 0.01 },
			{ t = 1.80, pitch = 3, shift = 0.02 },
			{ t = 2.40, pitch = -2, shift = 0.00 },
		},
	},
	-- wind-up back, arc down and past the seam at 0.20 s, then ease back to rest by 0.40 s
	swing = {
		duration = 0.40,
		loop = false,
		strike = 0.20,
		keys = {
			{ t = 0.00, pitch = 0, shift = 0.00 },
			{ t = 0.10, pitch = -70, shift = 0.20 }, -- wind-up over the shoulder
			{ t = 0.20, pitch = 78, shift = 0.20 }, -- arc down and through: the pick meets the seam
			{ t = 0.27, pitch = 44, shift = 0.12 }, -- follow-through
			{ t = 0.33, pitch = -18, shift = 0.05 }, -- snap back
			{ t = 0.40, pitch = 0, shift = 0.00 }, -- recover
		},
	},
	-- the third blow: same 0.40 s, bigger arc, 40 ms hold at the end of the follow-through
	breaking = {
		duration = 0.40,
		loop = false,
		strike = 0.20,
		keys = {
			{ t = 0.00, pitch = 0, shift = 0.00 },
			{ t = 0.10, pitch = -84, shift = 0.22 },
			{ t = 0.20, pitch = 94, shift = 0.22 },
			{ t = 0.28, pitch = 88, shift = 0.18 }, -- held: this is the break
			{ t = 0.34, pitch = -12, shift = 0.06 },
			{ t = 0.40, pitch = 0, shift = 0.00 },
		},
	},
	-- core cut: 2 s, slow follow-through, long settle
	coreCut = {
		duration = 2.00,
		loop = false,
		strike = 1.10,
		keys = {
			{ t = 0.00, pitch = 0, shift = 0.00 },
			{ t = 0.55, pitch = -78, shift = 0.22 }, -- slow wind-up
			{ t = 1.10, pitch = 88, shift = 0.22 }, -- the cut
			{ t = 1.40, pitch = 96, shift = 0.20 }, -- slow follow-through
			{ t = 1.75, pitch = 30, shift = 0.08 },
			{ t = 2.00, pitch = 0, shift = 0.00 }, -- settle
		},
	},
}

PickaxeSwing.TRACKS = TRACKS

local function ease(t)
	-- smooth start and end, so a key never snaps on its own
	return t * t * (3 - 2 * t)
end

local function sampleTrack(track, time)
	local keys = track.keys
	local t = time
	if track.loop then
		t = t % track.duration
	end
	if t <= keys[1].t then
		return { pitch = keys[1].pitch, shift = keys[1].shift }
	end
	for i = 1, #keys - 1 do
		local a, b = keys[i], keys[i + 1]
		if t >= a.t and t <= b.t then
			local span = b.t - a.t
			local k = if span > 0 then ease((t - a.t) / span) else 1
			return {
				pitch = a.pitch + (b.pitch - a.pitch) * k,
				shift = a.shift + (b.shift - a.shift) * k,
			}
		end
	end
	local last = keys[#keys]
	return { pitch = last.pitch, shift = last.shift }
end

-- The pose at a moment of a track. Pure: no instances, so the tests and the log read the same numbers.
function PickaxeSwing.frame(kind, time)
	local track = TRACKS[kind or "swing"]
	if not track then
		return nil
	end
	return sampleTrack(track, time)
end

-- The offset the weld's C0 gets: a turn about the hand, then a short push along the haft.
function PickaxeSwing.offset(pose)
	local shift = math.clamp(pose.shift or 0, 0, PickaxeSwing.SHIFT_STUDS)
	return CFrame.Angles(math.rad(pose.pitch or 0), 0, 0) * CFrame.new(0, 0, -shift)
end

local function handOf(character)
	return character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
end

-- The weld the tool is actually held by: RightGrip under the hand, or the first Weld on the Handle.
local function weldOf(character)
	local hand = handOf(character)
	local grip = hand and hand:FindFirstChild("RightGrip")
	if grip and grip:IsA("Weld") then
		return grip
	end
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") then
			local handle = child:FindFirstChild("Handle")
			local weld = handle and handle:FindFirstChildOfClass("Weld")
			if weld then
				return weld
			end
		end
	end
	return nil
end

-- The tool in the hand, found by walking the character, so the loop never depends on an old table.
local function toolOf(character)
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return child, child:FindFirstChild("Handle")
		end
	end
	return nil
end

local held = {} -- character -> { weld = Weld, rest = CFrame }
local active = {} -- character -> { track, elapsed }
local watch -- set below; attach() calls it

-- The shoulder joint: R15 RightUpperArm.RightShoulder, R6 Torso["Right Shoulder"].
local function shoulderOf(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return nil
	end
	if humanoid.RigType == Enum.HumanoidRigType.R15 then
		local arm = character:FindFirstChild("RightUpperArm")
		local joint = arm and arm:FindFirstChild("RightShoulder")
		-- an AnimationConstraint joint has a read only C0, so it cannot carry the arm
		if joint and joint:IsA("Motor6D") then
			return joint
		end
	else
		local torso = character:FindFirstChild("Torso")
		local joint = torso and torso:FindFirstChild("Right Shoulder")
		if joint and joint:IsA("Motor6D") then
			return joint
		end
	end
	return nil
end

-- Record the shoulder's rest C0 once per character, so every write can be undone exactly.
local function shoulderRest(character)
	local record = held[character]
	if record and record.shoulder and record.shoulder.Parent then
		return record.shoulder, record.shoulderRest
	end
	local joint = shoulderOf(character)
	if not joint then
		return nil, nil
	end
	local rest = joint.C0
	if record then
		record.shoulder = joint
		record.shoulderRest = rest
	end
	return joint, rest
end

-- (a) the built-in slash on the Animator, at Action priority, sped up so the clip ends in the swing time.
local function playSlash(character, kind, seconds)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return nil, "no animator"
	end
	local rig = if humanoid.RigType == Enum.HumanoidRigType.R15 then "R15" else "R6"
	local id = (kind == "coreCut") and PickaxeSwing.LUNGE_ID[rig] or PickaxeSwing.SLASH_ID[rig]
	local animation = Instance.new("Animation")
	animation.AnimationId = "rbxassetid://" .. tostring(id)
	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	if not ok or not track then
		return nil, "load refused: " .. tostring(track)
	end
	track.Priority = Enum.AnimationPriority.Action
	track.Looped = false
	-- A fresh LoadAnimation has Length 0 until the asset arrives. A speed taken from that 0 played the clip
	-- 20 times too slow and the arm did not move (measured in Play, pass 130). So play first, then fit the speed.
	local okPlay, why = pcall(function()
		track:Play(0.03)
	end)
	if not okPlay then
		return nil, "play refused: " .. tostring(why)
	end
	local length = track.Length
	if type(length) == "number" and length > 0 then
		track:AdjustSpeed(math.max(0.05, length / seconds))
	else
		task.spawn(function()
			local deadline = os.clock() + 0.5
			while os.clock() < deadline and (type(track.Length) ~= "number" or track.Length <= 0) do
				task.wait()
			end
			if type(track.Length) == "number" and track.Length > 0 and track.IsPlaying then
				track:AdjustSpeed(math.max(0.05, track.Length / seconds))
			end
		end)
	end
	return track, id
end

-- Bind on equip: keep the weld the engine made, record its rest C0, and let it go on unequip.
function PickaxeSwing.attach(tool, character)
	if not character or not tool or not tool:IsA("Tool") then
		return nil
	end
	local weld = weldOf(character)
	if not weld then
		return nil
	end
	held[character] = { weld = weld, rest = weld.C0, tool = tool }
	watch(character)
	if PickaxeSwing.USE_MOTOR6D then
		local hand = handOf(character)
		local handle = tool:FindFirstChild("Handle")
		if hand and handle then
			local joint = Instance.new("Motor6D")
			joint.Name = PickaxeSwing.JOINT_NAME
			joint.Part0 = hand
			joint.Part1 = handle
			joint.C0 = tool.Grip or CFrame.new()
			joint.Parent = handle
			held[character].joint = joint
		end
	end
	return weld
end

-- Unequip: put the weld back where it was and stop writing.
function PickaxeSwing.detach(tool, character)
	local record = character and held[character]
	if record and record.weld and record.weld.Parent then
		record.weld.C0 = record.rest
		if record.joint then
			record.joint:Destroy()
		end
	end
	-- the shoulder goes back exactly where it was, to the last bit
	if record and record.shoulder and record.shoulder.Parent and record.shoulderRest then
		record.shoulder.C0 = record.shoulderRest
	end
	if character then
		local running = active[character]
		if running and running.animation then
			running.animation:Stop(0.05)
		end
		held[character] = nil
		active[character] = nil
	end
	return true
end

-- The right arm part, whichever rig the character wears.
local function armOf(character)
	return character:FindFirstChild("RightUpperArm") or character:FindFirstChild("Right Arm")
end

function PickaxeSwing.play(character, kind)
	local track = TRACKS[kind or "swing"]
	if not character or not track then
		return 0
	end
	local animation, id = nil, "clip off"
	if PickaxeSwing.USE_CLIP then
		animation, id = playSlash(character, kind, track.duration)
	else
		id = "clip off, joint drives"
	end
	local state = { track = track, elapsed = 0, animation = animation, armId = id }
	if not animation then
		state.fallback = true
		state.armId = "shoulder fallback: " .. tostring(id)
		print(string.format("[Swing] arm: clip refused (%s), the shoulder joint drives the arm", tostring(id)))
	else
		print(string.format("[Swing] arm: clip %s played, %.2f s of clip in %.2f s", tostring(id), state.animation.Length, track.duration))
	end
	PickaxeSwing.armId = state.armId
	character:SetAttribute("HG_SwingArm", state.armId)
	active[character] = state
	-- Proof recorder: the arm angle off its rest pose and the handle's world position, at rest, +0.20 s and
	-- +0.40 s, plus the peak. It lives in the game's own client, so the numbers survive the probe that reads them.
	local armPart = armOf(character)
	if armPart then
		task.spawn(function()
			local restCF = armPart.CFrame
			local handle = toolOf(character)
			handle = handle and handle:FindFirstChild("Handle")
			character:SetAttribute("HG_ArmAt0", 0)
			character:SetAttribute("HG_HandleAt0", handle and handle.Position or Vector3.zero)
			local t, peak = 0, 0
			local at20, at40 = false, false
			local last = os.clock()
			while t < 0.45 do
				RunService.RenderStepped:Wait()
				local now = os.clock()
				t += now - last
				last = now
				local ang = math.deg(math.acos(math.clamp(restCF.LookVector:Dot(armPart.CFrame.LookVector), -1, 1)))
				if ang > peak then
					peak = ang
				end
				if t >= 0.20 and not at20 then
					at20 = true
					character:SetAttribute("HG_ArmAt20", ang)
					character:SetAttribute("HG_HandleAt20", handle and handle.Position or Vector3.zero)
				end
				if t >= 0.40 and not at40 then
					at40 = true
					character:SetAttribute("HG_ArmAt40", ang)
					character:SetAttribute("HG_HandleAt40", handle and handle.Position or Vector3.zero)
				end
			end
			character:SetAttribute("HG_ArmPeak", peak)
		end)
	end
	return track.duration
end

function PickaxeSwing.stop(character)
	active[character] = nil
end

function PickaxeSwing.length(kind)
	local track = TRACKS[kind or "swing"]
	return track and track.duration or 0
end

-- Pass 131: no idle pose. While the player stands, walks or runs, the character's own Animate clip owns the
-- arms, and no script of ours may write RightShoulder.C0, LeftShoulder.C0 or RightGrip.C0. So the old idle
-- track is gone: this call now only puts every joint we touched back where it was.
function PickaxeSwing.release(character)
	local record = character and held[character]
	local state = character and active[character]
	if state and state.animation then
		pcall(function()
			state.animation:Stop(0.05)
		end)
	end
	if record and record.weld and record.weld.Parent and record.rest then
		record.weld.C0 = record.rest
	end
	if record and record.shoulder and record.shoulder.Parent and record.shoulderRest then
		pcall(function()
			record.shoulder.C0 = record.shoulderRest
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

-- Walk start and respawn release every joint, so the swing can never hold an arm through a walk.
local watched = setmetatable({}, { __mode = "k" })
watch = function(character)
	if not character or watched[character] then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	watched[character] = true
	humanoid.StateChanged:Connect(function(_, new)
		if new == Enum.HumanoidStateType.Running or new == Enum.HumanoidStateType.RunningNoPhysics then
			PickaxeSwing.release(character)
		end
	end)
end

local function watchPlayer(player)
	player.CharacterAdded:Connect(function(character)
		held[character] = nil
		active[character] = nil
		task.wait(0.2)
		watch(character)
	end)
end
for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)

-- One loop for every character. It re-reads the weld each frame, so a weld rebuilt by an equip is picked up.
RunService.RenderStepped:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			active[character] = nil
			continue
		end
		local _, handle = toolOf(character)
		local record = held[character]
		if not record or not record.weld or not record.weld.Parent then
			local weld = weldOf(character)
			if weld and handle then
				record = { weld = weld, rest = weld.C0 }
				held[character] = record
			end
		end
		state.elapsed += dt
		local done = (not state.track.loop) and state.elapsed > state.track.duration
		local pose = sampleTrack(state.track, state.elapsed)
		if record and record.weld and record.weld.Parent and handle then
			local base = record.rest
			if done then
				record.weld.C0 = base
			else
				-- (c) a small wrist overlay only, so the hand and the haft read as one piece
				local overlay = {
					pitch = math.clamp(pose.pitch * 0.2, -PickaxeSwing.GRIP_OVERLAY, PickaxeSwing.GRIP_OVERLAY),
					shift = pose.shift * 0.3,
				}
				record.weld.C0 = base * PickaxeSwing.offset(overlay)
			end
		end
		-- (b) if the clip was refused, the shoulder joint carries the arm through the same arc
		if state.fallback and record then
			local joint, rest = shoulderRest(character)
			if joint and rest then
				if done then
					pcall(function()
						joint.C0 = rest
					end)
				else
					local k = math.clamp(math.abs(pose.pitch or 0) / 94, 0, 1)
					pcall(function()
						joint.C0 = rest * CFrame.Angles(math.rad(-PickaxeSwing.ARM_ARC * k), 0, 0)
					end)
				end
			end
		end
		if done and state.animation then
			state.animation:Stop(0.05)
		end
		if done then
			active[character] = nil
		end
	end
end)

PickaxeSwing.Players = Players

return PickaxeSwing
