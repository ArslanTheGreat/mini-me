--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeCarry
-- Pickaxe feel pass 1: the pickaxe rests on the right shoulder unless the player is hitting something.
-- R6 only, joint C0 only. Never writes the shoulder joint transform, never uses R15, never writes Handle.CFrame.
-- The carry pose blends on top of the swing's HGGrip C0 write; the swing keeps its contract:
-- one hit per click, three-swing pattern, contact frame 7 (7/30 s), 30 fps, 20 frames.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

local PickaxeCarry = {}

PickaxeCarry.RENDER_NAME = "HG_PickaxeCarry"
PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 11
PickaxeCarry.BLEND_SECONDS = 0.2
PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"
PickaxeCarry.COMBO_ACTIVE = "active"
PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"
PickaxeCarry.CARRY_OFFSET = Vector3.new(0.35, 0.75, 0.65)
PickaxeCarry.CARRY_HEAD_DIR = Vector3.new(0.25, 0.86, 0.44).Unit

function PickaxeCarry.isSwinging(character): boolean
	if not character then
		return false
	end
	if character:GetAttribute("HG_SwingDone") == true then
		return false
	end
	local frame = character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR)
	if type(frame) == "number" and frame == frame and frame >= 0 and frame ~= math.huge and frame ~= -math.huge then
		return true
	end
	return character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE
end

function PickaxeCarry.targetFor(tool, character): number
	if not tool or not character or not character.Parent then
		return 0
	end
	if tool.Parent ~= character then
		return 0
	end
	if PickaxeCarry.isSwinging(character) then
		return 0
	end
	return 1
end

local state = nil

local function carryBasis(armCFrame: CFrame, torsoCFrame: CFrame): CFrame
	local armPos = armCFrame.Position
	local torsoPos = torsoCFrame.Position
	local shoulder = torsoPos + PickaxeCarry.CARRY_OFFSET
	local headEnd = shoulder + PickaxeCarry.CARRY_HEAD_DIR * 1.15
	local carryInTorso = CFrame.lookAt(shoulder, headEnd)
	return armCFrame:Inverse() * carryInTorso
end

local function resolve(st)
	local handle = st.tool:FindFirstChild("Handle")
	local joint = handle and handle:FindFirstChild("HGGrip")
	if not joint or not joint:IsA("Motor6D") then
		return nil
	end
	local arm = st.character:FindFirstChild("Right Arm")
	local torso = st.character:FindFirstChild("Torso")
	if not arm or not torso then
		return nil
	end
	st.handle = handle
	st.arm = arm
	st.torso = torso
	st.joint = joint
	if not st.restC0 then
		st.restC0 = joint.C0
	end
	return joint
end

function PickaxeCarry.step(dt)
	local st = state
	if not st then
		return
	end
	local joint = resolve(st)
	if not joint then
		return
	end
	local target = PickaxeCarry.targetFor(st.tool, st.character)
	local weight = if target == 1 then 1 else 0
	local carryC0 = carryBasis(st.arm.CFrame, st.torso.CFrame)
	if target == 1 then
		joint.C0 = st.restC0:Lerp(carryC0, weight)
	else
		joint.C0 = st.restC0
	end
	st.character:SetAttribute("HG_PickCarry", target)
	st.tool:SetAttribute("HG_PickCarry", target)
end

local bound = false

local function frame(dt)
	PickaxeCarry.step(dt)
end

local function ensureBound()
	if bound then
		return
	end
	RunService:BindToRenderStep(PickaxeCarry.RENDER_NAME, PickaxeCarry.RENDER_PRIORITY, frame)
	bound = true
end

function PickaxeCarry.attach(tool, character)
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	local joint = handle:FindFirstChild("HGGrip")
	if not joint or not joint:IsA("Motor6D") then
		return nil
	end
	if state then
		PickaxeCarry.detach(state.tool, state.character)
	end
	local st = {
		character = character,
		tool = tool,
		handle = handle,
		joint = joint,
		restC0 = joint.C0,
		weight = 0,
	}
	state = st
	ensureBound()
	return state
end

function PickaxeCarry.detach(tool, character)
	local st = state
	if not st then
		return
	end
	if st.tool ~= tool then
		return
	end
	if st.joint and st.restC0 then
		pcall(function()
			st.joint.C0 = st.restC0
		end)
	end
	state = nil
end

function PickaxeCarry.reset()
	state = nil
end

player.CharacterAdded:Connect(function()
	PickaxeCarry.reset()
end)

local ok, loadErr = pcall(function()
	local char = player.Character
	if not char then
		return
	end
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			PickaxeCarry.attach(child, char)
		end
	end
end)
if not ok then
	warn("[Pick] carry attach failed: " .. tostring(loadErr))
end

print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")

return PickaxeCarry

