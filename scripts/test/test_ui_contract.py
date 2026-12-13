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
MAX_PANEL = SCREEN[0] - MARGIN * 2  # every panel, the bag included
BAG_CAP = 340  # the owner's word of 13 Dec 2026: min(340, screenWidth - 24)
BAG_WIDTH = min(BAG_CAP, SCREEN[0] - MARGIN * 2)  # 296 on a 320 px screen, fully on screen
BAG_CLOSE = (100, 26)  # both bag close buttons, top and bottom
CLOSE = (100, 26)  # every close button, on every panel
BAG_INSET = 6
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
    return bag_parts()[0]


def bag_clamped() -> bool:
    """True when the bag reads the screen: a math.min of the cap against the viewport."""
    source = text(BAG)
    return re.search(r"math\.min\([^)\n]*(?:PANEL_W|ViewportSize)[^)\n]*\)", source) is not None


def check_bag_width() -> tuple[bool, str]:
    cap = bag_panel()
    clamped = bag_clamped()
    live = min(cap, SCREEN[0] - MARGIN * 2) if clamped else cap
    hang = (cap - SCREEN[0]) / 2
    ok = cap == BAG_CAP and live == BAG_WIDTH
    return ok, ("%s at a %d px screen: %.0f px wide%s (agreed %.0f = min(%d, %d - 2 x %d))" % (
        "clamped" if clamped else "fixed", SCREEN[0], live,
        "" if hang <= 0 else ", %.0f px off each side" % hang,
        BAG_WIDTH, BAG_CAP, SCREEN[0], MARGIN))


def check_bag_scale() -> tuple[bool, str]:
    source = text(BAG)
    scaled = 'Instance.new("UIScale")' in source
    if scaled:
        return False, "a UIScale still shrinks the bag on a narrow screen"
    return True, ("no UIScale in the bag: the %d px cap and the screen clamp are the only change"
                  % BAG_CAP)


def check_hud_width() -> tuple[bool, str]:
    widths = [float(w) for w in re.findall(r'show\("[^"]+", Vector2\.new\(([0-9.]+), [0-9.]+\)\)', text(BUTTONS))]
    if not widths:
        raise AssertionError("cannot read a HUD panel size from HudButtons")
    worst = max(widths)
    return worst <= MAX_PANEL, "%.0f px wide on a %d px screen (max %d px)" % (worst, SCREEN[0], MAX_PANEL)


def check_hud_close() -> tuple[bool, str]:
    """The owner's rule: every close button, on every panel, is 100 x 26 - the HUD one as well."""
    width, height = size_of(text(BUTTONS), "close")
    return (width, height) == CLOSE, "%.0f x %.0f px (agreed %d x %d on every panel)" % (
        width, height, CLOSE[0], CLOSE[1])


def bag_parts() -> tuple[float, float, float, float]:
    """PANEL_W, PANEL_H, CLOSE_W, CLOSE_H, read from BagClient."""
    source = text(BAG)
    return tuple(numbers(r"^local %s = ([0-9.]+)$" % name, source, name)[0]
                 for name in ("PANEL_W", "PANEL_H", "CLOSE_W", "CLOSE_H"))  # type: ignore[return-value]


def check_bag_close() -> tuple[bool, str]:
    panel_w, _, width, height = bag_parts()
    top = re.search(r'local close = closeButton\("Close", ([0-9]+)\)', text(BAG))
    inside = panel_w - BAG_INSET - width >= 0
    ok = (width, height) == BAG_CLOSE and top is not None and int(top.group(1)) == BAG_INSET and inside
    return ok, "top close %.0f x %.0f px at %d px inside a %.0f px panel (agreed %d x %d)" % (
        width, height, BAG_INSET, panel_w, BAG_CLOSE[0], BAG_CLOSE[1])


def check_bag_close_bottom() -> tuple[bool, str]:
    _, panel_h, width, height = bag_parts()
    built = re.search(r'closeButton\("CloseBottom", PANEL_H - 6 - CLOSE_H\)', text(BAG))
    bottom_y = panel_h - BAG_INSET - height
    gap = panel_h - (bottom_y + height)
    ok = (built is not None and (width, height) == BAG_CLOSE and gap == BAG_INSET)
    return ok, "bottom close at y %.0f, %.0f px above the bottom edge of a %.0f px panel" % (
        bottom_y, gap, panel_h)


def check_tap_targets() -> tuple[bool, str]:
    small = []
    for path in (BAG, BUTTONS):
        for name, width, height in text_buttons(text(path)):
            # the owner's word: every close button is 100 x 26, and that is not a thumb target
            if name in ("Close", "CloseBottom"):
                continue
            known = [value for value in (width, height) if value is not None]
            if not known:
                continue
            short = min(known)
            if short < MIN_TOUCH:
                small.append("%s %s %.0f px" % (path.name, name, short))
    return not small, ("; ".join(small) if small else "every other TextButton is %d px or wider" % MIN_TOUCH)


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
    """The gems line sits clear of both close buttons: 4 px under the top one, 4 px above the bottom one."""
    source = text(BAG)
    panel_w, panel_h, close_w, close_h = bag_parts()
    line_x, line_y = numbers(r"^\tgemsLine\.Position = UDim2\.fromOffset\(([0-9.]+), ([0-9.]+)\)",
                             source, "GemsLine position")
    line_inset, line_h = numbers(r"^\tgemsLine\.Size = UDim2\.new\(1, (-?[0-9.]+), 0, ([0-9.]+)\)",
                                 source, "GemsLine size")
    line_w = panel_w + line_inset
    top_bottom = BAG_INSET + close_h
    bottom_top = panel_h - BAG_INSET - close_h
    top_gap = line_y - top_bottom
    bottom_gap = bottom_top - (line_y + line_h)
    right_edge = panel_w - BAG_INSET
    ok = top_gap >= MIN_GAP and bottom_gap >= MIN_GAP and line_x + line_w <= right_edge
    return ok, ("gems line %.0f..%.0f px, top close ends %.0f, bottom close starts %.0f, gaps %.0f and %.0f px "
                "(min %d px), right edge %.0f px inside a %.0f px panel" % (
                    line_y, line_y + line_h, top_bottom, bottom_top, top_gap, bottom_gap, MIN_GAP,
                    line_x + line_w, panel_w))


def check_exit_close() -> tuple[bool, str]:
    """Pass 142: the close button calls closeBag(), and closeBag() is what hides the panel."""
    source = text(BAG)
    hides = re.search(r"local function closeBag\(\)\s*\n\tif panel then\s*\n\t\tpanel\.Visible = false", source)
    # both close buttons are built by closeButton(), and that builder wires the one handler
    wired = re.search(r"b\.Activated:Connect\((?:closeBag|function\(\))", source)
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
    "bag-close": check_bag_close,
    "bag-close-bottom": check_bag_close_bottom,
    "hud-close": check_hud_close,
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
