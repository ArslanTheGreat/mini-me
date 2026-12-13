#!/usr/bin/env python3
"""pass 142: push the imported pickaxe and its clip, and the card, bag and bar work, into BETA.

Play must be stopped first: these land in the Edit datamodel.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"

NEW_MODULES = [
    ("ReplicatedStorage.Shared", "PickaxeClip"),
]

FILES = [
    ("shared/PickaxeClip.luau", "ReplicatedStorage.Shared.PickaxeClip"),
    ("shared/PickaxeTiers.luau", "ReplicatedStorage.Shared.PickaxeTiers"),
    ("shared/Pickaxe.luau", "ReplicatedStorage.Shared.Pickaxe"),
    ("shared/PickaxeSwing.luau", "ReplicatedStorage.Shared.PickaxeSwing"),
    ("shared/Tools.luau", "ReplicatedStorage.Shared.Tools"),
    ("server/ToolOwn.luau", "ServerScriptService.BetaServer.ToolOwn"),
    ("client/PickaxeClient.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeClient"),
    ("shared/CardArt.luau", "ReplicatedStorage.Shared.CardArt"),
    ("shared/HudLayout.luau", "ReplicatedStorage.Shared.HudLayout"),
    ("client/BagClient.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.BagClient"),
    ("client/HudButtons.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons"),
    ("client/GirlCardsClient.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.GirlCardsClient"),
    ("client/VillageSnipeHud.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.VillageSnipeHud"),
]


def ensure_module(parent_path: str, name: str) -> str:
    source = (
        f'local parent = game:GetService("{parent_path.split(".")[0]}")\n'
        + "\n".join(
            f'parent = parent:FindFirstChild("{seg}", true)' for seg in parent_path.split(".")[1:]
        )
        + f'\nif not parent then return "MISSING parent" end\n'
        f'local existing = parent:FindFirstChild("{name}")\n'
        f'if existing then return "OK exists " .. existing:GetFullName() end\n'
        f'local s = Instance.new("ModuleScript")\n'
        f's.Name = "{name}"\n'
        f's.Parent = parent\n'
        f'return "OK created " .. s:GetFullName()\n'
    )
    return beta_push.text(source, "Edit")


def main() -> int:
    names = sys.argv[1:]
    bad = 0
    for parent, name in NEW_MODULES:
        try:
            answer = ensure_module(parent, name)
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{parent}.{name}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    tried = 0
    for rel, place in FILES:
        if names and not any(name in place for name in names):
            continue
        tried += 1
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = beta_push.push(place, source, "Edit")
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pushed {tried - bad} of {tried} after the module step")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
