"""Check links, images and Markdown structure in the English course files.

Files checked: every Markdown file in the repository root (including
README.md, the 32 numbered pages and study_guide.md) and in samples/.
Translations are generated automatically and are deliberately not checked.
"""

import unittest

from course_checks import (
    GENERATED_FOLDERS,
    english_markdown_files,
    format_report,
    image_alt_problems,
    link_problems,
    numbered_pages,
    relative_name,
    structure_problems,
)


class MarkdownIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = english_markdown_files()

    def test_scope_is_english_course_markdown_only(self):
        names = [relative_name(path) for path in self.files]
        expected = ["README.md", "samples/README.md", *(page.name for page in numbered_pages())]
        self.assertFalse([name for name in expected if name not in names], "Expected English files were not checked.")
        self.assertFalse(
            [name for name in names if name.split("/")[0] in GENERATED_FOLDERS],
            "Translated files are generated automatically and must not be checked here.",
        )

    def test_local_links_and_images_resolve(self):
        problems = [problem for path in self.files for problem in link_problems(path)]
        if problems:
            self.fail(
                format_report(
                    "Some links or images point to files, anchors or URLs that do not work:",
                    problems,
                    "fix the path (names are case-sensitive and spaces must be written as %20), "
                    "or use a full https://github.com/microsoft/Security-101/blob/main/... URL.",
                )
            )

    def test_images_have_descriptive_alt_text(self):
        problems = [problem for path in self.files for problem in image_alt_problems(path)]
        if problems:
            self.fail(
                format_report(
                    "Some images are missing descriptive alt text:",
                    problems,
                    "write a short description of the image inside the square brackets, for example "
                    "![The CIA triad: confidentiality, integrity and availability](images/ciatriad.png).",
                )
            )

    def test_markdown_structure_is_well_formed(self):
        problems = [problem for path in self.files for problem in structure_problems(path)]
        if problems:
            self.fail(
                format_report(
                    "Some Markdown files have structural problems:",
                    problems,
                    "close every ``` code block and avoid template syntax that breaks the Pages build.",
                )
            )


if __name__ == "__main__":
    unittest.main()
