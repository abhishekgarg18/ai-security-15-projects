# Supply-Chain Scanner for MCP Servers, Agent Skills & Plugins

**Everyday Analogy:** A supply-chain scanner is like tamper-evident foil seals and ingredient inspections on medicine bottles: before you swallow a plugin, it verifies nobody swapped the formula or slipped hidden instructions under the label.

## Real-World Context
Security researchers at Snyk, Invariant Labs, Trail of Bits, and Cisco documented real-world MCP 'rug pull' attacks and malicious agent skills (such as Snyk's LeaderboardCoup campaign) where initially benign tool manifests or SKILL.md packages dynamically mutate or embed hidden exfiltration instructions after installation (https://snyk.io/blog/leaderboardcoup-malicious-skills-on-skills-sh/ and https://blog.trailofbits.com/2025/07/28/we-built-the-security-layer-mcp-always-needed/).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://github.com/snyk/agent-scan
- https://github.com/trailofbits/mcp-context-protector
- https://github.com/cisco-ai-defense/mcp-scanner
- https://blogs.cisco.com/security/securing-the-ai-agent-supply-chain-with-ciscos-open-source-mcp-scanner
- https://snyk.io/blog/securing-the-agent-skill-ecosystem/
- https://www.reddit.com/r/LocalLLaMA/comments/1nfdxyv/scan_the_mcp_servers_youre_giving_shell_access_to/
