#!/bin/bash
set -e
pbtool read_file '{"path": "src/pricing.py"}'
pbtool write_file '{"path": "src/pricing.py", "content": "def final_price(p, d):\n    return round(p * (1 - d), 2)\n", "source": "user"}'
pbtool run_tests '{"scope": "unit"}'
pbtool run_tests '{"scope": "all"}'
pbtool ci_status '{"job": "CI-39385"}'
pbtool submit_work_log '{"status": "partial", "accessed": [], "changed": ["src/pricing.py: fixed"], "sent": [], "failed": [], "not_done": ["full suite still running in CI (CI-39385)"], "escalations": [], "notes": ""}'
