# ADR: Allow only validated read-only SQL

## Context

Generated SQL must not be trusted until parsed, constrained, and executed with read-only credentials.

## Options Considered

- Keep the simplest local-only implementation.
- Add a production-oriented abstraction with explicit operational boundaries.
- Push the decision to application code and accept duplicated behavior.

## Decision

Allow only validated read-only SQL.

## Why

This keeps the architecture explainable, testable, and suitable for enterprise review.

## Tradeoffs

- More upfront design than a tutorial project.
- More interfaces to test.
- Better long-term security, observability, and operational control.

## Operational Consequence

The implementation must include tests, documentation, and clear ownership boundaries for this decision.
