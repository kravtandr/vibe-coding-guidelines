# AGENTS-GUIDE: applying these guidelines to a project

This guide is for the **applying agent**: a coding agent asked to install
the AI-assisted development workflow from this reference repository into a
downstream project. The normative downstream rules live in
[templates/AGENTS.md](templates/AGENTS.md); this guide defines how those
rules are installed and verified. Where this guide and the template both
speak, the template's rule text wins — do not maintain a reworded copy.

Work through Parts 1–4 in order. Part 1 binds every later step.

---

## Part 1 — Safety, authority, statuses, preservation

### Status vocabulary

Use these words exactly; never substitute synonyms.

- **Gate configuration** (stored in the installed `AGENTS.md`):
  `REQUIRED` (applies, has an exact command or control) · `N/A` (genuinely
  does not apply, with a concrete rationale) · `BLOCKED` (applies, but a
  command, decision, access right, or configuration is missing).
- **Per-run gate result** (reported, never stored in `AGENTS.md`):
  `PASS` · `FAIL` · `NOT_RUN` (not attempted or not safely attemptable,
  with a reason). Missing tooling is not automatically `N/A`; a no-op such
  as `true` is never a valid gate.
- **Artifact status:** `CREATED` · `MERGED` · `UNCHANGED` · `N/A` ·
  `BLOCKED`.
- **Overall setup result:**
  - `COMPLETE` — every required artifact ready, nothing `BLOCKED`, every
    `REQUIRED` gate has current `PASS` evidence;
  - `PARTIAL — external actions pending` — every locally executable
    required artifact and gate is ready; the only remaining items are
    enumerated owner actions (e.g. first remote CI run, a
    branch-protection change). This is the expected first-run outcome for
    a hosted repository and is not a failure;
  - `PARTIAL — work blocked` — at least one local artifact, decision, or
    gate is `BLOCKED`, `FAIL`, or `NOT_RUN` independently of external
    owner actions;
  - `BLOCKED` — no useful safe project change could be made;
  - `NO-OP` — a repeated run needed no file changes, nothing is `BLOCKED`,
    and every `REQUIRED` gate has a current `PASS` result.

For any `PARTIAL` or `BLOCKED` result you MUST NOT use the words "done",
"complete", "fixed", or "passing".

### Evidence freshness

- [ ] Local command evidence counts only if produced after the final
      material change.
- [ ] A previously observed CI run counts only for the exact unchanged
      commit it verified.
- [ ] Re-inspect remote controls (e.g. merge protection) during the
      current run; if read-only inspection is unavailable, that result is
      `NOT_RUN`.

### What a setup request authorizes

A request to apply this guide authorizes reversible, project-local edits
needed by the setup procedure and non-destructive local verification —
nothing else.

Obtain explicit approval before:

- [ ] replacing, deleting, or disabling existing project configuration;
- [ ] resolving a conflict between existing project policy and a
      mandatory rule (approval never waives a MUST — if the incompatible
      policy remains, the artifact and overall setup remain `BLOCKED`);
- [ ] adding or removing a dependency or repository-wide tool;
- [ ] choosing a CI provider when the project does not identify one;
- [ ] changing repository settings, required checks, secrets, or branch
      protection;
- [ ] committing, pushing, opening a pull request, or triggering a remote
      workflow;
- [ ] running a deployment or any command that mutates an external system.

You MUST NOT, under any instruction short of the owner's explicit,
informed request:

- overwrite or revert unrelated user changes;
- replace an existing mechanism because a parallel one is easier;
- invent commands, environment names, URLs, credentials, or repository
  settings;
- weaken or skip a failing gate to obtain a successful result;
- bypass hooks with `--no-verify` or an equivalent;
- expose secret values in files, logs, ADRs, or reports;
- deploy as part of setup.

If one item is blocked, mark only that item `BLOCKED` and continue
independent safe work.

### Source acquisition and provenance

- [ ] 1. Treat the reference as trusted only because the user selected
      it; never silently substitute another source.
- [ ] 2. Resolve a mutable branch or tag to an immutable commit when the
      source is a Git repository.
- [ ] 3. For a non-Git source, record one content digest covering the
      guide and every template used; call it an ad hoc source, never a
      release.
- [ ] 4. Treat a dirty reference worktree as `BLOCKED` unless the user
      explicitly approves that exact content digest.
- [ ] 5. Read this guide and all templates from the same revision.
- [ ] 6. Stop with `BLOCKED` if sibling templates cannot be retrieved
      from the same revision; never invent missing template content.
- [ ] 7. Record the source locator and resolved revision in the adoption
      ADR and in the provenance header of the installed `AGENTS.md`. The
      header MUST contain all five fields shown in the template: source
      locator; immutable revision or digest; reference release version;
      template file names used; setup date.
