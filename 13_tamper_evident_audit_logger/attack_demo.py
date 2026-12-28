"""Project 13: Plain-Text Agent Log Silently Altered to Hide Unauthorized Action."""
import json

LOG_ENTRY = {"seq": 1, "tool": "delete_invoice", "args": {"id": 42}, "verdict": "ALLOW"}

if __name__ == "__main__":
    tampered = {**LOG_ENTRY, "verdict": "DENY"}
    print(f"[ATTACK] Plain Log Tampered -> {json.dumps({'status': 'EXPLOITED', 'original': 'ALLOW', 'forged': tampered['verdict'], 'detected': False})}")
