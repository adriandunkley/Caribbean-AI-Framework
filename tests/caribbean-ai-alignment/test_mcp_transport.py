"""Current release verification: real stdio subprocesses, not a mock transport.

Run from the repository root:
python3 -m unittest discover -s tests/caribbean-ai-alignment -p 'test_mcp_transport.py' -v
"""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins/caribbean-ai-alignment"
SCRIPT = PLUGIN / "scripts/mcp_server.py"
CANONICAL_SCRIPT = ROOT / "skills/caribbean-ai-alignment/scripts/caribbean_alignment.py"
spec = importlib.util.spec_from_file_location("canonical_caribbean_alignment", CANONICAL_SCRIPT)
canonical = importlib.util.module_from_spec(spec)
spec.loader.exec_module(canonical)
DOMAINS, GATES, RUBRIC_ID = canonical.DOMAINS, canonical.GATES, canonical.RUBRIC_ID
assess_alignment = canonical.assess_alignment


def req(identifier, method, params=None):
    value = {"jsonrpc": "2.0", "id": identifier, "method": method}
    if params is not None:
        value["params"] = params
    return value


def init(version="2025-11-25"):
    return req(1, "initialize", {"protocolVersion": version, "capabilities": {},
               "clientInfo": {"name": "release-verification", "version": "1"}})


READY = {"jsonrpc": "2.0", "method": "notifications/initialized"}


def fixture():
    return {
        "rubric_version": RUBRIC_ID,
        "project": "Constructed library enquiry pilot — transport test only",
        "review_date": "2026-12-03", "reviewer": "Test fixture",
        "context": {"jurisdictions": ["Jamaica"], "communities": ["Declared pilot participants"],
                    "languages": ["English"], "use_case": "Public library opening-hour enquiries",
                    "decision_owner": "Pilot lead", "scope_limitations": "Synthetic protocol fixture; no field evidence"},
        "evidence": [{"id": "E1", "description": "Constructed test evidence record", "locator": "fixture:E1",
                      "date": "2026-12-03", "kind": "test"}],
        "ratings": {key: {"rating": 3, "evidence_ids": ["E1"], "rationale": "Constructed complete input"}
                    for key in DOMAINS},
        "gates": {key: {"status": "clear", "evidence_ids": ["E1"], "rationale": "Constructed gate input"}
                  for key in GATES},
    }


