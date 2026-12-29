# n8n Hybrid Triage and HITL Agent

Two n8n workflow blueprints demonstrating separation of concerns between deterministic code gates and agentic, human-in-the-loop (HITL) drafting:

1. **Hybrid Alert Triage (`workflows/wattpower-site-triage.json`):** Webhook ingress paired with a deterministic JavaScript gate that validates auth headers and required fields (`site_id`, `raw_note`), extracts thermal thresholds (`>= 55°C` -> `P1`), and returns explicit HTTP status codes (`401` / `400` / `200`) before any downstream LLM or notification call.
2. **Agentic RFQ Brief + HITL Gate (`workflows/wattpower-rfq-agent-hitl.json`):** Multi-step drafting workflow that detects commercial, SLA, or compliance claims and pauses at a `WAITING_HUMAN_APPROVAL` checkpoint before external release.

## Why Separate Code and Agentic Workflows?
- **Deterministic safety first:** Contract validation and threshold checks stay in code rather than relying on prompt consistency.
- **Controlled blast radius:** High-impact drafts require explicit human review before publishing.
- **Portable verification:** Reviewers can validate workflow JSON contracts locally or explore the interactive preview in `docs/`.

## Local Contract Check
    python3 scripts/verify_contracts.py

## GitHub Pages Preview
Enable **Pages** in repository **Settings -> Pages** using branch `main` and folder `/docs`.
