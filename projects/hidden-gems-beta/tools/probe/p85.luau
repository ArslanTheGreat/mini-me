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
local function girl(id) for _,g in ipairs(Cards.state(p).girls or {}) do if g.id==id then return g end end; return end
local function line(tag)
  local g=girl('mica')
  table.insert(out,string.format('%s %s cores=%d mica=%s/%s revealed=%s', tag, W.summary(p), #Save.profile(p).cores,
    g and tostring(g.bond) or '?', g and tostring(g.bondMax) or '?', g and tostring(g.revealed) or '?'))
end
local function place(cf)
  for i=1,24 do
    local c=p.Character
    if c and c:FindFirstChildOfClass('Humanoid') and c:FindFirstChild('HumanoidRootPart') then
      c:PivotTo(cf)
      task.wait(0.35)
      local c2=p.Character; local hr2=c2 and c2:FindFirstChild('HumanoidRootPart')
      if c2==c and hr2 and (hr2.Position-cf.Position).Magnitude<6 then return true end
    end
    task.wait(0.3)
  end
  return false
end
local function nearestTimber()
  local best,bd=nil,1e9
  for _,m in ipairs(workspace:GetDescendants()) do
    if m:IsA('Model') and m:GetAttribute('Cavern') and not m:GetAttribute('Spent') and m:GetAttribute('SeamTier')=='timber' then
      local hr=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
      local d=hr and (m:GetPivot().Position-hr.Position).Magnitude or 1e9
      if d<bd then best,bd=m,d end
    end
  end
  return best
end
line('start')
for round=1,3 do
  if #Save.profile(p).cores>=2 then break end
  local seam=nearestTimber(); if not seam then table.insert(out,'no seam'); break end
  local sp=seam:GetPivot().Position
  table.insert(out,'place '..seam.Name..'='..tostring(place(CFrame.new(sp.X-5,sp.Y+2.5,sp.Z))))
  for i=1,8 do
    local c=p.Character; local hr=c and c:FindFirstChild('HumanoidRootPart')
    if not hr then break end
    local aim=((seam:GetPivot().Position+Vector3.new(0,0.5,0))-hr.Position).Unit
    hr.CFrame=CFrame.lookAt(hr.Position,hr.Position+aim)
    M.strike(p,aim)
    task.wait(0.6)
    if #Save.profile(p).cores>=2 or seam:GetAttribute('Spent') then break end
  end
  line('mined '..seam.Name)
end
local benchY=4
local down=workspace:Raycast(Vector3.new(4148,30,764),Vector3.new(0,-40,0))
if down then benchY=down.Position.Y end
table.insert(out,'bench place='..tostring(place(CFrame.new(4148,benchY+4,770))))
local control=game:GetService('ServerStorage'):FindFirstChild('CuttingControl')
for i=1,3 do
  if #Save.profile(p).cores==0 then table.insert(out,'no cores left'); break end
  local res=tostring(control:Invoke('Cut', p))
  task.wait(0.5)
  table.insert(out,string.format('bench cut %d -> %s', i, res))
  line('after cut '..i)
  local g=girl('mica')
  if g and g.revealed then table.insert(out,'REVEALED mica'); break end
end
line('end')
return table.concat(out,'\n')
