--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/BetaClientLink
-- Pass 129: ReplicatedStorage.BetaClient is the folder the clients wait for. The server's save module
-- publishes it on boot, before any player joins. A client can start before it exists, so this waits with a
-- timeout and retries, the same rule the cards use: one slow boot does not leave it dead.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local TRIES = 10
local WAIT_SECONDS = 15

local function waitForFolder(timeout: number)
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

return "BetaClientLink ready"
