# ADR-0001: Reference-repository validation tooling and CI

## Status

Accepted

Date: 2026-07-13

## Context

The design spec requires this repository to validate itself: Markdown
structure, internal and external links, unexpected unresolved
placeholders, and consistency between the guide and the templates. The
spec also requires every canonical command to be exact, non-interactive,
reproducible from a clean checkout, and to return a non-zero exit status
on failure, and requires the CI implementation to be selected for the
actual hosting platform and recorded in an ADR.

The repository is hosted on GitHub
(`github.com/kravtandr/vibe-coding-guidelines`). Its only content is
Markdown plus whatever tooling this decision introduces.

## Decision

We will validate the repository with a single stdlib-only Python script,
`scripts/validate.py`, tested by `tests/test_validate.py`, and run it in
GitHub Actions.

- Canonical local verification command: `python3 scripts/validate.py`
  (Python 3.10+, no third-party dependencies). CI runs the identical
  command plus the unit tests.
- Checks always executed: required file structure; unexpected
  double-curly placeholders anywhere and known placeholders outside `templates/` and
  `AGENTS-GUIDE.md`; placeholder consistency between `templates/AGENTS.md`
  (must contain exactly the declared set) and `AGENTS-GUIDE.md` (must
  document every token); internal Markdown links.
- External links are checked by the same script behind `--external`. The
  check runs only in scheduled and manually dispatched CI jobs, not on
  pull requests: external-site flakiness must not gate merges. The check
  still exists and fails loudly when it runs.
- `docs/superpowers/**` (design specs and implementation plans) is
  excluded from content checks: these are internal working documents, not
  release artifacts. Structure and release artifacts are fully checked.
- CI is GitHub Actions (`.github/workflows/validate.yml`) because GitHub
  is the actual hosting platform. Workflows use least-privilege
  permissions and full-SHA-pinned third-party actions.

## Alternatives

- **markdownlint-cli2 + lychee (or markdown-link-check):** richer style
  checking, but adds Node and/or Rust toolchains as dependencies and
  requires network access on a clean checkout, breaking the
  reproducibility requirement for the canonical command. Rejected.
- **No self-validation, review only:** violates the spec's
  reference-repository verification requirement. Rejected.
- **Shell script instead of Python:** harder to unit-test and to keep
  portable; Python 3.10+ is available in CI and on developer machines.
  Rejected.

## Consequences

- A clean checkout validates with nothing but Python 3.10+; contributors
  and applying agents run one command.
- Markdown *style* (line length, heading conventions) is not linted; only
  structural properties the spec names are enforced. Style tooling can be
  added later behind the same canonical command without changing CI.
- The validator's placeholder list is the single machine-readable copy of
  the template placeholder contract; changing the contract means changing
  `scripts/validate.py`, `templates/AGENTS.md`, and `AGENTS-GUIDE.md`
  together, which the consistency check enforces.
