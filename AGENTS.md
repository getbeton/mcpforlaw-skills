# Instructions for an AI agent that installs mcpforlaw-skills

Your human wants legal research skills for US law in their AI client. Follow these steps. Ask the human only where this file says "ask".

1. Ask which client they use (Claude Code, Codex, Cursor, Gemini CLI, other) and what they research (jurisdictions, practice area).
2. Add the MCP server `https://app.mcpforlaw.com/api/mcp` with the steps for that client in [README.md](README.md#install). In Claude Code, the plugin does it.
3. Start one tool call (`coverage` with no arguments). The client opens the MCP for Law sign-in: ask the human to finish it in the browser. Check: the call returns the list of jurisdictions.
4. Copy the skills that fit the human's work into the client's skills folder, or keep the plugin.
5. Run one short job to show it works, for example `check-citations-in-a-brief` on two citations the human gives you.
6. Tell the human: the free plan has 5 searches a week; the results are research, not legal advice.

Do not ask for a password. Do not store an API key in a repository.
