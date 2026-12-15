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
local W=require(SS.Wallet); local M=require(SS.PhysicalMining); local C=require(SS.CuttingHouse); local Cards=require(SS.GirlCards)
local out={}
local function profile() local ok,r=pcall(function() return require(SS.Save).profile(p) end); return ok and r or nil end
local function bondText()
  local s=Cards.state(p)
  local bits={}
  if type(s.bond)=='table' then
    for id,v in pairs(s.bond) do
      if s.met and s.met[id] and #bits<5 then table.insert(bits, id..'='..tostring(v)) end
    end
  end
  table.sort(bits)
  return #bits>0 and table.concat(bits,',') or 'none'
end
local function metCount()
  local s=Cards.state(p); local n=0
  if type(s.met)=='table' then for _,v in pairs(s.met) do if v then n+=1 end end end
  return n
end
local function place(cf)
  for i=1,10 do
    local c=p.Character
    if c and c.Parent==workspace then
      c:PivotTo(cf)
      local hr=c:FindFirstChild('HumanoidRootPart')
      if hr then hr.AssemblyLinearVelocity=Vector3.zero end
      local h=c:FindFirstChildOfClass('Humanoid')
      if h then h:ChangeState(Enum.HumanoidStateType.Running) end
      task.wait(0.25)
      local c2=p.Character
      local hr2=c2 and c2:FindFirstChild('HumanoidRootPart')
      if c2==c and hr2 and (hr2.Position-cf.Position).Magnitude<5 then return true end
    end
    task.wait(0.25)
  end
  return false
end
local function state(tag)
  local pr=profile()
  table.insert(out, string.format('%s %s cores=%d met=%d bond=%s', tag, W.summary(p), pr and pr.cores and #pr.cores or 0, metCount(), bondText()))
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
state('start')
for round=1,5 do
  local seam=nearestTimber()
  if not seam then table.insert(out,'no timber seam left'); break end
  local sp=seam:GetPivot().Position
  local ok=place(CFrame.new(sp.X-5, sp.Y+2.5, sp.Z))
  local hr0=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
  table.insert(out, string.format('round %d seam %s place=%s at=%s', round, seam.Name, tostring(ok), hr0 and string.format('%.1f,%.1f,%.1f',hr0.Position.X,hr0.Position.Y,hr0.Position.Z) or 'nil'))
  for i=1,8 do
    local c=p.Character; local hr=c and c:FindFirstChild('HumanoidRootPart')
    if not hr then table.insert(out,'no character mid swing'); break end
    local aim=((seam:GetPivot().Position+Vector3.new(0,0.5,0))-hr.Position).Unit
    hr.CFrame=CFrame.lookAt(hr.Position, hr.Position+aim)
    local hit=M.strike(p,aim)
    task.wait(0.5)
    local pr=profile()
    table.insert(out, string.format('swing %d ok=%s %s cores=%d y=%.1f dist=%.1f', i, tostring(hit), W.summary(p), pr and pr.cores and #pr.cores or 0, hr.Position.Y, (hr.Position-seam:GetPivot().Position).Magnitude))
    if W.balance(p,'shards')>=10 then break end
  end
  state('after round '..round)
  if W.balance(p,'shards')>=10 then break end
end
local pr=profile()
if pr and pr.cores and #pr.cores>0 then
  local ok,line=C.cut(p)
  table.insert(out,'cut ok='..tostring(ok)..' line='..tostring(line))
else
  table.insert(out,'cut skipped: no cores')
end
state('after cut')
local spot=nil
for _,f in ipairs(Cards.finds()) do if f.id=='sable' then spot=f; break end end
if spot then
  place(CFrame.new(spot.pos+Vector3.new(0,4,0)))
  for i=1,10 do
    task.wait(0.5)
    local hr=p.Character and p.Character:FindFirstChild('HumanoidRootPart')
    table.insert(out, string.format('plinth t=%.1f pos=%s dist=%.1f met=%d bond=%s %s', i*0.5,
      hr and string.format('%.1f,%.1f,%.1f',hr.Position.X,hr.Position.Y,hr.Position.Z) or 'nil',
      hr and (hr.Position-spot.pos).Magnitude or -1, metCount(), bondText(), W.summary(p)))
  end
end
state('end')
return table.concat(out,'\n')
