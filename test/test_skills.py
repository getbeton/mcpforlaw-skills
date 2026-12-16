"""python3 -m unittest discover -s test: lint the skills and the plugin manifests."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = {t["name"] for t in json.loads((ROOT / "test" / "tools.json").read_text(encoding="utf-8"))["tools"]}
MCP_URL = "https://app.mcpforlaw.com/api/mcp"


def arg_names(schema, out):
    for k, v in (schema.get("properties") or {}).items():
        out.add(k)
        if isinstance(v, dict):
            arg_names(v, out)
    return out


ARGS = set()
for _t in json.loads((ROOT / "test" / "tools.json").read_text(encoding="utf-8"))["tools"]:
    arg_names(_t["input_schema"], ARGS)
# Answer fields and error codes that a skill may name.
FIELDS = {"next_step", "free_limit", "paid_plan_required", "bad_arguments", "search_unavailable", "not_found", "url_path",
          "cited_by", "api_key", "practice_areas", "doc_types", "plan_note"}


def front(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert m, "no front matter"
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        out[k.strip()] = v.strip()
    return out, text[m.end():]


class SkillsTest(unittest.TestCase):
    def test_each_skill(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(skills), 7)
        for f in skills:
            fm, body = front(f.read_text(encoding="utf-8"))
            self.assertEqual(fm.get("name"), f.parent.name, f)
            self.assertTrue(re.fullmatch(r"[a-z0-9-]{1,64}", fm["name"]), f)
            d = fm.get("description", "")
            self.assertTrue(80 <= len(d) <= 1024, f"{f}: description length {len(d)}")
            self.assertIn("Use when", d, f)
            named = set(re.findall(r"`([a-z_]+)`", body))
            tools = {n for n in named if "_" in n or n in TOOLS}
            unknown = {n for n in tools if n not in TOOLS | ARGS | FIELDS}
            self.assertFalse(unknown, f"{f}: names that are not tools: {unknown}")
            self.assertIn("legal advice", body, f)

    def test_manifests_point_to_the_server(self):
        for name in (".mcp.json", "mcp.json", "gemini-extension.json"):
            self.assertIn(MCP_URL, (ROOT / name).read_text(encoding="utf-8"), name)
        p = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        m = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
        self.assertEqual(p["name"], m["plugins"][0]["name"])
        versions = {json.loads((ROOT / f).read_text())["version"] for f in (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json")}
        self.assertEqual(len(versions), 1, versions)
        self.assertTrue((ROOT / p["icon"]).exists())


if __name__ == "__main__":
    unittest.main()
