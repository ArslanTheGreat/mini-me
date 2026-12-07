"""The repo's Studio MCP client config: valid JSON pointing at the Windows stdio launcher."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / ".mcp.json"


class McpConfigTests(unittest.TestCase):
    def test_the_studio_server_is_a_stdio_launcher(self) -> None:
        data = json.loads(CONFIG.read_text(encoding="utf-8"))

        server = data["mcpServers"]["Roblox_Studio"]

        self.assertEqual(server["command"], "cmd.exe")
        self.assertEqual(server["args"][0], "/c")
        self.assertIn("%LOCALAPPDATA%\\Roblox", server["args"][1])
        self.assertIn("mcp.bat", server["args"][1])
        self.assertNotIn("url", server)
        self.assertNotIn("type", server)


if __name__ == "__main__":
    unittest.main()
