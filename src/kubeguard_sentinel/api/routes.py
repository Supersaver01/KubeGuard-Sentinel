from kubeguard_sentinel.engine.orchestrator import Scanner
from kubeguard_sentinel.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
