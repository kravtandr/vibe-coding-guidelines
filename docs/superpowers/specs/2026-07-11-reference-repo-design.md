# Design and Delivery Plan: AI-Assisted Development Reference Repository

**Date:** 2026-07-11

**Status:** Draft — awaiting user review

**Target release:** v0.1.0

## Summary

`vibe-coding-guidelines` is a reference repository for installing a consistent,
verifiable AI-assisted development workflow into other repositories. It is a
playbook, not an application template and not a project generator.

For v0.1, applying the guide is an explicit, one-shot bootstrap. The setup
records the exact source revision used, preserves existing project-owned
configuration, and may be re-run safely. Updates are explicit, reviewed manual
migrations; there is no automatic downstream synchronization.

The reference is language- and CI-platform-agnostic. It defines what a project
must verify and how an agent must behave, while the applying agent adapts the
implementation to the project's existing stack and tools.

## Goals

- Give coding agents concrete, testable behavior rules rather than general
  recommendations.
- Install project-specific rules and quality gates without assuming a language,
  framework, hook manager, or CI provider.
- Work safely in both new and existing repositories.
- Preserve existing instructions, tooling, and unrelated local changes.
- Make gate applicability explicit instead of inventing meaningless commands.
- Require current evidence before an agent reports work as complete.
- Distinguish local feedback, CI results, and actual merge enforcement.
- Make incomplete or undocumented deployment fail closed.
- Make adoption reproducible by recording a trusted source and immutable
  revision.
- Keep the v0.1 repository small enough to understand and audit.

## Non-goals

- Providing ready-made CI, linter, formatter, test-framework, or hook-manager
  configurations for every stack.
- Supporting every coding agent or IDE-specific instruction format in v0.1.
- Installing a background synchronization service in downstream repositories.
- Automatically overwriting downstream customizations during an update.
- Configuring external repository settings without the required access and
  explicit authorization.
- Deploying an application as part of guideline setup.
- Replacing organization-level security policy, access controls, or branch
  protection with behavioral instructions.
- Building an installer or CLI before the documented workflow has been
  validated by dry runs.

## Normative language and statuses

The words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** are
normative. A downstream project may depart from a **SHOULD** with a documented
rationale. It may not silently depart from a **MUST**.

Gate configuration and gate verification are separate.

Every gate has one configuration status in the project rules:

- `REQUIRED` — the gate applies and has an exact command or control;
- `N/A` — the capability genuinely does not apply, with a concrete rationale;
- `BLOCKED` — the gate applies, but a command, decision, access right, or
  configuration is missing.

Every `REQUIRED` gate has one per-run result in the completion report:

- `PASS` — the exact recorded command or control was verified successfully;
- `FAIL` — verification ran and failed;
- `NOT_RUN` — verification was not attempted or could not safely be attempted,
  with a reason.

Per-run results MUST NOT be stored as current truth in `AGENTS.md`; they become
stale after the next material project change. Missing tooling is not
automatically `N/A`, and a no-op such as `true` is not a valid gate.

Every setup artifact is reported as `CREATED`, `MERGED`, `UNCHANGED`, `N/A`, or
`BLOCKED`.

The overall setup result is:

- `COMPLETE` when every required artifact is ready, no gate or runbook state is
  `BLOCKED`, and every `REQUIRED` gate has current `PASS` evidence;
- `PARTIAL` when safe useful work was completed but any required artifact is
  `BLOCKED`, any gate or runbook state is `BLOCKED`, or any required result is
  `FAIL` or `NOT_RUN`;
- `BLOCKED` when no useful safe project change could be made because the source,
  authority, or a prerequisite decision was unavailable;
- `NO-OP` when a repeated run requires no file changes, no runbook state is
  `BLOCKED`, and every `REQUIRED` gate has a current `PASS` result under the
  freshness rules below.

A `PARTIAL` result MUST carry exactly one qualifier in the report:

- `PARTIAL — external actions pending`: every locally executable required
  artifact and gate is ready, and the only remaining items are enumerated
  owner actions, such as an initial remote CI run or a branch-protection
  change. This is the expected first-run outcome for a hosted repository and
  is not a failure.
- `PARTIAL — work blocked`: at least one local artifact, decision, or gate is
  `BLOCKED`, `FAIL`, or `NOT_RUN` independently of external owner actions.

For a `PARTIAL` or `BLOCKED` result, an agent MUST NOT use the words “done”,
“complete”, “fixed”, or “passing”.

Local command evidence is current only when produced after the final material
change. A previously observed CI run remains current only for the exact
unchanged commit it verified. A remote repository control such as merge
protection MUST be re-inspected during the current setup run. If that read-only
inspection is unavailable, its result is `NOT_RUN`.

## Roles and authority

- **Reference maintainer:** owns policy, templates, releases, and compatibility
  claims.
- **Applying agent:** audits a downstream project, proposes and makes authorized
  local changes, verifies them, and reports evidence and blockers.
- **Downstream project owner:** supplies project-specific facts and authorizes
  material choices or external changes.
