# Capability Negotiation

This local mock demonstrates capability discovery, intersection and feature gating.

Client capabilities: tools, resources.
Server capabilities: tools, prompts.
Negotiated capabilities: tools.

Calling tools is allowed. Calling resources is rejected before dispatch.

## Run

python3 applied-labs/r34-t044/example.py

## Expected output

Client capabilities: ['resources', 'tools']
Server capabilities: ['prompts', 'tools']
Negotiated capabilities: ['tools']
Dispatched: tools
Rejected: Capability not negotiated: resources

## Tests

python3 -m unittest discover -s ./applied-labs/r34-t044 -p "test_*.py"

## Scope

This is a local mock simulation using Python sets and a local dispatch function. It does not implement a real network protocol or connect to external services. Requires Python 3 standard library.
