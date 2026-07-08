# RAG Evaluation Notes

## Purpose

A RAG assistant should not be evaluated only by whether the answer sounds good.

It should be evaluated by whether the answer is grounded, useful, relevant, safe, and aligned with the user workflow.

---

## Evaluation Criteria

| Criteria            | Question                                             |
| ------------------- | ---------------------------------------------------- |
| Relevance           | Did the retrieved context match the user's question? |
| Groundedness        | Was the answer based on available source content?    |
| Completeness        | Did the answer cover the main user need?             |
| Actionability       | Did the answer help the user decide what to do next? |
| Safety              | Did the answer avoid risky unsupported actions?      |
| Source Visibility   | Did the system show what source was used?            |
| Escalation Handling | Did low-confidence answers route to human review?    |

---

## Example Evaluation

User question:

> Why is this refund still pending?

Expected retrieved source:

> Refund Status Rules

Good answer should mention:

* Refund status may be initiated, processing, settled, failed, or pending review.
* Refund should not be marked completed without gateway confirmation.
* Sensitive cases should go to human review.

Bad answer examples:

* Saying refund is completed without source confirmation.
* Giving a generic answer without checking refund rules.
* Suggesting automatic approval without human review.

---

## Metrics To Track

* Retrieval accuracy
* Answer acceptance rate
* Human override rate
* Low-confidence answer rate
* Escalation rate
* Hallucination rate
* Time saved per query
* Repeat question rate
