# Policy-as-Code AI Compliance Mapper (NIST AI RMF, AI 600-1 & EU AI Act)

**Everyday Analogy:** Think of it as an automated building-code inspector for your AI agent's blueprint: instead of a lawyer spending weeks highlighting a 100-page PDF, you feed the agent's real YAML wiring diagram into a rule engine that instantly checks which fire exits (human oversight), security cameras (tamper-evident logs), and locks (least privilege) pass or fail EU AI Act and NIST codes.

## Real-World Context
Regulation (EU) 2024/1689 (the EU AI Act) established binding obligations for high-risk AI systems covering risk management (Article 9), data governance (Article 10), automatic logging (Article 12), and human oversight (Article 14), alongside NIST's Generative AI Profile (NIST AI 600-1) extending NIST AI RMF 1.0 (https://eur-lex.europa.eu/eli/reg/2024/1689/oj and https://www.nist.gov/itl/ai-resource-center/publications/nist-ai-600-1-artificial-intelligence-risk-management-framework).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://www.nist.gov/itl/ai-risk-management-framework
- https://www.nist.gov/itl/ai-resource-center/publications/nist-ai-600-1-artificial-intelligence-risk-management-framework
- https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- https://github.com/open-policy-agent/opa
- https://github.com/usnistgov/OSCAL
- https://www.reddit.com/r/cybersecurity/comments/1iohhl0/so_what_is_considered_the_best_ai_compliance/