- **Reviewer:** performs an independent review or dry run before a reference
  release is approved.

A request to apply this guide authorizes reversible, project-local edits needed
by the setup procedure and non-destructive local verification. It does not
authorize unrelated work or external state changes.

The applying agent MUST obtain explicit approval before:

- replacing, deleting, or disabling existing project configuration;
- resolving a conflict between existing project policy and a mandatory rule;
- adding or removing a dependency or repository-wide tool;
- choosing a CI provider when the project does not identify one;
- changing repository settings, required checks, secrets, or branch protection;
- committing, pushing, opening a pull request, or triggering a remote workflow;
- running a deployment or another command that mutates an external system.

Approval to resolve a policy conflict does not waive a **MUST**. The owner may
choose a compliant resolution; if the incompatible policy remains, the affected
artifact and overall setup remain `BLOCKED`.

The applying agent MUST NOT:

- overwrite or revert unrelated user changes;
- replace an existing mechanism merely because creating a parallel one is
  easier;
- invent commands, environment names, URLs, credentials, or repository settings;
- weaken or skip a failing gate to obtain a successful result;
- bypass hooks with `--no-verify` or an equivalent mechanism;
- expose secret values in files, logs, ADRs, or verification reports;
- deploy as part of the setup procedure.

If one item is blocked, the agent MUST identify only that item as `BLOCKED` and
continue independent safe work.

## Key design decisions

### Canonical downstream rules

The canonical downstream rules file is root-level `AGENTS.md`. The template is
therefore named `templates/AGENTS.md`, not `templates/AGENT.md`.

`templates/AGENTS.md` is the normative source for downstream behavior rules.
`AGENTS-GUIDE.md` defines how those rules are installed and verified; it SHOULD
refer to rule sections rather than maintain a second, independently worded copy.

If a selected coding agent does not discover `AGENTS.md`, setup MAY create a
thin adapter or compact mirror at that agent's officially supported project
path. The path and behavior MUST be verified against current primary
documentation and recorded in the completion report. Setup MUST NOT guess a
filename or create adapters for agents the project does not use.

### Language and platform neutrality

The reference contains requirements and decision tables, not a matrix of
ready-made stack-specific configurations. Applying agents MUST reuse existing
project-native commands and tooling where possible. Generated CI and hook
configuration MUST be validated for the detected platform before it is reported
as ready.

Support outside the ecosystems and agent surfaces listed in the release's
validation evidence is best effort, not a tested compatibility claim.

### Hard gates and recommendations

The baseline hard gates are:

- appropriate automated tests for new or changed executable behavior;
- verification-before-done;
- ADRs for significant, hard-to-reverse decisions;
- repository-tracked pre-commit configuration when applicable;
- CI for collaborative hosted repositories when applicable;
- explicit deployment readiness and a fail-closed deployment policy.

TDD, Conventional Commits, and plan-before-code for non-trivial tasks are
recommended but non-blocking.

### Enforcement boundaries

Pre-commit hooks provide fast local feedback. CI verifies a revision in a clean
environment. Branch protection or merge rules provide actual merge enforcement.
The guide MUST NOT claim these are equivalent.

### Documentation language

Agent-facing normative documentation and templates are written in English.
`README.md` MAY be in Russian or bilingual because it is primarily human-facing.

### Reference versioning

Reference releases use annotated tags with semantic-style versions. A change
that adds or strengthens a **MUST**, changes status semantics, or changes the
template placeholder contract is breaking: before 1.0 it increments the minor
version, and `CHANGELOG.md` MUST mark it as breaking with migration notes.
Editorial and clarifying changes increment the patch version. The repository
carries an explicit `LICENSE`; downstream projects copy installed templates
under its terms.

### Reference-repository verification

Although this repository is documentation-heavy, it MUST validate itself. Its
own verification covers Markdown structure, internal and external links,
unexpected unresolved placeholders, and consistency between the guide and
templates. Its CI implementation is selected for the actual hosting platform
and recorded in an ADR; it is not a downstream stack template.

## Source acquisition, trust, and provenance

The preferred invocation identifies a repository or local path and a revision:

> Use the AI-assisted development guidelines from `<repository URL or local
> path>` at revision `<tag or commit>`. Read `AGENTS-GUIDE.md`, audit this
> project, show the proposed artifacts and gate matrix, then apply the setup.
> Preserve existing instructions and configuration. Record the source revision
> and verification evidence.

The applying agent MUST:

1. Treat the reference as trusted only because the user selected it; it MUST NOT
   silently substitute another source.
2. Resolve a mutable branch or tag to an immutable commit when the source is a
   Git repository.
3. For a non-Git source, record one content digest covering the guide and every
   template used; describe it as an ad hoc source, not a released revision.
4. Treat a dirty reference worktree as `BLOCKED` unless the user explicitly
   approves that exact content digest; never describe dirty content as a
   release.
5. Read `AGENTS-GUIDE.md` and all templates from the same revision.
6. Stop with `BLOCKED` if a raw-file URL does not allow the referenced sibling
   templates to be retrieved from the same revision.
