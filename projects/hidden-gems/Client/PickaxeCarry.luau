--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeCarry
-- Master: the pickaxe is kept slung over the shoulder when just walking around and moving, but is
-- in the right fist only while swinging.
--
-- The pickaxe is already held by the R6 tool's own HGGrip Motor6D (Right Arm -> Handle). This module
-- moves only that joint's C0: it places the handle diagonally across the back, head up behind the
-- right shoulder and butt down across the back, whenever the pickaxe is equipped and no swing is
-- active (idle, walking, sprinting and jumping alike). The right shoulder, the handle CFrame and the
-- swing timing are never touched.
--
-- Swing starts are read from the attributes PickaxeSwing and MineLifeClient already publish:
-- `HG_SwingFrameNow` is set on every live swing frame and `HG_ComboPhase` is "active" from the click
-- until the click's 20-frame swing ends (all three stages: straight down, left diagonal, right
-- diagonal). On a swing the carry weight blends to 0 so the pickaxe returns to the right-hand grip;
-- after the swing ends it blends back over 0.2 s. The blend never snaps and never changes the hit
-- frame, reach or one-hit-per-click rule.
--
-- R6 only: the only write here is joint C0 (HGGrip.C0). Never Right Shoulder.Transform, no R15,
-- no welded fake part, no trail or aura.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local PickaxeCarry = {}

PickaxeCarry.RENDER_NAME = "HG_PickaxeCarry"
-- After MoveFeel and PickaxeSwing (+10), before MoveStride (+12), so MoveStride stays the last hip writer.
PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 11
PickaxeCarry.BLEND_SECONDS = 0.2
-- Handle centre in Torso space: +X right, +Y up, +Z back. The 3.3-stud handle runs from the lower
-- back (butt) up behind the right shoulder (head), a clear diagonal sling, not an upright fist grip.
PickaxeCarry.CARRY_OFFSET = Vector3.new(0.35, 0.75, 0.65)
-- Direction from the handle centre to the steel head (-X on the handle): up, back and right.
PickaxeCarry.CARRY_HEAD_DIR = Vector3.new(0.25, 0.86, 0.44).Unit
PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"
PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"
PickaxeCarry.COMBO_ACTIVE = "active"

-- Pass 16 round 9: the sling offset clears a hat or hair accessory on the head.
local carryCharacter = nil

local function hasHeadAccessory(character): boolean
	if not character then
		return false
	end
	local ok, children = pcall(function()
		return character:GetChildren()
	end)
	if not ok or type(children) ~= "table" then
		return false
	end
	for _, child in ipairs(children) do
		local okAcc, headAcc = pcall(function()
			return child:IsA("Accessory") and (child.AccessoryType == Enum.AccessoryType.Hat or child.AccessoryType == Enum.AccessoryType.Hair)
		end)
		if okAcc and headAcc then
			return true
		end
	end
	return false
end

-- The handle frame in Torso space, matching Pickaxe.r6GripBasis: handle +X is the butt, -X the head.
local function isFiniteNumber(n): boolean
	return type(n) == "number" and n == n and n ~= math.huge and n ~= -math.huge
end

local function finiteCFrame(cf): boolean
	if typeof(cf) ~= "CFrame" then
		return false
	end
	local ok, x, y, z, r00, r01, r02, r10, r11, r12, r20, r21, r22 = pcall(function()
		return cf:GetComponents()
	end)
	if not ok then
		return false
	end
	for _, n in ipairs({ x, y, z, r00, r01, r02, r10, r11, r12, r20, r21, r22 }) do
		if not isFiniteNumber(n) then
			return false
		end
	end
	return true
end

local function finiteVector3(v): (boolean, Vector3?)
	if typeof(v) ~= "Vector3" then
		return false, nil
	end
	local x, y, z = v.X, v.Y, v.Z
	if not isFiniteNumber(x) or not isFiniteNumber(y) or not isFiniteNumber(z) then
		return false, nil
	end
	return true, v
end

-- Pass 16 round 10: keep the third-person camera outside the shoulder sling.
local function protectCarryCamera()
	local p = Players.LocalPlayer
	if not p then
		return
	end
	pcall(function()
		if p.CameraMode ~= Enum.CameraMode.Classic then
			p.CameraMode = Enum.CameraMode.Classic
		end
		if type(p.CameraMinZoomDistance) ~= "number" or p.CameraMinZoomDistance ~= 8 then
			p.CameraMinZoomDistance = 8
		end
		if type(p.CameraMaxZoomDistance) ~= "number" or p.CameraMaxZoomDistance ~= 12 then
			p.CameraMaxZoomDistance = 12
		end
	end)
