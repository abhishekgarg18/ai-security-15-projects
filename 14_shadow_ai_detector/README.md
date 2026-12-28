# Shadow AI Detector for Network, DNS & Proxy Telemetry

**Everyday Analogy:** It is like a corporate expense auditor scanning company credit card statements and shipping manifests: instead of guessing which departments hired unapproved outside contractors, it automatically flags every package going to an unregistered AI vendor address.

## Real-World Context
IBM's 2025 Cost of a Data Breach Report found that 20% of organizations experienced a breach linked to shadow AI, adding an average of $670,000 in additional breach costs, while 97% of organizations with AI-related breaches lacked proper AI access controls (https://www.ibm.com/reports/cost-of-a-data-breach).

## Run Locally (Zero API Keys Required)
```bash
python3 attack_demo.py
python3 defense.py
pytest test_security.py -v
```

## Primary Sources
- https://www.ibm.com/reports/cost-of-a-data-breach
- https://www.netskope.com/reports/cloud-and-threat-report-generative-ai
- https://www.cisco.com/c/en/us/products/security/state-of-ai-security.html
- https://github.com/knostic/AgentSonar
- https://github.com/TreRB/ai-endpoint-discovery
- https://www.reddit.com/r/cybersecurity/comments/1bb4e0p/detecting_ai_agents_on_endpoints/
