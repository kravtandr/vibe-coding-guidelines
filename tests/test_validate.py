"""Tests for scripts/validate.py.

Stdlib-only. Fixtures are built in temporary directories; the live
repository is never used as a fixture, so structure checks here do not
depend on authoring progress.
"""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate


def guide_body() -> str:
    tokens = "".join(f"- `{t}`\n" for t in sorted(validate.KNOWN_PLACEHOLDERS))
    return "# Guide\n\nTemplate: [AGENTS.md](templates/AGENTS.md)\n\n" + tokens


def template_body() -> str:
    return "# Rules\n\n" + "\n".join(sorted(validate.KNOWN_PLACEHOLDERS)) + "\n"


def build_fixture(root: Path) -> None:
    """Create a minimal repository tree that passes every check."""
    (root / "templates" / "adr").mkdir(parents=True)
    (root / "docs" / "adr").mkdir(parents=True)
    (root / "docs" / "validation").mkdir(parents=True)
    header = "# Ref\n\n[English](README.md) · [Русский](README.ru.md)\n\n"
    (root / "README.md").write_text(header + "See [guide](AGENTS-GUIDE.md).\n")
    (root / "README.ru.md").write_text(header + "См. [руководство](AGENTS-GUIDE.md).\n")
    (root / "LICENSE").write_text("MIT\n")
    (root / "AGENTS-GUIDE.md").write_text(guide_body())
    (root / "CHANGELOG.md").write_text("# Changelog\n")
    (root / "templates" / "AGENTS.md").write_text(template_body())
    (root / "templates" / "DEPLOYMENT.md").write_text("# Deployment\n")
    (root / "templates" / "adr" / "0000-template.md").write_text("# ADR template\n")
    (root / "docs" / "adr" / "0001-reference-validation-tooling.md").write_text(
        "# ADR-0001\n"
    )
    for version in ("v0.1.0", "v0.2.0"):
        (root / "docs" / "validation" / f"{version}.md").write_text("# Validation\n")


class ValidateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        build_fixture(self.root)

    def test_find_placeholders(self):
        text = "a {{PROJECT_NAME}} b {{ADR_PATH}} c {{PROJECT_NAME}}"
        self.assertEqual(
            validate.find_placeholders(text),
            {"{{PROJECT_NAME}}", "{{ADR_PATH}}"},
        )

    def test_clean_fixture_passes(self):
        self.assertEqual(validate.main(["--root", str(self.root)]), 0)

    def test_unknown_placeholder_flagged(self):
        target = self.root / "templates" / "AGENTS.md"
        target.write_text(template_body() + "\n{{BOGUS_TOKEN}}\n")
        errors = validate.check_placeholders(self.root)
        self.assertTrue(any("{{BOGUS_TOKEN}}" in e for e in errors))

    def test_known_placeholder_outside_templates_flagged(self):
        readme = self.root / "README.md"
        readme.write_text(readme.read_text() + "\n{{PROJECT_NAME}}\n")
        errors = validate.check_placeholders(self.root)
        self.assertTrue(any("README.md" in e and "{{PROJECT_NAME}}" in e for e in errors))

    def test_known_placeholder_in_templates_ok(self):
        self.assertEqual(validate.check_placeholders(self.root), [])

    def test_missing_structure_file_reported(self):
        (self.root / "LICENSE").unlink()
        errors = validate.check_structure(self.root)
        self.assertTrue(any("LICENSE" in e for e in errors))
        self.assertEqual(validate.main(["--root", str(self.root)]), 1)

    def test_both_readme_files_required(self):
        for name in ("README.md", "README.ru.md"):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                path.unlink()
                self.assertEqual(
                    validate.check_structure(self.root),
                    [f"ERROR: {name}: required file is missing"],
                )
                path.write_bytes(original)

    def test_readme_links_must_be_in_both_headers(self):
        for name in ("README.md", "README.ru.md"):
            path = self.root / name
            original = path.read_text()
            for link in ("[English](README.md)", "[Русский](README.ru.md)"):
                with self.subTest(name=name, link=link):
                    path.write_text(original.replace(link, "") + link + "\n")
                    errors = validate.check_structure(self.root)
                    self.assertTrue(any(name in e and link in e for e in errors))
            path.write_text(original)

    def test_broken_internal_link_flagged(self):
        readme = self.root / "README.md"
        readme.write_text(readme.read_text() + "\n[missing](docs/nope.md)\n")
        errors = validate.check_internal_links(self.root)
        self.assertTrue(any("docs/nope.md" in e for e in errors))

    def test_valid_internal_links_pass(self):
        self.assertEqual(validate.check_internal_links(self.root), [])

    def test_anchor_and_external_links_skipped(self):
        readme = self.root / "README.md"
        readme.write_text(
            readme.read_text()
            + "\n[a](#section) [b](https://example.com/x) [c](mailto:x@y.z)\n"
        )
        self.assertEqual(validate.check_internal_links(self.root), [])

    @patch("validate.urllib.request.urlopen")
    def test_external_links_stop_at_markdown_backticks(self, urlopen):
        url = "https://example.com/repo?ref=main#setup"
        (self.root / "README.md").write_text(
            f"Use `{url}` at this revision. Also ``{url}``, <{url}> and [link]({url}).\n"
        )
        urlopen.return_value.__enter__.return_value.status = 200
        self.assertEqual(validate.check_external_links(self.root), [])
        self.assertEqual([c.args[0].full_url for c in urlopen.call_args_list], [url])

    @patch("validate.urllib.request.urlopen")
    def test_external_link_in_code_still_reports_http_error(self, urlopen):
        url = "https://example.com/missing"
        (self.root / "README.md").write_text(f"See `{url}`.\n")
        urlopen.side_effect = HTTPError(url, 404, "Not Found", {}, None)
        self.assertEqual(
            validate.check_external_links(self.root),
            [f"ERROR: external link {url}: HTTP 404"],
        )

    def test_docs_superpowers_excluded(self):
        specs = self.root / "docs" / "superpowers" / "specs"
        specs.mkdir(parents=True)
        (specs / "spec.md").write_text("{{BOGUS}} [broken](missing.md)\n")
        self.assertEqual(validate.main(["--root", str(self.root)]), 0)

    def test_consistency_template_missing_token(self):
        body = template_body().replace("{{ADR_PATH}}", "")
        (self.root / "templates" / "AGENTS.md").write_text(body)
        errors = validate.check_consistency(self.root)
        self.assertTrue(any("{{ADR_PATH}}" in e for e in errors))

    def test_consistency_guide_missing_token(self):
        body = guide_body().replace("`{{ADR_PATH}}`", "`removed`")
        (self.root / "AGENTS-GUIDE.md").write_text(body)
        errors = validate.check_consistency(self.root)
        self.assertTrue(any("{{ADR_PATH}}" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
