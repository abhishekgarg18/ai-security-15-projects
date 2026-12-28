# CI/CD Security Gate for AI Agent Tool Schemas & Permissions

**Everyday Analogy:** Think of a CI/CD agent security gate like airport TSA baggage screening for a new employee's toolbelt: before any pull request lets an AI agent board production, the scanner automatically rejects master keys (wildcard '*' scopes), unguarded blowtorches (unsandboxed shell tools), and sticky notes with passwords (hardcoded API keys).

## Real-World Context
In 2025, Aikido Security disclosed 'PromptPwnd' vulnerabilities across GitHub Actions workflows running AI coding agents (Claude Code, Gemini CLI, GitHub Copilot), where indirect prompt injections in PR titles or issue comments abused over-privileged shell/repo tools to exfiltrate CI secrets; similarly, Invariant Labs demonstrated private repository exfiltration via an over-scoped GitHub MCP server (https://www.aikido.dev/blog/promptpwnd-prompt-injection-vulnerabilities-in-github-actions-using-ai-agents and https://invariantlabs.ai/blog/github-mcp-exploited-accessing-private-repositories-via-mcp).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://genai.owasp.org/llmrisk/llm06-2025-excessive-agency/
- https://github.com/promptfoo/promptfoo
- https://github.com/semgrep/semgrep
- https://www.promptfoo.dev/docs/integrations/github-action/
- https://www.aikido.dev/blog/promptpwnd-prompt-injection-vulnerabilities-in-github-actions-using-ai-agents
- https://www.reddit.com/r/cybersecurity/comments/1p5u5h3/building_a_security_scanner_for_llm_apps/
