local p=game:GetService('Players'):GetPlayers()[1]
local out={}
local seam=nil
for _,d in ipairs(workspace:GetDescendants()) do
  if d:IsA('BasePart') and string.find(d.Name,'Shard') and math.abs(d.Position.Y+30)<5 then seam=d break end
end
if not seam then return 'no seam' end
local c=p.Character
c:PivotTo(CFrame.new(seam.Position.X-5, seam.Position.Y+2.5, seam.Position.Z))
task.wait(0.25)
for i=1,50 do
  task.wait(0.1)
  local ch=p.Character
  local hr=ch and ch:FindFirstChild('HumanoidRootPart')
  local h=ch and ch:FindFirstChildOfClass('Humanoid')
  if not hr or not h then
    table.insert(out, string.format('t=%.1f no character', i*0.1))
  else
    table.insert(out, string.format('t=%.1f pos=%.1f,%.1f,%.1f y=%.2f vy=%.2f hp=%.0f state=%s',
      i*0.1, hr.Position.X, hr.Position.Y, hr.Position.Z, hr.Position.Y, hr.AssemblyLinearVelocity.Y, h.Health, tostring(h:GetState())))
  end
end
return table.concat(out,'\n')
