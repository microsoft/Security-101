# Security-101 contributor guide

Security-101 is Microsoft's beginner-friendly, vendor-neutral cybersecurity curriculum. Learners can read the Markdown and complete the exercises without an account, a cloud subscription or coding experience. The repository's `LICENSE` is **CC0 1.0 Universal**.

## Scope and source files

Work on the English source files only. Do not edit, regenerate or reformat `translations/`, `translated_images/` or any other generated translations. Preserve the generated language table and other courses blocks in `README.md`, including their `CO-OP TRANSLATOR` markers. Translations are produced by a separate localization flow, not by a workflow in this repository.

- `README.md` is the course entry point. `study_guide.md` contains the learning path, checkpoints, worked answers, glossary and community library AI assistant capstone.
- The root contains 27 numbered lessons and nine numbered quiz pages. Keep filenames, links and learning outcomes in both navigation files aligned with the course.
- `images/` holds original assets. `index.html` loads Docsify to render Markdown in the browser. No local site build is required.
- `samples/library_access.py` is an optional offline illustration of access decisions. `tests/` contains the automated checks. Keep both usable with Python 3.11+ and the standard library alone.
- `.github/workflows/` contains the course validation and GitHub Pages workflows. `.github/ISSUE_TEMPLATE/` holds the course issue templates.
- Follow `CODE_OF_CONDUCT.md` when contributing. Follow `SECURITY.md` for private vulnerability reports; do not post them in public issues.

## Course structure

| Module | Lesson numbers | End-of-module quiz |
| --- | --- | --- |
| 1. Basic security concepts | 1.1-1.6 | 1.7 |
| 2. Identity and access management | 2.1-2.3 | 2.4 |
| 3. Network security | 3.1-3.3 | 3.4 |
| 4. Security operations | 4.1-4.3 | 4.4 |
| 5. Application security | 5.1-5.2 | 5.3 |
| 6. Infrastructure security | 6.1-6.2 | 6.3 |
| 7. Data security | 7.1-7.2 | 7.3 |
| 8. AI security | 8.1-8.3 | 8.4 |
| 9. Agent security and governance | 9.1-9.3 | 9.4 |

Keep root lesson filenames in the form `[module].[lesson] [Title].md`, including spaces and exact capitalization, for example `1.1 The CIA triad and other key concepts.md`. End each module with `[module].[last number] End of module quiz.md`. When changing the sequence, update this table, links between lessons, both navigation files and any checks that depend on the sequence.

## Writing and reviewing lessons

1. Start with a concrete learning objective and an example a beginner can relate to. Aim for 30-60 minutes per lesson. Define terms and expand acronyms on first use.
2. Explain the risk, a defensive control and how a learner could check the result. Use fictional data, never real credentials, private records or sensitive screenshots. Keep a no-code path through each exercise.
3. For the library example, distinguish the visitor's right to read a document from the assistant's permission to act. Check access before giving text to the model. Have the host enforce policy before executing a tool call. A model's answer or a citation does not grant permission.
4. Keep the sample and worked answers consistent: a visitor can read public opening hours but not staff notes, and the assistant can draft a message but cannot send it.
5. Prefer primary sources such as Microsoft Learn for further reading. Keep product-specific examples optional and teach the principle before naming a tool.
6. Check that each quiz and checkpoint covers material taught in the module. Explain why a worked answer fits the scenario, not just which choice is correct.

Use one `#` title, `##` sections and `###` subsections. Use standard Markdown lists and tables, descriptive link text and fenced code blocks with language identifiers. For lesson links in the English source, use a relative path with the exact filename and spaces encoded as `%20`, for example `./1.5%20Zero%20trust.md`. In translated pages, lesson links must open the page in the same language folder, `translations/{lang}/`, not the English page in the repository root. Relative links do this without rewriting; absolute `https://github.com/microsoft/Security-101/blob/main/` links do not. Link original images with relative paths and meaningful alt text, for example `![Network boundaries between visitors and staff](images/filename.png)`.

## Local validation

Run commands from the repository root. The sample and tests require no package installation, credentials or network access.

```sh
python -m unittest discover -s tests -v
```

When changing the library scenario or its sample, also compare the four decisions with the study guide:

```sh
python samples/library_access.py
```

Preview changed files in a Markdown viewer. For a Docsify preview, run the following command and open `http://127.0.0.1:8000/`. Docsify loads scripts and styles from a CDN, so the browser preview needs network access. Stop the server with Ctrl+C.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Check heading order, table columns, links, images and alt text in the rendered pages. Verify local targets against the checkout, including filename case. A link to `main` won't show an unmerged edit. Verify changed external links separately in a browser; keep network calls out of the tests.

## Continuous integration and pull requests

- `.github/workflows/validate-course.yml` runs the course tests on pull requests, pushes to `main` and manual dispatch. Keep repository permissions read-only (`contents: read`). Validation must not publish, translate content or depend on service secrets.
- `.github/workflows/jekyll-gh-pages.yml` publishes the Docsify site to GitHub Pages on pushes to `main` and manual dispatch. On pull requests it only builds the site, so Jekyll errors (for example, Liquid template braces in Markdown) fail before merge. Only its deploy job has Pages write and OIDC permissions. It isn't needed for local preview.
- No workflow here translates content. Don't add one, and don't edit generated translation output by hand.

Use a feature branch and a pull request rather than pushing to `main`. Use a descriptive title such as `Update: Module 8 - Explain document access` or `Docs: Clarify study guide checkpoints`. Summarize the learner-facing change and checks run. Review the diff for unintended generated files and request at least one maintainer review for accuracy, accessibility and vendor neutrality.