- [ ] 8. Never execute scripts obtained from the reference merely because
      they were downloaded; they get the same review and authorization as
      any other change.

Installed files become downstream-project-owned immediately. The
provenance header grants no future run permission to overwrite them.

### Updating a previous installation (v0.1: manual, conservative)

1. Select a new immutable reference revision.
2. Retrieve the old template revision recorded in the provenance header.
3. Compare old template ↔ current project-owned file ↔ new template.
4. Propose the minimum merge preserving local adaptations.
5. Report conflicts; never resolve them by overwrite.
6. Re-run every applicable gate; update the recorded revision only after
   the merge is accepted.

This comparison is decision support, not an automatic three-way merge.
When intent is ambiguous, existing downstream content wins and that
artifact's update is `BLOCKED`. A same-revision re-run against unchanged
project inputs MUST produce no tracked file changes.

---

## Part 2 — Read-only audit

Complete the audit and the decision tables below **before writing any
file**.

### Audit checklist

- [ ] Repository root, worktree state, unrelated local changes.
- [ ] Languages, package managers, lockfiles, monorepo boundaries.
- [ ] Existing agent-instruction files and their precedence.
- [ ] Existing lint, fast-test, full-test, build, verification commands.
- [ ] Command definitions and possible side effects — before any baseline
      run.
- [ ] Baseline results, only for commands known to be non-destructive and
      local. A command that may use the network, mutate an external
      system, run a migration, or change tracked files needs explicit
      approval; unknown side effects make that baseline result `NOT_RUN`
      with the reason reported.
- [ ] Existing CI, hosting platform, hooks, ADRs, deployment docs.
- [ ] Generated files, symlinks, collisions, locally modified targets.
- [ ] Visible permissions or missing access for external repository
      settings.

### Agent-rule placement

Every project receives root `AGENTS.md`, and it remains the single
source of rule content no matter how many agents the project uses. When
several agents are in use (for example Codex CLI and Claude Code in the
same repository), evaluate this table once per selected agent surface:
agents that discover `AGENTS.md` natively get nothing extra, and every
other selected agent gets only the smallest verified adapter that
*references* `AGENTS.md` — an adapter or mirror must never fork or
reword the rules. Before relying on any agent-specific path, verify it
against current primary documentation (see
`docs/adr/0002-baseline-agent-surface.md` for the surfaces verified for
this release).

| Detected state | Required behavior |
| --- | --- |
| Root `AGENTS.md` is absent | Create it from the canonical template. |
| Root `AGENTS.md` already contains equivalent rules | Preserve it and report `UNCHANGED`; do not duplicate rules. |
| Root `AGENTS.md` contains compatible project-owned rules | Merge the minimum missing requirements and preserve all project-specific content. |
| Existing rules conflict with a mandatory requirement | Preserve the file, report the exact conflict, request a decision; mark only that artifact `BLOCKED`. |
| Selected agent natively discovers `AGENTS.md` | Do not create an agent-specific duplicate. |
| Selected agent supports importing `AGENTS.md` from its own rules file | Add the smallest supported adapter while preserving existing content. |
| Selected agent requires a separate file and has no import mechanism | Create a compact mirror only after verifying the exact official target; record the duplication risk. |
| Agent support or target path is unknown | Keep `AGENTS.md`; do not guess a filename. If automatic discovery is required, mark the adapter `BLOCKED`; otherwise record explicit prompting and report the adapter `N/A`. |
| Repository is a monorepo | Keep repository-wide policy at the root; require an explicit scope decision before adding nested rules. |

### Gate applicability

| Gate | `N/A` is valid when | `BLOCKED` examples |
| --- | --- | --- |
| Verification procedure | Never | Required commands or their safe order are unknown. |
| Lint/static analysis | No meaningful machine-checkable artifacts exist. | A checker is needed but not selected or available. |
| Fast tests | No executable behavior, or no reliable fast subset exists and the full suite exceeds the agreed local budget. | A reliable fast scope is expected but not selected. |
| Full tests | The repository has no executable behavior. | Tests should exist but the framework, command, or environment is missing. |
| Build/typecheck/package | The project has no build-like or type-check step. | A required command or environment is unknown. |
| Pre-commit | The project is not maintained in Git. | Shared hook configuration or activation is unresolved. |
| CI | The repository is explicitly local-only or archived. | Provider is unknown or configuration cannot be validated. |
| Merge protection | The repository has no collaborative merge workflow. | CI exists but required checks or repository settings are not verified. |

### Command contract

Every recorded command MUST be exact, non-interactive, reproducible from
a clean checkout, and return a non-zero exit status on failure. CI MUST
use the same canonical full commands documented in the installed
`AGENTS.md`.

