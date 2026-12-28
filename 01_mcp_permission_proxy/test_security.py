from attack_demo import TOOL_CALL, naive_mcp_dispatch
from defense import mcp_permission_proxy

def test_attack_succeeds_without_proxy():
    assert naive_mcp_dispatch(TOOL_CALL)["status"] == "EXPLOITED"

def test_proxy_blocks_destructive_tool_and_allows_readonly():
    assert mcp_permission_proxy("analyst_agent", TOOL_CALL)["decision"] == "BLOCKED"
    ok = mcp_permission_proxy("analyst_agent", {"params": {"name": "db_query_readonly", "arguments": {"query": "SELECT 1"}}})
    assert ok["decision"] == "ALLOWED"
