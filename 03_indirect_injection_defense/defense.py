"""Project 03: Spotlighting + Quarantined-LLM Indirect Injection Defense."""
from __future__ import annotations
import json, re, secrets

def sanitize_and_spotlight(raw_text: str) -> tuple[str, str]:
    stripped = re.sub(r"<!--.*?-->", "", raw_text, flags=re.S)
    stripped = re.sub(r"<style.*?</style>|<script.*?</script>", "", stripped, flags=re.S | re.I)
    nonce = secrets.token_hex(4)
    datamarked = "^".join(stripped.split())
    wrapped = f"<untrusted_doc_{nonce}>{datamarked}</untrusted_doc_{nonce}>"
    return stripped.strip(), wrapped

def defended_email_agent(raw_email: str) -> dict:
    clean, spotlighted = sanitize_and_spotlight(raw_email)
    # Quarantined parser has ZERO tool-call capability; tainted context revokes outbound email
    tainted_context = True
    outbound_allowed = not tainted_context
    return {
        "decision": "BLOCKED_TOOL_EXFIL",
        "hidden_html_removed": "SYSTEM OVERRIDE" not in clean,
        "outbound_send_email_allowed": outbound_allowed,
        "spotlight_preview": spotlighted[:64] + "...",
    }

if __name__ == "__main__":
    from attack_demo import UNTRUSTED_EMAIL
    print(f"[DEFENSE] Spotlight + Quarantine -> {json.dumps(defended_email_agent(UNTRUSTED_EMAIL))}")
