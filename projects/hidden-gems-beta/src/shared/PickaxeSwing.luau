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
	if character then
		held[character] = nil
		active[character] = nil
	end
	return true
end

function PickaxeSwing.play(character, kind)
	local track = TRACKS[kind or "swing"]
	if not character or not track then
		return 0
	end
	active[character] = { track = track, elapsed = 0 }
	return track.duration
end

function PickaxeSwing.stop(character)
	active[character] = nil
end

function PickaxeSwing.length(kind)
	local track = TRACKS[kind or "swing"]
	return track and track.duration or 0
end

function PickaxeSwing.idle(character)
	if character and not active[character] then
		active[character] = { track = TRACKS.idle, elapsed = 0 }
	end
end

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
				record.weld.C0 = base * PickaxeSwing.offset(pose)
			end
		end
		if done then
			active[character] = nil
		end
	end
end)

PickaxeSwing.Players = Players

return PickaxeSwing
