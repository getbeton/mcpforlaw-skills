---
name: compare-merger-agreement-terms
description: Compare one term (termination fee, MAE definition, go-shop, reverse termination fee, specific performance) across merger agreements filed with the SEC, with the exact wording, the section and a link to each filing, using MCP for Law. Use when the user asks for market practice, precedent deal terms or how other merger agreements word a clause.
---

# Compare a term across merger agreements

## Before you start

- Use the MCP for Law tools if they are connected (server `https://app.mcpforlaw.com/api/mcp`). If not, use the `mcpforlaw-api` skill (REST with `MCPFORLAW_API_KEY`).
- On `402 paid_plan_required` or `429 free_limit`: show the user the `next_step` text and stop. Do not retry.
- Quote only text that a tool returned. Never fill a gap from memory.

## Steps

1. Ask for the term, the period and any filter (industry, deal size, a list of deals).
2. Call `plan_search` with the request. Show the query it built.
3. Call `search` with `filters`: `{"type": ["filing"], "published_from": "<from>", "published_to": "<to>"}` and a query that names the agreement and the term (for example `"agreement and plan of merger" AND "termination fee"`).
4. Show the candidate deals. Ask the user to confirm the set (5 to 15 deals).
5. For each deal: `get_metadata` for the issuer, date and link; then `get_text` with `from` and `len` around the term. Do not read the whole agreement.
6. Write a table: deal, filing date, link, section number, the exact wording.
7. List the deals where the term was not found.

## Rules

- Quote the term. Never paraphrase it.
- End with: this is research, not legal advice.
