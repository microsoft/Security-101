"""Prove the course checks catch real mistakes, using small temporary courses.

Each test builds a tiny fake course in a temporary folder, so the real files
are never changed. Good examples must pass and broken examples must fail.
"""

import tempfile
import unittest
from pathlib import Path

from course_checks import (
    NumberedPage,
    image_alt_problems,
    link_problems,
    linked_paths,
    missing_page_links,
    page_structure_problems,
    structure_problems,
)


def full_course() -> list[NumberedPage]:
    lessons_per_module = {1: 7, 2: 4, 3: 4, 4: 4, 5: 3, 6: 3, 7: 3, 8: 4, 9: 4}
    pages = []
    for module, count in lessons_per_module.items():
        for lesson in range(1, count + 1):
            title = "End of module quiz" if lesson == count else f"Lesson {lesson}"
            pages.append(NumberedPage(f"{module}.{lesson} {title}.md", module, lesson, title))
    return pages


class CourseChecksTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "images").mkdir()
        (self.root / "images" / "padlock.png").write_bytes(b"not really a png")
        self.write("1.1 Getting started.md", "# Getting started\n\n## First steps\n")

    def write(self, name: str, text: str) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def messages(self, problems) -> str:
        return "\n".join(str(problem) for problem in problems)

    def test_spaces_main_urls_and_skipped_folders_are_handled(self):
        readme = self.write(
            "README.md",
            "\n".join(
                [
                    "[Encoded](./1.1%20Getting%20started.md)",
                    "[Angle brackets](<1.1 Getting started.md>)",
                    "[Main URL](https://github.com/microsoft/Security-101/blob/main/1.1%20Getting%20started.md#first-steps)",
                    "[![A padlock](/images/padlock.png)](https://example.com)",
                    "[French](./translations/fr/README.md)",
                    "`[inline code](missing.md)`",
                    "```markdown",
                    "[inside a code block](missing.md)",
                    "```",
                ]
            ),
        )
        self.assertEqual(link_problems(readme, self.root), [])
        self.assertEqual(linked_paths(readme, self.root).count("1.1 Getting started.md"), 3)

    def test_broken_links_are_reported_with_helpful_messages(self):
        readme = self.write(
            "README.md",
            "\n".join(
                [
                    "[Missing](./2.1%20Not%20here.md)",
                    "[Wrong case](./1.1%20getting%20started.md)",
                    "![A padlock](images/missing.png)",
                    "[Bad anchor](./1.1%20Getting%20started.md#last-steps)",
                    "[Insecure](http://example.com)",
                    "[Old branch](https://github.com/microsoft/Security-101/blob/master/README.md)",
                    "[Unencoded](1.1 Getting started.md)",
                    "[Outside](../elsewhere.md)",
                ]
            ),
        )
        problems = link_problems(readme, self.root)
        report = self.messages(problems)
        for expected in [
            "README.md:1: broken link './2.1%20Not%20here.md'",
            "differs only in letter case",
            "README.md:3: broken image 'images/missing.png'",
            "anchor '#last-steps' was not found",
            "use https:// instead of http://",
            "points at the 'master' branch",
            "contains spaces",
            "points outside the repository",
        ]:
            self.assertIn(expected, report)
        self.assertEqual(len(problems), 8, report)

    def test_images_need_descriptive_alt_text(self):
        good = self.write("good.md", "![A padlock on a library door](images/padlock.png)\n")
        bad = self.write(
            "bad.md",
            '![](images/padlock.png)\n![image](images/padlock.png)\n<img src="images/padlock.png">\n',
        )
        self.assertEqual(image_alt_problems(good, self.root), [])
        self.assertEqual([problem.line for problem in image_alt_problems(bad, self.root)], [1, 2, 3])

    def test_unclosed_code_blocks_and_template_syntax_are_reported(self):
        page = self.write("page.md", "# Page\n\nHello {{ name }}\n\n```python\nprint('never closed')\n")
        report = self.messages(structure_problems(page, self.root))
        self.assertIn("page.md:3: '{{' or '{%'", report)
        self.assertIn("page.md:5: code block starting here is never closed", report)

    def test_course_shape_and_missing_navigation_links_are_detected(self):
        pages = full_course()
        self.assertEqual(page_structure_problems(pages), [])
        without_last_quiz = [page for page in pages if page.name != "9.4 End of module quiz.md"]
        self.assertIn("expected 36 numbered pages but found 35", page_structure_problems(without_last_quiz))
        self.assertIn("module 9 should end with '9.3 End of module quiz.md'", page_structure_problems(without_last_quiz))

        guide = self.write("study_guide.md", "[1.1](./1.1%20Lesson%201.md)\n")
        missing = missing_page_links(guide, pages, self.root)
        self.assertEqual(len(missing), 35)
        self.assertEqual(missing[0].suggested_link, "[1.2 Lesson 2](./1.2%20Lesson%202.md)")


if __name__ == "__main__":
    unittest.main()
