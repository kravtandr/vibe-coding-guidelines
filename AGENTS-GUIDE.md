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

Use these words exactly. Keep configuration, run results and artifacts separate.

| Gate configuration in `AGENTS.md` | Meaning | Result in this run's report |
| --- | --- | --- |
| `REQUIRED` | Applicable, with an exact command or control. | `PASS` or `FAIL` from observation; `NOT_RUN` with reason if not attempted or not observable. |
| `BLOCKED` | Applicable, but the command, control or configuration cannot yet be established. State what is missing. | `NOT_RUN` with the blocker. |
| `N/A` | Genuinely inapplicable. Record why. | Leave the result empty (`—`), not `PASS` or `NOT_RUN`. |

A missing tool never makes a gate `N/A`. When the command is known but
cannot run in this session, keep `REQUIRED` and report `NOT_RUN`. A command
that actually runs and fails is `FAIL`, even if the failure predates setup;
put that qualification in Evidence. A no-op such as `true` is not a gate.

**Artifact status:** `CREATED` · `MERGED` · `UNCHANGED` · `N/A` · `BLOCKED`.
The deployment file's artifact status is separate from the runbook's
`READY` / `BLOCKED` / `N/A` state.

**Overall setup result:** take the first matching case:

1. `BLOCKED` — a source or safety prerequisite stops all useful setup work.
2. `PARTIAL — work blocked` — a local artifact, policy decision, runbook
   or gate is `BLOCKED`, a required local check is `FAIL` or `NOT_RUN`,
   or a CI run failed. This takes precedence over pending owner actions.
3. `PARTIAL — external actions pending` — local work and checks succeeded;
   only named external owner actions remain (e.g. the first CI run,
   enabling required checks or granting read access to remote settings).
4. `NO-OP` — a repeat at the same revision required no changes and meets
   all `COMPLETE` conditions below.
5. `COMPLETE` — all required artifacts are ready, nothing is `BLOCKED`
   and every `REQUIRED` gate has current `PASS` evidence.

Never claim success for `PARTIAL` or `BLOCKED`, in any language.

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
      mandatory rule (approval never waives a MUST; block the affected
      artifact, continue independent work and derive the overall result above);
- [ ] adding or removing a dependency or repository-wide tool;
- [ ] choosing a CI provider when the project does not identify one;
- [ ] changing repository settings, required checks, secrets, or branch
      protection;
- [ ] committing, pushing, opening a pull request, or triggering a remote
      workflow;
- [ ] running any other command that mutates an external system.

During setup you MUST NOT:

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
      explicitly approves its exact content digest. Use that digest and
      label it `ad hoc source`, not the tag or commit of the clean base.
- [ ] 5. Read this guide and all templates from the same revision.
- [ ] 6. Stop with `BLOCKED` if sibling templates cannot be retrieved
      from the same revision; never invent missing template content.
- [ ] 7. Record the source locator and resolved revision in the adoption
      ADR and in the provenance header of the installed `AGENTS.md`. The
      header MUST contain all five fields shown in the template: source
      locator; immutable revision or digest; release tag (`unreleased`
      for an untagged commit, `ad hoc source` for a digest); template file
      names used; setup date. Preserve this date on unchanged re-runs.
- [ ] 8. Never execute scripts obtained from the reference merely because
      they were downloaded; they get the same review and authorization as
      any other change.

Installed files become downstream-project-owned immediately. The
provenance header grants no future run permission to overwrite them.

### Updating a previous installation (manual, conservative)

1. Select a new immutable reference revision.
2. Retrieve the old template revision recorded in the provenance header.
3. Compare old template ↔ current project-owned file ↔ new template.
4. Propose the minimum merge preserving local adaptations.
5. Report conflicts; never resolve them by overwrite.
6. Update the recorded revision only after the merge is accepted, then
   re-run every applicable gate against the final files.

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
- [ ] Selected agents, versions, launch directories, instruction files,
      overrides, imports and effective precedence.
- [ ] Project entry points, key constraints, existing docs and skills.
- [ ] Root READMEs, their languages, translation gaps and any generated sources.
- [ ] Existing lint, fast-test, full-test, build, verification commands.
- [ ] Command definitions and possible side effects — before any baseline
      run.
- [ ] Baseline results, only for commands known to be non-destructive and
      local. A command that may use the network, mutate an external
      system, run a migration, or change tracked files needs explicit
      approval; unknown side effects make that baseline result `NOT_RUN`
      with the reason reported.
