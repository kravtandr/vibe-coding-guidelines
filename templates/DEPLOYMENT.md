# Deployment runbook for <project name>

**Overall runbook state:** <N/A | READY | BLOCKED>

`N/A` means no deployment environment exists; `READY` means all applicable
sections are complete; `BLOCKED` means at least one is incomplete. Record
this summary in `AGENTS.md`. It describes documentation, not permission.
Assess each deployment against its own section: a blocker confined to a
different target does not block this one.

<If N/A, keep the rationale and remove the deployment instructions and
environment sections. Otherwise identify the designated dev target or
state explicitly that none exists. Mark unresolved facts BLOCKED and name
what is missing; do not infer the target from a branch name.>

## Execution-time preconditions (checked per deployment, never stored)

Guideline setup and updates never deploy. Every deployment, including
automatic dev deployment, requires a `READY` target section, current
access and credentials, passing pre-deployment gates for the exact
revision or artifact, and an open change window if the project defines one.

- **Dev:** apply the substantial-change rule in `AGENTS.md`. When triggered,
  deploy automatically without a separate user request or approval. Do not
  substitute staging or production. If blocked, report why instead of
  bypassing checks. Report the revision and post-deployment results.
- **Production:** require an explicit user request for this deployment,
  verified staging or test deployment if required, a rollback plan and
  explicit user approval **after** presenting the destination, revision,
  command, evidence and rollback plan. Dev deployment is not approval.
- **Other environments:** use their own approval requirements; the dev
  rule applies only to the designated dev target.

Deployment is prohibited while any applicable placeholder, `TODO`,
ambiguous step, unknown target, unknown artifact, missing rollback,
missing post-deployment check, or failing prerequisite remains in the
relevant environment section.

Secret *names* and access mechanism *names* may be documented here.
Secret *values* must never appear in this file.

## Environment: <name, e.g. staging>

**Role:** <dev, production, or the project's other environment role>

**State:** <READY | BLOCKED | N/A>

<For a nonexistent target, record why it is N/A and omit its remaining fields.>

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

<State the applicable policy above and any existing controls. For automatic
substantial dev changes no user approval is required. For production record
how the explicit request and subsequent approval are verified.>

<Repeat the "Environment" section per environment. Delete angle-bracket
prompts when instantiating; an unresolved prompt blocks its section
and makes the overall state BLOCKED.>
