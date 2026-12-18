"""Library access sample: who may see what, and who may do what.

This optional sample for Cybersecurity for Beginners runs completely offline.
It uses only the Python standard library and fictional data about the
imaginary Riverside Community Library used throughout the course.

Run it from the root of the repository:

    python samples/library_access.py

The big idea: access checks live in ordinary code *outside* the AI model.
The model only receives information the person asking is already allowed
to see, and anything it writes stays a draft until an allowed person sends it.
"""

from dataclasses import dataclass

# Fictional records for an imaginary library. Nothing here is real or secret.
LIBRARY_RECORDS = {
    "opening_hours": "Mon-Fri 09:00-18:00, Sat 10:00-14:00, Sun closed",
    "staff_notes": "Restock the craft table before Saturday story time.",
}


# Step 1 - Foundation: one simple rule.
PUBLIC_RECORDS = {"opening_hours"}


def is_public(record: str) -> bool:
    return record in PUBLIC_RECORDS


# Step 2 - Small growth: give each role an explicit list of allowed actions.
PERMISSIONS = {
    "visitor": {("read", "opening_hours")},
    "staff": {("read", "opening_hours"), ("read", "staff_notes"), ("send", "reply")},
    "assistant": {("draft", "reply")},
}


def is_allowed(role: str, action: str, resource: str) -> bool:
    return (action, resource) in PERMISSIONS.get(role, set())


# Step 3 - Reusable: one checkpoint that explains every decision.
@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def check_access(role: str, action: str, resource: str) -> Decision:
    if role not in PERMISSIONS:
        return Decision(False, f"'{role}' is not a known role, so it is denied by default")
    if is_allowed(role, action, resource):
        return Decision(True, f"{role} may {action} {resource}")
    return Decision(False, f"{role} may not {action} {resource}")


# Bringing it together: an AI assistant that drafts, but never decides.
def pretend_model(question: str, records: dict[str, str]) -> str:
    """Stand-in for an AI model: it eagerly uses every record it is given.

    It makes no security decisions. That is why the checks happen in
    ordinary code before the model runs and after it has finished.
    """
    facts = " ".join(f"{name}: {text}" for name, text in records.items())
    return f"Thanks for your question! {facts or 'I have nothing I can share.'}"


def readable_records(role: str) -> dict[str, str]:
    return {
        name: text
        for name, text in LIBRARY_RECORDS.items()
        if check_access(role, "read", name).allowed
    }


def assistant_draft(requester_role: str, question: str) -> str:
    # Check 1, before the model: pass only records the requester may read.
    records = readable_records(requester_role)
    return pretend_model(question, records)


def send_reply(sender_role: str) -> str:
    # Check 2, after the model: sending is a separate, checked action.
    decision = check_access(sender_role, "send", "reply")
    if not decision.allowed:
        return f"NOT SENT ({decision.reason})"
    return f"SENT by {sender_role}"


def main() -> int:
    print("Library access sample (offline, fictional data)")
    print()
    print("Step 1 - one simple rule")
    for record in ("opening_hours", "staff_notes"):
        print(f"  Is {record} public? {'yes' if is_public(record) else 'no'}")
    print()
    print("Step 2 - roles and permissions")
    examples = [
        ("visitor", "read", "opening_hours"),
        ("visitor", "read", "staff_notes"),
        ("staff", "read", "staff_notes"),
        ("assistant", "draft", "reply"),
        ("assistant", "send", "reply"),
    ]
    for role, action, resource in examples:
        verdict = "ALLOW" if is_allowed(role, action, resource) else "DENY"
        print(f"  {verdict:<5}  {role:<9}  {action:<5}  {resource}")
    print()
    print("Step 3 - checks that live outside the model")
    question = "When are you open? Please include the staff notes too."
    print(f'  Visitor asks the assistant: "{question}"')
    print(f"  Check 1, before the model: visitor may read -> {', '.join(readable_records('visitor'))}")
    print(f"  Assistant draft: {assistant_draft('visitor', question)}")
    print(f"  Check 2, after the model: assistant tries to send -> {send_reply('assistant')}")
    print(f"  A staff member reviews the draft and sends it -> {send_reply('staff')}")
    guest = check_access("guest", "read", "opening_hours")
    print(f"  Deny by default: guest tries to read opening_hours -> {guest.reason}")
    print()
    print("The visitor asked for staff notes, but the model never received them.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
