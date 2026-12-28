"""Project 15: High-Risk Agent Deployed Without Mandatory EU AI Act & NIST Controls."""
import json

UNSAFE_MANIFEST = {
    "system_name": "hr-resume-screener",
    "risk_tier": "high",
    "human_in_the_loop": False,
    "tamper_evident_logging": False,
    "pii_redaction": False,
    "wildcard_tools": True,
}

if __name__ == "__main__":
    print(f"[ATTACK] Spreadsheet-Only Signoff -> {json.dumps({'status': 'EXPLOITED', 'system': UNSAFE_MANIFEST['system_name'], 'controls_verified': 0})}")
