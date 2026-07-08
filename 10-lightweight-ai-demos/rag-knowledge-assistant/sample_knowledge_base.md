# Sample Knowledge Base

## Refund Status Rules

A refund can be in one of the following states:

- Initiated: Refund request has been created.
- Processing: Refund has been sent to the payment gateway.
- Settled: Refund has been completed successfully.
- Failed: Refund could not be processed.
- Pending Review: Refund requires manual verification.

Refunds should not be marked as completed unless the gateway confirms settlement.

---

## Payment Failure Reasons

Common payment failure reasons include:

- Gateway timeout
- Insufficient balance
- Bank decline
- Duplicate transaction attempt
- Invalid payment instrument
- Network failure
- Risk or fraud block

If the failure reason is unclear, the case should be routed to operations review.

---

## Reconciliation Exception Rules

A reconciliation exception occurs when payment, refund, settlement, or ledger data does not match.

Common exception types:

- Amount mismatch
- Missing settlement
- Duplicate transaction
- Refund initiated but not settled
- Gateway success but internal failure
- Internal success but gateway failure

High-confidence matches can be recommended, but finance operations should review sensitive actions.

---

## Fleet Operations Knowledge

A vehicle deployment can be delayed due to:

- Rider onboarding pending
- KYC verification pending
- Vehicle not ready
- Hub inventory mismatch
- Payment deposit pending
- Agreement not completed
- Service or maintenance issue

Fleet operations users need source-backed explanations before taking action.

---

## Dashboard Metrics

Important dashboard metrics include:

- Exception aging
- Refund closure time
- Payment failure rate
- Reconciliation match rate
- Human override rate
- AI suggestion acceptance rate
- Low-confidence answer rate
- Escalation rate