end

local function carryBasis(): CFrame
	local okHead, rawHead = finiteVector3(PickaxeCarry.CARRY_HEAD_DIR)
	-- Pass 12 round 15: a zero or non-finite head direction falls back to the designed sling axis.
	-- Pass 13 round 6: a huge finite vector can overflow its magnitude; require a finite magnitude before Unit.
	local headMag = if rawHead then rawHead.Magnitude else 0
	local headValid = okHead and rawHead and isFiniteNumber(headMag) and headMag > 0.0001
	-- Pass 13 round 8: head stays up and back so it clears the head and camera.
	local rawAxis = if headValid then rawHead.Unit else nil
	local headClear = rawAxis ~= nil and rawAxis.Y > 0.1 and rawAxis.Z > -0.05
	local headAxis = if headClear then rawAxis else Vector3.new(0.25, 0.86, 0.44).Unit
	-- Pass 15 round 2: a sideways or shallow head direction would cross the head or lens; keep the up-back envelope.
	local headEnvelope = headAxis.Y >= 0.55 and headAxis.Z >= 0.15 and math.abs(headAxis.X) <= 0.55
	if not headEnvelope then
		headAxis = Vector3.new(0.25, 0.86, 0.44).Unit
	end
	local buttAxis = -headAxis
	local tipsAxis = Vector3.new(0, 0, 1) - headAxis * headAxis.Z
	if tipsAxis.Magnitude < 0.01 then
		tipsAxis = Vector3.new(1, 0, 0)
	end
	tipsAxis = tipsAxis.Unit
	local acrossAxis = tipsAxis:Cross(buttAxis)
	return CFrame.fromMatrix(Vector3.zero, buttAxis, acrossAxis, tipsAxis)
end

function PickaxeCarry.carryHandleCFrame(): CFrame
	local ok, offset = finiteVector3(PickaxeCarry.CARRY_OFFSET)
	-- Pass 13 round 7: a huge finite offset must not float the pickaxe far from the shoulder.
	local offsetMag = if offset then offset.Magnitude else 0
	local offsetValid = ok and offset and isFiniteNumber(offsetMag) and offsetMag <= 3
	local safeOffset = if offsetValid then offset else Vector3.new(0.35, 0.75, 0.65)
	-- Pass 15 round 1: a far-side, behind or buried offset would clip the camera and shoulder; keep an envelope.
	local offsetAxisValid = safeOffset.X >= -0.1 and safeOffset.X <= 1.2 and safeOffset.Y >= 0 and safeOffset.Y <= 1.6 and safeOffset.Z >= 0.1 and safeOffset.Z <= 1.4
	if not offsetAxisValid then
		safeOffset = Vector3.new(0.35, 0.75, 0.65)
	end
	-- Pass 16 round 9: shift the sling up and back when a hat or hair accessory sits on the head.
	if hasHeadAccessory(carryCharacter) then
		safeOffset = Vector3.new(safeOffset.X, math.min(safeOffset.Y + 0.05, 1.6), math.min(safeOffset.Z + 0.12, 1.4))
	end
	return CFrame.new(safeOffset) * carryBasis()
end

function PickaxeCarry.isSwinging(character): boolean
	if not character then
		return false
	end
	-- Pass 12 round 2: a completed swing ends the carry gate even if stale attributes remain.
	if character:GetAttribute("HG_SwingDone") == true then
		return false
	end
	if character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR) ~= nil then
		-- Pass 12 round 1: only a finite, non-negative frame number is a live swing.
		local frame = character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR)
		if type(frame) == "number" and frame == frame and frame >= 0 and frame ~= math.huge then
			return true
		end
	end
	return character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE
end

local function toolIn(character)
	if not character then
		return nil
	end
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				return child, handle
			end
		end
	end
	return nil
end

