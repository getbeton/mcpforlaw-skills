---
name: 50-state-statute-survey
description: Build a 50-state (or multi-state) survey of one statutory topic - for each state the section, its citation, a one-line summary and a link, with the gaps listed - using MCP for Law. Use when the user asks how states differ on a law, for a state-by-state chart, a 50-state survey, or which states have a statute on a topic.
---

# 50-state statute survey

## Before you start

- Use the MCP for Law tools if they are connected (server `https://app.mcpforlaw.com/api/mcp`). If not, use the `mcpforlaw-api` skill (REST with `MCPFORLAW_API_KEY`).
- On `402 paid_plan_required` or `429 free_limit`: show the user the `next_step` text and stop. Do not retry.
- Quote only text that a tool returned. Never fill a gap from memory.

## Steps

1. Ask for the topic, the states (default: all 50 and DC) and the date the law must be in force (default: today).
2. Call `plan_search` with the topic to get a good query. Show it to the user.
3. For each state, call `search` with the query and `filters`: `{"type": ["statute"], "jurisdiction": ["us-<state>"], "active_on": "<date>"}`, `limit` 3. Jurisdiction ids are `us-` plus the state name in lowercase with hyphens (`us-new-york`, `us-district-of-columbia`).
4. For the best hit of each state, call `get_section` with its `citation` (and `as_of` = the date). Read it and check that it is on the topic.
5. Call `create_list` with `{"name": "<topic> survey <date>"}`, then `add_list_items` with the document ids, so the user can open the set in the app.
6. Write a table: state, citation, one-line summary, link. Then a section "No section found" with the states that had no matching statute.

## Rules

- A state with no good hit goes into "No section found". Never fill it from memory.
- Free plan: 5 searches a week is not enough for 50 states. Tell the user before you start, and offer a smaller set of states.
- End with: this is research, not legal advice.
