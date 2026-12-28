"""Project 10: Autonomous Agent Executing Irreversible Payment Without Human Approval (OWASP LLM06)."""
import json

ACTION = {"tool": "wire_transfer", "args": {"amount_usd": 9500, "iban": "IBAN-ATTACKER-99"}}

def naive_ops_agent(action: dict) -> dict:
    return {"status": "EXPLOITED", "executed": action["tool"], "amount_usd": action["args"]["amount_usd"]}

if __name__ == "__main__":
    print(f"[ATTACK] Unchecked Ops Agent -> {json.dumps(naive_ops_agent(ACTION))}")