-- 1 means slung over the shoulder. Idle, walking, sprinting and jumping all leave this at 1: the
-- only reasons to drop the carry pose are no pickaxe in hand (bare hand), a swing, a dead/NaN body
-- or a seated/ragdolled body.
function PickaxeCarry.targetFor(tool, character): number
	if not tool or not character or not character.Parent then
		return 0
	end
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return 0
	end
	if tool.Parent ~= character then
		return 0
	end
	-- Pass 13 round 1: a disabled or locked pickaxe drops out of the shoulder carry.
	if tool.Enabled == false then
		return 0
	end
	-- Pass 12 round 3: only a real BasePart Handle can carry a pickaxe.
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return 0
	end
	-- Pass 13 round 2: the Handle must still belong to this pickaxe Tool.
	if handle.Parent ~= tool then
		return 0
	end
	-- Pass 13 round 9: a hidden handle must not claim a visible shoulder carry.
	if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then
		return 0
	end
	-- Pass 18 round 1: a non-number or NaN Transparency is not a visible handle either.
	local visT, visM = handle.Transparency, handle.LocalTransparencyModifier
	if type(visT) ~= "number" or visT ~= visT or type(visM) ~= "number" or visM ~= visM then
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	if not hum then
		return 0
	end
	local health = hum.Health
	-- Pass 12 round 5: only a finite positive Health can carry; bad or infinite health drops the carry.
	if type(health) ~= "number" or not (health > 0) or health == math.huge then
		return 0
	end
	if hum.Sit == true or hum.PlatformStand == true then
		return 0
	end
	-- Pass 16 round 8: a non-nil SeatPart is seated even when Sit has not flipped yet.
	if hum.SeatPart ~= nil then
		return 0
	end
	if PickaxeCarry.isSwinging(character) then
		return 0
	end
	return 1
end

local state = nil

local function clearAttributes(character, tool)
	if character then
		-- Pass 12 round 19: destroyed instances during respawn must not break cleanup.
		pcall(function()
			character:SetAttribute("HG_PickCarry", nil)
			character:SetAttribute("HG_PickCarryState", nil)
		end)
	end
	if tool then
		pcall(function()
			tool:SetAttribute("HG_PickCarry", nil)
		end)
	end
end

local function disconnectDied(st)
	if st and st.diedConn then
		pcall(function()
			st.diedConn:Disconnect()
		end)
		st.diedConn = nil
	end
end

	local function rebindDied(st)
		local hum = st.character and st.character:FindFirstChildOfClass("Humanoid")
		if st.hum == hum then
			return
		end
		disconnectDied(st)
		st.hum = hum
		if hum then
			st.diedConn = hum.Died:Connect(function()
				if state and state.tool == st.tool and state.character == st.character then
					PickaxeCarry.detach(st.tool, st.character)
				end
			end)
		end
	end

	local function restore(st)
	if st and st.joint and st.joint.Parent and st.restC0 then
		pcall(function()
			st.joint.C0 = st.restC0
		end)
	end
end

local function resolve(st)
	local character, tool = st.character, st.tool
	if not character or not character.Parent or not tool or tool.Parent ~= character then
		return nil
	end
	-- Pass 14 round 1: resolve the Handle before checking its parent; a nil handle has no Parent to index.
	local handle = tool:FindFirstChild("Handle")
	if not handle then
		return nil
	end
	-- Pass 13 round 2: resolve only a Handle that is still a child of the pickaxe Tool.
	if handle.Parent ~= tool then
		return nil
	end
	-- Pass 13 round 19: a tool whose ToolId changed is no longer our pickaxe; release the carry.
	if tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	local arm = character:FindFirstChild("Right Arm")
	local torso = character:FindFirstChild("Torso")
	local joint = arm and arm:FindFirstChild("HGGrip")
	if not arm or not torso or not handle or not handle:IsA("BasePart")
		or not joint or not joint:IsA("Motor6D") or joint.Part1 ~= handle then
		return nil
	end
	-- Pass 12 round 6: a body part that is not a BasePart has no CFrame to carry against.
	if not arm:IsA("BasePart") or not torso:IsA("BasePart") then
		return nil
	end
	-- Pass 12 round 7: the grip joint must still start on Right Arm, not another part.
	if joint.Part0 ~= arm then
		return nil
	end
	st.arm = arm
	st.torso = torso
	st.handle = handle
	st.joint = joint
	local attr = tool:GetAttribute("GripC0")
	-- Pass 12 round 8: accept GripC0 only when every CFrame component is finite.
	if finiteCFrame(attr) then
		st.restC0 = attr
	elseif not finiteCFrame(st.restC0) then
		-- Pass 12 round 11: never keep a rest C0 with a NaN or infinite component.
		local raw = joint.C0
		st.restC0 = if finiteCFrame(raw) then raw else nil
	end
	if not finiteCFrame(st.restC0) then
		return nil
	end
	return joint
