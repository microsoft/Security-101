# Cybersecurity for Beginners changelog

If you're returning to the course, start with the changes since your last visit. The [study guide](./study_guide.md) lists the lessons in order and gives you a checkpoint for each module.

Updates appear newest first. Related edits are grouped together. For individual changes, see the [full commit history](https://github.com/microsoft/Security-101/commits/main/).

## Unreleased - Agent security and offline quizzes

[PR #89](https://github.com/microsoft/Security-101/pull/89) adds Module 9 and brings the English course to **27 lessons and nine quizzes**. If you finished Module 8, continue with [9.1 Agent identity and access](https://github.com/microsoft/Security-101/blob/main/9.1%20Agent%20identity%20and%20access.md).

- **Agent identity:** Distinguish what a person may do from what an agent may do on that person's behalf. Practise limiting access and removing it when a task ends.
- **Tool security:** Trace a request through a Model Context Protocol (MCP) server. Decide who checks the caller, the requested action and the data it can reach.
- **Runtime governance:** Use the library's email workflow to see where Agent Hooks, the Agent Control Specification and Microsoft's Agent Governance Toolkit fit. Compare an approval decision with evidence that a message actually went out.
- **Practice:** Added an eight-question [Module 9 quiz](https://github.com/microsoft/Security-101/blob/main/9.4%20End%20of%20module%20quiz.md), a ninth checkpoint and an agent identity check in the [library project](./study_guide.md#capstone-a-community-library-ai-assistant).
- **Quiz access:** Removed the broken external quiz links from Modules 1-8. All 88 questions and their explanations are on the nine English quiz pages. No sign-in or submission is required.
- **Course checks:** Updated navigation checks for all 36 numbered pages. The checks now look for questions and answers on each quiz page and keep external links in optional reading.

## 2026-12-18 - English curriculum refresh

[PR #87](https://github.com/microsoft/Security-101/pull/87) revised the original eight modules around a fictional community library. Each module gained an offline quiz with ten questions and worked feedback.

| Modules | What changed |
| --- | --- |
| 1-2. Security basics and identity | Updated password, passkey and sign-in guidance. Added examples of AI-assisted impersonation and how to verify requests independently. |
| 3-4. Networks and security operations | Explained what encrypted connections protect, how to separate guest and staff networks, and how to use event records during an incident. Updated the NIST Cybersecurity Framework coverage to include governance. |
| 5-6. Applications and infrastructure | Added practice with input checks, permissions, secure settings, software updates and recovery. |
| 7. Data security | Expanded guidance on classifying, sharing, retaining and deleting data, including what to check before connecting an AI assistant to documents. |
| 8. AI security | Expanded coverage of large language models, checking answers against sources, prompt injection, document access, human review and responsible AI. |

The new [study guide](./study_guide.md) added study schedules, checkpoints, worked answers, a glossary and a final project. The optional [Python example](./samples/README.md) lets you compare reading a public notice with reading staff notes, and drafting a reply with sending one. It runs offline with no extra packages.

The contributor guide and GitHub Actions checks now cover the sample, course navigation, Markdown, local links and images. [PR #88](https://github.com/microsoft/Security-101/pull/88) replaced the separate README deployment with a single Pages workflow that builds pull requests without publishing them. It also removed the in-repository translation workflow. [PR #83](https://github.com/microsoft/Security-101/pull/83) updated the actions, and [PR #84](https://github.com/microsoft/Security-101/pull/84) clarified translation credits.

## 2026-08-24 - Workflow maintenance

[PR #82](https://github.com/microsoft/Security-101/pull/82) pinned GitHub Actions to specific commits and added Dependabot to propose updates.

## 2025 - Languages, learner resources and contributor guidance

- **November-December:** Updated community support links and Japanese learning resources. Refreshed translated editions in [November](https://github.com/microsoft/Security-101/pull/71) and [December](https://github.com/microsoft/Security-101/pull/79).
- **October:** Added [contributor guidance](https://github.com/microsoft/Security-101/pull/57) and [community links](https://github.com/microsoft/Security-101/pull/58). Standardized the README's [language table](https://github.com/microsoft/Security-101/pull/55) and [related courses](https://github.com/microsoft/Security-101/pull/60).
- **September:** Introduced [translated course materials](https://github.com/microsoft/Security-101/pull/48) and a language picker in the README.
- **February-August:** Expanded the list of companion courses, including [Generative AI with Java](https://github.com/microsoft/Security-101/pull/46).

## 2024 - Course launch, AI security and the course website

- **December:** Corrected wording in [lesson 1.4 on security policies](https://github.com/microsoft/Security-101/pull/39).
- **July-August:** Added a [browser entry point](https://github.com/microsoft/Security-101/pull/13) and [GitHub Pages publishing](https://github.com/microsoft/Security-101/pull/35).
- **May-July:** Clarified the [AI learning objective](https://github.com/microsoft/Security-101/pull/28), corrected [lesson links](https://github.com/microsoft/Security-101/pull/30) and [numbering](https://github.com/microsoft/Security-101/pull/32), and repaired the [Module 5 quiz link](https://github.com/microsoft/Security-101/pull/31).
- **April 4-8:** Added [Module 8](https://github.com/microsoft/Security-101/commit/8c6350524248f7b0638346583c5f70a6ca216ead) on AI security concepts, safeguards and responsible AI, followed by the module quiz and lesson videos. The course grew to 24 lessons and eight quizzes.
- **February-March:** Added a [module overview](https://github.com/microsoft/Security-101/pull/4), updated references and further reading, and introduced [templates for reporting course problems and suggesting improvements](https://github.com/microsoft/Security-101/pull/12).
- **February 19:** [Launched the course](https://github.com/microsoft/Security-101/commit/695a489dba785ccf0fe81a1af0ddf60ae9f2ea4c) with 21 lessons and seven quizzes covering security basics, identity, networks, security operations, applications, infrastructure and data.