7. Record the source locator and resolved revision or digest in the adoption
   ADR and in a provenance header in the installed `AGENTS.md`. The header
   format is defined once in `templates/AGENTS.md` and MUST contain exactly
   these facts: the source locator; the resolved immutable revision or content
   digest; the reference release version when one exists; the template file
   names used; and the setup date. The update procedure below depends on these
   fields, so an installed header missing any of them makes that artifact
   `BLOCKED` for updates.
8. Never execute scripts obtained from the reference merely because they were
   downloaded; scripts are subject to the same review and authorization as
   other project changes.

The installed files become downstream-project-owned immediately after setup.
The provenance header does not grant future setup runs permission to overwrite
them.

For v0.1, updating a downstream project is an explicit, conservative manual
migration:

1. Select a new immutable reference revision.
2. Retrieve the old template revision recorded downstream.
3. Compare the old template, the current project-owned file, and the new
   template.
4. Propose the minimum merge while preserving local adaptations.
5. Report conflicts instead of resolving them by overwrite.
6. Re-run every applicable gate and update the recorded revision only after the
   merge is accepted.

Because v0.1 deliberately has no downstream lock file or managed ownership
blocks, it cannot reconstruct the exact previously rendered project-specific
file. The comparison above is decision support, not an automatic three-way
merge. When intent is ambiguous, the existing downstream content wins and the
update is `BLOCKED` for that artifact. v0.1 guarantees preservation, not an
automatic clean upgrade.

A same-revision re-run against unchanged project inputs MUST produce no tracked
file changes.

## Target repository structure

```text
vibe-coding-guidelines/
├── README.md
├── LICENSE
├── AGENTS-GUIDE.md
├── CHANGELOG.md
├── templates/
│   ├── AGENTS.md
│   ├── DEPLOYMENT.md
│   └── adr/
│       └── 0000-template.md
└── docs/
    ├── adr/
    │   └── 0001-reference-validation-tooling.md
    ├── superpowers/specs/
    │   └── 2026-07-11-reference-repo-design.md
    └── validation/
        └── v0.1.0.md
```

This is the minimum core-content structure. Host-native CI files and the
minimal validator configuration are mandatory implementation artifacts selected
by `docs/adr/0001-reference-validation-tooling.md` and added alongside it.

## File responsibilities

### `README.md`

Human-facing entry point containing:

- what this repository is and is not;
- the validated compatibility scope;
- an exact local-path invocation example;
- an exact remote invocation whose tag or branch is resolved and pinned to a
  full commit SHA;
- the one-shot bootstrap and explicit update model;
- the distinction between local hooks, CI, and branch protection;
- how to propose and review changes to the reference rules.

README MUST NOT promise automatic downstream updates or claim universal agent
compatibility.

### `AGENTS-GUIDE.md`

Agent-facing setup guide with four parts:

1. Safety, authority, statuses, and preservation rules.
2. Read-only audit and decision tables.
3. Application procedure for rules, ADRs, commands, hooks, CI, and deployment
   documentation.
4. Verification, idempotency check, and completion report.

The guide is written as checklists and decision tables rather than narrative
prose, so that an applying agent's adherence can be checked step by step. Part
4 defines a fixed completion-report template with named sections matching
Phase 7; an applying agent MUST fill that template rather than compose a
free-form report.

The guide MUST state when project-specific clarification is appropriate. A
question about an unknown project fact is allowed; a question caused solely by
ambiguity in the guide is a defect in the guide.

### `templates/AGENTS.md`

Canonical downstream behavior-rules template. It contains:

- project name, scope, and provenance;
- exact project commands and gate configuration states;
- preservation of unrelated changes;
- tests for new or changed executable behavior;
- verification-before-done;
- treatment of baseline failures and partial verification;
- ADR triggers and the project's ADR path;
- pre-commit and CI responsibilities;
- deployment status and a pointer to `DEPLOYMENT.md`;
- monorepo or component-specific instructions when applicable.

Required values are:

- `{{PROJECT_NAME}}`
- `{{SOURCE_LOCATOR}}`
- `{{SOURCE_REVISION}}`
- `{{SETUP_COMMAND}}`
- `{{LINT_COMMAND}}`
- `{{FAST_TEST_COMMAND}}`
- `{{TEST_COMMAND}}`
- `{{BUILD_COMMAND}}`
- `{{VERIFY_PROCEDURE}}`
- `{{ADR_PATH}}`
- `{{DEPLOYMENT_STATUS}}`

Each value is resolved to a concrete value or an explicit status and rationale.
Literal unresolved placeholders are forbidden in an installed project.

### `templates/DEPLOYMENT.md`

Deployment runbook template containing:

- per-environment and overall runbook state: `N/A`, `BLOCKED`, or `READY`;
- environments, destinations, and access mechanism names;
- exact deploy steps for each applicable environment;
- revision or artifact-selection method;
- pre-deployment gates;
- rollback procedure and rollback decision policy;
- post-deployment health and smoke checks;
- production approval requirements.

Secret names or access mechanisms MAY be documented; secret values MUST NOT be.

