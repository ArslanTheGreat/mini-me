#!/usr/bin/env python3
"""Play-mode proofs for the BETA HUD pass, one stage at a time.

Every stage uses a real input (a mouse click or a key press) and then reads the result.
Run stages after Play is up:

    python3 tools/beta_play_proof.py prep count
    python3 tools/beta_play_proof.py equip
    python3 tools/beta_play_proof.py shop
    python3 tools/beta_play_proof.py guide
    python3 tools/beta_play_proof.py cut take
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

from playtest.mcp_http_bridge import call as raw_call, result_text  # noqa: E402

SID = os.environ.get("ROBLOX_MCP_STUDIO_ID") or "ad08a4a4-b86f-4ad8-9203-de108bdc0a36"
URL = os.environ["ROBLOX_MCP_BRIDGE_URL"]
TOKEN = os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]


def text(tool: str, timeout: float = 90.0, **arguments) -> str:
    arguments.setdefault("studio_id", SID)
    return result_text(raw_call(URL, TOKEN, timeout, tool, **arguments))


def luau(code: str, datamodel: str = "Client", timeout: float = 90.0) -> str:
    return text("execute_luau", timeout, code=code, datamodel_type=datamodel)


def console() -> str:
    return text("get_console_output", 60)


def new_lines(mark: int) -> str:
    out = console().splitlines()
    return "\n".join(out[mark:]) if mark < len(out) else ""


def lines_now() -> int:
    return len(console().splitlines())


def click(x: float, y: float) -> str:
    return text(
        "user_mouse_input",
        60,
        actions=[
            {"action": "moveTo", "x": int(x), "y": int(y)},
            {"action": "mouseButtonClick", "mouse_button": "left"},
        ],
        datamodel_type="Client",
    )


def key(code: str) -> str:
    return text(
        "user_keyboard_input",
        60,
        actions=[{"action": "keyPress", "key_code": code}],
        datamodel_type="Client",
    )


def centre(path: str) -> tuple[int, int] | None:
    code = f'''local players = game:GetService("Players")
local gui = players.LocalPlayer.PlayerGui
local found = {path}
if not found then return "MISSING" end
if not found.Visible then return "HIDDEN" end
local p = found.AbsolutePosition
local s = found.AbsoluteSize
return string.format("%d %d", p.X + s.X / 2, p.Y + s.Y / 2)
'''
    answer = luau(code)
    parts = answer.split()
    if len(parts) != 2 or not parts[0].lstrip("-").isdigit():
        print(f"  centre {path}: {answer}")
        return None
    return int(parts[0]), int(parts[1])


def click_path(path: str, pause: float = 0.7) -> bool:
    spot = centre(path)
    if not spot:
        return False
    print(f"  click {path} at {spot[0]},{spot[1]}")
    click(*spot)
    time.sleep(pause)
    return True


def stage_prep() -> None:
    answer = luau(
        """
local players = game:GetService("Players")
local gui = players.LocalPlayer:WaitForChild("PlayerGui")
local start = gui:FindFirstChild("HiddenGemsStart")
if not start then return "no start screen" end
local button = start:FindFirstChild("Play", true)
if not button then return "no play button" end
if not button.Visible then return "start screen hidden" end
local p = button.AbsolutePosition
local s = button.AbsoluteSize
return string.format("%d %d", p.X + s.X / 2, p.Y + s.Y / 2)
"""
    )
    parts = answer.split()
    if len(parts) == 2 and parts[0].lstrip("-").isdigit():
        print("  click the start screen Play button at", answer)
        click(int(parts[0]), int(parts[1]))
        time.sleep(1.5)
    else:
        print("  prep:", answer)


def stage_count() -> None:
    print(
        luau(
            """
local players = game:GetService("Players")
local gui = players.LocalPlayer.PlayerGui
local snipe = gui:FindFirstChild("SnipeHud")
if not snipe then return "no SnipeHud" end
local row = snipe:FindFirstChild("BottomRow") or snipe
local out = {}
for _, child in ipairs(row:GetChildren()) do
	if child:IsA("TextButton") then
		local label = child:FindFirstChild("Label")
		local text = if label and label:IsA("TextLabel") then label.Text else child.Text
		table.insert(out, string.format("%s|%s|x=%d|y=%d|vis=%s|bg=%.2f", child.Name, text,
			child.AbsolutePosition.X, child.AbsolutePosition.Y, tostring(child.Visible),
			child.BackgroundTransparency))
	end
