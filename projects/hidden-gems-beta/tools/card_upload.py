"""Put the finished painted cards into the game, one girl at a time.

Pass 114. Only the 22 girls whose painted card is finished are handled here. The other 21 keep the drawn plate.

What it does, in order:
  1. checks every file in `research/cards/game/<id>.jpg`: exists, is a JPEG, is 512 by 512;
  2. prints one line per girl, so it is plain which pictures are ready and which are not;
  3. with `--upload` and a Roblox Open Cloud key, uploads each ready picture as an Image asset, waits for the
     operation, and writes the returned id into `src/shared/CardArt.luau` (CardArt.ART);
  4. without a key, or with a failed upload, it stops and says what is missing. It never writes a fake id.

Usage:
    python3 tools/card_upload.py                 # check only, no network
    python3 tools/card_upload.py --upload        # needs ROBLOX_OPEN_CLOUD_KEY in the environment
    python3 tools/card_upload.py --upload --only mica bree
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "research" / "cards" / "game"
CARDART = Path(__file__).resolve().parents[1] / "src" / "shared" / "CardArt.luau"
ASSETS_API = "https://apis.roblox.com/assets/v1/assets"
OPERATIONS_API = "https://apis.roblox.com/assets/v1/operations/"
WANT_SIZE = (512, 512)


def pending_ids() -> list[str]:
    """The 22 finished girls, read from CardArt.luau so the list has one home."""
    text = CARDART.read_text(encoding="utf-8")
    block = text[text.index("CardArt.PENDING = {"):]
    block = block[: block.index("}")]
    return re.findall(r'"([a-z]+)"', block)


def image_size(path: Path) -> tuple[int, int] | None:
    try:
        from PIL import Image
    except ImportError:
        return None
    with Image.open(path) as im:
        return im.size


def check(ids: list[str]) -> list[dict]:
    rows = []
    for girl in ids:
        path = CARDS / (girl + ".jpg")
        row = {"id": girl, "path": path, "ok": False, "note": ""}
        if not path.exists():
            row["note"] = "missing"
        elif not path.read_bytes()[:2] == b"\xff\xd8":
            row["note"] = "not a JPEG"
        else:
            size = image_size(path)
            if size is None:
                row["note"] = "no PIL to read the size"
            elif size != WANT_SIZE:
                row["note"] = f"{size[0]}x{size[1]}, want {WANT_SIZE[0]}x{WANT_SIZE[1]}"
            else:
                row["ok"] = True
                row["note"] = f"{size[0]}x{size[1]} ok"
        rows.append(row)
    return rows


def upload_one(path: Path, name: str, key: str) -> int:
    """Upload one picture as an Image asset and return its id. Raises on any failure."""
    boundary = "----hgcard" + str(int(time.time() * 1000))
    meta = json.dumps({
        "assetType": "Image",
        "displayName": name,
        "description": "Hidden Gems painted card",
        "creationContext": {"creator": {"userId": os.environ.get("ROBLOX_CREATOR_USER_ID", "")}},
    })
    body = b""
    body += ("--" + boundary + "\r\nContent-Disposition: form-data; name=\"request\"\r\n"
             "Content-Type: application/json\r\n\r\n" + meta + "\r\n").encode()
    body += ("--" + boundary + "\r\nContent-Disposition: form-data; name=\"fileContent\"; "
             "filename=\"" + path.name + "\"\r\nContent-Type: image/jpeg\r\n\r\n").encode()
    body += path.read_bytes() + b"\r\n"
    body += ("--" + boundary + "--\r\n").encode()
    req = urllib.request.Request(ASSETS_API, data=body, method="POST")
    req.add_header("x-api-key", key)
    req.add_header("Content-Type", "multipart/form-data; boundary=" + boundary)
    with urllib.request.urlopen(req, timeout=120) as r:
        answer = json.loads(r.read().decode())
    op = answer.get("path") or answer.get("operationId")
    if not op:
        raise RuntimeError("no operation in the reply: " + json.dumps(answer)[:200])
    # wait for the operation to finish
    for _ in range(40):
        time.sleep(3)
        get = urllib.request.Request(OPERATIONS_API + str(op).split("/")[-1])
        get.add_header("x-api-key", key)
        with urllib.request.urlopen(get, timeout=60) as r:
            state = json.loads(r.read().decode())
        if state.get("done"):
            result = state.get("response") or {}
            asset = str(result.get("assetId") or "")
            if not asset:
                raise RuntimeError("operation done without an assetId: " + json.dumps(state)[:200])
            return int(asset)
    raise TimeoutError("the upload operation did not finish in 2 minutes")


def write_id(girl: str, asset_id: int) -> bool:
    """Write one id into CardArt.ART, leaving every other line as it is."""
    text = CARDART.read_text(encoding="utf-8")
    pattern = re.compile(r"\b" + girl + r" = \d+")
    if not pattern.search(text):
        return False
    CARDART.write_text(pattern.sub(f"{girl} = {asset_id}", text, count=1), encoding="utf-8")
    return True


def main() -> int:
    want_upload = "--upload" in sys.argv
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1:]
    ids = pending_ids()
    if only:
        ids = [i for i in ids if i in only]

    print(f"finished girls: {len(pending_ids())}; checking {len(ids)}")
    rows = check(ids)
    ready = [r for r in rows if r["ok"]]
    print(f"{'girl':8} {'file':34} {'status'}")
    for r in rows:
        print(f"{r['id']:8} {str(r['path'].relative_to(ROOT)):34} {r['note']}")
    print(f"ready: {len(ready)} of {len(rows)}")

    if not want_upload:
        print("check only. Add --upload with ROBLOX_OPEN_CLOUD_KEY to put them in the game.")
        return 0 if len(ready) == len(rows) else 2

    key = os.environ.get("ROBLOX_OPEN_CLOUD_KEY") or os.environ.get("ROBLOX_API_KEY")
    if not key:
        print("BLOCKED: no ROBLOX_OPEN_CLOUD_KEY in the environment, so nothing was uploaded.")
        print("Ask Master for an Open Cloud key with the assets write permission, then set it as a project secret.")
        return 3
    if not os.environ.get("ROBLOX_CREATOR_USER_ID"):
        print("BLOCKED: ROBLOX_CREATOR_USER_ID is not set; the upload needs the account that owns the place.")
        return 3

    done = 0
    for r in ready:
        try:
            asset = upload_one(r["path"], r["id"] + " card", key)
        except urllib.error.HTTPError as e:
            print(f"BLOCKED on {r['id']}: HTTP {e.code} {e.read()[:200].decode(errors='replace')}")
            break
        except Exception as e:  # noqa: BLE001 - report the real reason, never a fake id
            print(f"BLOCKED on {r['id']}: {type(e).__name__}: {e}")
            break
        if write_id(r["id"], asset):
            done += 1
            print(f"uploaded {r['id']}: {asset}")
    print(f"uploaded and wired: {done}")
    return 0 if done == len(ready) else 4


if __name__ == "__main__":
    sys.exit(main())
