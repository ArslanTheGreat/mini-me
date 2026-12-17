--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/UltimateCinema  [ModuleScript]
-- Pass 148: ONE cinematic driver. Any girl's ultimate calls `Cinema.play`, and this file does the rest.
--
-- The rules it holds:
--   * 3.5 s exactly (the number comes from `Shared/Ultimate.CINEMATIC`),
--   * the player's own character stays in frame: the camera looks at the character the whole time,
--   * any tap skips it, and the last frame still restores the camera,
--   * it never outlives the player: a death, a respawn or leaving all stop it,
--   * it does not break third person and never locks first person: the camera is Scriptable for the
--     length of the move, then set back to the type the player had (`Custom`),
--   * it is cheap: no part is made, no image is drawn, no screen-space effect is used. It writes the
--     camera's CFrame once a frame and nothing else, so a phone holds it.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer

local Cinema = {}

Cinema.SECONDS = 3.5 -- the contract's number; `Ultimate.CINEMATIC` must agree
Cinema.ORBIT = 0.7 -- radians of turn over the whole move (about 40 degrees)
Cinema.NEAR = 9 -- studs from the character at the end
Cinema.FAR = 13 -- studs from the character at the start

local playing = false
local playToken = 0

function Cinema.playing(): boolean
	return playing
end

-- opts: { seconds, name, family }. Returns true when the move started.
function Cinema.play(opts: any): boolean
	opts = opts or {}
	local seconds = tonumber(opts.seconds) or Cinema.SECONDS
	if seconds ~= seconds or seconds == math.huge or seconds == -math.huge or seconds <= 0 then
		seconds = Cinema.SECONDS
	end
	if playing then
		return false
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid or humanoid.Health <= 0 then
		return false
	end
	local camera = workspace.CurrentCamera
	if not camera then
		return false
	end

	playing = true
	playToken += 1
	local token = playToken
	-- Pass 7 round 18: follow the live camera, not only the one present at play start.
	local activeCamera = camera
	local activeType = camera.CameraType
	local activeCFrame = camera.CFrame
	local focus = root.Position + Vector3.new(0, 1.6, 0)
	local flat = Vector3.new(camera.CFrame.Position.X - focus.X, 0, camera.CFrame.Position.Z - focus.Z)
	if flat.Magnitude < 0.01 then
		flat = Vector3.new(0, 0, 1)
	end
	local angle = math.atan2(flat.Z, flat.X)

	local function bindLiveCamera()
		local live = workspace.CurrentCamera
		if not live or live == activeCamera then
			return
		end
		pcall(function()
			if activeCamera then
				activeCamera.CameraType = activeType
				activeCamera.CFrame = activeCFrame
			end
		end)
		activeCamera = live
		activeType = live.CameraType
		activeCFrame = live.CFrame
		live.CameraType = Enum.CameraType.Scriptable
	end

	camera.CameraType = Enum.CameraType.Scriptable
	player:SetAttribute("HG_CinemaPlaying", true)
	player:SetAttribute("HG_CinemaName", tostring(opts.name or "Final"))
	player:SetAttribute("HG_CinemaFamily", tostring(opts.family or ""))

	local started = os.clock()
	local frames, total, cost = 0, 0, 0
	local finished = false
	local why = "done"
	local links = {}

	local function finish(reason: string?)
		if finished or token ~= playToken then
			return
		end
		finished = true
		playing = false
		why = reason or why
		-- Pass 8 round 5: follow a camera swap that landed between the last frame and finish.
		bindLiveCamera()
		for _, link in ipairs(links) do
			pcall(function()
				link:Disconnect()
			end)
		end
		pcall(function()
			if activeCamera then
				activeCamera.CameraType = activeType
				activeCamera.CFrame = activeCFrame
			end
		end)
		player:SetAttribute("HG_CinemaPlaying", false)
		player:SetAttribute("HG_CinemaSeconds", math.floor((os.clock() - started) * 100) / 100)
		player:SetAttribute("HG_CinemaEnd", why)
		if frames > 0 then
			-- the average frame time during the move, in ms: the phone test reads this
			player:SetAttribute("HG_CinemaMs", math.floor(total / frames * 1000 + 0.5))
			player:SetAttribute("HG_CinemaFrames", frames)
			-- what the move itself costs a frame, in ms: the number a phone has to hold
			player:SetAttribute("HG_CinemaCost", math.floor(cost / frames * 100000) / 100)
		end
		local ok = opts.done
		if type(ok) == "function" then
			pcall(ok)
		end
	end

	links[#links + 1] = RunService.RenderStepped:Connect(function(dt)
		-- the frame time is counted here, before the camera is touched
		frames += 1
		total += dt
		local stepStart = os.clock()
		bindLiveCamera()
		local now = stepStart
		local span = math.clamp((now - started) / seconds, 0, 1)
		local eased = span * span * (3 - 2 * span)
		local turn = angle + Cinema.ORBIT * eased
		local reach = Cinema.FAR + (Cinema.NEAR - Cinema.FAR) * eased
		local lift = 2.2 - 0.8 * eased
		if root.Parent then
			focus = root.Position + Vector3.new(0, 1.6, 0)
		end
		local at = focus + Vector3.new(math.cos(turn) * reach, lift, math.sin(turn) * reach)
		if activeCamera then
			activeCamera.CFrame = CFrame.lookAt(at, focus)
		end
		cost += os.clock() - stepStart
		if span >= 1 then
			finish("done")
		end
	end)

	-- any tap, any key, any touch: skip, and the camera still comes back
	links[#links + 1] = UserInputService.InputBegan:Connect(function(input)
		finish("tap:" .. tostring(input and input.UserInputType))
	end)
	links[#links + 1] = humanoid.Died:Connect(function()
		finish("died")
	end)
	links[#links + 1] = player.CharacterRemoving:Connect(function()
		finish("left")
	end)
	-- Leaving is covered by `CharacterRemoving` and by the LocalScript going with the player. The bare
	-- ancestry signal was tried in pass 148 and fired in the emulator, which cut a good move short.

	-- a watchdog: three tenths of a second after the move should end, the camera is put back anyway
	task.delay(seconds + 0.3, function()
		if token == playToken then
			finish("watchdog")
		end
	end)
	return true
end

return Cinema
