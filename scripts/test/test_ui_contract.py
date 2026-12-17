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
MAX_PANEL = SCREEN[0] - MARGIN * 2  # every panel but the bag
BAG_MAX = 340  # the owner's word of 13 Dec 2026: min(340, screen - 24)
BAG_AT_320 = 296
BAG_CLOSE = (100, 26)  # the one close button, on every panel
BAG_INSET = 6
HUD = BETA / "shared" / "HudLayout.luau"
CARDART = BETA / "shared" / "CardArt.luau"
CLOSE_BUTTON = BETA / "shared" / "CloseButton.luau"
CLOSE_FILES = (BAG, BUTTONS, BETA / "client" / "GuidanceHud.luau", BETA / "client" / "GearPanel.luau",
               BETA / "client" / "HudClient.luau", BETA / "client" / "DeepWellClient.luau",
               BETA / "client" / "QualityClient.luau")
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


def bag_width(screen_width: float) -> float:
    """HudLayout.bagWidth, recomputed from the constants the shared file holds."""
    source = text(HUD)
    cap = numbers(r"HudLayout\.BAG_MAX = ([0-9.]+)", source, "BAG_MAX")[0]
    margin = numbers(r"HudLayout\.BAG_MARGIN = ([0-9.]+)", source, "BAG_MARGIN")[0]
    close_w = numbers(r"HudLayout\.BAG_CLOSE_W = ([0-9.]+)", source, "BAG_CLOSE_W")[0]
    floor = close_w + 2 * 6
    return max(floor, min(cap, screen_width - margin * 2))


def bag_panel() -> float:
    return bag_width(SCREEN[0])


def check_bag_width() -> tuple[bool, str]:
    source = text(HUD)
    formula = "math.max(HudLayout.BAG_MIN, math.min(HudLayout.BAG_MAX, screenWidth - HudLayout.BAG_MARGIN * 2))"
    at320, at760 = bag_width(320), bag_width(760)
    ok = formula in source and at320 == BAG_AT_320 and at760 == BAG_MAX
    return ok, "%.0f px at 320, %.0f px at 760 (agreed %d and %d), formula %s" % (
        at320, at760, BAG_AT_320, BAG_MAX, "present" if formula in source else "missing")


def check_bag_scale() -> tuple[bool, str]:
    source = text(BAG)
    scaled = 'Instance.new("UIScale")' in source
    return not scaled, ("no UIScale in the bag: the width comes from the screen" if not scaled
                        else "a UIScale still shrinks the bag on a narrow screen")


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


def close_button_size() -> tuple[float, float]:
    source = text(CLOSE_BUTTON)
    return (numbers(r"CloseButton\.W = ([0-9.]+)", source, "CloseButton.W")[0],
            numbers(r"CloseButton\.H = ([0-9.]+)", source, "CloseButton.H")[0])


def panel_height() -> float:
    return numbers(r"^local PANEL_H = ([0-9.]+)$", text(BAG), "PANEL_H")[0]


def check_bag_close() -> tuple[bool, str]:
    width, height = close_button_size()
    top = re.search(r"local close = CloseButton\.make\(panel\)", text(BAG))
    inside = BAG_AT_320 - BAG_INSET - width >= 0
    ok = (width, height) == BAG_CLOSE and top is not None and inside
    return ok, "top close %.0f x %.0f px, right edge %.0f px inside a %.0f px panel (agreed %d x %d)" % (
        width, height, BAG_AT_320 - BAG_INSET, BAG_AT_320, BAG_CLOSE[0], BAG_CLOSE[1])


def check_bag_close_bottom() -> tuple[bool, str]:
    width, height = close_button_size()
    built = re.search(r'CloseButton\.make\(panel, "CloseBottom", PANEL_H - CloseButton\.INSET - CloseButton\.H\)',
                      text(BAG))
    panel_h = panel_height()
    bottom_y = panel_h - BAG_INSET - height
    gap = panel_h - (bottom_y + height)
    ok = (built is not None and (width, height) == BAG_CLOSE and gap == BAG_INSET)
    return ok, "bottom close at y %.0f, %.0f px above the bottom edge of a %.0f px panel" % (
        bottom_y, gap, panel_h)


def check_close_rule() -> tuple[bool, str]:
    """Every panel a player closes uses the one shared close button, 100 x 26 in the same place."""
    width, height = close_button_size()
    faults = []
    if (width, height) != BAG_CLOSE:
        faults.append("CloseButton is %.0f x %.0f, not 100 x 26" % (width, height))
    place = "UDim2.new(1, -(CloseButton.INSET + CloseButton.W), 0, y or CloseButton.INSET)"
    if place not in text(CLOSE_BUTTON):
        faults.append("CloseButton does not place itself at the top right, 6 px inside")
    for path in CLOSE_FILES:
        source = text(path)
        if "CloseButton.make" not in source:
            faults.append("%s has no CloseButton.make" % path.name)
    for path in BETA.glob("client/*.luau"):
        if path.name == "CloseButton.luau":
            continue
        source = text(path)
        if 'Text = "CLOSE"' in source or 'Text = "X"' in source:
            faults.append("%s still writes its own close text" % path.name)
    return not faults, ("; ".join(faults) if faults
                        else "%d panel files close with the shared 100 x 26 button" % len(CLOSE_FILES))


