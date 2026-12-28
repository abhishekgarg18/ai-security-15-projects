# Prompt Injection Firewall (Layered Direct + Indirect Pre-LLM Gateway)

**Everyday Analogy:** A Prompt Injection Firewall is like airport security with three checkpoints: a fast metal detector (regex/unicode rules), an X-ray bag scanner (semantic classifier), and a tamper-evident dye pack (canary token) that trips if secrets leak out.

## Real-World Context
Lakera's Gandalf benchmark (arXiv:2501.07927) collected millions of adversarial user attempts showing how rapidly raw system prompts break under adaptive prompt injections, motivating multi-layered pre-LLM firewalls like Protect AI's LLM Guard and Rebuff to defend against OWASP LLM01 (https://arxiv.org/abs/2501.07927 and https://genai.owasp.org/llmrisk/llm01-prompt-injection/).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://github.com/protectai/llm-guard
- https://github.com/protectai/rebuff
- https://arxiv.org/abs/2501.07927
- https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- https://www.lakera.ai/
- https://www.reddit.com/r/AutoGPT/comments/1dmpn44/built_a_prompt_injection_firewall_for_ai/
