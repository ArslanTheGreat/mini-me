#!/usr/bin/env python3
"""Drive a data-driven visual tour of a place through Studio MCP.

The mining capture proves a loop works; this tour is for looking. It starts Play, frames
the spawn and the quarry, walks to a real vein, opens the Muse gallery, walks to a travel
gate and the Wilds arch, and saves a PNG for each shot. The shot list lives in
``tours/hidden-gems.json`` so camera framing can be tuned without touching this file.

The transport is the same local stdio MCP bridge as ``studio_mcp_capture.py``. There is no
Studio on the Linux CI runner, so the unit test drives a fake server; the real run happens
on the interactive ``roblox-studio`` self-hosted runner.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

import studio_mcp_capture as base

DEFAULT_SHOTS = Path(__file__).resolve().parent / "tours" / "hidden-gems.json"
EXIT_PASS = 0
EXIT_NEEDS_REVIEW = 3
EXIT_BACKEND = 2


NEAREST_VEIN = """
local player = game.Players:GetPlayers()[1]
if not player or not player.Character then return "no-player" end
local root = player.Character:FindFirstChild("HumanoidRootPart")
if not root then return "no-root" end
local best, bestDist = nil, nil
for _, model in ipairs(workspace:GetDescendants()) do
    if model:IsA("Model") and model.Name == "CrystalVein" then
        local core = model:FindFirstChild("Core")
        if core and core:GetAttribute("VeinActive") ~= false then
            local point = model:GetPivot().Position
            local distance = (point - root.Position).Magnitude
            if not bestDist or distance < bestDist then
                best, bestDist = point, distance
            end
        end
    end
end
if not best then return "not-found" end
return string.format("target=%.2f,%.2f,%.2f", best.X, best.Y, best.Z)
"""

NEAREST_GATE = """
local player = game.Players:GetPlayers()[1]
if not player or not player.Character then return "no-player" end
local root = player.Character:FindFirstChild("HumanoidRootPart")
if not root then return "no-root" end
local best, bestDist = nil, nil
for _, model in ipairs(workspace:GetDescendants()) do
    if model:IsA("Model") and model:GetAttribute("GateRole") == "AtlasTravel" then
        local pad = model:FindFirstChild("TravelPad")
        local point = pad and pad.Position or model:GetPivot().Position
        local distance = (point - root.Position).Magnitude
        if not bestDist or distance < bestDist then
            best, bestDist = point, distance
        end
    end
end
if not best then return "not-found" end
return string.format("target=%.2f,%.2f,%.2f", best.X, best.Y, best.Z)
"""

WILDS_GATE = """
local arch = workspace:FindFirstChild("WildsGate", true)
if not arch then return "not-found" end
local point = arch:GetPivot().Position
return string.format("target=%.2f,%.2f,%.2f", point.X, point.Y, point.Z)
"""

DAY_PHASE = """
local lighting = game:GetService("Lighting")
local phase = lighting:GetAttribute("DayPhase")
return string.format("phase=%s clock=%.2f", tostring(phase), lighting.ClockTime)
"""

RESET_VIEW = """
local camera = workspace.CurrentCamera
if not camera then return "no-camera" end
camera.CameraType = Enum.CameraType.Custom
return "camera=custom"
"""

GALLERY_BUTTON = """
local player = game.Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui"):FindFirstChild("HiddenGemsHUD")
local button = gui and gui:FindFirstChild("MuseGalleryButton")
if not button then return "not-found" end
return string.format(
    "button=%d,%d,%d,%d",
    button.AbsolutePosition.X,
    button.AbsolutePosition.Y,
    button.AbsoluteSize.X,
    button.AbsoluteSize.Y
)
"""

GALLERY_STATE = """
local player = game.Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui"):FindFirstChild("HiddenGemsHUD")
local modal = gui and gui:FindFirstChild("MuseGallery")
return string.format("visible=%s", tostring(modal ~= nil and modal.Visible == true))
"""

GALLERY_CLOSE = """
local player = game.Players.LocalPlayer
local gui = player.PlayerGui:FindFirstChild("HiddenGemsHUD")
local modal = gui and gui:FindFirstChild("MuseGallery")
if not modal then return "not-found" end
for _, child in ipairs(modal:GetChildren()) do
    if child:IsA("TextButton") and child.Visible and child.Text == "X" then
        return string.format(
            "button=%d,%d,%d,%d",
            child.AbsolutePosition.X,
            child.AbsolutePosition.Y,
            child.AbsoluteSize.X,
            child.AbsoluteSize.Y
        )
    end
