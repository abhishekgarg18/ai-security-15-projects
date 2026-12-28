from attack_demo import PR_CODE, PR_MANIFEST
from defense import lint_agent_pr

def test_ci_gate_blocks_wildcard_shell_and_secret():
    rep = lint_agent_pr(PR_MANIFEST, PR_CODE)
    assert rep["ci_status"] == "FAIL_BLOCK_MERGE"
    assert "ast_dangerous_shell_true" in rep["errors"]
    assert "hardcoded_api_secret" in rep["errors"]
    clean = lint_agent_pr({"name": "read_logs", "scopes": ["logs:read"]}, "def read_logs(): return []")
    assert clean["ci_status"] == "PASS"