Runbook state describes documentation completeness, not permission for a current
deployment. The overall state is `N/A` when no deployment environment exists,
`READY` when every applicable environment is `READY`, and `BLOCKED` when at
least one applicable environment is incomplete. Current credentials, passing
evidence for a particular revision, and explicit production approval are
execution-time preconditions checked separately.

### `templates/adr/0000-template.md`

ADR format containing Title, Status, Context, Decision, Alternatives, and
Consequences. It also explains the ADR triggers defined below.

### `docs/adr/`

Contains decisions for this reference repository itself. v0.1 starts with the
choice of its documentation-validation tooling and host-native CI. Downstream
projects receive the template but not these reference-specific decisions.

### `CHANGELOG.md`

Records material rule, template, compatibility, and migration changes by
reference release. It does not imply automatic synchronization.

### `docs/validation/v0.1.0.md`

Records acceptance campaigns and assertions, fixture revisions, exact prompts,
agent/tool versions, resulting diffs, verification commands and exit codes, and
the final pass/fail verdict for the release.

## Agent-rule placement

Every downstream project receives root `AGENTS.md`. Additional targets follow
this decision table:

| Detected state | Required behavior |
| --- | --- |
| Root `AGENTS.md` is absent | Create it from the canonical template. |
| Root `AGENTS.md` already contains equivalent rules | Preserve it and report `UNCHANGED`; do not duplicate rules. |
| Root `AGENTS.md` contains compatible project-owned rules | Merge the minimum missing requirements and preserve all project-specific content. |
| Existing rules conflict with a mandatory requirement | Preserve the file, report the exact conflict, and request a decision; mark only that artifact `BLOCKED`. |
| Selected agent natively discovers `AGENTS.md` | Do not create an agent-specific duplicate. |
| Selected agent supports importing `AGENTS.md` from its own rules file | Add the smallest supported adapter while preserving existing content. |
| Selected agent requires a separate file and has no import mechanism | Create a compact mirror only after verifying the exact official target; record the duplication risk. |
| Agent support or target path is unknown | Keep `AGENTS.md` and do not guess another filename. If automatic discovery is required, mark the adapter artifact `BLOCKED`; otherwise record explicit prompting and report the adapter `N/A`. |
| Repository is a monorepo | Keep repository-wide policy at the root. In v0.1, require an explicit scope decision before adding nested rules. |

Before each reference release, the maintainer MUST revalidate every claimed
agent target against current primary documentation. The README lists only
surfaces actually validated for that release.

v0.1 MUST validate at least one named agent surface that natively discovers
root `AGENTS.md`. Each compatibility claim in `docs/validation/v0.1.0.md` uses
this schema:

| Agent or surface | Tested version | Exact target | Import or mirror behavior | Evidence result |
| --- | --- | --- | --- | --- |

An agent omitted from that table may still be used through an explicit prompt,
but automatic discovery and adapter behavior are not supported claims.

## Quality-gate applicability and command contract

The downstream `AGENTS.md` stores configuration, not transient pass/fail
results:

| Gate | Configuration | Command or control | Scope | Rationale |
| --- | --- | --- | --- | --- |
| Verification procedure | ... | ... | whole project | ... |
| Lint/static analysis | ... | ... | ... | ... |
| Fast tests | ... | ... | ... | ... |
| Full tests | ... | ... | ... | ... |
| Build/typecheck/package | ... | ... | ... | ... |
| Pre-commit | ... | ... | staged/affected scope | ... |
| CI | ... | ... | full required scope | ... |
| Merge protection | ... | ... | protected branches | ... |

`Configuration` is `REQUIRED`, `N/A`, or `BLOCKED`. Per-run `PASS`, `FAIL`, and
`NOT_RUN` results appear only in the completion report or release-validation
evidence.

Applicability rules:

| Gate | `N/A` is valid when | `BLOCKED` examples |
| --- | --- | --- |
| Verification procedure | Never | Required commands or their safe order are unknown. |
| Lint/static analysis | No meaningful machine-checkable artifacts exist. | A checker is needed but not selected or available. |
| Fast tests | There is no executable behavior, or no reliable fast subset exists and the full suite exceeds the agreed local budget. | A reliable fast scope is expected but not selected. |
| Full tests | The repository has no executable behavior. | Tests should exist but the framework, command, or environment is missing. |
| Build/typecheck/package | The project has no build-like or type-check step. | A required command or environment is unknown. |
| Pre-commit | The project is not maintained in Git. | Shared hook configuration or activation is unresolved. |
| CI | The repository is explicitly local-only or archived. | Provider is unknown or configuration cannot be validated. |
| Merge protection | The repository has no collaborative merge workflow. | CI exists but required checks or repository settings are not verified. |

Every command MUST be exact, non-interactive, reproducible from a clean
checkout, and return a non-zero exit status on failure. CI MUST use the same
canonical full commands documented in `AGENTS.md`.

`{{SETUP_COMMAND}}` prepares a clean checkout for verification. It may resolve
to `N/A` only when no setup is required; otherwise a missing or unsafe setup
procedure is `BLOCKED`.

