-- Unit tests for the shared wallet math. Run: ../../.tools/luau tests/wallet.spec.luau
-- No Roblox globals: WalletLogic is pure, so this runs outside Studio.

local Wallet = require("../src/shared/WalletLogic")

local passed, failed = 0, 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		passed += 1
		print(string.format("ok   %s", name))
	else
		failed += 1
		print(string.format("FAIL %s %s", name, detail or ""))
	end
end

-- 1. blank wallet
local w = Wallet.blank()
check("blank is three zeroes", w.shards == 0 and w.glimmer == 0 and w.lumen == 0)

-- 2. add
local ok, bal = Wallet.add(w, "shards", 12)
check("add 12 shards", ok and bal == 12, "got " .. tostring(bal))
ok, bal = Wallet.add(w, "glimmer", 3)
check("add 3 glimmer", ok and bal == 3)
ok, bal = Wallet.add(w, "lumen", 5)
check("add 5 lumen", ok and bal == 5)
ok, bal = Wallet.add(w, "shards", 0)
check("add 0 is refused", ok == false and bal == 12)
ok, bal = Wallet.add(w, "shards", -4)
check("add negative is refused", ok == false and bal == 12)
ok, bal = Wallet.add(w, "gold", 4)
check("unknown currency is refused", ok == false)

-- 3. spend
ok, bal = Wallet.spend(w, "shards", 7)
check("spend 7 of 12", ok and bal == 5, "got " .. tostring(bal))
ok, bal = Wallet.spend(w, "shards", 100)
check("spend more than held is refused", ok == false and bal == 5)
ok, bal = Wallet.spend(w, "shards", 0)
check("spend 0 is refused", ok == false)

-- 4. no negative, ever
for _, kind in ipairs(Wallet.KINDS) do
	for _, amount in ipairs({ 1, 999, 100000 }) do
		local okSpend = Wallet.spend(w, kind, amount)
		if okSpend then
			check("balance never negative after spend " .. kind, (w[kind] or 0) >= 0)
		end
	end
	check("balance floor " .. kind, (w[kind] or 0) >= 0)
end

-- 5. normalise repairs junk
local junk = Wallet.normalise({ shards = -9, glimmer = 2.7, lumen = "x" })
check("normalise drops negatives and junk", junk.shards == 0 and junk.glimmer == 2 and junk.lumen == 0)

-- 6. save round trip
local before = { shards = 38, glimmer = 3, lumen = 5 }
local after = Wallet.roundTrip(before)
check("round trip keeps every number",
	after.shards == 38 and after.glimmer == 3 and after.lumen == 5,
	string.format("%d/%d/%d", after.shards, after.glimmer, after.lumen))
local zero = Wallet.roundTrip({})
check("round trip of empty wallet is zeroes", zero.shards == 0 and zero.glimmer == 0 and zero.lumen == 0)

-- 7. HUD rule: only held currencies are shown
local held = Wallet.held({ shards = 0, glimmer = 3, lumen = 0 })
check("only glimmer shows", #held == 1 and held[1].kind == "glimmer", "got " .. #held)
local two = Wallet.held({ shards = 10, glimmer = 3, lumen = 0 })
check("two currencies show", #two == 2)

print(string.format("wallet spec: %d passed, %d failed", passed, failed))
if failed > 0 then
	error("wallet spec failed")
end
