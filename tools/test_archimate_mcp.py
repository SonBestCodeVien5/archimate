import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import archimate_mcp as mcp


SAMPLE = Path("models/archimate/variant-c.json")


class ArchimateMcpTests(unittest.TestCase):
    def test_combined_model_matches_phases(self):
        path = mcp.ROOT / SAMPLE
        combined = json.loads(path.read_text(encoding="utf-8"))
        phases = [json.loads(path.with_name(f"phase-{phase}.json").read_text(encoding="utf-8"))
                  for phase in ("abe", "c", "d")]
        for key in ("elements", "relationships", "views"):
            records = {item["id"]: item for item in combined[key]}
            self.assertEqual(len(records), len(combined[key]))
            self.assertEqual(set(records), {item["id"] for phase in phases for item in phase[key]})
            for phase in phases:
                for item in phase[key]:
                    self.assertEqual(records[item["id"]], item)

    def test_exchange_keeps_layout_and_preserves_output_on_validation_error(self):
        spec = json.loads((mcp.ROOT / SAMPLE).read_text(encoding="utf-8"))
        with TemporaryDirectory() as directory, patch.object(mcp, "ROOT", Path(directory)):
            source = mcp.ROOT / SAMPLE
            source.parent.mkdir(parents=True)
            source.write_text(json.dumps(spec), encoding="utf-8")
            result = mcp.run_tool("build_exchange", SAMPLE.as_posix())
            output = mcp.ROOT / result["output"]
            original = output.read_bytes()
            diagram = ET.fromstring(original).find(".//" + mcp.tag("view"))
            node = diagram.find(mcp.tag("node"))
            connection = diagram.find(mcp.tag("connection"))
            self.assertEqual((node.get("elementRef"), node.get("x")), ("x-s-farm-organization", "20"))
            self.assertEqual(connection.get("relationshipRef"), "r-asso-x-s-farm-organization-x-d-controlled-data-exchange")

            spec["views"][0]["connections"][0]["target"] = node.get("identifier")
            source.write_text(json.dumps(spec), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "endpoints do not match"):
                mcp.run_tool("build_exchange", SAMPLE.as_posix())
            self.assertEqual(output.read_bytes(), original)

    def test_model_without_relationships_has_no_empty_container(self):
        spec = {"id": "model", "name": "Test", "elements": [
            {"id": "goal", "type": "Goal", "name": "Target"},
        ]}
        model, summary = mcp.build_model(spec)
        self.assertIsNone(model.find(mcp.tag("relationships")))
        self.assertEqual(summary, {"elements": 1, "relationships": 0, "views": 0})

    def test_stdio_handshake_tools_and_validation(self):
        messages = [
            {"id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
            {"method": "notifications/initialized"},
            {"id": 2, "method": "tools/list"},
            {"id": 3, "method": "tools/call", "params": {
                "name": "validate_model", "arguments": {"spec_path": SAMPLE.as_posix()},
            }},
            {"id": 4, "method": "tools/call", "params": {
                "name": "validate_model", "arguments": {"spec_path": "codex/setup.py"},
            }},
        ]
        script = mcp.ROOT / "tools" / "archimate_mcp.py"
        process = subprocess.run(
            [sys.executable, str(script)],
            input="\n".join(json.dumps({"jsonrpc": "2.0", **message}) for message in messages),
            text=True, capture_output=True, check=True, timeout=5,
        )
        init, tools, valid, invalid = map(json.loads, process.stdout.splitlines())
        self.assertEqual(init["result"]["protocolVersion"], "2025-06-18")
        self.assertEqual({tool["name"] for tool in tools["result"]["tools"]}, set(mcp.TOOLS))
        views = len(json.loads((mcp.ROOT / SAMPLE).read_text(encoding="utf-8"))["views"])
        self.assertEqual(json.loads(valid["result"]["content"][0]["text"])["views"], views)
        self.assertTrue(invalid["result"]["isError"])


if __name__ == "__main__":
    unittest.main()