end
return "not-found"
"""


def parse_point(text: str) -> tuple[float, float, float] | None:
    match = re.search(
        r"target=(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)", text
    )
    if not match:
        return None
    return tuple(float(value) for value in match.groups())  # type: ignore[return-value]


def parse_button(text: str) -> tuple[int, int, int, int] | None:
    match = re.search(r"button=(\d+),(\d+),(\d+),(\d+)", text)
    if not match:
        return None
    return tuple(int(value) for value in match.groups())  # type: ignore[return-value]


def shifted(point: tuple[float, float, float], offset: list[float]) -> tuple[float, float, float]:
    return (
        point[0] + float(offset[0]),
        point[1] + float(offset[1]),
        point[2] + float(offset[2]),
    )


def load_shots(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    shots = payload.get("shots") if isinstance(payload, dict) else None
    if not isinstance(shots, list) or not shots:
        raise ValueError(f"{path} has no non-empty 'shots' list")
    return [shot for shot in shots if isinstance(shot, dict)]


def set_view(
    client: base.StdioMCPClient,
    studio_id: str,
    offset: list[float],
    look: list[float] | None = None,
    look_at: tuple[float, float, float] | None = None,
) -> str:
    """Frame the player with a Scriptable camera; either a relative look or a world point."""
    if look_at is not None:
        target = f"Vector3.new({look_at[0]}, {look_at[1]}, {look_at[2]})"
    else:
        pointer = look or [0, 2, -6]
        target = (
            f"root.Position + Vector3.new({float(pointer[0])}, "
            f"{float(pointer[1])}, {float(pointer[2])})"
        )
    code = f"""
local camera = workspace.CurrentCamera
local character = game.Players.LocalPlayer.Character
local root = character and character:FindFirstChild("HumanoidRootPart")
if not camera or not root then return "no-camera" end
camera.CameraType = Enum.CameraType.Scriptable
camera.CFrame = CFrame.lookAt(
    root.Position + Vector3.new({float(offset[0])}, {float(offset[1])}, {float(offset[2])}),
    {target}
)
return "camera=ok"
"""
    return base.client_luau(code, studio_id, client)


def reset_view(client: base.StdioMCPClient, studio_id: str) -> None:
    try:
        base.client_luau(RESET_VIEW, studio_id, client)
    except base.MCPError:
        pass


def wait_for_near(
    client: base.StdioMCPClient,
    studio_id: str,
    point: tuple[float, float, float],
    seconds: float = 25.0,
) -> tuple[bool, str]:
    code = f"""
