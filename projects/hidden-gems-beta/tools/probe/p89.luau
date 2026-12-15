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
local _Save=require(SS.Save); local M=require(SS.PhysicalMining); local Cards=require(SS.GirlCards)
local W=require(SS.Wallet); local Mining=require(SS.MiningService)
local out={}
local function girl(id) for _,g in ipairs(Cards.state(p).girls or {}) do if g.id==id then return g end end  return end
local function line(tag)
  local g=girl('mica')
  table.insert(out,string.format('%s %s cores=%d mica=%s/%s revealed=%s', tag, W.summary(p), #Mining.cores(p),
    g and tostring(g.bond) or '?', g and tostring(g.bondMax) or '?', g and tostring(g.revealed) or '?'))
end
local function freshCharacter()
  p:LoadCharacter()
  for i=1,40 do
    local c=p.Character
    local h=c and c:FindFirstChildOfClass('Humanoid')
    local r=c and c:FindFirstChild('HumanoidRootPart')
    if c and c.Parent==workspace and h and r and h.Health>0 then
      return c,h,r
    end
    task.wait(0.25)
  end
  return nil
end
local function placeStrict(cf, tag)
  for attempt=1,2 do
    local c, _h, r=freshCharacter()
    if not c then
      table.insert(out, tag..' place ok=false delta=nil reason=no character after LoadCharacter')
      return false
    end
    r.CFrame=cf
    task.wait(0.25)
    local c2=p.Character
    local r2=c2 and c2:FindFirstChild('HumanoidRootPart')
    local delta=r2 and (r2.Position-cf.Position).Magnitude or -1
    table.insert(out, string.format('%s place ok=%s delta=%.2f attempt=%d', tag, tostring(delta>=0 and delta<1), delta, attempt))
    if r2 and delta<1 then return true end
    if r2 then
      c2:PivotTo(cf)
      task.wait(0.25)
      local r3=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
      local d3=r3 and (r3.Position-cf.Position).Magnitude or -1
      table.insert(out, string.format('%s pivot ok=%s delta=%.2f', tag, tostring(d3>=0 and d3<1), d3))
      if r3 and d3<1 then return true end
    end
  end
  local c=p.Character
  local h=c and c:FindFirstChildOfClass('Humanoid')
  local r=c and c:FindFirstChild('HumanoidRootPart')
  table.insert(out, string.format('%s PLACEMENT FAILED character=%s humanoid=%s root=%s anchored=%s target=%s',
    tag, tostring(c), tostring(h), tostring(r), tostring(r and r.Anchored),
    string.format('%.1f,%.1f,%.1f', cf.Position.X, cf.Position.Y, cf.Position.Z)))
  return false
end
local function nearestTimber()
  local best,bd=nil,1e9
  for _,m in ipairs(workspace:GetDescendants()) do
    if m:IsA('Model') and m:GetAttribute('Cavern') and not m:GetAttribute('Spent') and m:GetAttribute('SeamTier')=='timber' then
      local r=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
      local d=r and (m:GetPivot().Position-r.Position).Magnitude or 1e9
      if d<bd then best,bd=m,d end
    end
  end
  return best
end
local function mineOne()
  local seam=nearestTimber()
  if not seam then table.insert(out,'no unspent timber seam'); return false end
  local sp=seam:GetPivot().Position
  if not placeStrict(CFrame.new(sp.X-5, sp.Y+2.5, sp.Z), 'seam '..seam.Name) then return false end
  for i=1,8 do
    local c=p.Character
    local r=c and c:FindFirstChild('HumanoidRootPart')
    if not r then table.insert(out,'no root mid swing'); return false end
    local aim=((seam:GetPivot().Position+Vector3.new(0,0.5,0))-r.Position).Unit
    r.CFrame=CFrame.lookAt(r.Position, r.Position+aim)
    local ok=M.strike(p,aim)
    task.wait(0.6)
    table.insert(out,string.format('swing %d ok=%s %s cores=%d', i, tostring(ok), W.summary(p), #Mining.cores(p)))
    if seam:GetAttribute('Spent') then line('mined '..seam.Name); return true end
  end
  line('seam not broken '..seam.Name)
  return false
end
line('start')
out[#out]=out[#out]
if not mineOne() then table.insert(out,'STOP at first seam'); return table.concat(out,'\n') end
if not mineOne() then table.insert(out,'STOP at second seam'); return table.concat(out,'\n') end
local benchY=4
local down=workspace:Raycast(Vector3.new(4148,30,764),Vector3.new(0,-40,0))
if down then benchY=down.Position.Y end
if not placeStrict(CFrame.new(4148,benchY+4,770),'bench') then table.insert(out,'STOP at bench'); return table.concat(out,'\n') end
local control=game:GetService('ServerStorage'):FindFirstChild('CuttingControl')
for i=1,3 do
  local res=tostring(control:Invoke('Cut', p))
  task.wait(0.5)
  table.insert(out,'cut '..i..' -> '..res)
  line('after cut '..i)
  local g=girl('mica')
  if g and g.revealed then table.insert(out,'REVEALED mica at cut '..i); break end
end
line('end')
return table.concat(out,'\n')