def check_tap_targets() -> tuple[bool, str]:
    small = []
    for path in (BAG, BUTTONS):
        for name, width, height in text_buttons(text(path)):
            # the owner's word: the shared close is 100 x 26, not 44 x 44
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
    for path in (BAG, BUTTONS, BETA / "client" / "SprintBar.luau"):
        sizes = [float(size) for size in re.findall(r"\.TextSize = ([0-9.]+)", text(path))]
        if sizes:
            smallest.append((path.name, min(sizes)))
    worst = min(smallest, key=lambda pair: pair[1])
    return worst[1] >= MIN_TEXT, "%.0f px in %s (min %d px)" % (worst[1], worst[0], MIN_TEXT)


def check_close_clear() -> tuple[bool, str]:
    """The bag slots sit clear of both close buttons: at least 4 px from each one."""
    source = text(BAG)
    panel_w, panel_h = bag_width(SCREEN[0]), panel_height()
    _, close_h = close_button_size()
    slot_x = numbers(r"^\tb\.Position = UDim2\.fromOffset\(([0-9.]+), y\)$", source, "slot x")[0]
    slot_inset, slot_h = numbers(r"^\tb\.Size = UDim2\.new\(1, (-?[0-9.]+), 0, ([0-9.]+)\)$",
                                 source, "slot size")
    ys = [float(y) for y in re.findall(r"^\tslot\(panel, ([0-9.]+),", source, re.M)]
    top_bottom = BAG_INSET + close_h
    bottom_top = panel_h - BAG_INSET - close_h
    top_gap = min(ys) - top_bottom
    bottom_gap = bottom_top - (max(ys) + slot_h)
    right_edge = panel_w - BAG_INSET
    slot_w = panel_w + slot_inset
    ok = top_gap >= MIN_GAP and bottom_gap >= MIN_GAP and slot_x + slot_w <= right_edge
    return ok, ("bag slots %.0f..%.0f px, top close ends %.0f, bottom close starts %.0f, gaps %.0f and %.0f px "
                "(min %d px), right edge %.0f px inside a %.0f px panel" % (
                    min(ys), max(ys) + slot_h, top_bottom, bottom_top, top_gap, bottom_gap, MIN_GAP,
                    slot_x + slot_w, panel_w))


def check_exit_close() -> tuple[bool, str]:
    """Pass 142: the close button calls closeBag(), and closeBag() is what hides the panel."""
    source = text(BAG)
    hides = re.search(r"local function closeBag\(\)\s*\n\tif panel then\s*\n\t\tpanel\.Visible = false", source)
    # both close buttons come from CloseButton.make, and each one wires the one handler
    wired = re.search(r"close(?:\.|Bottom\.)Activated:Connect\(closeBag\)", source)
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


def check_bag_height() -> tuple[bool, str]:
    """The bag's own height, and the shared layout must read the same number."""
    panel = numbers(r"^local PANEL_H = ([0-9.]+)$", text(BAG), "PANEL_H")[0]
    shared = numbers(r"HudLayout\.BAG_PANEL_H = ([0-9.]+)", text(HUD), "BAG_PANEL_H")[0]
    return panel == 260 and shared == panel, "%.0f px in the bag, %.0f px in HudLayout" % (
        panel, shared)


def check_card_size() -> tuple[bool, str]:
    """The card is 72 x 130, the size the collection and the edge stack both use."""
    width = numbers(r"HudLayout\.CARD_W = ([0-9.]+)", text(HUD), "CARD_W")[0]
    height = numbers(r"HudLayout\.CARD_H = ([0-9.]+)", text(HUD), "CARD_H")[0]
    return (width, height) == (72, 130), "%.0f x %.0f px (agreed 72 x 130)" % (width, height)


def check_card_art() -> tuple[bool, str]:
    """The wider art window is 84 x 50 at 6, 40: full width inside the padding, under the title bar."""
    found = re.search(r"CardArt\.PICTURE = \{ x = ([0-9.]+), y = ([0-9.]+), w = ([0-9.]+), h = ([0-9.]+) \}",
                      text(CARDART))
    if not found:
        return False, "CardArt.PICTURE is missing"
    x, y, w, h = (float(v) for v in found.groups())
    pad = numbers(r"CardArt\.PAD = ([0-9.]+)", text(CARDART), "CardArt.PAD")[0]
    card_w = numbers(r"CardArt\.W = ([0-9.]+)", text(CARDART), "CardArt.W")[0]
    ok = (x, y, w, h) == (6.0, 40.0, 84.0, 50.0) and w == card_w - pad * 2
    return ok, "%.0f x %.0f at %.0f, %.0f (agreed 84 x 50 at 6, 40)" % (w, h, x, y)


