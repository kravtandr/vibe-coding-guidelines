# ADR-<number>: <short decision title>

## Status

<Proposed | Accepted | Superseded by ADR-<number>>

Date: <YYYY-MM-DD>

## Context

<What problem or force requires a decision? State the project facts and
constraints that make this decision necessary. Do not include secret
values.>

## Decision

<The decision, stated in one or two sentences in active voice: "We will
...". Follow with the concrete consequences for commands, tooling, or
structure that implement it.>

## Alternatives

<Each alternative that was seriously considered, one per bullet, with the
concrete reason it was rejected.>

## Consequences

<What becomes easier, what becomes harder, and what follow-up work or
risks this decision creates. Include the cost of reversing it.>

---

## When an ADR is required

Write an ADR before or together with:

- a new dependency that establishes project-wide or architectural policy;
- a new framework, database, protocol, CI provider, or hook manager;
- an architecture or module-boundary change;
- a compatibility-breaking public-interface change;
- another decision that is expensive or risky to reverse.

Routine dependency updates and easily reversible local implementation
choices do not require an ADR unless project policy says otherwise.

Use the next free identifier in the project's ADR directory; never assume
the sequence starts at 0001. Delete this section and the angle-bracket
prompts when instantiating the template.
