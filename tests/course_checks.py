"""Read-only helpers that check the English course files.

The tests in this folder use these helpers to confirm that course pages link
together, that images exist and that Markdown is well formed.

Safety and scope:

* Markdown is only read as text. Code found in Markdown is never executed.
* Nothing here uses the network. External links are checked for format only.
* Only English files are checked: Markdown in the repository root and in
  samples/. Nothing under translations/ or translated_images/ is opened,
  because Co-op Translator generates those folders automatically.
"""

from __future__ import annotations

import os
import posixpath
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

REPO_ROOT = Path(__file__).resolve().parents[1]
REPO_OWNER_AND_NAME = ("microsoft", "security-101")
DEFAULT_BRANCH = "main"
REPO_URL = "https://github.com/microsoft/Security-101"

EXPECTED_PAGE_COUNT = 32
EXPECTED_MODULE_COUNT = 8
QUIZ_TITLE = "End of module quiz"
STUDY_GUIDE = "study_guide.md"
GENERATED_FOLDERS = ("translations", "translated_images")
EXTRA_MARKDOWN_FOLDERS = ("samples",)

NUMBERED_PAGE = re.compile(r"^(?P<module>\d+)\.(?P<lesson>\d+) (?P<title>.+)\.md$")
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")
GENERIC_ALT_TEXT = {"image", "img", "picture", "photo", "screenshot", "alt", "alt text"}
SAFE_SCHEMES = {"http", "https", "mailto"}
LOCAL_HOSTS = {"localhost", "127.0.0.1"}

