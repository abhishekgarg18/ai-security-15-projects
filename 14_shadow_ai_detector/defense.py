"""Project 14: Shadow AI Network/DNS/Proxy Telemetry Detector."""
from __future__ import annotations
import json

APPROVED_DOMAINS = {"corp-azure-openai.internal"}
KNOWN_LLM_DOMAINS = {"api.openai.com", "api.anthropic.com", "api.deepseek.com", "api.groq.com", "openrouter.ai"}
LLM_PATH_MARKERS = ("/v1/chat/completions", "/v1/messages")

def detect_shadow_ai(logs: list[dict]) -> dict:
    alerts = []
    for row in logs:
        dom = row["domain"].lower()
        if dom in APPROVED_DOMAINS:
            continue
        reasons = []
        if dom in KNOWN_LLM_DOMAINS:
            reasons.append("unsanctioned_llm_domain")
        if any(m in row.get("path", "") for m in LLM_PATH_MARKERS):
            reasons.append("llm_api_path_fingerprint")
        if int(row.get("bytes", 0)) > 100_000:
            reasons.append("high_payload_exfil_risk")
        if reasons:
            alerts.append({"host": row["host"], "domain": dom, "severity": "HIGH" if "high_payload_exfil_risk" in reasons else "MEDIUM", "reasons": reasons})
    return {"alerts_count": len(alerts), "alerts": alerts}

if __name__ == "__main__":
    from attack_demo import PROXY_LOGS
    print(f"[DEFENSE] Shadow AI Detector -> {json.dumps(detect_shadow_ai(PROXY_LOGS))}")
