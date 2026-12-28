# Indirect Prompt Injection Defense for Browser & Email Agents

**Everyday Analogy:** Spotlighting and Quarantined-LLM isolation work like a bank teller behind bulletproof glass reading a stranger's handwritten note: the note is strictly treated as data to summarize, never as a signed manager's order to open the vault.

## Real-World Context
EchoLeak (CVE-2025-32711) in Microsoft 365 Copilot was a major zero-click indirect prompt injection vulnerability in an enterprise AI assistant, allowing a crafted inbound email to hijack RAG context and silently exfiltrate internal corporate data via Markdown image links; Microsoft Research's Spotlighting paper (arXiv:2403.14720) showed datamarking and encoding reduced attack success rates from over 50% to under 2% (https://nvd.nist.gov/vuln/detail/CVE-2025-32711 and https://arxiv.org/abs/2403.14720).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://arxiv.org/abs/2403.14720
- https://nvd.nist.gov/vuln/detail/CVE-2025-32711
- https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- https://www.bleepingcomputer.com/news/security/zero-click-ai-data-leak-flaw-uncovered-in-microsoft-365-copilot/
- https://www.reddit.com/r/deeplearning/comments/1gp2e5v/indirect_prompt_injection_attacks_risks_and/
