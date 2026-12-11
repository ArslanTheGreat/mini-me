--!nonstrict
-- StarterPlayerScripts/BetaClient/PhotoHelper
-- Pass 69: one repeatable way to take a proof picture.
-- _G.HG_SHOT(name, distance, height, angleDegrees) puts the camera on a floor a player can stand on,
-- prints where it is, how far the target is, and whether the sight line is clear.

local RunService = game:GetService("RunService")

local function findPart(name)
	local wanted = string.lower(name)
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and string.find(string.lower(d.Name), wanted) then
			local p = d.PrimaryPart
			if not p then
				for _, c in ipairs(d:GetDescendants()) do
					if c:IsA("BasePart") then
						p = c
						break
					end
				end
			end
			if p then
				return p
			end
		elseif d:IsA("BasePart") and string.find(string.lower(d.Name), wanted) then
			return d
		end
	end
	return nil
end

local function floorUnder(x, z, fromY)
	local hit = workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -400, 0))
	return hit and hit.Position.Y or fromY
end

local function shoot(name, distance, height, angle)
	local target = findPart(name)
	if not target then
		print("[Shot] no part named " .. tostring(name))
		return false
	end
	distance = distance or 20
	height = height or 1.6
	angle = math.rad(angle or 0)
	local tp = target.Position
	local dirFlat = Vector3.new(math.cos(angle), 0, math.sin(angle))
	local camXZ = tp + dirFlat * distance
	local floorY = floorUnder(camXZ.X, camXZ.Z, tp.Y + 6)
	local camPos = Vector3.new(camXZ.X, floorY + height, camXZ.Z)
	local head = workspace:Raycast(camPos, Vector3.new(0, 0.8, 0))
	local headRoom = head and head.Instance.Name or "clear"
	local toTarget = tp - camPos
	local dist = toTarget.Magnitude
	local ray = workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5))
	local sight = ray and ("blocked by " .. ray.Instance.Name) or "clear sight"
	local cam = workspace.CurrentCamera
	_G.HG_CAM = { pos = camPos, look = tp }
	if not _G.HG_CAM_CONN then
		_G.HG_CAM_CONN = RunService.RenderStepped:Connect(function()
			local t = _G.HG_CAM
			if t then
				cam.CameraType = Enum.CameraType.Scriptable
				cam.CFrame = CFrame.lookAt(t.pos, t.look)
			end
		end)
	end
	print(string.format("[Shot] %s | camera (%.1f, %.1f, %.1f), %.1f above floor y %.1f | %.1f studs to target | %s | head room %s",
		target.Name, camPos.X, camPos.Y, camPos.Z, height, floorY, dist, sight, headRoom))
	return true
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
print("[Shot] helper ready: set workspace attribute HGShot to name|distance|height|angle")
