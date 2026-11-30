import unittest
from example import negotiate_capabilities, invoke_capability


class TestCapabilityNegotiation(unittest.TestCase):
    def setUp(self):
        self.negotiated = negotiate_capabilities(
            {"tools", "resources"}, {"tools", "prompts"}
        )

    def test_intersection(self):
        self.assertEqual(self.negotiated, {"tools"})

    def test_allowed_dispatch(self):
        self.assertEqual(
            invoke_capability("tools", self.negotiated, lambda x: x),
            "tools"
        )

    def test_resources_rejected_before_dispatch(self):
        calls = []
        with self.assertRaises(PermissionError):
            invoke_capability("resources", self.negotiated, calls.append)
        self.assertEqual(calls, [])

    def test_empty_intersection(self):
        self.assertEqual(
            negotiate_capabilities({"resources"}, {"prompts"}), set()
        )

    def test_prompts_rejected(self):
        with self.assertRaises(PermissionError):
            invoke_capability("prompts", self.negotiated, lambda x: x)


if __name__ == "__main__":
    unittest.main()
