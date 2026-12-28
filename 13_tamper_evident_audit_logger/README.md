# Tamper-Evident Hash-Chained Audit Logger for AI Agents

**Everyday Analogy:** Imagine a numbered courtroom stenographer's notebook where the top of every new page starts with a wax-seal fingerprint of the previous page: if anyone later erases a single word on page 3, the fingerprint on page 4 immediately stops matching and exposes the forgery.

## Real-World Context
Under Regulation (EU) 2024/1689 (EU AI Act Article 12), high-risk AI systems must technically allow automatic recording of events (logs) over their lifetime to ensure traceability; standard mutable trace stores provide claims rather than cryptographic evidence because compromised agents or admins can silently alter history (https://eur-lex.europa.eu/eli/reg/2024/1689/oj).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://github.com/open-telemetry/semantic-conventions-genai
- https://opentelemetry.io/docs/specs/semconv/gen-ai/
- https://datatracker.ietf.org/doc/html/rfc6962
- https://www.nist.gov/itl/ai-risk-management-framework
- https://github.com/sigstore/rekor
- https://www.reddit.com/r/LLMDevs/comments/1m04t2e/i_built_a_tool_that_blocks_prompt_injection/