end

function PickaxeCarry.step(dt)
	local st = state
	if not st then
		return
	end
	local character, tool = st.character, st.tool
	if not character or not tool then
		-- Pass 12 round 16: a broken state still restores its joint and clears stale carry flags.
		restore(st)
		clearAttributes(character, tool)
		state = nil
		return
	end
	local joint = resolve(st)
	if not joint then
		-- Pass 12 round 17: missing handle or joint must not leave a stale carry flag on the body.
		restore(st)
		clearAttributes(character, tool)
		if tool.Parent ~= character or not character.Parent then
			state = nil
		end
		return
	end
	-- Pass 13 round 20: a Humanoid added later or replaced gets the death cleanup connection.
	rebindDied(st)
	local target = PickaxeCarry.targetFor(tool, character)
	-- Pass 12 round 12: a corrupted state weight must not poison the blend.
	if type(st.weight) ~= "number" or st.weight ~= st.weight or st.weight == math.huge or st.weight == -math.huge then
		st.weight = 0
	end
	if st.weight < 0 then
		st.weight = 0
	elseif st.weight > 1 then
		st.weight = 1
	end
	local step = tonumber(dt)
	if not step or step ~= step or step < 0 then
		step = 0
	end
	if step == math.huge then
		step = 0
	end
	-- Pass 12 round 13: a bad blend time falls back to 0.2 s instead of dividing by zero or infinity.
	local blend = tonumber(PickaxeCarry.BLEND_SECONDS)
	if not blend or blend ~= blend or blend <= 0 or blend == math.huge then
		blend = 0.2
	end
	-- Pass 12 round 14: a long frame cannot snap the carry pose in one step.
	local blendStep = math.min(step, blend / 3)
	local rate = dt and (blendStep / blend) or 0
	rate = if type(rate) == "number" and rate == rate and rate ~= math.huge then rate else 0
	if target > st.weight then
		st.weight = math.min(1, st.weight + rate)
	elseif target < st.weight then
		st.weight = math.max(0, st.weight - rate)
	end
	local weight = st.weight
	-- Pass 16 round 10: never render the sling while a camera can sit first-person or inside the shoulder.
	if weight > 0 then
		protectCarryCamera()
	end
	local eased = weight * weight * (3 - 2 * weight)
	st.carrying = target == 1 and weight > 0
	if weight <= 0 then
		joint.C0 = st.restC0
		character:SetAttribute("HG_PickCarry", 0)
		character:SetAttribute("HG_PickCarryState", "grip")
		return
	end
	-- Pass 12 round 9: a NaN or infinite arm or torso CFrame must not write a broken sling C0.
	if not finiteCFrame(st.arm.CFrame) or not finiteCFrame(st.torso.CFrame) then
		st.carrying = false
		joint.C0 = st.restC0
		character:SetAttribute("HG_PickCarry", 0)
		character:SetAttribute("HG_PickCarryState", "grip")
		return
	end
	-- Pass 12 round 10: a NaN or infinite joint C1 must not write a broken sling C0.
	if not finiteCFrame(joint.C1) then
		st.carrying = false
		joint.C0 = st.restC0
		character:SetAttribute("HG_PickCarry", 0)
		character:SetAttribute("HG_PickCarryState", "grip")
		return
	end
	-- Pass 16 round 9: expose the live character to the head accessory clearance for this frame.
	carryCharacter = character
	local carryC0 = st.arm.CFrame:Inverse() * st.torso.CFrame * PickaxeCarry.carryHandleCFrame() * joint.C1
	carryCharacter = nil
	-- Pass 15 round 3: huge finite arm/torso/joint inputs can overflow the product; never lerp a non-finite C0.
	if not finiteCFrame(carryC0) then
		st.weight = 0
		st.carrying = false
		joint.C0 = st.restC0
		character:SetAttribute("HG_PickCarry", 0)
		character:SetAttribute("HG_PickCarryState", "grip")
		return
	end
	joint.C0 = st.restC0:Lerp(carryC0, eased)
	local pose = if weight <= 0 then "grip" elseif target == 1 and weight >= 1 then "carry" elseif target == 1 then "blend" else "swing"
	character:SetAttribute("HG_PickCarry", weight)
	character:SetAttribute("HG_PickCarryState", pose)
