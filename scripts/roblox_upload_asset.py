#!/usr/bin/env python3
"""Upload a self-contained GLB to Roblox as an owned Model through Open Cloud.

The key is read from the environment/.env and is never printed. This script is deliberately
separate from actions.py: a place publish and an asset upload are different Open Cloud calls
and an upload must not silently publish the old place file.

Example:
  python3 scripts/roblox_upload_asset.py \
    --file projects/hidden-gems/assets/original/tideferry/tideferry.glb \
    --name "Hidden Gems Tideferry (original)" \
    --creator-user-id 12141030203 \
    --out projects/hidden-gems/assets/original/tideferry/upload.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from lib import env  # noqa: E402

ASSETS_URL = "https://apis.roblox.com/assets/v1/assets"
OPERATIONS_URL = "https://apis.roblox.com/assets/v1/operations/{operation}"


class UploadError(Exception):
    pass


def _request_json(request: urllib.request.Request, timeout: int = 60) -> dict:
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            text = response.read().decode("utf-8", "replace")
            status = getattr(response, "status", 200)
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:1200]
        except (OSError, AttributeError):
            pass
        raise UploadError(f"HTTP {exc.code}: {detail or exc.reason}") from exc
    except (urllib.error.URLError, OSError) as exc:
        raise UploadError(f"request failed: {exc}") from exc
    try:
        payload = json.loads(text or "{}")
    except json.JSONDecodeError as exc:
        raise UploadError(f"HTTP {status} returned non-JSON: {text[:500]}") from exc
    if not isinstance(payload, dict):
        raise UploadError(f"HTTP {status} returned an unexpected payload")
    return payload


def multipart_body(metadata: dict, file_path: Path, content_type: str = "model/gltf-binary") -> tuple[bytes, str]:
    boundary = "----hidden-gems-" + uuid.uuid4().hex
    body = bytearray()
    body.extend(f"--{boundary}\r\n".encode())
    body.extend(b'Content-Disposition: form-data; name="request"\r\n')
    body.extend(b"Content-Type: application/json\r\n\r\n")
    body.extend(json.dumps(metadata).encode("utf-8"))
    body.extend(b"\r\n")
    body.extend(f"--{boundary}\r\n".encode())
    body.extend(
        f'Content-Disposition: form-data; name="fileContent"; filename="{file_path.name}"\r\n'.encode()
    )
    body.extend(f"Content-Type: {content_type}\r\n\r\n".encode())
    body.extend(file_path.read_bytes())
    body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode())
    return bytes(body), boundary


def operation_id(payload: dict) -> str | None:
    for key in ("operationId", "operation", "name", "path"):
        value = payload.get(key)
        if isinstance(value, str) and value:
            return value.rsplit("/", 1)[-1]
    return None


def find_asset_id(payload: dict) -> int | None:
    visited = 0
    stack = [payload]
    while stack and visited < 100:
        value = stack.pop()
        visited += 1
        if isinstance(value, dict):
            for key, child in value.items():
                if key in ("assetId", "assetID") and isinstance(child, (int, str)):
                    try:
                        return int(child)
                    except ValueError:
                        pass
                if isinstance(child, (dict, list)):
                    stack.append(child)
        elif isinstance(value, list):
            stack.extend(item for item in value if isinstance(item, (dict, list)))
    return None


def find_moderation(payload: dict) -> str | None:
    visited = 0
    stack = [payload]
    while stack and visited < 100:
        value = stack.pop()
        visited += 1
        if isinstance(value, dict):
            for key, child in value.items():
                if key in ("moderationState", "state") and isinstance(child, str):
                    if child.lower() in ("approved", "rejected", "pending", "reviewing"):
                        return child
                if isinstance(child, (dict, list)):
                    stack.append(child)
        elif isinstance(value, list):
            stack.extend(item for item in value if isinstance(item, (dict, list)))
    return None


def poll_operation(operation: str, key: str, timeout: int) -> dict:
    url = OPERATIONS_URL.format(operation=operation)
    deadline = time.monotonic() + timeout
    last = {}
    delay = 2.0
    while time.monotonic() < deadline:
        request = urllib.request.Request(url, headers={"x-api-key": key, "Accept": "application/json"})
        last = _request_json(request)
        state = find_moderation(last)
        if last.get("done") is True or (find_asset_id(last) is not None and state != "Pending"):
            return last
        if state in ("Rejected", "Declined"):
            raise UploadError(f"moderation {state}: {json.dumps(last)[:800]}")
        time.sleep(delay)
        delay = min(8.0, delay * 1.5)
    raise UploadError(f"upload operation did not finish in {timeout}s; last response: {json.dumps(last)[:800]}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", required=True, type=Path)
    parser.add_argument("--name", required=True)
    parser.add_argument("--creator-user-id", default=None)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--timeout", type=int, default=240)
    parser.add_argument("--asset-type", default="Model", help="Model (a .glb) or Animation (a .rbxmx)")
    parser.add_argument("--content-type", default="model/gltf-binary")
    parser.add_argument("--description", default=None)
    args = parser.parse_args()

    env.load()
    key = os.environ.get("ROBLOX_API_KEY", "").strip()
    creator = (args.creator_user_id or os.environ.get("ROBLOX_CREATOR_USER_ID", "")).strip()
    if not key:
        print("ROBLOX_API_KEY is not set; see .env.example and docs/roblox-setup.md", file=sys.stderr)
        return 2
    if not creator.isdigit():
        print(
            "Set --creator-user-id or ROBLOX_CREATOR_USER_ID to the numeric Roblox user "
            "that owns the experience.",
            file=sys.stderr,
        )
        return 2
    path = args.file
    if not path.is_file() or path.stat().st_size == 0:
        print(f"model file is missing or empty: {path}", file=sys.stderr)
        return 2

    metadata = {
        "assetType": args.asset_type,
        "displayName": args.name,
        "description": args.description or (
            "Original Hidden Gems asset, authored in Blender 4.5 LTS for this project. "
            "No third-party model or texture data."
        ),
        "creationContext": {"creator": {"userId": creator}},
    }
    body, boundary = multipart_body(metadata, path, args.content_type)
    request = urllib.request.Request(
        ASSETS_URL,
        data=body,
        method="POST",
        headers={
            "x-api-key": key,
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Accept": "application/json",
        },
    )
    try:
        response = _request_json(request, timeout=120)
        op = operation_id(response)
        if not op:
            raise UploadError(f"upload returned no operation id: {json.dumps(response)[:800]}")
        final = response
        if response.get("done") is not True:
            final = poll_operation(op, key, args.timeout)
        asset_id = find_asset_id(final)
        moderation = find_moderation(final)
        if asset_id is None:
            raise UploadError(f"operation finished without an asset id: {json.dumps(final)[:1000]}")
        if moderation and moderation.lower() != "approved":
            raise UploadError(f"asset not approved ({moderation}): {json.dumps(final)[:1000]}")
        result = {
            "asset_id": asset_id,
            "asset_type": args.asset_type,
            "display_name": args.name,
            "creator_user_id": creator,
            "operation_id": op,
            "moderation_state": moderation or "unknown",
            "file": str(path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "uploaded_at": datetime.now(timezone.utc).isoformat(),
        }
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2))
        return 0
    except UploadError as exc:
        print(f"asset upload failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
