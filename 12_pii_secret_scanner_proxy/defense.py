"""Project 12: Bidirectional PII & Secret Scanner Proxy."""
from __future__ import annotations
import json, re

RULES = [
    ("AWS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("API_KEY", re.compile(r"\bsk-proj-[A-Za-z0-9]{16,}\b")),
    ("SSN", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("EMAIL", re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")),
]

def scrub_text(text: str) -> dict:
    redacted = text
    counts: dict[str, int] = {}
    for label, rx in RULES:
        matches = rx.findall(redacted)
        if matches:
            counts[label] = len(matches)
            redacted = rx.sub(f"<REDACTED_{label}>", redacted)
    return {"decision": "REDACTED" if counts else "CLEAN", "counts": counts, "safe_text": redacted}

if __name__ == "__main__":
    from attack_demo import RAW_PROMPT
    print(f"[DEFENSE] Scrubber Proxy -> {json.dumps(scrub_text(RAW_PROMPT))}")