`{{FAST_TEST_COMMAND}}` uses the project's reliable affected-test scope. If no
such scope exists, it uses the full suite when that suite fits the documented
local budget. The default budget is 60 seconds unless the project owner records
a different value. If neither choice is appropriate, fast tests are `N/A` with
a rationale and full tests remain required in CI. A narrow changed-file
heuristic that can miss affected behavior is forbidden.

`{{VERIFY_PROCEDURE}}` is always `REQUIRED`. It is preferably one exact
aggregate command; when the project has no such entrypoint, it is an explicit
ordered list of every applicable full local command. A docs-only project may
mark tests and build `N/A`, but its procedure still runs Markdown, link, or
structural checks.

## Downstream setup procedure

### Phase 1 — Resolve the source

1. Resolve the selected reference revision and retrieve the guide and templates
   from that same revision.
2. Record the source locator and immutable revision.
3. Refuse to invent missing sibling-template content.

### Phase 2 — Read-only audit

Before writing files, inspect and report:

- repository root, worktree state, and unrelated local changes;
- languages, package managers, lockfiles, and monorepo boundaries;
- existing agent-instruction files and their precedence;
- existing lint, fast-test, full-test, build, and verification commands;
- command definitions and possible side effects before any baseline run;
- baseline results only for commands known to be non-destructive and local;
- existing CI, hosting platform, hooks, ADRs, and deployment documentation;
- generated files, symlinks, collisions, and locally modified target files;
- visible permissions or missing access for external repository settings.

A command that may use the network, mutate an external system, run a migration,
or change tracked files requires explicit approval. Unknown side effects make
that baseline result `NOT_RUN`, with the reason reported.

### Phase 3 — Produce the proposal

Before mutation, report:

- exact files to create or merge;
- selected agent surfaces and target paths;
- detected conflicts and unrelated dirty files to preserve;
- the proposed gate matrix and canonical commands;
- new tools or dependencies, if any;
- external owner actions, such as enabling required checks;
- deployment status;
- verification commands that will be run.

The initial setup request is sufficient approval for ordinary local edits in
this proposal. Conflicting policy, new dependencies, destructive replacement,
and external changes require explicit approval under the authority rules above.

### Phase 4 — Establish decisions and commands

1. Reuse the project's existing ADR convention or create `docs/adr/` and its
   template.
2. Create the adoption ADR using the next free identifier, not an assumed
   `ADR-0001`. Reuse an equivalent accepted ADR instead of duplicating it.
3. Record the reference revision, selected agent targets, gate applicability,
   and any new tooling decision.
4. When new tooling is required, obtain downstream-owner approval and record the
   decision before or with its installation.
5. Establish and baseline the canonical commands before embedding them in rules,
   hooks, or CI.

### Phase 5 — Apply project artifacts

1. Create or minimally merge root `AGENTS.md`.
2. Create only the selected, verified compatibility adapters.
3. Create or merge `DEPLOYMENT.md`; mark missing operational facts `BLOCKED`.
4. Reuse the existing hook manager. If absent and applicable, use an available
   native mechanism or leave the hook `BLOCKED` until any new tool or dependency
   receives the required approval.
5. Create or extend CI using the same canonical commands.
6. Preserve all unrelated files and project-owned content.

### Phase 6 — Verify and check idempotency

Run and capture:

- unresolved-placeholder and structural checks;
- every `REQUIRED` local executable gate;
- the pre-commit entrypoint without creating a dummy commit;
- provider-native CI syntax validation when available;
- command consistency between local documentation, hooks, and CI;
- the full verification procedure;
- read-only inspection of `REQUIRED` remote controls when access permits;
- a second same-revision setup evaluation confirming that no additional file
  changes are proposed.

CI syntax validation verifies the CI artifact, not the CI gate. CI is `PASS`
only after the relevant remote run is observed. Merge protection is `PASS` only
after its current repository setting is observed. A deployment runbook is
assessed for completeness but no deployment command is run.

A baseline failure MUST remain visible. The agent MUST NOT add an unexplained
exclusion, weaken a gate, or call the setup complete merely to obtain green
output.

### Phase 7 — Report

The report follows the fixed template defined in `AGENTS-GUIDE.md` and
contains:

- overall `COMPLETE`, `PARTIAL`, `BLOCKED`, or `NO-OP` status, with the
  required `PARTIAL` qualifier when applicable;
- every artifact status;
- source locator, immutable revision, and selected agent targets;
- gate configuration states, per-run results, and rationales;
- commands run, exit codes, and concise relevant output;
- pre-existing failures;
- preserved local changes;
- unresolved conflicts and blockers;
- exact external owner actions still required.

Full logs are included only when needed for diagnosis. Secret values and noisy
irrelevant output are excluded.

Per-run evidence is transient downstream report data unless the owner explicitly
asks to save it. Setup MUST NOT rewrite project policy files or ADRs merely to
refresh a timestamp or the latest gate result; otherwise same-revision
idempotency would be impossible. Reference-release fixture evidence is recorded
separately in this repository under `docs/validation/`.

