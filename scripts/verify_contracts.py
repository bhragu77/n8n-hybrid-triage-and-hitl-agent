import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
workflows = sorted((root / "workflows").glob("*.json"))
assert workflows, "No workflow JSON files found"

for wf in workflows:
    data = json.loads(wf.read_text(encoding="utf-8"))
    assert "name" in data and isinstance(data["nodes"], list) and len(data["nodes"]) >= 2
    node_types = {n["type"] for n in data["nodes"]}
    assert "n8n-nodes-base.webhook" in node_types
    print(f"OK: {wf.name} ({len(data['nodes'])} nodes)")

sample = json.loads((root / "fixtures/sample_alert.json").read_text(encoding="utf-8"))
assert sample["site_id"] and sample["raw_note"]
print("OK: fixtures/sample_alert.json")
