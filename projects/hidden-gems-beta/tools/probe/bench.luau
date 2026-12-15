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
local W=require(SS.Wallet); local M=require(SS.PhysicalMining); local Cards=require(SS.GirlCards)
local out={}
local function profile() local ok,r=pcall(function() return require(SS.Save).profile(p) end); return ok and r or nil end
local function girl(id)
  local s=Cards.state(p)
  for _,g in ipairs(s.girls or {}) do if g.id==id then return g end end
  return nil
end
local function line(tag)
  local pr=profile()
  local g=girl('mica')
  local met=0
  for _,x in ipairs(Cards.state(p).girls or {}) do if x.met then met+=1 end end
  table.insert(out, string.format('%s %s cores=%d met=%d mica bond=%s revealed=%s', tag, W.summary(p),
    pr and pr.cores and #pr.cores or 0, met, g and tostring(g.bond) or '?', g and tostring(g.revealed) or '?'))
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
for round=1,6 do
  local pr=profile()
  if pr and pr.cores and #pr.cores>=4 then break end
  local seam=nearestTimber()
  if not seam then table.insert(out,'no timber seam left'); break end
  local sp=seam:GetPivot().Position
  place(CFrame.new(sp.X-5, sp.Y+2.5, sp.Z))
  for i=1,8 do
    local c=p.Character; local hr=c and c:FindFirstChild('HumanoidRootPart')
    if not hr then break end
    local aim=((seam:GetPivot().Position+Vector3.new(0,0.5,0))-hr.Position).Unit
    hr.CFrame=CFrame.lookAt(hr.Position, hr.Position+aim)
    M.strike(p,aim)
    task.wait(0.55)
    local pr2=profile()
    if pr2 and pr2.cores and #pr2.cores>=4 then break end
    if seam:GetAttribute('Spent') then break end
  end
  line('mined '..seam.Name)
end
-- walk to the bench and cut through the same control the bench prompt uses
local benchY=4
local down=workspace:Raycast(Vector3.new(4148,30,764),Vector3.new(0,-40,0))
if down then benchY=down.Position.Y end
local okBench=place(CFrame.new(4148, benchY+4, 770))
line('at bench place='..tostring(okBench)..' y='..string.format('%.0f',benchY))
local control=game:GetService('ServerStorage'):FindFirstChild('CuttingControl')
if not control then table.insert(out,'no CuttingControl'); return table.concat(out,'\n') end
for i=1,6 do
  local pr=profile()
  if not pr or not pr.cores or #pr.cores==0 then table.insert(out,'no cores left'); break end
  local res=control:Invoke('Cut', p)
  task.wait(0.4)
  line('cut '..i..' -> '..tostring(res))
  local g=girl('mica')
  if g and g.revealed then table.insert(out,'REVEALED mica at cut '..i); break end
end
line('end')
return table.concat(out,'\n')
