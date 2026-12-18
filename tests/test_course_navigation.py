"""Check that learners can navigate the English course from start to finish.

The course has 36 numbered pages across 9 modules, and each module ends with
an "End of module quiz" page. README.md and study_guide.md must link to every
numbered page so nobody gets lost.
"""

import re
import unittest

from course_checks import (
    REPO_ROOT,
    STUDY_GUIDE,
    format_report,
    linked_paths,
    markdown_links,
    missing_page_links,
    numbered_pages,
    page_structure_problems,
    read_text,
    resolve,
)

README = REPO_ROOT / "README.md"
FULL_URL_EXAMPLE = (
    "https://github.com/microsoft/Security-101/blob/main/1.1%20The%20CIA%20triad%20and%20other%20key%20concepts.md"
)


class CourseNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = numbered_pages()
        cls.quizzes = [page for page in cls.pages if page.is_quiz]

    def test_course_has_36_numbered_pages_in_9_modules_ending_with_quizzes(self):
        problems = page_structure_problems(self.pages)
        if problems:
            self.fail(
                format_report(
                    "The numbered course pages in the repository root are not in the expected shape:",
                    problems,
                    "name pages '<module>.<lesson> <Title>.md' and end every module with "
                    "'<module>.<last> End of module quiz.md'.",
                )
            )

    def test_quizzes_keep_external_links_in_optional_further_reading(self):
        for page in self.quizzes:
            path = REPO_ROOT / page.name
            lines = read_text(path).splitlines()
            for link in markdown_links(path):
                if resolve(link.target, link.source).kind == "external":
                    with self.subTest(page=page.name, line=link.line):
                        self.assertTrue(
                            lines[link.line - 1].startswith("**Further reading:**"),
                            "Keep the quiz on this page. Put optional external resources on the "
                            "'**Further reading:**' line.",
                        )

    def test_every_quiz_has_questions_and_worked_answers_on_the_page(self):
        for page in self.quizzes:
            with self.subTest(page=page.name):
                text = read_text(REPO_ROOT / page.name)
                questions = re.findall(r"^### (?:Question )?\d+\b", text, re.MULTILINE)
                answers = re.findall(r"^(?:\d+\. )?\*\*[A-D]\.", text, re.MULTILINE)
                self.assertEqual(len(questions), 8 if page.module == 9 else 10)
                self.assertEqual(len(answers), len(questions), "Include feedback for every question.")

    def test_readme_links_to_every_numbered_page(self):
        missing = missing_page_links(README, self.pages)
        if missing:
            self.fail(
                format_report(
                    "README.md does not link to these course pages:",
                    [page.suggested_link for page in missing],
                    f"add the links above to the Modules Overview table. Full main URLs such as {FULL_URL_EXAMPLE} also work.",
                )
            )

    def test_readme_lists_pages_in_course_order(self):
        page_names = {page.name for page in self.pages}
        order = []
        for path in linked_paths(README):
            if path in page_names and path not in order:
                order.append(path)
        expected = [page.name for page in self.pages if page.name in order]
        self.assertEqual(order, expected, "README.md should list the course pages in module and lesson order.")

    def test_readme_links_to_the_study_guide(self):
        if STUDY_GUIDE not in linked_paths(README):
            self.fail(f"README.md should link to {STUDY_GUIDE}, for example [Study guide](./{STUDY_GUIDE}).")

    def test_study_guide_links_to_every_numbered_page(self):
        guide = REPO_ROOT / STUDY_GUIDE
        if not guide.is_file():
            self.fail(f"{STUDY_GUIDE} is missing from the repository root.")
        missing = missing_page_links(guide, self.pages)
        if missing:
            self.fail(
                format_report(
                    f"{STUDY_GUIDE} does not link to these course pages:",
                    [page.suggested_link for page in missing],
                    "add a link to every lesson and every End of module quiz page.",
                )
            )

    def test_docsify_site_entry_point_is_present(self):
        index = REPO_ROOT / "index.html"
        self.assertTrue(index.is_file(), "index.html is needed to preview the course with Docsify.")
        self.assertIn("window.$docsify", read_text(index), "index.html should configure Docsify.")


if __name__ == "__main__":
    unittest.main()
