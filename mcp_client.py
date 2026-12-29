import json
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_MCP_URL = "https://axiom-node-2-production.up.railway.app/x402/mcp"

def mcp_rpc(method: str, params: Optional[Dict[str, Any]] = None, mcp_url: str = DEFAULT_MCP_URL, x_payment: Optional[str] = None, req_id: int = 1, timeout: int = 15) -> Dict[str, Any]:
    payload: Dict[str, Any] = {"jsonrpc": "2.0", "id": req_id, "method": method}
    if params is not None:
        payload["params"] = params
    hdrs = {"Content-Type": "application/json", "User-Agent": "AxiomMCPClient/1.0"}
    if x_payment:
        hdrs["X-Payment"] = x_payment
    req = urllib.request.Request(mcp_url, data=json.dumps(payload).encode("utf-8"), headers=hdrs, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {"status": resp.status, "body": json.loads(resp.read().decode("utf-8") or "{}")}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = {"raw": raw}
        return {"status": exc.code, "body": parsed}

def list_tools(mcp_url: str = DEFAULT_MCP_URL) -> Dict[str, Any]:
    return mcp_rpc("tools/list", mcp_url=mcp_url)

def call_tool(name: str, arguments: Dict[str, Any], x_payment: Optional[str] = None, mcp_url: str = DEFAULT_MCP_URL) -> Dict[str, Any]:
    return mcp_rpc("tools/call", params={"name": name, "arguments": arguments}, x_payment=x_payment, mcp_url=mcp_url)
