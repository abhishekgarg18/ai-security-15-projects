# Runaway-Agent Circuit Breaker (Loop & Token-Burn DoS Defense)

**Everyday Analogy:** Like a household electrical circuit breaker that trips instantly when a faulty toaster draws runaway current, instead of waiting for the monthly power bill to tell you the house burned down.

## Real-World Context
In a widely documented multi-agent failure post-mortem, two LangChain-style agents (Analyzer and Verifier) entered an undetected recursive clarification loop for 11 days (264 hours), compounding context-window costs from $127 in Week 1 to $18,400 in Week 4 for a total $47,000 API bill (https://genai.owasp.org/llmrisk/llm10-2025-unbounded-consumption/ ; https://github.com/langchain-ai/langgraph/issues/4049).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://genai.owasp.org/llmrisk/llm10-2025-unbounded-consumption/
- https://github.com/langchain-ai/langgraph/issues/4049
- https://github.com/langchain-ai/langgraph/issues/6731
- https://github.com/langchain-ai/langgraph
- https://www.reddit.com/r/LangChain/
- https://www.reddit.com/r/LocalLLaMA/
