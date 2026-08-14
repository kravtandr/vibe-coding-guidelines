# Changelog

Material rule, template, compatibility, and migration changes by
reference release. A release here never implies automatic downstream
synchronization; downstream projects migrate explicitly per
`AGENTS-GUIDE.md` Part 1.

Marking policy: a breaking change (a new or strengthened MUST, changed
status semantics, or a changed template placeholder contract) is labeled
**BREAKING** with migration notes; before 1.0 it increments the minor
version. Editorial changes increment the patch version.

## [Unreleased] — v0.1.0 baseline

First release. Scope:

- Canonical downstream rules template `templates/AGENTS.md` (single
  normative source) with an eleven-value placeholder contract and a
  five-field provenance header.
- Deployment runbook template `templates/DEPLOYMENT.md` with fail-closed
  readiness states, and ADR template `templates/adr/0000-template.md`.
- Split deployment policy by environment: when a `READY` dev environment
  exists, agents may deploy frontend or logic changes that need live
  verification to dev on their own initiative, without per-request
  approval; production deployments still require an explicit user
  request and explicit user approval, and a dev deployment never
  substitutes for production approval.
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