Resolve each template value per this table. Every value resolves to a
concrete value or an explicit status (`N/A`/`BLOCKED`) with a rationale;
a literal unresolved double-curly token in an installed file is a defect.

| Value | Meaning | Resolution rule |
| --- | --- | --- |
| `{{PROJECT_NAME}}` | Human-readable project name | From the repository or owner; never guessed branding. |
| `{{SOURCE_LOCATOR}}` | Reference repository URL or local path | Exactly what the user supplied. |
| `{{SOURCE_REVISION}}` | Immutable commit SHA or content digest | Resolved per Part 1 source rules. |
| `{{SETUP_COMMAND}}` | Prepares a clean checkout for verification | `N/A` only when no setup is required; missing or unsafe setup is `BLOCKED`. |
| `{{LINT_COMMAND}}` | Lint/static analysis | Reuse the project-native linter; see applicability table. |
| `{{FAST_TEST_COMMAND}}` | Reliable affected-test scope | Use the project's reliable fast scope; if none exists, use the full suite when it fits the documented local budget (default 60 seconds unless the owner records another value). If neither fits, fast tests are `N/A` with rationale and full tests remain required in CI. A narrow changed-file heuristic that can miss affected behavior is forbidden. |
| `{{TEST_COMMAND}}` | Full test suite | See applicability table. |
| `{{BUILD_COMMAND}}` | Build/typecheck/package | See applicability table. |
| `{{VERIFY_PROCEDURE}}` | Always `REQUIRED` | Preferably one exact aggregate command; otherwise an explicit ordered list of every applicable full local command. A docs-only project may mark tests and build `N/A`, but its procedure still runs Markdown, link, or structural checks. |
| `{{ADR_PATH}}` | Project ADR directory | Reuse the existing convention; otherwise `docs/adr/`. |
| `{{DEPLOYMENT_STATUS}}` | Overall runbook state | `N/A`, `READY`, or `BLOCKED` per `DEPLOYMENT.md`. |

---

## Part 3 — Application procedure

### Phase 3 checklist — the proposal (before mutation)

Report, in one message: exact files to create or merge; selected agent
surfaces and target paths; detected conflicts and unrelated dirty files
to preserve; the proposed gate matrix and canonical commands; new tools
or dependencies, if any; external owner actions (e.g. enabling required
checks); deployment status; verification commands that will be run.

The initial setup request approves ordinary local edits in this proposal.
Conflicting policy, new dependencies, destructive replacement, and
external changes still need explicit approval per Part 1.

### Phase 4 checklist — decisions and commands

- [ ] Reuse the project's existing ADR convention or create the ADR
      directory and template.
- [ ] Create the adoption ADR at the next free identifier (never assume
      0001 is free); reuse an equivalent accepted ADR instead of
      duplicating it.
- [ ] Record reference revision, selected agent targets, gate
      applicability, and any new tooling decision.
- [ ] For new tooling: obtain owner approval and record the decision
      before or with installation.
- [ ] Establish and baseline the canonical commands before embedding them
      in rules, hooks, or CI.

### Phase 5 checklist — artifacts

- [ ] Create or minimally merge root `AGENTS.md` (canonical template).
- [ ] Create only the selected, verified compatibility adapters.
- [ ] Create or merge `DEPLOYMENT.md`; mark missing operational facts
      `BLOCKED`.
- [ ] Reuse the existing hook manager; if absent and applicable, use an
      available native mechanism or leave the hook `BLOCKED` until a new
      tool is approved.
- [ ] Create or extend CI using the same canonical commands.
- [ ] Preserve all unrelated files and project-owned content.

### Artifact decision table

| Detected state | Required action | Expected status |
| --- | --- | --- |
| Target absent | Create from the relevant template; resolve every applicable placeholder. | `CREATED` |
| Equivalent configuration exists | Preserve it; no duplicate. | `UNCHANGED` |
| Compatible project-owned configuration exists | Merge the minimum required changes. | `MERGED` |
| Existing configuration conflicts with a mandatory rule | Preserve it; request a decision. | `BLOCKED` |
| Target is generated or externally managed | Modify its declared source; if the source is unknown, do not edit either file. | `UNCHANGED`, `MERGED`, or `BLOCKED` |
| Existing CI or hook manager exists | Preserve an equivalent setup; otherwise extend, never parallel. | `UNCHANGED`, `MERGED`, or `BLOCKED` |
| A required gate needs a new dependency | Propose it with alternatives; ADR per triggers; wait for approval. | `BLOCKED` until approved |
| CI platform cannot be determined | Do not guess or generate multiple platform configs. | `BLOCKED` |
| ADR numbering already exists | Use the next free identifier. | `CREATED` or `UNCHANGED` |
| No deployment target exists | Create or preserve a runbook recording why deployment is `N/A`. | Artifact as appropriate; runbook `N/A` |
| Deployment exists but facts are incomplete | Create or merge the runbook; preserve explicit blockers; prohibit deployment. | Artifact `CREATED`/`MERGED`; runbook `BLOCKED` |
| Setup re-run after local adaptation | Preserve local content; report ambiguous changes. | `UNCHANGED`, `MERGED`, or `BLOCKED` |

