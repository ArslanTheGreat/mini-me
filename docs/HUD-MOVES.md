# HUD MOVES - read-only check at earlier saves

Read only. No HUD edits, no game code. Checked 2026-12-15 09:25 UTC.

**Limit:** the restored v650 scripts are not in this repo. `FieldBag` is absent, and the tracked `HudButtons`, `BagClient` and `QualityClient` are the 13 December copies; the bridge is down, so the live place cannot be read. The lines below come from the repo copies. Re-check `FieldBag` against v650 when the bridge returns.

## 1. Cards in the bag
- `BagClient.luau:222-227`: the bag panel has a `CARDS` slot (`slot(panel, 44, "CARDS", ...)`) that calls `_G.HG_openCards`.
- `GirlCardsClient.luau:523-532`: exposes `_G.HG_openCards = togglePage` and notes the play-view CARDS button is gone.
- No CARDS button on the play view: `HudLayout.luau:63` lists only `BAG, GEMS, PARTY, MAP, SHOP, SET`; `HudClient.luau:184-185` wires pops for that same list; `HudButtons.luau:351-359` binds only `GEMS`, `SHOP` and disables `PARTY`, `MAP`.
- `FieldBag`: not present in this repo; not checked.
Verdict: **done in the repo copy** (`BagClient.luau:222`); the v650 `FieldBag` check is blocked.

## 2. Quality in settings
- `QualityClient.luau:101-140`: builds `HG_Settings` with title `SETTINGS`, label `QUALITY` and value button `HIGH`; a tap calls `setLow` and flips to `LOW`.
- `QualityClient.luau:150-156`: the bottom-row `SET` button calls `openSettings`.
- No quality button outside: `HudLayout.luau:63`, `HudClient.luau:184-185` and `HudButtons.luau:351-359` have no `QUALITY`; `QualityClient.luau:60` says no QUALITY button on the game view.
Verdict: **done in the repo copy** (`QualityClient.luau:114`), same v650 caveat.

## 3. Bottom-left corner
- `MineLifeClient.luau:26-31`: health bar (`MineLifeHud`, x 16, y 1,-92).
- `UltimateBar.luau:20-29`: `HG_Ultimate` charge bar (`FINAL n%`) at x 12, y 1,-96, on top of the health bar.
- `GirlCardsClient.luau:400-411`: reveal caption (`cinemaName`, `cinemaLine`) at the bottom-left edge during a card reveal only.
- `RushHud.luau:40,78`: notice lines at left, y 302 and 350, above the bottom corner.
Verdict: **not done** - `UltimateBar.luau:29` puts an ultimate bar in the health corner.

## 4. Verdicts and smallest change
- **Cards in bag: done** - `BagClient.luau:222-227`; `HudLayout.luau:63` has no CARDS. If `FieldBag` in v650 differs, Boofy's file wins; ours needs no change.
- **Quality in settings: done** - `QualityClient.luau:114-140` and `:150-156`; no QUALITY in `HudLayout.luau:63`.
- **Bottom-left health only: not done** - `UltimateBar.luau:29` overlaps `MineLifeClient.luau:28`. Smallest change: move `HG_UltBar` out of the bottom-left (for example above the health bar) at `UltimateBar.luau:29`; that script is ours, not Boofy's. Also move or hide the reveal caption at `GirlCardsClient.luau:400-411` if health-only includes reveal moments; that script is ours too.