local character = game.Players.LocalPlayer.Character
local root = character and character:FindFirstChild("HumanoidRootPart")
if not root then return "no-root" end
return string.format("dist=%.2f", (root.Position - Vector3.new({point[0]}, {point[1]}, {point[2]})).Magnitude)
"""
    deadline = time.monotonic() + seconds
    last = ""
    while time.monotonic() < deadline:
        try:
            last = base.client_luau(code, studio_id, client)
        except base.MCPError as exc:
            last = str(exc)
        match = re.search(r"dist=(\d+(?:\.\d+)?)", last)
        if match and float(match.group(1)) <= 9.0:
            return True, last
        time.sleep(0.7)
    return False, last


def resolve_target(
    kind: str, client: base.StdioMCPClient, studio_id: str
) -> tuple[float, float, float]:
    queries = {
        "nearest_vein": NEAREST_VEIN,
        "nearest_gate": NEAREST_GATE,
        "wilds_gate": WILDS_GATE,
    }
    code = queries.get(kind)
    if code is None:
        raise base.MCPError(f"unknown tour navigation {kind!r}")
    result = base.server_luau(code, studio_id, client)
    point = parse_point(result)
    if point is None:
        raise base.MCPError(f"{kind} did not resolve a position: {result}")
    return point


def button_rect(
    kind: str,
    client: base.StdioMCPClient,
    studio_id: str,
    attempts: int = 8,
) -> tuple[int, int, int, int] | None:
    code = GALLERY_BUTTON if kind == "open" else GALLERY_CLOSE
    last = ""
    for _ in range(attempts):
        try:
            last = base.client_luau(code, studio_id, client)
        except base.MCPError as exc:
            last = str(exc)
        rect = parse_button(last)
        if rect:
            return rect
        time.sleep(0.7)
    return None


def gallery_visible(client: base.StdioMCPClient, studio_id: str) -> bool | None:
    """Return the modal state, or None when the query itself failed."""
    for _ in range(3):
        try:
            result = base.client_luau(GALLERY_STATE, studio_id, client)
        except base.MCPError:
            time.sleep(0.3)
            continue
        if "visible=true" in result:
            return True
        if "visible=false" in result:
            return False
        time.sleep(0.3)
    return None


def wait_for_gallery(
    client: base.StdioMCPClient, studio_id: str, visible: bool, seconds: float = 4.0
) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if gallery_visible(client, studio_id) == visible:
            return True
        time.sleep(0.35)
    return False


def click_rect(
    rect: tuple[int, int, int, int],
    client: base.StdioMCPClient,
    studio_id: str,
) -> str:
    x, y, width, height = rect
    center_x = x + width // 2
    center_y = y + height // 2
    actions = [
        {"action": "move", "x": center_x, "y": center_y},
        {"action": "click", "button": "Left"},
    ]
    result = client.call_tool(
        "user_mouse_input",
        {"actions": actions, "datamodel_type": "Client", "studio_id": studio_id},
    )
    return base.result_text(result)


def run_tour(args: argparse.Namespace) -> int:
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path = out_dir / "tour-report.json"
    steps: list[dict[str, Any]] = []
    captures: list[Path] = []
    report: dict[str, Any] = {
        "ok": False,
        "backend": "roblox-studio-mcp-stdio-tour",
        "place": args.place,
        "studio_id": None,
        "shots_path": str(Path(args.shots).resolve()),
        "shots": [],
        "steps": steps,
        "captures": [],
        "console_errors": [],
        "phase": None,
        "error": None,
    }
    client = base.StdioMCPClient(
        args.mcp_cmd or os.environ.get("ROBLOX_MCP_CMD", base.DEFAULT_MCP),
        args.timeout,
    )
    capture_counter = [0]
    studio_id: str | None = None
    started = False

    def finish(code: int) -> int:
        report["captures"] = [str(path) for path in captures]
        report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        passed = sum(1 for shot in report["shots"] if shot.get("ok"))
        print(f"studio-mcp-tour: {passed}/{len(report['shots'])} shots -> {report_path}")
        if report["error"]:
            print(f"  {report['error']}", file=sys.stderr)
        return code

    try:
        shots = load_shots(Path(args.shots))
        report["shot_count"] = len(shots)
        client.start()
        client.initialize()
        tools = client.list_tools()
        for _ in range(5):
            if tools:
                break
            time.sleep(1.5)
            tools = client.list_tools()
        names = {str(tool.get("name", "")) for tool in tools}
        required = {"screen_capture", "execute_luau", "character_navigation", "user_mouse_input"}
        missing = sorted(required - names)
        if missing:
            raise base.MCPError(
                "Studio MCP did not advertise " + ", ".join(missing) + ". "
                "Is Studio open and MCP enabled?"
            )
        if args.studio_id:
            studio_id = args.studio_id
            report["studio_id"] = studio_id
        else:
            chosen = base.choose_studio(
                base.wait_for_studios(client, args.studio_wait),
                args.studio,
                args.place,
                args.allow_any_studio,
            )
            studio_id = base.studio_id_of(chosen)
            report["studio_id"] = studio_id
            report["studio_name"] = chosen.get("name")
            steps.append({"step": "select_studio", "ok": True, "studio_id": studio_id})

        started = True
        client.call_tool("start_stop_play", {"is_start": True, "studio_id": studio_id})
        report["character"] = base.wait_for_character(client, studio_id, steps)
        time.sleep(max(0.0, args.startup_wait))

        for index, shot in enumerate(shots, 1):
            shot_id = str(shot.get("id") or f"{index:02d}-shot")
            record: dict[str, Any] = {
                "id": shot_id,
                "label": str(shot.get("label") or shot_id),
                "ok": False,
                "files": [],
            }
            report["shots"].append(record)
            resolved: tuple[float, float, float] | None = None
            navigation_ok = True
            try:
                is_gallery_shot = (
                    shot.get("click") == "MuseGalleryButton" or bool(shot.get("close"))
                )
                if not is_gallery_shot:
                    gallery_state = gallery_visible(client, studio_id)
                    if gallery_state is None:
                        raise base.MCPError(
                            "could not read the Muse gallery state; refusing to guess whether later shots are blocked"
                        )
                    if gallery_state:
                        close_rect = button_rect("close", client, studio_id)
                        if close_rect is not None:
                            click_rect(close_rect, client, studio_id)
                        if not wait_for_gallery(client, studio_id, False):
                            raise base.MCPError(
                                "the Muse gallery is still open; later shots would be blocked"
                            )

                navigation = shot.get("navigate")
                if navigation:
                    resolved = resolve_target(str(navigation), client, studio_id)
                    stand = shifted(resolved, shot.get("stand_offset", [0, 0, 6]))
                    record["navigation"] = {
                        "kind": navigation,
                        "target": resolved,
                        "stand": stand,
                    }
                    reset_view(client, studio_id)
                    result = client.call_tool(
                        "character_navigation",
                        {
                            "x": stand[0],
                            "y": stand[1],
                            "z": stand[2],
                            "speed_multiplier": 2.0,
                            "datamodel_type": "Client",
                            "studio_id": studio_id,
                        },
                    )
                    record["navigation"]["result"] = base.result_text(result)
                    arrived, last = wait_for_near(
                        client, studio_id, stand, args.nav_timeout
                    )
                    record["navigation"]["arrived"] = arrived
                    record["navigation"]["distance"] = last
                    navigation_ok = arrived

                camera = shot.get("camera")
                if camera:
                    offset = camera.get("offset", [0, 6, 18])
                    if camera.get("kind") == "target":
                        if resolved is None:
                            raise base.MCPError("camera target needs a navigation target")
                        look_at = shifted(resolved, camera.get("target_offset", [0, 0, 0]))
                        result = set_view(client, studio_id, offset, look_at=look_at)
                    else:
                        result = set_view(
                            client, studio_id, offset, look=camera.get("look", [0, 2, -6])
                        )
                    if "camera=ok" not in result:
                        raise base.MCPError(f"camera did not set: {result}")
                    record["camera"] = result

                opened_gallery = False
                if shot.get("click") == "MuseGalleryButton":
                    rect = button_rect("open", client, studio_id)
                    if rect is None:
                        raise base.MCPError("the Muse gallery button was not found on the HUD")
                    record["click"] = click_rect(rect, client, studio_id)
                    if not wait_for_gallery(client, studio_id, True):
                        raise base.MCPError(
                            "the Muse gallery did not become visible after the click"
                        )
                    record["gallery_visible"] = True
                    opened_gallery = True

                time.sleep(max(0.0, float(shot.get("wait", 0.6))))
                paths = base.capture(
                    client, studio_id, out_dir, shot_id, capture_counter, steps
                )
                record["files"] = [str(path) for path in paths]
                record["ok"] = bool(paths) and navigation_ok
                if not paths:
                    record["error"] = "screen_capture returned no valid image"
                elif not navigation_ok:
                    record["error"] = "navigation timed out; the frame may not be the target"
                captures.extend(paths)

                if shot.get("close") and opened_gallery:
                    rect = button_rect("close", client, studio_id)
                    if rect is None:
                        record["close_error"] = "the Muse gallery close button was not found"
                        record["ok"] = False
                    else:
                        try:
                            record["close"] = click_rect(rect, client, studio_id)
                            if wait_for_gallery(client, studio_id, False):
                                record["gallery_closed"] = True
                            else:
                                record["close_error"] = (
                                    "the Muse gallery is still visible after the close click"
                                )
                                record["ok"] = False
                        except base.MCPError as exc:
                            record["close_error"] = str(exc)
                            record["ok"] = False
            except (base.MCPError, OSError, ValueError) as exc:
                record["error"] = str(exc)

        try:
            report["phase"] = base.client_luau(DAY_PHASE, studio_id, client)
        except base.MCPError as exc:
            steps.append({"step": "phase", "ok": False, "error": str(exc)})

        try:
            console = client.call_tool("get_console_output", {"studio_id": studio_id})
            console_text = base.result_text(console)
            report["console"] = console_text[-6000:]
            report["console_errors"] = [
                line
                for line in console_text.splitlines()
                if re.search(r"\b(error|exception|stack trace)\b", line, re.IGNORECASE)
            ]
            steps.append({"step": "console", "ok": True})
        except base.MCPError as exc:
            steps.append({"step": "console", "ok": False, "error": str(exc)})

        report["ok"] = (
            len(report["shots"]) == len(shots)
            and all(shot.get("ok") for shot in report["shots"])
            and not report["console_errors"]
        )
        if not report["ok"] and not report["error"]:
            failed = [shot["id"] for shot in report["shots"] if not shot.get("ok")]
            if failed:
                report["error"] = "shots failed or were incomplete: " + ", ".join(failed)
                first_error = next(
                    (
                        str(shot.get("error"))
                        for shot in report["shots"]
                        if shot.get("error")
                    ),
                    "",
                )
                if first_error:
                    report["error"] += f" ({first_error})"
            elif report["console_errors"]:
                report["error"] = f"{len(report['console_errors'])} console error line(s)"
        return finish(EXIT_PASS if report["ok"] else EXIT_NEEDS_REVIEW)
    except (base.MCPError, OSError, ValueError, KeyError) as exc:
        report["error"] = str(exc)
        steps.append({"step": "fatal", "ok": False, "error": str(exc)})
        return finish(EXIT_BACKEND)
    finally:
        if started and studio_id and not args.keep_playing:
            try:
                client.call_tool(
                    "start_stop_play", {"is_start": False, "studio_id": studio_id}
                )
            except (base.MCPError, OSError):
                pass
        client.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tour_capture",
        description="Start Play and capture a data-driven look tour through Studio MCP.",
    )
    parser.add_argument("--place", help="built place path, used to match the open Studio window")
    parser.add_argument(
        "--out",
        default="state/playtests/tour",
        help="capture and report directory (default: state/playtests/tour)",
    )
    parser.add_argument("--studio", default="", help="Studio name or place substring to select")
    parser.add_argument(
        "--allow-any-studio",
        action="store_true",
        help="do not require the open Studio name to match --place",
    )
    parser.add_argument("--studio-id", default="", help="exact Studio instance id")
    parser.add_argument(
        "--mcp-cmd",
        default="",
        help=(
            "MCP stdio launcher (default: "
            + base.DEFAULT_MCP.replace("%", "%%")
            + " or ROBLOX_MCP_CMD)"
        ),
    )
    parser.add_argument("--timeout", type=float, default=120.0, help="per-tool timeout in seconds")
    parser.add_argument(
        "--startup-wait", type=float, default=8.0, help="seconds to wait after Play starts"
    )
    parser.add_argument(
        "--studio-wait",
        type=float,
        default=45.0,
        help="seconds to wait for Studio to appear in list_roblox_studios",
    )
    parser.add_argument(
        "--nav-timeout",
        type=float,
        default=25.0,
        help="seconds to wait for character_navigation to arrive",
    )
    parser.add_argument(
        "--shots",
        default=str(DEFAULT_SHOTS),
        help=f"shot manifest (default: {DEFAULT_SHOTS.name})",
    )
    parser.add_argument(
        "--keep-playing",
        action="store_true",
        help="leave the tour running after the captures",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return run_tour(args)


if __name__ == "__main__":
    raise SystemExit(main())
