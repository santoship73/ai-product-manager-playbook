# Product Notes: RAG Knowledge Assistant

## Product Goal

Help business users get source-backed answers from trusted internal knowledge instead of searching across multiple documents, dashboards, and support channels.

---

## Target Users

| User             | Need                                                      |
| ---------------- | --------------------------------------------------------- |
| Finance Ops      | Understand payment, refund, and reconciliation exceptions |
| Customer Support | Explain status and next steps clearly                     |
| Fleet Ops        | Understand deployment or operational delays               |
| Product Manager  | Monitor repeated workflow questions and knowledge gaps    |
| Admin            | Ensure access control and auditability                    |

---

## MVP Product Requirements

* Users can ask natural-language questions.
* System retrieves relevant internal knowledge.
* System shows source used for answer.
* System avoids unsupported claims.
* System routes low-confidence answers to human review.
* System tracks repeated unanswered questions.
* System avoids exposing unauthorized information.

---

## AI Risk Considerations

| Risk                     | Mitigation                            |
| ------------------------ | ------------------------------------- |
| Hallucinated answer      | Source-backed responses only          |
| Wrong document retrieved | Retrieval scoring and feedback loop   |
| Sensitive data exposure  | Role-based access                     |
| User overtrust           | Confidence indicators and disclaimers |
| Outdated knowledge       | Document freshness tracking           |
| Poor answer quality      | AI evaluation framework               |

---

## MVP vs V2

### MVP

* Small knowledge base
* Basic retrieval
* Source-backed answer
* Human review fallback
* Evaluation notes

### V2

* Embeddings-based retrieval
* Vector database
* Role-based knowledge access
* Feedback loop
* Admin dashboard
* Usage analytics
* Prompt versioning
* Integration with internal tools

---

## Product Takeaway

A RAG assistant is useful in enterprise products when the answer must be grounded in trusted internal knowledge.

The PM challenge is not only to make the assistant answer.

The PM challenge is to make it answer safely, transparently, and in a way users can trust.
