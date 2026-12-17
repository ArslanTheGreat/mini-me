--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/BetaClientLink
-- Pass 129: ReplicatedStorage.BetaClient is the folder the clients wait for. The server's save module
-- publishes it on boot, before any player joins. A client can start before it exists, so this waits with a
-- timeout and retries, the same rule the cards use: one slow boot does not leave it dead.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- PASS 266: THE CLIENT ERROR IS READ WHERE IT HAPPENS. Client warnings do reach the Studio log this
-- session reads, so the message and the stack go there directly. This script is the one that must still
-- speak when another client script dies: it sets `HG_LinkAt` on the player and marks its own start, so a
-- silent client is visible without the console at all.
warn("[HG] link start")
pcall(function()
	game:GetService("ScriptContext").Error:Connect(function(message, stack)
		warn("[HG-ERROR] " .. tostring(message) .. " || " .. tostring(stack))
	end)
end)
pcall(function()
	game:GetService("LogService").MessageOut:Connect(function(message, kind)
		if kind == Enum.MessageType.MessageError then
			warn("[HG-LOG-ERROR] " .. tostring(message))
		end
	end)
end)

-- Pass 145: one attribute says this script ran, so a fresh join can be checked without the console.
game:GetService("Players").LocalPlayer:SetAttribute("HG_LinkAt", os.clock())

local TRIES = 10
local WAIT_SECONDS = 15

local function waitForFolder(timeout: number)
	if timeout ~= timeout or timeout == math.huge or timeout == -math.huge or timeout <= 0 then
		timeout = 0
	end
	local deadline = os.clock() + timeout
	repeat
		local folder = ReplicatedStorage:FindFirstChild("BetaClient")
		if folder then
			return folder
		end
		task.wait(0.5)
	until os.clock() > deadline
	return nil
end

local folder = nil
local tries = 0
while not folder and tries < TRIES do
	tries += 1
	folder = waitForFolder(WAIT_SECONDS)
	if not folder then
		print(string.format("[ClientLink] no ReplicatedStorage.BetaClient after try %d of %d, retrying", tries, TRIES))
		task.wait(2)
	end
end

if not folder then
	warn(string.format("[ClientLink] gave up after %d tries: the server never published BetaClient", TRIES))
	return "ClientLink: no BetaClient"
end

local state = folder:WaitForChild("SaveState", 10)
local mode = folder:FindFirstChild("SaveMode")
local version = folder:FindFirstChild("Version")

print(string.format("[ClientLink] BetaClient ready after %d try(s): version %s, save %s (%s)",
	tries,
	version and version.Value or "?",
	state and state.Value or "?",
	mode and mode.Value or "?"))

-- Tell the server, so a slow or dead boot is visible in one place instead of only on the client.
local report = folder:FindFirstChild("ClientReady")
if report and report:IsA("RemoteEvent") then
	report:FireServer()
end

-- The save state changes during a session (a write can be refused and retried). Report it once per change,
-- so a player who loses a write is not left thinking the profile is safe.
if state then
	state.Changed:Connect(function(value)
		print(string.format("[ClientLink] save state now %s", tostring(value)))
	end)
end

-- Pass 145: the player's five animation states have one owner, and it starts here. A LocalScript added to the
-- open place did not start on a play start until it was disabled and enabled once (proved with a probe script
-- on 13 Dec 2026), and a player who joins without it walks with no animation at all. This script has always
-- run on join, so it requires the module and the module starts itself when it is required.
task.spawn(function()
	local ok, err = pcall(function()
		return require(script.Parent:WaitForChild("Locomotion", 20))
	end)
	if not ok then
		game:GetService("Players").LocalPlayer:SetAttribute("HG_LinkErr", tostring(err))
	end
	print(if ok then "[ClientLink] locomotion started" else "[ClientLink] locomotion failed: " .. tostring(err))
end)

-- Pass 146: the NPC talk box. It starts here for the same reason: a module required by this script runs on
-- join, and the box then waits for the server's one remote.
task.spawn(function()
	local ok, err = pcall(function()
		return require(script.Parent:WaitForChild("TalkBox", 20))
	end)
	if not ok then
		game:GetService("Players").LocalPlayer:SetAttribute("HG_TalkErr", tostring(err))
	end
	print(if ok then "[ClientLink] talk box started" else "[ClientLink] talk box failed: " .. tostring(err))
end)

-- C stance: the visible R6 crouch and prone pose runs on join with the same start guard as Locomotion.
task.spawn(function()
	local ok, err = pcall(function()
		return require(script.Parent:WaitForChild("StancePoseRunner", 20))
	end)
	if not ok then
		game:GetService("Players").LocalPlayer:SetAttribute("HG_StancePoseErr", tostring(err))
	end
	print(if ok then "[ClientLink] stance pose started" else "[ClientLink] stance pose failed: " .. tostring(err))
end)

-- Pass 5 round 5: the Landing health flash starts for this player on join. Landing.client reads
-- health changes now and on every CharacterAdded, and sets HG_HealthFlash, HG_HealthFlashAt and
-- HG_HealthFlashTime for the HUD.
task.spawn(function()
	local ok, err = pcall(function()
		local Landing = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Landing"))
		Landing.client(game:GetService("Players").LocalPlayer)
	end)
	if not ok then
		game:GetService("Players").LocalPlayer:SetAttribute("HG_LandingErr", tostring(err))
	end
	print(if ok then "[ClientLink] landing flash started" else "[ClientLink] landing flash failed: " .. tostring(err))
end)

return "BetaClientLink ready"
