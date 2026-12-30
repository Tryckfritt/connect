"""Offline smoke tests for the two checkout examples and workflow exports."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

ROOT = Path(__file__).resolve().parents[1]
PYTHON = [sys.executable, "examples/ai-design-to-shirt/preview.py"]
NODE = ["node", "examples/logo-to-workwear/preview.mjs"]


class MockMCP(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        rpc = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        tool = rpc["params"]["name"]
        self.server.calls.append((tool, rpc["params"]["arguments"]))
        answers = {
            "start_session": {"workspace": "test", "studio_url": "mock-studio",
                              "partner": "not_recognised" if "invalid" in self.path else "applied"},
            "upload_artwork": {"artwork_id": "art"},
            "list_garments": {"garments": [{"name": "Tee", "id": 13,
                                            "colors": [{"name": "White", "id": 5}]}]},
            "place_artwork": {"version": 7, "preview_url": "mock-preview", "print_size_mm": {}},
            "request_order": {"confirm_url": "mock-checkout"},
        }
        text = json.dumps(answers[tool])
        result = {"content": [{"type": "text", "text": text}]}
        if "tool-error" in self.path:
            result = {"isError": True, "content": [{"type": "text", "text": "test failure"}]}
        body = json.dumps({"id": rpc["id"], "jsonrpc": "2.0", "result": result}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


class Examples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), MockMCP)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(cls.server.shutdown)

    def invoke(self, cmd, query="", size=""):
        self.server.calls = []
        url = f"http://127.0.0.1:{self.server.server_port}/mcp{query}"
        env = dict(os.environ, TRYCKFRITT_MCP=url, SHIRT_SIZE=size, NO_PROXY="127.0.0.1")
        args = ["--size", size] if size and cmd == PYTHON else []
        return subprocess.run(cmd + args, cwd=ROOT, env=env, capture_output=True,
                              text=True, timeout=15)

    def test_preview(self):
        for cmd, width in [(PYTHON, 210), (NODE, 90)]:
            proc = self.invoke(cmd)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("mock-preview", proc.stdout)
            self.assertEqual([x[0] for x in self.server.calls],
                             ["start_session", "upload_artwork", "list_garments", "place_artwork"])
            self.assertEqual(self.server.calls[-1][1]["width_mm"], width)

    def test_checkout(self):
        for cmd in (PYTHON, NODE):
            proc = self.invoke(cmd, "?partner=test", "L")
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("mock-checkout", proc.stdout)
            self.assertEqual(self.server.calls[-1], ("request_order", {
                "workspace": "test", "sizes": {"L": 1},
                "designs": [{"artwork_id": "art", "version": 7}]}))

    def test_fail_closed(self):
        for cmd in (PYTHON, NODE):
            for query in ("?partner=invalid", "?tool-error"):
                self.assertNotEqual(self.invoke(cmd, query).returncode, 0)
                self.assertEqual(len(self.server.calls), 1)


class Files(unittest.TestCase):
    def test_workflows(self):
        flows = list((ROOT / "workflows/n8n").glob("*/*.json"))
        self.assertEqual(len(flows), 3)
        for file in flows:
            workflow = json.loads(file.read_text())
            self.assertFalse(workflow["active"])
            self.assertFalse(workflow["pinData"])
            nodes = {node["name"] for node in workflow["nodes"]}
            self.assertEqual(len(nodes), len(workflow["nodes"]))
            for node in workflow["nodes"]:
                self.assertNotIn("credentials", node)
            for source, outputs in workflow["connections"].items():
                self.assertIn(source, nodes)
                for groups in outputs.values():
                    for group in groups:
                        for link in group:
                            self.assertIn(link["node"], nodes)
        flow = json.loads((ROOT / "workflows/make/start-session.json").read_text())["flow"]
        self.assertEqual(json.loads(flow[0]["mapper"]["data"])["params"]["name"], "start_session")
        self.assertIn("content[1].text", flow[1]["mapper"]["json"])

    def test_relative_links(self):
        for file in ROOT.rglob("*.md"):
            if "node_modules" in file.parts:
                continue
            for link in re.findall(r'\]\(([^)]+)\)', file.read_text()):
                if not link.startswith(("https://", "mailto:", "#")):
                    self.assertTrue((file.parent / link).exists(), link)