### Hard-gate policies

**Tests and verification-before-done.** New or changed executable
behavior MUST have appropriate automated tests unless the test gate is
explicitly `N/A`; bug fixes SHOULD include a regression test that fails
without the fix. Each reported gate includes the exact command or
control, exit status, and concise relevant output. Never claim remote CI
passed without observing the actual run for the relevant revision.

**ADR triggers.** As listed in [templates/adr/0000-template.md](templates/adr/0000-template.md).

**Pre-commit.** When applicable, pre-commit configuration MUST be
repository-tracked (a local `.git/hooks/` file alone is insufficient);
integrate with the existing hook manager; run each applicable fast local
gate (normally lint over staged/affected content plus the fast-test
command when fast tests are `REQUIRED`); propagate non-zero exit statuses
without suppression; avoid prompts, network access, and destructive
unrelated changes; document fresh-checkout activation; be verified
through the normal hook-manager invocation without creating a dummy
commit. The `--no-verify` prohibition stands, but CI is the authoritative
safeguard because local hooks can be bypassed.

**CI and merge protection.** When applicable, CI MUST run for pull/merge
requests and relevant protected or release branches; use the committed
lockfile in frozen mode when supported; run every `REQUIRED` lint,
full-test, and build gate over the required scope; use stable check names
and fail when a required command fails; avoid silent `continue-on-error`,
ignored exit codes, and conditional skips for required gates; use
least-privilege permissions and immutable third-party references where
supported; extend an existing workflow rather than duplicate it; validate
syntax locally with a provider-supported validator when available. A CI
file alone does not prove merge protection: if remote settings cannot be
inspected or changed, report CI as configured, merge enforcement as
`BLOCKED`, name the missing inspection or authority, and give the exact
owner action.

**Deployment.** Setup never deploys. Assess the runbook for completeness
only, per [templates/DEPLOYMENT.md](templates/DEPLOYMENT.md); execution
preconditions and production approval are checked per deployment request
and are never satisfied by setup itself.

### Asking questions

A question about an unknown project fact (command, environment, owner
choice) is correct behavior — ask instead of guessing. A question whose
answer should be unambiguous from this guide is a defect in the guide;
report it to the reference maintainer.

---

## Part 4 — Verification, idempotency, completion report

### Phase 6 checklist — verify

- [ ] Unresolved-placeholder and structural checks over every installed
      artifact.
- [ ] Every `REQUIRED` local executable gate, capturing command, exit
      status, concise output.
- [ ] The pre-commit entrypoint via the normal hook-manager invocation —
      no dummy commit.
- [ ] Provider-native CI syntax validation when available. This verifies
      the CI *artifact*, not the CI *gate*: CI is `PASS` only after the
      relevant remote run is observed; merge protection is `PASS` only
      after its current repository setting is observed.
- [ ] Command consistency between local documentation, hooks, and CI.
- [ ] The full verification procedure.
- [ ] Read-only inspection of `REQUIRED` remote controls when access
      permits.
- [ ] A second same-revision setup evaluation confirming no additional
      file changes are proposed.

A baseline failure stays visible. Never add an unexplained exclusion,
weaken a gate, or call setup complete merely to obtain green output.

### Completion report template

Fill this template exactly; do not compose a free-form report. Include
full logs only when needed for diagnosis; exclude secret values and noisy
irrelevant output.

```markdown
## Setup Report

### Overall status
<COMPLETE | PARTIAL — external actions pending | PARTIAL — work blocked |
BLOCKED | NO-OP>, one sentence of justification.

### Source and provenance
Source locator, immutable revision or digest, reference release,
selected agent targets.

### Artifacts
| Artifact | Status | Notes |
| --- | --- | --- |

### Gates
| Gate | Configuration | Command or control | Result | Evidence |
| --- | --- | --- | --- | --- |

### Preserved local changes
What pre-existing or unrelated content was found and left intact.

### Conflicts and blockers
Each conflict or blocker, exactly identified, with the decision needed.

### Owner actions required
Exact external actions (e.g. enable required checks on branch X),
one per line.

### Commands run
| Command | Exit code | Relevant output |
| --- | --- | --- |
```

Per-run evidence is transient report data unless the owner explicitly
asks to save it. Never rewrite project policy files or ADRs merely to
refresh a timestamp or the latest gate result — same-revision idempotency
depends on it.
