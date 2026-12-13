--!nonstrict
-- ServerScriptService/Server/BlockyBody
-- Pass 168: one body for every player. The rig itself is a Studio object - StarterPlayer.StarterCharacter, the
-- blocky R15 body from the owner's clips (hidden-gems/AVATAR-BODIES.md). This module is the server guard that
-- keeps that rig the body: it switches the player's own avatar off, sets the smile face, pins the hip height and
-- keeps the right hand a tool can grip.
--
-- It never applies a HumanoidDescription. An apply puts the default face back on the head and can carry a hat
-- with it, so the face is a Decal named `face` on Head, set again on every respawn.
-- It touches no joint, no Motor6D and no part size or scale after spawn, so FootIK and the pickaxe are not
-- fought. Walk 18 and sprint 26 do not change; the body changes what the character hits, not how fast it moves.
-- Off: Config.BLOCKY_BODY = false gives the owner his own avatar back. See docs/BLOCKY-BODY.md.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}

local playerHooks = {}      -- [Player] = { RBXScriptConnection }, cleared on leave
local charHooks = {}        -- [Model] = { RBXScriptConnection }, cleared on death and respawn
local playerAdded = nil
local playerRemoving = nil
local appearanceWas = nil

local function log(line: string)
	print("[BlockyBody] " .. line)
end

local function disconnectAll(list)
	for _, connection in ipairs(list or {}) do
		pcall(function()
			connection:Disconnect()
		end)
	end
end

-- A named refusal is the loud part: the reason is one of `no character`, `no Humanoid`, `no RightHand`, `no Head`.
local function refuse(character, why: string)
	local name = "nothing"
	if character and character.Name then
		name = character:GetFullName()
	end
	warn(string.format("[BlockyBody] refused %s: %s", name, why))
	return false, why
end

local function setFace(head)
	local face = head:FindFirstChild("face")
	if face and not face:IsA("Decal") then
		face:Destroy()
		face = nil
	end
	if not face then
		face = Instance.new("Decal")
		face.Name = "face"
		face.Parent = head
	end
	face.Texture = Config.body.faceTexture
end

-- A tool welds to RightHand through this attachment. Left alone when it is there; made only when the rig lost it.
local function keepGrip(hand)
	local grip = hand:FindFirstChild("RightGripAttachment")
	if grip and grip:IsA("Attachment") then
		return grip
	end
	if grip then
		grip:Destroy()
	end
	grip = Instance.new("Attachment")
	grip.Name = "RightGripAttachment"
	grip.CFrame = CFrame.new()
	grip.Parent = hand
	log(string.format("%s: the right hand had no RightGripAttachment, one is on it now",
		hand.Parent and hand.Parent.Name or "character"))
	return grip
end

-- Every check runs before the first write, so a refused body is left exactly as it was.
function BlockyBody.apply(character)
	if not Config.BLOCKY_BODY then
		return false, "off"
	end
	if typeof(character) ~= "Instance" or not character:IsA("Model") then
		return refuse(character, "no character")
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return refuse(character, "no Humanoid")
	end
	local rightHand = character:FindFirstChild("RightHand")
	if not rightHand or not rightHand:IsA("BasePart") then
		return refuse(character, "no RightHand")
	end
	local head = character:FindFirstChild("Head")
	if not head or not head:IsA("BasePart") then
		return refuse(character, "no Head")
	end

	-- Past this line the body is ours. No joint, Motor6D or scale is written here.
	humanoid.HipHeight = Config.body.hipHeight
	setFace(head)
	keepGrip(rightHand)
	return true
end

local function clearCharacter(character)
	local hooks = charHooks[character]
	if hooks then
		charHooks[character] = nil
		disconnectAll(hooks)
	end
end

local function watchCharacter(player, character)
	clearCharacter(character)
	local ok = BlockyBody.apply(character)
	if not ok then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local hooks = {}
	charHooks[character] = hooks
	table.insert(hooks, humanoid.Died:Connect(function()
		clearCharacter(character)
		log(player.Name .. ": died, the body controls are cleared and the next spawn gets a fresh set")
	end))
end

local function watchPlayer(player)
	if playerHooks[player] then
		return
	end
	local hooks = {}
	playerHooks[player] = hooks
	table.insert(hooks, player.CharacterAdded:Connect(function(character)
		watchCharacter(player, character)
	end))
	table.insert(hooks, player.CharacterRemoving:Connect(function(character)
		clearCharacter(character)
	end))
	if player.Character then
		watchCharacter(player, player.Character)
	end
end

local function forgetPlayer(player)
	local hooks = playerHooks[player]
	if hooks then
		playerHooks[player] = nil
		disconnectAll(hooks)
	end
	if player.Character then
		clearCharacter(player.Character)
	end
	log(player.Name .. ": left, every body control is cleared")
end

function BlockyBody.start()
	if not Config.BLOCKY_BODY then
		log("off: Config.BLOCKY_BODY is false, the player's own avatar comes back")
		return false
	end
	if playerAdded then
		return false
	end
	-- The second lock behind the fixed rig: the platform draws no clothes, hats, body colours or packages.
	appearanceWas = StarterPlayer.LoadCharacterAppearance
	StarterPlayer.LoadCharacterAppearance = false
	playerAdded = Players.PlayerAdded:Connect(watchPlayer)
	playerRemoving = Players.PlayerRemoving:Connect(forgetPlayer)
	for _, player in ipairs(Players:GetPlayers()) do
		watchPlayer(player)
	end
	log(string.format("started: one blocky body, hip height %.2f, face %s, %d player(s) watched",
		Config.body.hipHeight, Config.body.faceTexture, #Players:GetPlayers()))
	return true
end

function BlockyBody.stop()
	if not Config.BLOCKY_BODY then
		return false
	end
	if playerAdded then
		playerAdded:Disconnect()
		playerAdded = nil
	end
	if playerRemoving then
		playerRemoving:Disconnect()
		playerRemoving = nil
	end
	for player, hooks in pairs(playerHooks) do
		playerHooks[player] = nil
		disconnectAll(hooks)
	end
	for character, hooks in pairs(charHooks) do
		charHooks[character] = nil
		disconnectAll(hooks)
	end
	if appearanceWas ~= nil then
		StarterPlayer.LoadCharacterAppearance = appearanceWas
		appearanceWas = nil
	end
	log("stopped: every connection is off and LoadCharacterAppearance is back to the value it had")
	return true
end

return BlockyBody
