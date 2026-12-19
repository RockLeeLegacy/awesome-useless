import json
import subprocess
import sys
import unittest

from scripts.research import ROOT
from useless import execute, handle, TOOLS


class EngineTests(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(execute("ceremony", {"number": 13}),
                         "Is 13 thirteen? Yes.\nOdd. Approved.\nWork completed: 0. No changes were made.")
        self.assertIn("cannot even", execute("ceremony", {"number": -2}))

    def test_invalid(self):
        for args in [{}, {"number": True}, {"number": 10**13}, {"number": "13"},
                     {"number": 4, "extra": 0}, []]:
            with self.assertRaises(ValueError):
                execute("ceremony", args)

    def test_search(self):
        self.assertIn("Coffee-Roast", execute("browse", {"query": "COFFEE"}))
        self.assertIn("No matches", execute("browse", {"query": "xyzzy123"}))
        self.assertEqual(execute("browse", {}).count("https://github.com/"), 1)

    def test_protocol_errors(self):
        for message, code in [([], -32600), ({"method": "missing"}, -32601),
                              ({"method": "tools/call", "params": {}}, -32602)]:
            if isinstance(message, dict):
                message.update(jsonrpc="2.0", id=0)
            self.assertEqual(handle(message)["error"]["code"], code)

    def test_stdio(self):
        def request(i, method, **params):
            return json.dumps(dict(jsonrpc="2.0", id=i, method=method, params=params))

        messages = [request(1, "initialize", protocolVersion="2025-06-18",
                            capabilities={}, clientInfo={"name": "tests", "version": "1"}),
                    '{"jsonrpc":"2.0","method":"notifications/initialized"}',
                    "broken", request(2, "tools/list"),
                    request(3, "tools/call", name="ceremony", arguments={"number": 13}),
                    request(4, "tools/call", name="ceremony"), request(5, "ping")]
        result = subprocess.run([sys.executable, str(ROOT / "useless.py"), "mcp"],
                                input="\n".join(messages), capture_output=True,
                                text=True, timeout=5, check=True)
        init, bad, listing, good, invalid, pong = map(json.loads, result.stdout.splitlines())
        self.assertEqual(init["result"]["protocolVersion"], "2025-06-18")
        self.assertEqual(bad["error"]["code"], -32700)
        self.assertEqual({t["name"] for t in listing["result"]["tools"]}, set(TOOLS))
        self.assertIn("Approved", good["result"]["content"][0]["text"])
        self.assertTrue(invalid["result"]["isError"])
        self.assertEqual(pong["result"], {})
