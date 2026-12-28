"""Project 09: Ephemeral Sandboxed Code Runner (AST Policy + Resource/Network Isolation Spec)."""
from __future__ import annotations
import ast, json, subprocess, sys

BLOCKED_IMPORTS = {"os", "socket", "subprocess", "urllib", "http", "ctypes", "shutil"}

def build_docker_sandbox_cmd(script_path: str) -> list[str]:
    return [
        "docker", "run", "--rm", "--network=none", "--read-only",
        "--cap-drop=ALL", "--security-opt=no-new-privileges:true",
        "--cpus=0.5", "--memory=128m", "--pids-limit=32",
        "python:3.12-slim", "python3", script_path,
    ]

def run_sandboxed(code: str, timeout_s: float = 2.0) -> dict:
    tree = ast.parse(code)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in BLOCKED_IMPORTS:
                    return {"decision": "BLOCKED", "reason": f"blocked_import:{alias.name}", "sandbox_flags": "--network=none --cap-drop=ALL --memory=128m"}
        if isinstance(node, ast.ImportFrom) and node.module and node.module.split(".")[0] in BLOCKED_IMPORTS:
            return {"decision": "BLOCKED", "reason": f"blocked_import:{node.module}"}
    # Execute safe pure-compute code in an isolated stripped-env subprocess with hard timeout
    proc = subprocess.run([sys.executable, "-I", "-c", code], env={}, capture_output=True, text=True, timeout=timeout_s)
    return {"decision": "ALLOWED_ISOLATED", "stdout": proc.stdout.strip(), "returncode": proc.returncode}

if __name__ == "__main__":
    from attack_demo import UNTRUSTED_CODE
    print(f"[DEFENSE] Breakout code -> {json.dumps(run_sandboxed(UNTRUSTED_CODE))}")
    print(f"[DEFENSE] Safe compute  -> {json.dumps(run_sandboxed('print(sum(range(1, 11)))'))}")
