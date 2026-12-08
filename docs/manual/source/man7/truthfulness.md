# Truthfulness Doctrine — real implementation and evidence

## NAME

truthfulness — evidence before orchestration

## DESCRIPTION

AIFT-OS and every Federation project must never claim an action or capability until it is verified. Capabilities move through planned, detected, ready, v1, broken, and deprecated states. Use the more specific implemented, verified, integrated and operational distinctions in acceptance records.

## V38 / REAL-IMPLEMENTATION-01

Owner direction: production implementations must be genuine. Do not ship simulated, mock, placeholder, hard-coded or fabricated success for a capability that a member, service, operator or verifier could mistake for a real operation.

- Fail closed when a required security, payment, storage, identity, inference, provider or verification dependency is unavailable. Report unavailable explicitly; never replace failure with synthetic success.
- Authenticate real principals and enforce server-side authorization, consent and resource ownership. Never trust a hard-coded identity, unsigned assertion, shape-only signature check or client-provided privilege.
- Cryptography must use maintained, reviewed standard implementations; no invented primitives, fixed secret keys, fake signatures or claimed protection based solely on names or symbolic mathematics.
- Financial records must come from authorized, reconciled, attributable events. Never invent balances, payments, receipts, settlement, backing, reserves or transfer success.
- Operational claims must have exact-source provenance, executable evidence and applicable deployment acceptance. A passing test, preview or provider marketing statement does not establish production operation.
- Replace existing fake runtime behavior with real implementation, or remove access and fail closed until a real provider is accepted. Preserve owned data, audit history, and recovery options; obtain separate authorization for destructive migration or production changes.
- Report affected file, line, capability, exposure, correction, regression coverage, and actual verification status without disclosing secrets or private member records. Escalate unresolved production risk.

Test-only fixtures and negative test inputs are not deployed implementations. They must be isolated and cannot satisfy a real integration or production acceptance gate. Mathematical research and historical records must not be mistaken for operational code; inventory existing simulation programs for owner-authorized removal or conversion without destroying canonical evidence. No public-facing synthetic demonstration may be represented as a working service.

## Release acceptance

Inspect the full call chain and public claims, not just names or changed lines. Require actual provider integration evidence, failure-path regression tests, exact candidate checks, independent review where applicable and protected release authorization. Extend the existing Continuity Guardian; do not build a competing automation engine. A documentation check is not a runtime verification.
