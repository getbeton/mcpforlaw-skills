---
name: check-citations-in-a-brief
description: Check every citation in a brief, memo or draft against US law with MCP for Law - each one comes back found, not found, or wrong name or year, with a link to the document and what cites it. Use when the user asks to check, verify, cite-check or validate the citations or authorities in a legal text before filing or sending it.
---

# Check every citation in a brief

## Before you start

- Use the MCP for Law tools if they are connected (server `https://app.mcpforlaw.com/api/mcp`). If not, use the `mcpforlaw-api` skill (REST with `MCPFORLAW_API_KEY`).
- On `402 paid_plan_required` or `429 free_limit`: show the user the `next_step` text and stop. Do not retry.
- Quote only text that a tool returned. Never fill a gap from memory.

## Steps

1. Ask the user for the text (paste or file). Do not edit it.
2. Call `verify_citations` with `{"text": "<the full text>"}`. Each citation comes back with `verdict`: `found`, `not_found` or `wrong`, and the matched `document`.
3. For each `wrong` citation, show the user what the text says and what the index holds (`document.citation`, name, year).
4. For each `not_found` citation, call `resolve_citation` once with a cleaned form (fix spacing, the section sign, the reporter abbreviation). Report both forms. A real case can be `not_found` when the index does not have that reporter volume: say "check by hand", not "fake".
5. For each `found` authority that the argument rests on (at most 10), call `list_citations` with `{"id": "<document id>", "direction": "cited_by", "limit": 5}`. Show the citing documents with their parentheticals, so the user can read them.
6. Write a table: citation as written, verdict, document (citation and link `https://mcpforlaw.com<url_path>`), note.

## Rules

- Say clearly: this checks that a citation exists and matches. It does not tell whether a case is still good law.
- End with: this is research, not legal advice.