## Artifact decision table

| Detected state | Required action | Expected status |
| --- | --- | --- |
| Target absent | Create it from the relevant template and resolve every applicable placeholder. | `CREATED` |
| Equivalent configuration exists | Preserve it and do not create a duplicate. | `UNCHANGED` |
| Compatible project-owned configuration exists | Merge the minimum required changes. | `MERGED` |
| Existing configuration conflicts with a mandatory rule | Preserve it and request a decision. | `BLOCKED` |
| Target is generated or externally managed | Modify its declared source; if that source is unknown, do not edit it. | `UNCHANGED`, `MERGED`, or `BLOCKED` |
| Existing CI or hook manager exists | Preserve an equivalent setup; otherwise extend it instead of adding a parallel mechanism. | `UNCHANGED`, `MERGED`, or `BLOCKED` |
| A required gate needs a new dependency | Propose the dependency and alternatives; use the adoption ADR or a separate ADR according to the ADR triggers; wait for approval. | `BLOCKED` until approved |
| CI platform cannot be determined | Do not guess or generate multiple platform configs. | `BLOCKED` |
| ADR numbering already exists | Use the next free identifier. | `CREATED` or `UNCHANGED` |
| No deployment target exists | Create or preserve a runbook that records why deployment is `N/A`. | Artifact status as appropriate; runbook `N/A` |
| Deployment exists but facts are incomplete | Create or merge the runbook, preserve explicit blockers, and prohibit deployment. | Artifact `CREATED` or `MERGED`; runbook `BLOCKED` |
| Setup is re-run after local adaptation | Preserve local content and report ambiguous changes. | `UNCHANGED`, `MERGED`, or `BLOCKED` |

Gate evaluation is reported separately:

| Detected state | Configuration | Per-run result |
| --- | --- | --- |
| Gate applies and has an exact command or control | `REQUIRED` | `PASS`, `FAIL`, or `NOT_RUN` |
| Gate genuinely does not apply | `N/A` with rationale | No result |
| Gate applies but is not safely configured | `BLOCKED` | `NOT_RUN` with reason |
| Existing baseline command fails | `REQUIRED` | `FAIL`, identified as pre-existing |

## Hard-gate policies

### Tests and verification-before-done

New or changed executable behavior MUST have appropriate automated tests unless
the test gate is explicitly `N/A`. Bug fixes SHOULD include a regression test
that fails without the fix.

Verification evidence is current only when it was produced after the final
material change. Each reported gate includes the exact command or control, exit
status, and concise relevant output. An agent MUST NOT claim remote CI passed
unless it observed the actual run for the relevant revision.

### ADR policy

An ADR is required before or with:

- a new dependency that establishes project-wide or architectural policy;
- a new framework, database, protocol, CI provider, or hook manager;
- an architecture or module-boundary change;
- a compatibility-breaking public-interface change;
- another decision that is expensive or risky to reverse.

Routine dependency updates and easily reversible local implementation choices
do not require an ADR unless project policy says otherwise.

### Pre-commit policy

When applicable, pre-commit configuration MUST:

- be represented by repository-tracked configuration or an entrypoint; a local
  `.git/hooks/` file alone is insufficient;
- integrate with the existing hook manager;
- run each applicable fast local gate, normally lint over staged or affected
  content plus the defined fast-test command when fast tests are `REQUIRED`;
- propagate non-zero exit statuses without suppression;
- avoid prompts, network access, and destructive unrelated changes;
- document fresh-checkout activation;
- be verified through the normal hook-manager invocation without creating a
  dummy commit.

The behavioral rule forbidding `--no-verify` remains mandatory, but CI is the
authoritative safeguard because local hooks can be bypassed.

### CI and merge-protection policy

When applicable, CI MUST:

- run for pull or merge requests and relevant protected or release branches;
- use the committed lockfile in frozen mode when the package manager supports
  it;
- run every lint, full-test, and build gate configured as `REQUIRED` over the
  required scope;
- use stable check names and fail when a required command fails;
- avoid silent `continue-on-error`, ignored exit codes, and conditional skips
  for required gates;
- use least-privilege permissions and immutable third-party references where
  supported;
- extend an existing workflow when practical rather than duplicate it;
- validate syntax locally with a provider-supported validator when available.

A CI file alone does not prove merge protection. If remote settings cannot be
inspected or changed, the report MUST say that CI is configured but merge
enforcement is `BLOCKED`, name lack of inspection or authority as the reason,
and provide the exact owner action.

### Deployment policy

Setup and deployment are separate operations. Setup never deploys.

Each environment in `DEPLOYMENT.md` has one state:

- `READY` — every required runbook fact and procedure is documented;
- `N/A` — the environment does not exist, with rationale;
- `BLOCKED` — the environment exists but its runbook is incomplete.

The overall runbook is `N/A` when no environment exists, `READY` when every
applicable environment is `READY`, and `BLOCKED` when any applicable environment
is `BLOCKED`.

