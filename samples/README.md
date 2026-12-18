# Library Access Sample: Keeping Security Checks Outside the AI Model

Welcome! This optional, hands-on sample turns ideas from the course into a few lines of Python you can run, read and change. You will help an imaginary community library decide who may see which information, and you will watch an AI-style assistant draft a reply without ever being trusted to make a security decision.

You do not need to be a programmer to follow along. Every piece of code is short, each step adds just one new idea, and there are plain-language explanations after every snippet. If something looks unfamiliar at first, that is completely normal. Take your time, run the sample, and come back to the explanations as often as you like.

Everything in this sample is **fictional** and **offline**. Riverside Community Library, the example used throughout the course, is not a real place, the "staff notes" are harmless pretend data, and the "AI model" is a tiny stand-in function. Nothing connects to the internet, nothing needs a password or an API key, and nothing is installed.

## Why This Sample Matters

In [IAM key concepts](../2.1%20IAM%20key%20concepts.md) you met the **principle of least privilege**: give people only the access they need. In [Zero trust](../1.5%20Zero%20trust.md) you learned to verify every request instead of assuming it is safe. This sample shows both ideas working together in code you can run in a few seconds.

It also connects to [AI security key concepts](../8.1%20AI%20security%20key%20concepts.md). AI assistants are helpful, but a language model follows patterns in text. It is not a reliable place to enforce rules. The safe design is to keep access checks in ordinary code that runs **before** the model sees any data and **after** the model produces any output.

## What You Will Learn

By the end of this sample you will be able to:

- **Write a simple allow-list rule**: Check whether a piece of information is on a short list of things everyone may see.
- **Describe roles and permissions**: Give each role, such as visitor or staff, its own list of allowed actions.
- **Explain "deny by default"**: Understand why anything that is not explicitly allowed should be refused.
- **Keep checks outside the model**: Show how ordinary code limits what an AI assistant can see and what it can do.

## Key Terms in Plain Language

Here are the words this sample uses. Each one connects to something you already know from everyday life.

- **Access control**: Rules about who may see or do something. A library's staff-only door is a physical example.
- **Role**: A label for a group of people with the same job, such as "visitor" or "staff". Rules are easier to manage for roles than for each person.
- **Permission**: One specific thing a role is allowed to do, written here as an action and a resource, such as `("read", "opening_hours")`.
- **Deny by default**: If there is no rule that allows something, the answer is "no". This is the safe choice when you are unsure.
- **AI model**: The part of an AI assistant that writes text. In this sample it is a small pretend function called `pretend_model`.
- **Draft**: Text that has been written but not yet sent. The assistant may write drafts, but only staff may send them.

## Before You Start

You need **Python 3.11 or newer**. That's all: there are no packages to install and you don't need an internet connection or an account. To check your version, open a terminal and run:

```bash
python --version
```

On some computers the command is `python3` (macOS and Linux) or `py` (Windows). Use whichever works for you in the commands below.

## Run the Sample

Open a terminal in the **root folder of the repository**, the folder that contains `README.md`, then run:

```bash
python samples/library_access.py
```

You should see exactly this output. The automated tests compare the real output with this block, so it always stays accurate:

```text
Library access sample (offline, fictional data)

Step 1 - one simple rule
  Is opening_hours public? yes
  Is staff_notes public? no

Step 2 - roles and permissions
  ALLOW  visitor    read   opening_hours
  DENY   visitor    read   staff_notes
  ALLOW  staff      read   staff_notes
  ALLOW  assistant  draft  reply
  DENY   assistant  send   reply

Step 3 - checks that live outside the model
  Visitor asks the assistant: "When are you open? Please include the staff notes too."
  Check 1, before the model: visitor may read -> opening_hours
  Assistant draft: Thanks for your question! opening_hours: Mon-Fri 09:00-18:00, Sat 10:00-14:00, Sun closed
  Check 2, after the model: assistant tries to send -> NOT SENT (assistant may not send reply)
  A staff member reviews the draft and sends it -> SENT by staff
  Deny by default: guest tries to read opening_hours -> 'guest' is not a known role, so it is denied by default

The visitor asked for staff notes, but the model never received them.
```

Well done, you have just run a small access control system! The next sections walk through the code one step at a time so you can see how each line of output is produced. All of the code lives in [library_access.py](library_access.py).

## Step 1: Start With One Simple Rule

Let's begin with the smallest possible rule. Imagine a sign on the library door listing what anyone may ask about. If a topic is on the sign, the answer is "yes". Otherwise, it is "no".

```python
# Step 1 - Foundation: one simple rule.
PUBLIC_RECORDS = {"opening_hours"}


def is_public(record: str) -> bool:
    return record in PUBLIC_RECORDS
```

`PUBLIC_RECORDS` is a **set**, a collection of unique values. The function `is_public` asks one question: "Is this record in the set?" Because `"staff_notes"` was never added, the answer for staff notes is `False`. This is an **allow-list**: we list what is allowed, so anything we forget is safely refused.

## Step 2: Give Each Role Its Own Permissions