_DESTINATION = r"(?:<(?P<angle>[^<>\n]*)>|(?P<bare>(?:[^\s()<>]|\([^\s()]*\))*))"
_TITLE = r"""(?:\s+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?"""
INLINE_LINK = re.compile(
    r"(?P<bang>!?)\[(?P<text>(?:[^\[\]]|\[[^\[\]]*\])*)\]\(\s*" + _DESTINATION + _TITLE + r"\s*\)"
)
REFERENCE_DEFINITION = re.compile(
    r"^ {0,3}\[(?P<text>[^\]\n]+)\]:[ \t]*(?:<(?P<angle>[^<>\n]*)>|(?P<bare>\S+))", re.MULTILINE
)
HTML_LINK = re.compile(
    r"<(?P<tag>img|a|source)\b(?P<attrs>[^>]*?)\b(?P<attr>src|href)\s*=\s*(?P<q>[\"'])(?P<url>.*?)(?P=q)(?P<rest>[^>]*)>",
    re.IGNORECASE,
)
UNENCODED_SPACE_LINK = re.compile(
    r"\]\((?P<target>[^()<>\"'\n]*\s[^()<>\"'\n]*\.(?:md|png|jpe?g|gif|svg|webp))\)", re.IGNORECASE
)
FENCE_OPEN = re.compile(r"^ {0,3}(?P<fence>`{3,}|~{3,})(?P<info>.*)$")
ATX_HEADING = re.compile(r"^ {0,3}(?P<level>#{1,6})(?:[ \t]+(?P<text>.*?))?[ \t]*#*[ \t]*$")
SETEXT_UNDERLINE = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
HTML_ANCHOR = re.compile(r"""<[a-z][^>]*\b(?:id|name)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)


@dataclass(frozen=True)
class Problem:
    path: str
    line: int
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.message}"


@dataclass(frozen=True)
class Link:
    source: str
    line: int
    text: str
    target: str
    is_image: bool
    is_html: bool = False


@dataclass(frozen=True)
class Target:
    """Where a link points. kind is external, local, anchor, skipped or error."""

    kind: str
    path: str = ""
    anchor: str = ""
    message: str = ""


@dataclass(frozen=True)
class NumberedPage:
    name: str
    module: int
    lesson: int
    title: str

    @property
    def is_quiz(self) -> bool:
        return self.title == QUIZ_TITLE

    @property
    def suggested_link(self) -> str:
        return f"[{self.module}.{self.lesson} {self.title}](./{self.name.replace(' ', '%20')})"


def relative_name(path: Path, root: Path = REPO_ROOT) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def format_report(title: str, problems: list, hint: str) -> str:
    """Build a friendly, readable failure message for a list of problems."""
    return "\n".join([title, *(f"  - {problem}" for problem in problems), f"How to fix: {hint}"])


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def english_markdown_files(root: Path = REPO_ROOT) -> list[Path]:
    files = [path for path in root.glob("*.md") if path.is_file()]
    for folder in EXTRA_MARKDOWN_FOLDERS:
        if (root / folder).is_dir():
            files.extend(path for path in (root / folder).rglob("*.md") if path.is_file())
    return sorted(files, key=lambda path: relative_name(path, root))


def numbered_pages(root: Path = REPO_ROOT) -> list[NumberedPage]:
    pages = []
    with os.scandir(root) as entries:
        for entry in entries:
            match = NUMBERED_PAGE.match(entry.name)
            if match and entry.is_file():
                pages.append(
                    NumberedPage(entry.name, int(match["module"]), int(match["lesson"]), match["title"])
                )
    return sorted(pages, key=lambda page: (page.module, page.lesson))


# ---------------------------------------------------------------------------
# Reading Markdown without executing it
# ---------------------------------------------------------------------------


def _blank(text: str) -> str:
    return re.sub(r"[^\n]", " ", text)


def fenced_blocks(text: str) -> list[tuple[str, str, int]]:
    """Return (language, content, opening line number) for each fenced block."""
    blocks = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        opening = FENCE_OPEN.match(lines[index])
        if not opening:
            index += 1
            continue
        fence = opening["fence"]
        language = opening["info"].strip().split(" ")[0].lower() if opening["info"].strip() else ""
        start = index
        body = []
        index += 1
        while index < len(lines) and not _closes(lines[index], fence):
            body.append(lines[index])
            index += 1
        blocks.append((language, "\n".join(body), start + 1))
        index += 1
    return blocks


def _closes(line: str, fence: str) -> bool:
    stripped = line.strip()
    return (
        len(line) - len(line.lstrip(" ")) <= 3
        and len(stripped) >= len(fence)
        and set(stripped) == {fence[0]}
    )


def unclosed_fence_line(text: str) -> int | None:
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        opening = FENCE_OPEN.match(lines[index])
        if opening:
            start = index
            index += 1
            while index < len(lines) and not _closes(lines[index], opening["fence"]):
                index += 1
            if index >= len(lines):
                return start + 1
        index += 1
    return None


def prose_only(text: str) -> str:
    """Blank out HTML comments, fenced code and inline code, keeping line numbers."""
    text = re.sub(r"<!--.*?-->", lambda match: _blank(match.group(0)), text, flags=re.DOTALL)
    output = []
    fence = None
    for line in text.split("\n"):
        if fence is None:
            opening = FENCE_OPEN.match(line)
            if opening:
                fence = opening["fence"]
                output.append("")
                continue
            output.append(re.sub(r"(`+)(?!`).+?(?<!`)\1(?!`)", lambda m: " " * len(m.group(0)), line))
        else:
            if _closes(line, fence):
                fence = None
            output.append("")
    return "\n".join(output)


def _line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def markdown_links(path: Path, root: Path = REPO_ROOT) -> list[Link]:
    source = relative_name(path, root)
    prose = prose_only(read_text(path))
    links: list[Link] = []

    def collect(segment: str, base_offset: int) -> None:
        for match in INLINE_LINK.finditer(segment):
            target = match["angle"] if match["angle"] is not None else match["bare"]
            line = _line_of(prose, base_offset + match.start())
            links.append(Link(source, line, match["text"].strip(), target.strip(), match["bang"] == "!"))
            collect(match["text"], base_offset + match.start("text"))

    collect(prose, 0)
    for match in REFERENCE_DEFINITION.finditer(prose):
        target = match["angle"] if match["angle"] is not None else match["bare"]
        links.append(Link(source, _line_of(prose, match.start()), match["text"], target.strip(), False))
    for match in HTML_LINK.finditer(prose):
        attributes = match["attrs"] + " " + match["rest"]
        alt = re.search(r"""\balt\s*=\s*["']([^"']*)["']""", attributes, re.IGNORECASE)
        links.append(
            Link(
                source,
                _line_of(prose, match.start()),
                alt.group(1).strip() if alt else "",
                match["url"].strip(),
                match["tag"].lower() in ("img", "source"),
                is_html=True,
            )
        )
    return sorted(links, key=lambda link: link.line)


# ---------------------------------------------------------------------------
# Working out where a link points
# ---------------------------------------------------------------------------


def resolve(target: str, source: str) -> Target:
    """Turn a link target into a repository path when it points at this repo."""
    if not target:
        return Target("error", message="link target is empty")
    parts = urlsplit(target)
    scheme = parts.scheme.lower()

    if scheme:
        if scheme not in SAFE_SCHEMES:
            return Target("error", message=f"'{scheme}:' links are not allowed; use https://")
        host = (parts.hostname or "").lower()
        if scheme == "http" and host not in LOCAL_HOSTS:
            return Target("error", message=f"use https:// instead of http:// for {target}")
        if scheme == "mailto":
            return Target("external")
        return _resolve_repo_url(host, parts.path, unquote(parts.fragment), target)

    if parts.netloc:
        return Target("error", message=f"add https: to the protocol-relative link {target}")
    if not parts.path:
        return Target("anchor", path=source, anchor=unquote(parts.fragment))

    path = unquote(parts.path)
    if path.startswith("/"):
        joined = posixpath.normpath(path.lstrip("/") or ".")
    else:
        joined = posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
    if joined == ".." or joined.startswith("../"):
        return Target("error", message=f"{target} points outside the repository")
    return _local(joined, unquote(parts.fragment))


def _resolve_repo_url(host: str, url_path: str, fragment: str, target: str) -> Target:
    segments = [unquote(segment) for segment in url_path.strip("/").split("/") if segment]
    if host in ("github.com", "www.github.com"):
        if tuple(segment.lower() for segment in segments[:2]) != REPO_OWNER_AND_NAME:
            return Target("external")
        if len(segments) >= 4 and segments[2] in ("blob", "tree", "raw"):
            branch = segments[3]
            if branch != DEFAULT_BRANCH and not re.fullmatch(r"[0-9a-f]{40}", branch):
                return Target(
                    "error",
                    message=f"{target} points at the '{branch}' branch; link to '{DEFAULT_BRANCH}' instead",
                )
            if branch == DEFAULT_BRANCH:
                return _local(posixpath.normpath("/".join(segments[4:]) or "."), fragment)
        return Target("external")
    if host == "raw.githubusercontent.com":
        if tuple(segment.lower() for segment in segments[:2]) == REPO_OWNER_AND_NAME and len(segments) >= 3:
            if segments[2] == DEFAULT_BRANCH:
                return _local(posixpath.normpath("/".join(segments[3:]) or "."), fragment)
    return Target("external")


def _local(path: str, fragment: str) -> Target:
    path = "" if path == "." else path
    if path.split("/")[0] in GENERATED_FOLDERS:
        return Target("skipped", path=path)
    return Target("local", path=path, anchor=fragment)


@lru_cache(maxsize=None)
def _names_in(folder: str) -> frozenset[str]:
    try:
        with os.scandir(folder) as entries:
            return frozenset(entry.name for entry in entries)
    except (FileNotFoundError, NotADirectoryError):
        return frozenset()


def missing_path_message(root: Path, path: str) -> str | None:
    """Explain why path does not exist, checking letter case like Linux does."""
    current = root
    for part in [segment for segment in path.split("/") if segment]:
        names = _names_in(str(current))
        if part not in names:
            near = [name for name in names if name.lower() == part.lower()]
            if near:
                return f"'{part}' differs only in letter case from '{near[0]}' (links are case-sensitive)"
            return f"'{path or '.'}' does not exist"
        current = current / part
    return None


# ---------------------------------------------------------------------------
# Headings and anchors
# ---------------------------------------------------------------------------


def github_slug(heading: str) -> str:
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"(`|\*\*|__|\*|~~)", "", text)
    text = re.sub(r"[^\w\- ]", "", text.strip().lower())
    return text.replace(" ", "-")


def headings(text: str) -> list[tuple[int, str, int]]:
    """Return (level, text, line number) for each heading outside code."""
    found = []
    lines = prose_only(text).split("\n")
    for index, line in enumerate(lines):
        atx = ATX_HEADING.match(line)
        if atx:
            found.append((len(atx["level"]), (atx["text"] or "").strip(), index + 1))
            continue
        if index + 1 < len(lines) and line.strip() and SETEXT_UNDERLINE.match(lines[index + 1]):
            if not re.match(r"^\s*([-*+>|]|\d+[.)])", line):
                level = 1 if lines[index + 1].strip().startswith("=") else 2
                found.append((level, line.strip(), index + 1))
    return found


@lru_cache(maxsize=None)
def anchors_in(path: str) -> frozenset[str]:
    text = read_text(Path(path))
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for _, heading, _ in headings(text):
        slug = github_slug(heading)
        count = counts.get(slug, 0)
        anchors.add(slug if count == 0 else f"{slug}-{count}")
        counts[slug] = count + 1
    anchors.update(match.group(1) for match in HTML_ANCHOR.finditer(text))
    return frozenset(anchors)


# ---------------------------------------------------------------------------
# Checks that return a list of problems (an empty list means all good)
# ---------------------------------------------------------------------------


def link_problems(path: Path, root: Path = REPO_ROOT) -> list[Problem]:
    problems = []
    source = relative_name(path, root)
    prose = prose_only(read_text(path))
    for match in UNENCODED_SPACE_LINK.finditer(prose):
        problems.append(
            Problem(
                source,
                _line_of(prose, match.start()),
                f"link target '{match['target']}' contains spaces; write spaces as %20 "
                f"or wrap the target in <angle brackets>",
            )
        )
    for link in markdown_links(path, root):
        problem = _target_problem(link, root)
        if problem:
            problems.append(Problem(link.source, link.line, problem))
    return problems


def _target_problem(link: Link, root: Path) -> str | None:
    target = resolve(link.target, link.source)
    if target.kind == "error":
        return target.message
    if target.kind in ("external", "skipped"):
        return None
    if target.kind == "local":
        missing = missing_path_message(root, target.path)
        if missing:
            kind = "image" if link.is_image else "link"
            return f"broken {kind} '{link.target}': {missing}"
        if link.is_image and not target.path.lower().endswith(IMAGE_EXTENSIONS):
            return f"image '{link.target}' is not a {', '.join(IMAGE_EXTENSIONS)} file"
    if target.anchor and not target.anchor.startswith("/") and target.path.lower().endswith(".md"):
        if target.anchor not in anchors_in(str(root / target.path)):
            return (
                f"anchor '#{target.anchor}' was not found in {target.path}; "
                "check the heading text (GitHub lowercases it and turns spaces into hyphens)"
            )
    return None


def image_alt_problems(path: Path, root: Path = REPO_ROOT) -> list[Problem]:
    problems = []
    for link in markdown_links(path, root):
        if not link.is_image:
            continue
        alt = link.text.strip()
        if not alt:
            problems.append(Problem(link.source, link.line, f"image '{link.target}' has no alt text"))
        elif alt.lower() in GENERIC_ALT_TEXT:
            problems.append(
                Problem(
                    link.source,
                    link.line,
                    f"image '{link.target}' has generic alt text '{alt}'; describe what the image shows",
                )
            )
    return problems


def structure_problems(path: Path, root: Path = REPO_ROOT) -> list[Problem]:
    problems = []
    source = relative_name(path, root)
    text = read_text(path)
    start = unclosed_fence_line(text)
    if start:
        problems.append(Problem(source, start, "code block starting here is never closed with a matching fence"))
    if "{% raw %}" not in text:
        for number, line in enumerate(text.splitlines(), start=1):
            if "{{" in line or "{%" in line:
                problems.append(
                    Problem(
                        source,
                        number,
                        "'{{' or '{%' is treated as template code by the Jekyll Pages build, "
                        "even inside code blocks; rephrase it or wrap it in a raw block",
                    )
                )
    return problems


def linked_paths(path: Path, root: Path = REPO_ROOT) -> list[str]:
    """Repository paths that a file links to (not images), in reading order."""
    paths = []
    for link in markdown_links(path, root):
        if link.is_image:
            continue
        target = resolve(link.target, link.source)
        if target.kind == "local" and target.path:
            paths.append(target.path)
    return paths


def page_structure_problems(pages: list[NumberedPage]) -> list[str]:
    problems = []
    if len(pages) != EXPECTED_PAGE_COUNT:
        problems.append(f"expected {EXPECTED_PAGE_COUNT} numbered pages but found {len(pages)}")
    modules = sorted({page.module for page in pages})
    if modules != list(range(1, EXPECTED_MODULE_COUNT + 1)):
        problems.append(f"expected modules 1 to {EXPECTED_MODULE_COUNT} but found {modules}")
    for module in modules:
        lessons = [page for page in pages if page.module == module]
        numbers = [page.lesson for page in lessons]
        if numbers != list(range(1, len(numbers) + 1)):
            problems.append(f"module {module} lesson numbers should run 1, 2, 3... without gaps; found {numbers}")
        if not lessons[-1].is_quiz:
            problems.append(f"module {module} should end with '{module}.{lessons[-1].lesson} {QUIZ_TITLE}.md'")
        for page in lessons[:-1]:
            if page.is_quiz:
                problems.append(f"'{page.name}' is a quiz but is not the last page of module {module}")
    quizzes = [page for page in pages if page.is_quiz]
    if len(quizzes) != EXPECTED_MODULE_COUNT:
        problems.append(f"expected {EXPECTED_MODULE_COUNT} '{QUIZ_TITLE}' pages but found {len(quizzes)}")
    return problems


def missing_page_links(path: Path, pages: list[NumberedPage], root: Path = REPO_ROOT) -> list[NumberedPage]:
    linked = set(linked_paths(path, root))
    return [page for page in pages if page.name not in linked]
