"""Guard: the bag and the on-screen buttons must keep the UI contract.

`docs/UI-CONTRACT.md` holds the rule, the file and the line. This test measures the Luau and fails
with one line per element that breaks a rule: the element, the rule and the real number.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
CONTRACT = ROOT / "docs" / "UI-CONTRACT.md"
BAG = BETA / "client" / "BagClient.luau"
BUTTONS = BETA / "client" / "HudButtons.luau"
LAYOUT = BETA / "shared" / "HudLayout.luau"

SCREEN = (320, 568)
MARGIN = 12
MAX_PANEL = SCREEN[0] - MARGIN * 2
MIN_TOUCH = 44
MIN_TEXT = 12
MIN_GAP = 4


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def numbers(pattern: str, source: str, what: str) -> list[float]:
    found = re.search(pattern, source, re.M)
    if not found:
        raise AssertionError("cannot read %s from the source" % what)
    return [float(value) for value in found.groups()]


def size_of(source: str, owner: str) -> tuple[float, float]:
    return numbers(r"^\t%s\.Size = UDim2\.fromOffset\(([0-9.]+), ([0-9.]+)\)" % owner,
                   source, "%s Size" % owner)


def text_buttons(source: str) -> list[tuple[str, float, float]]:
    """Every TextButton with an offset size: name, width, height."""
    found = []
    starts = list(re.finditer(r"(?:local )?(\w+) = Instance\.new\(\"TextButton\"\)", source))
    for index, start in enumerate(starts):
        chunk_end = starts[index + 1].start() if index + 1 < len(starts) else len(source)
        chunk = source[start.end():chunk_end]
        name = re.search(r'\b\w+\.Name = "([^"]+)"', chunk)
        size = re.search(r"\.Size = UDim2\.(fromOffset|new)\(([^)]*)\)", chunk)
        if not size:
            continue
        values = [value.strip() for value in size.group(2).split(",")]
        width = height = None
        try:
            if size.group(1) == "fromOffset" and len(values) == 2:
                width, height = float(values[0]), float(values[1])
            elif len(values) == 4 and re.fullmatch(r"[0-9.]+", values[3]):
                height = float(values[3])  # UDim2.new: height is the y offset, width fills the parent
        except ValueError:
            continue
        found.append((name.group(1) if name else start.group(1), width, height))
    return found


def bottom_row() -> float:
    source = text(LAYOUT)
    short = SCREEN[0]
    floor = numbers(r"HudLayout\.MIN_TOUCH = ([0-9.]+)", source, "MIN_TOUCH")[0]
    cap = numbers(r"HudLayout\.MAX_BUTTON = ([0-9.]+)", source, "MAX_BUTTON")[0]
    edge = numbers(r"HudLayout\.MARGIN = ([0-9.]+)", source, "MARGIN")[0]
    gap_min = numbers(r"HudLayout\.GAP_MIN = ([0-9.]+)", source, "GAP_MIN")[0]
    gap_max = numbers(r"HudLayout\.GAP_MAX = ([0-9.]+)", source, "GAP_MAX")[0]
    share = numbers(r"HudLayout\.BAR_SHARE = ([0-9.]+)", source, "BAR_SHARE")[0]
    buttons = re.search(r"HudLayout\.BUTTONS = \{ ([^}]+) \}", source)
    count = len([name for name in buttons.group(1).split(",") if name.strip()])
    gap = min(max(short * 0.02, gap_min), gap_max)
    margin = max(edge, short * 0.02)
    available = min(SCREEN[0] * share, SCREEN[0] - margin * 2)
    side = (available - gap * (count - 1)) / count
    side = min(side, cap, short * 0.26)
    if side < floor:
        side = (available - gap_min * (count - 1)) / count
    return side


def bag_panel() -> float:
    return numbers(r"^\tpanel\.Size = UDim2\.fromOffset\(([0-9.]+), ([0-9.]+)\)", text(BAG), "bag width")[0]


def check_bag_width() -> tuple[bool, str]:
    live = bag_panel()
    return live <= MAX_PANEL, "%.0f px wide on a %d px screen (max %d px)" % (live, SCREEN[0], MAX_PANEL)


def check_bag_scale() -> tuple[bool, str]:
    source = text(BAG)
    scaled = 'Instance.new("UIScale")' in source and re.search(r"<\s*400\b", source) is not None
    return scaled, ("a UIScale shrinks the panel under 400 px" if scaled
                    else "no UIScale in the bag: the 340 px width is fixed")


def check_hud_width() -> tuple[bool, str]:
    widths = [float(w) for w in re.findall(r'show\("[^"]+", Vector2\.new\(([0-9.]+), [0-9.]+\)\)', text(BUTTONS))]
    if not widths:
        raise AssertionError("cannot read a HUD panel size from HudButtons")
    worst = max(widths)
    return worst <= MAX_PANEL, "%.0f px wide on a %d px screen (max %d px)" % (worst, SCREEN[0], MAX_PANEL)


def close_check(source: str, owner: str):
    def run() -> tuple[bool, str]:
        width, height = size_of(source, owner)
        return (width >= MIN_TOUCH and height >= MIN_TOUCH,
                "%.0f x %.0f px (min %d x %d)" % (width, height, MIN_TOUCH, MIN_TOUCH))
    return run


def check_tap_targets() -> tuple[bool, str]:
    small = []
    for path in (BAG, BUTTONS):
        for name, width, height in text_buttons(text(path)):
            known = [value for value in (width, height) if value is not None]
            if not known:
                continue
            short = min(known)
            if short < MIN_TOUCH:
                small.append("%s %s %.0f px" % (path.name, name, short))
    return not small, ("; ".join(small) if small else "every TextButton is %d px or wider" % MIN_TOUCH)


def check_row_height() -> tuple[bool, str]:
    side = bottom_row()
    return side >= MIN_TOUCH, "%.1f px high at %d px wide (min %d px)" % (side, SCREEN[0], MIN_TOUCH)


def check_fonts() -> tuple[bool, str]:
    smallest = []
    for path in (BAG, BUTTONS):
        sizes = [float(size) for size in re.findall(r"\.TextSize = ([0-9.]+)", text(path))]
        if sizes:
            smallest.append((path.name, min(sizes)))
    worst = min(smallest, key=lambda pair: pair[1])
    return worst[1] >= MIN_TEXT, "%.0f px in %s (min %d px)" % (worst[1], worst[0], MIN_TEXT)


def check_close_clear() -> tuple[bool, str]:
    """Pass 142: the close button is in the top right corner, so the gems line is measured against it
    from the top of the panel: the line's top must sit at least 4 px under the button's bottom."""
    source = text(BAG)
    panel_w, _ = numbers(r"^\tpanel\.Size = UDim2\.fromOffset\(([0-9.]+), ([0-9.]+)\)", source, "bag size")
    line_x, line_y = numbers(r"^\tgemsLine\.Position = UDim2\.fromOffset\(([0-9.]+), ([0-9.]+)\)",
                             source, "GemsLine position")
    close_x, close_y = numbers(r"^\tclose\.Position = UDim2\.fromOffset\(([0-9.]+), ([0-9.]+)\)",
                               source, "close position")
    close_w, close_h = size_of(source, "close")
    close_bottom = close_y + close_h
    gap = line_y - close_bottom
    inside = close_x + close_w <= panel_w
    ok = gap >= MIN_GAP and inside and line_x < close_x
    return ok, ("GemsLine top %.0f px, close bottom %.0f px, gap %.0f px (min %d px), "
                "close right edge %.0f px inside a %.0f px panel" % (
                    line_y, close_bottom, gap, MIN_GAP, close_x + close_w, panel_w))


def check_exit_close() -> tuple[bool, str]:
    """Pass 142: the close button calls closeBag(), and closeBag() is what hides the panel."""
    source = text(BAG)
    hides = re.search(r"local function closeBag\(\)\s*\n\tif panel then\s*\n\t\tpanel\.Visible = false", source)
    wired = re.search(r"close\.Activated:Connect\((?:closeBag|function\(\))", source)
    return bool(hides and wired), ("close.Activated calls closeBag(), which hides the panel"
                                   if hides and wired else "close.Activated does not hide the panel")


def check_exit_outside() -> tuple[bool, str]:
    source = text(BAG)
    caught = ("InputBegan" in source) or re.search(r'Size = UDim2\.fromScale\(1, 1\)', source) is not None
    return caught, ("a tap outside the panel is caught" if caught
                    else "no outside tap: no InputBegan and no full-screen catcher")


def check_exit_escape() -> tuple[bool, str]:
    source = text(BAG)
    caught = "Enum.KeyCode.Escape" in source
    return caught, ("Escape hides the panel" if caught else "no Escape handler in the bag")


def check_bag_starts_closed() -> tuple[bool, str]:
    """After boot, with no tap, the bag is not visible - for this player and the next one."""
    source = text(BAG)
    builder = re.search(r"local function open\(\)(.*?)\nend\n", source, re.S)
    if not builder:
        raise AssertionError("cannot read open() from the bag")
    body = builder.group(1)
    # a hide at the builder's own level runs while the panel is built; a deeper one sits in a tap handler
    read = re.search(r"^\treadGems\(\)$", body, re.M)
    hide = re.search(r"^\tpanel\.Visible = false$", body, re.M)
    faults = []
    if read and (hide is None or hide.start() > read.start()):
        read_line = source[:builder.start(1)].count("\n") + body[:read.start()].count("\n") + 1
        boot_hide = next((index for index, line in enumerate(source.splitlines(), start=1)
                          if line == "panel.Visible = false"), None)
        if boot_hide is None:
            faults.append("the bag is never hidden: readGems() at line %d returns and the panel stays up" % read_line)
        else:
            faults.append("the bag is visible at boot: readGems() waits at line %d while the panel is up, "
                          "and the hide at line %d runs only after the read" % (read_line, boot_hide))
    hook = re.search(r"(PlayerAdded|CharacterAdded|RenderStepped|Heartbeat)[\s\S]{0,400}?open\(\)", source)
    if hook:
        faults.append("a %s hook shows the bag (line %d): a second player would see it open too"
                      % (hook.group(1), source[:hook.start(1)].count("\n") + 1))
    return not faults, ("; ".join(faults) if faults
                        else "the bag hides before it reads the gems, and only the bag key shows it")


def check_exit_bag_key() -> tuple[bool, str]:
    source = text(BAG)
    handler = re.search(r"bagButton\.Activated:Connect\((function\(\))?(.*?)\n?end\)", source, re.S)
    body = handler.group(2) if handler and handler.group(1) else ""
    shuts = ("Visible = false" in body) or ("closeBag" in body)
    return shuts, ("the bag key closes the panel when it is open" if shuts
                   else "the bag key only opens: no close path in its handler")


CHECKS = {
    "bag-panel-width": check_bag_width,
    "bag-panel-scale": check_bag_scale,
    "hud-panel-width": check_hud_width,
    "bag-close": close_check(text(BAG), "close"),
    "hud-close": close_check(text(BUTTONS), "close"),
    "tap-targets": check_tap_targets,
    "hud-row-height": check_row_height,
    "font-size": check_fonts,
    "bag-close-clear": check_close_clear,
    "exit-close": check_exit_close,
    "exit-outside-tap": check_exit_outside,
    "exit-escape": check_exit_escape,
    "exit-bag-key": check_exit_bag_key,
    "bag-starts-closed": check_bag_starts_closed,
}


def rows() -> list[dict]:
    found = re.search(r"^## Rows$(.*?)^## ", text(CONTRACT), re.S | re.M)
    if not found:
        raise AssertionError("the Rows table is missing from UI-CONTRACT.md")
    table = []
    for line in found.group(1).splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5 or cells[0] in ("id", "") or set(cells[0]) <= set("- "):
            continue
        table.append({"id": cells[0], "agreed": cells[1], "code": cells[2], "line": int(cells[3]),
                      "how": cells[4]})
    if not table:
        raise AssertionError("the Rows table in UI-CONTRACT.md is empty")
    return table


class UIContract(unittest.TestCase):
    def test_the_table_names_a_file_and_a_line_for_every_row(self) -> None:
        for row in rows():
            with self.subTest(row["id"]):
                path = ROOT / row["code"]
                self.assertTrue(path.is_file(), "%s is missing" % row["code"])
                self.assertLessEqual(row["line"], len(text(path).splitlines()))
                self.assertIn(row["id"], CHECKS, "%s has no check" % row["id"])
        self.assertEqual([row["id"] for row in rows()], list(CHECKS),
                         "the table and the checks list different rows")

    def test_every_element_keeps_its_rule(self) -> None:
        broken = []
        for row in rows():
            ok, real = CHECKS[row["id"]]()
            if not ok:
                broken.append("%s: %s - rule %s (%s:%d)"
                              % (row["id"], real, row["agreed"], row["code"].split("/")[-1], row["line"]))
        if broken:
            self.fail("the bag or a button breaks the UI contract:\n  " + "\n  ".join(broken))


if __name__ == "__main__":
    unittest.main()
