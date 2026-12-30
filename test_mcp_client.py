import unittest
from mcp_client import list_tools, call_tool

class TestAxiomMcpClient(unittest.TestCase):
    def test_live_list_tools(self):
        res = list_tools()
        self.assertEqual(res["status"], 200)
        tools = (res["body"].get("result") or {}).get("tools") or []
        self.assertGreaterEqual(len(tools), 7)
    def test_unpaid_call_returns_402(self):
        res = call_tool("dependency_audit", {"code": "import fake_pkg"})
        self.assertEqual(res["status"], 402)

if __name__ == "__main__":
    unittest.main()
