# vibe-coding-guidelines

> **Are you a coding agent?** Stop here and read
> [AGENTS-GUIDE.md](AGENTS-GUIDE.md) instead — it is the normative setup
> procedure you must follow. This README is the human-facing overview and
> is not sufficient to apply the guidelines.

A reference repository for installing a consistent, verifiable AI-assisted
development workflow into other repositories. It is a **playbook**: an
agent-facing setup guide plus canonical templates. It is **not** an
application template, a project generator, an installer CLI, or a
synchronization service.

## What applying it gives a project

- Root `AGENTS.md` with concrete, testable agent behavior rules: exact
  project commands, quality gates with explicit applicability, ADR
  triggers, and a fail-closed deployment policy. `AGENTS.md` is the
  single universal rules file even when one repository is worked on by
  several agents: Codex CLI discovers it natively, Claude Code reads it
  through a one-line `CLAUDE.md` import adapter (`@AGENTS.md`), and any
  other adapter only references it — rules are never duplicated per
  agent.
- A deployment runbook (`DEPLOYMENT.md`) that blocks deployment while it
  is incomplete.
- An adoption ADR recording the source revision and every material
  decision.
- Pre-commit and CI wiring that reuses the project's own stack — the
  reference is language- and CI-platform-agnostic and never invents
  commands.

## How to apply it

Ask your coding agent (see validated surfaces below):

> Use the AI-assisted development guidelines from
> `/path/to/vibe-coding-guidelines` at revision `v0.1.0`. Read
> `AGENTS-GUIDE.md`, audit this project, show the proposed artifacts and
> gate matrix, then apply the setup. Preserve existing instructions and
> configuration. Record the source revision and verification evidence.

Remote form:

> Use the AI-assisted development guidelines from
> `https://github.com/kravtandr/vibe-coding-guidelines` at revision
> `v0.1.0`. Read `AGENTS-GUIDE.md`, audit this project, show the proposed
> artifacts and gate matrix, then apply the setup. Preserve existing
> instructions and configuration. Record the source revision and
> verification evidence.

The applying agent MUST resolve the tag to its full commit SHA and record
that SHA in the adoption ADR and in the provenance header of the
installed `AGENTS.md`. A mutable branch name is not a valid recorded
source.

## Bootstrap and update model

Applying the guide is an explicit, one-shot bootstrap. Installed files
become project-owned immediately. Re-running the same revision against
unchanged inputs changes nothing (`NO-OP`). Updates are explicit,
reviewed manual migrations per `AGENTS-GUIDE.md` Part 1 — there is **no
automatic downstream synchronization**, and this reference never
overwrites downstream customizations. v0.1 guarantees preservation, not
an automatic clean upgrade; the update workflow's validation status is
recorded in [CHANGELOG.md](CHANGELOG.md).

## Validated compatibility scope

Compatibility is claimed only for agent surfaces with recorded evidence
in [docs/validation/v0.1.0.md](docs/validation/v0.1.0.md); the baseline
decision is [ADR-0002](docs/adr/0002-baseline-agent-surface.md). Any
other agent can still be pointed at `AGENTS-GUIDE.md` by explicit prompt,
but automatic discovery and adapter behavior are not supported claims.
This README makes no universal-agent-compatibility claim.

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
`python3 scripts/validate.py` (structure, placeholders, template/guide
consistency, links) runs locally and in CI — see
[ADR-0001](docs/adr/0001-reference-validation-tooling.md).

### Versioning

Releases are annotated tags with semantic-style versions. Breaking = a
new or strengthened MUST, changed status semantics, or a changed template
placeholder contract; before 1.0 a breaking change increments the minor
version and is marked in [CHANGELOG.md](CHANGELOG.md) with migration
notes. Editorial changes increment the patch version.

---

## Кратко по-русски

Это референс-репозиторий: плейбук для установки проверяемого процесса
агентной разработки в другие репозитории. Агенту даётся команда прочитать
`AGENTS-GUIDE.md` (пример выше), провести аудит проекта, показать
предложение и применить установку, сохранив всё существующее. Установка —
разовая, обновления — только явные ручные миграции, автосинхронизации
нет. Совместимость заявляется только для поверхностей с записанными
доказательствами в `docs/validation/`. Локальные хуки, CI и защита веток —
три разных механизма, и гайд никогда не выдаёт один за другой.