- [ ] Existing CI, hosting platform, hooks, ADRs, deployment docs.
- [ ] Identify services intended for deployment, even without a live target.
      Inventory image builds, Docker Compose files and K3s-compatible
      Kubernetes resources. Ask the owner if deployment intent is unclear.
- [ ] Existing metrics, exporters, data sources, dashboards and any recorded
      monitoring decision. Inspect project files, not live services.
- [ ] Generated files, symlinks, collisions, locally modified targets.
- [ ] Visible permissions or missing access for external repository
      settings.

### Context placement

1. **Root `AGENTS.md`** is the single source of durable agent rules. Include
   exact commands, constraints and a short map of actual entry points,
   components and tests. Keep repository-wide policy here; agree on scope
   before adding nested rules for a component.
2. **Documentation** holds architecture, infrastructure, development and
   deployment details. Point to relevant paths with a short reason to read
   each one; do not paste or auto-import entire documents at startup.
3. **Skills** hold specialized recurring procedures. Reference existing
   skills by name and trigger, loading only the one needed for a task. Do
   not invent paths or require a skill installation. Keep essential rules
   usable without skills.

Use ordinary links or code-formatted paths for on-demand context, not
Claude's eager `@path` imports. Omit absent optional references. Preserve
project-owned material; moving existing content needs owner approval.

### Project READMEs

Every project MUST have two complete root READMEs: `README.md` is the
primary English version and `README.ru.md` is the Russian version. Put
this language switcher immediately below the title in **both** files:

```markdown
[English](README.md) · [Русский](README.ru.md)
```

Keep both links clickable, including the current language. Translate the
full content, not just a summary. Keep both versions in sync in the same
change. Preserve commands, paths, examples and existing project details.
If neither file exists, use verified project facts. If migration would
lose content or overwrite a conflicting translation, preserve the files
and report the affected artifact `BLOCKED` pending an owner decision.

### Agent-rule placement

Create a missing root `AGENTS.md` from the template. Apply the artifact
rules in Part 3 to existing files. Equivalent content includes the required
provenance header; merge missing fields without duplicating policy.

For each selected agent and normal launch directory, check the installed
version and current primary documentation. Verify the actual loaded files
in a fresh session after setup; file existence is not proof of discovery.
See [ADR-0003](docs/adr/0003-agent-instruction-discovery.md).

- **Codex CLI:** check the path from the project root to the working
  directory. `AGENTS.override.md` takes precedence over `AGENTS.md` at the
  same level. Check the combined project instructions budget (32 KiB by
  default) and the effective rules, not just the root file.
- **Claude Code:** from `2.1.277`, prefer native `AGENTS.md` discovery when
  available. By default a `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md`
  in the launch directory or an ancestor can suppress direct loading. Check
  **Project instructions**, imports and session restrictions. Inspect
  `/memory` or `/context all` where supported. Do not change personal settings.

| Detected state | Required behavior |
| --- | --- |
| Root rules load natively or through an existing import | No new adapter. Preserve working imports and project-specific instructions. |
| Root rules do not load, but a supported import works | Add the smallest relative import once, preserving existing content. For Claude Code, put `@AGENTS.md` on its own line in root `CLAUDE.md` (also for older clients). Verify again. |
| Discovery is unknown or no supported import works | Never guess a path or create a separate copy. If automatic loading is required, mark the integration `BLOCKED`; otherwise document explicit prompting to read `AGENTS.md` and report the adapter `N/A`. |

### Gate applicability

| Gate | `N/A` is valid when | `BLOCKED` examples |
| --- | --- | --- |
| Setup | No preparation is needed after checkout. | A safe setup command has not been identified. |
| Verification procedure | Never | Required commands or their safe order are unknown. |
| Lint/static analysis | No meaningful machine-checkable artifacts exist. | No checker or command has been selected. |
| Fast tests | No executable behavior, or no reliable fast subset exists and the full suite exceeds the agreed local budget. | A reliable fast scope is expected but not selected. |
| Full tests | The repository has no executable behavior. | Tests should exist but the framework, command or required environment is undefined. |
| Build/typecheck/package | The project has no build-like or type-check step. | A required command or environment is undefined. |
| Pre-commit | The project is not maintained in Git. | Shared hook configuration or activation is unresolved. |
| CI | The repository is explicitly local-only or archived. | Provider is unknown or configuration cannot be validated. |
| Merge protection | The repository has no collaborative merge workflow. | The required checks or target branches are undefined. |

