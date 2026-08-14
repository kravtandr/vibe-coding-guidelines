# Deployment runbook for <project name>

**Overall runbook state:** <N/A | READY | BLOCKED>

State semantics: `N/A` — no deployment environment exists (keep the
rationale below); `READY` — every applicable environment section below is
complete; `BLOCKED` — at least one applicable environment is incomplete.
Runbook state describes documentation completeness only. It is never
permission to deploy.

<If overall state is N/A, state why no deployment target exists and
delete the environment sections. If BLOCKED, each incomplete item below
must be explicitly marked BLOCKED with what is missing.>

## Execution-time preconditions (checked per deployment, never stored)

Every concrete deployment request additionally requires, at that moment:

- current access and valid credentials for the exact target;
- passing pre-deployment gates for the exact revision or artifact;
- an applicable change window, if the project defines one;
- for a dev environment: no per-request user approval — when the dev
  section below is `READY`, an agent may deploy frontend or logic
  changes that need live verification to dev on its own initiative
  (authorization comes from the project's agent rules; all other
  preconditions above still apply, as do the dev deploy steps and
  post-deployment checks);
- for production: an explicit user request for this specific deployment,
  a verified test or staging deployment when this project
  requires it, a documented rollback plan, and explicit user approval
  given after the destination, revision, command, evidence, and rollback
  plan have been presented. A completed dev deployment never substitutes
  for production approval.

Deployment is prohibited while any applicable placeholder, `TODO`,
ambiguous step, unknown target, unknown artifact, missing rollback,
missing post-deployment check, or failing prerequisite remains in the
relevant environment section.

Secret *names* and access mechanism *names* may be documented here.
Secret *values* must never appear in this file.

## Environment: <name, e.g. staging>

**State:** <READY | BLOCKED | N/A>

- **Destination:** <cluster, host, platform, or service name>
- **Access mechanism:** <named mechanism only, e.g. "OIDC role
  deploy-staging", "secret DEPLOY_KEY in the CI secret store">
- **Revision/artifact selection:** <how the exact revision or artifact to
  deploy is chosen and recorded>
- **Pre-deployment gates:** <exact commands or checks that must pass for
  this revision before deploying>

### Deploy steps

<Exact, ordered, non-interactive steps. Each step is a concrete command
or console action with its expected result.>

### Rollback

- **Procedure:** <exact steps to return to the previous known-good state>
- **Decision policy:** <who decides a rollback and on what signal, e.g.
  "failed smoke check or error rate above X for Y minutes">

### Post-deployment checks

<Exact health and smoke checks with expected results and where to run
them.>

### Approval requirements

<Who must approve deployments to this environment and how approval is
recorded. For production this always includes an explicit user request
and explicit user approval at request time. For a `READY` dev
environment, agent-initiated deployment of changes needing live
verification requires no per-request approval.>

<Repeat the "Environment" section per environment. Delete angle-bracket
prompts when instantiating; an unresolved prompt means this runbook is
BLOCKED.>
