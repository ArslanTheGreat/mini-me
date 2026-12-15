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
local SS=game:GetService('ServerScriptService').BetaServer
local W=require(SS.Wallet); local M=require(SS.PhysicalMining); local Cards=require(SS.GirlCards); local Save=require(SS.Save)
local MineLife=require(SS.MineLife)
local out={}
local function girl(id)
  for _,g in ipairs(Cards.state(p).girls or {}) do if g.id==id then return g end; return end; return
end
local function metCount()
  local n=0; for _,x in ipairs(Cards.state(p).girls or {}) do if x.met then n+=1 end end; return n
end
local function line(tag)
  local g=girl('mica')
  table.insert(out, string.format('%s %s met=%d mica bond=%s/%s revealed=%s', tag, W.summary(p), metCount(),
    g and tostring(g.bond) or '?', g and tostring(g.bondMax) or '?', g and tostring(g.revealed) or '?'))
end
local function place(cf)
  for i=1,10 do
    local c=p.Character
    if c and c.Parent==workspace then
      c:PivotTo(cf)
      local hr=c:FindFirstChild('HumanoidRootPart')
      if hr then hr.AssemblyLinearVelocity=Vector3.zero end
      task.wait(0.25)
      local c2=p.Character
      local hr2=c2 and c2:FindFirstChild('HumanoidRootPart')
      if c2==c and hr2 and (hr2.Position-cf.Position).Magnitude<5 then return true end
    end
    task.wait(0.25)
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
  if #Save.profile(p).cores>=3 then break end
  local seam=nearestTimber(); if not seam then break end
  local sp=seam:GetPivot().Position
  place(CFrame.new(sp.X-5,sp.Y+2.5,sp.Z))
  for i=1,8 do
    local c=p.Character; local hr=c and c:FindFirstChild('HumanoidRootPart')
    if not hr then break end
    local aim=((seam:GetPivot().Position+Vector3.new(0,0.5,0))-hr.Position).Unit
    hr.CFrame=CFrame.lookAt(hr.Position,hr.Position+aim)
    M.strike(p,aim)
    task.wait(0.55)
    if #Save.profile(p).cores>=3 or seam:GetAttribute('Spent') then break end
  end
  line('mined '..seam.Name)
end
-- one profile, one owner: bench view next to probe view
local benchY=4
local down=workspace:Raycast(Vector3.new(4148,30,764),Vector3.new(0,-40,0))
if down then benchY=down.Position.Y end
place(CFrame.new(4148,benchY+4,770))
local control=game:GetService('ServerStorage'):FindFirstChild('CuttingControl')
table.insert(out, string.format('probe view: cores=%d', #Save.profile(p).cores))
for i=1,4 do
  if #Save.profile(p).cores==0 then table.insert(out,'no cores left'); break end
  local res=tostring(control:Invoke('Cut', p))
  task.wait(0.4)
  table.insert(out, string.format('bench cut %d -> %s | probe view cores=%d', i, res, #Save.profile(p).cores))
  line('after cut '..i)
  local g=girl('mica')
  if g and g.revealed then table.insert(out,'REVEALED mica at cut '..i); break end
end
-- the player's own hit, through MineLife.playerHit
local target=nil
for _,m in ipairs(workspace:GetDescendants()) do
  if m:IsA('Model') and m:GetAttribute('HP') then target=m; break end
end
if target then
  local before=girl('pippa')
  table.insert(out, string.format('fight target %s hp=%s pippa bond before=%s', target.Name, tostring(target:GetAttribute('HP')), before and tostring(before.bond) or '?'))
  local ok,msg=MineLife.playerHit(p,target,8)
  task.wait(0.4)
  local after=girl('pippa')
  table.insert(out, string.format('fight hit ok=%s msg=%s pippa bond after=%s', tostring(ok), tostring(msg), after and tostring(after.bond) or '?'))
else
  table.insert(out,'no live creature found')
end
line('end')
-- HUD numbers at three widths
local stripY, stripH, panelTop = 174, 34, 214
for _,w in ipairs({1920,480,320}) do
  local stripW=w-28
  local chipW=0.25*stripW-5
  table.insert(out, string.format('hud width=%d strip y=%d..%d chip=%.1f wide, chip bottom=%d, panel top=%d, clear=%s',
    w, stripY, stripY+stripH, chipW, stripY+stripH, panelTop, tostring(stripY+stripH < panelTop)))
end
return table.concat(out,'\n')
