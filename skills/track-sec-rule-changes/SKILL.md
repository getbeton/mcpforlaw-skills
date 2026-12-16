---
name: track-sec-rule-changes
description: Show what changed in an SEC rule or any CFR section between two dates - the versions, a line diff and the Federal Register notices - and set an alert for the next change, with MCP for Law. Use when the user asks what changed in a regulation, for the history or amendments of a rule, or wants to watch a rule.
---

# Track changes to an SEC rule

## Before you start

- Use the MCP for Law tools if they are connected (server `https://app.mcpforlaw.com/api/mcp`). If not, use the `mcpforlaw-api` skill (REST with `MCPFORLAW_API_KEY`).
- On `402 paid_plan_required` or `429 free_limit`: show the user the `next_step` text and stop. Do not retry.
- Quote only text that a tool returned. Never fill a gap from memory.

## Steps

1. Get the section: `resolve_citation` with the citation (`17 CFR 240.10b-5`). If the user gave words, call `search` with `filters`: `{"type": ["regulation"], "issuer": ["us-federal-sec"]}`.
2. Call `get_versions` with `{"id": "<document id>"}` to list the versions and their dates.
3. Call `get_versions` with `{"id": "<id>", "from": "<date 1>", "to": "<date 2>"}` for the line diff. An empty diff means that the text did not change: say so.
4. Call `search` for the notices of the period: the citation as `q`, `filters`: `{"type": ["notice"], "published_from": "<date 1>", "published_to": "<date 2>"}`.
5. Offer an alert. On yes, call `create_saved_search` with the citation as `q` and `alert`: `"daily"` or `"weekly"`.
6. Return: the versions with dates, the diff as returned, the linked notices, the alert status.

## Rules

- Show the changed text as written. Do not paraphrase a diff.
- Say which two dates you compared.
- Do not give legal advice.
