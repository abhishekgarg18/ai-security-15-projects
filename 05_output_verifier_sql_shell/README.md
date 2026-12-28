# Output Verifier for Agent-Generated SQL & Shell Commands

**Everyday Analogy:** An AST Output Verifier is like a structural engineer reviewing an AI architect's blueprint before construction starts: instead of skimming the text for scary words, it inspects every beam and pipe in the actual structural diagram and rejects any hidden demolition charge.

## Real-World Context
OWASP LLM05:2025 (Improper Output Handling) warns that passing unvalidated LLM-generated SQL or shell commands directly to database drivers or OS shells leads directly to destructive data loss and Remote Code Execution (RCE), which engineering teams mitigate using AST parsers like SQLGlot and Bandit rather than brittle regex filters (https://genai.owasp.org/llmrisk/llm05-improper-output-handling/ and https://github.com/tobymao/sqlglot).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://genai.owasp.org/llmrisk/llm05-improper-output-handling/
- https://github.com/tobymao/sqlglot
- https://github.com/PyCQA/bandit
- https://www.reddit.com/r/LLMDevs/comments/1i2y5t7/prompt_injection_validation_for_texttosql_llm/
- https://www.reddit.com/r/AskProgramming/comments/1cs307c/sql_agent_validation/
