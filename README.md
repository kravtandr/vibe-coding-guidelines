# vibe-coding-guidelines

[English](README.md) · [Русский](README.ru.md)

> **Are you a coding agent?** Stop here and read
> [AGENTS-GUIDE.md](AGENTS-GUIDE.md) instead — it is the normative setup
> procedure you must follow. This README is the human-facing overview and
> is not sufficient to apply the guidelines.

A reference repository for installing a consistent, verifiable AI-assisted
development workflow into other repositories. It is a **playbook**: an
agent-facing setup guide plus canonical templates. It is **not** an
application template, a project generator, an installer CLI, or a
synchronization service.

**Current release: `v0.2.0` (2026-12-26).** Use this version for new projects.
If upgrading from `v0.1.0`, read the [migration notes](CHANGELOG.md),
especially the changes to automatic dev deployment.

## What applying it gives a project

- Two full project READMEs: `README.md` (English, primary) and
  `README.ru.md` (Russian). Both link to both languages below the title.
  Update both versions in the same change.
- A compact root `AGENTS.md` with permanent rules, exact project commands,
  a project map and key constraints. Detailed architecture, infrastructure,
  development and deployment instructions stay in documentation. Agents
  load specialized skills only for matching recurring tasks.
- One source of shared rules for Codex CLI and Claude Code. Check actual
  loading before adding an import. Use separate Git worktrees for parallel
  changes when they could interfere, not for every task.
- A deployment runbook (`DEPLOYMENT.md`). **Substantial runtime changes
  deploy automatically to the designated dev environment without asking**
  when that target is ready and prerequisites pass. Setup never deploys.
  Production always requires an explicit request and separate approval.
- An adoption ADR recording the source revision and material decisions,
  plus pre-commit and CI wiring that reuses the project's own stack.

## How to apply it

Give your coding agent the following prompt. For a local checkout,
replace the URL with `/path/to/vibe-coding-guidelines`.

> Use the AI-assisted development guidelines from
> `https://github.com/kravtandr/vibe-coding-guidelines` at tag `v0.2.0`.
> Read `AGENTS-GUIDE.md`, audit this project and show the proposed artifacts
> and gate matrix. Check existing monitoring. Unless already decided, ask
> whether I want Prometheus metrics, Grafana dashboards, both or no changes
> to monitoring. Apply the setup, adding only monitoring changes I approve.
> For each service intended for deployment, prepare and document both
> Docker Compose and K3s launch configurations, even if no target exists yet.
> Do not deploy during setup. Preserve existing instructions and configuration.
> Record the source revision and verification evidence.

Resolve a tag to its full commit SHA and record that SHA in the adoption
ADR and provenance header of the installed `AGENTS.md`. Never record a
mutable branch name as the revision. An uncommitted draft requires the
owner's approval of its exact content digest, not the SHA of the clean base.

## Bootstrap and update model

Applying the guide is an explicit, one-shot bootstrap. Installed files
become project-owned immediately. The same revision against unchanged
inputs makes no file changes. Report `NO-OP` only after all required
checks pass again with current evidence. Updates are reviewed manual
migrations per `AGENTS-GUIDE.md` Part 1; no automatic synchronization
or overwriting downstream customizations.

## Compatibility scope

Claude Code 2.1.277+ supports native `AGENTS.md` loading, subject to version,
settings and other instruction files. Preserve working `CLAUDE.md` imports;
add `@AGENTS.md` only when needed and supported. Check actual launch
directories for both Claude Code and Codex CLI. See [ADR-0003](docs/adr/0003-agent-instruction-discovery.md)
and [v0.2.0 evidence](docs/validation/v0.2.0.md). Discovery checks do not
establish end-to-end compatibility. Other agents are best effort.

## Hooks, CI, and merge protection are three different things

- **Pre-commit hooks** — fast local feedback; bypassable, never
  authoritative.
- **CI** — verifies a revision in a clean environment; a CI config file
  alone proves nothing about merges.
- **Branch protection / merge rules** — the only actual merge
  enforcement, configured in repository settings by an owner.

The guide keeps these statuses separate and reports exact owner actions
when it cannot verify remote settings.

## Changing the reference rules

Propose changes via pull request. Material rule changes need review
against the design spec and, where behavior is affected, updated
acceptance evidence before release. This repository validates itself:
`python3 scripts/validate.py` (structure, README language links,
placeholders, template/guide consistency, links) runs locally and in CI — see
[ADR-0001](docs/adr/0001-reference-validation-tooling.md).

### Versioning

Releases use annotated tags with semantic-style versions. A new or
strengthened `MUST`, a change to status semantics or a change to the
template placeholder contract is a breaking change. Before 1.0, bump the
minor version and mark the change `BREAKING` in [CHANGELOG.md](CHANGELOG.md)
with migration notes. Editorial changes increment the patch version.
