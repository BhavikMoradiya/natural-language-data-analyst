# Threat Model

## Scope

Natural Language Data Analyst assumes users, uploaded content, retrieved documents, model outputs, and tool responses may be untrusted.

## Primary Risks

- Prompt injection and indirect prompt injection
- PII or secret leakage
- Unauthorized tenant data access
- Unsafe tool invocation
- Over-broad IAM permissions
- Insecure logging of sensitive data
- Excessive model agency
- Missing auditability

## Required Controls

- Authentication and authorization at service boundaries
- Tenant-aware data access controls where data is multi-tenant
- Input validation with typed schemas
- Output handling appropriate to the consumer
- Audit logs for sensitive operations
- Explicit approval before dangerous actions
- Least-privilege IAM for AWS deployments
- Secret management through environment variables or managed secret stores

## Open Questions

- Which identity provider should production deployments integrate with?
- Which data classes require PII redaction or tokenization?
- Which operations are read-only, reversible, privileged, or irreversible?