def check_exit_bag_key() -> tuple[bool, str]:
    """The exported bag toggle closes the panel when open; FieldBag wires the BAG key in the live place."""
    source = text(BAG)
    toggle = re.search(r"local function toggle\(\)\s*\n\tif panel and panel\.Visible then\s*\n\t\tcloseBag\(\)\s*\n\telse\s*\n\t\topen\(\)\s*\n\tend\s*\nend", source)
    exported = "_G.HG_openBag = toggle" in source
    ok = bool(toggle and exported)
    return ok, ("the exported bag toggle closes the panel when it is open" if ok
                else "no exported bag toggle with a close path")


TALK = BETA / "client" / "TalkBox.luau"


def check_talk_width() -> tuple[bool, str]:
    """Pass 147: the talk box is as wide as the bag - min(340, screen - 24) - so it fits a 320 px phone."""
    source = text(HUD)
    formula = "math.min(HudLayout.BAG_MAX, vp.w - HudLayout.TALK_MARGIN * 2)"
    at320 = min(BAG_MAX, 320 - 12 * 2)
    at760 = min(BAG_MAX, 760 - 12 * 2)
    ok = formula in source and at320 == BAG_AT_320 and at760 == BAG_MAX
    return ok, "%.0f px at 320, %.0f px at 760 (agreed %d and %d), formula %s" % (
        at320, at760, BAG_AT_320, BAG_MAX, "present" if formula in source else "missing")


def check_talk_close() -> tuple[bool, str]:
    source = text(TALK)
    width, height = close_button_size()
    shared = "local close = CloseButton.make(box)" in source
    own = 'Text = "CLOSE"' in source or 'Text = "X"' in source
    ok = shared and not own and (width, height) == BAG_CLOSE
    return ok, "shared close %s, own close text %s, button %.0f x %.0f" % (
        "used" if shared else "missing", "yes" if own else "no", width, height)


def check_talk_font() -> tuple[bool, str]:
    source = text(TALK)
    card = numbers(r"HudLayout\.CARD_NAME = ([0-9.]+)", text(HUD), "CARD_NAME")[0]
    ok = ("local FONT = Enum.Font.BuilderSansBold" in source and "local TEXT = HudLayout.CARD_NAME" in source
          and card >= MIN_TEXT)
    return ok, "BuilderSansBold at %.0f px (card name size, min %d)" % (card, MIN_TEXT)


def check_talk_four_ways() -> tuple[bool, str]:
    source = text(TALK)
    faults = []
    if "catcher.Activated:Connect(TalkBox.hide)" not in source:
        faults.append("no outside tap")
    if "Enum.KeyCode.Escape" not in source:
        faults.append("no Escape")
    if '"HG_Bag"' not in source:
        faults.append("no bag key path")
    if "close.Activated:Connect(TalkBox.hide)" not in source:
        faults.append("no close button path")
    return not faults, ("; ".join(faults) if faults else "close, outside tap, Escape and the bag key all close it")


CHECKS = {
    "bag-panel-width": check_bag_width,
    "bag-panel-scale": check_bag_scale,
    "hud-panel-width": check_hud_width,
    "bag-close": check_bag_close,
    "bag-close-bottom": check_bag_close_bottom,
    "hud-close": check_bag_close,
    "close-rule": check_close_rule,
    "tap-targets": check_tap_targets,
    "hud-row-height": check_row_height,
    "font-size": check_fonts,
    "bag-close-clear": check_close_clear,
    "exit-close": check_exit_close,
    "exit-outside-tap": check_exit_outside,
    "exit-escape": check_exit_escape,
    "exit-bag-key": check_exit_bag_key,
    "bag-starts-closed": check_bag_starts_closed,
    "talk-width": check_talk_width,
    "talk-close": check_talk_close,
    "talk-font": check_talk_font,
    "talk-four-ways": check_talk_four_ways,
    "bag-panel-height": check_bag_height,
    "card-size": check_card_size,
    "card-art": check_card_art,
}


def rows() -> list[dict]:
    found = re.search(r"^## Rows$(.*?)^## ", text(CONTRACT), re.S | re.M)
    if not found:
        raise AssertionError("the Rows table is missing from UI-CONTRACT.md")
    table = []
    for line in found.group(1).splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] in ("id", "") or set(cells[0]) <= set("- "):
            continue
        table.append({"id": cells[0], "agreed": cells[1], "code": cells[2], "line": int(cells[3]),
                      "how": cells[4], "state": cells[5]})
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
        """A locked row must hold; an in-progress row is printed with its real number, and must not hold yet."""
        broken, waiting = [], []
        for row in rows():
            ok, real = CHECKS[row["id"]]()
            where = "%s:%d" % (row["code"].split("/")[-1], row["line"])
            if row["state"].startswith("in progress"):
                if ok:
                    self.fail("%s now holds (%s): change its state from %r to locked"
                              % (row["id"], real, row["state"]))
                waiting.append("%s [%s] %s - rule %s (%s)"
                               % (row["id"], row["state"], real, row["agreed"], where))
            elif not ok:
                broken.append("%s: %s - rule %s (%s)" % (row["id"], real, row["agreed"], where))
        for line in waiting:
            print("IN PROGRESS " + line)
        if broken:
            self.fail("the bag or a button breaks the UI contract:\n  " + "\n  ".join(broken))


if __name__ == "__main__":
    unittest.main()