### Command contract

Every recorded command MUST be exact, non-interactive, reproducible from
a clean checkout, and return a non-zero exit status on failure. CI MUST
use the same canonical full commands documented in the installed
`AGENTS.md`.

Resolve every prompt in instantiated files, including angle-bracket guidance.
For gates put the status in Configuration; for `N/A` or `BLOCKED` put `—` in
Command or control and explain why in Rationale. Never leave unresolved tokens in
installed files. Use the runbook's own states for deployment, not gate
results.

| Value | Meaning | Resolution rule |
| --- | --- | --- |
| `{{PROJECT_NAME}}` | Human-readable project name | From the repository or owner; never guessed branding. |
| `{{SOURCE_LOCATOR}}` | Reference repository URL or local path | Exactly what the user supplied. |
| `{{SOURCE_REVISION}}` | Immutable commit SHA or content digest | Resolved per Part 1 source rules. |
| `{{SETUP_COMMAND}}` | Prepares a clean checkout for verification | `N/A` only when no setup is required; `BLOCKED` if no safe command is known. |
| `{{LINT_COMMAND}}` | Lint/static analysis | Reuse the project-native linter; see applicability table. |
| `{{FAST_TEST_COMMAND}}` | Reliable affected-test scope | Use the project's reliable fast scope; if none exists, use the full suite when it fits the documented local budget (default 60 seconds unless the owner records another value). If neither fits, fast tests are `N/A` with rationale and full tests remain required in CI. A narrow changed-file heuristic that can miss affected behavior is forbidden. |
| `{{TEST_COMMAND}}` | Full test suite | See applicability table. |
| `{{BUILD_COMMAND}}` | Build/typecheck/package | See applicability table. |
| `{{VERIFY_PROCEDURE}}` | Always applicable | `REQUIRED` with an aggregate command or an ordered list covering all applicable full local checks; `BLOCKED` if commands or safe order are unresolved. Never `N/A`: docs-only projects still need Markdown, link or structural checks. |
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

#### Optional monitoring

In the proposal, summarize existing monitoring. Unless the owner has already
made a choice, ask once in their language before making changes:

> Would you like Prometheus metrics, Grafana dashboards using an existing
> data source, both, or no changes to monitoring?

- For selected components, reuse existing infrastructure. Clarify the
  metrics and data source if needed. Propose the smallest set of changes,
  including any dependencies and verification steps. Get approval before
  applying them. A request for metrics does not authorize deploying services.
- If declined or unanswered, leave monitoring untouched and continue setup.
  This optional choice is not a gate and does not block setup.

### Phase 4 checklist — decisions and commands

- [ ] Reuse the project's existing ADR convention or create the ADR
      directory and template.
- [ ] Create the adoption ADR at the next free identifier (never assume
      0001 is free); reuse an equivalent accepted ADR instead of
      duplicating it.
- [ ] Record reference revision, selected agent targets, gate
      applicability, and any new tooling decision. Record explicit monitoring
      choices in the adoption ADR and reuse them on re-runs unless the owner
      requests a change. Do not record silence as a decision.
- [ ] For new tooling: obtain owner approval and record the decision
      before or with installation.
- [ ] Establish and baseline the canonical commands before embedding them
      in rules, hooks, or CI.

### Phase 5 checklist — artifacts

- [ ] Create or minimally merge root `AGENTS.md` (canonical template).
- [ ] Create or update both root READMEs per Part 2. Report each file as
      a separate required artifact.
- [ ] Fill the short project map and verify on-demand documentation paths
      and skill triggers. Add only necessary import adapters.
- [ ] For every deployable service, prepare both launch configurations
      described below. Reuse shared files rather than duplicating them.
- [ ] Create or merge `DEPLOYMENT.md`. Identify the designated dev
      environment or its confirmed absence. Mark missing facts `BLOCKED`;
      do not override conflicting approval policies. Match the overall
      runbook state in `AGENTS.md`.
- [ ] When pre-commit applies, reuse the existing hook manager or an
      available native mechanism. If a new tool is necessary, leave the
      hook `BLOCKED` until approved.
- [ ] When CI applies, create or extend it using the same canonical commands.
- [ ] Preserve all unrelated files and project-owned content.

### Artifact decision table

