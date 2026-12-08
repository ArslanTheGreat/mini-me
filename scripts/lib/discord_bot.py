"""Discord notifications for the Lead OS (Discord API v10, stdlib only).

The operator gets a category with one channel per Shield department, and inside each channel
a public thread per run, so every run is its own conversation:

    Lead HQ
      #roblox        -> thread Hidden Gems — map details · 05:50:18 UTC
      #ai-videos     -> thread Shorts Batch — hook variants · 06:12:40 UTC
      #clipping ...

Setup
-----
1. Create an application at https://discord.com/developers/applications, add a **Bot**.
2. Invite it with the `bot` scope and the **View Channels**, **Send Messages**, **Send
   Messages in Threads**, **Read Message History**, **Create Public Threads** and **Manage
   Channels** permissions. `Send Messages` alone does not allow posting inside a thread, and
   Manage Channels is needed only for `setup`, which creates the category and channels. For
   prefix commands such as `!progress`, enable **Message Content** under Developer Portal ->
   Bot -> Privileged Gateway Intents; direct mentions and replies work without it.
3. Put the bot token in `.env` as `DISCORD_BOT_TOKEN` and the server id as
   `DISCORD_GUILD_ID` (right-click the server -> Copy Server ID, with Developer Mode on).
4. `python3 scripts/discord.py setup` writes `state/discord/channels.json`.

Never commit the token, never log it. Errors here carry the status and Discord's message,
never the Authorization header.

Every request goes through an injectable ``transport(method, path, payload) ->
(status, body_bytes)``, so tests and ``--dry-run`` never touch the network.
"""

from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from .threads import clean_thread_name, digest_thread_name

ROOT = Path(__file__).resolve().parents[2]
API = "https://discord.com/api/v10"
RULES_PATH = ROOT / "config" / "shield_rules.json"
STATE_PATH = ROOT / "state" / "discord" / "channels.json"
DEFAULT_CATEGORY = "Lead HQ"
TOKEN_ENV = "DISCORD_BOT_TOKEN"
GUILD_ENV = "DISCORD_GUILD_ID"

CHANNEL_TEXT = 0
CHANNEL_CATEGORY = 4
THREAD_PUBLIC = 11
MESSAGE_LIMIT = 1900

ALERT_PREFIXES = {
    "halt": "🛑",
    "spend": "💸",
    "action": "🚀",
    "playtest": "🎮",
    "info": "ℹ️",
}

Transport = Callable[[str, str, Any], tuple[int, bytes]]

# Discord's default attachment ceiling is 10 MiB; stay under it rather than fail an upload.
UPLOAD_LIMIT = 8 * 1024 * 1024
MIME_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".mov": "video/quicktime",
}


@dataclass(frozen=True)
class Upload:
    """A message body plus attachments, sent as multipart/form-data.

    Passed through the same injectable transport as JSON payloads, so tests and `--dry-run`
    never touch the network.
    """

    body: bytes
    content_type: str


class DiscordError(Exception):
    """Discord refused the request or could not be reached."""


class DiscordConfigError(DiscordError):
    """A required credential is missing; nothing was sent."""


def configured() -> bool:
    """Both credentials present? Missing either means 'stay silent', not 'fail the run'."""
    return bool(
        os.environ.get(TOKEN_ENV, "").strip() and os.environ.get(GUILD_ENV, "").strip()
    )


def utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load_departments() -> list[str]:
    """Departments come from Shield, so the channels cannot drift from the policy."""
    try:
        rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise DiscordError(f"cannot read shield rules: {exc}") from exc
    departments = rules.get("departments")
    if not isinstance(departments, dict) or not departments:
        raise DiscordError("shield rules define no departments")
    return sorted(departments)


def chunk(text: str, limit: int = MESSAGE_LIMIT) -> list[str]:
    """Split Markdown for Discord without breaking fenced code blocks.

    A boundary inside a fence closes it and reopens it with the same language in the next
    message, so a code block never renders as literal backticks. A single over-long line is
    hard-sliced rather than dropped.
    """
    if not text.strip():
        return []
    chunks: list[str] = []
    current: list[str] = []
    fence: str | None = None

    def flush() -> None:
        nonlocal current
        if current:
            chunks.append("\n".join(current))
            current = []

    for raw in text.splitlines():
        pieces = [raw[index : index + limit] for index in range(0, max(len(raw), 1), limit)]
        for line in pieces:
            projected = len("\n".join([*current, line])) + (3 if fence else 0)
            if current and projected > limit:
                if fence:
                    current.append("```")
                flush()
                if fence:
                    current.append(fence)
            current.append(line)
            stripped = line.strip()
            if stripped.startswith("```"):
                fence = ("```" + stripped[3:].strip()) if fence is None else None
    flush()
    return chunks


