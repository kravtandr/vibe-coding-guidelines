# ADR-0002: Baseline agent surface for v0.1

## Status

Superseded for v0.2 by [ADR-0003](0003-agent-instruction-discovery.md).
The observations below describe the July 2026 versions only.

Date: 2026-07-13

## Context

The design spec requires v0.1 to validate at least one named agent surface
that natively discovers root `AGENTS.md`, and requires every claimed agent
target to be verified against current primary documentation rather than
guessed. Verification below was performed on 2026-07-13.

## Decision

The baseline agent surface for v0.1 is **OpenAI Codex CLI**, and **Claude
Code** is recorded as a supported adapter surface.

- **Codex CLI** (locally available version: `codex-cli 0.144.1`) natively
  and automatically discovers root `AGENTS.md` with no configuration.
  Primary documentation:
  <https://developers.openai.com/codex/guides/agents-md> (referenced from
  `docs/agents_md.md` in the `openai/codex` repository). Verified
  statements: discovery walks from the project (Git) root down to the
  current working directory, checking `AGENTS.override.md`, then
  `AGENTS.md`, in each directory; files are concatenated from the root
  down, later (closer) files overriding earlier guidance; a global
  `~/.codex/AGENTS.md` is read first. Exact target for installed rules:
  `AGENTS.md` at the repository root. Adapter: `N/A` (native discovery).
- **Claude Code** (locally verified version: `2.1.207`) does **not**
  natively read `AGENTS.md`. Primary documentation
  (<https://code.claude.com/docs/en/memory>) states: "Claude Code reads
  `CLAUDE.md`, not `AGENTS.md`" and documents the official adapter: a
  `CLAUDE.md` whose content imports the rules file (`@AGENTS.md` on its
  own line), or a symlink `CLAUDE.md -> AGENTS.md` on platforms that
  support it. Exact adapter target: `CLAUDE.md` at the repository root
  containing the `@AGENTS.md` import. Duplication risk: none for the
  import form (single source of truth); the import is expanded at session
  start.

Both rows enter the compatibility table in `docs/validation/v0.1.0.md` as
`Pending` until the P8 acceptance campaigns record actual dry-run
evidence with the tested tool versions. Until then these are documented
targets, not tested compatibility claims.

## Alternatives

- **Claude Code as the native baseline:** rejected — primary
  documentation explicitly states it reads `CLAUDE.md`, not `AGENTS.md`,
  so it cannot satisfy the native-discovery requirement.
- **Gemini CLI:** rejected as baseline — per <https://agents.md>, it
  requires manual configuration (`.gemini/settings.json`) to read
  `AGENTS.md`; discovery is not native out of the box.
- **Claiming the whole <https://agents.md> tool list:** rejected — the
  spec forbids compatibility claims without per-surface verification and
  release evidence.

## Consequences

- Downstream setup targets root `AGENTS.md` and, when the project uses
  Claude Code, additionally creates the smallest supported adapter
  (`CLAUDE.md` containing `@AGENTS.md`), matching the agent-rule
  placement decision table in `AGENTS-GUIDE.md`.
- Before each reference release, the maintainer re-verifies both primary
  documentation sources; agent behavior can change between releases.
- Any other agent surface remains best effort and must be driven by
  explicit prompting until it is validated and recorded in release
  evidence.