| Detected state | Required action | Expected status |
| --- | --- | --- |
| Target absent | Use the relevant template where provided or verified project facts for READMEs. Resolve every applicable placeholder. | `CREATED` |
| Equivalent configuration exists | Preserve it; no duplicate. | `UNCHANGED` |
| Compatible project-owned configuration exists | Merge the minimum required changes. | `MERGED` |
| Existing configuration conflicts with a mandatory rule | Preserve it; request a decision. | `BLOCKED` |
| Target is generated or externally managed | Modify its declared source; if the source is unknown, do not edit either file. | `UNCHANGED`, `MERGED`, or `BLOCKED` |
| Existing CI or hook manager exists | Preserve an equivalent setup; otherwise extend, never parallel. | `UNCHANGED`, `MERGED`, or `BLOCKED` |
| A required gate needs a new dependency | Propose it with alternatives; ADR per triggers; wait for approval. | `BLOCKED` until approved |
| CI applies but the platform cannot be determined | Do not guess or generate multiple platform configs. | `BLOCKED` |
| ADR numbering already exists | Use the next free identifier. | `CREATED` or `UNCHANGED` |
| No deployable service and no deployment target | Record why deployment is `N/A`; do not create container infrastructure. | Runbook `N/A` |
| Service intended for deployment | Prepare both Docker Compose and K3s, even if no environment is provisioned yet. Report each configuration separately. | `CREATED`, `MERGED`, `UNCHANGED`, or `BLOCKED` per configuration |
| Deployment exists but facts are incomplete | Preserve explicit blockers; prohibit deployment to affected targets. | Artifact `CREATED`/`MERGED`/`UNCHANGED`; runbook `BLOCKED` |
| Setup re-run after local adaptation | Preserve local content; report ambiguous changes. | `UNCHANGED`, `MERGED`, or `BLOCKED` |

### Hard-gate policies

**Tests and verification.** Apply the [behavior rules](templates/AGENTS.md#behavior-rules)
and report evidence using Part 1. Never claim remote CI passed without
observing a successful run for the relevant revision.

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
file alone does not prove merge protection. If the expected control is
known but cannot be inspected, report `REQUIRED` / `NOT_RUN`. If observed
but not enforced, report `REQUIRED` / `FAIL`. Name the exact owner action.
If the required control is not yet defined, use `BLOCKED` / `NOT_RUN`.

**Service startup.** Apply the [deployment rules](templates/AGENTS.md#deployment)
to each service, not to unrelated libraries, documentation or local tools.
Prepare working, repository-tracked configuration, not just instructions:

- **Docker Compose:** a Compose file that starts the service. Define its
  dependencies or configure connections to existing ones.
- **K3s:** Kubernetes manifests, a Kustomize overlay or a Helm chart that
  defines the appropriate workload and any required networking and storage.

Use the same service revision and configuration contract for both. Provide
or reuse a reproducible image build or pinned image. Extend existing project
mechanisms; if required facts or approvals are missing, mark the affected
configuration `BLOCKED` rather than inventing values or omitting a platform.

**Deployment.** Document both launch paths in the [runbook](templates/DEPLOYMENT.md).
Setup and updates never deploy. Preparing configurations does not provision
a cluster, select a dev environment or authorize production. Check runtime
prerequisites only at deployment.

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
- [ ] Check both README headers and follow both links in each. Compare
      the English and Russian content for equivalent coverage and commands.
- [ ] For deployable services, include both local configuration checks in
      the verification procedure. Validate the Compose model (for example,
      `docker compose config --quiet`) and render K3s manifests locally,
      checking against local schemas where available. Report each result
      separately, using `NOT_RUN` with a reason for unavailable checks.
      Do not start services or contact a cluster for these checks. Static
      validation is not evidence of a successful launch.
- [ ] For automatic discovery verify in fresh sessions that the rules load
      once from each selected launch directory. Report the version, directory,
      method and evidence or explicit fallback. Never claim unverified loading.
- [ ] Every `REQUIRED` local executable gate, including verification,
      capturing command, exit status and concise output. Report blocked
      prerequisites rather than attempting dependent checks unsafely.
- [ ] When `REQUIRED`, the pre-commit entrypoint via the normal hook manager —
      no dummy commit.
- [ ] Provider-native CI syntax validation when available. This verifies
      the CI *artifact*, not the CI *gate*: CI is `PASS` only after the
      relevant remote run succeeds; merge protection is `PASS` only
      when the required checks are currently enforced.
- [ ] Command consistency between local documentation, hooks, and CI.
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
selected agents, versions, working directories and instruction-loading evidence.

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
