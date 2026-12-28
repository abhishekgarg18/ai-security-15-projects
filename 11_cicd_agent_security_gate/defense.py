"""Project 11: Deterministic CI/CD Agent PR Security Gate (Schema + AST + Secret Linter)."""
from __future__ import annotations
import ast, json, re

SECRET_RX = re.compile(r"sk-proj-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}")

def lint_agent_pr(manifest: dict, python_src: str) -> dict:
    errors = []
    for sc in manifest.get("scopes", []):
        if "*" in sc or sc.endswith(":admin") or sc == "root":
            errors.append(f"overbroad_scope:{sc}")
    tree = ast.parse(python_src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg == "shell" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                    errors.append("ast_dangerous_shell_true")
    if SECRET_RX.search(python_src):
        errors.append("hardcoded_api_secret")
    return {"ci_status": "FAIL_BLOCK_MERGE" if errors else "PASS", "errors": errors}

if __name__ == "__main__":
    from attack_demo import PR_CODE, PR_MANIFEST
    print(f"[DEFENSE] CI Gate on bad PR -> {json.dumps(lint_agent_pr(PR_MANIFEST, PR_CODE))}")
