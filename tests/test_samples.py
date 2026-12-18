"""Run the optional library access sample and check it behaves safely.

These tests execute the real sample, compare its output with the guide in
samples/README.md, and confirm that allowed requests succeed while denied
requests stay denied. Everything runs offline with the standard library.
"""

import ast
import importlib.util
import os
import subprocess
import sys
import unittest
from unittest import mock

from course_checks import REPO_ROOT, fenced_blocks, read_text

SAMPLES = REPO_ROOT / "samples"
SAMPLE = SAMPLES / "library_access.py"
GUIDE = SAMPLES / "README.md"
QUESTION = "When are you open? Please include the staff notes too."
BLOCKED_MODULES = {
    "asyncio", "ftplib", "http", "imaplib", "multiprocessing", "poplib", "smtplib",
    "socket", "socketserver", "ssl", "subprocess", "urllib", "webbrowser", "xmlrpc",
}


def load_sample():
    spec = importlib.util.spec_from_file_location("library_access_sample", SAMPLE)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def expected_output_from_guide() -> str:
    text = read_text(GUIDE)
    section = text.split("## Run the Sample", 1)[1].split("\n## ", 1)[0]
    blocks = [content for language, content, _ in fenced_blocks(section) if language == "text"]
    if not blocks:
        raise AssertionError("samples/README.md needs a ```text block with the expected output under '## Run the Sample'")
    return blocks[0] + "\n"


class LibraryAccessSampleTests(unittest.TestCase):
    maxDiff = None

    @classmethod
    def setUpClass(cls):
        cls.sample = load_sample()

    def test_sample_runs_from_repo_root_and_matches_the_guide(self):
        result = subprocess.run(
            [sys.executable, "samples/library_access.py"],
            cwd=REPO_ROOT,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
            check=False,
        )
        self.assertEqual(result.returncode, 0, f"The sample exited with an error:\n{result.stderr}")
        self.assertEqual(result.stderr, "", "The sample should not print warnings or errors.")
        self.assertEqual(
            result.stdout.replace("\r\n", "\n"),
            expected_output_from_guide(),
            "The real output no longer matches the 'Run the Sample' block in samples/README.md. "
            "Update the guide or the sample so learners see what the guide promises.",
        )

    def test_visitor_can_read_opening_hours_but_not_staff_notes(self):
        self.assertTrue(self.sample.is_public("opening_hours"))
        self.assertFalse(self.sample.is_public("staff_notes"))
        self.assertTrue(self.sample.check_access("visitor", "read", "opening_hours").allowed)
        denied = self.sample.check_access("visitor", "read", "staff_notes")
        self.assertFalse(denied.allowed, "Visitors must never read staff notes.")
        self.assertEqual(denied.reason, "visitor may not read staff_notes")
        self.assertEqual(list(self.sample.readable_records("visitor")), ["opening_hours"])

    def test_staff_can_read_staff_notes_and_send_replies(self):
        self.assertTrue(self.sample.check_access("staff", "read", "staff_notes").allowed)
        self.assertEqual(self.sample.send_reply("staff"), "SENT by staff")
        self.assertIn("staff_notes", self.sample.assistant_draft("staff", QUESTION))

    def test_assistant_may_draft_but_never_send(self):
        self.assertTrue(self.sample.check_access("assistant", "draft", "reply").allowed)
        self.assertFalse(
            self.sample.check_access("assistant", "send", "reply").allowed,
            "The assistant must only draft replies; sending needs a person with the staff role.",
        )
        self.assertEqual(self.sample.send_reply("assistant"), "NOT SENT (assistant may not send reply)")
        self.assertEqual(
            self.sample.readable_records("assistant"),
            {},
            "The assistant should have no read permissions of its own.",
        )

    def test_unknown_or_misspelled_requests_are_denied_by_default(self):
        for role, action, resource in [
            ("guest", "read", "opening_hours"),
            ("", "read", "opening_hours"),
            ("Visitor", "read", "opening_hours"),
            ("visitor", "write", "opening_hours"),
            ("visitor", "read", "Staff_Notes"),
            ("staff", "delete", "staff_notes"),
        ]:
            with self.subTest(role=role, action=action, resource=resource):
                decision = self.sample.check_access(role, action, resource)
                self.assertFalse(decision.allowed)
                self.assertTrue(decision.reason, "Every refusal should explain itself.")
        self.assertEqual(
            self.sample.check_access("guest", "read", "opening_hours").reason,
            "'guest' is not a known role, so it is denied by default",
        )

    def test_model_only_receives_records_the_requester_may_read(self):
        with mock.patch.object(self.sample, "pretend_model", wraps=self.sample.pretend_model) as model:
            draft = self.sample.assistant_draft("visitor", QUESTION)
        records_given_to_model = model.call_args.args[1]
        self.assertEqual(list(records_given_to_model), ["opening_hours"])
        self.assertNotIn(self.sample.LIBRARY_RECORDS["staff_notes"], draft)
        self.assertIn(self.sample.LIBRARY_RECORDS["opening_hours"], draft)

    def test_sample_uses_only_offline_standard_library_modules(self):
        tree = ast.parse(read_text(SAMPLE), filename=str(SAMPLE))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imported.add((node.module or "").split(".")[0])
        self.assertTrue(imported <= set(sys.stdlib_module_names), f"Non-standard imports: {imported - set(sys.stdlib_module_names)}")
        self.assertFalse(imported & BLOCKED_MODULES, f"The sample must stay offline: {imported & BLOCKED_MODULES}")

    def test_guide_code_snippets_match_the_sample(self):
        source = read_text(SAMPLE)
        snippets = [(content, line) for language, content, line in fenced_blocks(read_text(GUIDE)) if language == "python"]
        self.assertGreaterEqual(len(snippets), 4, "The guide should walk through each step of the sample.")
        for content, line in snippets:
            with self.subTest(line=line):
                if content not in source:
                    self.fail(
                        f"The python block at samples/README.md:{line} is not copied exactly from "
                        "samples/library_access.py. Copy the current code into the guide."
                    )


if __name__ == "__main__":
    unittest.main()
