# ADR: Use semantic metadata for business terms

## Context

Metric definitions such as revenue, churn, and active customer cannot be inferred reliably from table names alone.

## Options Considered

- Keep the simplest local-only implementation.
- Add a production-oriented abstraction with explicit operational boundaries.
- Push the decision to application code and accept duplicated behavior.

## Decision

Use semantic metadata for business terms.

## Why

This keeps the architecture explainable, testable, and suitable for enterprise review.

## Tradeoffs

- More upfront design than a tutorial project.
- More interfaces to test.
- Better long-term security, observability, and operational control.

## Operational Consequence

The implementation must include tests, documentation, and clear ownership boundaries for this decision.
