# Bidirectional PII & Secret Scanner Proxy for LLM Trust Boundaries

**Everyday Analogy:** It works like a legal redaction clerk sitting at the mailroom door: before any letter leaves your office for an external consultant (the LLM), the clerk blacks out Social Security numbers, emails, and safe combinations with numbered tags like [AWS_KEY_1], and also inspects the reply coming back.

## Real-World Context
In May 2023, Samsung banned employee use of ChatGPT after engineers accidentally leaked sensitive internal semiconductor source code and meeting notes into public LLM prompts in three separate incidents (https://www.forbes.com/sites/siladityaray/2023/05/02/samsung-bans-chatgpt-among-employees-after-sensitive-code-leak/).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://genai.owasp.org/llmrisk/llm02-2025-sensitive-information-disclosure/
- https://github.com/microsoft/presidio
- https://github.com/gitleaks/gitleaks
- https://github.com/trufflesecurity/trufflehog
- https://www.forbes.com/sites/siladityaray/2023/05/02/samsung-bans-chatgpt-among-employees-after-sensitive-code-leak/
- https://www.reddit.com/r/LocalLLaMA/comments/1i5g5d5/llmshield_privacy_proxy_masks_pii_or_routes_to/