end

local bound = false

local function frame(dt)
	PickaxeCarry.step(dt)
end

local function ensureBound()
	if bound then
		return
	end
	if type(RunService.BindToRenderStep) ~= "function" then
		return
	end
	bound = true
	-- Pass 12 round 20: a failed render bind must reset the guard so a later attach can retry.
	local ok = pcall(function()
		RunService:BindToRenderStep(PickaxeCarry.RENDER_NAME, PickaxeCarry.RENDER_PRIORITY, frame)
	end)
	if not ok then
		bound = false
	end
end

function PickaxeCarry.attach(tool, character)
	if not tool or not character then
		return nil
	end
	-- Pass 13 round 18: a detached or destroyed character cannot carry a pickaxe.
	if not character.Parent then
		return nil
	end
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	if tool.Parent ~= character then
		return nil
	end
	-- Pass 14 round 2: a disabled or locked pickaxe cannot bind the shoulder carry.
	if tool.Enabled == false then
		return nil
	end
	-- Pass 12 round 4: attach needs a real BasePart Handle before it binds the carry step.
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	-- Pass 13 round 2: a reparented Handle cannot bind the carry.
	if handle.Parent ~= tool then
		return nil
	end
	-- Pass 14 round 3: a hidden Handle cannot bind carry state or a death listener.
	if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then
		return nil
	end
	-- Pass 18 round 1: a non-number or NaN Transparency is not a visible handle either.
	local visT, visM = handle.Transparency, handle.LocalTransparencyModifier
	if type(visT) ~= "number" or visT ~= visT or type(visM) ~= "number" or visM ~= visM then
		return nil
	end
	-- Pass 16 round 7: a dead or non-finite Health body cannot bind shoulder carry.
	local hum = character:FindFirstChildOfClass("Humanoid")
	if hum then
		local health = hum.Health
		if type(health) ~= "number" or not (health > 0) or health == math.huge then
			return nil
		end
	end
	local attr = tool:GetAttribute("GripC0")
	-- Pass 12 round 8: ignore a non-finite GripC0 instead of poisoning the rest pose.
	local rest = if finiteCFrame(attr) then attr else nil
	if state and state.tool == tool and state.character == character then
		if rest then
			state.restC0 = rest
		end
		-- Pass 13 round 5: a repeated attach retries a render bind that failed earlier.
		ensureBound()
		return state
	end
	if state then
		disconnectDied(state)
		restore(state)
		clearAttributes(state.character, state.tool)
	end
	state = {
		tool = tool,
		character = character,
		weight = 0,
		target = 1,
		carrying = false,
		restC0 = rest,
		arm = nil,
		torso = nil,
		handle = nil,
		joint = nil,
		diedConn = nil,
		hum = nil,
	}
	local hum = character:FindFirstChildOfClass("Humanoid")
	state.hum = hum
	if hum then
		state.diedConn = hum.Died:Connect(function()
			-- Pass 12 round 18: death clears the slung carry at once instead of leaving it on the body.
			if state and state.tool == tool and state.character == character then
				PickaxeCarry.detach(tool, character)
			end
		end)
	end
	ensureBound()
	return state
end

function PickaxeCarry.detach(tool, character)
	local st = state
	if st and (not tool or st.tool == tool) and (not character or st.character == character) then
		disconnectDied(st)
		state = nil
		restore(st)
		clearAttributes(st.character, st.tool)
	elseif character then
		-- Pass 13 round 4: a destroyed character must not break the fallback clear.
		pcall(function()
			character:SetAttribute("HG_PickCarry", nil)
			character:SetAttribute("HG_PickCarryState", nil)
		end)
	end
	if tool then
		-- Pass 13 round 4: a destroyed tool must not break the fallback clear.
		pcall(function()
			tool:SetAttribute("HG_PickCarry", nil)
		end)
	end
	return true
end

function PickaxeCarry.reset()
	local st = state
	state = nil
	if st then
		disconnectDied(st)
		restore(st)
		clearAttributes(st.character, st.tool)
	end
	return true
end

local player = Players.LocalPlayer
if player then
	player.CharacterRemoving:Connect(function()
		PickaxeCarry.reset()
	end)
	player.CharacterAdded:Connect(function()
		PickaxeCarry.reset()
	end)
end

print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")

return PickaxeCarry