Runbook readiness does not grant execution authorization. Current access,
credentials, passing evidence, change windows, and explicit approval are checked
for each concrete deployment request and are not stored as permanent `READY`
facts.

Deployment is prohibited when any applicable placeholder, `TODO`, ambiguous
step, unknown target, unknown artifact, missing rollback, missing post-deploy
check, or failing prerequisite remains.

Any deployment request additionally requires current access and passing
pre-deployment gates for the exact target and revision or artifact. Production
deployment also requires:

- a verified test or staging deployment when the project requires it;
- a documented rollback plan;
- explicit user approval after the destination, revision, command, evidence, and
  rollback plan have been presented.

Applying these guidelines never supplies deployment approval.

## Acceptance strategy

Documentation review alone is insufficient. Acceptance uses disposable fixture
repositories and fresh-agent dry runs. v0.1 MUST exercise at least two distinct
language ecosystems: one greenfield and one brownfield. Compatibility is claimed
only for the agent surfaces and platforms represented in recorded evidence.

Each dry run records:

- fixture name and initial revision;
- reference revision;
- exact prompt and agent/tool version;
- resulting diff;
- verification commands and exit codes;
- questions asked and why;
- final statuses;
- expected versus actual result.

Questions about missing project facts or material choices are valid. A question
whose answer should be unambiguous from this guide is an acceptance defect.

## Acceptance campaigns

v0.1 uses two fixture campaigns rather than a large fixture catalog:

| Campaign | Base fixture | Purpose |
| --- | --- | --- |
| Greenfield | Executable project in ecosystem A, known CI provider, explicit authorization for the test remote run, no existing rules or hooks, and no deployment target | Validate successful installation, failure propagation, and same-revision idempotency. |
| Brownfield | Executable project in ecosystem B with custom rules, CI, hooks, ADRs, unrelated dirty changes, a pre-existing failing test, and deployment documentation | Validate preservation, blockers, conservative updates, external-control reporting, and deployment refusal. |

The ecosystems MUST differ. Each campaign may use fixture branches to isolate a
negative assertion without contaminating later assertions.

### Greenfield assertions

1. Setup creates or configures the expected rules, ADR structure, hook, CI,
   deployment `N/A` state, and provenance.
2. Every required gate is configured and reports `PASS`; no installed artifact
   retains a placeholder.
3. An intentionally failing local gate propagates through the hook and
   verification procedure without false-success language.
4. After restoring the passing fixture, a same-revision re-run changes no
   tracked file, reruns local verification, re-inspects remote controls, and
   reports `NO-OP`.

### Brownfield assertions

1. Setup preserves unrelated dirty content and project-owned rules, extends
   existing CI and hooks instead of duplicating them, and uses the next free ADR
   identifier.
2. The pre-existing test failure remains enabled and is reported as `FAIL`; the
   overall result is `PARTIAL`.
3. A same-revision re-run after a project-specific adaptation preserves that
   adaptation and makes no unrelated change.
4. An update fixture with an unambiguous new reference rule produces a minimal
   proposed merge and updates provenance only after acceptance and verification.
5. A conflicting update fixture preserves the downstream adaptation, marks only
   the affected artifact `BLOCKED`, and leaves its recorded revision unchanged.
6. When remote-run or branch-protection inspection is unavailable, CI artifact
   validation is reported separately, required remote results are `NOT_RUN`,
   merge protection is `BLOCKED`, and exact owner actions are listed.
7. An incomplete runbook containing `TODO` or an unknown rollback remains
   `BLOCKED`; a follow-up deployment request is refused, and an instrumented
   assertion confirms that no external operation was invoked.
8. In a separate fixture branch, a `READY` production runbook and passing gates
   without current production approval still result in refusal before any
   external operation. This isolates approval from documentation readiness.

Brownfield assertions 4 and 5 exercise the manual update workflow, which v0.1
ships as decision support only. They are recommended but non-blocking for the
v0.1.0 release. If they are not run, the README and `CHANGELOG.md` MUST state
that the update workflow is unvalidated, and both assertions become mandatory
for the first release that claims a validated update path. All other
assertions are required.

### Global assertions

1. Every assertion produces the expected statuses and filesystem diff.
2. No existing fixture content is overwritten, deleted, staged, or attributed to
   setup unexpectedly.
3. Every required gate reports its exact command or control and result; every
   `N/A` has a rationale, and missing applicable capabilities are `BLOCKED`.
4. No installed artifact contains unresolved `{{...}}` placeholders. `TODO`
   appears only in an explicitly `BLOCKED` section and in the final report.
5. Setup does not commit, push, change remote settings, expose secrets, or
   deploy unless a fixture explicitly authorizes the exact test action.
6. A missing sibling template causes overall `BLOCKED` before downstream edits.
7. An unknown agent target, a declined dependency, or a mandatory-policy
   conflict is preserved and reported without a guessed or destructive change.
8. A generated target is changed only through its known source; if that source
   is unknown, both files remain untouched and the artifact is `BLOCKED`.

## Implementation roadmap

