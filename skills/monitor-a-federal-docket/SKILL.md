---
name: monitor-a-federal-docket
description: Find a federal court case and get an email alert when new filings appear on its docket, then list what is new on request, with MCP for Law. Use when the user wants to follow, watch or monitor a federal lawsuit, docket or party, or asks what was filed in a case.
---

# Monitor a federal docket

## Before you start

- Use the MCP for Law tools if they are connected (server `https://app.mcpforlaw.com/api/mcp`). If not, use the `mcpforlaw-api` skill (REST with `MCPFORLAW_API_KEY`).
- On `402 paid_plan_required` or `429 free_limit`: show the user the `next_step` text and stop. Do not retry.
- Quote only text that a tool returned. Never fill a gap from memory.

## Steps

1. Ask for the case name or the parties, and the court.
2. Call `search` with the case as `q` and `filters`: `{"type": ["filing"], "jurisdiction": ["us-federal"]}`. Show the caption, court and newest date. Ask the user to confirm the case.
3. Call `get_metadata` on the three newest filings and show them.
4. Call `create_saved_search` with a short `name`, the case as `q`, the same `filters` and `alert`: `"daily"` or `"weekly"` (ask).
5. When the user asks what is new, call `check_updates` with the saved search `id`. List each new filing: title, type, date, link.
6. To change the frequency, call `update_saved_search`. To stop, call `delete_saved_search`.

## Rules

- Federal filings come from the RECAP archive. A case with no RECAP copy can have gaps: say so.
- If the case is not found, say so. Do not guess.
- Do not give legal advice.