def _multipart(fields: dict[str, str], files: list[Path]) -> Upload:
    """Encode a message with attachments the way Discord expects."""
    boundary = f"----LeadHQ{uuid.uuid4().hex}"
    parts: list[bytes] = []
    for name, value in fields.items():
        parts.append(
            (
                f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n'
                f"{value}\r\n"
            ).encode("utf-8")
        )
    for index, path in enumerate(files):
        mime = MIME_TYPES.get(path.suffix.lower(), "application/octet-stream")
        parts.append(
            (
                f'--{boundary}\r\nContent-Disposition: form-data; name="files[{index}]"; '
                f'filename="{path.name}"\r\nContent-Type: {mime}\r\n\r\n'
            ).encode("utf-8")
            + path.read_bytes()
            + b"\r\n"
        )
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))
    return Upload(b"".join(parts), f"multipart/form-data; boundary={boundary}")


class Discord:
    """Minimal Discord REST client scoped to what the Lead OS needs."""

    def __init__(
        self,
        token: str | None = None,
        guild_id: str | None = None,
        *,
        state_path: str | Path | None = None,
        transport: Transport | None = None,
        dry_run: bool = False,
        sleep: Callable[[float], None] = time.sleep,
        max_retries: int = 3,
        timeout: int = 15,
    ) -> None:
        self.token = (token if token is not None else os.environ.get(TOKEN_ENV, "")).strip()
        self.guild_id = (
            guild_id if guild_id is not None else os.environ.get(GUILD_ENV, "")
        ).strip()
        if dry_run and not self.guild_id:
            self.guild_id = "<guild>"  # readable plan output, never sent anywhere
        self.category = os.environ.get("DISCORD_CATEGORY", "").strip() or DEFAULT_CATEGORY
        self.state_path = Path(state_path) if state_path else STATE_PATH
        self.dry_run = dry_run
        self.planned: list[dict[str, Any]] = []
        self._sleep = sleep
        self.max_retries = max(1, max_retries)
        self._transport = transport or _http_transport(self.token, timeout=timeout)
        if not self.dry_run:
            if not self.token:
                raise DiscordConfigError(
                    f"{TOKEN_ENV} is not set: add the bot token to .env, or use --dry-run"
                )
            if not self.guild_id:
                raise DiscordConfigError(
                    f"{GUILD_ENV} is not set: add the server id to .env, or use --dry-run"
                )

    # ------------------------------------------------------------------ requests
    @staticmethod
    def _decode(body: Any) -> Any:
        if isinstance(body, (bytes, bytearray)):
            body = body.decode("utf-8", "replace")
        if not body:
            return None
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            return None

    def request(self, method: str, path: str, payload: dict | None = None) -> Any:
        if self.dry_run:
            self.planned.append({"method": method, "path": path, "payload": payload})
            return {"dry_run": True, "id": None}
        attempts = 0
        while True:
            attempts += 1
            status, body = self._transport(method, path, payload)
            data = self._decode(body)
            if status == 429 and attempts < self.max_retries:
                delay = 1.0
                if isinstance(data, dict):
                    try:
                        delay = float(data.get("retry_after", 1.0))
                    except (TypeError, ValueError):
                        delay = 1.0
                self._sleep(min(max(delay, 0.0), 5.0))
                continue
            if 200 <= status < 300:
                return data if data is not None else {}
            message = data.get("message") if isinstance(data, dict) else None
            raise DiscordError(
                f"discord {method} {path} -> HTTP {status}: {message or 'no message'}"
            )

    def guild_channels(self) -> list[dict[str, Any]]:
        data = self.request("GET", f"/guilds/{self.guild_id}/channels")
        if self.dry_run:
            return []
        return data if isinstance(data, list) else []

    def me(self) -> dict[str, Any]:
        """The bot's own user record, used to recognise mentions and ignore its own posts."""
        if self.dry_run:
            return {"id": "dry-bot", "username": "Lead"}
        data = self.request("GET", "/users/@me")
        return data if isinstance(data, dict) else {}

    def messages(
        self, channel_id: str, *, after: str | None = None, limit: int = 50
    ) -> list[dict[str, Any]]:
        """Read recent messages for the lightweight REST listener.

        Discord returns newest-first without ``after`` and oldest-first with it. The caller
        sorts by snowflake id anyway, so a polling loop can advance without a gateway.
        """
        query: dict[str, str] = {"limit": str(max(1, min(100, int(limit))))}
        if after:
            query["after"] = str(after)
        if self.dry_run:
            self.planned.append(
                {"method": "GET", "path": f"/channels/{channel_id}/messages?{urllib.parse.urlencode(query)}", "payload": None}
            )
            return []
        data = self.request(
            "GET", f"/channels/{channel_id}/messages?{urllib.parse.urlencode(query)}"
        )
        return data if isinstance(data, list) else []

    def send_text(self, channel_id: str, text: str) -> dict[str, Any]:
        """Send long Markdown in Discord-sized chunks to an explicit channel or thread."""
        ids = [self.send(channel_id, part).get("id") for part in chunk(text)]
        return {"channel_id": channel_id, "message_ids": ids}

    # -------------------------------------------------------------------- setup
    def setup(self) -> dict[str, Any]:
        """Create the category and one text channel per department. Idempotent."""
        names = load_departments()
        existing = self.guild_channels()
        category = next(
            (
                row
                for row in existing
                if row.get("type") == CHANNEL_CATEGORY and row.get("name") == self.category
            ),
            None,
        )
        if category is None:
            category = self.request(
                "POST",
                f"/guilds/{self.guild_id}/channels",
                {"name": self.category, "type": CHANNEL_CATEGORY},
            )
            category_id = "dry-category" if self.dry_run else str(category["id"])
        else:
            category_id = str(category["id"])

        mapping: dict[str, Any] = {
            "guild": self.guild_id,
            "category": category_id,
            "channels": {},
            "updated_at": utc_now(),
        }
        for department in names:
            found = next(
                (
                    row
                    for row in existing
                    if row.get("type") == CHANNEL_TEXT
                    and row.get("name") == department
                    and str(row.get("parent_id")) == category_id
                ),
                None,
            )
            if found is not None:
                mapping["channels"][department] = str(found["id"])
                continue
            created = self.request(
                "POST",
                f"/guilds/{self.guild_id}/channels",
                {
                    "name": department,
                    "type": CHANNEL_TEXT,
                    "parent_id": category_id,
                    "topic": f"Lead Agent — {department}",
                },
            )
            mapping["channels"][department] = (
                f"dry-{department}" if self.dry_run else str(created["id"])
            )

        if not self.dry_run:
            self.state_path.parent.mkdir(parents=True, exist_ok=True)
            self.state_path.write_text(
                json.dumps(mapping, indent=2) + "\n", encoding="utf-8"
            )
        return mapping

    # ------------------------------------------------------------------ mapping
    def load_mapping(self) -> dict[str, Any]:
        try:
            data = json.loads(self.state_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}
        return data if isinstance(data, dict) else {}

    def channel_for(self, department: str, mapping: dict | None = None) -> str:
        if department not in load_departments():
            raise DiscordError(f"unknown department '{department}'")
        data = mapping if mapping is not None else self.load_mapping()
        channel = (data.get("channels") or {}).get(department)
        if channel:
            return str(channel)
        if self.dry_run:
            return f"dry-{department}"
        raise DiscordError(
            f"no Discord channel for '{department}': run `python3 scripts/discord.py setup`"
        )

    # ------------------------------------------------------------------ posting
    def send(self, channel_id: str, content: str) -> dict[str, Any]:
        return self.request(
            "POST",
            f"/channels/{channel_id}/messages",
            {"content": content, "allowed_mentions": {"parse": []}},
        )

    def edit_message(self, channel_id: str, message_id: str, content: str) -> dict[str, Any]:
        """Rewrite one of our own messages, so a run can keep a single progress post."""
        return self.request(
            "PATCH",
            f"/channels/{channel_id}/messages/{message_id}",
            {"content": content, "allowed_mentions": {"parse": []}},
        )

    def create_thread(self, channel_id: str, name: str) -> dict[str, Any]:
        # Discord thread names take spaces; collapsing them keeps the name readable in the
        # channel list instead of turning "map details" into "map-details".
        clean = clean_thread_name(name)
        return self.request(
            "POST",
            f"/channels/{channel_id}/threads",
            {
                "name": clean,
                "type": THREAD_PUBLIC,
                "auto_archive_duration": 1440,
            },
        )

    def open_thread(self, department: str, name: str) -> str:
        """Create the per-run thread in a department channel and return its id.

        Every post of a run reuses this id, so a run is one conversation instead of a stream
        of channel messages.
        """
        created = self.create_thread(self.channel_for(department), name)
        return f"dry-thread-{name}" if self.dry_run else str(created.get("id"))

    def post_text(
        self, department: str, text: str, *, thread_id: str | None = None
    ) -> dict[str, Any]:
        channel = self.channel_for(department)
        target = thread_id or channel
        ids = [self.send(target, part).get("id") for part in chunk(text)]
        return {"channel_id": channel, "thread_id": thread_id, "message_ids": ids}

    def post_digest(
        self,
        digest_path: str | Path,
        *,
        department: str,
        thread: bool = False,
    ) -> dict[str, Any]:
        """Post a digest into the department channel, optionally in a thread named for it.

        The thread name is derived from the digest the same way a pipeline run names its
        thread — initiative, first task, HH:MM:SS UTC — so a relayed digest does not appear as
        a bare run id.
        """
        path = Path(digest_path)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise DiscordError(f"cannot read digest {path}: {exc}") from exc
        channel = self.channel_for(department)
        thread_id: str | None = None
        thread_label: str | None = None
        target = channel
        if thread:
            thread_label = digest_thread_name(text)
            created = self.create_thread(channel, thread_label)
            thread_id = (
                "dry-thread-" + re.sub(r"[^A-Za-z0-9]+", "-", thread_label).strip("-")
                if self.dry_run
                else str(created.get("id"))
            )
            target = thread_id
        ids = [self.send(target, part).get("id") for part in chunk(text)]
        return {
            "channel_id": channel,
            "thread_id": thread_id,
            "thread_name": thread_label,
            "message_ids": ids,
        }

    def alert(
        self, department: str, text: str, *, kind: str = "info", thread_id: str | None = None
    ) -> dict[str, Any]:
        prefix = ALERT_PREFIXES.get(kind, ALERT_PREFIXES["info"])
        channel = self.channel_for(department)
        message = self.send(
            thread_id or channel, f"{prefix} **{department}** — {text.strip()[:MESSAGE_LIMIT]}"
        )
        return {"channel_id": channel, "thread_id": thread_id, "message_ids": [message.get("id")]}

    def post_media(
        self,
        department: str,
        paths: list[str | Path],
        *,
        caption: str = "",
        thread_id: str | None = None,
    ) -> dict[str, Any]:
        """Attach screenshots or short clips to one message in the run thread.

        Files that are missing, empty or over the upload limit are skipped and reported back
        instead of failing the whole post; with nothing left to send the caption still goes
        out as text, so a capture problem never hides an update.
        """
        channel = self.channel_for(department)
        target = thread_id or channel
        posted: list[Path] = []
        skipped: list[str] = []
        for raw in paths:
            path = Path(raw)
            try:
                size = path.stat().st_size
            except OSError:
                skipped.append(f"{path.name} (missing)")
                continue
            if size <= 0:
                skipped.append(f"{path.name} (empty)")
                continue
            if size > UPLOAD_LIMIT:
                skipped.append(f"{path.name} (over {UPLOAD_LIMIT // (1024 * 1024)} MiB)")
                continue
            posted.append(path)

        if not posted:
            if not caption.strip():
                return {"channel_id": channel, "thread_id": thread_id, "message_ids": [],
                        "posted": [], "skipped": skipped}
            result = self.post_text(department, caption, thread_id=thread_id)
            return {**result, "posted": [], "skipped": skipped}

        upload = _multipart({"content": caption[:MESSAGE_LIMIT]}, posted)
        message = self.request("POST", f"/channels/{target}/messages", upload)
        return {
            "channel_id": channel,
            "thread_id": thread_id,
            "message_ids": [message.get("id")],
            "posted": [path.name for path in posted],
            "skipped": skipped,
        }


def _http_transport(token: str, *, timeout: int = 15) -> Transport:
    """Default transport. The token lives only in this closure's header."""

    def transport(method: str, path: str, payload: Any) -> tuple[int, bytes]:
        url = f"{API}{path}"
        headers = {"Authorization": f"Bot {token}", "User-Agent": "LeadHQ/1.0"}
        if isinstance(payload, Upload):
            data = payload.body
            headers["Content-Type"] = payload.content_type
        else:
            data = json.dumps(payload).encode("utf-8") if payload is not None else None
            headers["Content-Type"] = "application/json"
        request = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read()
        except (urllib.error.URLError, OSError) as exc:
            raise DiscordError(f"discord {method} {path} unreachable: {exc}") from exc

    return transport
