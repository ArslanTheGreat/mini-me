"""`.env` loading: comments, quotes, `export`, and exported values winning over the file."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import env  # noqa: E402


class ParseTests(unittest.TestCase):
    def test_parse_skips_comments_and_handles_quotes_and_export(self) -> None:
        text = (
            "# bot credentials\n"
            "\n"
            "DISCORD_GUILD_ID=1234567890\n"
            'export DISCORD_BOT_TOKEN="tok-not-a-real-secret"\n'
            "SPACED =  value with spaces  \n"
            "QUOTED='single'\n"
            "NOT_A_PAIR\n"
            "=novalue\n"
        )
        self.assertEqual(
            env.parse(text),
            {
                "DISCORD_GUILD_ID": "1234567890",
                "DISCORD_BOT_TOKEN": "tok-not-a-real-secret",
                "SPACED": "value with spaces",
                "QUOTED": "single",
            },
        )


class LoadTests(unittest.TestCase):
    def setUp(self) -> None:
        handle = tempfile.NamedTemporaryFile(
            "w", suffix=".env", delete=False, encoding="utf-8"
        )
        handle.write("DISCORD_GUILD_ID=from-file\nDISCORD_BOT_TOKEN=from-file\n")
        handle.close()
        self.path = Path(handle.name)
        self.addCleanup(self.path.unlink)

    def test_set_keys_skip_values_already_exported(self) -> None:
        with mock.patch.dict(
            os.environ, {"DISCORD_GUILD_ID": "from-shell"}, clear=True
        ):
            applied = env.load(self.path)
            self.assertEqual(os.environ["DISCORD_GUILD_ID"], "from-shell")
            self.assertEqual(os.environ["DISCORD_BOT_TOKEN"], "from-file")
        self.assertEqual(applied, {"DISCORD_BOT_TOKEN": "from-file"})

    def test_override_replaces_exported_values(self) -> None:
        with mock.patch.dict(os.environ, {"DISCORD_GUILD_ID": "from-shell"}, clear=True):
            env.load(self.path, override=True)
            self.assertEqual(os.environ["DISCORD_GUILD_ID"], "from-file")

    def test_missing_file_is_silent(self) -> None:
        self.assertEqual(env.load(ROOT / "state" / "no-such-file.env"), {})


if __name__ == "__main__":
    unittest.main()
