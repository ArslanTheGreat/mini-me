-- Pass 110 guard: a probe never moves a player who is really playing. If anyone is in the server it stops here.
do
	local names = {}
	for _, p in ipairs(game:GetService("Players"):GetPlayers()) do
		table.insert(names, p.Name)
	end
	if #names > 0 then
		print(string.format("[Probe] REFUSED: %d player(s) in the server (%s); the rig only runs in a place with no player",
			#names, table.concat(names, ", ")))
		return
	end
end

local p=game:GetService('Players'):GetPlayers()[1]
local out={}
local function pos()
  local hr=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
  local h=p.Character and p.Character:FindFirstChildOfClass('Humanoid')
  if not hr then return 'nil' end
  return string.format('%.1f,%.1f,%.1f hp=%s', hr.Position.X, hr.Position.Y, hr.Position.Z, h and tostring(h.Health) or '?')
end
task.wait(3)
table.insert(out,'after play: '..pos())
local function try(label, target, n)
  for i=1,n do
    local hr=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
    if hr then hr.CFrame=CFrame.new(target) end
    task.wait(0.4)
    table.insert(out, string.format('%s try %d -> %s', label, i, pos()))
  end
end
try('village', Vector3.new(4000,8,812), 4)
try('seam', Vector3.new(4341,-28,909), 4)
-- what is around the spawn pad
local centre=Vector3.new(4019,-116,409)
local near={}
for _,d in ipairs(workspace:GetDescendants()) do
  if d:IsA('BasePart') and (d.Position-centre).Magnitude < 14 then
    table.insert(near, string.format('%s (%s) at %.0f,%.0f,%.0f canTouch=%s', d:GetFullName(), d.ClassName, d.Position.X,d.Position.Y,d.Position.Z, tostring(d.CanTouch)))
  end
end
table.insert(out,'near spawn pad: '..#near)
for i=1,math.min(#near,12) do table.insert(out, near[i]) end
return table.concat(out,'\n')
