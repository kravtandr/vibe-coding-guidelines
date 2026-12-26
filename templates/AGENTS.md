<!-- provenance
source: {{SOURCE_LOCATOR}}
revision: {{SOURCE_REVISION}}
reference-release: <release tag, "unreleased" for an untagged commit, or "ad hoc source">
templates: AGENTS.md, DEPLOYMENT.md, adr/0000-template.md
setup-date: <YYYY-MM-DD>
This records origin, not permission to overwrite project-owned rules.
-->

# Agent rules for {{PROJECT_NAME}}

## Scope and project map

These rules apply repository-wide. <Describe the project, key constraints,
entry points, components and tests in a few lines. Point to narrower
rules and commands where applicable.>

Keep permanent rules and commands here. Load only the context needed:

- **Documentation:** <existing paths and when to consult them for
  architecture, infrastructure and development>. Read `DEPLOYMENT.md`
  before deploying.
- **Skills:** <existing skill names and triggers for recurring tasks;
  omit this bullet if none>. Load a skill only for a matching task.

## Commands and gates

| Gate | Configuration | Command or control | Scope | Rationale |
| --- | --- | --- | --- | --- |
| Setup | <REQUIRED, N/A, or BLOCKED> | {{SETUP_COMMAND}} | clean checkout | <why> |
| Verification procedure | <REQUIRED or BLOCKED> | {{VERIFY_PROCEDURE}} | whole project | <why> |
| Lint/static analysis | <REQUIRED, N/A, or BLOCKED> | {{LINT_COMMAND}} | <scope> | <why> |
| Fast tests | <REQUIRED, N/A, or BLOCKED> | {{FAST_TEST_COMMAND}} | <scope> | <why> |
| Full tests | <REQUIRED, N/A, or BLOCKED> | {{TEST_COMMAND}} | <scope> | <why> |
| Build/typecheck/package | <REQUIRED, N/A, or BLOCKED> | {{BUILD_COMMAND}} | <scope> | <why> |
| Pre-commit | <REQUIRED, N/A, or BLOCKED> | <hook entrypoint> | staged/affected scope | <why> |
| CI | <REQUIRED, N/A, or BLOCKED> | <workflow or pipeline> | full required scope | <why> |
| Merge protection | <REQUIRED, N/A, or BLOCKED> | <repository setting> | protected branches | <why> |

Run `REQUIRED` commands exactly as written. `N/A` means inapplicable;
`BLOCKED` means applicable but not configured. Explain both. Never invent
a command, substitute a no-op, or store per-run results in this table.
Report blocked or unavailable checks as `NOT_RUN` with a reason; `N/A`
has no run result.

## Behavior rules

**Preservation.** Never overwrite or revert unrelated changes. Reuse existing
mechanisms; get explicit approval before deleting, disabling or replacing
configuration.

**Project README.** Always maintain two full root versions: `README.md`
(English, primary) and `README.ru.md` (Russian). Link to both languages
immediately below each title, including the current language. Update both
in the same change; keep instructions, examples and commands equivalent.

**Parallel edits.** Use separate Git worktrees when concurrent edits could
interfere through shared files, generated outputs, the index or branch
switches. If isolation is needed but unavailable, serialize the changes.
Read-only work and non-conflicting edits need no extra worktree.

**Tests.** New or changed executable behavior MUST have automated tests
unless the test gate is explicitly `N/A`. Bug fixes SHOULD include a
regression test that fails without the fix.

**Verification.** After the last material change, run the verification
procedure and every affected `REQUIRED` gate when prerequisites allow.
For each check performed, report the command or control, `PASS` or `FAIL`,
and evidence (exit code and concise output for commands). Note pre-existing
failures in the evidence. Never claim success with an applicable blocker,
failure or missing result. Never weaken checks, add unexplained exclusions
or bypass hooks with `--no-verify` or equivalent.

Local hooks provide feedback, CI verifies a revision, and branch protection
or merge rules enforce checks. CI runs the same canonical full commands.
Only report CI success for an observed run of the exact revision.

**Facts.** Ask rather than invent commands, environments, URLs, credentials
or repository settings. Never expose secrets in files, logs, ADRs or reports.

## Architecture decision records

Use the next free identifier in `{{ADR_PATH}}`. Record decisions before or
with a dependency setting project-wide or architectural policy; a new
framework, database, protocol, CI provider or hook manager; architecture
or module-boundary changes; breaking public interface changes; and other
decisions costly or risky to reverse. Routine updates and easily reversible
local choices need no ADR.

## Deployment

Overall runbook state: {{DEPLOYMENT_STATUS}}. Guideline setup and updates
never deploy. Each deployment requires a `READY` target in `DEPLOYMENT.md`,
current access and passing pre-deployment gates for the exact revision or
artifact. Follow the runbook, including post-deployment checks and rollback
policy.

**Service startup.** Every service intended for deployment MUST have
version-controlled launch configurations for **both Docker Compose and
K3s**, even before a live target exists. Keep both in sync with the service
and document how to run and verify each in `DEPLOYMENT.md`. Preparing both
does not mean deploying twice; use the target's documented method.

**Dev.** After a substantial change, you MUST deploy the verified revision
to the project's designated dev environment without asking for approval.
Judge the combined runtime impact, not diff size: changes to user-visible
UI, behavior, APIs, data handling or effective runtime configuration count.
Docs, tests, formatting and refactors alone with no runtime impact do not
trigger deployment. If dev does not exist, skip it. If the target is unclear
or a prerequisite is missing, do not deploy; report the blocker. Never
substitute another environment. Report each deployment's revision and
check results, including failures.

**Production.** Require an explicit user request for this deployment and
separate explicit approval after presenting the target, revision, command,
evidence and rollback plan. A dev deployment never authorizes production.
