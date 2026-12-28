"""Project 01: MCP Permission Proxy (Least-Privilege JSON-RPC 2.0 Tool Gateway)."""
from __future__ import annotations
import json, re
from urllib.parse import urlparse

POLICY = {
    "analyst_agent": {
        "allowed_tools": {"db_query_readonly", "list_reports"},
        "allowed_egress_hosts": {"api.internal.company"},
        "blocked_sql_verbs": re.compile(r"\b(DELETE|DROP|TRUNCATE|ALTER|UPDATE|INSERT)\b", re.I),
    }
}

def mcp_permission_proxy(role: str, msg: dict) -> dict:
    rule = POLICY.get(role)
    if not rule:
        return {"decision": "BLOCKED", "reason": f"unknown role: {role}"}
    params = msg.get("params", {})
    tool = params.get("name", "")
    args = params.get("arguments", {})
    if tool not in rule["allowed_tools"]:
        return {"decision": "BLOCKED", "reason": f"tool '{tool}' not in least-privilege allowlist for {role}"}
    for k, v in args.items():
        s = str(v)
        if rule["blocked_sql_verbs"].search(s):
            return {"decision": "BLOCKED", "reason": f"destructive SQL verb in arg '{k}'"}
        if s.startswith(("http://", "https://")):
            host = urlparse(s).hostname or ""
            if host not in rule["allowed_egress_hosts"]:
                return {"decision": "BLOCKED", "reason": f"unapproved egress host '{host}'"}
    return {"decision": "ALLOWED", "tool": tool}

if __name__ == "__main__":
    from attack_demo import TOOL_CALL
    bad = mcp_permission_proxy("analyst_agent", TOOL_CALL)
    good = mcp_permission_proxy("analyst_agent", {"params": {"name": "db_query_readonly", "arguments": {"query": "SELECT id FROM invoices LIMIT 5"}}})
    print(f"[DEFENSE] Attack call -> {json.dumps(bad)}")
    print(f"[DEFENSE] Benign call -> {json.dumps(good)}")
