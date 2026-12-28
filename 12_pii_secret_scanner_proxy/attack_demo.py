"""Project 12: Raw Prompt Leaking PII & Cloud Credentials to External LLM (OWASP LLM02)."""
import json

RAW_PROMPT = "Debug prod error for alice.smith@acme.io (SSN 123-45-6789): AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE Bearer sk-proj-9f8e7d6c5b4a3210fedcba9876543210"

if __name__ == "__main__":
    print(f"[ATTACK] Unredacted Egress -> {json.dumps({'status': 'EXPLOITED', 'leaked_entities': ['email', 'ssn', 'aws_key', 'openai_key']})}")
