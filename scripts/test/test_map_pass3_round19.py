"""Pass 3 round 19: Deep Well paid pulls cannot be double-tapped while a pull is in flight."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
DEEP = CLIENT / "DeepWellClient.luau"


class MapPass3Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        start = self.raw.index("-- Pass 3 round 19: one paid pull at a time.")
        end = self.raw.index("reveal.Activated:Connect(function()")
        self.lock = self.raw[start:end]
        self.pull1 = self.raw[self.raw.index("pull1.Activated:Connect(function()"):self.raw.index("reveal.Activated:Connect(function()")]
        self.pull10 = self.raw[self.raw.index("pull10.Activated:Connect(function()"):self.raw.index("summary.Activated:Connect(function()")]

    def test_one_shared_lock_guards_both_paid_pull_buttons(self) -> None:
        for phrase in (
            "local pulling = false",
            "local function beginPull(): boolean",
            "if pulling then",
            "pulling = true",
            'pull1.Text = "..."',
            'pull10.Text = "..."',
            "local function endPull()",
            'pull1.Text = "PULL x1"',
            'pull10.Text = "PULL x10   450"',
            "pulling = false",
        ):
            self.assertIn(phrase, self.lock, phrase)
        self.assertNotIn("MouseButton1Click", self.raw)
        for name, block in (("pull1", self.pull1), ("pull10", self.pull10)):
            self.assertIn("if not beginPull() then", block, name)
            first = block.index("if not beginPull() then")
            self.assertIn("return", block[first:block.index("end", first) + 3], name)
            self.assertLess(first, block.index("endPull()"), name)
            self.assertEqual(block.count("endPull()"), 1, name)

    def test_pull_one_holds_the_lock_through_failure_and_reveal(self) -> None:
        self.assertEqual(self.pull1.count("beginPull()"), 1)
        self.assertEqual(self.pull1.count("endPull()"), 1)
        invoked = self.pull1.index("return pullRemote:InvokeServer(1)")
        self.assertLess(self.pull1.index("beginPull()"), invoked)
        self.assertLess(invoked, self.pull1.index("endPull()"))
        between = self.pull1[self.pull1.index("beginPull()"):self.pull1.index("endPull()")]
        self.assertIn("local ok, result = pcall(function()", between)
        self.assertIn("pcall(function()", between)
        self.assertIn("if not result.ok then", between)
        self.assertIn("costLabel.Text = \"NEED \" .. tostring(state.cost or 50)", between)
        self.assertIn("task.delay(PULL_TIME, function()", between)
        self.assertIn("reveal.Visible = true", between)
        # Every state refresh can fail without skipping endPull(): both are pcall-wrapped, and
        # the reveal work sits in one protected block so only the single outer endPull releases.
        self.assertIn("local okState, fresh = pcall(function()", between)
        self.assertGreaterEqual(between.count("pcall(function()"), 3)
        self.assertNotIn("applyState(getState:InvokeServer())", between)

    def test_pull_ten_and_refused_pull_release_the_shared_lock(self) -> None:
        self.assertEqual(self.raw.count("pullRemote:InvokeServer(10)"), 1)
        self.assertEqual(self.pull10.count("beginPull()"), 1)
        self.assertEqual(self.pull10.count("endPull()"), 1)
        invoked = self.pull10.index("return pullRemote:InvokeServer(10)")
        self.assertLess(self.pull10.index("beginPull()"), invoked)
        self.assertLess(invoked, self.pull10.index("endPull()"))
        between = self.pull10[self.pull10.index("beginPull()"):self.pull10.index("endPull()")]
        self.assertIn("local ok, result = pcall(function()", between)
        self.assertIn("if not result.ok then", between)
        self.assertIn('costLabel.Text = "NEED " .. tostring(result.cost or 450)', between)
        self.assertIn("summary.Visible = true", between)
        self.assertIn("tickDust(before, result.dust)", between)
        # The button text and the shared lock are restored only in endPull(), after the result
        # is drawn, so a second tap cannot start a second paid InvokeServer.
        self.assertLess(self.pull10.rindex("summary.Visible = true"), self.pull10.index("endPull()"))
        self.assertLess(self.pull10.rindex("tickDust(before, result.dust)"), self.pull10.index("endPull()"))


if __name__ == "__main__":
    unittest.main()
