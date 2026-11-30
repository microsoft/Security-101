
# R34-T042: Local JSON Tool Dispatcher

## Overview

This project implements a local JSON-call dispatcher that allows only explicitly approved tools to execute.

The dispatcher supports two tools:

- `add(a, b)` - Adds two numbers.
- `multiply(a, b)` - Multiplies two numbers.

An explicit allowlist ensures that only approved tools can be executed.

This is a local contract fixture demonstrating basic tool-dispatching and validation concepts. It is not a full MCP transport implementation.

## Project Structure

```text
r34-t042/
├── example.py
├── test_example.py
└── README.md
```

## Requirements

- Python 3
- No external Python packages required.

The implementation uses Python's built-in `json` module.

## How to Run

From the repository root, run:

```bash
python3 applied-labs/r34-t042/example.py
```

## Example JSON Request

```json
{
    "tool": "add",
    "arguments": {
        "a": 2,
        "b": 3
    }
}
```

Expected result:

```json
{
    "success": true,
    "result": 5
}
```

## Supported Tools

| Tool | Input | Expected Output |
|---|---|---|
| add | 2, 3 | 5 |
| multiply | 2, 3 | 6 |

## Validation and Error Handling

The dispatcher checks:

1. Whether the input contains valid JSON.
2. Whether the request is a JSON object.
3. Whether the requested tool exists in the allowlist.
4. Whether the arguments are provided as an object.
5. Whether both arguments are numeric values.

Structured errors are returned for invalid requests.

| Error Code | Meaning |
|---|---|
| INVALID_JSON | Request contains malformed JSON |
| INVALID_REQUEST | Request is not a JSON object |
| UNKNOWN_TOOL | Requested tool is not allowed |
| INVALID_ARGUMENT | Arguments are missing or invalid |

Boolean values are rejected even though Python treats booleans as a subtype of integers.

## Security Behaviour

The `dispatch_sequence()` function processes requests in order.

If a request fails, processing stops immediately. Later requests are not executed.

The automated security test uses mocking to verify that a subsequent tool function is never called after a failed request.

## Testing

Run the automated tests from the repository root:

```bash
python3 -m unittest discover -s ./applied-labs/r34-t042 -p "test_*.py" -v
```

The tests cover:

- Normal addition and multiplication.
- Zero, negative and decimal inputs.
- Boolean and string rejection.
- Invalid JSON.
- Invalid request structures.
- Unknown tools.
- Stopping execution after a failed call.

## Relationship to SecOps

This fixture demonstrates a simplified form of controlled tool execution that is conceptually related to automation and orchestration in Security Operations (SOAR).

In a real SOAR environment, automated actions may be triggered in response to security alerts. An explicit allowlist and input validation help restrict which actions can run.

This project is only a local simulation. It does not connect to a SIEM, SOAR platform, external API, or security infrastructure.

## Limitations

- Only two mathematical tools are implemented.
- Execution is local.
- No network communication or MCP transport is implemented.
- No real security operations are performed.
