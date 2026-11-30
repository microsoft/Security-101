
import unittest
import importlib.util
from pathlib import Path
from unittest.mock import patch, Mock

# Load example.py
file_path = Path(__file__).with_name("example.py")
spec = importlib.util.spec_from_file_location("example", file_path)
example = importlib.util.module_from_spec(spec)
spec.loader.exec_module(example)


class TestDispatcher(unittest.TestCase):

    # Normal cases
    def test_add(self):
        request = '{"tool": "add", "arguments": {"a": 2, "b": 3}}'
        result = example.dispatch(request)
        self.assertEqual(result, {"success": True, "result": 5})

    def test_multiply(self):
        request = '{"tool": "multiply", "arguments": {"a": 2, "b": 3}}'
        result = example.dispatch(request)
        self.assertEqual(result, {"success": True, "result": 6})

    # Failure cases
    def test_unknown_tool(self):
        request = '{"tool": "divide", "arguments": {"a": 10, "b": 2}}'
        result = example.dispatch(request)
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "UNKNOWN_TOOL")

    def test_invalid_argument(self):
        request = '{"tool": "add", "arguments": {"a": "hello", "b": 3}}'
        result = example.dispatch(request)
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "INVALID_ARGUMENT")

    def test_invalid_json(self):
        request = '{"tool": "add", "arguments": '
        result = example.dispatch(request)
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "INVALID_JSON")

    def test_request_must_be_object(self):
        request = '[1, 2, 3]'
        result = example.dispatch(request)
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "INVALID_REQUEST")

    # Boundary cases
    def test_add_zero(self):
        request = '{"tool": "add", "arguments": {"a": 0, "b": 5}}'
        result = example.dispatch(request)
        self.assertEqual(result["result"], 5)

    def test_multiply_zero(self):
        request = '{"tool": "multiply", "arguments": {"a": 0, "b": 5}}'
        result = example.dispatch(request)
        self.assertEqual(result["result"], 0)

    def test_negative_numbers(self):
        request = '{"tool": "add", "arguments": {"a": -2, "b": 3}}'
        result = example.dispatch(request)
        self.assertEqual(result["result"], 1)

    def test_decimal_numbers(self):
        request = '{"tool": "multiply", "arguments": {"a": 2.5, "b": 2}}'
        result = example.dispatch(request)
        self.assertEqual(result["result"], 5.0)

    def test_boolean_rejected(self):
        request = '{"tool": "add", "arguments": {"a": true, "b": 3}}'
        result = example.dispatch(request)
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "INVALID_ARGUMENT")

    # Security case
    def test_failed_call_stops_sequence(self):
        requests = [
            '{"tool": "divide", "arguments": {"a": 10, "b": 2}}',
            '{"tool": "add", "arguments": {"a": 2, "b": 3}}'
        ]

        with patch.dict(example.TOOLS) as mocked_tools:
            mocked_add = Mock(return_value=5)
            mocked_tools["add"] = mocked_add

            results = example.dispatch_sequence(requests)

            # Only the failed call should be processed
            self.assertEqual(len(results), 1)

            # The first call must fail
            self.assertFalse(results[0]["success"])
            self.assertEqual(
                results[0]["error"]["code"],
                "UNKNOWN_TOOL"
            )

            # The second tool must never execute
            mocked_add.assert_not_called()


if __name__ == "__main__":
    unittest.main()
