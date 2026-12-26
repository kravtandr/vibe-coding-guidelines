#!/usr/bin/env python3
"""Repository validator for vibe-coding-guidelines.

Stdlib-only. Canonical local verification command:

    python3 scripts/validate.py

Checks (rationale in docs/adr/0001-reference-validation-tooling.md):

- required file structure and language links below both README titles;
- unexpected ``{{...}}`` placeholders, and known placeholders outside the
  locations allowed to carry them;
- placeholder consistency between templates/AGENTS.md and AGENTS-GUIDE.md;
- internal Markdown links;
- external links, only with ``--external`` (uses the network; CI-only).

Exit status is 0 when every executed check passes, 1 otherwise; every
finding is printed as one ``ERROR: ...`` line.
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

KNOWN_PLACEHOLDERS = {
    "{{PROJECT_NAME}}",
    "{{SOURCE_LOCATOR}}",
    "{{SOURCE_REVISION}}",
    "{{SETUP_COMMAND}}",
    "{{LINT_COMMAND}}",
    "{{FAST_TEST_COMMAND}}",
    "{{TEST_COMMAND}}",
    "{{BUILD_COMMAND}}",
    "{{VERIFY_PROCEDURE}}",
    "{{ADR_PATH}}",
    "{{DEPLOYMENT_STATUS}}",
}

README_LANGUAGES = {"README.md": "English", "README.ru.md": "Русский"}

REQUIRED_FILES = [
    *README_LANGUAGES,
    "LICENSE",
    "AGENTS-GUIDE.md",
    "CHANGELOG.md",
    "templates/AGENTS.md",
    "templates/DEPLOYMENT.md",
    "templates/adr/0000-template.md",
    "docs/adr/0001-reference-validation-tooling.md",
    "docs/validation/v0.1.0.md",
    "docs/validation/v0.2.0.md",
]

# Internal working documents (specs, plans) are not release artifacts.
EXCLUDED_DIRS = ("docs/superpowers/",)

# {{...}} tokens may appear only in the template that installs them and in
# the guide that documents them.
PLACEHOLDER_ALLOWED = ("templates/",)
PLACEHOLDER_ALLOWED_FILES = ("AGENTS-GUIDE.md",)

PLACEHOLDER_RE = re.compile(r"\{\{[^{}\n]+\}\}")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
URL_RE = re.compile(r'https?://[^\s)>"\]`]+')


def markdown_files(root: Path) -> list[Path]:
    files = []
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        if rel.startswith(EXCLUDED_DIRS):
            continue
        files.append(path)
    return files


def find_placeholders(text: str) -> set[str]:
    return set(PLACEHOLDER_RE.findall(text))


def check_structure(root: Path) -> list[str]:
    errors = [
        f"ERROR: {rel}: required file is missing"
        for rel in REQUIRED_FILES
        if not (root / rel).is_file()
    ]
    links = [f"[{lang}]({name})" for name, lang in README_LANGUAGES.items()]
    for name in README_LANGUAGES:
        path = root / name
        if not path.is_file():
            continue  # Already reported as missing.
        text = path.read_text(encoding="utf-8")
        lines = (line.strip() for line in text.splitlines() if line.strip())
        title = next(lines, "")
        header = next(lines, "") if title.startswith("# ") else ""
        for link in links:
            if link not in header:
                errors.append(f"ERROR: {name}: expected {link} below the title")
    return errors


def check_placeholders(root: Path) -> list[str]:
    errors = []
    for path in markdown_files(root):
        rel = path.relative_to(root).as_posix()
        allowed = rel.startswith(PLACEHOLDER_ALLOWED) or rel in PLACEHOLDER_ALLOWED_FILES
        for token in sorted(find_placeholders(path.read_text(encoding="utf-8"))):
            if token not in KNOWN_PLACEHOLDERS:
                errors.append(f"ERROR: {rel}: unknown placeholder {token}")
            elif not allowed:
                errors.append(
                    f"ERROR: {rel}: placeholder {token} outside templates/ "
                    "and AGENTS-GUIDE.md"
                )
    return errors


def check_consistency(root: Path) -> list[str]:
    template = root / "templates" / "AGENTS.md"
    guide = root / "AGENTS-GUIDE.md"
    if not template.is_file() or not guide.is_file():
        return []  # check_structure already reports the missing file
    errors = []
    template_tokens = find_placeholders(template.read_text(encoding="utf-8"))
    for token in sorted(KNOWN_PLACEHOLDERS - template_tokens):
        errors.append(f"ERROR: templates/AGENTS.md: required placeholder {token} is absent")
    for token in sorted(template_tokens - KNOWN_PLACEHOLDERS):
        errors.append(f"ERROR: templates/AGENTS.md: undeclared placeholder {token}")
    guide_text = guide.read_text(encoding="utf-8")
    for token in sorted(KNOWN_PLACEHOLDERS):
        if token not in guide_text:
            errors.append(f"ERROR: AGENTS-GUIDE.md: placeholder {token} is not documented")
    return errors


def check_internal_links(root: Path) -> list[str]:
    errors = []
    for path in markdown_files(root):
        rel = path.relative_to(root).as_posix()
        for target in LINK_RE.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            if target_path.startswith("/"):
                resolved = root / target_path.lstrip("/")
            else:
                resolved = path.parent / target_path
            if not resolved.exists():
                errors.append(f"ERROR: {rel}: broken internal link {target_path}")
    return errors


def check_external_links(root: Path, timeout: float = 10.0) -> list[str]:
    urls = set()
    for path in markdown_files(root):
        for url in URL_RE.findall(path.read_text(encoding="utf-8")):
            urls.add(url.rstrip(".,;:'\""))
    errors = []
    for url in sorted(urls):
        request = urllib.request.Request(
            url, headers={"User-Agent": "vibe-coding-guidelines-validator"}
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                if response.status >= 400:
                    errors.append(f"ERROR: external link {url}: HTTP {response.status}")
        except urllib.error.HTTPError as exc:
            errors.append(f"ERROR: external link {url}: HTTP {exc.code}")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            errors.append(f"ERROR: external link {url}: {exc}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root to validate (default: this repository)",
    )
    parser.add_argument(
        "--external",
        action="store_true",
        help="also verify external links (uses the network)",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()

    errors = (
        check_structure(root)
        + check_placeholders(root)
        + check_consistency(root)
        + check_internal_links(root)
    )
    if args.external:
        errors += check_external_links(root)

    for error in errors:
        print(error)
    if errors:
        print(f"validate: {len(errors)} error(s)", file=sys.stderr)
        return 1
    print("validate: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
