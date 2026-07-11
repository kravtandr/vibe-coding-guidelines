# Design: AI-Assisted Development Reference Repository

**Date:** 2026-07-11
**Status:** Approved (pending user review of this spec)

## Purpose

This repository (`vibe-coding-guidelines`) is a reference for AI-assisted development
rules. It is not a project itself — it is a playbook that coding agents in *other*
projects read and apply. Usage model is hybrid:

1. In a new project, the user tells the agent: "Read AGENTS-GUIDE.md from
   vibe-coding-guidelines and set this project up according to it."
2. The agent follows the guide's setup procedure: it copies and adapts templates,
   and generates stack-specific configs (CI, pre-commit) itself, because the
   reference is language- and platform-agnostic.

## Key decisions

- **Language-agnostic:** no ready-made configs for specific languages or CI
  platforms. Quality gates are described as requirements ("what must be checked");
  the agent writes concrete configs for the project's stack.
- **Docs in English** (agents follow English instructions more reliably; portable
  across teams). README may be in Russian — it is for the human owner.
- **Mandatory gates:** ADR for significant decisions, CI, pre-commit hook, tests
  for new logic, and verification-before-done (the agent may not claim work is
  complete without running tests/linters and showing their output).
- **Recommended but non-blocking practices** (listed in a separate section, not
  enforced): TDD, Conventional Commits, plan-before-code for non-trivial tasks.
- **Deployment is documented per-project** via a template; the rule is "deploy
  only as described in DEPLOYMENT.md".

## Repository structure

```
vibe-coding-guidelines/
├── README.md              # for the human: purpose, how to apply to a project,
│                          # example prompt for the agent, how to update rules
├── AGENTS-GUIDE.md        # for the agent: rules + setup procedure
└── templates/
    ├── AGENT.md           # rules template copied into new projects
    ├── DEPLOYMENT.md      # deployment runbook template (test/prod environments)
    └── adr/
        └── 0000-template.md   # ADR template
```

## File contents

### README.md (human-facing, Russian allowed)

- What this repository is and why it exists.
- How to use it in a new project: the exact prompt to give an agent
  (e.g. "Read AGENTS-GUIDE.md from <path/URL> and set up this project").
- How to evolve the rules (edit here, downstream projects pick up on next setup).

### AGENTS-GUIDE.md (agent-facing, English) — the core

Two parts:

**Part 1 — Rules** (permanent behavior rules for agents working in a project
set up from this reference):

- Write verifiable, testable code; new logic requires tests.
- Verification-before-done (hard gate): never claim "done"/"fixed"/"passing"
  without running the project's tests and linters and showing the output.
- ADR (hard gate): significant architectural decisions must be recorded as an
  ADR before or with the implementation. "Significant" = new dependency,
  architecture change, technology choice, hard-to-reverse decisions.
- CI requirements (platform-agnostic): the pipeline must gate merges on
  lint, tests, and build; the agent creates the config for whatever platform
  the project uses.
- Pre-commit hook requirements: lint + fast tests on changed code; commits
  must not bypass hooks (`--no-verify` is forbidden).
- Deployment: only as described in the project's DEPLOYMENT.md; never invent
  deploy commands.

**Part 2 — Setup procedure** (numbered steps the agent executes in a new project):

1. Detect the project's stack and existing tooling.
2. Copy `templates/AGENT.md`, fill placeholders with the project's real
   commands; place it as the project's agent-rules file.
3. Set up a pre-commit hook (lint + fast tests), using the stack's native
   tooling.
4. Create a CI pipeline for the project's platform with lint/test/build gates.
5. Create `docs/adr/` and copy the ADR template; write ADR-0001 recording the
   adoption of these guidelines.
6. Copy `templates/DEPLOYMENT.md`, fill it in with the user (environments,
   commands, rollback); if deployment doesn't exist yet, leave it marked TODO
   with the structure in place.
7. Report completion as a checklist of what was installed, with verification
   output (hooks fire, CI config lints, tests run).

**Part 3 — Recommended, non-blocking practices:** TDD, Conventional Commits,
plan-before-code for non-trivial tasks.

### templates/AGENT.md

Rules template copied into new projects. Placeholders: `{{PROJECT_NAME}}`,
`{{TEST_COMMAND}}`, `{{LINT_COMMAND}}`, `{{BUILD_COMMAND}}`. Contains the
condensed behavior rules (same gates as the guide) + the project's concrete
commands + pointers to `docs/adr/` and `DEPLOYMENT.md`.

### templates/DEPLOYMENT.md

Deployment runbook template with placeholders:

- **Environments:** table of environments (test/staging, prod — only those the
  project actually has), URLs, access notes.
- **Deploy to test:** exact commands/steps.
- **Deploy to prod:** exact commands/steps; rule: prod deploys only after a
  verified test deploy and explicit user approval.
- **Rollback:** how to revert each environment.
- **Post-deploy verification:** what to check after deploying (health checks,
  smoke tests).

### templates/adr/0000-template.md

Standard ADR format: Title, Status, Context, Decision, Consequences. Header
comment stating when an ADR is required.

## Out of scope (YAGNI)

- Ready-made configs for specific languages, test frameworks, or CI platforms.
- Enforcement tooling in this repo itself (it contains only Markdown).
- Versioning/sync mechanism between this repo and downstream projects — updates
  are picked up manually by re-running setup.

## Testing / acceptance

This repo is documentation; acceptance = a dry run: give a fresh agent in a
sample project the README's prompt and confirm it can execute the setup
procedure without asking what the guide meant.
