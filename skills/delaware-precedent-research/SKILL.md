---
name: delaware-precedent-research
description: Find Delaware Court of Chancery and Delaware Supreme Court opinions on a corporate law question (fiduciary duty, business judgment rule, entire fairness, books and records, appraisal) and the statutes they apply, with MCP for Law. Use when the user asks for Delaware precedent, case law or authority on a corporate or M&A question.
---

# Delaware precedent research

## Before you start

- Use the MCP for Law tools if they are connected (server `https://app.mcpforlaw.com/api/mcp`). If not, use the `mcpforlaw-api` skill (REST with `MCPFORLAW_API_KEY`).
- On `402 paid_plan_required` or `429 free_limit`: show the user the `next_step` text and stop. Do not retry.
- Quote only text that a tool returned. Never fill a gap from memory.

## Steps

1. Restate the question in one line and confirm it with the user.
2. Call `plan_search` with `{"request": "<the question> in Delaware corporate law"}`. Show the query and filters it built.
3. Call `search` twice, with `filters.type = ["opinion"]` and `filters.jurisdiction = ["us-delaware"]`: once with `filters.issuer = ["us-delaware-court-of-chancery"]`, once with `filters.issuer = ["us-delaware-supreme-court"]`. Use `limit` 10. Add `published_from` if the user wants recent law.
4. Take the best 5 to 10 hits. For each, call `get_text` (with `from` and `len` to read the part around the snippet) and find the passage that answers the question.
5. Call `list_citations` with `direction: "cites"` on the strongest cases to find the earlier authority they rely on, and with `direction: "cited_by"` to see later use.
6. When a case turns on a section of the DGCL, call `get_section` (for example `{"citation": "8 Del. C. § 220(b)"}`) and quote it.
7. Write the answer grouped by court: case name, citation, date, a one-line holding in your words, the quoted passage, the link.

## Rules

- Quote only text that you read with `get_text` or `get_section`.
- List the searches you ran.
- Describe what the cases say. Do not give legal advice.
