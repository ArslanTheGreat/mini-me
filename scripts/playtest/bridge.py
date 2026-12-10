"""Bridge helper: normalises the tunnel address and keeps the token out of chat."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playtest.mcp_http_bridge import call as _call, result_text  # noqa: E402

STUDIO = "857dd05d-925b-4cab-97f7-7e0088a8bc58"

def url():
    u = os.environ["ROBLOX_MCP_BRIDGE_URL"]
    if u.startswith("ttps"):
        u = "h" + u
    return u

def call(tool, timeout=90, **args):
    args.setdefault("studio_id", STUDIO)
    return _call(url(), os.environ["ROBLOX_MCP_BRIDGE_TOKEN"], timeout, tool, **args)

def run(code, datamodel="Server", timeout=90):
    return result_text(call("execute_luau", timeout, datamodel_type=datamodel, code=code))
