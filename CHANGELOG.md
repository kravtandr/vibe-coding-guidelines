# Changelog

Material rule, template, compatibility, and migration changes by
reference release. A release here never implies automatic downstream
synchronization; downstream projects migrate explicitly per
`AGENTS-GUIDE.md` Part 1.

Marking policy: a breaking change (a new or strengthened MUST, changed
status semantics, or a changed template placeholder contract) is labeled
**BREAKING** with migration notes; before 1.0 it increments the minor
version. Editorial changes increment the patch version.

## Changes since v0.2.0

- **BREAKING — service startup:** for each service intended for deployment,
  keep both Docker Compose and K3s launch configurations. When migrating,
  reuse existing files, add the missing path and document both in
  `DEPLOYMENT.md`. No live environment is needed to prepare them.

## [v0.2.0] — 2026-12-26

### BREAKING — migration from v0.1.0

- **Project READMEs:** keep `README.md` as the primary English version
  and `README.ru.md` as a full Russian translation. Preserve existing
  content, link to both languages below each title and update both together.
- **Dev:** the July tag excluded deployments during routine coding. The
  untagged August revision allowed some dev deployments. This version
  **requires** automatic dev deployment for substantial runtime changes
  without per-request approval when the designated target is ready and
  checks pass. Review `AGENTS.md` and `DEPLOYMENT.md` together: identify
  dev or record its absence, reconcile conflicting policies with the owner
  and keep production approval separate. Setup and updates never deploy.
- **Gates:** allow `BLOCKED` for unresolved Setup and Verification procedure;
  the latter is never `N/A`. Keep known controls `REQUIRED` during temporary
  loss of access and report `NOT_RUN`. Separate configuration, evidence,
  artifact status and overall outcome per `AGENTS-GUIDE.md` Part 1.
- **Parallel changes:** use separate Git worktrees when needed to prevent
  interference; serialize if necessary isolation is unavailable.

### Other changes

- Prefer verified native Claude Code loading where available (2.1.277+).
  Recheck normal launch directories, including subdirectories. Keep working
  imports and project-owned instructions; never maintain a duplicate copy.
- Keep shared rules, commands, constraints and a short map in `AGENTS.md`.
  Reference documentation and specialized skills on demand. The eleven
  double-curly template values are unchanged.
- Exclude Markdown backticks from URLs in the external-link validator.
  Add offline tests for deduplication and genuine HTTP errors.

Use the manual migration in `AGENTS-GUIDE.md` Part 1. Do not move the old
release tag. See [v0.2.0 verification scope](docs/validation/v0.2.0.md).

## [v0.1.0] — 2026-07-13

First release. Scope:

- Canonical downstream rules template `templates/AGENTS.md` (single
  normative source) with an eleven-value placeholder contract and a
  five-field provenance header.
- Deployment runbook template `templates/DEPLOYMENT.md` with fail-closed
  readiness states, and ADR template `templates/adr/0000-template.md`.
- Setup and routine coding do not deploy; production requires explicit
  user approval for the requested deployment.
- Agent-facing setup guide `AGENTS-GUIDE.md`: authority and status rules,
  read-only audit, decision tables, application procedure, verification
  and idempotency checks, fixed completion-report template.
- Self-validation (`python3 scripts/validate.py`, ADR-0001) and GitHub
  Actions CI.
- Baseline agent surface decision (ADR-0002): OpenAI Codex CLI (native
  root `AGENTS.md` discovery); Claude Code via the documented `CLAUDE.md`
  import adapter.

Known limitations of v0.1.0:

- The manual update workflow is **unvalidated** unless
  `docs/validation/v0.1.0.md` records evidence for brownfield assertions
  4–5 (they are optional for this release). Until then, treat updates as
  preservation-only decision support.
- No downstream lock file or managed ownership blocks; no automatic
  three-way merge on update.
- Compatibility claims are limited to the surfaces listed in
  `docs/validation/v0.1.0.md`.
