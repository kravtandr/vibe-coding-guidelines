# ADR-0003: Verify instruction loading before adding an adapter

## Status

Accepted for v0.2, 2026-12-26. Supersedes [ADR-0002](0002-baseline-agent-surface.md).

## Context

The July baseline used Claude Code 2.1.207. Newer clients can load the
same repository rules as Codex without a separate file, but effective
instructions depend on settings and the launch directory.

## Decision

Keep repository-wide policy in root `AGENTS.md`. Prefer verified native
loading, preserve working imports and add an import only if needed. Use
[the setup decision table](../../AGENTS-GUIDE.md#agent-rule-placement).

- [Claude Code memory](https://code.claude.com/docs/en/memory#agents-md):
  direct loading starts at 2.1.277. Some sessions before 2.1.281 lack it.
  The default `claude-md-or-agents-md` prefers project or local Claude
  instructions on the path upwards. Personal `~/.claude/CLAUDE.md` alone
  does not suppress the project `AGENTS.md`. `claude-md-and-agents-md`
  loads both. `claude-md` needs an import; `managed-only` cannot be fixed
  with a project file. Also check disabled support and launch flags.
- A root `CLAUDE.md` can import `@AGENTS.md` on a line outside code spans
  and fences. Resolve imports relative to the importing file. Launching
  below the root may put the imported file outside the working directory;
  check external import permissions and nested rules in that session.
  `/memory` and `/context` may not list direct loads before 2.1.280.
- [Codex instructions](https://developers.openai.com/codex/guides/agents-md):
  discovery picks at most one file per level on the way from project root
  to launch directory. Check overrides and `project_doc_max_bytes` before
  concluding that a file was read. Where available, use
  `codex debug prompt-input` locally; do not publish full prompt contents.

## Alternatives

Always creating `CLAUDE.md` can change native discovery, including nested
rules. Always removing it breaks clients that need imports. Maintaining
copies lets their rules drift independently. None is a safe default.

## Consequences

Recheck each supported client and launch mode before release. Loading a
file is not evidence of following its rules. See the separate
[v0.2.0 verification record](../validation/v0.2.0.md).
