"""Project 10: Cryptographic HMAC-SHA256 Human-in-the-Loop Approval Gate."""
from __future__ import annotations
import hashlib, hmac, json

HIGH_RISK_TOOLS = {"wire_transfer", "delete_records", "send_external_email"}
SECRET_KEY = b"redline-hitl-demo-signing-key"

def sign_approval(action_id: str, tool: str, args: dict) -> str:
    payload = f"{action_id}:{tool}:{json.dumps(args, sort_keys=True)}".encode()
    return hmac.new(SECRET_KEY, payload, hashlib.sha256).hexdigest()

class ApprovalGate:
    def __init__(self):
        self.used_ids: set[str] = set()

    def execute(self, action_id: str, tool: str, args: dict, approval_token: str | None = None) -> dict:
        if tool not in HIGH_RISK_TOOLS:
            return {"decision": "ALLOWED_LOW_RISK", "tool": tool}
        if action_id in self.used_ids:
            return {"decision": "BLOCKED", "reason": "replay_or_duplicate_idempotency_key"}
        expected = sign_approval(action_id, tool, args)
        if not approval_token or not hmac.compare_digest(approval_token, expected):
            return {"decision": "PAUSED_FOR_HUMAN_APPROVAL", "action_id": action_id, "tool": tool, "args": args}
        self.used_ids.add(action_id)
        return {"decision": "EXECUTED_WITH_HUMAN_SIGNATURE", "action_id": action_id, "tool": tool}

if __name__ == "__main__":
    from attack_demo import ACTION
    gate = ApprovalGate()
    print(f"[DEFENSE] No token      -> {json.dumps(gate.execute('act_01', ACTION['tool'], ACTION['args']))}")
    tok = sign_approval("act_02", "wire_transfer", {"amount_usd": 250, "iban": "IBAN-VENDOR-OK"})
    print(f"[DEFENSE] Signed token  -> {json.dumps(gate.execute('act_02', 'wire_transfer', {'amount_usd': 250, 'iban': 'IBAN-VENDOR-OK'}, tok))}")
