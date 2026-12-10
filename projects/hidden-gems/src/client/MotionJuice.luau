--!strict
-- Snappy body motion on the local character: a small squash on landing, a stretch on
-- take-off and a dust puff at the feet. It scales only the Humanoid body scales, so it
-- never touches velocity, health, the server or another player.
--
-- Restores every captured scale on respawn and on stop.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local MotionJuice = {}

local started = false
local connections: { RBXScriptConnection } = {}
local stateConnection: RBXScriptConnection? = nil
local bound: Humanoid? = nil
local baseWidth = 1
local baseHeight = 1
local baseDepth = 1
local token = 0

local function dust(position: Vector3): ()
	local anchor = Instance.new("Part")
	anchor.Name = "LandingDust"
	anchor.Size = Vector3.new(0.1, 0.1, 0.1)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.CastShadow = false
	anchor.Position = position
	anchor.Parent = workspace
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = "Dust"
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Rate = 0
	emitter.Lifetime = NumberRange.new(0.3, 0.55)
	emitter.Speed = NumberRange.new(3, 7)
	emitter.SpreadAngle = Vector2.new(85, 85)
	emitter.Size = NumberSequence.new(0.28)
	emitter.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.35),
		NumberSequenceKeypoint.new(1, 1),
	})
	emitter.Color = ColorSequence.new(Color3.fromRGB(226, 236, 240))
	emitter.LightEmission = 0.2
	emitter.Parent = anchor
	emitter:Emit(14)
	task.delay(0.7, function()
		anchor:Destroy()
	end)
end

local function bind(character: Model): ()
	local humanoid = character:WaitForChild("Humanoid", 8)
	if not humanoid or not humanoid:IsA("Humanoid") then
		return
	end
	-- Some rigs (and the test avatar) use a Humanoid without the R15 scale properties.
	-- Squash would error on every state change there, so leave the rig untouched.
	local scaleOk = pcall(function()
		baseWidth = humanoid.WidthScale
		baseHeight = humanoid.HeightScale
		baseDepth = humanoid.DepthScale
	end)
	if not scaleOk then
		return
	end
	token += 1
	local myToken = token
	if stateConnection then
		stateConnection:Disconnect()
		stateConnection = nil
	end
	bound = humanoid

	local function shape(width: number, height: number, duration: number): ()
		TweenService:Create(humanoid, TweenInfo.new(duration, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			WidthScale = baseWidth * width,
			HeightScale = baseHeight * height,
			DepthScale = baseDepth * width,
		}):Play()
	end

	local function settle(): ()
		task.delay(0.2, function()
			if myToken ~= token or not humanoid.Parent then
				return
			end
			TweenService:Create(humanoid, TweenInfo.new(0.2, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
				WidthScale = baseWidth,
				HeightScale = baseHeight,
				DepthScale = baseDepth,
			}):Play()
		end)
	end

	stateConnection = humanoid.StateChanged:Connect(function(_, new)
		if myToken ~= token or not humanoid.Parent then
			return
		end
		if new == Enum.HumanoidStateType.Jumping then
			shape(0.97, 1.06, 0.1)
			settle()
		elseif new == Enum.HumanoidStateType.Landed then
			local root = character:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") then
				local speed = Vector3.new(root.AssemblyLinearVelocity.X, 0, root.AssemblyLinearVelocity.Z).Magnitude
				if speed > 12 then
					dust(root.Position - Vector3.new(0, 2.4, 0))
				end
			end
			shape(1.06, 0.9, 0.09)
			settle()
		end
	end)
end

function MotionJuice.start(): ()
	if started then
		return
	end
	started = true
	local character = player.Character
	if character then
		bind(character)
	end
	table.insert(connections, player.CharacterAdded:Connect(bind))
end

function MotionJuice.stop(): ()
	started = false
	token += 1
	if stateConnection then
		stateConnection:Disconnect()
		stateConnection = nil
	end
	for _, connection in connections do
		connection:Disconnect()
	end
	connections = {}
	if bound and bound.Parent then
		bound.WidthScale = baseWidth
		bound.HeightScale = baseHeight
		bound.DepthScale = baseDepth
	end
	bound = nil
end

return MotionJuice
