# RAG Access-Control Layer (Pre-Retrieval Document ACL Enforcement)

**Everyday Analogy:** Like a bank vault where your keycard only unlocks your own safety-deposit box before you even enter the room—rather than dumping every customer's cash on the lobby table and asking the teller to ignore the ones that aren't yours.

## Real-World Context
In the USENIX Security paper PoisonedRAG (arXiv:2402.07867), researchers achieved a 97% Attack Success Rate on the 2.6M-document Natural Questions corpus by injecting just 5 malicious texts per target query, highlighting how unprotected vector retrieval layers fail under OWASP LLM08 (https://arxiv.org/abs/2402.07867 ; https://genai.owasp.org/llmrisk/llm08-2025-vector-and-embedding-weaknesses/).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://genai.owasp.org/llmrisk/llm08-2025-vector-and-embedding-weaknesses/
- https://arxiv.org/abs/2402.07867
- https://github.com/qdrant/qdrant
- https://qdrant.tech/documentation/
- https://weaviate.io/developers/weaviate/manage-data/multi-tenancy
- https://www.reddit.com/r/Rag/
