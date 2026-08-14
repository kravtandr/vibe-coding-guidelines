<!-- provenance
source: {{SOURCE_LOCATOR}}
revision: {{SOURCE_REVISION}}
reference-release: <release version, e.g. v0.1.0, or "ad hoc source">
templates: AGENTS.md, DEPLOYMENT.md, adr/0000-template.md
setup-date: <YYYY-MM-DD>
This header records where these rules came from. It does not grant any
future setup run permission to overwrite this file.
-->

# Agent rules for {{PROJECT_NAME}}

These rules are mandatory for any coding agent working in this
repository. Values below were resolved at setup; a literal unresolved
double-curly placeholder token anywhere in this installed file is a
defect. Every
gate is resolved to a concrete command or to an explicit status (`N/A` or
`BLOCKED`) with a rationale — never to an invented or no-op command.

## Scope

<One or two sentences: what this project is and what part of the
repository these rules govern.>

## Commands and gates

Run commands exactly as written. Each is non-interactive, reproducible
from a clean checkout, and returns a non-zero exit status on failure.

| Gate | Configuration | Command or control | Scope | Rationale |
| --- | --- | --- | --- | --- |
| Setup | <REQUIRED or N/A> | {{SETUP_COMMAND}} | clean checkout | <why> |
| Verification procedure | REQUIRED | {{VERIFY_PROCEDURE}} | whole project | <why> |
| Lint/static analysis | <REQUIRED, N/A, or BLOCKED> | {{LINT_COMMAND}} | <scope> | <why> |
| Fast tests | <REQUIRED, N/A, or BLOCKED> | {{FAST_TEST_COMMAND}} | <scope> | <why> |
| Full tests | <REQUIRED, N/A, or BLOCKED> | {{TEST_COMMAND}} | <scope> | <why> |
| Build/typecheck/package | <REQUIRED, N/A, or BLOCKED> | {{BUILD_COMMAND}} | <scope> | <why> |
| Pre-commit | <REQUIRED, N/A, or BLOCKED> | <hook entrypoint> | staged/affected scope | <why> |
| CI | <REQUIRED, N/A, or BLOCKED> | <workflow or pipeline> | full required scope | <why> |
| Merge protection | <REQUIRED, N/A, or BLOCKED> | <repository setting> | protected branches | <why> |

This table stores configuration, not results. Never record a per-run
`PASS`/`FAIL` here; per-run results belong in the completion report of
the run that produced them and go stale after the next material change.

## Behavior rules

**Preservation.** Do not overwrite or revert unrelated user changes. Do
not replace an existing mechanism because creating a parallel one is
easier. Before deleting, disabling, or replacing existing project
configuration, obtain explicit approval.

**Tests.** New or changed executable behavior MUST have appropriate
automated tests unless the test gate above is explicitly `N/A`. A bug fix
SHOULD include a regression test that fails without the fix.

**Verification before done.** Before reporting work as complete, run the
verification procedure above and every `REQUIRED` gate affected by the
change. Evidence is current only when produced after the final material
change. Report the exact command, exit status, and concise relevant
output. Never claim remote CI passed without observing the actual run for
the relevant revision. If any required result is `FAIL` or `NOT_RUN`, do
not use the words "done", "complete", "fixed", or "passing".

**Baseline failures.** A failure that predates your change stays visible:
report it as `FAIL (pre-existing)`. Never weaken or skip a failing gate,
add an unexplained exclusion, or bypass hooks with `--no-verify` or an
equivalent mechanism.

**Honesty about facts.** Never invent commands, environment names, URLs,
credentials, or repository settings. Ask when a required project fact is
unknown. Never write secret values into files, logs, ADRs, or reports.

## Architecture decision records

ADR directory: {{ADR_PATH}}

Write an ADR before or together with: a new dependency that establishes
project-wide or architectural policy; a new framework, database,
protocol, CI provider, or hook manager; an architecture or
module-boundary change; a compatibility-breaking public-interface change;
any other decision that is expensive or risky to reverse. Routine
dependency updates and easily reversible local choices need no ADR. Use
the next free identifier in the ADR directory.

## Pre-commit and CI

Pre-commit hooks give fast local feedback; CI verifies a revision in a
clean environment; only branch protection or merge rules provide actual
merge enforcement. These are not equivalent, and a green local hook or a
CI config file proves neither a passing CI run nor merge protection. CI
runs the same canonical commands recorded in the table above.

## Deployment

Deployment status: {{DEPLOYMENT_STATUS}}

The runbook is `DEPLOYMENT.md`. Setup never deploys. Any deployment
requires the runbook to be `READY` for the target environment plus
current access and passing pre-deployment gates for the exact revision.
Incomplete or ambiguous runbook content means deployment to that
environment is prohibited.

**Dev environment.** When a dev environment exists and its runbook
section is `READY`, frontend or logic changes that need live
verification MAY be deployed to dev immediately, on the agent's own
initiative, without asking for approval. Follow the runbook's dev deploy
steps and run its post-deployment checks; report each dev deployment
(revision and check results) in the completion report. If no dev
environment exists, this permission does not apply.

**Production.** Production deployments happen only on an explicit user
request — never on the agent's own initiative — and additionally require
explicit user approval after the destination, revision, command,
evidence, and rollback plan have been presented. A dev deployment is
never authorization to deploy the same change to production.

## Monorepo and component scope

Rules in this file apply repository-wide. <If this is a monorepo, list
component-specific commands or nested rules files here; adding a nested
rules file requires an explicit scope decision. Otherwise state: "Single
project; no component-specific rules.">
