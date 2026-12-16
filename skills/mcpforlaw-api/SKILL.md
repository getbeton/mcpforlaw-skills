---
name: mcpforlaw-api
description: Call the MCP for Law REST API directly (curl, Python or JavaScript) when the MCP server is not connected - sign in with the device flow or agent sign-up, call any of the 27 tools, and handle plan limits. Use when the user asks to script legal research, use the MCP for Law API, get an API key, or when the other mcpforlaw skills need the REST fallback.
---

# Use the MCP for Law REST API

## Get a key (in this order)

1. `MCPFORLAW_API_KEY` is set: use it. Do not print it.
2. A person is at hand: run `npx -y mcpforlaw login` (or `pipx run mcpforlaw login`). Show the person the URL and the code; they approve in the browser. The key goes to `~/.config/mcpforlaw/key` (mode 600).
3. No person at hand: `POST https://app.mcpforlaw.com/api/v1/agent/signup` with the onboarding answers (role, practice_areas, jurisdictions, doc_types, goal). The answer has `api_key`. Guide: https://github.com/getbeton/mcpforlaw-api-reference/blob/main/guide.md#agent-sign-up

## Call a tool

Every tool: `POST https://app.mcpforlaw.com/api/v1/<tool>` with the arguments as JSON.

```bash
curl -s https://app.mcpforlaw.com/api/v1/resolve_citation \
  -H "Authorization: Bearer $MCPFORLAW_API_KEY" -H "Content-Type: application/json" \
  -d '{"citation": "8 Del. C. § 141"}'
```

- The tool list with JSON Schemas: `GET https://app.mcpforlaw.com/api/v1/tools` (no key).
- CLI: `npx -y mcpforlaw search '"business judgment rule"' -j us-delaware -t opinion`, `npx -y mcpforlaw verify draft.txt`, `npx -y mcpforlaw call <tool> '<json>'`.
- Python: `pip install mcpforlaw`, then `from mcpforlaw import Client; Client().search("...")`.

## Errors

`{"error": {"code", "message", "next_step"?}}`: 400 `bad_arguments` (fix the field named in the message), 401 `unauthorized`, 402 `paid_plan_required` and 429 `free_limit` (show `next_step`, stop, do not retry), 404 `not_found`, 503 `search_unavailable` (try once more later).

The free plan has 5 searches and 2 agent plans a week, with the full text hidden. Results are not legal advice.
