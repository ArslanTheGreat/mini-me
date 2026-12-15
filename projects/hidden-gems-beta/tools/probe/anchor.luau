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
local function sample(tag)
  local c=p.Character
  local hr=c and c:FindFirstChild('HumanoidRootPart')
  local h=c and c:FindFirstChildOfClass('Humanoid')
  if not hr or not h then table.insert(out, tag..' no character'); return end
  table.insert(out, string.format('%s anchored=%s platformStand=%s sit=%s state=%s parts=%d pos=%.1f,%.1f,%.1f',
    tag, tostring(hr.Anchored), tostring(h.PlatformStand), tostring(h.Sit), tostring(h:GetState()), #c:GetChildren(),
    hr.Position.X, hr.Position.Y, hr.Position.Z))
end
-- item 1: watch it for 3 s, one line per 0.1 s
for i=1,30 do
  task.wait(0.1)
  sample(string.format('t=%.1f', i*0.1))
end
-- item 2: unanchor, set Running, then move to three places late in the run
local targets={{'village',Vector3.new(4000,8,812)},{'plinth',Vector3.new(4034,-14,768)},{'seam',Vector3.new(4341,-28,909)}}
for _,t in ipairs(targets) do
  local c=p.Character
  local hr=c and c:FindFirstChild('HumanoidRootPart')
  local h=c and c:FindFirstChildOfClass('Humanoid')
  if hr and h then
    hr.Anchored=false
    h.PlatformStand=false
    h.Sit=false
    h:ChangeState(Enum.HumanoidStateType.Running)
    hr.CFrame=CFrame.new(t[2])
    hr.AssemblyLinearVelocity=Vector3.zero
  end
  task.wait(1.0)
  sample('move-'..t[1])
end
-- who else is anchored
local anchoredRoots={}
for _,d in ipairs(workspace:GetDescendants()) do
  if d:IsA('BasePart') and d.Name=='HumanoidRootPart' and d.Anchored then
    table.insert(anchoredRoots, d.Parent and d.Parent.Name or '?')
  end
end
table.insert(out,'anchored roots in workspace: '..#anchoredRoots)
for i=1,math.min(#anchoredRoots,10) do table.insert(out,'  '..anchoredRoots[i]) end
return table.concat(out,'\n')
