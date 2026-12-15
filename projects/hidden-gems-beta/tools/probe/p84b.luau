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
local SS=game:GetService('ServerScriptService').BetaServer
local Save=require(SS.Save); local M=require(SS.PhysicalMining); local Cards=require(SS.GirlCards); local W=require(SS.Wallet)
local out={}
local seam=nil; local bd=1e9
for _,m in ipairs(workspace:GetDescendants()) do
  if m:IsA('Model') and m:GetAttribute('Cavern') and not m:GetAttribute('Spent') and m:GetAttribute('SeamTier')=='timber' then
    local hr=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
    local d=hr and (m:GetPivot().Position-hr.Position).Magnitude or 1e9
    if d<bd then seam,bd=m,d end
  end
end
if not seam then return 'no seam' end
local sp=seam:GetPivot().Position
table.insert(out,string.format('seam %s at %.1f,%.1f,%.1f', seam.Name, sp.X,sp.Y,sp.Z))
for i=1,10 do
  local c=p.Character
  if c and c.Parent==workspace then
    c:PivotTo(CFrame.new(sp.X-5,sp.Y+2.5,sp.Z))
    local hr=c:FindFirstChild('HumanoidRootPart')
    if hr then hr.AssemblyLinearVelocity=Vector3.zero end
    task.wait(0.3)
    local c2=p.Character; local hr2=c2 and c2:FindFirstChild('HumanoidRootPart')
    if c2==c and hr2 and (hr2.Position-CFrame.new(sp.X-5,sp.Y+2.5,sp.Z).Position).Magnitude<5 then
      table.insert(out,string.format('placed at %.1f,%.1f,%.1f', hr2.Position.X,hr2.Position.Y,hr2.Position.Z)); break
    end
  end
  task.wait(0.25)
end
for i=1,8 do
  local c=p.Character; local hr=c and c:FindFirstChild('HumanoidRootPart')
  if not hr then table.insert(out,'no character'); break end
  local aim=((seam:GetPivot().Position+Vector3.new(0,0.5,0))-hr.Position).Unit
  hr.CFrame=CFrame.lookAt(hr.Position,hr.Position+aim)
  local ok=M.strike(p,aim)
  task.wait(0.6)
  table.insert(out,string.format('swing %d ok=%s %s cores=%d dist=%.1f', i, tostring(ok), W.summary(p), #Save.profile(p).cores, (hr.Position-seam:GetPivot().Position).Magnitude))
  if #Save.profile(p).cores>0 then break end
end
local benchY=4
local down=workspace:Raycast(Vector3.new(4148,30,764),Vector3.new(0,-40,0))
if down then benchY=down.Position.Y end
p.Character:PivotTo(CFrame.new(4148,benchY+4,770))
task.wait(0.6)
table.insert(out,string.format('bench probe view cores=%d', #Save.profile(p).cores))
local control=game:GetService('ServerStorage'):FindFirstChild('CuttingControl')
for i=1,3 do
  if #Save.profile(p).cores==0 then break end
  local res=tostring(control:Invoke('Cut', p))
  task.wait(0.5)
  local g=nil
  for _,x in ipairs(Cards.state(p).girls or {}) do if x.id=='mica' then g=x end end
  table.insert(out,string.format('bench cut %d -> %s | probe cores=%d mica=%s/%s revealed=%s', i, res, #Save.profile(p).cores, g and tostring(g.bond) or '?', g and tostring(g.bondMax) or '?', g and tostring(g.revealed) or '?'))
  if g and g.revealed then table.insert(out,'REVEALED'); break end
end
return table.concat(out,'\n')
