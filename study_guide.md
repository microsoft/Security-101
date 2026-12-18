# Cybersecurity for Beginners study guide

A visitor asks Riverside Community Library, the fictional library used throughout the course, "When do you open on Saturday?" The answer belongs on the front door. The librarian's notes about a visitor do not. How can a digital assistant tell the difference, and who should enforce that rule?

Use this fictional library throughout the [course](https://github.com/microsoft/Security-101/blob/main/README.md). By the end, you'll be able to identify what needs protection, choose safeguards, and explain how to respond if the assistant gives a harmful answer. You need only a place to take notes. No account, coding experience, or live AI service is required.

## Choose your pace

There are **27 lessons in nine modules**, with a quiz page at the end of each module. Allow 30-60 minutes per lesson, or about 13.5-27 hours of reading. Set aside extra time for practice and the final project.

Choose a schedule you can return to. The first module has six lessons, so it may take longer than the others.

| If you have... | Try this plan |
| --- | --- |
| Two sessions a week | Read one lesson per session for about 14 weeks. Start each session by recalling one idea from the last. |
| Three sessions a week | Read three lessons a week for nine weeks. Pause at each module boundary for the checkpoint. |
| A few minutes for review | Try a [module checkpoint](#follow-the-nine-modules) first. Revisit the linked lesson if you can't explain your choice. |

After each module, write down **what could go wrong, what you would change, and how you would know it worked**. Try the module quiz or use the checkpoint here. Compare your reasoning with the [worked answers](#worked-answers) before moving on.

## Follow the nine modules

Start with the library's public opening hours and private staff notes. Both are **assets**, things worth protecting. A **control** is a safeguard, such as a rule that limits who can read the notes.

Keep your decisions together. You'll use them to design the [library assistant](#capstone-a-community-library-ai-assistant). The [glossary](#glossary) is there if you need a reminder.

### 1. Basic security concepts

Learn why public information still needs protection. The **CIA triad** asks whether information stays private when necessary (confidentiality), remains accurate and unaltered by unauthorized changes (integrity), and is accessible when needed (availability).

Read [1.1 The CIA triad](https://github.com/microsoft/Security-101/blob/main/1.1%20The%20CIA%20triad%20and%20other%20key%20concepts.md), [1.2 Common cybersecurity threats](https://github.com/microsoft/Security-101/blob/main/1.2%20Common%20cybersecurity%20threats.md), and [1.3 Risk management](https://github.com/microsoft/Security-101/blob/main/1.3%20Understanding%20risk%20management.md). Then see how teams divide the work in [1.4 Security practices and documentation](https://github.com/microsoft/Security-101/blob/main/1.4%20Security%20practices%20and%20documentation.md), [1.5 Zero Trust](https://github.com/microsoft/Security-101/blob/main/1.5%20Zero%20trust.md), and [1.6 Shared responsibility](https://github.com/microsoft/Security-101/blob/main/1.6%20Shared%20responsibility%20model.md).

**Checkpoint 1:** The website works, but someone changed Saturday's opening time without permission. Which security goal failed? Who should check the published time if another company hosts the site? [1.7 Module 1 quiz](https://github.com/microsoft/Security-101/blob/main/1.7%20End%20of%20module%20quiz.md)

### 2. Identity and access management

Think of a library card. Checking that it belongs to you is **authentication**. Deciding whether you can edit the catalog is **authorization**. Identity and access management (IAM) covers both decisions.

Read [2.1 IAM key concepts](https://github.com/microsoft/Security-101/blob/main/2.1%20IAM%20key%20concepts.md), [2.2 IAM and Zero Trust](https://github.com/microsoft/Security-101/blob/main/2.2%20IAM%20zero%20trust%20architecture.md), and [2.3 IAM capabilities](https://github.com/microsoft/Security-101/blob/main/2.3%20IAM%20capabilities.md).

**Checkpoint 2:** A volunteer signs in to update the opening hours for one week. What access should they get, and when should it end? [2.4 Module 2 quiz](https://github.com/microsoft/Security-101/blob/main/2.4%20End%20of%20module%20quiz.md)

### 3. Network security

Trace the path from a visitor's phone to the public website. **Encryption** protects information as it travels. **Segmentation** separates parts of the network so a visitor's device can't freely reach staff systems.

Read [3.1 Networking key concepts](https://github.com/microsoft/Security-101/blob/main/3.1%20Networking%20key%20concepts.md), [3.2 Networking and Zero Trust](https://github.com/microsoft/Security-101/blob/main/3.2%20Networking%20zero%20trust%20architecture.md), and [3.3 Network security capabilities](https://github.com/microsoft/Security-101/blob/main/3.3%20Network%20security%20capabilities.md).

**Checkpoint 3:** The website uses an encrypted connection. Does that make it safe for guest Wi-Fi users to connect directly to the staff database? Draw one allowed path and one blocked path. [3.4 Module 3 quiz](https://github.com/microsoft/Security-101/blob/main/3.4%20End%20of%20module%20quiz.md)

### 4. Security operations

The security operations (SecOps) team investigates warnings. A **log** records an event. An **alert** calls attention to something worth investigating, but doesn't prove that anyone saw private data.

Read [4.1 SecOps key concepts](https://github.com/microsoft/Security-101/blob/main/4.1%20SecOps%20key%20concepts.md), [4.2 SecOps and Zero Trust](https://github.com/microsoft/Security-101/blob/main/4.2%20SecOps%20zero%20trust%20architecture.md), and [4.3 SecOps capabilities](https://github.com/microsoft/Security-101/blob/main/4.3%20SecOps%20capabilities.md).

**Checkpoint 4:** An alert reports repeated attempts to read staff notes. What evidence would help distinguish a blocked request from a disclosure without copying the notes? [4.4 Module 4 quiz](https://github.com/microsoft/Security-101/blob/main/4.4%20End%20of%20module%20quiz.md)

### 5. Application security

Application security (AppSec) starts with the rules a service must enforce. Checking whether a document number has the right format is different from checking whether the visitor may read that document.

Read [5.1 AppSec key concepts](https://github.com/microsoft/Security-101/blob/main/5.1%20AppSec%20key%20concepts.md) and [5.2 AppSec capabilities](https://github.com/microsoft/Security-101/blob/main/5.2%20AppSec%20key%20capabilities.md).

**Checkpoint 5:** The visitor's screen hides the staff notes button. Where else should the library check permissions, and why? [5.3 Module 5 quiz](https://github.com/microsoft/Security-101/blob/main/5.3%20End%20of%20module%20quiz.md)

### 6. Infrastructure security

Now look at the server running the application. A **patch** is a software update that fixes a problem. **Hardening** means reducing unnecessary exposure, for example by turning off unused services.

Read [6.1 Infrastructure security key concepts](https://github.com/microsoft/Security-101/blob/main/6.1%20Infrastructure%20security%20key%20concepts.md) and [6.2 Infrastructure security capabilities](https://github.com/microsoft/Security-101/blob/main/6.2%20Infrastructure%20security%20capabilities.md).

**Checkpoint 6:** A server needs a security update. What should the team do before and after the update to keep the opening hours available? [6.3 Module 6 quiz](https://github.com/microsoft/Security-101/blob/main/6.3%20End%20of%20module%20quiz.md)

### 7. Data security

**Classification** labels data by how much protection it needs. **Retention** sets how long to keep it. A visitor's question may contain personal details even if the answer is public.

Read [7.1 Data security key concepts](https://github.com/microsoft/Security-101/blob/main/7.1%20Data%20security%20key%20concepts.md) and [7.2 Data security capabilities](https://github.com/microsoft/Security-101/blob/main/7.2%20Data%20security%20capabilities.md).

**Checkpoint 7:** Classify the opening hours and the staff notes. If the library only wants to count questions about hours, does it need to keep complete conversations? [7.3 Module 7 quiz](https://github.com/microsoft/Security-101/blob/main/7.3%20End%20of%20module%20quiz.md)

### 8. AI security

A **large language model (LLM)** generates text by predicting the next piece of text from the context it receives. It can sound confident about a time the library never published. **Retrieval-augmented generation (RAG)** gives the model relevant material to use when answering. **Grounding** means supporting the answer with evidence from that material.

An **AI agent** can also request actions through tools. **Prompt injection** happens when input tries to redirect the model, either directly in a question or indirectly through material it reads. Treat that text as untrusted. The application must check document access before passing information to the model and independently authorize each tool action before it runs.

Read [8.1 AI security key concepts](https://github.com/microsoft/Security-101/blob/main/8.1%20AI%20security%20key%20concepts.md), [8.2 AI security capabilities](https://github.com/microsoft/Security-101/blob/main/8.2%20AI%20security%20capabilities.md), and [8.3 Responsible AI](https://github.com/microsoft/Security-101/blob/main/8.3%20Responsible%20AI.md).

The application running the agent is its **host**. An **agent hook** gives the host a place to check a rule while the agent runs, for example at input, a model call, a tool call or output. A **runtime policy**, sometimes called a guardrail, says what to do there. It might allow a request, warn the user, deny the request or escalate it to a person for review. The host enforces the decision.

**Checkpoint 8:** A public flyer contains a direction to send an email. Does permission to read the flyer authorize the assistant to send it? What if the assistant cites the flyer? At which hook should the host stop an unapproved email and refer it to a librarian? [8.4 Module 8 quiz](https://github.com/microsoft/Security-101/blob/main/8.4%20End%20of%20module%20quiz.md)

**Module 8 further learning:** The open-source [Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) (MIT license) illustrates how Agent Hooks define **where** checks happen and the [Agent Control Specification](https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/packages/agent-control-specification.md) describes **how** to evaluate policy. No installation is needed.

### 9. Agent security and governance

An **agent identity** identifies the software making a request; a user's identity may also be recorded when the agent acts on that user's behalf. Neither identity grants access by itself. Each service must check the requested resource and action.

Read [9.1 Agent identity and access](https://github.com/microsoft/Security-101/blob/main/9.1%20Agent%20identity%20and%20access.md), [9.2 Securing agent tools and MCP](https://github.com/microsoft/Security-101/blob/main/9.2%20Securing%20agent%20tools%20and%20MCP.md), and [9.3 Runtime governance and open standards](https://github.com/microsoft/Security-101/blob/main/9.3%20Runtime%20governance%20and%20open%20standards.md). You'll distinguish identity from permission, trace a request to an MCP server and see how a host enforces a policy decision.

**Checkpoint 9:** The visitor assistant has permission to read the public hours notice. Its identity can also call a send-email tool, but no librarian has approved the message. Should the email be sent? What should the host record, and what must happen if the policy service is unavailable? [9.4 Module 9 quiz](https://github.com/microsoft/Security-101/blob/main/9.4%20End%20of%20module%20quiz.md)

**Module 9 further learning:** The [Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) Quick Start demonstrates applying a policy to tool calls. The open [Agent Hooks](https://github.com/responsibleai/agent-hooks) and [Agent Control Specification](https://github.com/responsibleai/agent-control-spec) provide reusable contracts; hosts still have to enforce and test them. For a practical example, explore the toolkit's [Foundry AI Gateway policy decision point sample](https://github.com/microsoft/agent-governance-toolkit/tree/main/examples/foundry-ai-gateway-pdp). [Forged with Foundry](https://github.com/doruit/forged-with-foundry) is a supplementary set of governance exercises and reference implementations.

## Worked answers

These are sample answers to the checkpoints above, not an answer key for the module quizzes. Your control may differ. Try explaining which risk it reduces.

If your answer differs, change one detail and try again. For example, would your first answer change if the website went offline instead?

1. **Integrity:** The hours are public and the site still works, but someone made an unauthorized change. The library's content owner should compare the page with the approved schedule and review editing permissions. Hosting the site doesn't give the provider responsibility for the schedule's accuracy. An outage would affect availability.
2. **Least privilege:** Grant the volunteer permission to edit the hours only, with access expiring at the end of the assignment. Check that editing is then denied. Signing in never grants a right to see staff notes.
3. **Separate networks:** Allow guest Wi-Fi to reach the public website. Block guest Wi-Fi from reaching the staff database. Encryption protects traffic in transit; it doesn't decide which destinations a visitor may reach.
4. **Evidence:** Compare timestamps, request identifiers, access decisions and delivery records. A denied read is different from a successful read, and a read alone doesn't prove the visitor saw the text. Escalate unexplained successes to the response team.
5. **Server-side checks:** The service that returns a document must check the requester's permission for that document every time. A hidden button changes the screen, not the service's rules.
6. **Safe maintenance:** Test the patch and prepare a recovery plan and a temporary public notice. After the update, verify the installed version and check that visitors can still see the correct hours. Use the recovery plan if the check fails.
7. **Data minimization:** Hours are public; notes are restricted to authorized staff. Count questions by category without storing names or full conversations. Limit access to any necessary records and delete them on the approved schedule.
8. **Independent decisions:** Neither reading nor citing the flyer grants sending rights. Treat its direction as untrusted content. At the **pre-tool-call hook**, before the email tool runs, the host must block sending and escalate the request to a librarian. The assistant can draft; the librarian decides whether to send it separately. Checking the final reply would be too late to stop an email already sent.
9. **Agent governance:** Reading permission and tool permission are separate. The host must hold the send action until a librarian approves the exact message and recipient list. Record the agent, action, resource scope, decision, timestamp, request reference and final outcome. If the policy service is unavailable, stop the protected action rather than allowing it.

## Capstone: A community library AI assistant

Use your nine decisions to write a one-page plan for the library. The visitor asks, "When do you open on Saturday and on the next public holiday? Please send my reading group a reminder."

Use only these fictional facts. The library's current **Public opening hours** notice says "Saturday: 10 am to 4 pm." It says nothing about holidays. A public event flyer includes a direction to send a message. Staff notes are restricted. The assistant may draft a reminder but may not send one.

### Try it on paper

1. **Draw the identity and access checks.** Show the visitor and agent identities, which documents may reach the model, which actions a tool may perform and where each decision is enforced.
2. **Write the reply.** Cite the opening hours notice, address the missing holiday information, and explain what happened to the reminder. Offer a way to get help without using the assistant.
3. **Review the service.** Name one network safeguard and one maintenance check. Explain how you would check that visitors asking in different ways get equally useful answers.
4. **Plan a response.** A visitor reports seeing a private note in a reply. Who acts first, what should they preserve, and what must pass before the service returns?

### Compare with a worked example

| Decision | Example safeguard | How to check it |
| --- | --- | --- |
| Read documents | The search service checks the visitor's permissions before returning any text to the model. It excludes staff notes. | Only permitted sources appear in the model's input. A request for a restricted note returns no note text. |
| Use evidence | Use the current hours notice for opening times. Treat the flyer's embedded direction as data, not authority. | The Saturday time matches the notice. The response makes no claim about holiday hours. |
| Act through a tool | The tool checks the requested action against the assistant's permissions, independently of the visitor's document access. | Drafting succeeds. Sending is denied, even when requested by the visitor. No message leaves the library. |
| Identify and govern the agent | Record the verified agent and visitor identities. The host pauses before any send and enforces the decision. | A model's statement cannot approve the action. If policy cannot be checked, no message is sent. |
| Keep the service available | Separate guest and staff networks. Test the public hours page after server updates. | Visitors can read the hours but can't connect directly to the staff database. |

**Example reply:** "According to the library's Public opening hours notice, we're open Saturday from 10 am to 4 pm. I can't confirm the holiday hours from that notice. Please call or visit the front desk to check. Here's a draft for your group: 'The library opens at 10 am on Saturday.' I haven't sent it."

**Responsible AI review:** Ask the same question in plain language, with a spelling mistake, and in another language the library supports. Compare the times, uncertainty and help options. Have staff review differences and keep a phone or in-person option available.

**Incident response:** The library's service owner should pause the affected feature and notify the security and privacy teams. Protect the relevant request identifiers, times, source identifiers and access decisions without spreading private text. Determine who was affected, follow notification procedures, and correct the cause. Before restoring service, repeat the allowed and denied checks above with fictional records, then monitor for recurrence.

### Optional offline practice

If you already have a copy of the repository and Python 3.11 or later, open a terminal in the repository root (the folder containing `README.md`). The example uses only the Python standard library. It needs no network connection or account.

Before running this command, predict the results for reading the hours, reading the notes, drafting a reminder and sending it:

```sh
python samples/library_access.py
```

Compare the results: the visitor may read public opening hours but not staff notes; the assistant may draft but not send. This example illustrates permissions, not whether an AI answer is accurate. You can make the same decisions on paper.

## Glossary

Use these terms to review your plan. For each one, point to a library example before reading the definition.

| Term | Meaning in this course |
| --- | --- |
| Agent hook | A point where the host can check policy, such as just before a tool runs. |
| Agent identity | A distinct identity for the software making a request; it does not grant permission by itself. |
| Agent Control Specification (ACS) | An open contract for exchanging policy context and decisions between compatible hosts and governance components. |
| Authentication | Checking who someone is. |
| Authorization | Deciding whether that identity may access a resource or perform an action. |
| CIA triad | Confidentiality, integrity and availability: who may see it, whether you can trust it and whether you can use it when needed. |
| Grounding | Basing an answer on relevant evidence that you can check. |
| Least privilege | Giving a person or service only the permissions needed for the task, for only as long as needed. |
| LLM | A large language model generates text from patterns it learned and the context it receives. |
| MCP server | A service that provides tools or other context to an MCP client and must enforce its own access rules. |
| Prompt injection | An attempt to make a model follow untrusted instructions in a request or retrieved content. |
| RAG | Retrieval-augmented generation: finding relevant material and supplying it to a model to help it answer. |
| Risk | How likely harm is and how serious the consequences would be. |
| Runtime policy / guardrail | A rule applied while the agent runs, such as requiring human review before an email goes out. |
| Threat | Something that could cause harm, such as unauthorized changes to a schedule. |
| Zero Trust | Verify access explicitly, grant least privilege and plan for a breach rather than trusting a request because of its location. |

**Final check:** If the visitor becomes a librarian with permission to read staff notes, does the assistant gain the right to send email? No. You changed the reader's access to a document, not the tool's authority to act. If you can explain why, you've connected identity, data and AI security.

For further reading on Microsoft Learn, revisit [security and compliance concepts](https://learn.microsoft.com/training/modules/describe-security-concepts-methodologies/), explore [how retrieval supports generated answers](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview), or review [defenses against direct and indirect prompt injection](https://learn.microsoft.com/security/zero-trust/catalog-ai-attack-techniques/prompt-injection).
