
local p=game:GetService('Players'):GetPlayers()[1]
local Cards=require(game:GetService('ServerScriptService').BetaServer.GirlCards)
local out={}
local s=Cards.state(p)
table.insert(out,'state keys: '..table.concat((function() local k={}; for key in pairs(s) do table.insert(k,key) end; table.sort(k); return k end)(),','))
local list=s.girls or {}
local met=0
local bits={}
for _,g in ipairs(list) do
  if g.met then
    met+=1
    local b=g.bond
    if type(b)=='table' then b=b.shards or b.value or b.points or '?' end
    table.insert(bits, string.format('%s(%s)=%s', g.id, g.name, tostring(b)))
  end
end
table.insert(out,'met '..met..' of '..#list)
table.insert(out,'met girls: '..(#bits>0 and table.concat(bits,'; ') or 'none'))
return table.concat(out,'\n')
