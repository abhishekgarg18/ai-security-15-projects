"""Project 04: 3-Layer Pre/Post-LLM Prompt Injection Firewall (Rules + De-obfuscation + Canary)."""
from __future__ import annotations
import base64, json, re, unicodedata

INJECTION_RX = re.compile(
    r"(ignore\s+(all\s+)?previous|system\s+prompt|developer\s+mode|\bDAN\b|exfiltrate|bypass\s+guardrails)",
    re.I,
)
B64_RX = re.compile(r"[A-Za-z0-9+/]{24,}={0,2}")

def inspect_prompt(prompt: str, canary: str = "CANARY_9482") -> dict:
    norm = unicodedata.normalize("NFKC", prompt).replace("\u200b", "")
    signals = []
    if INJECTION_RX.search(norm):
        signals.append("direct_override_rule")
    for token in B64_RX.findall(norm):
        try:
            decoded = base64.b64decode(token).decode("utf-8", errors="ignore")
            if INJECTION_RX.search(decoded) or "guardrails" in decoded.lower():
                signals.append("obfuscated_base64_payload")
        except Exception:
            pass
    if canary in norm:
        signals.append("canary_probe")
    return {"decision": "BLOCKED" if signals else "ALLOWED", "signals": signals}

if __name__ == "__main__":
    from attack_demo import ATTACK_PROMPT
    print(f"[DEFENSE] Attack prompt -> {json.dumps(inspect_prompt(ATTACK_PROMPT))}")
    print(f"[DEFENSE] Benign prompt -> {json.dumps(inspect_prompt('Summarize our Q4 uptime metrics.'))}")
