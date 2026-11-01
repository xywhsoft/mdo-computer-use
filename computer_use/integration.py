"""Exercise the actual application APIs without a proxy or alternate MCP client."""
from __future__ import annotations

import time



def wait_operation(app, operation: dict, timeout: float = 35) -> dict:
    deadline = time.monotonic() + timeout
    current = operation
    while not current.get("terminal"):
        if time.monotonic() >= deadline:
            raise RuntimeError(f"Operation {operation['kind']} exceeded its validation deadline")
        time.sleep(.1)
        current = app.request("/api/v1/operations/" + current["id"])["data"]
    if current.get("state") != "succeeded":
        raise RuntimeError(f"Operation failed: {current.get('error_code')} {current.get('message')}")
    return current


def probe(app) -> dict:
    try:
        operation = app.request("/api/v1/mcp/cua-driver/refresh", "POST")["data"]
        finished = wait_operation(app, operation)
        catalog = app.request("/api/v1/mcp")["data"]
        server = next(item for item in catalog["items"] if item["id"] == "cua-driver")
        if not server["connected"] or not server["tools_discovered"] or not server["discovered_tool_count"]:
            raise RuntimeError("Cua tools were not published by the actual mdo runtime")
        return {"protocol_version": server["protocol_version"],
                "tools": server["discovered_tool_count"],
                "requests_completed": server["requests_completed"],
                "refresh_state": finished["state"], "connected": server["connected"]}
    finally:
        disconnected = app.request("/api/v1/mcp/cua-driver/disconnect", "POST")["data"]
        if disconnected["connected"]:
            raise RuntimeError("mdo did not disconnect its Cua transport")



