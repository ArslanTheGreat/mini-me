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
local sl=workspace:FindFirstChild('SpawnLocation')
local s={}
table.insert(s,'RespawnLocation='..tostring(p.RespawnLocation))
if sl then table.insert(s, string.format('SpawnLocation %.0f,%.0f,%.0f enabled=%s neutral=%s', sl.Position.X, sl.Position.Y, sl.Position.Z, tostring(sl.Enabled), tostring(sl.Neutral))) end
for _,d in ipairs(workspace:GetDescendants()) do
  if d:IsA('Script') or d:IsA('LocalScript') or d:IsA('ModuleScript') then table.insert(s, 'script '..d:GetFullName()) end
end
local seam=nil
for _,d in ipairs(workspace:GetDescendants()) do
  if d:IsA('BasePart') and string.find(d.Name,'Shard') and math.abs(d.Position.Y+30)<4 then seam=d; break end
end
local root=p.Character:FindFirstChild('HumanoidRootPart')
local addCount=0
p.CharacterAdded:Connect(function() addCount+=1 end)
root.CFrame = CFrame.new(seam.Position.X-6, seam.Position.Y+8, seam.Position.Z)
local out={table.concat(s,' | ')}
for i=1,10 do
  task.wait(0.1)
  local c=p.Character
  local hr=c and c:FindFirstChild('HumanoidRootPart')
  local h=c and c:FindFirstChildOfClass('Humanoid')
  table.insert(out, string.format('t=%.1f chr=%s pos=%s hp=%s added=%d', i*0.1, tostring(c), hr and string.format('%.1f,%.1f,%.1f',hr.Position.X,hr.Position.Y,hr.Position.Z) or 'nil', h and tostring(h.Health) or 'nil', addCount))
end
return table.concat(out,'\n')
