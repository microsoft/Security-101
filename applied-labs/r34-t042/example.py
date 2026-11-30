
import json


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


# Only these two tools are allowed
TOOLS = {
    "add": add,
    "multiply": multiply
}


def dispatch(request_json):

    # Step 1: Convert JSON text into a Python dictionary
    try:
        request = json.loads(request_json)
    except (TypeError, json.JSONDecodeError):
        return {
            "success": False,
            "error": {
                "code": "INVALID_JSON",
                "message": "Request must contain valid JSON"
            }
        }

    # Step 2: Check that the request is a dictionary
    if not isinstance(request, dict):
        return {
            "success": False,
            "error": {
                "code": "INVALID_REQUEST",
                "message": "Request must be a JSON object"
            }
        }

    # Step 3: Get the tool name
    tool_name = request.get("tool")

    # Step 4: Check whether the tool is allowed
    if tool_name not in TOOLS:
        return {
            "success": False,
            "error": {
                "code": "UNKNOWN_TOOL",
                "message": "Tool is not allowed"
            }
        }

    # Step 5: Get the arguments
    arguments = request.get("arguments")

    if not isinstance(arguments, dict):
        return {
            "success": False,
            "error": {
                "code": "INVALID_ARGUMENT",
                "message": "Arguments must be an object"
            }
        }

    a = arguments.get("a")
    b = arguments.get("b")

    # Step 6: Validate the arguments
    # Exact type checking also rejects booleans
    if type(a) not in (int, float) or type(b) not in (int, float):
        return {
            "success": False,
            "error": {
                "code": "INVALID_ARGUMENT",
                "message": "Arguments must be numbers"
            }
        }

    # Step 7: Execute the approved tool
    result = TOOLS[tool_name](a, b)

    return {
        "success": True,
        "result": result
    }


# Process multiple requests and stop after the first failure
def dispatch_sequence(requests):
    results = []

    for request in requests:
        result = dispatch(request)
        results.append(result)

        if not result["success"]:
            break

    return results


if __name__ == "__main__":

    print(dispatch('{"tool": "add", "arguments": {"a": 2, "b": 3}}'))

    print(dispatch('{"tool": "multiply", "arguments": {"a": 2, "b": 3}}'))

    print(dispatch('{"tool": "divide", "arguments": {"a": 10, "b": 2}}'))

    print(dispatch('{"tool": "add", "arguments": {"a": "hello", "b": 3}}'))

    requests = [
        '{"tool": "divide", "arguments": {"a": 10, "b": 2}}',
        '{"tool": "add", "arguments": {"a": 2, "b": 3}}'
    ]

    print(dispatch_sequence(requests))
