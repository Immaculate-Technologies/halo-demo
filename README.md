# HALO Demo

HALO Demo is a small public-facing demonstration of a governed tool-access flow.

This repository is intentionally a sanitized demo. It does not contain the private HALO codebase, production security logic, private architecture notes, credentials, local paths, customer data, or proprietary implementation details.

HALO stands for **Human-AI Layered Ops**. The full project is focused on governed local execution: the model can propose actions, but tool access is routed through explicit capability matching, governance checks, payload validation, and audit output.

## What this demo shows

The demo models a safe version of the flow:

1. A user goal is received.
2. A planner creates a structured plan.
3. A capability registry matches the task to available mock tools.
4. A gatekeeper decides whether the action is allowed, needs approval, or should be blocked.
5. A payload inspector checks the exact proposed action.
6. A dry-run executor reports what would happen without performing real browser, file-transfer, or shell actions.
7. An audit-style result is printed as JSON.

## Included mock capabilities

- MCP-style connector routing
- Browser interaction adapter
- File upload/download adapter
- PowerShell execution adapter
- Capability provisioning / matching
- Permission and validation flow
- Dry-run execution report

## What this demo will not do

This demo will not browse the internet, download files, upload files, run PowerShell commands, access credentials, modify your machine, or perform real automation. It only prints a dry-run result.

## Quick start

```bash
python -m halo_demo.main "check a browser page and download a report"
```

Example with a shell-related request:

```bash
python -m halo_demo.main "run a powershell command to list files"
```

Run tests:

```bash
python -m pytest
```

## Example output

```json
{
  "task": "check a browser page and download a report",
  "plan": {
    "capabilities": ["browser.mock", "file_transfer.mock"],
    "risk": "approval_required"
  },
  "decision": "approval_required",
  "validation": "passed",
  "execution": "dry_run_only"
}
```

## Project note

This public demo exists to show the kind of software work involved in HALO without exposing the private product. The private system is more complete and contains real implementation work around connectors, adapters, local execution control, and governed task routing.
