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

local Players=game:GetService('Players')
local p=Players:GetPlayers()[1]
local out={}
table.insert(out, string.format('player=%s userId=%d', p.Name, p.UserId))
local grid=workspace:FindFirstChild('HG_HoleGrid')
local seamFloor=workspace:FindFirstChild('HG_SeamFloor')
table.insert(out, string.format('boot: grid parts=%s seamFloor parts=%s', grid and tostring(#grid:GetChildren()) or 'none', seamFloor and tostring(#seamFloor:GetChildren()) or 'none'))
-- wait for a character, with the reason if there is none
local c=nil
for i=1,40 do
  c=p.Character
  if c and c:FindFirstChildOfClass('Humanoid') and c:FindFirstChild('HumanoidRootPart') then break end
  task.wait(0.25)
  c=p.Character
end
table.insert(out, 'character='..tostring(c))
if not c then table.insert(out,'NO CHARACTER after 10 s'); return table.concat(out,'\n') end
local hum=c:FindFirstChildOfClass('Humanoid')
local hr=c:FindFirstChild('HumanoidRootPart')
table.insert(out, string.format('humanoid=%s root=%s parent=%s descendant=%s anchored=%s health=%s state=%s primaryPart=%s',
  tostring(hum), tostring(hr), tostring(hr and hr.Parent), tostring(hr and hr:IsDescendantOf(workspace)),
  tostring(hr and hr.Anchored), tostring(hum and hum.Health), tostring(hum and hum:GetState()), tostring(c.PrimaryPart)))
table.insert(out, string.format('start pos=%.1f,%.1f,%.1f', hr.Position.X, hr.Position.Y, hr.Position.Z))
-- one attempt, with the return value recorded
local target=CFrame.new(4341,-27,909)
local ok,err=pcall(function() return c:PivotTo(target) end)
table.insert(out, string.format('PivotTo ok=%s err=%s returns=%s', tostring(ok), tostring(err), tostring(select('#', pcall(function() return c:PivotTo(target) end)))))
task.wait(0.2)
local r1=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
table.insert(out, string.format('after 0.2s pos=%s dist=%.1f', r1 and string.format('%.1f,%.1f,%.1f',r1.Position.X,r1.Position.Y,r1.Position.Z) or 'nil', r1 and (r1.Position-target.Position).Magnitude or -1))
task.wait(0.8)
local r2=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
table.insert(out, string.format('after 1.0s pos=%s dist=%.1f', r2 and string.format('%.1f,%.1f,%.1f',r2.Position.X,r2.Position.Y,r2.Position.Z) or 'nil', r2 and (r2.Position-target.Position).Magnitude or -1))
-- the vault, mid run
local vault=CFrame.new(4370,-110,1135)
pcall(function() p.Character:PivotTo(vault) end)
task.wait(1.0)
local r3=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
table.insert(out, string.format('vault attempt pos=%s dist=%.1f', r3 and string.format('%.1f,%.1f,%.1f',r3.Position.X,r3.Position.Y,r3.Position.Z) or 'nil', r3 and (r3.Position-vault.Position).Magnitude or -1))
return table.concat(out,'\n')