end
table.sort(out)
return string.format("%s holds %d buttons\\n%s", row:GetFullName(), #out, table.concat(out, "\\n"))
"""
        )
    )


def visible(path: str) -> bool:
    answer = luau(f'local gui = game:GetService("Players").LocalPlayer.PlayerGui\nlocal f = {path}\nreturn tostring(f ~= nil and f.Visible)')
    return answer.strip() == "true"


def stage_equip() -> None:
    if not visible('gui:FindFirstChild("HG_Bag", true)'):
        click_path('gui:FindFirstChild("SnipeHud", true):FindFirstChild("BAG", true)')
    if not visible('gui:FindFirstChild("HG_TOOLS", true)'):
        click_path('gui:FindFirstChild("HG_Bag", true):FindFirstChild("TOOLS", true)')
    print(
        luau(
            """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local panel = gui:FindFirstChild("HG_TOOLS", true)
if not panel then return "no HG_TOOLS" end
local body = panel:FindFirstChild("Body")
local out = {}
for _, child in ipairs(body:GetChildren()) do
	if child:IsA("TextButton") then
		local labels = {}
		for _, sub in ipairs(child:GetChildren()) do
			if sub:IsA("TextLabel") then table.insert(labels, sub.Text) end
		end
		table.insert(out, string.format("%s note=%s", child.Name, table.concat(labels, " / ")))
	end
end
return string.format("tools panel vis=%s rows=%d %s", tostring(panel.Visible), #out, table.concat(out, " | "))
"""
        )
    )
    mark = lines_now()
    spot = luau(
        """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local panel = gui:FindFirstChild("HG_TOOLS", true)
if not panel or not panel.Visible then return "PANEL HIDDEN" end
local body = panel and panel:FindFirstChild("Body")
local want = nil
for _, child in ipairs(body and body:GetChildren() or {}) do
	if child:IsA("TextButton") and string.find(child.Name, "sack") then
		want = child
	end
end
if not want then return "MISSING sack row" end
local p = want.AbsolutePosition
local s = want.AbsoluteSize
return string.format("%d %d", p.X + s.X / 2, p.Y + s.Y / 2)
"""
    )
    parts = spot.split()
    if len(parts) == 2 and parts[0].lstrip("-").isdigit():
        print(f"  click the sack row at {spot}")
        click(int(parts[0]), int(parts[1]))
        time.sleep(1.0)
    else:
        print("  sack row:", spot)
    print(
        luau(
            """
local char = game:GetService("Players").LocalPlayer.Character
if not char then return "no character" end
local out = {}
for _, child in ipairs(char:GetChildren()) do
	if child:IsA("Tool") then table.insert(out, child.Name) end
end
return "in hand: " .. (#out > 0 and table.concat(out, ", ") or "nothing")
"""
        )
    )
    print("  console:", new_lines(mark)[-900:])


def stage_shop() -> None:
    print(
        "  hook:",
        luau(
            'local c = game:GetService("ServerStorage"):FindFirstChild("CuttingControl") '
            'if not c then return "no hook" end return tostring(c:Invoke("GiveShards", nil, 120))',
            "Server",
        ),
    )
    click_path('gui:FindFirstChild("SnipeHud", true):FindFirstChild("SHOP", true)')
    mark = lines_now()
    print(
        luau(
            """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local panel = gui:FindFirstChild("HG_SHOP", true)
if not panel then return "no HG_SHOP" end
local body = panel:FindFirstChild("Body")
local out = {}
for _, child in ipairs(body:GetChildren()) do
	if child:IsA("TextButton") then
		local labels = {}
		for _, sub in ipairs(child:GetChildren()) do
			if sub:IsA("TextLabel") then table.insert(labels, sub.Text) end
		end
		table.insert(out, child.Name .. ": " .. table.concat(labels, " / "))
	end
end
local attr = game:GetService("Players").LocalPlayer:GetAttribute("BETA_Shards")
return string.format("vis=%s attr=%s\\n%s", tostring(panel.Visible), tostring(attr), table.concat(out, "\\n"))
"""
        )
    )
    spot = luau(
        """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local panel = gui:FindFirstChild("HG_SHOP", true)
local body = panel and panel:FindFirstChild("Body")
for _, child in ipairs(body and body:GetChildren() or {}) do
	if child:IsA("TextButton") and string.find(child.Name, "Pickaxe tier up") then
		local p = child.AbsolutePosition
		local s = child.AbsoluteSize
		return string.format("%d %d", p.X + s.X / 2, p.Y + s.Y / 2)
	end
end
return "MISSING buy row"
"""
    )
    parts = spot.split()
    if len(parts) == 2 and parts[0].lstrip("-").isdigit():
        print(f"  click the pickaxe tier row at {spot}")
        click(int(parts[0]), int(parts[1]))
        time.sleep(1.2)
    else:
        print("  buy row:", spot)
    print(
        luau(
            """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local panel = gui:FindFirstChild("HG_SHOP", true)
local body = panel and panel:FindFirstChild("Body")
local out = {}
for _, child in ipairs(body and body:GetChildren() or {}) do
	if child:IsA("TextButton") then
		local labels = {}
		for _, sub in ipairs(child:GetChildren()) do
			if sub:IsA("TextLabel") then table.insert(labels, sub.Text) end
		end
		table.insert(out, child.Name .. ": " .. table.concat(labels, " / "))
	end
end
local player = game:GetService("Players").LocalPlayer
return string.format("panel vis=%s attr=%s pick=%s\\n%s", tostring(panel and panel.Visible),
	tostring(player:GetAttribute("BETA_Shards")), tostring(player:GetAttribute("BETA_Pick")),
	table.concat(out, "\\n"))
"""
        )
    )
    print("  console:", new_lines(mark)[-900:])


def stage_guide() -> None:
    mark = lines_now()
    click_path('gui:FindFirstChild("GuideHud", true):FindFirstChild("GuideButton", true)')
    print(
        luau(
            """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local hud = gui:FindFirstChild("GuideHud")
local panel = hud and hud:FindFirstChild("FieldGuide")
local lines = 0
local holder = panel and panel:FindFirstChild("Lines")
for _ in ipairs(holder and holder:GetChildren() or {}) do lines += 1 end
return string.format("open=%s attr=%s lines=%d", tostring(panel and panel.Visible),
	tostring(hud and hud:GetAttribute("FieldGuide")), lines)
"""
        )
    )
    click_path('gui:FindFirstChild("GuideHud", true):FindFirstChild("FieldGuide", true):FindFirstChild("Close", true)')
    print(
        luau(
            """
local gui = game:GetService("Players").LocalPlayer.PlayerGui
local hud = gui:FindFirstChild("GuideHud")
local panel = hud and hud:FindFirstChild("FieldGuide")
return string.format("after close: open=%s attr=%s", tostring(panel and panel.Visible),
	tostring(hud and hud:GetAttribute("FieldGuide")))
"""
        )
    )
    print("  console:", new_lines(mark)[-700:])


def loose_core() -> str:
    return luau(
        'local c = game:GetService("ServerStorage"):FindFirstChild("CuttingControl") '
        'if not c then return "no hook" end return tostring(c:Invoke("LooseCore", nil, "timber"))',
        "Server",
    )


def stage_cut() -> None:
    print("  hook:", loose_core())
    time.sleep(1.2)
    print(
        luau(
            """
local players = game:GetService("Players")
local char = players.LocalPlayer.Character
local root = char and char:FindFirstChild("HumanoidRootPart")
local cavern = workspace:FindFirstChild("VillageCavern")
local core = cavern and cavern:FindFirstChild("GemCore")
if not core then return "no GemCore in the world" end
local d = root and (root.Position - core.Position).Magnitude or -1
local names = {}
for _, child in ipairs(core:GetChildren()) do
	if child:IsA("ProximityPrompt") then
		table.insert(names, string.format("%s[%s/%s enabled=%s]", child.Name, child.ActionText,
			child.KeyboardKeyCode.Name, tostring(child.Enabled)))
	end
end
return string.format("core at %.0f,%.0f,%.0f distance %.1f prompts %s", core.Position.X, core.Position.Y,
	core.Position.Z, d, table.concat(names, " "))
"""
        )
    )
    mark = lines_now()
    # the cut prompt holds for 0.35 s, so press and hold, then let go
    print(
        "  hold E:",
        text(
            "user_keyboard_input",
            60,
            actions=[
                {"action": "keyDown", "key_code": "E"},
                {"action": "wait", "wait_time_ms": 800},
                {"action": "keyUp", "key_code": "E"},
            ],
            datamodel_type="Client",
        ),
    )
    time.sleep(1.5)
    print("  console:", new_lines(mark)[-800:])


def stage_take() -> None:
    print("  hook:", loose_core())
    time.sleep(1.2)
    mark = lines_now()
    key("Q")
    time.sleep(1.5)
    print("  console:", new_lines(mark)[-800:])


STAGES = {
    "prep": stage_prep,
    "count": stage_count,
    "equip": stage_equip,
    "shop": stage_shop,
    "guide": stage_guide,
    "cut": stage_cut,
    "take": stage_take,
}


def main() -> int:
    wanted = [name for name in sys.argv[1:] if name in STAGES] or ["prep"]
    for name in wanted:
        print(f"== {name}")
        STAGES[name]()
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
