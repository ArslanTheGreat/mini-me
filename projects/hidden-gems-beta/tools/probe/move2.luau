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
local c=p.Character
local hr=c:FindFirstChild('HumanoidRootPart')
local _h=c:FindFirstChildOfClass('Humanoid')
local joints={}
for _,j in ipairs(hr:GetJoints()) do
  local other=j.Part0==hr and j.Part1 or j.Part0
  table.insert(joints, string.format('%s(%s)->%s', j.Name, j.ClassName, other and other:GetFullName() or 'nil'))
end
table.insert(out,'root joints: '..#joints)
for i=1,math.min(#joints,10) do table.insert(out,'  '..joints[i]) end
local cons={}
for _,d in ipairs(c:GetDescendants()) do
  if d:IsA('AlignPosition') or d:IsA('BodyPosition') or d:IsA('LinearVelocity') or d:IsA('AlignOrientation') or d:IsA('BodyGyro') then
    table.insert(cons, d.Name..'('..d.ClassName..') enabled='..tostring(d.Enabled))
  end
end
table.insert(out,'character constraints: '..#cons..' '..table.concat(cons,', '))
table.insert(out,'StartPos: '..string.format('%.1f,%.1f,%.1f', hr.Position.X,hr.Position.Y,hr.Position.Z))
hr.CFrame=CFrame.new(4000,10,812); task.wait(0.6)
table.insert(out,'after root.CFrame: '..string.format('%.1f,%.1f,%.1f', hr.Position.X,hr.Position.Y,hr.Position.Z))
c:PivotTo(CFrame.new(4040,12,780)); task.wait(0.6)
local hr2=p.Character:FindFirstChild('HumanoidRootPart')
table.insert(out,'after model:PivotTo: '..string.format('%.1f,%.1f,%.1f', hr2.Position.X,hr2.Position.Y,hr2.Position.Z))
local h2=p.Character:FindFirstChildOfClass('Humanoid')
h2:MoveTo(Vector3.new(4100,10,760)); task.wait(1.5)
local hr3=p.Character:FindFirstChild('HumanoidRootPart')
table.insert(out,'after MoveTo: '..string.format('%.1f,%.1f,%.1f', hr3.Position.X,hr3.Position.Y,hr3.Position.Z))
table.insert(out,'root anchored now: '..tostring(hr3.Anchored)..' state='..tostring(h2:GetState()))
return table.concat(out,'\n')
