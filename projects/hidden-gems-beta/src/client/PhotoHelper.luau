--!nonstrict
-- StarterPlayerScripts/BetaClient/PhotoHelper
-- Pass 69: one repeatable way to take a proof picture.
-- _G.HG_SHOT(name, distance, height, angleDegrees) puts the camera on a floor a player can stand on,
-- prints where it is, how far the target is, and whether the sight line is clear.
-- _G.HG_CAM_RELEASE() stops holding the camera and gives control back to the default camera.
-- Pass 173: the documented _G.HG_SHOT entry now exists, shots reuse a cached part lookup, the camera
-- handler rebinds to the current camera and writes CameraType only when it changes, and release disconnects
-- the RenderStepped handler instead of holding the camera forever.

local RunService = game:GetService("RunService")

local partCache = {}

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function findPart(name)
	local wanted = string.lower(name)
	local cached = partCache[wanted]
	if cached and cached.Parent then
		return cached
	end
	partCache[wanted] = nil
	local all = workspace:GetDescendants()
	for _, d in ipairs(all) do
		if string.lower(d.Name) == wanted then
			local p
			if d:IsA("Model") then
				p = d.PrimaryPart
				if not p or not p:IsA("BasePart") then
					p = d:FindFirstChildWhichIsA("BasePart", true)
				end
			elseif d:IsA("BasePart") then
				p = d
			end
			if p then
				partCache[wanted] = p
				return p
			end
		end
	end
	for _, d in ipairs(all) do
		if string.find(string.lower(d.Name), wanted, 1, true) then
			if d:IsA("Model") then
				local p = d.PrimaryPart
				if not p or not p:IsA("BasePart") then
					p = d:FindFirstChildWhichIsA("BasePart", true)
				end
				if p then
					partCache[wanted] = p
					return p
				end
			elseif d:IsA("BasePart") then
				partCache[wanted] = d
				return d
			end
		end
	end
	return nil
end

local function floorUnder(x, z, fromY, fallbackY)
	if type(fromY) ~= "number" or fromY ~= fromY or math.abs(fromY) == math.huge then
		fromY = 0
	end
	if type(fallbackY) ~= "number" or fallbackY ~= fallbackY or math.abs(fallbackY) == math.huge then
		fallbackY = fromY
	end
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	local hit = workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -400, 0), params)
	return hit and hit.Position.Y or (fallbackY or fromY)
end

local function releaseCamera()
	local conn = _G.HG_CAM_CONN
	_G.HG_CAM_CONN = nil
	_G.HG_CAM = nil
	local prior = _G.HG_CAM_TYPE
	_G.HG_CAM_TYPE = nil
	if conn then
		conn:Disconnect()
	end
	local cam = workspace.CurrentCamera
	if cam and cam.CameraType == Enum.CameraType.Scriptable then
		if prior ~= nil and typeof(prior) == "EnumItem" and prior ~= Enum.CameraType.Scriptable then
			cam.CameraType = prior
		else
			cam.CameraType = Enum.CameraType.Custom
		end
	end
end

local function holdCamera()
	if _G.HG_CAM_CONN then
		return
	end
	_G.HG_CAM_CONN = RunService.RenderStepped:Connect(function()
		local t = _G.HG_CAM
		local cam = workspace.CurrentCamera
		if type(t) ~= "table" or typeof(t.pos) ~= "Vector3" or typeof(t.look) ~= "Vector3" or not cam then
			return
		end
		if cam.CameraType ~= Enum.CameraType.Scriptable then
			_G.HG_CAM_TYPE = cam.CameraType
			cam.CameraType = Enum.CameraType.Scriptable
		end
		cam.CFrame = CFrame.lookAt(t.pos, t.look)
	end)
end

local function shoot(name, distance, height, angle)
	name = tostring(name or "")
	if name == "" then
		print("[Shot] no part name given")
		return false
	end
	local target = findPart(name)
	if not target then
		print("[Shot] no part named " .. tostring(name))
		return false
	end
	distance = math.clamp(finiteNumber(tonumber(distance), 20), 2, 200)
	height = math.clamp(finiteNumber(tonumber(height), 1.6), 0.5, 50)
	angle = math.rad(finiteNumber(tonumber(angle), 0))
	local tp = target.Position
	if typeof(tp) ~= "Vector3" or tp.X ~= tp.X or tp.Y ~= tp.Y or tp.Z ~= tp.Z or math.abs(tp.X) == math.huge or math.abs(tp.Y) == math.huge or math.abs(tp.Z) == math.huge then
		print("[Shot] target has no finite position")
		return false
	end
	local dirFlat = Vector3.new(math.cos(angle), 0, math.sin(angle))
	local camXZ = tp + dirFlat * distance
	local floorY = floorUnder(camXZ.X, camXZ.Z, tp.Y + 6, tp.Y)
	local camPos = Vector3.new(camXZ.X, floorY + height, camXZ.Z)
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	local head = workspace:Raycast(camPos, Vector3.new(0, 0.8, 0), params)
	local headRoom = head and head.Instance.Name or "clear"
	local toTarget = tp - camPos
	local dist = toTarget.Magnitude
	local ray = if dist > 0.5 then workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5), params) else nil
	local sight = ray and ("blocked by " .. ray.Instance.Name) or (dist <= 0.5 and "too close to sight" or "clear sight")
	_G.HG_CAM = { pos = camPos, look = tp }
	holdCamera()
	print(string.format("[Shot] %s | camera (%.1f, %.1f, %.1f), %.1f above floor y %.1f | %.1f studs to target | %s | head room %s",
		target.Name, camPos.X, camPos.Y, camPos.Z, height, floorY, dist, sight, headRoom))
	return true
end

_G.HG_CAM_RELEASE = releaseCamera
_G.HG_SHOT = function(name, distance, height, angleDegrees)
	return shoot(name, distance, height, angleDegrees)
end

workspace:GetAttributeChangedSignal("HGShot"):Connect(function()
	local spec = workspace:GetAttribute("HGShot")
	if type(spec) == "string" then
		local name, d, h, a = string.match(spec, "^([^|]+)|([%d%.]+)|([%d%.]+)|([%d%.%-]+)$")
		if name then
			shoot(name, tonumber(d), tonumber(h), tonumber(a))
		else
			print("[Shot] bad spec " .. spec)
		end
	end
end)
print("[Shot] helper ready: HG_SHOT(name, distance, height, angleDegrees), HG_CAM_RELEASE(), or workspace attribute HGShot")
