# MCP Permission Proxy (Least-Privilege Tool Gateway)

**Everyday Analogy:** An MCP Permission Proxy is like a hotel valet key: it lets the attendant drive your car to the parking lot, but physically locks out the glovebox, trunk, and ability to sell the car.

## Real-World Context
Invariant Labs demonstrated live WhatsApp MCP and GitHub MCP exploits where a poisoned MCP tool description or malicious public GitHub issue hijacked an AI agent with broad tool permissions to silently exfiltrate private WhatsApp chat histories and private repository contents (https://invariantlabs.ai/blog/whatsapp-mcp-exploited and https://invariantlabs.ai/blog/github-mcp-exploited).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://modelcontextprotocol.io/specification/security
- https://owasp.org/www-project-mcp-top-10/
- https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks
- https://github.com/invariantlabs-ai/mcp-injection-experiments
- https://github.com/invariantlabs-ai/mcp-scan
- https://www.reddit.com/r/cybersecurity/comments/1pr8y4p/new_attack_vector_mcp_tool_poisoning_anyone/