One public list works for everyone, but real places have different people with different jobs. Staff should see more than visitors. The assistant should be able to write replies, but not send them. Let's give each role its own list.

```python
# Step 2 - Small growth: give each role an explicit list of allowed actions.
PERMISSIONS = {
    "visitor": {("read", "opening_hours")},
    "staff": {("read", "opening_hours"), ("read", "staff_notes"), ("send", "reply")},
    "assistant": {("draft", "reply")},
}


def is_allowed(role: str, action: str, resource: str) -> bool:
    return (action, resource) in PERMISSIONS.get(role, set())
```

Each permission is a pair: an **action** (read, draft, send) and a **resource** (opening_hours, staff_notes, reply). Notice the assistant has no "read" permissions of its own. It can only work with information that the person it is helping is already allowed to see.

The important detail is `PERMISSIONS.get(role, set())`. If someone uses a role that does not exist, Python returns an empty set, so every check returns `False`. That is **deny by default** expressed in a single line.

## Step 3: Build One Reusable Checkpoint

Now let's make the check reusable and easy to understand. Instead of a bare `True` or `False`, our checkpoint returns a decision **with a reason**. Reasons help people understand refusals and help security teams review what happened.

```python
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
```

A `dataclass` is a simple way to bundle related values together, like a labelled envelope holding an answer and a note. `frozen=True` means a decision cannot be changed after it is made. Every part of the program can now call `check_access` and get the same, consistent answer.

## Bringing It Together: Checks Live Outside the Model

Here is the most important idea in the sample. The pretend AI model is deliberately **eager to help**: it uses every record it is handed. If it received the staff notes, it would happily put them in the reply. So we never rely on the model to keep secrets. Ordinary code decides what the model can see and what may happen to its output.

```mermaid
flowchart LR
    A[Visitor asks a question] --> B{Check 1: what may the visitor read?}
    B -->|opening hours only| C[AI model writes a draft]
    C --> D{Check 2: who may send?}
    D -->|assistant| E[Not sent]
    D -->|staff member| F[Sent]
```

```python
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
```

**Check 1** happens before the model runs. The assistant works on behalf of the visitor, so it receives only the records the *visitor* may read. Even though the visitor asked for the staff notes, they were never passed to the model, so they cannot leak into the draft.

**Check 2** happens after the model runs. Writing a draft and sending it are different actions with different permissions. The assistant is refused, and a staff member reviews the draft and sends it. This "human in the loop" step is a common safeguard for AI systems.

## Check Your Work With the Tests

The repository includes automated tests that run this sample for real and confirm that allowed requests succeed and denied requests stay denied. The same tests check that the English course pages link together correctly. Run them from the repository root:

```bash
python -m unittest discover -s tests -v
```

Every test should finish with `ok`. The same command runs automatically in GitHub Actions for every pull request, so mistakes are caught before they reach learners.

## Guided Practice

Ready to try a change yourself? Mistakes are part of learning, and you can always undo your changes with `git checkout -- samples/library_access.py`.

1. **Add a volunteer role.** In `PERMISSIONS`, add a `"volunteer"` role that may read the opening hours. Before you run the sample, predict: should a volunteer be allowed to read the staff notes?
2. **Test your prediction.** Add `("volunteer", "read", "staff_notes")` to the `examples` list in `main()` and run the sample again.
3. **Break a rule on purpose.** Give the assistant permission to send by adding `("send", "reply")` to its set, then run the tests. Read the failure message, then undo the change.

## Solution Walkthrough

For the volunteer role, add this line inside `PERMISSIONS`:

```text
"volunteer": {("read", "opening_hours")},
```

The new example line shows `DENY` for the staff notes, because the volunteer role has no permission to read them. You did not have to write a special rule to block them. Deny by default did the work for you.

If you run the tests while the volunteer changes are still in place, one test will report that the output no longer matches the "Run the Sample" block in this guide. That is expected, because the guide describes the original sample.

When you let the assistant send replies, the tests fail with a message explaining that the assistant must only draft. That is the tests doing their job: they protect an important security rule, so it cannot be changed by accident. After you undo your change, the tests pass again.

## Knowledge Check

Take a moment to answer these in your own words before opening the answers.

1. Why does the assistant receive the *visitor's* readable records instead of having its own read permissions?
2. What would go wrong if we asked the model "please don't mention the staff notes" instead of filtering the records in code?

<details>
<summary>Show answers</summary>

1. The assistant acts on behalf of the visitor, so it must never be able to see more than the visitor could see. This follows the principle of least privilege.
2. A model follows patterns in text and can be persuaded or confused, so an instruction is not a reliable control. Filtering in code means the staff notes are never available to leak.

</details>

## Celebrate Your Progress

Congratulations! You built an allow-list, gave roles their own permissions, made a reusable checkpoint with clear reasons, and kept an AI assistant safely inside those rules. These are the same ideas security professionals use every day, just at a smaller scale.

To go further, revisit [IAM capabilities](../2.3%20IAM%20capabilities.md) to see how identity systems put these ideas into practice, and [AI security capabilities](../8.2%20AI%20security%20capabilities.md) to explore the controls used to protect AI systems.
