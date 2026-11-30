# CIA Triad: Local Incident Classification

## Overview

This example demonstrates how security incidents can affect the three properties of the CIA triad:

- **Confidentiality:** Unauthorized people read private student records.
- **Integrity:** Unauthorized people modify student records.
- **Availability:** The student-record service becomes unavailable.

A single incident can affect multiple properties simultaneously.

## Implementation approaches

This example compares two approaches using identical local fixtures:

1. **Direct implementation:** `classify_incident()` checks three incident properties and returns every applicable CIA label.
2. **Independent expected-result table:** `test_example.py` defines the expected classifications independently and compares them with the implementation.

## Local fixtures and expected results

| Scenario | Expected result |
|---|---|
| Unauthorized reading | Confidentiality |
| Altered records | Integrity |
| Service outage | Availability |
| Multiple impacts | Confidentiality, Integrity, Availability |

The fixtures are fictional and stored locally in `example.py`.

## Prerequisites

- Python 3
- Python standard library
- A local repository checkout

No external API, model download, paid provider, GPU or physical device is required.

## Run the example

From the repository root:

```bash
python3 applied-labs/r34-t043/example.py
```

### Expected output

```text
unauthorized_read: ['Confidentiality']
altered_records: ['Integrity']
service_outage: ['Availability']
multiple_impacts: ['Confidentiality', 'Integrity', 'Availability']
```

## Run automated checks

From the repository root:

```bash
python3 -m unittest discover -s ./applied-labs/r34-t043 -p "test_*.py" -v
```

The test module checks:
- All four normal scenarios.
- No-impact boundary scenario.
- Two-impact boundary scenario.
- Missing-field failure scenario.

It also uses an independent expected-result table.

## Simulation scope and limitations

This is a local mock classification exercise. It classifies supplied Boolean incident properties; it does not detect real attacks or perform actual security operations.

It does not simulate real databases, access-control systems, network outages, cloud services or hardware.

The classifications demonstrate the CIA triad concepts for educational purposes only.