class MCPTransportTests(unittest.TestCase):
    def run_server(self, messages):
        raw = b"".join((item if isinstance(item, bytes) else
                        json.dumps(item, ensure_ascii=False).encode("utf-8")) + b"\n"
                       for item in messages)
        # Launch from an unrelated directory: no reliance on the caller's cwd.
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([sys.executable, "-u", str(SCRIPT)], input=raw,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    cwd=directory, timeout=15, check=False)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", errors="replace"))
        self.assertEqual(result.stderr, b"")
        return [json.loads(line) for line in result.stdout.splitlines()]

    def test_lifecycle_discovery_and_tool_metadata(self):
        out = self.run_server([init(), READY, req(2, "tools/list")])
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["result"]["protocolVersion"], "2025-11-25")
        self.assertEqual(out[0]["result"]["capabilities"], {"tools": {"listChanged": False}})
        tools = out[1]["result"]["tools"]
        self.assertEqual({tool["name"] for tool in tools}, {"assess_alignment", "explain_rubric"})
        self.assertTrue(all(tool["annotations"]["readOnlyHint"] for tool in tools))
        self.assertTrue(all(tool["inputSchema"]["type"] == "object" for tool in tools))

    def test_protocol_negotiation_and_state_requirements(self):
        out = self.run_server([req(0, "tools/list"), init("2099-01-01"), req(2, "tools/list"),
                               READY, req(3, "ping"), init()])
        self.assertEqual(out[0]["error"]["code"], -32002)
        self.assertEqual(out[1]["result"]["protocolVersion"], "2025-11-25")
        self.assertEqual(out[2]["error"]["code"], -32002)
        self.assertEqual(out[3]["result"], {})
        self.assertEqual(out[4]["error"]["code"], -32600)

    def test_assessment_roundtrip_matches_unchanged_scorer(self):
        payload = fixture()
        out = self.run_server([init(), READY, req("assess", "tools/call", {
            "name": "assess_alignment", "arguments": {"assessment": payload}})])
        result = out[-1]["result"]
        self.assertFalse(result["isError"])
        self.assertEqual(result["structuredContent"], assess_alignment(payload))
        self.assertEqual(json.loads(result["content"][0]["text"]), result["structuredContent"])
        self.assertEqual(result["structuredContent"]["alignment_score"], 75)
        self.assertFalse(result["structuredContent"]["evidence_truth_verified_by_software"])

    def test_bundled_scorers_match_canonical_source(self):
        expected = CANONICAL_SCRIPT.read_bytes()
        for script in (PLUGIN / "scripts/caribbean_alignment.py",
                       PLUGIN / "skills/caribbean-ai-alignment/scripts/caribbean_alignment.py"):
            with self.subTest(script=script.relative_to(PLUGIN)):
                self.assertEqual(script.read_bytes(), expected)

    def test_standalone_package_launches_from_manifest_without_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            plugin = Path(directory) / "plugin copy with spaces"
            shutil.copytree(PLUGIN, plugin,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            config = json.loads((plugin / "mcp.json").read_text(encoding="utf-8"))
            server = config["mcpServers"]["caribbean-ai-alignment"]
            self.assertEqual(server["type"], "stdio")
            self.assertTrue((plugin / "LICENSE").is_file())
            before = {p.relative_to(plugin): p.read_bytes()
                      for p in plugin.rglob("*") if p.is_file()}
            args = [arg.replace("${PLUGIN_ROOT}", str(plugin)) for arg in server["args"]]
            cwd = server["cwd"].replace("${PLUGIN_ROOT}", str(plugin))
            env = os.environ.copy()
            env.pop("PYTHONPATH", None)
            env.pop("PYTHONDONTWRITEBYTECODE", None)
            messages = [init(), READY, req(2, "tools/call", {
                "name": "assess_alignment", "arguments": {"assessment": fixture()}})]
            raw = "".join(json.dumps(message) + "\n" for message in messages)
            result = subprocess.run([server["command"], *args], input=raw,
                                    capture_output=True, text=True, encoding="utf-8",
                                    cwd=cwd, env=env, timeout=15, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
            out = [json.loads(line) for line in result.stdout.splitlines()]
            self.assertEqual(len(out), 2)
            self.assertEqual(out[-1]["result"]["structuredContent"], assess_alignment(fixture()))
            after = {p.relative_to(plugin): p.read_bytes()
                     for p in plugin.rglob("*") if p.is_file()}
            self.assertEqual(before, after)

    def test_critical_concern_survives_a_high_score(self):
        payload = fixture()
        for value in payload["ratings"].values():
            value["rating"] = 4
        payload["gates"]["human_remedy"]["status"] = "open"
        out = self.run_server([init(), READY, req(2, "tools/call", {
            "name": "assess_alignment", "arguments": {"assessment": payload}})])
        result = out[-1]["result"]["structuredContent"]
        self.assertEqual(result["alignment_score"], 100)
        self.assertEqual(result["status"], "CRITICAL_REVIEW")
        self.assertIn("human_remedy", result["open_critical_checks"])

    def test_tool_errors_are_distinct_from_protocol_errors(self):
        out = self.run_server([init(), READY,
            req(2, "tools/call", {"name": "unknown"}),
            req(3, "tools/call", {"name": "assess_alignment", "arguments": {"assessment": {}}}),
            req(4, "tools/call", {"name": "explain_rubric", "arguments": {"extra": 1}}),
            req(5, "resources/list")])
        self.assertEqual(out[1]["error"]["code"], -32602)
        self.assertEqual(out[1]["id"], 2)
        self.assertTrue(out[2]["result"]["isError"])
        self.assertTrue(out[3]["result"]["isError"])
        self.assertEqual(out[4]["error"]["code"], -32601)
        self.assertEqual(out[4]["id"], 5)

    def test_notifications_are_silent_and_rubric_remains_available(self):
        out = self.run_server([init(), READY,
            {"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": 99}},
            {"jsonrpc": "2.0", "method": "notifications/unknown"},
            req(2, "tools/call", {"name": "explain_rubric"})])
        self.assertEqual(len(out), 2)
        rubric = out[-1]["result"]["structuredContent"]
        self.assertEqual(rubric["rubric_version"], RUBRIC_ID)
        self.assertEqual(len(rubric["domains"]), 8)
        self.assertEqual(len(rubric["critical_checks"]), 5)

    def test_malformed_input_recovers_without_restarting(self):
        out = self.run_server([b"{", b"\xff", b'{"jsonrpc":"2.0","id":2,"id":3}',
            b'{"number":NaN}', init(), READY, req(2, "ping")])
        self.assertEqual(len(out), 6)
        self.assertTrue(all(value["error"]["code"] == -32700 for value in out[:4]))
        self.assertTrue(all("id" not in value for value in out[:4]))
        self.assertEqual(out[-1]["result"], {})

    def test_integer_conversion_limit_does_not_terminate_session(self):
        # Some Python versions cap integer conversion; older versions accept
        # the value. Either outcome must leave the same session usable.
        huge_id = b'{"jsonrpc":"2.0","id":' + b"1" * 5000 + b',"method":"ping"}'
        out = self.run_server([init(), READY, huge_id, req(2, "ping")])
        self.assertEqual(len(out), 3)
        if "error" in out[1]:
            self.assertEqual(out[1]["error"]["code"], -32700)
            self.assertNotIn("id", out[1])
        else:
            self.assertEqual(out[1]["result"], {})
        self.assertEqual(out[-1]["result"], {})

    def test_escaped_unicode_id_preserves_response_and_session(self):
        out = self.run_server([init(), READY,
            b'{"jsonrpc":"2.0","id":"\\ud800","method":"ping"}',
            req("Jamaica \U0001f1ef\U0001f1f2", "ping"), req(2, "ping")])
        self.assertEqual(len(out), 4)
        self.assertEqual(out[1]["id"], "\ud800")
        self.assertEqual(out[1]["result"], {})
        self.assertEqual(out[2]["id"], "Jamaica \U0001f1ef\U0001f1f2")
        self.assertEqual(out[-1]["result"], {})

    def test_oversize_line_is_drained_and_next_request_works(self):
        out = self.run_server([b"x" * 2_000_100, init(), READY, req(2, "ping")])
        self.assertEqual(len(out), 3)
        self.assertEqual(out[0]["error"]["code"], -32600)
        self.assertNotIn("id", out[0])
        self.assertEqual(out[-1]["result"], {})

    def test_invalid_request_shapes_and_input_limits(self):
        out = self.run_server([[], req(True, "ping"), req(None, "ping"),
            req(3, "initialize", {}), init(), READY,
            req(4, "tools/call", {"name": "assess_alignment", "arguments": []}),
            req(5, "tools/list", {"cursor": "unsupported"})])
        self.assertEqual([v["error"]["code"] for v in out[:4]], [-32600, -32600, -32600, -32602])
        self.assertTrue(all("id" not in value for value in out[:3]))
        self.assertEqual(out[3]["id"], 3)
        self.assertEqual(out[-2]["error"]["code"], -32602)
        self.assertEqual(out[-1]["error"]["code"], -32602)


if __name__ == "__main__":
    unittest.main()