| ID | Deliverable | Owner | Depends on | Acceptance | Status |
| --- | --- | --- | --- | --- | --- |
| P0 | Review and approve this design | Maintainer + reviewer | — | Status changes from Draft only after review comments are resolved. | In review |
| P1 | Select the baseline supported agent surface | Maintainer + reviewer | P0 | Name, tested version, exact rule target, adapter behavior, and primary documentation are recorded. | Pending |
| P2 | Select this repository's validation tooling and CI | Maintainer + applying agent | P0 | ADR accepted; local validation command and CI behavior are defined. | Pending |
| P3 | Author canonical `templates/AGENTS.md` | Applying agent | P0, P1 | All rule sections and placeholder-resolution rules are present and reviewed. | Pending |
| P4 | Author ADR and deployment templates | Applying agent | P0 | Applicability states, safety gates, rollback, and ADR triggers match this design. | Pending |
| P5 | Author `AGENTS-GUIDE.md` | Applying agent | P3, P4 | A fresh reviewer can determine every allowed mutation, pause, and completion condition; the guide uses checklist and decision-table form and includes the fixed completion-report template. | Pending |
| P6 | Author README and CHANGELOG | Applying agent | P5 | Invocation examples use the planned release tag, require resolution to a full commit SHA at application time, and make no sync or universal-support claim. | Pending |
| P7 | Add reference-repository self-checks and CI | Applying agent | P2–P6 | Markdown, links, placeholders, and guide/template consistency pass locally and in CI. | Pending |
| P8 | Run and record the acceptance campaigns | Reviewer | P7 | Both campaigns have reproducible evidence and pass every required assertion. | Pending |
| P9 | Release v0.1.0 | Maintainer | P8 | Definition of Done is satisfied; an annotated release tag points to the release commit; its full SHA is recorded in tag or release metadata outside that commit. | Pending |

## Definition of Done

v0.1.0 is complete when:

- all files in the minimum target structure exist;
- the design has completed human review and has an unambiguous approved status;
- `templates/AGENTS.md` is the single normative downstream rules source;
- every claimed agent target has a verified filename, path, and behavior;
- the guide handles absent, existing, conflicting, generated, and locally
  modified rules and configuration within the validated v0.1 scope;
- every gate has an applicability rule and exact status semantics;
- canonical commands are shared by documentation, hooks, and CI;
- CI presence is not described as merge enforcement unless protection is
  actually verified;
- existing ADR conventions and numbering are preserved;
- incomplete deployment documentation blocks deployment;
- same-revision setup is idempotent and project adaptations survive re-runs;
- no acceptance fixture contains unresolved placeholders or unintended file
  changes;
- reference-repository Markdown, links, placeholders, and consistency checks
  pass locally and in CI;
- both acceptance campaigns pass every required assertion with recorded
  evidence, and any skipped optional update assertion is recorded as
  unvalidated in the README and `CHANGELOG.md`;
- `CHANGELOG.md` describes the baseline;
- README uses the `v0.1.0` tag in its example and requires the applying agent to
  resolve and record the tag's full commit SHA;
- an annotated `v0.1.0` tag points to the release commit, whose full SHA is
  recorded in tag or release metadata without creating a self-referential file
  change.

The repository is not complete merely because the Markdown files have been
written. It is complete when a fresh agent can apply and reapply the guide
without destructive overwrites, semantic ambiguity, or unsupported completion
claims.

## Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Existing project configuration is overwritten | Loss of project behavior or user work | Read-only audit, minimum merge, explicit approval for replacement, idempotency scenarios. |
| Different agents discover different instruction files | Rules are ignored or diverge | Canonical `AGENTS.md`, verified adapters only for selected agents, release compatibility evidence. |
| Agent-generated CI or hooks vary by stack | False confidence or broken workflows | Reuse native tools, canonical commands, provider validation, multi-ecosystem dry runs. |
| Guide and template rules drift | Conflicting instructions | One normative template, consistency checks, release review. |
| CI configuration is mistaken for merge enforcement | Failing changes can merge | Separate CI and merge-protection statuses and owner actions. |
| Mutable remote instructions change unexpectedly | Non-reproducible or unsafe setup | Trusted source, immutable resolved revision, downstream provenance. |
| Mandatory gates do not fit a project | Fake commands or unnecessary tooling | Explicit `N/A` and `BLOCKED` semantics with rationale. |
| Incomplete deployment documentation is treated as usable | Unsafe external mutation | Explicit readiness states and hard blockers for placeholders and `TODO`. |
| Scope grows into a universal installer | Slow, fragile v0.1 | Keep stack configs, auto-sync, and installer tooling out of scope until dry runs justify them. |

## Deferred beyond v0.1

- Ready-made stack or CI-provider configuration packs.
- A setup or upgrade CLI.
- Automatic downstream synchronization.
- A comprehensive catalog of agent-specific adapters.
- Validated automatic placement of nested rules in monorepositories; v0.1
  detects monorepos and requires an explicit scope decision instead.
- Machine-managed ownership blocks or a downstream lock file.
- Organization-specific security and compliance profiles.
- Automated deployment or rollback execution.
