"""Map pass 25 round 2: Guide.buy compares raw price and wallet balance, so a non-number price or balance errors the buy handler or formats a bad line."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass25Round2(unittest.TestCase):
    def test_buy_price_and_balance_guards(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("function Guide.buy(player, floor)"):s.index("function Guide.giveStarter(player)")]
        self.assertIn('local price = if type(rawPrice) == "number" and rawPrice == rawPrice and rawPrice ~= math.huge and rawPrice ~= -math.huge and rawPrice >= 0 then math.floor(rawPrice) else 0', block)
        self.assertIn('local have = if type(rawHave) == "number" and rawHave == rawHave and rawHave ~= math.huge and rawHave ~= -math.huge and rawHave >= 0 then math.floor(rawHave) else 0', block)
        self.assertNotIn('local have = wallet.balance(player, "shards") or 0', block)
