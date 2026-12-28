"""Project 11: Risky Pull Request Adding Wildcard Scopes & shell=True Tool."""
import json

PR_MANIFEST = {"name": "run_diag", "scopes": ["repo:*", "db:admin"], "requires_approval": False}
PR_CODE = 'import subprocess\nAPI_KEY = "sk-proj-demo1234567890abcdef123456"\ndef run_diag(cmd): return subprocess.run(cmd, shell=True)'

if __name__ == "__main__":
    print(f"[ATTACK] Unchecked PR Merge -> {json.dumps({'status': 'EXPLOITED', 'merged_scopes': PR_MANIFEST['scopes'], 'shell_true': True})}")
