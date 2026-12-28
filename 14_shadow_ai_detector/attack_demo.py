"""Project 14: Unmonitored Corporate Network Sending Data to Unsanctioned LLM APIs."""
import json

PROXY_LOGS = [
    {"host": "dev-mac-14", "domain": "corp-azure-openai.internal", "path": "/openai/deployments", "ua": "corp-sdk/1.0", "bytes": 4200},
    {"host": "dev-mac-14", "domain": "api.deepseek.com", "path": "/v1/chat/completions", "ua": "openai-python/1.55", "bytes": 184000},
    {"host": "mktg-laptop-09", "domain": "api.groq.com", "path": "/openai/v1/chat/completions", "ua": "curl/8.4", "bytes": 62000},
]

if __name__ == "__main__":
    print(f"[ATTACK] Unmonitored Egress -> {json.dumps({'status': 'EXPLOITED', 'unsanctioned_events': 2, 'bytes_exfiltrated': 246000})}")
