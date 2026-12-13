--!nonstrict
-- StarterPlayerScripts/BetaClient/MovePoseRunner
-- Pass 161: the movement pose, wired to the character, one runner per player.
--
-- WHAT IT DOES
--   Every frame it reads the move vector the Humanoid is walking on, the real speed and the sprint state, calls
--   `Shared/MovePose.step`, then `MovePose.apply` once. That is the whole wiring: no clip, no new asset, walk 18
--   and sprint 26 unchanged, `Shared/LocomotionSet` still owns idle, walk, run, jump and fall.
--
-- WHAT IT LEAVES ALONE
--   The right arm. `Shared/PickaxeIK` owns it while a swing runs, with one `IKControl` on the chain
--   RightUpperArm -> RightLowerArm -> RightHand. This runner never writes the right shoulder and never builds a
--   second control on that chain. `PickaxeMotorChain.ENABLED` stays false and `AvatarJointUpgrade` stays on.
--
-- WHEN IT IS QUIET
--   Standing still, the pose is not written at all: the clips own the joints and nothing here fights them. The
--   runner starts on every spawn and stops on death, respawn and leave, so a dead rig is never written.
--
-- THE PROOF NUMBERS
--   Every frame the pose it computed is published on the character as `HG_Pose*`, so a picture and a log line
--   read the same values: direction, yaw, lean, bank, waist, arm open, stride and speed.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local MovePose = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MovePose"))

local MovePoseRunner = {}

MovePoseRunner.QUIET_SPEED = 0.6 -- studs/s. Below this the character is standing, and the pose writes nothing.

local runners = {}
MovePoseRunner.runners = runners

local function publish(character, state)
	character:SetAttribute("HG_PoseDirection", state.outDirection)
	character:SetAttribute("HG_PoseYaw", math.floor(state.outYaw * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseLean", math.floor(state.outLean * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseBank", math.floor(state.outBank * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseWaist", math.floor(state.outWaist * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseArmOpen", math.floor(state.outArmOpen * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseStride", math.floor(state.outStride * 100 + 0.5) / 100)
	character:SetAttribute("HG_PoseSpeed", math.floor(state.outSpeed * 10 + 0.5) / 10)
end

function MovePoseRunner.attach(character)
	if not character or runners[character] then
		return runners[character]
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local root = character:FindFirstChild("HumanoidRootPart")
	if not humanoid or not root then
		return nil
	end
	local joints = MovePose.bind(character)
	-- The right shoulder is never this runner's: `PickaxeIK` puts one IKControl on that chain for the length of
	-- a swing, and a second writer on the same chain makes the arm jitter. Dropping the row here is the whole
	-- guard, and `MovePose.apply` skips a joint it does not have.
	joints.shoulderRight = nil
	local runner = {
		character = character,
		humanoid = humanoid,
		root = root,
		joints = joints,
		state = MovePose.newState(),
		written = 0,
	}
	runners[character] = runner
	character.Died:Connect(function()
		MovePoseRunner.detach(character)
	end)
	character.AncestryChanged:Connect(function()
		if not character.Parent then
			MovePoseRunner.detach(character)
		end
	end)
	return runner
end

function MovePoseRunner.detach(character)
	if not character then
		return false
	end
	runners[character] = nil
	return true
end

-- One frame for one character: read the move, step the pose, and write it only while the character moves.
function MovePoseRunner.tick(runner, dt: number)
	local humanoid = runner.humanoid
	local root = runner.root
	if not humanoid or not humanoid.Parent or not root or not root.Parent or humanoid.Health <= 0 then
		MovePoseRunner.detach(runner.character)
		return 0
	end
	local move = humanoid.MoveDirection
	local velocity = root.AssemblyLinearVelocity
	local flat = Vector3.new(velocity.X, 0, velocity.Z)
	local speed = flat.Magnitude
	local sprinting = speed > MovePose.WALK_SPEED + 1
	-- `Humanoid:MoveTo` walks the character without setting `MoveDirection`, so a character that is moving with
	-- no move vector reads its own velocity: the direction the body is really going is the direction to pose.
	local moveX, moveZ = move.X, move.Z
	if moveX == 0 and moveZ == 0 and speed > 0.1 then
		local unit = flat.Unit
		moveX, moveZ = unit.X, unit.Z
	end
	MovePose.step(runner.state, { moveX = moveX, moveZ = moveZ, speed = speed, sprint = sprinting }, dt)
	publish(runner.character, runner.state)
	if speed < MovePoseRunner.QUIET_SPEED then
		-- standing: the clips own the joints, and the pose is not written at all
		return 0
	end
	runner.written = MovePose.apply(runner.joints, runner.state)
	return runner.written
end

RunService.Heartbeat:Connect(function(dt)
	for character, runner in pairs(runners) do
		if not character.Parent then
			runners[character] = nil
			continue
		end
		MovePoseRunner.tick(runner, dt)
	end
end)

local function watchPlayer(player)
	player.CharacterAdded:Connect(function(character)
		task.defer(MovePoseRunner.attach, character)
	end)
	if player.Character then
		task.defer(MovePoseRunner.attach, player.Character)
	end
	player.CharacterRemoving:Connect(function(character)
		MovePoseRunner.detach(character)
	end)
end

for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)
Players.PlayerRemoving:Connect(function(player)
	MovePoseRunner.detach(player.Character)
end)

return MovePoseRunner
